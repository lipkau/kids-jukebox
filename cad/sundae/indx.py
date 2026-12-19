"""Arrange the exported Sundae keys for four tools without changing the generic files."""

import argparse
import shutil
from pathlib import Path
from uuid import uuid4
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile

MODEL = "3D/3dmodel.model"
CONFIG = "Metadata/Slic3r_PE_model.config"
CORE = "{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}"
PRODUCTION = "{http://schemas.microsoft.com/3dmanufacturing/production/2015/06}"
TOOLS = {"previous": (1, 2), "play_pause": (3, 4), "next": (1, 2)}
# X centres in mm on the 298 × 275 mm bed. Keep each cap and its mark together.
PLATES = {
    "01_Tasten/01-Skip.3mf": {"previous": 120, "next": 178},
    "01_Tasten/02-Play-Pause.3mf": {"play_pause": 149},
    "03_Alternativen/Sundae-INDX-4-Farben.3mf": {"previous": 87, "play_pause": 149, "next": 211},
}


def _position(obj, x):
    # PrusaSlicer 2.9.2 applied a build-item transform to the cap alone.
    # Place both volumes in bed coordinates and leave the instance at identity.
    for vertex in obj.iter(CORE + "vertex"):
        vertex.set("x", str(float(vertex.get("x")) + x))
        vertex.set("y", str(float(vertex.get("y")) + 137.5))


def _plate(source, path, centres):
    ET.register_namespace("", CORE[1:-1])
    ET.register_namespace("p", PRODUCTION[1:-1])
    model = ET.Element(CORE + "model", unit="millimeter")
    ET.SubElement(model, CORE + "metadata", name="Title").text = path.stem
    ET.SubElement(
        model, CORE + "metadata", name="Copyright"
    ).text = "© 2026 Oliver Lipkau | CC BY-SA 4.0 | kids-jukebox | Four-colour plate layout"
    resources = ET.SubElement(model, CORE + "resources")
    build = ET.SubElement(model, CORE + "build", {PRODUCTION + "UUID": str(uuid4())})
    config = ET.Element("config")
    objects = []
    for index, (name, x) in enumerate(centres.items(), 1):
        with ZipFile(source / f"{name}.3mf") as key:
            original = ET.fromstring(key.read(MODEL))
            settings = ET.fromstring(key.read(CONFIG)).find("object")
        # Meshes and material groups share the same 3MF resource ID space.
        mesh_id, group_id = str(index), str(index + len(centres))
        group = original.find(f".//{CORE}basematerials")
        group.set("id", group_id)
        resources.append(group)
        obj = original.find(f".//{CORE}object")
        obj.set("id", mesh_id)
        obj.set("pid", group_id)
        for triangle in obj.iter(CORE + "triangle"):
            if "pid" in triangle.attrib:
                triangle.set("pid", group_id)
        _position(obj, x)
        objects.append(obj)
        item = original.find(f".//{CORE}item")
        item.set("objectid", mesh_id)
        build.append(item)
        settings.set("id", mesh_id)
        settings.insert(0, ET.Element("metadata", type="object", key="name", value=name))
        for volume, tool in zip(settings.findall("volume"), TOOLS[name], strict=True):
            volume.find("metadata[@key='extruder']").set("value", str(tool))
        config.append(settings)

    resources.extend(objects)
    path.parent.mkdir(parents=True, exist_ok=True)
    template = source / f"{next(iter(centres))}.3mf"
    with ZipFile(template) as key, ZipFile(path, "w", compression=ZIP_DEFLATED) as plate:
        for entry in ("[Content_Types].xml", "_rels/.rels", "3D/_rels/3dmodel.model.rels"):
            plate.writestr(entry, key.read(entry))
        for entry, root in ((MODEL, model), (CONFIG, config)):
            plate.writestr(entry, ET.tostring(root, encoding="utf-8", xml_declaration=True))


def export_plates(source, dest):
    for filename, centres in PLATES.items():
        _plate(source, dest / filename, centres)


def package(source, dest, revision):
    models = source / "3mf"
    export_plates(models / "PETG", dest)
    notes = Path(__file__).with_name("indx-de.txt").read_text()
    (dest / "00_Druckhinweise.txt").write_text(
        notes.replace("{revision}", revision), encoding="utf-8-sig"
    )
    cad = dest / "04_CAD"
    (cad / "Einzelteile").mkdir(parents=True, exist_ok=True)
    (cad / "Zuschnitt").mkdir(exist_ok=True)
    for part in models.glob("*/*.3mf"):
        variant = part.parent.name == "variants"
        if part.stem in TOOLS:
            folder = dest / "03_Alternativen/Einzeltasten"
        elif variant:
            folder = dest / "03_Alternativen"
        else:
            folder = dest / "02_Teile" / part.parent.name
        folder.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(part, folder / part.name)
        step = source / ("variants" if variant else "parts") / f"{part.stem}.step"
        shutil.copyfile(step, cad / "Einzelteile" / step.name)
    shutil.copyfile(source / "Sundae.step", cad / "Sundae.step")
    for drawing in source.glob("*.dxf"):
        shutil.copyfile(drawing, cad / "Zuschnitt" / drawing.name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision", help="Git commit for the assembly guide in the print notes")
    package(Path("out/sundae2"), Path("out/indx"), parser.parse_args().revision)
