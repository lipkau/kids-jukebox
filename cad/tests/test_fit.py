"""Fit and safety checks on concept A. Each test names the requirement it guards."""

from itertools import combinations

import pytest
from build123d import Part, Pos

from jukebox import vitamins
from jukebox.assembly import Item, assemble
from jukebox.dims import DIMS as D
from jukebox.parts import OUTSIDE, PRINTED, block, post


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


def test_cassette_slides_through_well(items):
    assert 0.8 <= D.pocket_gap - D.cassette_depth <= 2
    assert D.pocket_inner_width - D.cassette_width >= 1.2
    half = D.cassette_width / 2 + 0.5
    sweep = block(
        D.cassette_x - half,
        D.cassette_x + half,
        D.cassette_front_y - 0.4,
        D.cassette_back_y + 0.4,
        D.ledge_z,
        D.height + D.cassette_height,
    )
    for name in ("front", "reader_carrier", "body"):
        assert _overlap(sweep, items[name].shape) < 0.01


def test_sealed_tag(items):
    tape = items["cassette"].shape + items["cassette_back"].shape
    assert len(tape.solids()) == 1
    assert len(tape.shells()) == 2
    assert max(tape.shells(), key=lambda shell: shell.area).distance_to(items["tag"].shape) >= 0.99


def test_picture_visible(items):
    assert (
        _overlap(Pos(0, -D.pocket_front_y, 0) * items["picture"].shape, items["front"].shape) < 0.01
    )
    assert D.label_width > D.small_parts_depth


def test_grille_is_blind(items):
    r = D.grille_radius
    probe = block(
        D.deck_x - r, D.deck_x + r, D.grille_depth, D.wall, D.grille_z - r, D.grille_z + r
    )
    assert _overlap(probe, items["front"].shape) == pytest.approx(probe.volume)


def test_the_cassette_can_be_gripped(items):
    cassette_top = items["cassette"].shape.bounding_box().max.Z
    # What sticks out, plus the finger notch in front of it.
    assert cassette_top - D.height >= 10.0
    assert cassette_top - D.window_top_z >= 15.0
    assert D.finger_notch_width >= 20.0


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
    shown = (
        D.window_width * (D.window_top_z - D.window_bottom_z)
        + D.cassette_width * D.cassette_protrusion
    )
    assert shown / (D.cassette_width * D.cassette_height) >= 0.6


def test_the_slot_has_no_knife_edge_at_the_front(items):
    # Just under the top surface, away from the finger notch: frame material in front of the slot.
    x = D.cassette_x + D.finger_notch_width / 2 + 10
    probe = block(
        x - 0.5, x + 0.5, D.window_face_y - 5, D.pocket_front_y, D.height - 0.6, D.height - 0.4
    )
    land = probe & items["front"].shape
    assert land.solids()
    assert land.bounding_box().size.Y >= 1.0


def test_crumbs_fall_through_the_ledge_and_out_of_the_base(items):
    gap_x = (
        D.cassette_x - D.pocket_inner_width / 2 + D.ledge_rib_pitch
    )  # between the first two ribs
    probe = block(
        gap_x - 1, gap_x + 1, D.pocket_front_y + 0.2, D.pocket_back_y - 0.2, -5, D.ledge_z + 1
    )
    for name in ("front", "reader_carrier", "base", "sole", "key_bed", "body"):
        assert _overlap(probe, items[name].shape) < 0.01, name


def test_the_reader_antenna_sits_close_behind_the_cassette():
    # Push the cassette all the way forward.
    assert D.reader_front_y - D.pocket_front_y - D.cassette_depth + D.back_skin <= 5.0


def test_the_antenna_faces_the_middle_of_the_cassette():
    assert D.tag_z == pytest.approx((D.reader_top_z + D.reader_bottom_z) / 2)
    cassette_middle = D.cassette_bottom_z + D.cassette_height / 2
    reader_middle = (D.reader_top_z + D.reader_bottom_z) / 2
    assert abs(cassette_middle - reader_middle) <= 10.0
    tag_radius = 12.5  # a 25 mm round tag
    assert D.reader_top_z >= cassette_middle + tag_radius - 1.0
    assert D.reader_width <= D.cassette_width - 2 * D.window_overlap


def test_no_metal_near_the_antenna(items):
    antenna = vitamins.reader_antenna(D)
    for item in items.values():
        if item.metal:
            assert item.shape.distance_to(antenna) >= D.metal_keepout, item.name


@pytest.mark.parametrize("name", [*OUTSIDE, "picture", "reader_carrier"])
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


def test_the_keys_are_big_and_cannot_be_pulled_out():
    assert D.key_width >= 30.0
    # The tongue under each key is wider than the hole it pokes through.
    assert D.key_tongue_width > D.key_width + 2 * D.key_hole_clearance


@pytest.mark.parametrize("x", D.key_xs)
def test_each_key_stands_proud_with_its_raised_symbol(items, x):
    plate = Pos(-D.deck_x, 0, 0) * items["key_plate"].shape
    cap = plate & block(x - 16, x + 16, D.key_y - 16, D.key_y + 16, D.height, D.height + 10)
    assert D.height + D.key_proud + D.key_symbol_height - 0.01 <= cap.bounding_box().max.Z


def test_the_stops_let_the_switch_click_but_take_a_slammed_key():
    lever = (D.key_hinge_y - D.key_y) / (D.key_hinge_y - D.key_tongue_front_y)
    cap_travel = D.key_stop_gap * lever
    needed = D.switch_gap + D.switch_travel
    assert needed + 0.1 <= cap_travel <= needed + 0.6


def test_the_weight_is_shut_in(items):
    weight = items["weight"].shape.bounding_box()
    lid = items["weight_lid"].shape.bounding_box()
    assert 0 <= lid.min.Z - weight.max.Z <= 0.5
    assert lid.min.X <= weight.min.X and lid.max.X >= weight.max.X
    assert lid.min.Y <= weight.min.Y and lid.max.Y >= weight.max.Y


def test_the_cable_clamp_grips_the_cable():
    assert 0.2 <= D.cable_squeeze <= 0.8


def test_the_cable_leaves_through_the_back(items):
    body = items["body"].shape
    cable = items["cable"].shape
    assert D.depth < cable.bounding_box().max.Y
    assert _overlap(cable, body) < 0.01


@pytest.mark.parametrize(
    ("owner", "seam", "reach"),
    [("body", D.body_front_y, -1)],
)
def test_lips_reach_across_the_seams(items, owner, seam, reach):
    side = D.width / 2 - D.wall - D.lip_clearance - D.lip_thickness / 2
    y = seam + reach * D.lip_length / 2
    # The full thickness of the lip, part way up the side wall.
    probe = block(side - 0.5, side + 0.5, y - 0.2, y + 0.2, 25, 26)
    assert _overlap(probe, items[owner].shape) == pytest.approx(0.4, rel=0.01)


def test_handle_is_closed_behind_indent(items):
    half = D.handle_recess_width / 2
    web = block(-half, half, D.depth - D.wall, D.depth, D.height, D.height + D.handle_recess_height)
    assert _overlap(web, items["body"].shape) == pytest.approx(web.volume)


def test_pilots_stay_open_where_the_well_meets_a_boss(items):
    for name, locations in D.boss_positions.items():
        for x, y in locations:
            pilot = post(x, y, D.base_thickness, D.screw_length, D.screw_diameter * 0.8)
            assert _overlap(pilot, items[name].shape) < 0.01


def test_slim_player_with_keys_on_the_roof():
    assert D.depth <= 70
    assert D.key_plate_top_z == D.height - 2 * D.wall
    assert D.deck_x + max(D.key_xs) + D.key_width / 2 < D.cassette_x - D.pocket_inner_width / 2
