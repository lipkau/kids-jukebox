"""Check both standard 3MF materials and the volumes PrusaSlicer uses for tool changes."""

from xml.etree import ElementTree as ET
from zipfile import ZipFile

import lib3mf
import numpy as np
import pytest

from sundae.build import COLOURS, SIZE, export_part
from sundae.indx import export_plates
from sundae.player import key


@pytest.fixture(scope="module")
def key_files(tmp_path_factory):
    directory = tmp_path_factory.mktemp("keys")
    for name, x in SIZE.keys.items():
        export_part(
            key(SIZE, x), name, directory / f"{name}.stl", directory / f"{name}.step", directory
        )
    return directory


@pytest.fixture(scope="module")
def indx_plates(key_files, tmp_path_factory):
    directory = tmp_path_factory.mktemp("plates")
    export_plates(key_files, directory)
    return directory


@pytest.mark.parametrize(
    ("name", "face_z", "symbol"),
    [("previous", 11.4, "#153644"), ("next", 11.4, "#153644"), ("play_pause", 13, "#FFEFCF")],
)
def test_key_colour_volumes(key_files, name, face_z, symbol):
    path = key_files / f"{name}.3mf"
    model = lib3mf.get_wrapper().CreateModel()
    reader = model.QueryReader("3mf")
    reader.SetStrictModeActive(True)
    reader.ReadFromFile(str(path))
    assert reader.GetWarningCount() == 0
    assert model.GetBuildItems().Count() == 1

    with ZipFile(path) as archive:
        root = ET.fromstring(archive.read("3D/3dmodel.model"))
        config = ET.fromstring(archive.read("Metadata/Slic3r_PE_model.config"))
        assert "Metadata/Slic3r_PE.config" not in archive.namelist()
    obj = root.find(".//{*}object")
    assert config.find("object").get("id") == obj.get("id")
    assert [b.get("displaycolor") for b in root.findall(".//{*}base")] == [
        COLOURS[name] + "FF",
        symbol + "FF",
    ]
    volumes = config.findall("object/volume")
    assert len(volumes) == 2
    vertices = [float(v.get("z")) for v in obj.findall(".//{*}vertex")]
    triangles = obj.findall(".//{*}triangle")
    cursor = 0
    for i, volume in enumerate(volumes):
        meta = {m.get("key"): m.get("value") for m in volume.findall("metadata")}
        assert meta["extruder"] == str(i + 1)
        assert meta["name"].startswith(("Cap", "Symbol")[i])
        assert int(volume.get("firstid")) == cursor
        end = int(volume.get("lastid")) + 1
        faces = triangles[cursor:end]
        assert {f.get("p1", obj.get("pindex")) for f in faces} == {str(i)}
        heights = [vertices[int(f.get(v))] for f in faces for v in ("v1", "v2", "v3")]
        limits = (0, face_z) if i == 0 else (face_z, face_z + SIZE.relief)
        assert (min(heights), max(heights)) == pytest.approx(limits)
        cursor = end
    assert cursor == len(triangles)


@pytest.mark.parametrize(
    ("filename", "centres"),
    [
        ("01_Tasten/01-Skip.3mf", {"previous": 120, "next": 178}),
        ("01_Tasten/02-Play-Pause.3mf", {"play_pause": 149}),
        (
            "03_Alternativen/Sundae-INDX-4-Farben.3mf",
            {"previous": 87, "play_pause": 149, "next": 211},
        ),
    ],
)
def test_indx_preserves_registered_keys(indx_plates, key_files, filename, centres):
    path = indx_plates / filename
    model = lib3mf.get_wrapper().CreateModel()
    reader = model.QueryReader("3mf")
    reader.SetStrictModeActive(True)
    reader.ReadFromFile(str(path))
    assert reader.GetWarningCount() == 0
    assert model.GetBuildItems().Count() == len(centres)
    with ZipFile(path) as archive:
        root = ET.fromstring(archive.read("3D/3dmodel.model"))
        cfg = ET.fromstring(archive.read("Metadata/Slic3r_PE_model.config"))
        assert "Metadata/Slic3r_PE.config" not in archive.namelist()
    items = root.findall(".//{*}item")
    assert all("transform" not in item.attrib for item in items)
    objects = {o.get("id"): o for o in root.findall(".//{*}object")}
    assert {objects[item.get("objectid")].get("name") for item in items} == set(centres)
    for oid, obj in objects.items():
        name = obj.get("name")
        with ZipFile(key_files / f"{name}.3mf") as key_file:
            original = ET.fromstring(key_file.read("3D/3dmodel.model"))
            settings = ET.fromstring(key_file.read("Metadata/Slic3r_PE_model.config"))
        # Every vertex, including the floating symbol, must move by the same amount.
        assert vertices(obj) == pytest.approx(vertices(original) + [centres[name], 137.5, 0])
        group = root.find(f".//{{*}}basematerials[@id='{obj.get('pid')}']")
        assert [c.attrib for c in group] == [c.attrib for c in original.findall(".//{*}base")]
        assert all(
            t.get("pid", obj.get("pid")) == obj.get("pid") for t in obj.findall(".//{*}triangle")
        )
        volumes = cfg.findall(f"object[@id='{oid}']/volume")
        assert [v.attrib for v in volumes] == [v.attrib for v in settings.findall("object/volume")]
        tools = [v.find("metadata[@key='extruder']").get("value") for v in volumes]
        assert tools == (["3", "4"] if name == "play_pause" else ["1", "2"])


def vertices(root):
    return np.array([[float(v.get(c)) for c in "xyz"] for v in root.findall(".//{*}vertex")])
