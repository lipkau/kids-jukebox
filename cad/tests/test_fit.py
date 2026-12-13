"""Fit and safety checks on concept A. Each test names the requirement it guards."""

from itertools import combinations

import pytest
from build123d import Part

from jukebox import vitamins
from jukebox.assembly import Item, assemble
from jukebox.dims import DIMS as D
from jukebox.parts import block

# Screws cut their own thread into the printed bosses, so they overlap the plastic on purpose.


@pytest.fixture(scope="module")
def items() -> dict[str, Item]:
    return {item.name: item for item in assemble(D)}


def _overlap(a: Part, b: Part) -> float:
    box_a, box_b = a.bounding_box(), b.bounding_box()
    if not box_a.overlaps(box_b):
        return 0.0
    common = a & b
    return common.volume if common.solids() else 0.0


@pytest.mark.parametrize("name", ["base", "key_bed", "key_plate", "front", "body"])
def test_each_printed_part_is_one_valid_solid(items, name):
    shape = items[name].shape
    assert shape.is_valid
    assert len(shape.solids()) == 1


def test_no_two_parts_occupy_the_same_space(items):
    clashes = []
    for a, b in combinations(items.values(), 2):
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


@pytest.mark.parametrize("thickness", [D.card_min_thickness, D.card_max_thickness])
def test_cards_from_bare_to_laminated_fit_the_pocket(items, thickness):
    assert D.pocket_gap >= thickness + 0.8
    assert _overlap(vitamins.card(D, thickness), items["front"].shape) < 0.01


def test_the_pocket_is_not_loose_enough_to_lose_a_bare_card():
    assert D.pocket_gap - D.card_min_thickness <= 2.0


def test_the_card_sticks_out_far_enough_to_pull(items):
    card_top = items["card"].shape.bounding_box().max.Z
    assert card_top - D.height >= 15.0


def test_the_card_rests_on_the_ledge(items):
    probe = block(
        -D.card_length / 2,
        D.card_length / 2,
        D.pocket_front_y,
        D.pocket_back_y,
        D.ledge_z - 0.2,
        D.ledge_z,
    )
    support = probe & items["front"].shape
    assert support.solids(), "nothing under the card"
    # Ribs under both halves of the card, so it cannot tip into a gap.
    left = support & block(-100, -D.card_length / 4, -1, 200, 0, 200)
    right = support & block(D.card_length / 4, 100, -1, 200, 0, 200)
    assert left.solids() and right.solids()


def test_the_window_frame_holds_the_card_and_shows_the_picture():
    assert D.window_overlap >= 3.0
    assert D.window_bottom_z - D.card_bottom_z >= 3.0
    shown = (
        D.window_width * (D.window_top_z - D.window_bottom_z) + D.card_length * D.card_protrusion
    )
    assert shown / (D.card_length * D.card_height) >= 0.6


def test_crumbs_fall_through_the_ledge_and_out_of_the_base(items):
    gap_x = -D.pocket_inner_width / 2 + D.ledge_rib_pitch  # between the first two ribs
    probe = block(
        gap_x - 1, gap_x + 1, D.pocket_front_y + 0.2, D.pocket_back_y - 0.2, -1, D.ledge_z + 1
    )
    for name in ("front", "base", "key_bed", "body"):
        assert _overlap(probe, items[name].shape) < 0.01, name


def test_the_reader_antenna_sits_close_behind_the_card():
    # The worst case: a bare card leaning against the window frame.
    assert D.reader_front_y - D.pocket_front_y <= 5.0


def test_the_antenna_covers_mostly_card():
    overlap = min(D.reader_top_z, D.card_bottom_z + D.card_height) - max(
        D.reader_bottom_z, D.card_bottom_z
    )
    assert overlap / D.reader_height >= 0.7
    assert D.reader_width <= D.card_length - 2 * D.window_overlap


def test_no_metal_near_the_antenna(items):
    antenna = vitamins.reader_antenna(D)
    for item in items.values():
        if item.metal:
            assert item.shape.distance_to(antenna) >= D.metal_keepout, item.name


@pytest.mark.parametrize("name", ["base", "key_bed", "key_plate", "front", "body"])
def test_no_printed_part_fits_the_small_parts_cylinder(items, name):
    size = items[name].shape.bounding_box().size
    dims = sorted((size.X, size.Y, size.Z))
    fits = dims[0] <= D.small_parts_diameter and dims[1] <= D.small_parts_diameter
    assert not (fits and dims[2] <= D.small_parts_depth)


def test_the_keys_are_big_and_cannot_be_pulled_out():
    assert D.key_diameter >= 30.0
    # The tongue under each key is wider than the hole it pokes through.
    assert D.key_tongue_width > D.key_diameter + 2 * D.key_hole_clearance


def test_the_keys_stand_proud_and_press_the_switches(items):
    cap_top = items["key_plate"].shape.bounding_box().max.Z
    assert cap_top - D.step_height >= D.key_proud
    assert 0 < D.key_plunger_gap < D.key_travel


def test_every_screw_hides_under_a_foot():
    assert D.foot_diameter > D.screw_head_diameter + 2
    assert D.foot_recess + D.screw_head_height < D.base_thickness - 1.0


def test_the_cable_leaves_through_the_back_at_the_posts(items):
    body = items["body"].shape
    notch = block(
        D.esp_x - 1,
        D.esp_x + 1,
        D.back_inner_y - 0.5,
        D.depth + 0.5,
        D.base_thickness + 0.5,
        D.base_thickness + D.cable_diameter,
    )
    assert _overlap(notch, body) < 0.01
