"""Build print-oriented 3MF and STL files, cutting outlines and a populated STEP assembly."""

import json
import shutil
import sys
from pathlib import Path

from build123d import (
    Color,
    Compound,
    ExportDXF,
    Pos,
    Rectangle,
    Rot,
    export_step,
    export_stl,
)

from . import hardware, led, player, seat, shapes, tape, transport
from .dims import SIZE, SMALL_HOLES, Deck
from .indx import FILAMENTS
from .parts import COLOURS, NOSE_VARIANTS, PRINTS, SMALL_HOLE_TRAY
from .printing import export_3mf, export_key_3mf_xml, export_print_stl


def printed(d: Deck):
    items = {
        "tray": player.tray(d),
        "cover": player.cover(d),
        "surround": tape.surround(d),
        "floor": tape.floor(d),
        "cassette": tape.cassette(d),
        "shoe": Pos(0, d.tape_y + d.shoe_y, d.seat - d.shoe) * tape.shoe_part(d),
        "esp_clamp": hardware.esp_clamp(d),
        "jack_bridge": hardware.jack_bridge(d),
    }
    for name, contact in d.contacts.items():
        items[f"seat_{name}_plate"] = seat.plate(d, *contact)
        items[f"seat_{name}_button"] = seat.button(d, *contact)
    for name, x in d.keys.items():
        items[name] = player.key(d, x)
        items[name + "_plate"] = transport.plate(d, x)
        items[name + "_stop"] = transport.stop(d, x)
    return items


def _screw(x, y, head, length, up=False):
    a = shapes.pin(0, 0, -length, 3, length) + shapes.pin(0, 0, 0, 5.5, 2.4)
    if up:
        a = Rot(180, 0, 0) * a
    return Pos(x, y, head) * a


def hardware_parts(d: Deck):
    items = {
        "controller": hardware.controller(d),
        "reader": hardware.reader(d),
        "jack": hardware.jack(d),
        "plug": hardware.plug(d),
        **tape.label_parts(d),
        **{f"mx_seat_{name}": seat.switch(d, *contact) for name, contact in d.contacts.items()},
    }
    for name, x in d.keys.items():
        items[f"connector_{name}"] = transport.connector(d, x)
        for i, s in enumerate(transport.switches(d, x)):
            items[f"mx_{name}_{i}"] = s
        for i, (a, b) in enumerate(transport.screws(d, x)):
            items[f"bolt_{name}_{i}"] = _screw(a, b, d.key_bottom - d.travel - 3, 16)
    for i, mat in enumerate(hardware.grip_mats(d)):
        items[f"grip_mat_{i}"] = mat
    for i, (x, y) in enumerate(d.screw_xys):
        items[f"bolt_shell_{i}"] = _screw(x, y, d.head_depth, d.shell_screw, True)
    for i, (x, y) in enumerate(hardware.esp_holes(d)):
        items[f"bolt_esp_{i}"] = _screw(x, y, d.esp_z + d.board + 3.2, 10)
    for i, (x, y) in enumerate(hardware.jack_holes(d)):
        items[f"bolt_jack_{i}"] = _screw(x, y, 19, 16)
    return items


def on_bed(name, part):
    if PRINTS[name].flipped:
        part = Rot(180, 0, 0) * part
    box = part.bounding_box()
    return Pos(-box.center().X, -box.center().Y, -box.min.Z) * part


def drawings(out, d):
    for name, profile in {
        "skip_plate": Pos(-d.key_step, -d.key_y) * transport.plate_outline(d, d.key_step),
        "play_plate": Pos(0, -d.key_y) * transport.plate_outline(d, 0),
        "label_pouch": Rectangle(d.window_w - 2 * d.pouch_clear, d.window_d - 2 * d.pouch_clear),
    }.items():
        doc = ExportDXF()
        doc.add_shape(profile)
        doc.write(out / f"{name}.dxf")


def _volumes(name):
    """One solid list per tool (volume), plus display colours and labels."""
    if name in SIZE.keys:
        contrast = "#FFEFCF" if name == "play_pause" else "#153644"
        cap, mark = player.key_layers(SIZE, SIZE.keys[name])
        return ([cap], [mark]), (COLOURS[name], contrast), ("Cap", "Symbol")
    lower, upper, noses = tape.cassette_layers(SIZE)
    return (
        (
            [upper, *noses],
            [lower],
        ),
        (
            COLOURS[name],
            FILAMENTS[PRINTS[name].tools[1]][1],
        ),
        (
            "Top",
            "Body",
        ),
    )


def export_part(part, name, stl, step, models):
    export_print_stl(on_bed(name, part), stl)
    export_step(part, step)
    if len(PRINTS[name].tools) > 1:
        layers, colours, labels = _volumes(name)
        export_key_3mf_xml(models, SIZE, name, colours, layers, PRINTS[name].tools, labels)
    else:
        export_3mf(stl, models, SIZE, COLOURS[name])


def build(out: Path):
    for folder in ("print", "parts", "display"):
        (out / folder).mkdir(exist_ok=True, parents=True)
    drawings(out, SIZE)
    models = out / "3mf"
    prints = printed(SIZE)
    parts = prints | hardware_parts(SIZE)
    colours = {}
    for name, part in parts.items():
        if len(part.solids()) != 1 or not part.is_valid:
            raise ValueError(f"{name} must be a single valid solid")
        dark = name.startswith(("mx_", "grip_mat_"))
        colours[name] = COLOURS.get(name, "#30353C" if dark else "#92A5A9")
        part.label = name
        part.color = Color(colours[name])
        if name in prints:
            export_part(
                part,
                name,
                out / "print" / f"{name}.stl",
                out / "parts" / f"{name}.step",
                models / PRINTS[name].material,
            )
        export_stl(part, out / "display" / f"{name}.stl", tolerance=0.04, angular_tolerance=0.20)
    # Keep mutually exclusive trays off the same print list.
    alternative = out / "variants" / SMALL_HOLE_TRAY
    alternative.parent.mkdir(exist_ok=True)
    export_part(
        player.tray(SMALL_HOLES),
        "tray",
        alternative.with_suffix(".stl"),
        alternative.with_suffix(".step"),
        models / "variants",
    )
    # The accent (top band plus noses) may print in another tool; the body stays black.
    layers, (top_colour, bottom_colour), labels = _volumes("cassette")
    for variant, accent_tool in NOSE_VARIANTS.items():
        export_key_3mf_xml(
            models / "variants",
            SIZE,
            variant,
            (FILAMENTS[accent_tool][1], bottom_colour),
            layers,
            (accent_tool, PRINTS["cassette"].tools[1]),
            labels,
        )
    shutil.copyfile(Path(__file__).with_name("printing.md"), models / "README.md")
    (out / "display" / "colours.json").write_text(json.dumps(colours, indent=2))
    export_step(Compound(children=list(parts.values())), out / "Sundae.step")
    led.build(out / "Lichtprobe", SIZE)


if __name__ == "__main__":
    build(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("out/sundae2"))
