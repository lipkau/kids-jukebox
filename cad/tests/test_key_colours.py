"""Check both standard 3MF materials and the volumes PrusaSlicer uses for tool changes."""

from xml.etree import ElementTree as ET
from zipfile import ZipFile

import lib3mf
import numpy as np
import pytest
from build123d import Box

from sundae.build import COLOURS, SIZE, export_part
from sundae.indx import FILAMENTS, export_plates, export_single_part
from sundae.player import key
from sundae.printing import PAUSE_FILE, export_3mf, export_print_stl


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
        ("03_Alternativen/Einzeltasten/previous.3mf", {"previous": 0}),
        ("03_Alternativen/Einzeltasten/play_pause.3mf", {"play_pause": 0}),
        ("03_Alternativen/Einzeltasten/next.3mf", {"next": 0}),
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
        y = 137.5 if centres[name] else 0
        assert vertices(obj) == pytest.approx(vertices(original) + [centres[name], y, 0])
        group = root.find(f".//{{*}}basematerials[@id='{obj.get('pid')}']")
        tools = [3, 4] if name == "play_pause" else [1, 2]
        assert [base.get("name") for base in group] == [FILAMENTS[t][0] for t in tools]
        assert [base.get("displaycolor") for base in group] == [
            FILAMENTS[t][1] + "FF" for t in tools
        ]
        assert all(
            t.get("pid", obj.get("pid")) == obj.get("pid") for t in obj.findall(".//{*}triangle")
        )
        volumes = cfg.findall(f"object[@id='{oid}']/volume")
        assert [v.attrib for v in volumes] == [v.attrib for v in settings.findall("object/volume")]
        for vol, tool in zip(volumes, tools, strict=True):
            assert vol.find("metadata[@key='extruder']").get("value") == str(tool)
            assert FILAMENTS[tool][0] in vol.find("metadata[@key='name']").get("value")


@pytest.mark.parametrize(
    ("tool", "spool", "parts"),
    [
        (1, "PETG Mango Yellow", "previous_plate next_plate play_pause_plate"),
        (
            2,
            "PETG Ocean Blue",
            "tray tray-for-3mm-reader-holes floor previous_stop next_stop play_pause_stop",
        ),
        (3, "PETG Lipstick Red", "cassette frame"),
        (4, "PETG Signal White", "cover cover-unlit jack_bridge esp_clamp"),
        (5, "TPU 95A Jet Black", "sole surround"),
        (6, "PETG Jet Black", "halo_left halo_right halo_mask"),
    ],
)
def test_indx_single_material_parts(key_files, tmp_path, tool, spool, parts):
    for name in parts.split():
        stl = tmp_path / f"{name}.stl"
        export_print_stl(Box(1, 2, 3), stl)
        export_3mf(stl, tmp_path, SIZE, "#ABCDEF")
        src = stl.with_suffix(".3mf")
        dest = tmp_path / "indx" / src.name
        export_single_part(src, dest, key_files / "previous.3mf")
        model = lib3mf.get_wrapper().CreateModel()
        reader = model.QueryReader("3mf")
        reader.SetStrictModeActive(True)
        reader.ReadFromFile(str(dest))
        assert reader.GetWarningCount() == 0
        with ZipFile(src) as original, ZipFile(dest) as out:
            assert "Metadata/Slic3r_PE_model.config" not in original.namelist()
            assert "Metadata/Slic3r_PE.config" not in out.namelist()
            root = ET.fromstring(out.read("3D/3dmodel.model"))
            mesh = root.find(".//{*}object")
            assert vertices(mesh) == pytest.approx(
                vertices(ET.fromstring(original.read("3D/3dmodel.model")))
            )
            base = root.find(".//{*}base")
            assert base.get("name") == f"Prusament {spool}"
            assert base.get("displaycolor") == FILAMENTS[tool][1] + "FF"
            obj = ET.fromstring(out.read("Metadata/Slic3r_PE_model.config")).find("object")
            assert obj.get("id") == mesh.get("id")
            assert obj.find("metadata[@key='extruder']").get("value") == str(tool)
            volume = obj.find("volume")
            assert volume.get("firstid") == "0"
            assert int(volume.get("lastid")) + 1 == len(mesh.findall(".//{*}triangle"))
            assert volume.find("metadata[@key='name']").get("value") == base.get("name")
            assert (PAUSE_FILE[1:] in out.namelist()) == (name in ("cassette", "frame"))


def vertices(root):
    return np.array([[float(v.get(c)) for c in "xyz"] for v in root.findall(".//{*}vertex")])
