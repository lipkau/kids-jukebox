"""Stand-ins for the bought parts, sized from their datasheets, to check fit and clearances."""

from build123d import Part, Pos, Sphere

from .dims import Dims
from .parts import (
    block,
    post,
    rod,
    weight_box,
)


def tag(d: Dims) -> Part:
    return rod(d.cassette_x, d.tag_z, d.tag_y - d.tag_thickness, d.tag_y, d.tag_diameter)


def picture(d: Dims) -> Part:
    """The paper picture in the label recess."""
    x, y, z = d.cassette_x, d.cassette_front_y, d.cassette_bottom_z + d.label_bottom
    w = d.label_width / 2 - 1.0
    return block(x - w, x + w, y + 0.2, y + d.relief, z + 1.0, z + d.label_height - 1.0)


def reader(d: Dims) -> Part:
    half = d.reader_width / 2
    y0 = d.reader_front_y
    y1 = y0 + d.reader_thickness
    pcb = block(-half, half, y0, y1, d.reader_bottom_z, d.reader_top_z)
    # Components on the back, clear of the rail lips.
    inset = d.reader_rail_depth + 0.5
    parts = block(
        -half + inset,
        half - inset,
        y1,
        y1 + d.reader_component_height,
        d.reader_bottom_z + 2,
        d.reader_top_z - 2,
    )
    header = block(
        -10.2, 10.2, y0, y1 + 2.5, d.reader_bottom_z - d.reader_header_length, d.reader_bottom_z
    )
    return Pos(d.cassette_x, 0, 0) * (pcb + parts + header)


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
    """Shoulder, solder lug envelope, threaded barrel, washer and nut envelope."""
    x, z, y = d.jack_x, d.jack_z, d.jack_seat
    tip = y + d.jack_length
    part = rod(x, z, y - d.jack_body, y, d.jack_shoulder)
    part += rod(x, z, y - d.jack_total, y - d.jack_body, d.jack_shoulder)
    part += rod(x, z, y, tip, d.jack_thread)
    part += rod(x, z, d.jack_face, d.jack_face + d.washer_depth, d.jack_washer)
    part += rod(
        x,
        z,
        d.jack_face + d.washer_depth,
        d.jack_face + d.washer_depth + d.nut_depth,
        d.jack_shoulder,
    )
    part -= rod(x, z, tip - 10.1, tip + 1, d.jack_bore)
    return part + rod(x, z, tip - 10.1, tip - 0.8, d.jack_pin)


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
