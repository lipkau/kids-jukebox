"""Mechanical tests for the populated, horizontal deck. No inferred child certification."""

import math
import re
from dataclasses import replace
from itertools import combinations
from math import cos, radians, sin
from struct import iter_unpack
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import lib3mf
import pytest
from build123d import Align, Axis, Box, Cone, Cylinder, Plane, Pos, Rot, export_stl, section

from sundae import led, player, seat, transport
from sundae.build import export_part, hardware_parts, on_bed, printed
from sundae.dims import SIZE
from sundae.hardware import reader
from sundae.parts import COLOURS, PRINTS
from sundae.player import mat_recesses
from sundae.printing import PAUSE_FILE, export_3mf, snap_stl_zeros
from sundae.shapes import pin

# The cassette detent cams run in a clearance groove.
PRESS_FITS = []
# Designed interference per press-fit pair.
PRESS_FIT_MAX = {}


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
        if name in {"cover", "tray", "surround", "cassette", "floor", *SIZE.keys}:
            bed = on_bed(name, p).bounding_box()
            assert abs(bed.min.Z) < 1e-5
            assert max(bed.size.X, bed.size.Y) <= 200
            if bed.size.X <= (31.7**2 + 57**2) ** 0.5:
                disc = pin(SIZE.keys[name], SIZE.key_y, SIZE.key_bottom + 0.1, 34, 1)
                assert overlap(p, disc) == pytest.approx(disc.volume)
    conflicts = []
    for first, second in combinations(parts, 2):
        if {first, second} in PRESS_FITS:
            # the noses are meant to press the film; see test_stack_clamps_under_the_noses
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


def test_led_route_to_controller(parts):
    d = SIZE
    route = led.board_route(d)
    assert len(route.solids()) == 1
    assert d.esp_y - d.esp_l / 2 < route.bounding_box().max.Y
    for name, part in parts.items():
        assert overlap(route, part) < 1e-5, name


def test_retention_and_stops(parts):
    d = SIZE
    for name in d.keys:
        cap = parts[name]
        assert overlap(Pos(0, 0, 0.5) * cap, parts["cover"]) > 1
        down = Pos(0, 0, -d.travel) * cap
        for other in ("tray", "cover", "key_deck"):
            assert overlap(down, parts[other]) < 1e-5
        assert overlap(Pos(0, 0, -0.1) * down, parts["key_deck"]) > 1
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


def test_button_prints_column_top_down():
    from build123d import Rot

    from sundae.parts import PRINTS

    assert PRINTS["seat_shoe_button"].flipped
    bed = Rot(180, 0, 0) * seat.button(SIZE)
    bed = Pos(0, 0, -bed.bounding_box().min.Z) * bed
    # Bed face is the solid column top, not the open cross socket.
    assert overlap(Pos(0, -SIZE.contact_y, 0.1) * Box(2, 2, 0.2), bed) > 0.5


def test_single_shoe_switch_and_captive_button(parts):
    d = SIZE
    assert {name for name in parts if name.startswith("mx_seat_")} == {"mx_seat_shoe"}
    button = parts["seat_shoe_button"]
    frame = parts["seat_frame"]
    shoe_bottom = d.seat - d.shoe
    rest_top = shoe_bottom + d.seat_stroke
    # The exported cap is the seated state; the stem spring holds it one
    # stroke higher at rest (see the lift loop below).
    assert pytest.approx(shoe_bottom) == button.bounding_box().max.Z
    assert d.actuation < d.seat_stroke < d.mx_rest - d.mx_housing
    for lift in (0, d.seat_stroke - d.actuation, d.seat_stroke):
        raised = Pos(0, 0, lift) * button
        switch = seat.switch(d, lift)
        # Seated the collar only touches the slab underside; any lift makes
        # the collar bite the slab - that interference is the retention snap.
        if lift == 0:
            assert overlap(raised, parts["floor"]) < 1e-5
        # The cross socket grips the stem with 0.2 mm side clearance at every
        # lift: engaged, free, and the stem top stays below the socket ceiling.
        assert overlap(raised, switch) < 1e-5
        assert raised.distance_to(switch) < 0.25
    # The exported cap is seated: its top face meets the shoe bottom.
    assert button.distance_to(parts["shoe"]) < 1e-5
    assert overlap(button, parts["shoe"]) < 1e-5
    # Seated: the ring lands exactly on the housing top (hard stroke stop at
    # seat_stroke); at rest it floats the stroke above it.
    assert button.distance_to(sw0 := seat.switch(d)) < 1e-5
    rest_bottom = (Pos(0, 0, d.seat_stroke) * button).bounding_box().min.Z
    assert sw0.bounding_box().max.Z - d.mx_housing + 2 < rest_bottom
    # Past full press the finger ring bites the housing top: hard stroke stop.
    assert overlap(Pos(0, 0, -0.6) * button, seat.switch(d, d.seat_stroke)) > 0.1
    # The shoulder stays below the floor window: the button cannot be pulled
    # out upwards, and inserts from underneath through the window.
    # Pull-up blocked: the snap collar top meets the slab bottom, and its OD
    # exceeds the window by 0.2 per side (that interference is the snap), so
    # insertion is a compression fit and not testable in the seated state.
    assert overlap(Pos(0, 0, 0.2) * button, parts["floor"]) > 0.1
    collar = button & (Pos(0, d.contact_y, 25.0) * Box(20, 20, 0.2))
    collar_d = collar.bounding_box().max.X - collar.bounding_box().min.X
    assert 12.2 < collar_d < 12.6
    # Clamp stack: flange on the socket shelf, frame on the flange, bosses
    # under the frame; every interface is face contact with zero overlap.
    sw = seat.switch(d)
    assert overlap(sw, parts["tray"]) < 1e-5
    assert sw.distance_to(parts["tray"]) < 1e-5
    assert overlap(sw, frame) < 1e-5
    assert sw.distance_to(frame) < 1e-5
    assert overlap(frame, parts["tray"]) < 1e-5
    assert frame.distance_to(parts["tray"]) < 1e-5
    assert overlap(frame, parts["floor"]) < 1e-5
    # Pressing the frame binds it on the shelf; lifting it is resisted by the
    # screws, and the guides stop it from popping out past the frame top.
    assert overlap(Pos(0, 0, -0.2) * frame, sw) > 0.1
    assert overlap(Pos(0, 0, 0.4) * frame, parts["floor"]) > 0.1
    # The switch is laterally captive in the socket bore.
    for dx, dy in ((0.4, 0), (-0.4, 0), (0, 0.4), (0, -0.4)):
        assert overlap(Pos(dx, dy, 0) * seat.switch(d, d.seat_stroke), parts["tray"]) > 0.1
    # Screw geometry: countersink clear through the frame; pilot void in the
    # boss with material left under the insert.
    for sx in (-1, 1):
        assert overlap(Pos(sx * seat.SCREW_X, d.contact_y, 15.8) * Box(1, 1, 1), frame) < 1e-5
        void = Pos(sx * seat.SCREW_X, d.contact_y, 10.0) * Box(1, 1, 1)
        assert overlap(void, parts["tray"]) < 1e-5
        assert overlap(Pos(sx * seat.SCREW_X, d.contact_y, 6.0) * Box(1, 1, 1), parts["tray"]) > 0.5
        # A full M3x8 countersunk head sits flush: cone from 3.0 down to 1.5
        # over 1.25 mm, top at the frame surface; shank clears the pilot.
        head = Pos(sx * seat.SCREW_X, d.contact_y, 12.35) * Cone(
            1.5, 3.0, 1.25, align=(Align.CENTER, Align.CENTER, Align.MIN)
        )
        assert overlap(head, frame) < 1e-5
        assert overlap(pin(sx * seat.SCREW_X, d.contact_y, 7.6, 3.0, 4.75), parts["tray"]) < 1e-5
        # The countersink reaches the top face (a buried cone would fail here).
        ring = Pos(sx * seat.SCREW_X + 2.4, d.contact_y, 13.5) * Box(0.4, 0.4, 0.2)
        assert overlap(ring, frame) < 1e-5
        # Leads leave through the channel towards the keys, clear of the socket.
        for lx in (-1.5, 1.5):
            lead = Pos(lx, 3.5, 8.0) * Rot(90, 0, 0) * Cylinder(0.6, 6)
            assert overlap(lead, parts["tray"]) < 1e-5
    assert overlap(Pos(0, 3.5, 8.0) * Box(2, 2, 2), parts["tray"]) < 1e-5
    assert overlap(Pos(0, 3.5, 10.5) * Box(2, 2, 1), parts["tray"]) > 0.9
    assert rest_top < d.seat


def test_floor_collar_is_stiff_and_buttressed(parts):
    d = SIZE
    floor = parts["floor"]
    z0 = d.seat - d.liner_floor - d.shoe - d.trench_gap
    # Collar walls: 5 mm at the ends, 4 mm at the front (tray relieved),
    # 2 mm at the rear (reader board behind).
    assert overlap(Pos(42, d.tape_y + d.shoe_y, z0 + 4) * Box(1, 1, 1), floor) > 0.9
    # Front wall doubling: material where the old 2 mm wall had none.
    assert overlap(Pos(0, d.tape_y + d.shoe_y - 11.5, z0 + 4) * Box(1, 1, 1), floor) > 0.9
    # Rear wall stays 2 mm (reader board behind): present, then clear outside.
    assert overlap(Pos(0, d.tape_y + d.shoe_y + 9.5, z0 + 4) * Box(1, 1, 1), floor) > 0.9
    assert overlap(Pos(0, d.tape_y + d.shoe_y + 11.5, z0 + 4) * Box(1, 1, 1), floor) < 1e-5
    # Guide rails doubled (3.6 mm) and gusseted on the outer face, both sides.
    assert overlap(Pos(11.5, d.contact_y, 15) * Box(1, 1, 1), floor) > 0.9
    for sx in (-1, 1):
        assert overlap(Pos(sx * 13.5, d.contact_y, z0 - 0.8) * Box(1, 1, 1), floor) > 0.9
        assert overlap(Pos(sx * 13.5, d.contact_y, z0 - 8.8) * Box(1, 1, 1), floor) < 1e-5
        # centred on the rail: nothing beyond its y extent
        assert overlap(Pos(sx * 13.5, d.contact_y + 8, z0 - 0.8) * Box(1, 1, 1), floor) < 1e-5


def test_shoe_lead_in_and_straight_guides(parts):
    d = SIZE
    shoe, floor = parts["shoe"], parts["floor"]
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        for lift, offset, blocked in ((d.shoe - 0.5, 2.5, False), (3, 0.6, True), (0, 0.45, False)):
            shift = Pos(dx * offset, dy * offset, lift)
            assert (overlap(shift * shoe, floor) > 1e-5) == blocked
    assert d.shoe - d.shoe_lead - d.trench_lead > 5
    assert d.shoe_w > math.hypot(31.7, 57)


def test_one_mm_edge_or_corner_lift_cannot_make_nominal_contact(parts):
    d = SIZE
    # Rotate the rigid shoe about the opposite edge of the cassette's flat underside.
    # The 1.6 mm bottom round keeps the pivot inboard of the outside wall.
    button = Pos(0, 0, d.seat_stroke - d.actuation) * parts["seat_shoe_button"]
    for dx, dy in ((1, 0), (0, 1), (1, 1), (1, -1)):
        for sign in (-1, 1):
            x = sign * dx * (d.tape_w / 2 - 1.6)
            y = sign * dy * (d.tape_d / 2 - 1.6)
            axis = Axis((-x, d.tape_y - y, d.seat), (y, -x, 0))
            angle = math.degrees(math.asin(1 / (2 * math.hypot(x, y))))
            tilted = parts["shoe"].rotate(axis, angle)
            assert tilted.distance_to(button) > 0.01, (x, y)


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
    # At 3 mm proud, the reversed shoe still hits the floor. Upside down it is
    # the deck itself that must hit the tray's rigid stops, both end over end.
    centre = Pos(0, d.tape_y, d.seat + d.tape_h / 2)
    raised = Pos(0, 0, 3) * centre
    # The shoe keys the orientation; it travels with the cassette once fitted.
    loaded = parts["cassette"].fuse(parts["shoe"])
    backwards = raised * Rot(0, 0, 180) * centre.inverse() * loaded
    assert overlap(backwards, parts["floor"]) > 1
    for flip in (Rot(180, 0, 0), Rot(0, 180, 0)):
        inverted = raised * flip * centre.inverse() * parts["cassette"]
        for side in (-1, 1):
            area = Pos(side * d.stop_x, d.tape_y + d.stop_y, d.seat + 2.1) * Box(8, 8, 4.2)
            assert overlap(inverted, parts["tray"] & area) > 0.1


def test_cassette_stops_cannot_come_out_through_the_floor(parts):
    d = SIZE
    for side in (-1, 1):
        area = Pos(side * d.stop_x, d.tape_y + d.stop_y, d.seat - 2) * Box(12, 12, 16)
        post = parts["tray"] & area
        assert overlap(post, parts["floor"]) < 1e-5
        # Even if a post snapped off at its foot, its body would not pass the slot.
        assert overlap(Pos(0, 0, 1) * post, parts["floor"]) > 10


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


def test_guide_noses_hold_the_cover_with_tenth_clearance(parts):
    """The six registration noses above the seam guide the cover skirt inner
    face with 0.1 mm per side instead of the old 0.28 mm wobble."""
    d = SIZE
    tray, cover = parts["tray"], parts["cover"]
    z = d.split + 1.0
    for x, y, sx, sy in (
        (94.69, 0, 1, 0),
        (-94.69, 0, -1, 0),
        (53, 79.70, 0, 1),
        (-53, 79.70, 0, 1),
        (53, -79.70, 0, -1),
        (-53, -79.70, 0, -1),
    ):
        inner = Pos(x - sx * 0.07, y - sy * 0.07, z) * Box(0.06, 0.06, 1.0)
        assert overlap(inner, tray) == pytest.approx(inner.volume)
        gap = Pos(x + sx * 0.045, y + sy * 0.045, z) * Box(0.06, 0.06, 1.0)
        assert overlap(gap, tray) == pytest.approx(0)
        assert overlap(gap, cover) == pytest.approx(0)
        outer = Pos(x + sx * 0.15, y + sy * 0.15, z) * Box(0.06, 0.06, 1.0)
        assert overlap(outer, cover) == pytest.approx(outer.volume)


def test_reader_pedestals_take_an_m3_insert(parts):
    """The pedestal top is a flush seat for a heat-set insert, open upwards."""
    d = SIZE
    for x, y in d.reader_holes:
        bore = Pos(x, y, d.reader_z - 3.0) * Box(2.8, 2.8, 0.4)
        assert overlap(bore, parts["tray"]) == pytest.approx(0)
        wall = Pos(x + 2.6, y, d.reader_z - 3.0) * Box(0.6, 0.6, 0.4)
        assert overlap(wall, parts["tray"]) == pytest.approx(wall.volume)
        tip = d.reader_z + d.board - d.reader_screw_len
        void = Pos(x, y, tip + 0.6) * Box(2.8, 2.8, 0.4)
        assert overlap(void, parts["tray"]) == pytest.approx(0)
        floor_of_bore = Pos(x, y, tip - 0.6) * Box(2.8, 2.8, 0.4)
        assert overlap(floor_of_bore, parts["tray"]) == pytest.approx(floor_of_bore.volume)


def test_reader_pedestals_are_braced(parts):
    d = SIZE
    for x, y in d.reader_holes:
        side = 1 if x > 0 else -1
        # A broad foot under the shoulder and a continuous web into the nearest pier.
        base = Pos(x, y, d.floor + 4) * Box(12, 12, 10)
        brace_y = min(d.pier_ends, key=lambda p: abs(p[1] - y))[1]
        web = Pos(side * 22, brace_y, d.floor + 4) * Box(14, 3, 10)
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
    for i in range(len(transport.connectors(d))):
        plug = parts[f"connector_{i}"].bounding_box()
        cx, cy = plug.center().X, plug.center().Y
        strap = Pos(cx, cy, d.floor + 1.1) * Box(2.6, 12, 1.4)
        assert overlap(strap, parts["tray"]) < 1e-5
        assert overlap(Pos(0, 0, 2) * strap, parts["tray"]) > 1
    for x in d.keys.values():
        # Both wire exits must be open all the way up to the removable deck.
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
    # A tag stuck to the pocket floor lies below the last layer printed before the pause.
    assert d.sticker_skin + d.sticker_thickness < d.pause - 0.05 <= pocket.max.Z - d.seat
    assert d.sticker_skin >= 2 and d.liner_floor >= 2
    # The skin and the finished pocket wall must both land on the 0.2 mm layer grid.
    for z in (d.sticker_skin, d.sticker_skin + d.sticker_depth):
        assert z / 0.2 == pytest.approx(round(z / 0.2))
    assert d.tape_h - d.sink >= 7
    assert overlap(Pos(0, 0, d.sink + d.shoe + 0.2) * tape, parts["surround"]) < 1e-5
    assert overlap(Pos(0, 0, 0.1) * parts["surround"], parts["cover"]) > 1
    assert overlap(Pos(0, 0, -0.1) * parts["floor"], parts["tray"]) > 1


def test_recess_clamps_a_stack(d=SIZE):
    assert d.recess_depth == pytest.approx(1.0)
    # the 45-degree ramps reach recess_depth at the deck, so the opening is
    # narrower than the film stack and the noses catch it
    opening = d.window_d - 2 * d.recess_depth
    assert opening < d.window_d - 0.4


def test_stack_clamps_under_the_noses(parts):
    pouch, cassette = parts["label_pouch"], parts["cassette"]
    assert overlap(pouch, cassette) < 1e-5  # the pouch drops in cleanly
    raised = Pos(0, 0, 0.4) * pouch  # a toddler pulls
    # the wedge roots at the recess floor, so the catch grows with the lift
    assert overlap(raised, cassette) > 2  # six noses engage the pouch edge


def test_noses_slope_at_45(parts):
    # every nose carries exactly one 45-degree underside, printable bare
    from sundae.tape import cassette_layers

    _, _, noses = cassette_layers(SIZE)
    assert len(noses) == 6
    for nose in noses:
        ramps = [
            f
            for f in nose.faces()
            if abs(f.normal_at().Y) > 1e-6
            and abs(abs(f.normal_at().Z) - abs(f.normal_at().Y)) < 1e-6
        ]
        assert len(ramps) == 1, "each nose needs one 45-degree ramp"


def test_cover_exports_two_volumes_with_the_nose_on_tool_2(tmp_path, parts):
    """The cover carries its USB cable guide as a second volume in the tray colour."""
    export_part(parts["cover"], "cover", tmp_path / "cover.stl", tmp_path / "cover.step", tmp_path)
    with ZipFile(tmp_path / "cover.3mf") as archive:
        config = ET.fromstring(archive.read("Metadata/Slic3r_PE_model.config"))
    extruders = [
        v.find("metadata[@key='extruder']").get("value") for v in config.findall("object/volume")
    ]
    assert extruders == [str(tool) for tool in PRINTS["cover"].tools] == ["4", "2"]


def test_seam_edges_are_square_and_the_back_wall_is_closed(parts):
    d = SIZE
    y = d.depth / 2 - d.wall / 2
    # Square tray top rim: material reaches the outer face right up to the seam.
    col = Pos(30, d.depth / 2 - 0.15, d.split) * Box(0.3, 0.3, 2)
    assert d.split - 0.1 < (col & parts["tray"]).bounding_box().max.Z
    # Square cover skirt edge: it starts exactly at the seam, no round-over.
    col = Pos(30, d.depth / 2 - 0.15, d.split) * Box(0.3, 0.3, 2)
    assert d.split + 0.1 > (col & parts["cover"]).bounding_box().min.Z
    # The back-wall centre is solid wall now: the jack window is gone.
    for x in (-6, 6):
        probe = Pos(x, y, 14) * Box(2, d.wall - 0.4, 2)
        assert overlap(probe, parts["tray"]) > probe.volume - 1e-6


def test_cover_ribs_back_the_blue_nose(parts):
    d = SIZE
    y_in = d.depth / 2 - d.wall
    from sundae.player import nose_stubs, usb_cable_z, usb_nose

    base = usb_cable_z(d)
    proud = d.usb_rib_proud
    stub_top = base + 13.0
    blue = usb_nose(d) + nose_stubs(d)
    # Nose plus lower stubs are one merged blue object ending at the seam.
    assert len(blue.solids()) == 1
    assert abs(blue.bounding_box().max.Z - d.split) < 1e-6
    # The body volume stops at the seam too: one colour change, no overlap.
    assert overlap(blue, parts["cover"]) < 1e-6
    for s in (-1, 1):
        x = s * (d.usb_nose_w / 2 - d.usb_rib_w / 2)
        # Lower stub solid behind the nose edge, merged with the nose.
        core = Pos(x, y_in - proud / 2, (base + 1 + d.split - proud - 1) / 2) * Box(
            d.usb_rib_w - 1.0, proud - 1.0, d.split - proud - base - 2
        )
        assert overlap(core, blue) > core.volume - 1e-6
        # Straight through, flush with the red counterpart at the seam:
        # no wedge, the stub keeps full section right up to the seam.
        low = Pos(x, y_in - proud + 0.2, d.split - 0.3) * Box(2, 0.3, 0.3)
        high = Pos(x, y_in - proud + 0.2, d.split - proud - 0.3) * Box(2, 0.3, 0.3)
        assert overlap(low, blue) > 0.9 * low.volume
        assert overlap(high, blue) > 0.9 * high.volume
        # Upper stub on the body: solid from the seam up, wedge at its free end.
        upper = Pos(x, y_in - proud / 2 + 0.15, (d.split + 1 + stub_top - proud - 1) / 2) * Box(
            d.usb_rib_w - 1.0, proud - 1.0, stub_top - proud - d.split - 2
        )
        assert overlap(upper, parts["cover"]) > upper.volume - 1e-6
        low = Pos(x, y_in - proud + 0.2, stub_top - 0.3) * Box(2, 0.3, 0.3)
        high = Pos(x, y_in - proud + 0.2, stub_top - proud - 0.3) * Box(2, 0.3, 0.3)
        assert overlap(low, parts["cover"]) < overlap(high, parts["cover"])
        # The surround tab band stays clear.
        tab = Pos(x, y_in - 1.3, 38) * Box(2, 0.6, 4)
        assert overlap(tab, parts["cover"]) < 1e-6


def test_reinforcement_towers_flank_the_usb_notch(parts):
    d = SIZE
    y_in = d.depth / 2 - d.wall
    for s in (-1, 1):
        x = s * (d.usb_slot_w / 2 + d.usb_rib_w * 1.5 + 0.4)
        # Solid tower across the whole pierced-wall height.
        core = Pos(x, y_in - d.usb_rib_proud / 2, (d.floor + d.split) / 2) * Box(
            d.usb_rib_w - 1.0, d.usb_rib_proud - 1.0, d.split - d.floor - 2
        )
        assert overlap(core, parts["tray"]) > core.volume - 1e-6
        # The cavity side of the tower stays clear.
        gap = Pos(x, y_in - d.usb_rib_proud - 0.6, 15) * Box(2, 0.6, 4)
        assert overlap(gap, parts["tray"]) < 1e-6
    # Towers do not invade the cable channel or the nose.
    cable = (
        Pos(d.usb_x, d.depth / 2 - d.wall / 2, player.usb_cable_z(d))
        * Rot(90, 0, 0)
        * Cylinder(2.0, 12)
    )
    assert overlap(cable, parts["tray"]) < 1e-5
    assert overlap(player.usb_nose(d), parts["tray"]) < 1e-5


def test_usb_cable_drops_into_the_notch_and_is_trapped_by_the_nose(parts):
    d = SIZE
    y = d.depth / 2 - d.wall / 2
    zc = player.usb_cable_z(d)
    cable = Pos(d.usb_x, y, zc) * Rot(90, 0, 0) * Cylinder(2.0, 12)
    # The round channel is clear through the wall for the seated cable.
    assert overlap(cable, parts["tray"]) < 1e-5
    nose = player.usb_nose(d)
    assert overlap(cable, nose) < 1e-5
    # The guide captures the cable vertically but leaves the jacket free to slide.
    for guide in (parts["tray"], nose):
        assert cable.distance_to(guide) == pytest.approx(0.3, abs=1e-5)
    # The seated nose and the tray wall do not interfere.
    assert overlap(nose, parts["tray"]) < 1e-5
    # The slot above the channel is open to the wall top: the cable drops in.
    slot = Pos(d.usb_x, y, zc + 3.4) * Box(d.usb_slot_w - 1.0, d.wall + 2, 3)
    assert overlap(slot, parts["tray"]) < 1e-5
    # The nose closes the channel from above; the cable cannot lift past it.
    assert overlap(Pos(0, 0, 0.5) * cable, nose) > 0.05
    # And the tray channel seat catches a drop.
    assert overlap(Pos(0, 0, -0.5) * cable, parts["tray"]) > 0.05
    # The nose is part of the cover solid, fused into the skirt.
    assert len(nose.solids()) == 1 and len((parts["cover"] + nose).solids()) == 1


@pytest.mark.parametrize(("name", "last_open"), [("cassette", 3.0)])
def test_3mf_stores_the_insert_pause(tmp_path, parts, name, last_open):
    # The real export path: two volumes plus the sticker pause.
    export_part(parts[name], name, tmp_path / f"{name}.stl", tmp_path / f"{name}.step", tmp_path)
    with ZipFile(tmp_path / f"{name}.3mf") as archive:
        code = ET.fromstring(archive.read(PAUSE_FILE[1:])).find("code")
        config = ET.fromstring(archive.read("Metadata/Slic3r_PE_model.config"))
        # Line endings vary by writer; the metadata text is the same document.
        header = archive.read("3D/3dmodel.model")[:1024].decode().replace("\r\n", "\n")
    # The cassette is two volumes on its own tools, not one recoloured solid.
    extruders = [
        v.find("metadata[@key='extruder']").get("value") for v in config.findall("object/volume")
    ]
    assert extruders == [str(tool) for tool in PRINTS[name].tools]
    # PrusaSlicer pauses before the first layer at or above print_z.
    assert code.get("type") == "1"
    for layer in (0.1, 0.15, 0.2, 0.25):
        first = layer * math.ceil(float(code.get("print_z")) / layer - 1e-6)
        assert last_open < first <= last_open + layer + 1e-6
    # Only a 3MF that PrusaSlicer recognises as a project loads the pause.
    # The deterministic XML writer keeps the model on one line; match anywhere.
    assert re.search(r'<metadata name="Application">PrusaSlicer-[^<]*</metadata>', header)


def test_cover_ribs_clear_solder_rows(parts):
    d = SIZE
    for side in (-1, 1):
        # Probe the 1.7 mm pad strip at either limit of the PCB pocket.
        for shift in (-0.3, 0.3):
            x = d.esp_x + side * 12.7 + shift
            strip = Pos(x, d.esp_y, d.esp_z + d.board + 0.4) * Box(1.7, d.esp_l, 0.8)
            assert overlap(strip, parts["cover"]) < 1e-5
        # Both ends of each bare strip are held, so the board cannot rock out.
        for y in (d.esp_y - 17, d.esp_y + 13):
            z = d.esp_z + d.board + d.esp_gap + 0.2
            bearing = Pos(d.esp_x + side * 10.7, y, z) * Box(1, 6, 0.4)
            assert overlap(bearing, parts["cover"]) == pytest.approx(bearing.volume)


def test_boards_are_trapped(parts):
    d = SIZE
    for name, keeper in (("reader", "floor"), ("controller", "cover")):
        assert overlap(Pos(0, 0, 0.4) * parts[name], parts[keeper]) > 0.1
        assert overlap(Pos(0, 0, -0.4) * parts[name], parts["tray"]) > 0.1
        for x, y in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if name == "reader":
                # The screw shank, not the tray, centres the board: beyond the
                # play the board hole bites the shank.
                for hx, hy in d.reader_holes:
                    shank = pin(hx, hy, d.reader_z, 3.0, d.board)
                    assert overlap(Pos(1.4 * x, 1.4 * y, 0) * parts[name], shank) > 0.01
            else:
                assert overlap(Pos(1.4 * x, 1.4 * y, 0) * parts[name], parts["tray"]) > 0.01
    tag = parts["sticker"].bounding_box()
    assert tag.max.Z - parts["reader"].bounding_box().max.Z <= 5.61
    assert (
        abs(tag.center().Y - parts["reader"].bounding_box().center().Y) + d.sticker_d / 2
        < d.reader_d / 2
    )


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
            # The deck runs on between the keys, so the cap's own flange sets the reach.
            outer = far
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


@pytest.mark.parametrize("name", ["floor", "cassette"])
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


@pytest.mark.parametrize("hole", [3.4, 5])
def test_one_tray_holds_either_reader_board(parts, hole):
    d = replace(SIZE, reader_hole_d=hole)
    board = reader(d)
    # The M3 screw shank centres the board in its hole; play is the radial slack.
    play = (hole - 3.0) / 2
    centre = Pos(0, d.reader_y, 0)
    twist = math.degrees(play / math.hypot(13.9, 12.6))
    # Anywhere within its play the board is free, stays on its posts and stays trapped.
    for x, y, turn in (
        (0, 0, 0),
        (1, 0, 0),
        (-1, 0, 0),
        (0, 1, 0),
        (0, -1, 0),
        (0, 0, 1),
        (0, 0, -1),
    ):
        shift = Pos(x * (play - 0.02), y * (play - 0.02), 0)
        moved = shift * centre * Rot(0, 0, turn * twist * 0.98) * centre.inverse() * board
        assert overlap(moved, parts["tray"]) < 1e-5
        assert overlap(moved, parts["floor"]) < 1e-5
        assert overlap(Pos(0, 0, -0.4) * moved, parts["tray"]) > 0.1
        assert overlap(Pos(0, 0, 0.4) * moved, parts["floor"]) > 0.1
        # Beyond the play the screw shank (not the tray) takes over the
        # centring, so no tray interference is expected there any more.


def test_press_fits_bite_without_binding(parts):
    for pair in PRESS_FITS:
        a, b = (parts[name] for name in sorted(pair))
        assert 0 < overlap(a, b) < PRESS_FIT_MAX[frozenset(pair)], pair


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


def test_cable_inlet_is_rounded_for_the_leads():
    """The lead inlet gets fully round ends so the bundle bends gently."""
    d = SIZE
    inlet = transport._wire_path(d)[0]
    r = d.wire_slot / 2
    lo = inlet.bounding_box().min.Z
    hi = inlet.bounding_box().max.Z
    face = section(inlet, section_by=Plane.XY.offset((lo + hi) / 2))
    # Stadium along the 4.5 mm side: straight band plus two half discs.
    expected = (d.wire_width - 2 * r) * d.wire_slot + 3.141592653589793 * r * r
    assert face.area == pytest.approx(expected, abs=1e-6)


def test_inlet_flares_into_a_bellmouth_at_the_deck_top():
    """The top opening flares trumpet-like so the leads bend around a smooth radius."""
    d = SIZE
    inlet = transport._wire_path(d)[0]
    r = d.wire_slot / 2
    top = d.key_bottom - d.travel
    mid = (inlet.bounding_box().min.Z + top - r) / 2
    a_mid = section(inlet, section_by=Plane.XY.offset(mid)).area
    a_flare = section(inlet, section_by=Plane.XY.offset(top - 0.1)).area
    assert a_flare > a_mid + 1.0
    assert top < inlet.bounding_box().max.Z  # the cut stays open through the surface
