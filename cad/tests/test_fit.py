"""Fit and safety checks on concept A. Each test names the requirement it guards."""

from itertools import combinations

import pytest
from build123d import Part, Pos

from jukebox import vitamins
from jukebox.assembly import COLOURED, PRINTED, Item, assemble
from jukebox.dims import DIMS as D
from jukebox.parts import block, handle_screws, post, weight_lid_screws, weight_tray_top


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
    for name in ("front", "reader_carrier", "body", "handle", "bezel"):
        assert _overlap(body + lip, items[name].shape) < 0.01, name


def test_the_lip_is_a_grip_that_only_fits_above_the_slot(items):
    top = items["cassette"].shape.bounding_box().max.Z
    assert top - D.height >= D.lip_height
    # Upside down, the lip is too thick for the slot.
    assert D.cassette_thickness + D.lip_back > D.pocket_gap + 2.0
    # With the cassette in, the lip floats over the top: nothing under it to pinch on.
    assert D.lip_float >= 1.0


def test_the_back_clicks_in_for_good(items):
    shell = items["cassette"].shape
    back = items["cassette_back"].shape
    assert _overlap(shell, back) < 0.01
    # Pulled 0.5 mm outwards, the barbs bite into their grooves' square faces.
    assert _overlap(shell, Pos(0, 0.5, 0) * back) > 1.0
    # The hooks flex without yielding as they snap in, with a printing error to spare.
    assert D.hook_strain <= 0.02
    assert D.groove_clearance >= 0.2 and D.back_clearance >= 0.2


def test_the_tag_is_sealed_in_and_cannot_rattle_out(items):
    tape = items["cassette"].shape + items["cassette_face"].shape + items["cassette_back"].shape
    assert len(tape.solids()) == 1
    # One outside skin; the tag lies in the hollow inside it.
    outside = max(tape.shells(), key=lambda shell: shell.area)
    assert outside.distance_to(items["tag"].shape) >= 1.0
    # The tube from the face stops the tag before it can leave its ring.
    loose = D.tag_clearance
    assert D.tag_thickness + loose < D.tag_ring_height
    assert D.presser_diameter < D.tag_diameter < D.presser_diameter + 2 * 3.0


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
    for name in ("front", "reader_carrier", "base", "sole", "body"):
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


def test_the_handle_is_screwed_on_from_inside(items):
    for x, y in handle_screws(D):
        # Blind in the arch: solid plastic above the pilot's end.
        above = post(x, y, D.height + D.screw_length - 1.5, D.height + D.screw_length + 1, 3.0)
        assert _overlap(above, items["handle"].shape) == pytest.approx(above.volume, rel=0.01)
    heads = [
        i.shape.bounding_box()
        for i in items.values()
        if i.name.startswith("screw") and D.height < i.shape.bounding_box().max.Z
    ]
    assert len(heads) == len(handle_screws(D))
    assert all(D.under_top_z > box.min.Z for box in heads)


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
    lid = items["weight_lid"].shape.bounding_box()
    assert 0 <= lid.min.Z - weight.max.Z <= 0.5
    assert lid.min.X <= weight.min.X and lid.max.X >= weight.max.X
    assert lid.min.Y <= weight.min.Y and lid.max.Y >= weight.max.Y


def test_the_esp32_clips_in_and_stays(items):
    assert D.clip_strain <= 0.02
    assert D.clip_barb - 0.2 >= 0.5  # how far each barb reaches over the board
    # The clips stand free, so they can spring: nothing else of the base is within reach.
    base = items["base"].shape
    probe = block(
        D.esp_x0 + 3,
        D.esp_x0 + 7,
        D.esp_y - D.esp_width / 2 - 3.0,
        D.esp_y - D.esp_width / 2 - D.clip_thickness - 0.2,
        D.base_thickness + 1,
        D.esp_board_z,
    )
    assert _overlap(probe, base) < 0.01


def test_a_pull_on_the_cable_loads_the_shell(items):
    socket = items["usb_socket"].shape.bounding_box()
    assert abs(socket.max.Y - D.depth) < 0.01  # flush with the back
    # The flange is bigger than the opening, and sits right against the wall's inside.
    assert D.socket_flange_width > D.socket_nose_width + 10
    assert D.socket_flange_height > D.socket_nose_height + 4
    flange = block(
        D.socket_x - D.socket_flange_width / 2,
        D.socket_x + D.socket_flange_width / 2,
        D.back_inner_y,
        D.back_inner_y + 0.5,
        D.socket_z - D.socket_flange_height / 2,
        D.socket_z + D.socket_flange_height / 2,
    )
    assert _overlap(flange, items["body"].shape) > 0.5 * flange.volume


@pytest.mark.parametrize("owner,seam,reach", [("body", D.seam_y, -1)])
def test_lips_reach_across_the_seams(items, owner, seam, reach):
    side = D.width / 2 - D.wall - D.lip_clearance - D.lip_thickness / 2
    y = seam + reach * D.lip_length / 2
    # The full thickness of the lip, part way up the side wall.
    probe = block(side - 0.5, side + 0.5, y - 0.2, y + 0.2, 25, 26)
    assert _overlap(probe, items[owner].shape) == pytest.approx(0.4, rel=0.01)


def test_the_weight_lid_screws_find_open_pilots(items):
    top = weight_tray_top(D)
    for x, y in weight_lid_screws(D):
        mouth = post(x, y, top - 2, top + 0.1, D.screw_diameter * 0.8)
        assert _overlap(mouth, items["base"].shape) < 0.01


def test_pilots_stay_open_where_the_well_meets_a_boss(items):
    for name, locations in D.boss_positions.items():
        for x, y in locations:
            pilot = post(x, y, D.base_thickness, D.screw_length, D.screw_diameter * 0.8)
            assert _overlap(pilot, items[name].shape) < 0.01


def test_a_slim_chunky_player():
    assert D.depth <= 70
    assert D.height >= D.depth * 1.5
