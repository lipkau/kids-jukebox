"""Build print-oriented 3MF and STL files, cutting outlines and a populated STEP assembly."""

import json
import shutil
import sys
from pathlib import Path

import lib3mf
import numpy as np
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

from . import hardware, player, tape, transport
from .dims import SIZE, SMALL_HOLES, Deck

COLOURS = {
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
}


def printed(d: Deck):
    items = {
        "tray": player.tray(d),
        "sole": player.sole(d),
        "cover": player.cover(d),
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
    for i, (x, y) in enumerate(d.screw_xys):
        items[f"bolt_shell_{i}"] = _screw(x, y, d.head_depth, 25, True)
    for i, (x, y) in enumerate(hardware.esp_holes(d)):
        items[f"bolt_esp_{i}"] = _screw(x, y, d.esp_z + d.board + 3.2, 10)
    for i, (x, y) in enumerate(hardware.jack_holes(d)):
        items[f"bolt_jack_{i}"] = _screw(x, y, 19, 16)
    return items


def on_bed(name, part):
    if name in {"cover", "floor", "cassette", "frame", "jack_bridge"}:
        part = Rot(180, 0, 0) * part
    box = part.bounding_box()
    return Pos(-box.center().X, -box.center().Y, -box.min.Z) * part


def snap_stl_zeros(path):
    # OCCT rotates adjacent faces independently. Coordinates on the print bed
    # or a symmetry plane can differ by 1e-14 mm even in the binary STL.
    facets = np.memmap(
        path,
        dtype=[("normal", "<3f"), ("points", "<f", (3, 3)), ("attribute", "<u2")],
        offset=84,
        mode="r+",
    )
    points = facets["points"]
    points[np.abs(points) < 1e-6] = 0
    facets.flush()


def drawings(out, d):
    for name, profile in {
        "skip_plate": Pos(-d.key_step, -d.key_y) * transport.plate_outline(d, d.key_step),
        "play_plate": Pos(0, -d.key_y) * transport.plate_outline(d, 0),
        "clear_lens": RectangleRounded(d.window_w, d.window_d, 2),
    }.items():
        doc = ExportDXF()
        doc.add_shape(profile)
        doc.write(out / f"{name}.dxf")


def export_3mf(stl, destination):
    # Reuse the bed-oriented, seam-corrected triangulation, including the closed NFC cavity.
    model = lib3mf.get_wrapper().CreateModel()
    model.QueryReader("stl").ReadFromFile(str(stl))
    model.SetUnit(lib3mf.ModelUnit.MilliMeter)
    objects = model.GetMeshObjects()
    if objects.Count() != 1 or not objects.MoveNext():
        raise ValueError(f"{stl} must contain one printable mesh")
    mesh = objects.GetCurrentMeshObject()
    if not mesh.IsManifoldAndOriented():
        raise ValueError(f"{stl} is open or inconsistently wound")
    mesh.SetName(stl.stem)
    destination.mkdir(parents=True, exist_ok=True)
    model.QueryWriter("3mf").WriteToFile(str(destination / f"{stl.stem}.3mf"))


def export_part(part, name, stl, step, models):
    export_stl(on_bed(name, part), stl, tolerance=0.025, angular_tolerance=0.16)
    snap_stl_zeros(stl)
    export_3mf(stl, models)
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
    shutil.copyfile(Path(__file__).with_name("printing.md"), models / "README.md")
    (out / "display" / "colours.json").write_text(json.dumps(colours, indent=2))
    export_step(Compound(children=list(parts.values())), out / "Sundae.step")


if __name__ == "__main__":
    build(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("out/sundae2"))
