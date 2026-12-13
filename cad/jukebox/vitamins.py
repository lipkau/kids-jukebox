"""Stand-ins for the bought parts, sized from their datasheets, to check fit and clearances."""

from build123d import Part, Pos

from .dims import Dims
from .parts import (
    _weight_lid_screws,
    _weight_tray_top,
    block,
    cable_clamp_screws,
    post,
    rod,
    weight_box,
)


def tag(d: Dims) -> Part:
    seat = d.cassette_back_y - d.back_skin
    return rod(d.cassette_x, d.tag_z, seat, seat + d.tag_thickness, d.tag_diameter)


def picture(d: Dims) -> Part:
    x, y, z = d.cassette_x, d.cassette_front_y, d.cassette_bottom_z + d.label_bottom
    return block(
        x - d.label_width / 2, x + d.label_width / 2, y, y + d.relief, z, z + d.label_height
    )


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
    y1 = d.esp_usb_y
    z0 = d.esp_board_z
    board = block(d.esp_x - half, d.esp_x + half, y1 - d.esp_length, y1, z0, z0 + d.esp_thickness)
    socket = d.esp_socket_width / 2
    usb = block(
        d.esp_x - socket,
        d.esp_x + socket,
        y1 - 7.5,
        y1 + 0.5,
        z0 + d.esp_thickness,
        z0 + d.esp_thickness + d.esp_component_height,
    )
    return board + usb


def usb_plug(d: Dims) -> Part:
    y0 = d.esp_usb_y + 0.5
    w, h = d.usb_plug_width / 2, d.usb_plug_height / 2
    return block(d.esp_x - w, d.esp_x + w, y0, y0 + d.usb_plug_length, d.cable_z - h, d.cable_z + h)


def cable(d: Dims) -> Part:
    """The power cable, squeezed to the clamp's bore, running out through the back."""
    y0 = d.esp_usb_y + 0.5 + d.usb_plug_length
    return rod(d.esp_x, d.cable_z, y0, d.depth + 15, d.cable_diameter - d.cable_squeeze)


def switches(d: Dims) -> list[Part]:
    z0 = d.switch_board_top_z
    s = d.switch_size / 2
    return [
        block(x - s, x + s, d.key_y - s, d.key_y + s, z0, z0 + 3.5)
        + post(x, d.key_y, z0 + 3.5, z0 + d.switch_height, 7.0)
        for x in (d.deck_x + dx for dx in d.key_xs)
    ]


def led(d: Dims) -> Part:
    s = d.led_size / 2
    z0 = d.switch_board_top_z
    return Pos(d.deck_x, 0, 0) * block(-s, s, d.key_y - s, d.key_y + s, z0, z0 + d.led_height)


def switch_board(d: Dims) -> Part:
    half = d.key_plate_half_width
    y0, y1 = d.key_plate_y
    z1 = d.switch_board_top_z
    board = block(-half, half, y0, y1, z1 - d.switch_board_thickness, z1)
    for y in d.pillar_ys:
        board -= post(0, y, z1 - 5, z1 + 1, d.screw_diameter + 0.4)
    return Pos(d.deck_x, 0, 0) * board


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
    board_bottom = d.switch_board_top_z - d.switch_board_thickness
    found += [_screw(d, d.deck_x, y, board_bottom) for y in d.pillar_ys]
    lid_top = _weight_tray_top(d) + d.weight_lid_thickness
    found += [_screw(d, x, y, lid_top, up=False) for x, y in _weight_lid_screws(d)]
    clamp_top = d.cable_z + d.cable_clamp_height - d.screw_head_height - 0.2
    found += [_screw(d, x, y, clamp_top, up=False) for x, y in cable_clamp_screws(d)]
    return found
