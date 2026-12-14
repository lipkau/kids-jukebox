"""Fit and safety checks on concept A. Each test names the requirement it guards."""

from itertools import combinations

import pytest
from build123d import Part, Pos, Rot

from jukebox import vitamins
from jukebox.assembly import COLOURED, PRINTED, Item, assemble
from jukebox.dims import DIMS as D
from jukebox.parts import block, esp_cradle, hex_rod, post, rod, usb_access


@pytest.fixture(scope="module")
def items() -> dict[str, Item]:
    return {item.name: item for item in assemble(D)}


def _boxes_touch(a: Part, b: Part) -> bool:
    # Not BoundBox.overlaps(): it misses one box lying wholly inside the other.
    p, q = a.bounding_box(), b.bounding_box()
    return all(
        getattr(p.min, axis) <= getattr(q.max, axis)
        and getattr(q.min, axis) <= getattr(p.max, axis)
        for axis in "XYZ"
    )


def _overlap(a: Part, b: Part) -> float:
    if not _boxes_touch(a, b):
        return 0.0
    common = a & b
    return common.volume if common.solids() else 0.0


def test_the_overlap_check_sees_a_part_inside_another():
    outer = block(0, 10, 0, 10, 0, 10)
    inner = block(2, 4, 2, 4, 2, 4)
    assert _overlap(outer, inner) == pytest.approx(8.0)


@pytest.mark.parametrize("name", list(PRINTED))
def test_each_printed_part_is_one_valid_solid(items, name):
    shape = items[name].shape
    assert shape.is_valid
    assert len(shape.solids()) == 1


@pytest.mark.parametrize("name", list(COLOURED))
def test_each_colour_lies_against_its_part(items, name):
    colour, owner = items[name], items[COLOURED[name][2]]
    assert colour.shape.is_valid
    assert colour.shape.distance_to(owner.shape) < 0.01


def test_no_two_parts_occupy_the_same_space(items):
    clashes = []
    for a, b in combinations(items.values(), 2):
        # Screws cut their own thread into the printed bosses, so they overlap the plastic.
        if a.name.startswith("screw") or b.name.startswith("screw"):
            continue
        volume = _overlap(a.shape, b.shape)
        if volume > 0.5:
            clashes.append(f"{a.name} / {b.name}: {volume:.1f} mm³")
    assert not clashes, clashes


def test_screws_touch_no_bought_part(items):
    bought = [i for i in items.values() if not i.printed and not i.name.startswith("screw")]
    screws = [i for i in items.values() if i.name.startswith("screw")]
    clashes = [
        f"{s.name} / {b.name}" for s in screws for b in bought if _overlap(s.shape, b.shape) > 0.1
    ]
    assert not clashes, clashes


# ------------------------------------------------------------------------------- cassette


def test_cassette_slides_through_well(items):
    assert 0.8 <= D.pocket_gap - D.cassette_thickness <= 2
    assert D.pocket_inner_width - D.cassette_width >= 1.2
    half = D.cassette_width / 2 + 0.5
    lip_z = D.cassette_bottom_z + D.cassette_body_height
    body = block(
        D.cassette_x - half,
        D.cassette_x + half,
        D.cassette_front_y - 0.4,
        D.cassette_back_y + 0.4,
        D.ledge_z,
        lip_z + D.height,
    )
    lip = block(
        D.cassette_x - half,
        D.cassette_x + half,
        D.cassette_front_y - 0.4,
        D.cassette_back_y + D.lip_back + 0.4,
        lip_z,
        lip_z + D.height,
    )
    for name in ("front", "body", "handle", "bezel"):
        assert _overlap(body + lip, items[name].shape) < 0.01, name


def test_the_lip_is_a_grip_that_only_fits_above_the_slot(items):
    top = items["cassette"].shape.bounding_box().max.Z
    assert top - D.height >= D.lip_height
    # Upside down, the lip is too thick for the slot.
    assert D.cassette_thickness + D.lip_back > D.pocket_gap + 2.0
    # With the cassette in, the lip floats over the top: nothing under it to pinch on.
    assert D.lip_float >= 1.0


def test_the_tag_is_sealed_inside_one_print(items):
    tape = items["cassette"].shape + items["cassette_face"].shape
    tag = items["tag"].shape
    # One piece with one closed hollow, the pocket, and the tag in it: no joint to open.
    assert len(tape.solids()) == 1
    assert len(tape.shells()) == 2
    assert _overlap(tape, tag) < 0.01
    outside = max(tape.shells(), key=lambda shell: shell.area)
    assert outside.distance_to(tag) >= D.tag_cover - 0.01
    # The pocket holds the tag flat and facing the reader.
    loose = D.tag_clearance + 0.1
    lift = D.tag_pocket_depth - D.tag_thickness + 0.1
    for shift in ((loose, 0, 0), (0, 0, loose), (0, 0, -loose), (0, lift, 0), (0, -0.1, 0)):
        assert _overlap(Pos(*shift) * tag, tape) > 0, shift


def test_the_pause_leaves_the_nozzle_clear_of_the_tag(items):
    from jukebox.printing import on_bed

    # The pocket's roof stands as high above the bed in the 3MF as the docs put the pause.
    [(_, body)] = [b for b in on_bed("cassette", list(items.values())) if b[0].name == "cassette"]
    pocket = min(body.shells(), key=lambda shell: shell.area).bounding_box()
    assert pytest.approx(D.tag_pause_z) == pocket.max.Z
    layer = D.layer_height
    floor, roof = (y - D.cassette_front_y for y in D.tag_pocket_y)
    # The pocket starts and ends on layer boundaries, so the pause falls between two layers.
    for height in (floor, roof, D.tag_pause_z):
        assert height / layer == pytest.approx(round(height / layer))
    # At least a layer of air over the thickest tag, and a roof the printer bridges.
    assert roof - floor - D.tag_thickness >= layer - 1e-9
    assert D.tag_diameter + 2 * D.tag_clearance <= D.max_bridge


def test_the_picture_shows_through_the_window(items):
    picture = items["picture"].shape.bounding_box()
    sight = block(picture.min.X, picture.max.X, -5, picture.min.Y, picture.min.Z, picture.max.Z)
    for name in ("front", "bezel"):
        assert _overlap(sight, items[name].shape) < 0.01, name
    assert D.label_width > D.small_parts_depth


def test_the_cassette_rests_on_the_ledge(items):
    probe = Pos(D.cassette_x, 0, 0) * block(
        -D.cassette_width / 2,
        D.cassette_width / 2,
        D.pocket_front_y,
        D.pocket_back_y,
        D.ledge_z - 0.2,
        D.ledge_z,
    )
    support = Pos(-D.cassette_x, 0, 0) * (probe & items["front"].shape)
    assert support.solids(), "nothing under the cassette"
    # Ribs under both ends of the cassette, so it cannot tip into a gap.
    left = support & block(-100, -D.cassette_width / 4, -1, 200, 0, 200)
    right = support & block(D.cassette_width / 4, 100, -1, 200, 0, 200)
    assert left.solids() and right.solids()


def test_the_window_frame_holds_the_cassette_and_shows_the_picture():
    assert D.window_overlap >= 3.0
    assert D.window_bottom_z - D.cassette_bottom_z >= 3.0
    shown = D.window_width * (D.window_top_z - D.window_bottom_z) + D.cassette_width * (
        D.lip_float + D.lip_height
    )
    assert shown / (D.cassette_width * D.cassette_height) >= 0.6


def test_the_slot_has_no_knife_edge_at_the_front(items):
    # Just under the top surface: frame material in front of the slot.
    x = D.cassette_x + 30
    probe = block(x - 0.5, x + 0.5, -5, D.pocket_front_y, D.height - 0.6, D.height - 0.4)
    land = probe & items["front"].shape
    assert land.solids()
    assert land.bounding_box().size.Y >= 1.0


def test_crumbs_fall_through_the_ledge_and_out_of_the_base(items):
    gap_x = D.cassette_x - D.pocket_inner_width / 2 + D.ledge_rib_pitch
    probe = block(
        gap_x - 1, gap_x + 1, D.pocket_front_y + 0.2, D.pocket_back_y - 0.2, -5, D.ledge_z + 1
    )
    for name in ("front", "base", "sole", "body"):
        assert _overlap(probe, items[name].shape) < 0.01, name


# --------------------------------------------------------------------------------- reader


def test_the_reader_antenna_sits_close_behind_the_tag():
    assert D.reader_front_y - D.tag_y <= 5.0


def test_the_antenna_faces_the_middle_of_the_cassette():
    assert D.tag_z == pytest.approx((D.reader_top_z + D.reader_bottom_z) / 2)
    middle = D.cassette_bottom_z + D.cassette_body_height / 2
    assert abs(middle - D.tag_z) <= 10.0
    assert D.reader_top_z >= D.tag_z + D.tag_diameter / 2
    assert D.reader_width <= D.cassette_width - 2 * D.window_overlap


def test_no_metal_near_the_antenna(items):
    antenna = vitamins.reader_antenna(D)
    for item in items.values():
        if item.metal:
            assert item.shape.distance_to(antenna) >= D.metal_keepout, item.name


# ------------------------------------------------------------------------------- safety


@pytest.mark.parametrize(
    "name", [*(n for n, (_, _, outside) in PRINTED.items() if outside), "picture"]
)
def test_nothing_she_can_reach_fits_the_small_parts_cylinder(items, name):
    size = items[name].shape.bounding_box().size
    dims = sorted((size.X, size.Y, size.Z))
    fits = dims[0] <= D.small_parts_diameter and dims[1] <= D.small_parts_diameter
    assert not (fits and dims[2] <= D.small_parts_depth)


def test_every_screw_from_below_is_recessed_and_under_the_sole(items):
    sole = items["sole"].shape
    from_below = [
        i for i in items.values() if i.name.startswith("screw") and i.shape.bounding_box().min.Z < 2
    ]
    assert len(from_below) == sum(len(p) for p in D.boss_positions.values())
    for item in from_below:
        box = item.shape.bounding_box()
        assert box.min.Z >= 0, f"{item.name} stands proud of the base"
        c = box.center()
        column = block(c.X - 0.5, c.X + 0.5, c.Y - 0.5, c.Y + 0.5, -5, 0)
        assert _overlap(column, sole) > 0, f"{item.name} is not under the sole"


def test_handle_is_fused_to_cover(items):
    assert len((items["handle"].shape + items["body"].shape).solids()) == 1


def test_the_handle_is_closed_by_the_web(items):
    inner = D.handle_width / 2 - D.handle_bar
    # Up to where the opening's corners start to round.
    web = block(-inner + 1, inner - 1, D.depth - D.web_thickness, D.depth, D.height, D.height + 15)
    assert _overlap(web, items["body"].shape) == pytest.approx(web.volume)


# ----------------------------------------------------------------------------------- keys


def test_three_big_keys_that_cannot_be_pulled_out():
    assert len(D.key_xs) == 3
    assert min(D.key_width, D.key_depth) >= 24.0
    assert D.key_pitch - D.key_width >= 4.0
    # The tongue under each key is wider and longer than the hole it pokes through.
    assert D.key_tongue_width > D.key_width + 2 * D.key_hole_clearance
    assert D.key_tongue_front_y < D.key_y - D.key_depth / 2 - D.key_hole_clearance


@pytest.mark.parametrize("x", D.key_xs)
def test_each_key_stands_proud_with_its_raised_symbol(items, x):
    def top(name: str) -> float:
        region = block(x - 16, x + 16, D.key_y - 16, D.key_y + 16, D.height, D.height + 20)
        return (items[name].shape & region).bounding_box().max.Z

    assert top("key_plate") == pytest.approx(D.height + D.key_proud)
    assert top("key_symbols") == pytest.approx(D.height + D.key_proud + D.key_symbol_height)


def test_the_play_key_glows():
    """The status light sits under the Play key, clear of its switch."""
    play = D.key_xs[1]
    assert play == D.deck_x
    assert abs(D.led_offset) + D.led_size / 2 <= D.key_depth / 2
    assert abs(D.led_offset) - D.led_size / 2 >= D.switch_size / 2


def test_the_stops_let_the_switch_click_but_take_a_slammed_key():
    # A tactile switch has no overtravel: the stop must land just after it bottoms out.
    needed = D.switch_gap + D.switch_travel
    assert needed + 0.05 <= D.key_cap_travel <= needed + 0.25


def test_the_key_hinges_survive_years_of_presses():
    assert D.key_hinge_strain <= 0.015


def test_the_keys_sit_on_top_clear_of_the_pocket():
    assert D.key_plate_top_z == D.height - D.wall
    right = D.deck_x + D.key_plate_half_width
    assert right < D.cassette_x - D.pocket_inner_width / 2 - D.pocket_side_wall


# ------------------------------------------------------------------------------ the rest


def test_the_weight_is_shut_in(items):
    weight = items["weight"].shape.bounding_box()
    lifted = Pos(0, 0, 0.7) * items["weight"].shape
    assert _overlap(lifted, items["body"].shape) > weight.size.X * weight.size.Y * 0.15


def test_board_is_seated_and_captive(items):
    board = items["esp32"].shape
    holder = esp_cradle(D)
    assert D.clip_strain <= 0.02
    assert board.distance_to(holder) < 0.001
    for axis in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1)):
        for distance in (0.2, 0.5):
            moved = Pos(*(v * distance for v in axis)) * board
            assert (_overlap(moved, holder) > 0.01) == (distance > 0.2)
    assert _overlap(Pos(0, 0, -0.1) * board, holder) > 1


def test_usb_service_plug_reaches_socket(items):
    plug = usb_access(D)
    assert plug.distance_to(items["esp32"].shape) < 0.001
    for item in items.values():
        assert _overlap(plug, item.shape) < 0.001, item.name
    assert D.usb_margin >= 0.2


def test_the_usb_opening_leads_only_to_the_socket(items):
    cover = items["body"].shape
    y0 = D.esp_end + D.usb_projection + D.usb_tunnel_gap
    sleeve = usb_access(D, D.usb_margin + D.usb_tunnel_wall) - usb_access(D, D.usb_margin)
    sleeve &= block(-200, 200, y0, D.back_inner_y, -10, 200)
    assert _overlap(sleeve, cover) == pytest.approx(sleeve.volume, rel=1e-3)


@pytest.mark.parametrize("name", ["front", "body"])
def test_the_shell_lowers_straight_over_the_board(items, name):
    """Nothing of the shell lies under the board, so the shell goes down over it in one move."""
    board = items["esp32"].shape.bounding_box()
    under = block(board.min.X, board.max.X, board.min.Y, board.max.Y, -1, board.max.Z)
    assert _overlap(under, items[name].shape) < 0.01


def test_jack_loads_cover_in_both_directions(items):
    jack, cover = items["jack"].shape, items["body"].shape
    boss = rod(D.jack_x, D.jack_z, D.jack_seat, D.depth, D.jack_boss)
    assert min(boss.distance_to(esp_cradle(D)), jack.distance_to(esp_cradle(D))) > 10
    assert D.jack_panel >= 2 * 1.2
    # Thread to spare beyond the nut, for a panel printed thick or a drooping well floor.
    assert D.jack_length - D.jack_panel - D.washer_depth - D.nut_depth >= 0.6
    annulus = rod(D.jack_x, D.jack_z, D.jack_seat, D.jack_face, D.jack_boss) - rod(
        D.jack_x, D.jack_z, D.jack_seat - 1, D.depth, D.jack_thread + 2 * D.jack_clearance
    )
    assert _overlap(cover, annulus) == pytest.approx(annulus.volume)
    for shift in ((0, 0.2, 0), (0, -0.2, 0), (0.5, 0, 0), (0, 0, 0.5)):
        assert _overlap(Pos(*shift) * jack, cover) > 0.1


def test_the_jack_nut_cannot_turn(items):
    """The nut sits in a hexagonal pocket, so the jack screws into it from inside and a plug
    twisted in the well cannot loosen it."""
    washer = D.jack_face + D.washer_depth
    nut = hex_rod(D.jack_x, D.jack_z, washer, washer + D.nut_depth, D.nut_flats)
    axis = Pos(D.jack_x, 0, D.jack_z)
    turned = axis * Rot(0, 8, 0) * Pos(-D.jack_x, 0, -D.jack_z) * nut
    cover = items["body"].shape
    assert _overlap(nut, cover) < 0.01
    assert _overlap(turned, cover) > 0.01


def test_led_has_a_seat_and_clear_light_path(items):
    lamp, tray = items["led"].shape, items["switch_tray"].shape
    assert _overlap(Pos(0, 0, -0.2) * lamp, tray) > 0.5
    assert _overlap(Pos(0.5, 0, 0) * lamp, tray) > 0.01
    tip = lamp.bounding_box().max.Z
    assert tip + D.key_stop_gap < D.key_plate_bottom_z
    # The shroud rises past the lamp's tip and stays clear of the Play tongue, which moves less
    # over the lamp than at its free end on the stops.
    lever = (D.key_hinge_y - D.led_y) / (D.key_hinge_y - D.key_tongue_front_y)
    assert tip < D.led_shroud_top_z < D.key_plate_bottom_z - D.key_stop_gap * lever - 0.2
    shroud = post(D.deck_x, D.led_y, tip, D.led_shroud_top_z, D.led_bore + 2 * D.led_wall)
    shroud -= post(D.deck_x, D.led_y, tip - 1, D.led_shroud_top_z + 1, D.led_bore)
    assert _overlap(shroud, tray) == pytest.approx(shroud.volume, rel=1e-3)
    ray = post(D.deck_x, D.led_y, tip, D.height + D.key_proud, 1.5)
    assert _overlap(ray, items["key_plate"].shape) > 10
    for name, item in items.items():
        if name != "key_plate":
            assert _overlap(ray, item.shape) < 0.001


@pytest.mark.parametrize("owner,seam,reach", [("body", D.seam_y, -1)])
def test_lips_reach_across_the_seams(items, owner, seam, reach):
    side = D.width / 2 - D.wall - D.lip_clearance - D.lip_thickness / 2
    y = seam + reach * D.lip_length / 2
    # The full thickness of the lip, part way up the side wall.
    probe = block(side - 0.5, side + 0.5, y - 0.2, y + 0.2, 25, 26)
    assert _overlap(probe, items[owner].shape) == pytest.approx(0.4, rel=0.01)


def test_pilots_stay_open_where_the_well_meets_a_boss(items):
    for name, locations in D.boss_positions.items():
        for x, y in locations:
            pilot = post(x, y, D.base_thickness, D.screw_length, D.screw_diameter * 0.8)
            assert _overlap(pilot, items[name].shape) < 0.01


def test_a_slim_chunky_player():
    assert D.depth <= 70
    assert D.height >= D.depth * 1.5


def test_coarse_print_dimensions():
    assert (
        min(
            D.wall,
            D.lip_thickness,
            D.pocket_back_wall,
            D.reader_rail_wall,
            D.key_plate_thickness,
            D.spacer_wall,
            D.switch_seat_thickness,
            D.clip_thickness,
            D.tag_cover,
            D.led_wall,
            D.usb_tunnel_wall,
            D.weight_tray_wall,
            D.ledge_rib_width,
        )
        >= 1.2
    )
    assert (
        min(
            D.wall - D.dot_depth,
            D.inlay_depth,
            D.relief,
            D.key_symbol_height,
        )
        >= 0.8 - 1e-8
    )
    assert (
        min(
            D.key_slot_width,
            D.dot_diameter,
            D.dot_pitch - D.dot_diameter,
            D.reel_diameter * (0.33 - 0.25),
            D.lead_slot,
        )
        >= 1
    )
    assert (
        min(
            D.lip_clearance,
            D.carrier_groove_clearance,
            D.reader_clearance,
            D.switch_clearance,
            D.key_hole_clearance,
            D.jack_clearance,
            D.tag_clearance,
        )
        >= 0.2
    )
    assert D.key_width + 2 * D.key_hole_clearance <= 30
    assert D.label_height <= 30
    assert D.shoe_bottom - D.cassette_edge_radius >= 1.2
    assert D.shoe_height - D.shoe_bottom >= 1
    assert D.clip_clearance >= 0.2


def test_switches_seat_with_leads_accessible_below(items):
    tray = items["switch_tray"].shape
    for i, _x in enumerate(D.key_xs):
        switch = items[f"switch_{i}"].shape
        assert switch.distance_to(tray) < 0.001
        assert pytest.approx(D.key_plate_bottom_z - D.switch_gap) == switch.bounding_box().max.Z
        assert D.switch_seat_bottom_z - 1.5 > switch.bounding_box().min.Z
        assert _overlap(Pos(0, 0, -0.2) * switch, tray) > 10
        assert _overlap(Pos(0.7, 0, 0) * switch, tray) > 0
        assert _overlap(Pos(0, 0, 0.2) * switch, tray) < 0.001


def test_slot_roof_prints_continuously_from_back(items):
    w = D.pocket_inner_width / 2
    roof = block(
        D.cassette_x - w, D.cassette_x + w, D.pocket_back_y, D.seam_y, D.under_top_z, D.height
    )
    assert _overlap(roof, items["body"].shape) == pytest.approx(roof.volume)


@pytest.mark.parametrize("owner", PRINTED)
def test_registered_print_on_bed(items, tmp_path, owner):
    from collections import Counter
    from xml.etree import ElementTree as ET
    from zipfile import ZipFile

    from jukebox.printing import CORE, MATERIALS, export_print

    path = tmp_path / f"{owner}.3mf"
    export_print(path, owner, list(items.values()))
    with ZipFile(path) as archive:
        model = ET.fromstring(archive.read("3D/3dmodel.model"))
        config = ET.fromstring(archive.read("Metadata/model_settings.config"))
    ns = {"": CORE}
    [build] = model.findall("build/item", ns)
    objects = {obj.get("id"): obj for obj in model.findall("resources/object", ns)}
    root = objects.pop(build.get("objectid"))
    assert root.get("name") == owner
    assert {c.get("objectid") for c in root.findall("components/component", ns)} == objects.keys()
    expected = [i for i in items.values() if i.name == owner or i.fused_to == owner]
    palette = model.findall("resources/basematerials/base", ns)
    assert len(MATERIALS) <= 8
    area = 0
    for item, obj, part in zip(
        expected, objects.values(), config.findall("object/part"), strict=True
    ):
        assert obj.get("pid") == "1"
        slot = int(obj.get("pindex"))
        assert palette[slot].get("displaycolor") == item.color
        assert palette[slot].get("name") == MATERIALS[item.color]
        assert obj.get("name") == f"{item.name} - {MATERIALS[item.color]}"
        assert part.get("id") == obj.get("id")
        assert part.find("metadata[@key='extruder']").get("value") == str(slot + 1)
        points = [
            tuple(float(v.get(k)) for k in "xyz") for v in obj.findall("mesh/vertices/vertex", ns)
        ]
        assert min(p[2] for p in points) >= -0.00001
        edges = Counter()
        for tri in obj.findall("mesh/triangles/triangle", ns):
            i, j, k = (tri.get(key) for key in ("v1", "v2", "v3"))
            edges.update(((i, j), (j, k), (k, i)))
            a, b, c = (points[int(tri.get(k))] for k in ("v1", "v2", "v3"))
            if max(a[2], b[2], c[2]) < 0.00001:
                area += abs((b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])) / 2
        assert edges and all(n == 1 and edges[b, a] == 1 for (a, b), n in edges.items())
    assert area > 100
