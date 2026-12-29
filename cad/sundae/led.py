"""3-LED moving-strip Lichttaste: pocket cap, black liner and routing trial."""

from pathlib import Path
from tempfile import TemporaryDirectory

from build123d import (
    Box,
    Color,
    Compound,
    Plane,
    Pos,
    export_step,
    extrude,
    section,
)

from . import indx, player, printing, shapes, transport
from .dims import Deck


def _pocket_3led(d, grow=0.0):
    """Strip-negative pocket for the 3-LED section. Its top face is the hard
    stop that sets the optical gap: the strip inserted from below rests
    against it, LED tops d.strip_gap under the diffuser underside."""
    w = d.led_strip_w + d.pocket_clear + 2 * grow
    dp = d.led_strip_d + d.pocket_clear + 2 * grow
    face = d.height + d.key_proud + d.play_extra
    z = face - d.diffuser_inset - d.diffuser_thickness - d.strip_gap
    depth = d.led_strip_t + d.led_h + 0.6
    pocket = shapes.pad(0, d.key_y, z - depth, w, dp, 1 + grow, depth)
    # Corner reliefs: the square strip corners must not bear on the pocket
    # rounds (review PR #12), so the pocket carries small corner cuts.
    for sx in (-1, 1):
        for sy in (-1, 1):
            pocket += Pos(sx * w / 2, d.key_y + sy * dp / 2, z - depth / 2) * Box(2, 2, depth + 0.2)
    return pocket


def _channel_3led(d):
    """Insertion/wire channel from the cap underside up to the pocket."""
    face = d.height + d.key_proud + d.play_extra
    z = face - d.diffuser_inset - d.diffuser_thickness - d.strip_gap
    depth = d.led_strip_t + d.led_h + 0.6
    top = z - depth
    return shapes.pad(
        0,
        d.key_y,
        d.key_bottom,
        d.led_strip_w + d.pocket_clear,
        d.led_strip_d + d.pocket_clear,
        1,
        top - d.key_bottom,
    )


def _strip_base(d):
    """Bottom of the strip proxy; its LED tops sit strip_gap under the diffuser."""
    face = d.height + d.key_proud + d.play_extra
    z = face - d.diffuser_inset - d.diffuser_thickness
    return z - d.strip_gap - (d.led_strip_t + d.led_h)


def key_layers_3led(d):
    """Cap, diffuser and liner for the 3-LED moving-LED design."""
    body, glyph = player.key_layers(d, 0)
    face = d.height + d.key_proud + d.play_extra
    depth = d.diffuser_inset + d.diffuser_thickness
    z = face - depth
    flange = shapes.pad(0, d.key_y, z, 30, 21, 3, d.diffuser_thickness)
    profile = section(glyph, section_by=Plane.XY.offset(face + 0.1))
    neck = Pos(0, 0, -d.diffuser_inset - 0.1) * extrude(profile, amount=d.diffuser_inset)
    diffuser = flange.fuse(neck, glyph)
    pocket = _pocket_3led(d)
    channel = _channel_3led(d)
    aperture = shapes.pad(
        0, d.key_y, z - d.seat_depth, d.aperture_w, d.aperture_d, 1, d.seat_depth + 0.2
    )
    cavity = pocket.fuse(channel, aperture)
    w = d.liner_wall
    stack = d.led_strip_t + d.led_h + 0.6
    wrap = shapes.pad(
        0,
        d.key_y,
        z - w - stack,
        30 + 2 * w,
        21 + 2 * w,
        3 + w,
        stack + w + d.diffuser_thickness + d.liner_top,
    )
    liner = (body & (cavity + wrap)).cut(cavity, flange, neck)
    # The wrap top slab above the flange is the black mask: it seals every
    # surface except the symbol necks, which the neck cut opens through it.
    # No gap is modelled under the mask - the wrap slab fills it - so the
    # slicer needs 100% infill (or detect thin walls) to keep it its own
    # extruder (see the German sheet).
    return body.cut(cavity, flange, neck, liner), diffuser, liner


def leads(d: Deck, travel=0):
    """Clearance for three leads laid flat. Only the upper end moves with the strip."""
    y, x = d.key_y, d.wire_x
    t = d.lead_diameter
    z = d.plate_z - d.plate + d.wire_height / 2
    top = _strip_base(d) - travel
    exit_x = d.module_w(0) / 2 + 4
    drop = Pos(x, y, (z + top) / 2) * Box(t, 3 * t, top - z)
    run = Pos((x + exit_x) / 2, y, z) * Box(exit_x - x + t, 3 * t, t)
    return drop + run


def board_route(d: Deck):
    """Turn down between Play and Next, past the plug and into the USB-end groove."""
    x = d.module_w(0) / 2 + 4
    row = d.esp_x - d.esp_row_pitch / 2
    y = d.harness_y
    z = d.floor + 3
    top = d.plate_z - d.plate + d.wire_height / 2 - d.lead_diameter / 2
    end = d.esp_y - d.esp_l / 2 + 3
    # Regroup the three leads in a triangle before entering the narrow groove.
    w = 2 * d.lead_diameter
    return (
        Pos(x, d.key_y, (top + z) / 2) * Box(w, w, top - z)
        + Pos(x, (d.key_y + y) / 2, z) * Box(w, y - d.key_y + w, w)
        + Pos((x + row) / 2, y, z) * Box(row - x + w, w, w)
        + Pos(row, (y + end) / 2, z) * Box(w, end - y, w)
    )


def assembly(d: Deck):
    cap, diffuser, liner = key_layers_3led(d)
    return {
        "Key": cap,
        "Diffuser": diffuser,
        "Liner": liner,
        "Key deck": transport.deck(d),
        # Rounded envelope of the inserted strip: square strip corners bear on
        # the pocket corner rounds, the envelope follows the free sweep.
        "Strip": shapes.pad(
            0,
            d.key_y,
            _strip_base(d),
            d.led_strip_w + d.pocket_clear,
            d.led_strip_d + d.pocket_clear,
            1,
            d.led_strip_t + d.led_h,
        ),
        "Lead exit": leads(d),
        "Board route": board_route(d),
        **{f"MX {i}": switch for i, switch in enumerate(transport.switches(d, 0), 1)},
    }


def build(out: Path, d: Deck):
    out.mkdir(parents=True, exist_ok=True)
    parts = assembly(d)
    colours = {
        "Key": indx.FILAMENTS[3][1],
        "Diffuser": indx.FILAMENTS[4][1],
        "Liner": indx.FILAMENTS[6][1],
        "Key deck": indx.FILAMENTS[2][1],
        "Strip": "#FFB53E",
        "Board route": "#C46B20",
        "Lead exit": "#C46B20",
    }
    for name, part in parts.items():
        if len(part.solids()) != 1 or not part.is_valid:
            raise ValueError(f"{name} must be a single valid solid")
        part.label = name
        part.color = Color(colours.get(name, "#25272B"))
    export_step(Compound(children=list(parts.values())), out / "Lichtprobe.step")

    # Only the key differs from the standard player. Its deck already carries the wire path.
    tools = (3, 4, 6)
    key_colours = (indx.FILAMENTS[3][1], indx.FILAMENTS[4][1], indx.FILAMENTS[6][1])
    # The symbol prints in SUNLU PLA+ IVORY WHITE (CA-tested); tool 4 carries
    # that spool, so the 3MF labels it accordingly.
    labels = (indx.FILAMENTS[3][0], "SUNLU PLA+ IVORY WHITE", indx.FILAMENTS[6][0])
    cap, diffuser, liner = key_layers_3led(d)
    for name, part in (("Key", cap), ("Diffuser", diffuser), ("Liner", liner)):
        if len(part.solids()) != 1 or not part.is_valid:
            raise ValueError(f"{name} must be a single valid solid")
    with TemporaryDirectory() as tmp:
        src = Path(tmp)
        printing.export_key_3mf_xml(
            src, d, "play_pause", key_colours, ([cap], [diffuser], [liner]), tools, labels
        )
        key = src / "play_pause.3mf"
        indx.export_single_key(key, out / "01-Lichttaste-3LED.3mf", tools=tools)
    notes = Path(__file__).with_name("led-de.txt").read_text(encoding="utf-8")
    (out / "00-Liesmich.txt").write_text(notes, encoding="utf-8-sig")
