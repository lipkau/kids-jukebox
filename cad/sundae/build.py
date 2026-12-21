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
    RectangleRounded,
    Rot,
    export_step,
    export_stl,
)

from . import hardware, led, player, tape, transport
from .dims import SIZE, SMALL_HOLES, Deck
from .printing import export_3mf, export_print_stl

COLOURS = {
    "halo": "#93EBDF",
    "halo_mask": "#1D2124",
    "halo_left": "#1D2124",
    "halo_right": "#1D2124",
    "sole": "#183D44",
    "tray": "#12666B",
    "cover": "#FFF1D2",
    "surround": "#14434A",
    "previous": "#FBB633",
    "play_pause": "#EF5035",
    "next": "#FBB633",
    "cassette": "#EF5035",
    "frame": "#EF5035",
    "clear_lens": "#BACDD0",
    "paper_label": "#FFF1D2",
    "controller": "#184438",
    "reader": "#C32B20",
    "sticker": "#EBBD69",
    "floor": "#14434A",
    "esp_clamp": "#92A5A9",
    "jack_bridge": "#92A5A9",
    **{f"{name}_plate": "#E1B059" for name in SIZE.keys},
    **{f"{name}_stop": "#66B9B0" for name in SIZE.keys},
}


def printed(d: Deck, plain_cover=None):
    items = {
        "tray": player.tray(d),
        "sole": player.sole(d),
        "cover": led.fit_cover(plain_cover if plain_cover is not None else player.cover(d), d),
        "halo_mask": led.mask(d),
        "halo_left": led.carrier(d, -1),
        "halo_right": led.carrier(d, 1),
        "surround": tape.surround(d),
        "floor": tape.floor(d),
        "cassette": tape.cassette(d),
        "frame": tape.frame(d),
        "esp_clamp": hardware.esp_clamp(d),
        "jack_bridge": hardware.jack_bridge(d),
    }
    for name, x in d.keys.items():
        items[name] = player.key(d, x)
        items[name + "_plate"] = transport.plate(d, x)
        items[name + "_stop"] = transport.stop(d, x)
    return items


def _screw(x, y, head, length, up=False):
    a = player.pin(0, 0, -length, 3, length) + player.pin(0, 0, 0, 5.6, 2.4)
    if up:
        a = Rot(180, 0, 0) * a
    return Pos(x, y, head) * a


def hardware_parts(d: Deck):
    items = {
        "halo": led.diffuser(d),
        **led.electronics(d),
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
    for i, (x, y) in enumerate(d.halo_screws):
        items[f"bolt_halo_{i}"] = _screw(x, y, d.lid_z - 5.2, 6, True)
    for i, (x, y) in enumerate(d.screw_xys):
        items[f"bolt_shell_{i}"] = _screw(x, y, d.head_depth, 25, True)
    for i, (x, y) in enumerate(hardware.esp_holes(d)):
        items[f"bolt_esp_{i}"] = _screw(x, y, d.esp_z + d.board + 3.2, 10)
    for i, (x, y) in enumerate(hardware.jack_holes(d)):
        items[f"bolt_jack_{i}"] = _screw(x, y, 19, 16)
    return items


def on_bed(name, part):
    if name in {"cover", "halo_mask", "floor", "cassette", "frame", "jack_bridge"}:
        part = Rot(180, 0, 0) * part
    box = part.bounding_box()
    return Pos(-box.center().X, -box.center().Y, -box.min.Z) * part


def drawings(out, d):
    for name, profile in {
        "skip_plate": Pos(-d.key_step, -d.key_y) * transport.plate_outline(d, d.key_step),
        "play_plate": Pos(0, -d.key_y) * transport.plate_outline(d, 0),
        "clear_lens": RectangleRounded(d.window_w, d.window_d, 2),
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
    led.drawings(out, SIZE)
    models = out / "3mf"
    plain_cover = player.cover(SIZE)
    prints = printed(SIZE, plain_cover)
    parts = prints | hardware_parts(SIZE)
    colours = {}
    for name, part in parts.items():
        if len(part.solids()) != 1 or not part.is_valid:
            raise ValueError(f"{name} must be a single valid solid")
        colours[name] = COLOURS.get(name, "#30353C" if name.startswith("mx_") else "#92A5A9")
        part.label = name
        part.color = Color(colours[name])
        if name in prints:
            material = "TPU" if name in {"sole", "surround"} else "PETG"
            export_part(
                part,
                name,
                out / "print" / f"{name}.stl",
                out / "parts" / f"{name}.step",
                models / material,
            )
        export_stl(part, out / "display" / f"{name}.stl", tolerance=0.04, angular_tolerance=0.20)
    # Keep mutually exclusive trays off the same print list.
    alternative = out / "variants" / "tray-for-3mm-reader-holes"
    alternative.parent.mkdir(exist_ok=True)
    export_part(
        player.tray(SMALL_HOLES),
        "tray",
        alternative.with_suffix(".stl"),
        alternative.with_suffix(".step"),
        models / "variants",
    )
    plain = alternative.parent / "cover-unlit"
    export_part(
        plain_cover,
        "cover",
        plain.with_suffix(".stl"),
        plain.with_suffix(".step"),
        models / "variants",
    )
    for path in out.glob("halo-*.dxf"):
        shutil.copyfile(path, models / path.name)
    export_step(parts["halo"], out / "parts/halo.step")
    shutil.copyfile(out / "parts/halo.step", models / "halo.step")
    shutil.copyfile(Path(__file__).with_name("printing.md"), models / "README.md")
    (out / "display" / "colours.json").write_text(json.dumps(colours, indent=2))
    export_step(Compound(children=list(parts.values())), out / "Sundae.step")
    led.package(out, parts)


if __name__ == "__main__":
    build(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("out/sundae2"))
