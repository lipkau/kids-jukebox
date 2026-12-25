"""Optical and clearance trial for one stationary RGB pixel beneath Play/Pause."""

from pathlib import Path
from tempfile import TemporaryDirectory

from build123d import (
    Box,
    Color,
    Compound,
    Plane,
    Pos,
    Rectangle,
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
    return body.cut(well, flange, neck, liner), diffuser, liner


def _well(d, z, grow):
    inlet = Pos(0, d.key_y, d.key_bottom - 0.2) * RectangleRounded(
        15 + 2 * grow, 11 + 2 * grow, 2 + grow
    )
    outlet = Pos(0, d.key_y, z) * RectangleRounded(25.6 + 2 * grow, 16.8 + 2 * grow, 2 + grow)
    return loft([inlet, outlet], ruled=True)


def stop(d: Deck):
    """The existing stop still takes the load. The pocket opens onto the switch plate."""
    y, z = d.key_y, d.plate_z
    width, opening = d.light_pocket, d.light_port
    shoulder = z + d.light_depth
    throat = shoulder + d.light_taper
    pocket = shapes.pad(0, y, z - 1, width, width, 0.5, d.light_depth + 1)
    port = shapes.pad(0, y, throat, opening, opening, 0.5, d.key_bottom - throat)
    # A flat ledge starts a floating perimeter in the slicer.
    taper = loft(
        [
            Pos(0, y, shoulder) * RectangleRounded(width, width, 0.5),
            Pos(0, y, throat) * RectangleRounded(opening, opening, 0.5),
        ],
        ruled=True,
    )

    # Exit between switch rows. Slope the roof so the slicer bridges across
    # the channel instead of along the entire run to the edge of the module.
    length = d.module_w(0) / 2 + 2
    centre = length / 2
    slot = Pos(centre, y, z + (d.wire_height - 1) / 2) * Box(
        length, d.wire_width, d.wire_height + 1
    )
    roof = z + d.wire_height
    vault = loft(
        [
            Pos(centre, y, roof) * Rectangle(length, d.wire_width),
            Pos(centre, y, roof + 1.2) * Rectangle(length, 0.6),
        ],
        ruled=True,
    )
    return transport.stop(d, 0).cut(pocket, taper, port, slot, vault)


def assembly(d: Deck):
    cap, diffuser, liner = key_layers(d)
    y, z = d.key_y, d.plate_z

    def box(x, bottom, width, depth, height):
        return Pos(x, y, z + bottom + height / 2) * Box(width, depth, height)

    # A 10 mm round WS2812B mini board with a 5050 LED, 3 mm in total. The 1.4/1.6 mm
    # split, solder joints and lead bundle are envelopes to check on the supplied board.
    return {
        "Key": cap,
        "Diffuser": diffuser,
        "Liner": liner,
        "Travel stop": stop(d),
        "PCB envelope": shapes.pin(0, y, z + 1.8, 10, 1.4),
        "Emitter envelope": box(0, 3.2, 5, 5, 1.6),
        "Solder envelope": box(2.6, 0.2, 2.4, 6, 1.6),
        "Lead exit": box(18, 0.2, 29, 2.6, 1.2),
        "Switch plate": transport.plate(d, 0),
        **{f"MX {i}": switch for i, switch in enumerate(transport.switches(d, 0), 1)},
    }


def build(out: Path, d: Deck):
    out.mkdir(parents=True, exist_ok=True)
    parts = assembly(d)
    colours = {
        "Key": indx.FILAMENTS[3][1],
        "Diffuser": indx.FILAMENTS[4][1],
        "Liner": indx.FILAMENTS[6][1],
        "Travel stop": indx.FILAMENTS[2][1],
        "PCB envelope": "#113849",
        "Emitter envelope": "#FFB53E",
        "Solder envelope": "#666666",
        "Lead exit": "#C46B20",
        "Switch plate": indx.FILAMENTS[1][1],
    }
    for name, part in parts.items():
        if len(part.solids()) != 1 or not part.is_valid:
            raise ValueError(f"{name} must be a single valid solid")
        part.label = name
        part.color = Color(colours.get(name, "#25272B"))
    export_step(Compound(children=list(parts.values())), out / "Lichtprobe.step")

    # Use the standard Play tool assignments in isolation from the normal keys.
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
        path = src / "play_pause_stop.stl"
        mask = Pos(0, -d.key_y, -d.plate_z) * parts["Travel stop"]
        printing.export_print_stl(mask, path)
        printing.export_3mf(path, src, d, colours["Travel stop"])
        indx.export_single_part(path.with_suffix(".3mf"), out / "02-LED-Passprobe.3mf", key)
    notes = Path(__file__).with_name("led-de.txt").read_text(encoding="utf-8")
    (out / "00-Liesmich.txt").write_text(notes, encoding="utf-8-sig")
