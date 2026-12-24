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

from . import hardware, led, player, shapes, tape, transport
from .dims import SIZE, SMALL_HOLES, Deck
from .parts import COLOURS, PRINTS, SMALL_HOLE_TRAY
from .printing import export_3mf, export_print_stl


def printed(d: Deck):
    items = {
        "tray": player.tray(d),
        "cover": player.cover(d),
        "surround": tape.surround(d),
        "floor": tape.floor(d),
        "cassette": tape.cassette(d),
        "frame": tape.frame(d),
        "esp_clamp": hardware.esp_clamp(d),
        "jack_bridge": hardware.jack_bridge(d),
        "card_wiper": tape.card_wiper(d),
        "card_pusher": tape.card_pusher(d),
    }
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
        "clear_lens": Rectangle(d.window_w, d.window_d),
    }.items():
        doc = ExportDXF()
        doc.add_shape(profile)
        doc.write(out / f"{name}.dxf")


def export_part(part, name, stl, step, models):
    export_print_stl(on_bed(name, part), stl)
    export_3mf(stl, models, SIZE, COLOURS[name])
    export_step(part, step)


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
    shutil.copyfile(Path(__file__).with_name("printing.md"), models / "README.md")
    (out / "display" / "colours.json").write_text(json.dumps(colours, indent=2))
    export_step(Compound(children=list(parts.values())), out / "Sundae.step")
    led.build(out / "Lichtprobe", SIZE)


if __name__ == "__main__":
    build(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("out/sundae2"))
