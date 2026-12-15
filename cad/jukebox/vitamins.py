"""Stand-ins for the bought parts, sized from their datasheets, to check fit and clearances."""

from build123d import Part, Plane, Pos, Solid, Sphere, Vector

from .dims import Dims
from .parts import block, post, rod, weight_box


def tag(d: Dims) -> Part:
    """A coin tag lying on its pocket's floor, where it lands in the face-down print."""
    return rod(d.cassette_x, d.tag_z, d.tag_y - d.tag_thickness, d.tag_y, d.tag_diameter)


def picture(d: Dims) -> Part:
    """The paper picture in the label recess."""
    x, y, z = d.cassette_x, d.cassette_front_y, d.cassette_bottom_z + d.label_bottom
    w = d.label_width / 2 - 1.0
    return block(x - w, x + w, y + 0.2, y + d.relief, z + 1.0, z + d.label_height - 1.0)


def reader(d: Dims) -> Part:
    """The board, its parts on the back, and the solder joints of its four-pin header standing
    proud of the front, where the wires are soldered in from behind."""
    y0 = d.reader_front_y
    y1 = y0 + d.reader_thickness
    half = d.reader_width / 2
    pcb = block(-half, half, y0, y1, d.reader_bottom_z, d.reader_top_z)
    x0, x1, z0, z1 = d.reader_components
    pcb += block(x0, x1, y1, y1 + d.reader_component_height, d.tag_z + z0, d.tag_z + z1)
    pcb = Pos(d.cassette_x, 0, 0) * pcb
    for x, z in d.reader_pins:
        pcb += rod(x, z, y0 - d.reader_tail, y0 + 0.01, d.reader_tail_diameter)
    return pcb


def _wire(points: list[tuple[float, float, float]], diameter: float) -> Part:
    """A round wire through the points, bent at each."""
    r = diameter / 2
    wire = Part()
    for a, b in zip(points, points[1:], strict=False):
        a, b = Vector(*a), Vector(*b)
        wire += Solid.make_cylinder(r, (b - a).length, Plane(origin=a, z_dir=b - a))
    for p in points[1:-1]:
        wire += Pos(*p) * Sphere(r)
    return wire


def reader_lead_points(d: Dims) -> list[list[tuple[float, float, float]]]:
    """Each reader wire's path: straight back from its pin until it is 20 mm from the antenna,
    then out past the board's side, across above the controller, and down to its pin.
    SCL to GPIO22, SDA to GPIO21, VCC to 3V3, GND to GND."""
    targets = [d.esp_pin(-1, 2), d.esp_pin(-1, 5), d.esp_pin(1, 0), d.esp_pin(-1, 0)]
    clear = d.reader_front_y + d.metal_keepout + 1
    side = d.cassette_x - d.reader_width / 2 - d.metal_keepout - 1
    top = d.esp_board_z + d.esp_thickness
    paths = []
    for (x, z), (u, v) in zip(d.reader_pins, targets, strict=True):
        paths.append(
            [
                (x, d.reader_front_y + d.reader_thickness, z),
                (x, clear, z),
                (side, clear, z),
                (u, v, top + d.reader_lead_rise),
                (u, v, top + 0.5),
            ]
        )
    return paths


def reader_leads(d: Dims) -> Part:
    leads = Part()
    for path in reader_lead_points(d):
        leads += _wire(path, d.reader_lead_diameter)
    return leads


def reader_antenna(d: Dims) -> Part:
    """The antenna loop's area, on the board face that touches the pocket's back wall."""
    half = d.reader_width / 2
    y = d.reader_front_y
    return Pos(d.cassette_x, 0, 0) * block(
        -half, half, y, y + 0.1, d.reader_bottom_z, d.reader_top_z
    )


def esp32(d: Dims) -> Part:
    x, y, z = d.esp_x, d.esp_end, d.esp_board_z
    w = d.esp_width / 2
    top = z + d.esp_thickness
    pcb = block(x - w, x + w, d.esp_start, y, z, top)
    for side in (-1, 1):
        for i in range(19):
            pcb -= post(
                x + side * d.esp_rows / 2,
                y - d.esp_first - i * d.esp_pitch,
                z - 1,
                top + 1,
                d.esp_drill,
            )
    start = d.esp_start - d.esp_overhang
    w = d.module_width / 2
    pcb += block(x - w, x + w, start, start + d.module_length, top, top + d.module_height)
    pcb += block(
        x - w, x + w, start + d.module_length, y - d.esp_socket_length, top, top + d.esp_components
    )
    w = d.esp_socket_width / 2
    end = y + d.usb_projection
    usb = block(x - w, x + w, end - d.esp_socket_length, end, top, top + d.esp_socket_height)
    usb -= block(
        x - w + 0.6, x + w - 0.6, y - 3, end + 1, top + 0.5, top + d.esp_socket_height - 0.5
    )
    return pcb + usb


def jack(d: Dims) -> Part:
    """Collar, body, threaded barrel, bore and pin, and three solder tabs, from the drawing. The
    nut and washer it comes with stay in the bag (ADR 0014)."""
    x, z, y = d.jack_x, d.jack_z, d.jack_seat
    tip = y + d.jack_length
    part = rod(x, z, y - d.jack_collar_length, y, d.jack_collar)
    part += rod(x, z, y - d.jack_body_length, y - d.jack_collar_length, d.jack_body)
    part += rod(x, z, y, tip, d.jack_thread)
    part -= rod(x, z, tip - d.jack_bore_depth, tip + 1, d.jack_bore)
    part += rod(x, z, tip - d.jack_bore_depth - 0.1, y + d.jack_pin_tip, d.jack_pin)
    w, t, r = d.jack_terminal_width / 2, d.jack_terminal_thickness, d.jack_terminal_radius
    back = y - d.jack_body_length + 0.01
    # Turned a quarter from the drawing's rear view: terminal 1, the centre pin's, below, 2 on
    # the left seen from the back, 3 above.
    part += block(x - w, x + w, y - d.jack_terminal_long, back, z - r - t, z - r)
    part += block(x + r, x + r + t, y - d.jack_terminal_short, back, z - w, z + w)
    part += block(x - w, x + w, y - d.jack_terminal_short, back, z + r, z + r + t)
    return part


def switches(d: Dims) -> list[Part]:
    z0 = d.switch_seat_top_z
    s = d.switch_size / 2
    switches = []
    y = d.key_y
    for x in d.key_xs:
        case = block(x - s, x + s, y - s, y + s, z0, z0 + d.switch_case_height)
        case += post(
            x, y, z0 + d.switch_case_height, z0 + d.switch_shoulder, d.switch_base_diameter
        )
        case += block(
            x - d.switch_stem / 2,
            x + d.switch_stem / 2,
            y - d.switch_stem / 2,
            y + d.switch_stem / 2,
            z0 + d.switch_shoulder,
            z0 + d.switch_height,
        )
        for side in (-1, 1):
            v = y + side * d.locator_pitch / 2
            case += post(x, v, z0 - d.locator_length, z0, d.locator_diameter)
            u = x + side * d.lead_span / 2
            for row in (-1, 1):
                v = y + row * d.lead_pitch / 2
                a, b = d.lead_gauge / 2, d.lead_width / 2
                case += block(x, u + side * a, v - b, v + b, z0, z0 + d.lead_gauge)
                case += block(u - a, u + a, v - b, v + b, z0 - d.lead_length, z0)
        switches.append(case)
    return switches


def led(d: Dims) -> Part:
    x, y, z = d.deck_x, d.led_y, d.switch_seat_top_z
    center = z + d.led_height - d.led_lens / 2
    lamp = post(x, y, z, z + d.led_flange, d.led_size)
    lamp += post(x, y, z + d.led_flange, center, d.led_lens)
    lamp += Pos(x, y, center) * Sphere(d.led_lens / 2)
    for side in (-1, 1):
        u = x + side * d.led_pitch / 2
        lamp += block(u - 0.25, u + 0.25, y - 0.25, y + 0.25, z - d.led_tail, z)
    return lamp


def weight(d: Dims) -> Part:
    x0, x1, y0, y1 = weight_box(d)
    z0 = d.base_thickness
    return block(x0, x1, y0, y1, z0, z0 + d.weight_height)


def _screw(d: Dims, x: float, y: float, head_z: float, up: bool = True) -> Part:
    """A pan-head screw whose head's flat face is at head_z, its shank pointing up or down."""
    shank = (head_z, head_z + d.screw_length) if up else (head_z - d.screw_length, head_z)
    head = (head_z - d.screw_head_height, head_z) if up else (head_z, head_z + d.screw_head_height)
    return post(x, y, *shank, d.screw_diameter) + post(x, y, *head, d.screw_head_diameter)


def screws(d: Dims) -> list[Part]:
    """Every metal screw in the box."""
    found = [
        _screw(d, x, y, d.screw_head_height + 0.2)
        for positions in d.boss_positions.values()
        for x, y in positions
    ]
    found += [_screw(d, x, d.hanger_y, d.switch_seat_bottom_z) for x in d.hanger_xs]
    return found
