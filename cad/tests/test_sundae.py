"""Mechanical tests for the populated, horizontal deck. No inferred child certification."""

from itertools import combinations
from math import cos, radians, sin
from struct import iter_unpack

import pytest
from build123d import Pos, Rot, export_stl

from sundae.build import flatten_bed, hardware_parts, on_bed, printed
from sundae.dims import SIZE, SMALL_HOLES
from sundae.hardware import reader
from sundae.player import pin, tray
from sundae.tape import floor


@pytest.fixture(scope="module")
def parts():
    return printed(SIZE) | hardware_parts(SIZE)


def overlap(a, b):
    common = a & b
    return sum(s.volume for s in common.solids()) if common else 0


def test_solids_and_assembly(parts):
    bounds = {}
    for name, p in parts.items():
        assert len(p.solids()) == 1 and p.is_valid, name
        bounds[name] = p.bounding_box()
        if name in {"cover", "tray", "surround", "frame", "cassette", "floor", "sole", *SIZE.keys}:
            bed = on_bed(name, p).bounding_box()
            assert abs(bed.min.Z) < 1e-5
            assert max(bed.size.X, bed.size.Y) <= 200
            if bed.size.X <= (31.7**2 + 57**2) ** 0.5:
                disc = pin(SIZE.keys[name], SIZE.key_y, SIZE.key_bottom + 0.1, 34, 1)
                assert overlap(p, disc) == pytest.approx(disc.volume)
    conflicts = []
    for first, second in combinations(parts, 2):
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


def test_lift_detent_wrong_way_and_sticker(parts):
    d = SIZE
    tape = parts["cassette"]
    assert len(tape.shells()) == 2
    assert d.sticker_skin >= 2 and d.liner_floor >= 2
    assert d.pause / 0.2 == pytest.approx(round(d.pause / 0.2))
    assert d.tape_h - d.sink >= 7
    assert d.bulge > d.gap and d.bulge - d.gap < 1.8
    # At full seat the cams relax. Halfway out the interference is confined to the TPU.
    midway = Pos(0, 0, d.detent_z) * tape
    assert overlap(midway, parts["surround"]) > 1
    assert overlap(midway, parts["floor"]) < 1e-5
    assert overlap(Pos(0, 0, d.sink + d.shoe + 0.2) * tape, parts["surround"]) < 1e-5
    backwards = Pos(0, d.tape_y, 0) * Rot(0, 0, 180) * Pos(0, -d.tape_y, 0) * tape
    assert overlap(backwards, parts["floor"]) > 1
    assert overlap(backwards, parts["surround"]) > 1
    assert overlap(Pos(0, 0, 0.1) * parts["surround"], parts["cover"]) > 1
    assert overlap(Pos(0, 0, -0.1) * parts["floor"], parts["tray"]) > 1
    for shift in (3, 15, 50, 95):
        assert overlap(Pos(shift, 0, 0) * parts["paper_label"], parts["frame"]) < 1e-5
    assert overlap(Pos(0, 0, 0.2) * parts["clear_lens"], parts["frame"]) > 1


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
    for x, y in d.screw_xys:
        head = pin(x, y, -0.25, d.head, 0.25)
        assert overlap(head, parts["sole"]) == pytest.approx(head.volume)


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


def test_inverted_floor_has_exactly_shared_stl_edges(tmp_path):
    path = tmp_path / "floor.stl"
    export_stl(on_bed("floor", floor(SIZE)), path, tolerance=0.025, angular_tolerance=0.16)
    flatten_bed(path)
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
