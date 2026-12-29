"""Bench kit exported separately from the standard player."""

from xml.etree import ElementTree as ET
from zipfile import ZipFile

import lib3mf
import pytest
from build123d import Box, Plane, Pos, import_step, section

from sundae import led, transport
from sundae.dims import SIZE

VARIANTS = ("01-Lichttaste-3LED.3mf",)
CLAMP_FILE = "02-LED-Klemme.3mf"


@pytest.fixture(scope="module")
def kit(tmp_path_factory):
    path = tmp_path_factory.mktemp("Lichtprobe")
    led.build(path, SIZE)
    notes = (path / "00-Liesmich.txt").read_text(encoding="utf-8-sig")
    for name in (*VARIANTS, "Lichtprobe.step"):
        assert name in notes and (path / name).is_file()
    assert (path / CLAMP_FILE).is_file()
    return path


@pytest.fixture(scope="module")
def parts(kit):
    module = import_step(kit / "Lichtprobe.step")
    assert module.is_valid and len(module.solids()) == 12
    return {shape.label: shape for shape in module.children}


@pytest.fixture(scope="module")
def three_led():
    """Build the 3-LED key once for the geometry tests."""
    return led.key_layers_3led(SIZE)


def overlap(a, b):
    common = a & b
    return sum(s.volume for s in common.solids()) if common else 0


def test_strip_and_wiring_through_travel(parts):
    d = SIZE
    fixed = [parts["Key deck"], *(parts[f"MX {i}"] for i in range(1, 5))]
    strip = parts["Strip"]
    # The LED tops sit strip_gap under the diffuser underside.
    face = d.height + d.key_proud + d.play_extra
    z = face - d.diffuser_inset - d.diffuser_thickness
    assert pytest.approx(z - d.strip_gap) == strip.bounding_box().max.Z
    # The rounded envelope sweeps free of cap and liner through the whole travel.
    assert overlap(strip, parts["Key"]) < 1e-5
    assert overlap(strip, parts["Liner"]) < 1e-5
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
    cap, stop = parts["Key"], parts["Key deck"]
    for x, y in transport.positions(d, 0):
        pad = Pos(x, y, d.key_bottom + 1) * Box(4.8, 4.8, 2)
        assert overlap(cap, pad) == pytest.approx(pad.volume)
    down = Pos(0, 0, -d.travel) * cap
    assert overlap(down, stop) < 1e-5
    assert overlap(Pos(0, 0, -0.1) * down, stop) > 1
    assert overlap(Pos(0, 0, -d.travel) * parts["Liner"], stop) < 1e-5


def test_diffuser_capture_and_light_path(parts):
    cap, diffuser = parts["Key"], parts["Diffuser"]
    liner = parts["Liner"]
    assert overlap(cap, diffuser) < 1e-5
    # The cap and its bonded liner capture the flange from both sides.
    for shift in (-0.2, 0.2):
        moved = Pos(0, 0, shift) * diffuser
        assert overlap(cap, moved) + overlap(liner, moved) > 1
    # The white necks run free through the black mask band.
    assert overlap(parts["Strip"], diffuser) < 1e-5
    assert overlap(diffuser, liner) < 1e-5


def test_mask_covers_flange_except_symbol_necks(parts):
    """Light escapes only through the three white marks; the mask seals the rest."""
    d = SIZE
    face = d.height + d.key_proud + d.play_extra
    z = face - d.diffuser_inset - d.diffuser_thickness
    liner = parts["Liner"]

    def probe(x, y):
        return Pos(x, d.key_y + y, z + 1.35) * Box(0.4, 0.4, 0.2)

    for x, y in [(-7, 0), (3.5, 0), (10, 0)]:  # inside triangle and both bars
        assert overlap(probe(x, y), liner) < 1e-5, (x, y)
    for x, y in [(0, 5), (6.5, 6), (0, -8)]:  # on the flange, off every mark
        assert overlap(probe(x, y), liner) > 0, (x, y)


def test_3led_layers_are_single_valid_solids(three_led):
    cap, diffuser, liner = three_led
    for name, part in (("cap", cap), ("diffuser", diffuser), ("liner", liner)):
        assert len(part.solids()) == 1, name
        assert part.is_valid, name


def test_3led_liner_blocks_light_to_red_cap(three_led):
    """The black liner must stand between the LED pocket and the red cap skin."""
    d = SIZE
    cap, _diffuser, liner = three_led
    pocket = led._pocket_3led(d)
    grown = led._pocket_3led(d, grow=0.5)
    # The pocket must be open so the strip can be inserted from below.
    assert overlap(cap, pocket) < 1e-5, "cap intrudes into pocket"
    # The liner surrounds the pocket: a slightly grown pocket hits the liner.
    assert overlap(grown, liner) > 0, "no liner around pocket"


def test_rectangular_strip_fits_and_is_held_by_pocket_ceiling(three_led):
    """The square strip corners clear the pocket rounds (corner reliefs), and
    the pocket ceiling is the hard stop that sets the optical gap."""
    d = SIZE
    cap, _diffuser, liner = three_led
    strip = Pos(0, d.key_y, led._strip_base(d) + (d.led_strip_t + d.led_h) / 2) * Box(
        d.led_strip_w, d.led_strip_d, d.led_strip_t + d.led_h
    )
    assert overlap(strip, cap) < 1e-5, "square strip corners clash with the pocket"
    # The pocket ceiling (liner wrap top) is the hard stop: pushing the strip
    # 0.5 mm past it bites the liner, so the optical gap is set by geometry.
    assert overlap(Pos(0, 0, 0.5) * strip, liner) > 0.1


def test_cable_inlet_is_rounded_for_the_leads():
    """The lead inlet gets fully round ends so the bundle bends gently."""
    d = SIZE
    inlet = transport._wire_path(d)[0]
    r = d.wire_slot / 2
    lo = inlet.bounding_box().min.Z
    hi = inlet.bounding_box().max.Z
    face = section(inlet, section_by=Plane.XY.offset((lo + hi) / 2))
    # Stadium along the 4.5 mm side: straight band plus two half discs.
    expected = (d.wire_width - 2 * r) * d.wire_slot + 3.141592653589793 * r * r
    assert face.area == pytest.approx(expected, abs=1e-6)


def test_inlet_flares_into_a_bellmouth_at_the_deck_top():
    """The top opening flares trumpet-like so the leads bend around a smooth radius."""
    d = SIZE
    inlet = transport._wire_path(d)[0]
    r = d.wire_slot / 2
    top = d.key_bottom - d.travel
    mid = (inlet.bounding_box().min.Z + top - r) / 2
    a_mid = section(inlet, section_by=Plane.XY.offset(mid)).area
    a_flare = section(inlet, section_by=Plane.XY.offset(top - 0.1)).area
    assert a_flare > a_mid + 1.0
    assert top < inlet.bounding_box().max.Z  # the cut stays open through the surface


def test_led_clamp_press_fits_and_contacts_the_strip_back(parts):
    """The U-clamp is one solid: web against the strip back, legs press-fit
    into the channel walls with 0.05 mm per side, nothing else touching."""
    d = SIZE
    clamp, strip, cap = parts["Clamp"], parts["Strip"], parts["Key"]
    bb = clamp.bounding_box()
    assert pytest.approx(16.0) == bb.size.X
    assert pytest.approx(12.5) == bb.size.Y  # 12.4 channel + 0.05 per side
    assert pytest.approx(8.2) == bb.size.Z  # 2 web + 1.2 shoulder + 5 legs
    # Contact with the strip back is a touch, not an overlap.
    assert clamp.distance_to(strip) < 1e-6
    assert overlap(clamp, strip) < 1e-6
    # The designed press-fit: only the two leg bands bite the channel walls.
    assert 5.0 < overlap(clamp, cap) < 20.0
    z_c = led._strip_base(d)
    legs = Pos(0, d.key_y, z_c - 5.1) * Box(16, 12.5, 6.2)  # legs + shoulder band
    assert overlap(clamp - legs, cap) < 1e-6
    # The web sits in free channel space: no cap material above z_c - 2.
    web = Pos(0, d.key_y, z_c - 1) * Box(16, 8, 2)
    assert overlap(web, cap) < 1e-6
    assert overlap(web, clamp) == pytest.approx(web.volume)


def test_clamp_3mf_is_single_tool(kit):
    path = kit / CLAMP_FILE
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
        heights = [
            float(v.get("z"))
            for v in ET.fromstring(archive.read("3D/3dmodel.model")).findall(".//{*}vertex")
        ]
    assert min(heights) == pytest.approx(0)


@pytest.mark.parametrize("filename", VARIANTS)
def test_indx_light_trial(kit, filename):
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
        assert [int(m.get("value")) for m in cfg.findall(".//metadata[@key='extruder']")] == [
            3,
            4,
            6,
        ]
        xml = ET.fromstring(archive.read("3D/3dmodel.model"))
    heights = [float(v.get("z")) for v in xml.findall(".//{*}vertex")]
    assert min(heights) == pytest.approx(0)
