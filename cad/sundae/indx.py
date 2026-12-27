"""Assign the INDX tools from sundae.parts and write the INDX print package."""

import argparse
import shutil
from pathlib import Path
from uuid import uuid4
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile

from .dims import SIZE
from .parts import KEY_TOOLS, NOSE_VARIANTS
from .parts import tool as part_tool
from .printing import PAUSE_FILE as PAUSE
from .printing import ROLES

MODEL = "3D/3dmodel.model"
CONFIG = "Metadata/Slic3r_PE_model.config"
RELS = "3D/_rels/3dmodel.model.rels"
SLIC3R = "http://schemas.slic3r.org/3mf/2017/06/model"
CORE = "{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}"
PRODUCTION = "{http://schemas.microsoft.com/3dmanufacturing/production/2015/06}"
# Tool numbers are one-based in PrusaSlicer. Swatches use Prusa's measured HueForge values.
FILAMENTS = {
    1: ("Prusament PETG Mango Yellow", "#F2B706"),
    2: ("Prusament PETG Ocean Blue", "#1A4C54"),
    3: ("Prusament PETG Lipstick Red", "#BB2E32"),
    4: ("Prusament PETG Signal White", "#E5E0E1"),
    5: ("Prusament TPU 95A Jet Black", "#232323"),
    6: ("Prusament PETG Jet Black", "#292B2B"),
}
# X centres in mm on the 298 × 275 mm bed. Keep each cap and its mark together.
PLATES = {
    "01_Tasten/01-Skip.3mf": {"previous": 120, "next": 178},
    "01_Tasten/02-Play-Pause.3mf": {"play_pause": 149},
    "03_Alternativen/Sundae-INDX-4-Farben.3mf": {"previous": 87, "play_pause": 149, "next": 211},
}


def _position(obj, x, y):
    # PrusaSlicer 2.9.2 applied a build-item transform to the cap alone.
    # Place both volumes in bed coordinates and leave the instance at identity.
    for vertex in obj.iter(CORE + "vertex"):
        vertex.set("x", str(float(vertex.get("x")) + x))
        vertex.set("y", str(float(vertex.get("y")) + y))


def _plate(source, path, centres, y=137.5, tools=None):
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
        _position(obj, x, y)
        objects.append(obj)
        item = original.find(f".//{CORE}item")
        item.set("objectid", mesh_id)
        build.append(item)
        settings.set("id", mesh_id)
        settings.insert(0, ET.Element("metadata", type="object", key="name", value=name))
        assigned = tools or KEY_TOOLS[name]
        for base, volume, tool, role in zip(
            group, settings.findall("volume"), assigned, ROLES[: len(assigned)], strict=True
        ):
            label = _swatch(base, tool)
            volume.find("metadata[@key='name']").set("value", f"{role} · {label}")
            volume.find("metadata[@key='extruder']").set("value", str(tool))
        config.append(settings)

    resources.extend(objects)
    _write_model(path, model, config, source / f"{next(iter(centres))}.3mf")


def _swatch(base, tool):
    label, colour = FILAMENTS[tool]
    base.set("name", label)
    base.set("displaycolor", colour + "FF")
    return label


def export_single_part(part, path, template):
    tool = part_tool(part.stem)
    with ZipFile(part) as archive:
        model = ET.fromstring(archive.read(MODEL))
    mesh = model.find(f".//{CORE}object")
    label = _swatch(model.find(f".//{CORE}base"), tool)
    config = ET.Element("config")
    settings = ET.SubElement(config, "object", id=mesh.get("id"), instances_count="1")
    ET.SubElement(settings, "metadata", type="object", key="name", value=part.stem)
    ET.SubElement(settings, "metadata", type="object", key="extruder", value=str(tool))
    count = len(mesh.find(f".//{CORE}triangles"))
    volume = ET.SubElement(settings, "volume", firstid="0", lastid=str(count - 1))
    ET.SubElement(volume, "metadata", type="volume", key="name", value=label)
    with ZipFile(part) as archive:
        pause = PAUSE[1:] in archive.namelist() and archive.read(PAUSE[1:])
    _write_model(path, model, config, template, pause)


def _write_model(path, model, config, template, pause=None):
    # The generic key already declares PrusaSlicer's config attachment and content type.
    ET.register_namespace("", CORE[1:-1])
    ET.register_namespace("p", PRODUCTION[1:-1])
    path.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(template) as key, ZipFile(path, "w", compression=ZIP_DEFLATED) as plate:
        types, relations = key.read("[Content_Types].xml"), key.read(RELS)
        if pause:
            # Keep the stored pause from the generic file, see printing.pauses.
            types = types.replace(
                b'<Default Extension="model"',
                b'<Default Extension="xml" ContentType="text/xml"/>\n\t<Default Extension="model"',
            )
            relations = relations.replace(
                b"</Relationships>",
                f'\t<Relationship Type="{SLIC3R}" Target="{PAUSE}" Id="rel2"/>\n'
                "</Relationships>".encode(),
            )
            plate.writestr(PAUSE[1:], pause)
        plate.writestr("[Content_Types].xml", types)
        plate.writestr("_rels/.rels", key.read("_rels/.rels"))
        plate.writestr(RELS, relations)
        for entry, root in ((MODEL, model), (CONFIG, config)):
            plate.writestr(entry, ET.tostring(root, encoding="utf-8", xml_declaration=True))


def export_single_key(part, path, tools=None):
    _plate(part.parent, path, {part.stem: 0}, y=0, tools=tools)


def export_plates(source, dest):
    for filename, centres in PLATES.items():
        _plate(source, dest / filename, centres)
    for name in SIZE.keys:
        key = source / f"{name}.3mf"
        export_single_key(key, dest / "03_Alternativen/Einzeltasten" / key.name)


def package(source, dest, revision):
    models = source / "3mf"
    export_plates(models / "PETG", dest)
    shutil.copytree(source / "Lichtprobe", dest / "03_Alternativen/Lichtprobe", dirs_exist_ok=True)
    notes = Path(__file__).with_name("indx-de.txt").read_text(encoding="utf-8")
    (dest / "00_Druckhinweise.txt").write_text(
        notes.replace("{revision}", revision), encoding="utf-8-sig"
    )
    cad = dest / "04_CAD"
    (cad / "Einzelteile").mkdir(parents=True, exist_ok=True)
    (cad / "Zuschnitt").mkdir(exist_ok=True)
    for part in models.glob("*/*.3mf"):
        variant = part.parent.name == "variants"
        folder = dest / "03_Alternativen" if variant else dest / "02_Teile" / part.parent.name
        if part.stem in SIZE.keys:
            pass  # keys reach 01_Tasten and Einzeltasten through export_plates
        elif part.stem in KEY_TOOLS or part.stem in NOSE_VARIANTS:
            # Multi-volume, non-key part (cassette and its nose variants): ship the
            # build's two-volume file unchanged so volumes and tool config survive.
            folder.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(part, folder / part.name)
        else:
            export_single_part(part, folder / part.name, models / "PETG/previous.3mf")
        if part.stem in NOSE_VARIANTS:
            continue  # a nose variant is the cassette geometry; it has no own STEP
        step = source / ("variants" if variant else "parts") / f"{part.stem}.step"
        if step.exists():
            shutil.copyfile(step, cad / "Einzelteile" / step.name)
    shutil.copyfile(source / "Sundae.step", cad / "Sundae.step")
    for drawing in source.glob("*.dxf"):
        shutil.copyfile(drawing, cad / "Zuschnitt" / drawing.name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision", help="Git commit for the assembly guide in the print notes")
    package(Path("out/sundae2"), Path("out/indx"), parser.parse_args().revision)
