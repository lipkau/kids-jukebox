"""Bench kit exported separately from the standard player."""

from xml.etree import ElementTree as ET
from zipfile import ZipFile

import lib3mf
import pytest
from build123d import Box, Plane, Pos, Solid, Vector, import_step

from sundae import led, transport
from sundae.dims import SIZE


@pytest.fixture(scope="module")
def kit(tmp_path_factory):
    path = tmp_path_factory.mktemp("Lichtprobe")
    led.build(path, SIZE)
    notes = (path / "00-Liesmich.txt").read_text(encoding="utf-8-sig")
    for name in ("01-Lichttaste.3mf", "02-LED-Passprobe.3mf", "Lichtprobe.step"):
        assert name in notes and (path / name).is_file()
    return path


@pytest.fixture(scope="module")
def parts(kit):
    module = import_step(kit / "Lichtprobe.step")
    assert module.is_valid and len(module.solids()) == 12
    return {shape.label: shape for shape in module.children}


def overlap(a, b):
    common = a & b
    return sum(s.volume for s in common.solids()) if common else 0


def test_strip_and_wiring_through_travel(parts):
    d = SIZE
    fixed = [parts["Travel stop"], parts["Switch plate"], *(parts[f"MX {i}"] for i in range(1, 5))]
    strip = parts["Strip"]
    assert pytest.approx(2) == parts["Diffuser"].bounding_box().min.Z - strip.bounding_box().max.Z
    assert overlap(Pos(0, 0, -0.1) * strip, parts["Liner"]) > 1
    assert 3 * d.lead_diameter + 0.8 <= d.wire_width
    for travel in (0, d.travel / 2, d.travel):
        move = Pos(0, 0, -travel)
        wires = led.leads(d, travel)
        assert len(wires.solids()) == 1
        assert wires.distance_to(move * strip) < 1e-5
        assert wires.distance_to(parts["Board route"]) < 1e-5
        for obstacle in [*fixed, *(move * parts[k] for k in ("Key", "Liner", "Diffuser"))]:
            assert overlap(obstacle, wires) < 1e-5
            assert overlap(obstacle, move * strip) < 1e-5
    assert overlap(parts["Lead exit"], led.leads(d)) == pytest.approx(parts["Lead exit"].volume)


def test_contact_pads_and_travel(parts):
    d = SIZE
    cap, stop = parts["Key"], parts["Travel stop"]
    for x, y in transport.positions(d, 0):
        pad = Pos(x, y, d.key_bottom + 1) * Box(4.8, 4.8, 2)
        assert overlap(cap, pad) == pytest.approx(pad.volume)
    down = Pos(0, 0, -d.travel) * cap
    assert overlap(down, stop) < 1e-5
    assert overlap(Pos(0, 0, -0.1) * down, stop) > 1
    assert overlap(Pos(0, 0, -d.travel) * parts["Liner"], stop) < 1e-5


def test_diffuser_capture_and_light_path(parts):
    d = SIZE
    cap, diffuser, stop = parts["Key"], parts["Diffuser"], parts["Travel stop"]
    liner = parts["Liner"]
    assert overlap(cap, diffuser) < 1e-5
    # The cap and its bonded liner capture the flange from both sides.
    for shift in (-0.2, 0.2):
        moved = Pos(0, 0, shift) * diffuser
        assert overlap(cap, moved) + overlap(liner, moved) > 1
    # Trace straight paths to the back of the common flange, not a brightness prediction.
    for travel in (0, d.travel):
        start = Vector(0, d.key_y, parts["Strip"].bounding_box().max.Z - travel)
        down = Pos(0, 0, -travel) * cap
        z = diffuser.bounding_box().min.Z - travel
        for x, offset in [(-9, 6), (-9, -6), (-0.6, 0), (3.5, 6), (10, -6)]:
            ray = Vector(x, d.key_y + offset, z) - start
            beam = Solid.make_cylinder(0.05, ray.length, plane=Plane(start, z_dir=ray))
            assert overlap(beam, down) < 1e-5
            assert overlap(beam, Pos(0, 0, -travel) * liner) < 1e-5
            assert overlap(beam, stop) < 1e-5


def test_black_liner_keeps_light_out_of_the_red_cap(parts):
    d = SIZE
    cap, diffuser = parts["Key"], parts["Diffuser"]
    face = d.height + d.key_proud + d.play_extra
    skin = face - d.diffuser_inset + d.liner_top
    # Red meets the light only where the marks pass through its top skin.
    for offset in [(0.3, 0, 0), (-0.3, 0, 0), (0, 0.3, 0), (0, -0.3, 0), (0, 0, 0.3)]:
        contact = cap & (Pos(*offset) * diffuser)
        if contact and contact.solids():
            assert skin - 1e-3 <= contact.bounding_box().min.Z, offset
    # Everywhere else a full liner wall stands between the red and the light well.
    flange = face - d.diffuser_inset - d.diffuser_thickness
    assert overlap(led._well(d, flange, d.liner_wall - 0.05), cap) < 1e-5


@pytest.mark.parametrize(
    ("filename", "tools"), [("01-Lichttaste.3mf", [3, 4, 6]), ("02-LED-Passprobe.3mf", [2])]
)
def test_indx_light_trial(kit, filename, tools):
    path = kit / filename
    model = lib3mf.get_wrapper().CreateModel()
    reader = model.QueryReader("3mf")
    reader.SetStrictModeActive(True)
    reader.ReadFromFile(str(path))
    assert reader.GetWarningCount() == 0
    items = model.GetBuildItems()
    assert items.Count() == 1 and items.MoveNext()
    mesh = model.GetMeshObjectByID(items.GetCurrent().GetObjectResourceID())
    assert mesh.IsManifoldAndOriented()
    with ZipFile(path) as archive:
        cfg = ET.fromstring(archive.read("Metadata/Slic3r_PE_model.config"))
        assert [int(m.get("value")) for m in cfg.findall(".//metadata[@key='extruder']")] == tools
        xml = ET.fromstring(archive.read("3D/3dmodel.model"))
    heights = [float(v.get("z")) for v in xml.findall(".//{*}vertex")]
    assert min(heights) == pytest.approx(0)
    if len(tools) == 3:
        # The trial's Symbol starts beneath the key face, unlike the standard relief.
        symbol = cfg.findall("object/volume")[1]
        first, last = int(symbol.get("firstid")), int(symbol.get("lastid"))
        triangles = xml.findall(".//{*}triangle")[first : last + 1]
        low = min(heights[int(t.get(v))] for t in triangles for v in ("v1", "v2", "v3"))
        assert low == pytest.approx(10.2)
