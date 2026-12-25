"""Print colours and PrusaSlicer volume assignments without a machine profile."""

from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

import lib3mf
import numpy as np
from build123d import Pos, export_stl

from . import player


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


def export_print_stl(shape, path):
    export_stl(shape, path, tolerance=0.025, angular_tolerance=0.16)
    snap_stl_zeros(path)


def _read_mesh(stl):
    model = lib3mf.get_wrapper().CreateModel()
    model.QueryReader("stl").ReadFromFile(str(stl))
    model.SetUnit(lib3mf.ModelUnit.MilliMeter)
    objects = model.GetMeshObjects()
    if objects.Count() != 1 or not objects.MoveNext():
        raise ValueError(f"{stl} must contain one printable mesh")
    mesh = objects.GetCurrentMeshObject()
    if not mesh.IsManifoldAndOriented():
        raise ValueError(f"{stl} is open or inconsistently wound")
    return model, mesh


def _material(group, name, colour):
    rgba = bytes.fromhex(colour.lstrip("#") + "FF")
    return group.AddMaterial(f"{name} {colour}", lib3mf.Color(*rgba))


ROLES = ("Cap", "Symbol", "Liner")


def _assign_volumes(model, mesh, ranges, colours):
    # PrusaSlicer indexes volumes by inclusive triangle ranges in one object.
    # This keeps the floating glyphs aligned even when the plate is rearranged.
    root = ET.Element("config")
    obj = ET.SubElement(root, "object", id=str(mesh.GetResourceID()), instances_count="1")
    for tool, (label, (start, end)) in enumerate(zip(ROLES, ranges, strict=False), start=1):
        volume = ET.SubElement(obj, "volume", firstid=str(start), lastid=str(end - 1))
        ET.SubElement(
            volume, "metadata", type="volume", key="name", value=f"{label} {colours[tool - 1]}"
        )
        ET.SubElement(volume, "metadata", type="volume", key="extruder", value=str(tool))
    model.AddCustomContentType("config", "text/xml")
    config = model.AddAttachment(
        "/Metadata/Slic3r_PE_model.config", "http://schemas.slic3r.org/3mf/2017/06/model"
    )
    config.ReadFromBuffer(ET.tostring(root, encoding="utf-8", xml_declaration=True))


def export_key_3mf(destination, d, name, colours, layers):
    x = d.keys[name]
    placement = Pos(-x, -d.key_y, -d.key_bottom)
    with TemporaryDirectory() as tmp:
        meshes = []
        for i, shape in enumerate(layers):
            stl = Path(tmp) / f"{i}.stl"
            export_print_stl(placement * shape, stl)
            meshes.append(_read_mesh(stl))
    model, cap = meshes[0]
    # Preserve separate closed surfaces at the shared Z plane. Welding them
    # would lose the material boundary. The STEP and STL remain one solid.
    vertices, triangles, ranges = [], [], []
    for _, mesh in meshes:
        indices = mesh.GetTriangleIndices()
        for triangle in indices:
            triangle.Indices[:] = [v + len(vertices) for v in triangle.Indices]
        ranges.append((len(triangles), len(triangles) + len(indices)))
        vertices += mesh.GetVertices()
        triangles += indices
    cap.SetGeometry(vertices, triangles)
    if not cap.IsManifoldAndOriented():
        raise ValueError(f"{name} has invalid colour volumes")
    group = model.AddBaseMaterialGroup()
    group_id = group.GetUniqueResourceID()
    materials = [_material(group, role, c) for role, c in zip(ROLES, colours, strict=False)]
    cap.SetObjectLevelProperty(group_id, materials[0])
    cap.SetAllTriangleProperties(
        [
            lib3mf.TriangleProperties(group_id, (material,) * 3)
            for material, (start, end) in zip(materials, ranges, strict=True)
            for _ in range(end - start)
        ]
    )
    _assign_volumes(model, cap, ranges, colours)
    cap.SetName(name)
    destination.mkdir(parents=True, exist_ok=True)
    model.QueryWriter("3mf").WriteToFile(str(destination / f"{name}.3mf"))


PAUSE_FILE = "/Metadata/Prusa_Slicer_custom_gcode_per_print_z.xml"
# PrusaSlicer applies a stored pause only to a 3MF that it opens as a project.
# This marks the file as one without a printer, print or filament profile.
APPLICATION = "PrusaSlicer-2.9.0"


def pauses(d):
    """Print heights for the parts that take an insert, keyed by part name.

    PrusaSlicer pauses before the first layer at or above the stored height.
    Storing it just above the last open layer stops before the cover at any layer height.
    """
    return {
        "cassette": (d.pause + 0.05, "Insert the NFC sticker"),
        "frame": (d.pane_pause + 0.05, "Insert the clear pane"),
    }


def pause_xml(height, message):
    root = ET.Element("custom_gcodes_per_print_z", bed_idx="0")
    # Type 1 is PausePrint. The printer profile supplies the actual pause command.
    ET.SubElement(
        root,
        "code",
        print_z=f"{height:.2f}",
        type="1",
        extruder="1",
        color="",
        extra=message,
        gcode="M601",
    )
    ET.SubElement(root, "mode", value="SingleExtruder")
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def _add_pause(model, height, message):
    model.AddCustomContentType("xml", "text/xml")
    model.GetMetaDataGroup().AddMetaData("", "Application", APPLICATION, "xs:string", False)
    attachment = model.AddAttachment(PAUSE_FILE, "http://schemas.slic3r.org/3mf/2017/06/model")
    attachment.ReadFromBuffer(pause_xml(height, message))


def export_3mf(stl, destination, d, colour):
    name = stl.stem
    if name in d.keys:
        contrast = "#FFEFCF" if name == "play_pause" else "#153644"
        layers = player.key_layers(d, d.keys[name])
        return export_key_3mf(destination, d, name, (colour, contrast), layers)
    model, mesh = _read_mesh(stl)
    group = model.AddBaseMaterialGroup()
    material = _material(group, name, colour)
    mesh.SetObjectLevelProperty(group.GetUniqueResourceID(), material)
    mesh.SetName(name)
    if name in pauses(d):
        _add_pause(model, *pauses(d)[name])
    destination.mkdir(parents=True, exist_ok=True)
    model.QueryWriter("3mf").WriteToFile(str(destination / f"{name}.3mf"))
