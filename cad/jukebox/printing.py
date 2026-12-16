"""One registered multipart 3MF build item per print, in bed coordinates."""

from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile

from build123d import Part, Pos, Rot

from .assembly import BLUE, CLEAR, CREAM, NAVY, RED, Item
from .dims import DIMS, Dims

MATERIALS = {
    BLUE: "Blue PETG",
    CREAM: "Cream PETG",
    NAVY: "Navy PETG",
    RED: "Red PETG",
    CLEAR: "Translucent PETG",
    "#3b3b3b": "Charcoal TPU",
}
# Rotate about X to put the chosen bed face at minimum Z.
ROTATIONS = {
    "front": 90,
    "body": -90,
    "base": 0,
    "sole": 0,
    "key_plate": 0,
    "switch_tray": 0,
    "cassette": 90,
}
CORE = "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"
TYPES = """<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>
<Default Extension="config" ContentType="application/xml"/>
<Default Extension="xml" ContentType="application/xml"/></Types>"""
# Bambu Studio's and OrcaSlicer's codes for a pause, in custom_gcode_per_layer.xml.
PAUSE = 1
PAUSE_GCODE = "M400 U1"
RELS = """<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rel0" Target="/3D/3dmodel.model"
 Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>"""


def on_bed(owner: str, items: list[Item]) -> list[tuple[Item, Part]]:
    turn = Rot(ROTATIONS[owner], 0, 0)
    bodies = [(i, turn * i.shape) for i in items if i.name == owner or i.fused_to == owner]
    shift = Pos(0, 0, -min(shape.bounding_box().min.Z for _, shape in bodies))
    return [(i, shift * shape) for i, shape in bodies]


def _mesh(obj: ET.Element, shape: Part):
    mesh = ET.SubElement(obj, "mesh")
    vertices = ET.SubElement(mesh, "vertices")
    triangles = ET.SubElement(mesh, "triangles")
    points, faces = shape.tessellate(0.05, 0.2)
    # OCCT repeats shared vertices on adjacent faces. Weld before writing indexed triangles.
    unique = {}
    indices = []
    for p in points:
        key = tuple(round(c, 6) for c in p)
        if key not in unique:
            unique[key] = str(len(unique))
            ET.SubElement(vertices, "vertex", dict(zip("xyz", map(str, key), strict=True)))
        indices.append(unique[key])
    for a, b, c in faces:
        if len({indices[a], indices[b], indices[c]}) == 3:
            ET.SubElement(triangles, "triangle", v1=indices[a], v2=indices[b], v3=indices[c])


def object_settings(owner: str, d: Dims) -> dict[str, str]:
    """Slicer settings that the part needs, stored on its object so they travel with the 3MF."""
    if owner != "cassette":
        return {}
    # The tag's pocket is bridged in the layer after the pause. A thick bridge hangs a nozzle
    # width below that layer, so plain bridges; and the whole back over the tag stays solid.
    return {
        "thick_bridges": "0",
        "top_shell_layers": str(round(d.tag_cover / d.layer_height)),
    }


def pauses(owner: str, d: Dims) -> list[float]:
    """Top of each layer the printer pauses before: the cassette's, after the tag's pocket."""
    return [round(d.tag_pause_z + d.layer_height, 3)] if owner == "cassette" else []


def _pause_file(heights: list[float]) -> bytes:
    gcodes = ET.Element("custom_gcodes_per_layer")
    plate = ET.SubElement(gcodes, "plate")
    ET.SubElement(plate, "plate_info", id="1")
    for z in heights:
        ET.SubElement(
            plate,
            "layer",
            top_z=f"{z:g}",
            type=str(PAUSE),
            extruder="1",
            color="",
            extra="",
            gcode=PAUSE_GCODE,
        )
    ET.SubElement(plate, "mode", value="MultiExtruder")
    return ET.tostring(gcodes, encoding="utf-8")


def export_print(path: Path, owner: str, items: list[Item], d: Dims = DIMS):
    bodies = on_bed(owner, items)
    model = ET.Element("model", unit="millimeter", xmlns=CORE)
    resources = ET.SubElement(model, "resources")
    materials = ET.SubElement(resources, "basematerials", id="1")
    colors = list(dict.fromkeys(i.color for i, _ in bodies))
    for color in colors:
        ET.SubElement(materials, "base", name=MATERIALS[color], displaycolor=color)
    config = ET.Element("config")
    root_id = str(len(bodies) + 2)
    settings = ET.SubElement(config, "object", id=root_id)
    ET.SubElement(settings, "metadata", key="name", value=owner)
    for key, value in object_settings(owner, d).items():
        ET.SubElement(settings, "metadata", key=key, value=value)
    for index, (item, shape) in enumerate(bodies, 2):
        slot = colors.index(item.color)
        label = f"{item.name} - {MATERIALS[item.color]}"
        obj = ET.SubElement(
            resources, "object", id=str(index), type="model", name=label, pid="1", pindex=str(slot)
        )
        _mesh(obj, shape)
        part = ET.SubElement(settings, "part", id=str(index), subtype="normal_part")
        ET.SubElement(part, "metadata", key="name", value=label)
        ET.SubElement(part, "metadata", key="extruder", value=str(slot + 1))
    root = ET.SubElement(resources, "object", id=root_id, type="model", name=owner)
    components = ET.SubElement(root, "components")
    for index in range(2, len(bodies) + 2):
        ET.SubElement(components, "component", objectid=str(index))
    ET.SubElement(ET.SubElement(model, "build"), "item", objectid=root_id)
    with ZipFile(path, "w", compression=ZIP_DEFLATED) as archive:
        archive.writestr("[Content_Types].xml", TYPES)
        archive.writestr("_rels/.rels", RELS)
        archive.writestr("3D/3dmodel.model", ET.tostring(model, encoding="utf-8"))
        archive.writestr("Metadata/model_settings.config", ET.tostring(config, encoding="utf-8"))
        if heights := pauses(owner, d):
            archive.writestr("Metadata/custom_gcode_per_layer.xml", _pause_file(heights))
