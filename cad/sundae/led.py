"""Optical and clearance trial for a two-pixel strip inside Play/Pause."""

from pathlib import Path
from tempfile import TemporaryDirectory

from build123d import (
    Box,
    Color,
    Compound,
    Plane,
    Pos,
    RectangleRounded,
    export_step,
    extrude,
    loft,
    section,
)

from . import indx, player, printing, shapes, transport
from .dims import Deck


def key_layers(d: Deck):
    """Red cap, light-carrying symbol and the black liner that keeps light out of the red."""
    body, glyph = player.key_layers(d, 0)
    face = d.height + d.key_proud + d.play_extra
    depth = d.diffuser_inset + d.diffuser_thickness
    z = face - depth

    # Take the unrounded section just above the face. All three marks share
    # a single flange trapped between the roof and the narrower light well.
    flange = shapes.pad(0, d.key_y, z, 30, 21, 3, d.diffuser_thickness)
    profile = section(glyph, section_by=Plane.XY.offset(face + 0.1))
    neck = Pos(0, 0, -d.diffuser_inset - 0.1) * extrude(profile, amount=d.diffuser_inset)
    diffuser = flange.fuse(neck, glyph)
    well = _well(d, z, 0)
    # Wrap the well, the flange edge and its upper face so the pigmented
    # cap never sees the LED. Only the necks pass through the black layer.
    w = d.liner_wall
    height = w + d.diffuser_thickness + d.liner_top
    wrap = shapes.pad(0, d.key_y, z - w, 30 + 2 * w, 21 + 2 * w, 3 + w, height)
    liner = (body & (_well(d, z, w) + wrap)).cut(well, flange, neck)
    shell = body.cut(well, flange, neck, liner)
    # Bridge the well into the liner without cutting the switch contact pads.
    for sign in (-1, 1):
        rail = shapes.pad(
            sign * d.rail_x,
            d.key_y,
            _strip_base(d) - d.rail_height,
            d.rail_width,
            20,
            0.4,
            d.rail_height,
        )
        liner += rail & well
    return shell, diffuser, liner


def _strip_base(d):
    face = d.height + d.key_proud + d.play_extra
    return face - d.diffuser_inset - d.diffuser_thickness - d.strip_gap - d.strip_height


def _well(d, z, grow):
    inlet = Pos(0, d.key_y, d.key_bottom - 0.2) * RectangleRounded(
        22 + 2 * grow, 16 + 2 * grow, 2 + grow
    )
    outlet = Pos(0, d.key_y, z) * RectangleRounded(25.6 + 2 * grow, 16.8 + 2 * grow, 2 + grow)
    return loft([inlet, outlet], ruled=True)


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
    cap, diffuser, liner = key_layers(d)
    return {
        "Key": cap,
        "Diffuser": diffuser,
        "Liner": liner,
        "Key deck": transport.deck(d),
        "Strip": Pos(0, d.key_y, _strip_base(d) + d.strip_height / 2)
        * Box(d.strip_length, d.strip_width, d.strip_height),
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
    with TemporaryDirectory() as tmp:
        src = Path(tmp)
        printing.export_key_3mf(
            src,
            d,
            "play_pause",
            (colours["Key"], colours["Diffuser"], colours["Liner"]),
            (parts["Key"], parts["Diffuser"], parts["Liner"]),
        )
        key = src / "play_pause.3mf"
        indx.export_single_key(key, out / "01-Lichttaste.3mf", tools=(3, 4, 6))
    notes = Path(__file__).with_name("led-de.txt").read_text(encoding="utf-8")
    (out / "00-Liesmich.txt").write_text(notes, encoding="utf-8-sig")
