"""Stand-ins for the bought parts, sized from their datasheets, to check fit and clearances."""

from build123d import Part

from .dims import Dims
from .parts import block, post, switch_pillar_xs, weight_box


def card(d: Dims, thickness: float | None = None) -> Part:
    """A card standing in the pocket, against its back wall."""
    t = d.card_max_thickness if thickness is None else thickness
    half = d.card_length / 2
    y1 = d.pocket_back_y
    return block(-half, half, y1 - t, y1, d.card_bottom_z, d.card_bottom_z + d.card_height)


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
    return pcb + parts + header


def reader_antenna(d: Dims) -> Part:
    """The antenna loop's area, on the board face that touches the pocket's back wall."""
    half = d.reader_width / 2
    y = d.reader_front_y
    return block(-half, half, y, y + 0.1, d.reader_bottom_z, d.reader_top_z)


def esp32(d: Dims) -> Part:
    half = d.esp_width / 2
    y1 = d.esp_usb_y
    z0 = d.base_thickness
    board = block(d.esp_x - half, d.esp_x + half, y1 - d.esp_length, y1, z0, z0 + d.esp_thickness)
    usb = block(
        d.esp_x - 4.5,
        d.esp_x + 4.5,
        y1 - 7.5,
        y1 + 0.5,
        z0 + d.esp_thickness,
        z0 + d.esp_thickness + d.esp_component_height,
    )
    return board + usb


def usb_plug(d: Dims) -> Part:
    z = d.base_thickness + d.esp_thickness + d.esp_component_height / 2
    y0 = d.esp_usb_y + 0.5
    return block(d.esp_x - 6, d.esp_x + 6, y0, y0 + d.usb_plug_length, z - 3.5, z + 3.5)


def switches(d: Dims) -> list[Part]:
    z0 = d.switch_board_top_z
    s = d.switch_size / 2
    return [
        block(x - s, x + s, d.key_y - s, d.key_y + s, z0, z0 + 3.5)
        + post(x, d.key_y, z0 + 3.5, z0 + d.switch_height, 7.0)
        for x in d.key_xs
    ]


def switch_board(d: Dims) -> Part:
    x = switch_pillar_xs(d)[1] + d.switch_pillar_diameter / 2 + 2
    half_depth = d.switch_board_depth / 2
    z1 = d.switch_board_top_z
    board = block(
        -x, x, d.key_y - half_depth, d.key_y + half_depth, z1 - d.switch_board_thickness, z1
    )
    for px in switch_pillar_xs(d):
        board -= post(px, d.key_y, z1 - 5, z1 + 1, d.screw_diameter + 0.4)
    return board


def weight(d: Dims) -> Part:
    x0, x1, y0, y1 = weight_box(d)
    z0 = d.base_thickness
    return block(x0, x1, y0, y1, z0, z0 + d.weight_height)


def screws(d: Dims) -> list[Part]:
    """Every metal screw: the base screws and the two that hold the switch board."""
    z0 = d.foot_recess
    found = []
    for positions in d.boss_positions.values():
        for x, y in positions:
            found.append(
                post(
                    x,
                    y,
                    z0 + d.screw_head_height,
                    z0 + d.screw_head_height + d.screw_length,
                    d.screw_diameter,
                )
                + post(x, y, z0, z0 + d.screw_head_height, d.screw_head_diameter - 0.4)
            )
    bottom = d.switch_board_top_z - d.switch_board_thickness
    for x in switch_pillar_xs(d):
        found.append(
            post(x, d.key_y, bottom, d.switch_board_top_z + 6, d.screw_diameter)
            + post(x, d.key_y, bottom - d.screw_head_height, bottom, d.screw_head_diameter - 0.4)
        )
    return found
