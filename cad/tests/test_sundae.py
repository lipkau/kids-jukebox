"""Mechanical tests for the populated, horizontal deck. No inferred child certification."""

import math
import re
from itertools import combinations
from math import cos, radians, sin
from struct import iter_unpack
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import lib3mf
import pytest
from build123d import Box, Pos, Rot, export_stl

from sundae.build import hardware_parts, on_bed, printed
from sundae.dims import SIZE, SMALL_HOLES
from sundae.hardware import reader
from sundae.parts import COLOURS, PRINTS
from sundae.player import mat_recesses, tray
from sundae.printing import PAUSE_FILE, export_3mf, snap_stl_zeros
from sundae.shapes import pin
from sundae.tape import tongue

# Parts meant to deform where they meet: the TPU wiper and the jack's crush ribs.
PRESS_FITS = [
    {"frame", "card_wiper"},
    {"cassette", "card_wiper"},
    {"card_wiper", "paper_label"},
    {"jack", "jack_bridge"},
]


@pytest.fixture(scope="module")
def parts():
    return printed(SIZE) | hardware_parts(SIZE)


def overlap(a, b):
    common = a & b
    return sum(s.volume for s in common.solids()) if common else 0


def test_solids_and_assembly(parts):
    # Every printed part has one row for its colour, tools and orientation.
    assert set(printed(SIZE)) == set(PRINTS)
    bounds = {}
    for name, p in parts.items():
        assert len(p.solids()) == 1 and p.is_valid, name
        bounds[name] = p.bounding_box()
        if name in {"cover", "tray", "surround", "frame", "cassette", "floor", *SIZE.keys}:
            bed = on_bed(name, p).bounding_box()
            assert abs(bed.min.Z) < 1e-5
            assert max(bed.size.X, bed.size.Y) <= 200
            if bed.size.X <= (31.7**2 + 57**2) ** 0.5:
                disc = pin(SIZE.keys[name], SIZE.key_y, SIZE.key_bottom + 0.1, 34, 1)
                assert overlap(p, disc) == pytest.approx(disc.volume)
    conflicts = []
    for first, second in combinations(parts, 2):
        if {first, second} in PRESS_FITS:
            continue
        a, b = bounds[first], bounds[second]
        if all(
            min(i, j) - max(k, least) > 1e-5
            for i, j, k, least in zip(a.max, b.max, a.min, b.min, strict=True)
        ):
            vol = overlap(parts[first], parts[second])
            if vol > 1e-5:
                conflicts.append((first, second, vol))
    assert not conflicts


def test_retention_and_stops(parts):
    d = SIZE
    for name in d.keys:
        cap = parts[name]
        assert overlap(Pos(0, 0, 0.5) * cap, parts["cover"]) > 1
        down = Pos(0, 0, -d.travel) * cap
        for other in ("tray", "cover", name + "_stop", name + "_plate"):
            assert overlap(down, parts[other]) < 1e-5
        assert overlap(Pos(0, 0, -0.1) * down, parts[name + "_stop"]) > 1
    assert d.key_lip - 2 * d.key_clearance >= 1.6
    assert d.key_proud > d.travel + d.stop_step
    assert d.key_bottom - d.travel - d.stop_step > d.plate_z + d.mx_housing


def test_key_separation(parts):
    d = SIZE
    for side, key in ((-1, "previous"), (1, "next")):
        # Probe both raised faces, above the much wider captive flanges.
        centre = side * (d.play_w / 2 + 8)
        gap = Pos(centre, d.key_y, d.height + 4) * Box(16, d.key_d, 8)
        for name in (key, "play_pause"):
            assert overlap(gap, parts[name]) < 1e-5


def test_empty_floor_registration(parts):
    d = SIZE
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        clearance = d.floor_clearance
        shifted = Pos(dx * clearance, dy * clearance, 0) * parts["floor"]
        assert overlap(shifted, parts["tray"]) < 1e-5
        assert overlap(shifted, parts["cassette"]) < 1e-5
        assert overlap(Pos(dx * 0.5, dy * 0.5, 0) * parts["floor"], parts["tray"]) > 0.1


def test_wrong_orientations_stop_high(parts):
    d = SIZE
    # At 3 mm proud, the reversed shoe still hits the floor. With the label down
    # it is the frame that must hit the two keys, independently of the side cams.
    centre = Pos(0, d.tape_y, d.seat + d.tape_h / 2)
    raised = Pos(0, 0, 3) * centre
    backwards = raised * Rot(0, 0, 180) * centre.inverse() * parts["cassette"]
    assert overlap(backwards, parts["floor"]) > 1
    for flip in (Rot(180, 0, 0), Rot(0, 180, 0)):
        inverted = raised * flip * centre.inverse() * parts["frame"]
        for side in (-1, 1):
            area = Pos(side * 40, d.tape_y - 32, d.seat + 2.1) * Box(6, 7, 4.2)
            tooth = parts["surround"] & area
            assert overlap(inverted, tooth) > 0.1


def test_off_centre_entry(parts):
    d = SIZE
    # Sample a hand-guided approach from each corner. The broad end bevels
    # accept more error than the two narrower side springs.
    centre = Pos(0, d.tape_y, 0)
    for sx in (-1, 1):
        for sy in (-1, 1):
            for depth, x, y, yaw in ((0.15, 2.4, 2.6, 0), (1.2, 0.65, 1.8, 0), (0.6, 0, 0.3, 3)):
                pose = Pos(sx * x, sy * y, d.sink - depth) * centre * Rot(0, 0, sx * yaw)
                tape = pose * centre.inverse() * parts["cassette"]
                assert overlap(tape, parts["surround"]) < 1e-5, (sx, sy, depth)
    # The wider mouth must narrow again below the lead-in.
    assert overlap(Pos(0, 2.6, 5) * parts["cassette"], parts["surround"]) > 1


def test_guides_centre_before_the_cams(parts):
    d = SIZE
    ring = parts["surround"]
    # Intersect the actual ring so that a missing guide or a misplaced pair fails.
    for side in (-1, 1):
        for height in (5.02, 2.7, 0):
            cassette = Pos(0, 0, height) * parts["cassette"]
            for offset, expected in ((0.39, 0), (0.41, 2)):
                contact = ring & (Pos(side * offset, 0, 0) * cassette)
                guides = [
                    s
                    for s in (contact.solids() if contact else [])
                    if abs(s.center().Y - d.tape_y - d.detent_y) > d.bow_span / 2
                ]
                assert len(guides) == expected
                if guides:
                    assert sorted(s.center().Y for s in guides) == pytest.approx([1, 42], abs=0.1)
        # At peak cam loading the 0.4 mm guide limit bounds one-sided deflection.
        contact = ring & (Pos(side * d.guide_gap, 0, 2.7) * parts["cassette"])
        assert sorted(s.bounding_box().size.X for s in contact.solids()) == pytest.approx(
            [0.05, 0.85], abs=1e-5
        )


def test_registration_tongues_are_backed_by_the_case(parts):
    d = SIZE
    for side in (-1, 1):
        # Probe across the former 0.3 mm slit on every wall, up to the split.
        h = d.split - d.floor
        z = d.floor + h / 2
        x = side * (d.width / 2 - d.wall - 1)
        y = side * (d.depth / 2 - d.wall - 1)
        probes = [Pos(x, 0, z) * Box(4, 32, h)]
        probes.extend(Pos(cx, y, z) * Box(20, 4, h) for cx in (-53, 53))
        for probe in probes:
            assert overlap(probe, parts["tray"]) == pytest.approx(probe.volume)


def test_reader_pedestals_are_braced(parts):
    d = SIZE
    for x, y in d.reader_holes:
        side = 1 if x > 0 else -1
        # A broad foot under the shoulder and a continuous web into the nearest pier.
        base = Pos(x, y, d.floor + 7) * Box(12, 12, 14)
        web = Pos(side * 22, 49 if side > 0 else 11, d.floor + 7) * Box(14, 3, 14)
        for probe in (base, web):
            assert overlap(probe, parts["tray"]) == pytest.approx(probe.volume)


def test_mat_strips_hide_the_screws_behind_a_closed_lip(parts):
    d = SIZE
    tray = parts["tray"]
    mats = [parts[f"grip_mat_{i}"] for i in range(len(d.mat_strips))]
    for x, y in d.screw_xys:
        # Each counterbore lies under a strip with at least 0.8 mm of adhesive around it.
        well = pin(x, y, d.mat_recess - 0.1, d.shell_head + 1.6, 0.1)
        assert sum(overlap(well, m) for m in mats) == pytest.approx(well.volume)
    for (x, y, w, h), mat, recess in zip(d.mat_strips, mats, mat_recesses(d), strict=True):
        # A wall of at least 0.6 mm closes every recess, so no strip edge reaches the outside.
        ring = Pos(x, y, 0.4) * (Box(w + 1.2, h + 1.2, 0.6) - Box(w, h, 0.6))
        assert overlap(ring, tray) == pytest.approx(ring.volume, rel=1e-3)
        # The square-cornered strip fits inside the rounded recess outline.
        assert overlap(mat, recess) == pytest.approx(mat.volume)
        # Only the shell counterbores open into the recess ceiling. Any other hole
        # there lets the strip sag into it or a heat-set insert push through.
        roof = Pos(x, y, d.mat_recess + 0.2) * Box(w, h, 0.4)
        holes = sum(overlap(roof, pin(*xy, 0, d.shell_head, 5)) for xy in d.screw_xys)
        assert overlap(roof, tray) == pytest.approx(roof.volume - holes, rel=1e-4)
        # Each strip stands proud of the tray so it, not the PETG, meets the table.
        assert 0.5 <= tray.bounding_box().min.Z - mat.bounding_box().min.Z <= 1
    # The screw heads stay clear of the recess floor, so every strip lies flat.
    for i in range(len(d.screw_xys)):
        assert d.mat_recess + 0.1 <= parts[f"bolt_shell_{i}"].bounding_box().min.Z


def test_switch_harness_can_be_removed(parts):
    d = SIZE
    for name, x in d.keys.items():
        plug = parts["connector_" + name].bounding_box()
        cx, cy = plug.center().X, plug.center().Y
        strap = Pos(cx, cy, d.floor + 1.1) * Box(2.6, 12, 1.4)
        assert overlap(strap, parts["tray"]) < 1e-5
        assert overlap(Pos(0, 0, 2) * strap, parts["tray"]) > 1
        # Both wire exits must be open all the way up to the removable plate.
        for side in (-1, 1):
            wire = Pos(x + side * d.switch_x(x), d.key_y + 20, d.floor + 12) * Box(6, 6, 22)
            assert overlap(wire, parts["tray"]) < 1e-5


def test_detent_stroke(parts):
    d = SIZE
    tape = parts["cassette"]
    assert 0.4 <= d.bulge - d.gap <= 0.5
    assert d.bulge / (d.cam_half - 0.2) <= 1 / 3**0.5  # 30 degrees from vertical
    raised = Pos(0, 0, 2.7) * tape
    contact = raised & parts["surround"]
    assert len(contact.solids()) == 2
    for patch in contact.solids():
        box = patch.bounding_box()
        assert pytest.approx(d.bulge - d.gap) == box.size.X
        assert abs(box.center().Y - d.tape_y - d.detent_y) < 0.01
    assert overlap(raised, parts["floor"]) < 1e-5
    for side in (-1, 1):
        x = d.tape_w / 2 + d.gap + d.bow_wall + d.bow_slot / 2
        y = d.tape_y + d.detent_y
        slot = Pos(side * x, y, d.seat + d.sink / 2) * Box(d.bow_slot, d.bow_span - 2, d.sink)
        assert overlap(slot, parts["surround"]) < 1e-5
        assert overlap(Pos(0, 0, -1) * slot, parts["floor"]) == pytest.approx(slot.volume / d.sink)
        # A continuous lip must separate the moving gap from the entry bevel.
        lip = Pos(side * (x - d.bow_slot / 2 - 0.5), y, d.height - 0.5) * Box(1, d.bow_span - 2, 1)
        assert overlap(lip, parts["surround"]) == pytest.approx(lip.volume)


def test_lift_and_sticker(parts):
    d = SIZE
    tape = parts["cassette"]
    assert len(tape.shells()) == 2
    pocket = min(tape.shells(), key=lambda s: s.area).bounding_box()
    tag = parts["sticker"].bounding_box()
    assert pytest.approx(27) == pocket.size.X
    assert pytest.approx(27) == pocket.size.Y
    assert pytest.approx(tag.max.Z) == pocket.max.Z
    assert pytest.approx(0.6) == tag.min.Z - pocket.min.Z
    assert d.pause == pytest.approx(2.05)
    assert d.sticker_skin >= 2 and d.liner_floor >= 2
    assert (d.pause - 0.05) / 0.2 == pytest.approx(round((d.pause - 0.05) / 0.2))
    assert d.tape_h - d.sink >= 7
    assert overlap(Pos(0, 0, d.sink + d.shoe + 0.2) * tape, parts["surround"]) < 1e-5
    assert overlap(Pos(0, 0, 0.1) * parts["surround"], parts["cover"]) > 1
    assert overlap(Pos(0, 0, -0.1) * parts["floor"], parts["tray"]) > 1


def test_recess_clamps_a_stack(d=SIZE):
    assert d.recess_depth == pytest.approx(1.0)
    assert 1.0 <= d.nose_reach <= 2.0
    # opening across the recess is narrower than the stack by two noses
    opening = d.window_d - 2 * d.nose_reach
    assert opening < d.window_d - 2.0


def test_card_slides_under_a_trapped_pane(parts):
    d = SIZE
    card, pane = parts["paper_label"], parts["clear_lens"]
    for shift in (3, 15, 50, 95):
        for other in ("frame", "cassette", "clear_lens"):
            assert overlap(Pos(shift, 0, 0) * card, parts[other]) < 1e-5, (shift, other)
    # One card height under the pane and through the side opening.
    lifted = Pos(0, 0, d.card_gap - d.card + 0.05) * card
    assert overlap(lifted, pane) > 1
    assert overlap(Pos(d.tape_w / 2 - 4, 0, 0) * lifted, parts["frame"]) > 0.1
    # The pane cannot move once the ledge has printed over it.
    for offset in ((0, 0, 0.2), (0, 0, -0.2), (0.5, 0, 0), (-0.5, 0, 0), (0, 0.5, 0)):
        assert overlap(Pos(*offset) * pane, parts["frame"]) > 1, offset
    assert d.pane_pause == pytest.approx(3.6)
    assert d.pane_pause / 0.2 == pytest.approx(round(d.pane_pause / 0.2))


def test_frame_tongue_locates_in_the_core_groove(parts):
    frame, core = parts["frame"], parts["cassette"]
    for offset in ((0.3, 0, 0), (-0.3, 0, 0), (0, 0.3, 0), (0, -0.3, 0)):
        assert overlap(Pos(*offset) * frame, core) > 1, offset
    # The tongue must not bottom out: glue fills the floor of the groove.
    gap = SIZE.groove_depth - SIZE.tongue_h
    tip = Pos(0, SIZE.tape_y, SIZE.seat - gap + 0.1) * tongue(SIZE)
    assert overlap(tip, core) < 1e-5


@pytest.mark.parametrize(("name", "last_open"), [("cassette", 2.0), ("frame", 3.6)])
def test_3mf_stores_the_insert_pause(tmp_path, parts, name, last_open):
    stl = tmp_path / f"{name}.stl"
    export_stl(on_bed(name, parts[name]), stl, tolerance=0.025, angular_tolerance=0.16)
    export_3mf(stl, tmp_path, SIZE, COLOURS[name])
    with ZipFile(stl.with_suffix(".3mf")) as archive:
        code = ET.fromstring(archive.read(PAUSE_FILE[1:])).find("code")
        header = archive.read("3D/3dmodel.model")[:1024].decode()
    # PrusaSlicer pauses before the first layer at or above print_z.
    assert code.get("type") == "1"
    for layer in (0.1, 0.15, 0.2, 0.25):
        first = layer * math.ceil(float(code.get("print_z")) / layer - 1e-6)
        assert last_open < first <= last_open + layer + 1e-6
    # Only a 3MF that PrusaSlicer recognises as a project loads the pause.
    assert re.search(r'^\s*<metadata name="Application">PrusaSlicer-.*</metadata>$', header, re.M)


def test_clamp_clears_solder_rows(parts):
    d = SIZE
    for side in (-1, 1):
        # Probe the 1.7 mm pad strip at either limit of the PCB pocket.
        for shift in (-0.3, 0.3):
            x = d.esp_x + side * 12.7 + shift
            strip = Pos(x, d.esp_y, d.esp_z + d.board + 0.4) * Box(1.7, d.esp_l, 0.8)
            assert overlap(strip, parts["esp_clamp"]) < 1e-5
        bearing = Pos(d.esp_x + side * 10.7, d.esp_y, d.esp_z + d.board + 0.2) * Box(1, 46, 0.4)
        assert overlap(bearing, parts["esp_clamp"]) == pytest.approx(bearing.volume)


def test_boards_and_jack_are_trapped(parts):
    d = SIZE
    for name, keeper in (("reader", "floor"), ("controller", "esp_clamp")):
        assert overlap(Pos(0, 0, 0.4) * parts[name], parts[keeper]) > 0.1
        assert overlap(Pos(0, 0, -0.4) * parts[name], parts["tray"]) > 0.1
        for x, y in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            assert overlap(Pos(x, y, 0) * parts[name], parts["tray"]) > 0.01
    tag = parts["sticker"].bounding_box()
    assert tag.max.Z - parts["reader"].bounding_box().max.Z <= 5.61
    assert d.reader_shift + d.sticker_d / 2 < d.reader_d / 2
    assert d.plug_length - 0.5 > d.insertion
    assert overlap(Pos(0, 0.3, 0) * parts["jack"], parts["tray"]) > 1
    assert overlap(Pos(0, -0.6, 0) * parts["jack"], parts["jack_bridge"]) > 1


def test_tilted_press_reaches_a_switch_before_overload():
    # Bound a rigid cap pivoting on its opposite flange. Sweep every direction
    # in a quadrant. The mask's rounded envelope overstates contact where cut out.
    d = SIZE
    for x in (0, d.key_step):
        for deg in range(91):
            c, s = cos(radians(deg)), sin(radians(deg))

            def extent(w, h, r, c=c, s=s):
                return (w / 2 - r) * c + (h / 2 - r) * s + r

            far = extent(
                (d.skip_w if x else d.play_w) + 2 * d.key_lip,
                d.key_d + 2 * d.key_lip,
                d.key_r + d.key_lip,
            )
            near = d.switch_x(x) * c + d.mx_y * s
            inner = extent(d.module_w(x) - 7, 35, 10)
            outer = min(far, extent(d.module_w(x), d.module_depth, d.module_r))
            slope = min(d.travel / (far + inner), (d.travel + d.stop_step) / (far + outer))
            assert d.preload + slope * (far + near) >= d.actuation + 0.55
    assert d.preload + d.travel + d.stop_step <= 3.4 + 1e-6


@pytest.mark.parametrize("name", ["cassette", "surround", "tray", "cover"])
def test_printable_3mf_round_trip(tmp_path, parts, name):
    part = on_bed(name, parts[name])
    stl = tmp_path / f"{name}.stl"
    export_stl(part, stl, tolerance=0.025, angular_tolerance=0.16)
    snap_stl_zeros(stl)
    export_3mf(stl, tmp_path, SIZE, COLOURS[name])
    model = lib3mf.get_wrapper().CreateModel()
    reader = model.QueryReader("3mf")
    reader.SetStrictModeActive(True)
    reader.ReadFromFile(str(stl.with_suffix(".3mf")))
    assert reader.GetWarningCount() == 0
    assert model.GetUnit() == lib3mf.ModelUnit.MilliMeter
    items = model.GetBuildItems()
    assert items.Count() == 1 and items.MoveNext()
    item = items.GetCurrent()
    mesh = model.GetMeshObjectByID(item.GetObjectResourceID())
    assert mesh.GetName() == name
    assert mesh.IsManifoldAndOriented() and mesh.IsValid()
    assert mesh.GetTriangleCount() == (stl.stat().st_size - 84) // 50
    box = item.GetOutbox()
    expected = part.bounding_box()
    assert list(box.MinCoordinate) == pytest.approx(tuple(expected.min), abs=0.03)
    assert list(box.MaxCoordinate) == pytest.approx(tuple(expected.max), abs=0.03)
    assert box.MinCoordinate[2] == pytest.approx(0, abs=1e-5)


@pytest.mark.parametrize("name", ["floor", "cassette", "frame"])
def test_inverted_print_has_exactly_shared_stl_edges(tmp_path, parts, name):
    path = tmp_path / f"{name}.stl"
    export_stl(on_bed(name, parts[name]), path, tolerance=0.025, angular_tolerance=0.16)
    snap_stl_zeros(path)
    edges = set()
    for triangle in iter_unpack("<12fH", path.read_bytes()[84:]):
        a, b, c = triangle[3:6], triangle[6:9], triangle[9:12]
        for edge in ((a, b), (b, c), (c, a)):
            assert edge not in edges
            edges.add(edge)
    assert all((b, a) in edges for a, b in edges)


def test_alternate_tray_fits_small_reader_holes(parts):
    d = SMALL_HOLES
    board = reader(d)
    base = tray(d)
    assert base.is_valid and len(base.solids()) == 1
    assert overlap(base, board) < 1e-5
    assert overlap(parts["floor"], board) < 1e-5
    assert overlap(parts["tray"], board) > 1
    for offset in ((0.5, 0, 0), (0, 0.5, 0), (0, 0, -0.4)):
        assert overlap(base, Pos(*offset) * board) > 0.01
    assert overlap(parts["floor"], Pos(0, 0, 0.4) * board) > 0.1


def test_press_fits_bite_without_binding(parts):
    for pair in PRESS_FITS:
        a, b = (parts[name] for name in sorted(pair))
        assert 0 < overlap(a, b) < 5, pair


def test_wiper_presses_the_card_and_lets_it_pass(parts):
    d = SIZE
    wiper, card = parts["card_wiper"], parts["paper_label"]
    # The lip reaches below the card's top face, so it bears on the card at rest.
    assert card.bounding_box().max.Z - d.card / 2 > wiper.bounding_box().min.Z
    # It leans towards the closed end, so an incoming card meets its back, not its tip.
    lip = wiper & Pos(0, 0, card.bounding_box().max.Z + 0.1) * Box(200, 200, 0.2)
    assert d.wiper_x > lip.bounding_box().center().X
    # Thin enough in print plane to bend instead of crushing the card.
    assert d.wiper_lip <= 0.6
    assert overlap(wiper, parts["clear_lens"]) < 1e-5


def test_shell_screw_passes_the_insert_and_stops_short(parts):
    d = SIZE
    for i, (x, y) in enumerate(d.screw_xys):
        tip = parts[f"bolt_shell_{i}"].bounding_box().max.Z
        # Through the 5.7 mm insert at the split, then short of the blind end.
        assert d.split + 5.7 + 1 < tip
        assert overlap(pin(x, y, tip, d.pilot - 0.5, 0.5), parts["cover"]) < 1e-5
        # At least 2 mm of cover stays closed above each blind end.
        cap = pin(x, y, d.split + d.pilot_depth + 0.1, d.pilot, 2)
        assert overlap(cap, parts["cover"]) == pytest.approx(cap.volume)


def test_card_pusher_blade_fits_the_card_port(parts):
    d = SIZE
    key = parts["card_pusher"]
    y, z = -d.depth / 2 - 30, d.table
    blade = key & Pos(0, y - 20, z) * Box(20, 20, 10)
    assert d.card_gap - 0.1 > blade.bounding_box().size.Z
    assert d.port_w > blade.bounding_box().size.X
    # It lies loose beside the player, so it must not fit the 31.7 × 57 mm
    # small-parts cylinder in any orientation.
    a, b, c = sorted(key.bounding_box().size)
    assert c > 57 or math.hypot(a, b) > 31.7
