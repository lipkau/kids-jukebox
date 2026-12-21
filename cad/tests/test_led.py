"""Retention, travel and optical clearance on the standard Play/Pause assembly."""

from math import atan, degrees

import pytest
from build123d import Box, Pos, Rot

from sundae.dims import SIZE


def overlap(a, b):
    common = a & b
    return sum(s.volume for s in common.solids()) if common else 0


def test_flush_ring_and_two_way_capture(parts):
    d = SIZE
    lid, ring, mask = parts["cover"], parts["halo"], parts["halo_mask"]
    assert pytest.approx(d.height) == ring.bounding_box().max.Z
    assert pytest.approx(3) == ring.bounding_box().size.Z
    assert pytest.approx(ring.bounding_box().min.Z) == mask.bounding_box().max.Z
    assert ring.distance_to(parts["play_pause"]) == pytest.approx(d.key_clearance)
    assert d.halo_face - d.key_clearance - 1 == pytest.approx(1.45)
    # The 0.2 mm radial allowance leaves a shoulder even at the limit of fit.
    assert d.halo_flange - d.halo_face - 2 * d.halo_fit >= 0.59
    up = Pos(0, 0, 0.2)
    assert overlap(up * ring, lid) > 1
    assert overlap(up.inverse() * ring, mask) > 1
    for side in ("left", "right"):
        tray = parts["halo_" + side]
        assert overlap(up.inverse() * mask, tray) > 0.3
        assert overlap(up * tray, lid) > 1
        strip = parts["strip_" + side]
        assert overlap(Pos(0, 0, 0.3) * strip, mask) > 0.1
        assert overlap(up.inverse() * strip, tray) > 0.1
        for sign in (-1, 1):
            assert overlap(Pos(sign * 0.3, 0, 0) * strip, tray) > 0.1
            assert overlap(Pos(0, sign * 0.4, 0) * strip, tray) > 0.1


def test_halo_fasteners(parts):
    d = SIZE
    for i, (x, y) in enumerate(d.halo_screws):
        screw = parts[f"bolt_halo_{i}"]
        tray = parts["halo_left" if x < 0 else "halo_right"]
        assert overlap(Pos(0, 0, 0.1) * screw, tray) > 0.2
        # The printed pilot accepts the insert and has material above its blind end.
        bore = Pos(x, y, d.lid_z - 0.5) * Box(2, 2, 6)
        assert overlap(parts["cover"], bore) < 1e-5
        assert overlap(parts["cover"], Pos(0, 0, 0.5) * bore) > 0.2
        assert pytest.approx(d.lid_z + 0.8) == screw.bounding_box().max.Z


def test_four_ports_feed_the_stationary_tabs(parts):
    for side in ("left", "right"):
        for end in ("front", "rear"):
            pixel = parts[f"pixel_{side}_{end}"].bounding_box()
            gap = parts["halo"].bounding_box().min.Z - pixel.max.Z
            assert gap == pytest.approx(1.3)
            x, y, _ = pixel.center()
            beam = Pos(x, y, pixel.max.Z + gap / 2) * Box(3.5, 3.5, gap)
            assert overlap(beam, parts["halo_mask"]) < 1e-5
            assert overlap(Pos(0, 0, 0.1) * beam, parts["halo"]) == pytest.approx(3.5**2 * 0.1)


def test_moving_keys_clear_the_fixed_lights(parts):
    d = SIZE
    for name in d.keys:
        cap = parts[name]
        for side in ("left", "right"):
            tray = parts["halo_" + side]
            for dz in (0, -d.travel - d.stop_step):
                assert (Pos(0, 0, dz) * cap).distance_to(tray) >= 0.599
    key = parts["play_pause"]
    # Pivot on the opposite lip until the near side reaches the perimeter stop.
    for width, axis in [(d.play_w, 0), (d.key_d, 1)]:
        radius = width / 2 + d.key_lip
        angle = degrees(atan((d.travel + d.stop_step) / (2 * radius)))
        pivot = Pos(0 if axis else -radius, d.key_y - radius * axis, d.lid_z)
        tilt = Rot(-angle if axis else 0, 0 if axis else angle, 0)
        tilted = pivot * tilt * pivot.inverse() * key
        for fixed in ("halo", "halo_mask", "halo_left", "halo_right"):
            assert overlap(tilted, parts[fixed]) < 1e-5
