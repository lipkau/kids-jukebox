"""Check both standard 3MF materials and the volumes PrusaSlicer uses for tool changes."""

from xml.etree import ElementTree as ET
from zipfile import ZipFile

import lib3mf
import pytest

from sundae.build import COLOURS, SIZE, export_part
from sundae.player import key


@pytest.mark.parametrize(
    ("name", "face_z", "symbol"),
    [("previous", 11.4, "#153644"), ("next", 11.4, "#153644"), ("play_pause", 13, "#FFEFCF")],
)
def test_key_colour_volumes(tmp_path, name, face_z, symbol):
    body = key(SIZE, SIZE.keys[name])
    export_part(body, name, tmp_path / f"{name}.stl", tmp_path / f"{name}.step", tmp_path)
    path = tmp_path / f"{name}.3mf"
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
