from xml.etree import ElementTree as ET
from zipfile import ZipFile

import pytest

from sundae import build as build_module
from sundae import indx
from sundae.parts import KEY_TOOLS, NOSE_VARIANTS, PRINTS, VARIANTS


def test_cassette_carries_two_tools():
    assert PRINTS["cassette"].tools == (3, 6)
    assert KEY_TOOLS["cassette"] == (3, 6)
    assert not PRINTS["cassette"].flipped


def test_nose_variants_reuse_the_geometry():
    assert set(NOSE_VARIANTS) <= set(VARIANTS)
    assert all(VARIANTS[k] == "cassette" for k in NOSE_VARIANTS)
    assert all(1 <= t <= 8 for t in NOSE_VARIANTS.values())


@pytest.fixture(scope="module")
def package_dir(tmp_path_factory):
    """One real build plus the INDX package, shared by the package assertions."""
    source = tmp_path_factory.mktemp("sundae-src")
    dest = tmp_path_factory.mktemp("sundae-indx")
    build_module.build(source)
    indx.package(source, dest, "test")
    return dest


def _volumes(path):
    with ZipFile(path) as archive:
        config = ET.fromstring(archive.read("Metadata/Slic3r_PE_model.config"))
    return [
        (
            volume.find("metadata[@key='extruder']").get("value"),
            volume.find("metadata[@key='name']").get("value"),
        )
        for volume in config.findall("object/volume")
    ]


def test_package_ships_the_cassette_with_two_tools(package_dir):
    assert _volumes(package_dir / "02_Teile" / "PETG" / "cassette.3mf") == [
        ("3", "Cassette"),
        ("6", "Noses"),
    ]


@pytest.mark.parametrize(
    ("variant", "tools"), [("cassette-white", ["3", "4"]), ("cassette-yellow", ["3", "1"])]
)
def test_package_ships_the_nose_variants(package_dir, variant, tools):
    path = package_dir / "03_Alternativen" / f"{variant}.3mf"
    assert [tool for tool, _name in _volumes(path)] == tools
