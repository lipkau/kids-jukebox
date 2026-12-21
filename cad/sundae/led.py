"""Stationary, shoulder-retained Play/Pause halo. All coordinates in assembly mm."""

import shutil
from pathlib import Path

from build123d import (
    Box,
    Compound,
    ExportDXF,
    Pos,
    RectangleRounded,
    export_step,
    extrude,
    fillet,
)

from . import indx, player
from .dims import Deck


def _outline(d, extra):
    return Pos(0, d.key_y) * RectangleRounded(
        d.play_w + 2 * extra, d.key_d + 2 * extra, d.key_r + extra
    )


def flange(d):
    # The two light inputs sit outside the swept volume of the key flange.
    profile = _outline(d, d.halo_flange)
    for side in (-1, 1):
        profile += Pos(side * (d.halo_x - 2), d.key_y) * RectangleRounded(10, 14, 1.4)
    return profile


def _slab(profile, z, h):
    return Pos(0, 0, z) * extrude(profile, h)


def diffuser(d: Deck):
    z = d.height - d.halo_thickness
    rim = _slab(_outline(d, d.halo_face), z, d.halo_thickness)
    rim += _slab(flange(d), z, d.halo_thickness - d.halo_step)
    rim -= player.cap_profile(d, 0, d.key_clearance, z - 1, d.halo_thickness + 2)
    inner = [
        e
        for e in player.level(rim, d.height)
        if max(abs(e.bounding_box().max.X), abs(e.bounding_box().min.X))
        < d.play_w / 2 + d.key_clearance + 0.01
        and max(abs(e.bounding_box().max.Y - d.key_y), abs(e.bounding_box().min.Y - d.key_y))
        < d.key_d / 2 + d.key_clearance + 0.01
    ]
    return fillet(inner, 1)


def drawings(out: Path, d):
    bore = _outline(d, d.key_clearance)
    for name, profile in (
        ("halo-blank", flange(d) - bore),
        ("halo-step", _outline(d, d.halo_face)),
    ):
        doc = ExportDXF()
        doc.add_shape(Pos(0, -d.key_y) * profile)
        doc.write(out / f"{name}.dxf")


def _mask_outline(d, fit=0):
    profile = _outline(d, d.halo_flange + fit)
    for side in (-1, 1):
        profile += Pos(side * (d.halo_x - 1.6), d.key_y) * RectangleRounded(
            12 + 2 * fit, 16 + 2 * fit, 1 + fit
        )
    return profile


def fit_cover(cover, d: Deck):
    z = d.lid_z
    fit = d.halo_fit
    cover -= player.cap_profile(d, 0, d.halo_face + fit, z - 1, d.skin + 2)
    cover -= _slab(_mask_outline(d, fit), z - 1, d.skin - d.halo_step + 1)
    for x, y in d.halo_screws:
        cover += player.pin(x, y, z - 3.6, 7.6, 3.6)
        cover -= player.pin(x, y, z - 4.6, d.pilot, 7.2)
    return cover


def mask(d: Deck):
    # Print the flat ring against the bed. The two shrouds also catch the
    # strip edges with a little clearance, leaving the emitters unloaded.
    z = d.lid_z
    ring = _slab(_mask_outline(d) - _outline(d, d.key_clearance), z, d.skin - d.halo_thickness)
    for side in (-1, 1):
        x = side * d.halo_x
        ring += player.pad(x, d.key_y, z - 1.8, 7.0, 12.4, 0.6, 1.8)
        for end in (-1, 1):
            ring -= player.pad(x, d.key_y + end * d.pixel_pitch / 2, z - 2, 4.6, 4.6, 0.45, 4)
    return ring


def carrier(d: Deck, side):
    # Both pieces are the same print, rotated 180 degrees in the lid.
    x, y, z = side * d.halo_x, d.key_y, d.lid_z
    a = player.pad(x, y, z - 5.2, 8.8, 31, 2, 1.6)
    a += player.pad(x, y, z - 3.6, 8.8, 16, 0.6, 1)
    for sign in (-1, 1):
        # PCB side fences and end bearings support the mask independently.
        a += Pos(x + sign * 4.15, y, z - 2.1) * Box(0.5, 14.4, 1)
        a += Pos(x, y + sign * 7.6, z - 1.3) * Box(8.8, 0.8, 2.6)
        a -= player.pin(side * d.halo_boss_x, y + sign * d.halo_boss_y, z - 6, d.screw_clearance, 4)
        # Lead reliefs open through the back, between the switch banks.
        a -= player.pad(side * d.halo_boss_x, y + sign * 7, z - 6, 4.4, 3.2, 0.6, 7)
    return a


def electronics(d: Deck):
    """Nominal flex, LED packages and insulated lead exits. Measure before fitting."""
    items = {}
    z = d.lid_z
    for side, hand in ((-1, "left"), (1, "right")):
        x = side * d.halo_x
        items[f"strip_{hand}"] = Pos(x, d.key_y, z - 2.3) * Box(7.5, 2 * d.pixel_pitch, 0.6)
        for end, tag in ((-1, "front"), (1, "rear")):
            y = d.key_y + end * d.pixel_pitch / 2
            items[f"pixel_{hand}_{tag}"] = Pos(x, y, z - 1.15) * Box(3.5, 3.5, 1.7)
            items[f"leads_{hand}_{tag}"] = Pos(
                side * d.halo_boss_x, d.key_y + end * 6.4, z - 6.6
            ) * Box(3.6, 1.4, 8)
    return items


def package(out: Path, parts):
    """Reuse the actual INDX meshes, including the original two-colour key."""
    dest = out / "Lichtprobe"
    dest.mkdir(exist_ok=True)
    src = out / "3mf/PETG"
    key = src / "play_pause.3mf"
    indx.export_single_key(key, dest / key.name)
    for name in ("cover", "halo_mask", "halo_left", "halo_right"):
        path = src / f"{name}.3mf"
        indx.export_single_part(path, dest / path.name, key)
    for path in out.glob("halo-*.dxf"):
        shutil.copyfile(path, dest / path.name)
    shutil.copyfile(out / "parts/halo.step", dest / "halo.step")
    module = [
        p
        for name, p in parts.items()
        if name == "cover"
        or name.startswith(
            (
                "halo",
                "strip_",
                "leads_",
                "pixel_",
                "bolt_halo_",
                "play_pause",
                "mx_play_pause_",
                "bolt_play_pause_",
            )
        )
    ]
    export_step(Compound(children=module), dest / "Lichtprobe.step")
    notes = Path(__file__).with_name("led-de.txt").read_text(encoding="utf-8")
    (dest / "00-Liesmich.txt").write_text(notes, encoding="utf-8-sig")
