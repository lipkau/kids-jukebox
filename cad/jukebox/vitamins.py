"""Stand-ins for the bought parts, sized from their datasheets, to check fit and clearances."""

from build123d import Part, Pos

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
    half = d.esp_width / 2
    z0 = d.esp_board_z
    board = block(d.esp_x0, d.esp_x1, d.esp_y - half, d.esp_y + half, z0, z0 + d.esp_thickness)
    socket = d.esp_socket_width / 2
    usb = block(
        d.esp_x1 - 7.5,
        d.esp_x1 + 0.5,
        d.esp_y - socket,
        d.esp_y + socket,
        z0 + d.esp_thickness,
        z0 + d.esp_thickness + d.esp_component_height,
    )
    return board + usb


def usb_plug(d: Dims) -> Part:
    """The pigtail's plug in the ESP32. Its cable loops back to the panel socket."""
    x0 = d.esp_x1 + 0.5
    w, h = d.usb_plug_width / 2, d.usb_plug_height / 2
    z = d.esp_plug_z
    return block(x0, x0 + d.usb_plug_length, d.esp_y - w, d.esp_y + w, z - h, z + h)


def usb_socket(d: Dims) -> Part:
    """A USB-C panel socket: its nose through the back wall, its flange behind it."""
    x, z = d.socket_x, d.socket_z
    y = d.socket_flange_y
    fw, fh = d.socket_flange_width / 2, d.socket_flange_height / 2
    bw, bh = d.socket_body_width / 2, d.socket_body_height / 2
    nw, nh = d.socket_nose_width / 2, d.socket_nose_height / 2
    flange_back = y - d.socket_flange_thickness
    body_front = flange_back - d.socket_body_length
    return (
        block(x - fw, x + fw, flange_back, y, z - fh, z + fh)
        + block(x - nw, x + nw, y - 0.01, d.depth, z - nh, z + nh)
        + block(x - bw, x + bw, body_front, flange_back + 0.01, z - bh, z + bh)
    )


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
    s = d.led_size / 2
    z0 = d.switch_seat_top_z
    return block(d.deck_x - s, d.deck_x + s, d.led_y - s, d.led_y + s, z0, z0 + d.led_height)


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
