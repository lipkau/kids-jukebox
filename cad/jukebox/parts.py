"""The printed parts of concept A.

The shell is one rounded envelope, hollowed and split into three parts along Y: the key bed in
front, the front part (window, card pocket, reader mount), and the body behind. The base closes the
bottom. Screws go up through the base into bosses in all three, under the rubber feet.
"""

from build123d import (
    Align,
    Axis,
    Box,
    Cylinder,
    Part,
    Plane,
    Polygon,
    Pos,
    Rectangle,
    RectangleRounded,
    extrude,
    fillet,
    loft,
)

from .dims import Dims

MIN = (Align.MIN, Align.MIN, Align.MIN)
BOTTOM = (Align.CENTER, Align.CENTER, Align.MIN)


def block(x0: float, x1: float, y0: float, y1: float, z0: float, z1: float) -> Part:
    """A box between two corners, in any order."""
    x0, x1 = sorted((x0, x1))
    y0, y1 = sorted((y0, y1))
    z0, z1 = sorted((z0, z1))
    return Pos(x0, y0, z0) * Box(x1 - x0, y1 - y0, z1 - z0, align=MIN)


def post(x: float, y: float, z0: float, z1: float, diameter: float) -> Part:
    return Pos(x, y, z0) * Cylinder(diameter / 2, z1 - z0, align=BOTTOM)


def _envelope(d: Dims, inset: float, z0: float) -> Part:
    """The outer shape of the shell, shrunk by `inset` for the inside of the walls."""
    footprint = RectangleRounded(d.width - 2 * inset, d.depth - 2 * inset, d.corner_radius - inset)
    solid = Pos(0, d.depth / 2, z0) * extrude(footprint, d.height - inset - z0)
    step = block(-d.width, d.width, -1, d.step_depth + inset, d.step_height - inset, d.height + 1)
    return solid - step


def _outer(d: Dims) -> Part:
    shape = _envelope(d, 0, 0)
    # Round every edge above the table, except the inside corner of the step: a cove there would
    # straddle the split between the key bed and the front part.
    edges = shape.edges().filter_by_position(Axis.Z, 0.1, d.height + 1)
    edges = [
        e
        for e in edges
        if not (
            abs(e.center().Y - d.step_depth) < 0.01 and abs(e.center().Z - d.step_height) < 0.01
        )
    ]
    return fillet(edges, d.edge_radius)


def _shell(d: Dims) -> Part:
    shell = _outer(d) - _envelope(d, d.wall, -1)
    return shell - block(-d.width, d.width, -1, d.depth + 1, -1, d.base_thickness)


def _boss(d: Dims, x: float, y: float, z1: float, end: float | None = None) -> Part:
    """A screw boss, tied by webs to the side wall and, if `end` is given, a front or back wall."""
    r = d.boss_diameter / 2
    z0 = d.base_thickness
    side = d.width / 2 if x > 0 else -d.width / 2
    boss = post(x, y, z0, z1, d.boss_diameter)
    boss += block(x, side, y - r, y + r, z0, z1)
    if end is not None:
        boss += block(x - r, x + r, y, end, z0, z1)
    boss -= post(x, y, z0 - 1, z0 + d.screw_length, d.screw_diameter * 0.85)
    return boss


def _region(d: Dims, y0: float, y1: float) -> Part:
    return block(-d.width, d.width, y0, y1, -1, d.height + d.handle_height + 1)


def key_bed(d: Dims) -> Part:
    part = _shell(d) & _region(d, -1, d.step_depth)
    for x, y in d.boss_positions["key_bed"]:
        part += _boss(d, x, y, d.step_height - d.wall, end=0.0) & _outer(d)
    for x in d.key_xs:
        hole_r = d.key_diameter / 2 + d.key_hole_clearance
        part -= post(x, d.key_y, d.key_plate_top_z - 1, d.step_height + 1, 2 * hole_r)
    for x in switch_pillar_xs(d):
        pillar = post(
            x, d.key_y, d.switch_board_top_z, d.key_plate_top_z + 0.1, d.switch_pillar_diameter
        )
        pillar -= post(
            x, d.key_y, d.switch_board_top_z - 1, d.switch_board_top_z + 8, d.screw_diameter * 0.85
        )
        part += pillar
    return part


def switch_pillar_xs(d: Dims) -> tuple[float, float]:
    x = _key_plate_half_width(d) + 0.5 + d.switch_pillar_diameter / 2
    return (-x, x)


def _key_plate_half_width(d: Dims) -> float:
    return d.key_spacing / 2 + d.key_tongue_width / 2 + d.key_slot_width + 4.0


def _key_plate_y(d: Dims) -> tuple[float, float]:
    return (d.wall + 0.5, d.step_depth - 1.0)


def key_plate(d: Dims) -> Part:
    """Both keys on one plate, each on a tongue that flexes at its back edge."""
    top = d.key_plate_top_z
    bottom = top - d.key_plate_thickness
    half = _key_plate_half_width(d)
    y0, y1 = _key_plate_y(d)
    plate = block(-half, half, y0, y1, bottom, top)
    tongue_front = d.key_y - d.key_tongue_width / 2
    hinge = d.key_y + d.key_tongue_width / 2 + 4.0
    s = d.key_slot_width
    for x in d.key_xs:
        w = d.key_tongue_width / 2
        plate -= block(x - w - s, x - w, tongue_front - s, hinge, bottom - 1, top + 1)
        plate -= block(x + w, x + w + s, tongue_front - s, hinge, bottom - 1, top + 1)
        plate -= block(x - w - s, x + w + s, tongue_front - s, tongue_front, bottom - 1, top + 1)
        cap_top = d.step_height + d.key_proud
        cap = post(x, d.key_y, top, cap_top, d.key_diameter)
        cap = fillet(cap.edges().group_by(Axis.Z)[-1], 2.0)
        plate += cap
        plate += _symbol(d, x, cap_top)
        plate += post(
            x, d.key_y, bottom - d.key_plunger_length, bottom + 0.1, d.key_plunger_diameter
        )
    legs_z0 = d.switch_board_top_z
    leg_x = half - d.key_plate_leg_diameter / 2 - 0.2
    for x in (-leg_x, 0.0, leg_x):
        for y in (d.key_y - 8, d.key_y + 8):
            plate += post(x, y, legs_z0, bottom + 0.1, d.key_plate_leg_diameter)
    return plate


def _symbol(d: Dims, x: float, z: float) -> Part:
    """Two raised triangles: pointing left on Previous, right on Next."""
    sign = 1 if x > 0 else -1
    size = 7.0
    symbol = Part()
    for shift in (-size / 2, size / 2):
        back, tip = x + shift - sign * size / 2, x + shift + sign * size / 2
        tri = Polygon(
            (back, d.key_y - size / 2), (tip, d.key_y), (back, d.key_y + size / 2), align=None
        )
        symbol += Pos(0, 0, z - 0.1) * extrude(tri, d.key_symbol_height + 0.1)
    return symbol


def front(d: Dims) -> Part:
    part = _shell(d) & _region(d, d.window_face_y, d.body_front_y)
    pw = d.pocket_inner_width / 2
    outer = pw + d.pocket_side_wall
    z0 = d.base_thickness
    under_top = d.height - d.wall
    collar_z0 = d.height - d.funnel_depth - d.collar_floor

    # Pocket and chute: one channel from the top to the base.
    part += block(-outer, outer, d.pocket_front_y, d.reader_front_y, z0, under_top)
    part += block(-outer, outer, d.window_face_y, d.pocket_front_y, z0, d.step_height)
    # Collar around the slot, deep enough for the funnel.
    part += block(
        -(pw + d.funnel_ends + 1.2),
        pw + d.funnel_ends + 1.2,
        d.pocket_front_y,
        d.pocket_back_y + d.funnel_back + 1.2,
        collar_z0,
        under_top,
    )
    part += _reader_rails(d, collar_z0)
    for x, y in d.boss_positions["front"]:
        part += _boss(d, x, y, under_top, end=d.window_face_y) & _outer(d)

    part -= block(-pw, pw, d.pocket_front_y, d.pocket_back_y, -1, d.height + 1)
    part -= _funnel(d)
    part -= block(
        -d.window_width / 2,
        d.window_width / 2,
        d.window_face_y - 1,
        d.pocket_front_y + 0.01,
        d.window_bottom_z,
        d.window_top_z,
    )

    rib = d.ledge_rib_width / 2
    x = -pw + d.ledge_rib_pitch / 2
    while x < pw:
        part += block(
            x - rib,
            x + rib,
            d.pocket_front_y - 0.01,
            d.pocket_back_y + 0.01,
            d.ledge_z - d.ledge_rib_height,
            d.ledge_z,
        )
        x += d.ledge_rib_pitch
    return part


def _funnel(d: Dims) -> Part:
    pw = d.pocket_inner_width / 2
    top = d.height
    bottom = top - d.funnel_depth
    wide_y0 = d.pocket_front_y - d.funnel_front
    wide_y1 = d.pocket_back_y + d.funnel_back
    wide = (
        Plane.XY.offset(top)
        * Pos(0, (wide_y0 + wide_y1) / 2)
        * Rectangle(2 * (pw + d.funnel_ends), wide_y1 - wide_y0)
    )
    narrow = (
        Plane.XY.offset(bottom)
        * Pos(0, (d.pocket_front_y + d.pocket_back_y) / 2)
        * Rectangle(2 * pw, d.pocket_gap)
    )
    above = block(-(pw + d.funnel_ends), pw + d.funnel_ends, wide_y0, wide_y1, top - 0.01, top + 5)
    return loft([narrow, wide]) + above


def _reader_rails(d: Dims, z1: float) -> Part:
    """Two channels behind the pocket that the reader board slides up into."""
    rails = Part()
    c = d.reader_clearance
    y0 = d.reader_front_y
    y_lip = y0 + d.reader_thickness + c
    y1 = y_lip + d.reader_rail_wall
    half = d.reader_width / 2
    for s in (-1, 1):
        rails += block(
            s * (half + c), s * (half + c + d.reader_rail_wall), y0, y1, d.reader_bottom_z, z1
        )
        rails += block(
            s * (half - d.reader_rail_depth),
            s * (half + c + d.reader_rail_wall),
            y_lip,
            y1,
            d.reader_bottom_z,
            z1,
        )
    return rails


def body(d: Dims) -> Part:
    part = _shell(d) & _region(d, d.body_front_y, d.depth + 1)
    part += _handle(d)
    for x, y in d.boss_positions["body"]:
        part += _boss(d, x, y, d.height - d.wall, end=d.depth) & _outer(d)
    gap = d.cable_diameter / 2 + 0.2
    part -= block(
        d.esp_x - gap,
        d.esp_x + gap,
        d.back_inner_y - 1,
        d.depth + 1,
        d.base_thickness - 1,
        d.base_thickness + d.cable_diameter + 0.4,
    )
    return part


def _handle(d: Dims) -> Part:
    """A solid handle shape on the top at the back, with a finger recess under its front."""
    w = d.handle_width / 2
    y0 = d.depth - d.handle_depth
    handle = block(-w, w, y0, d.depth - d.wall, d.height - d.wall, d.height + d.handle_height)
    handle = fillet(
        handle.edges().filter_by_position(Axis.Z, d.height + 0.1, d.height + d.handle_height + 1),
        d.edge_radius,
    )
    rw = d.handle_recess_width / 2
    handle -= block(
        -rw, rw, y0 - 1, y0 + d.handle_recess_depth, d.height, d.height + d.handle_recess_height
    )
    # Keep the back face flush with the body, inside its rounded corners.
    return handle & (
        _outer(d)
        + block(-d.width, d.width, -1, d.depth + 1, d.height - 1, d.height + d.handle_height + 1)
    )


def base(d: Dims) -> Part:
    footprint = RectangleRounded(d.width, d.depth, d.corner_radius)
    part = Pos(0, d.depth / 2, 0) * extrude(footprint, d.base_thickness)
    part = fillet(part.edges().group_by(Axis.Z)[0], 1.0)
    top = d.base_thickness

    pw = d.pocket_inner_width / 2
    # Whatever falls down the chute leaves through here.
    part -= block(-pw, pw, d.pocket_front_y, d.pocket_back_y, -1, top + 1)

    for positions in d.boss_positions.values():
        for x, y in positions:
            part -= post(x, y, -1, top + 1, d.screw_diameter + 0.4)
            part -= post(x, y, -1, d.foot_recess + d.screw_head_height, d.screw_head_diameter)
            part -= post(x, y, -1, d.foot_recess, d.foot_diameter)

    # Keepers under the reader board's corners, outside its header, stop it sliding down its rails.
    keeper_x = d.reader_width / 2 - 3.0
    y0 = d.reader_front_y + 0.1
    for x in (-keeper_x, keeper_x):
        part += block(x - 2, x + 2, y0, y0 + d.reader_thickness + 1.5, top - 0.1,
                      d.reader_bottom_z - 0.2)

    part += _esp_cradle(d)
    part += _weight_tray(d)
    for i, y in enumerate(_cable_post_ys(d)):
        x = d.esp_x + (1 if i % 2 == 0 else -1) * d.cable_post_offset
        part += post(x, y, top - 0.1, top + d.cable_post_height, d.cable_post_diameter)
    return part


def _cable_post_ys(d: Dims) -> list[float]:
    plug_end = d.esp_usb_y + d.usb_plug_length
    span = d.back_inner_y - plug_end
    return [plug_end + span * f for f in (0.25, 0.5, 0.75)]


def _esp_cradle(d: Dims) -> Part:
    c = 0.3
    t = d.esp_cradle_wall
    x0, x1 = d.esp_x - d.esp_width / 2 - c, d.esp_x + d.esp_width / 2 + c
    y0, y1 = d.esp_usb_y - d.esp_length - c, d.esp_usb_y + c
    z0, z1 = d.base_thickness - 0.1, d.base_thickness + d.esp_cradle_height
    cradle = block(x0 - t, x1 + t, y0 - t, y1, z0, z1) - block(x0, x1, y0, y1 + 1, z0 - 1, z1 + 1)
    return cradle


def weight_box(d: Dims) -> tuple[float, float, float, float]:
    """X and Y extents of the steel weight."""
    y1 = d.back_inner_y - d.weight_back_gap
    return (
        d.weight_x - d.weight_length / 2,
        d.weight_x + d.weight_length / 2,
        y1 - d.weight_depth,
        y1,
    )


def _weight_tray(d: Dims) -> Part:
    x0, x1, y0, y1 = weight_box(d)
    t, c = d.weight_tray_wall, 0.3
    z0, z1 = d.base_thickness - 0.1, d.base_thickness + d.weight_height * 0.6
    return block(x0 - c - t, x1 + c + t, y0 - c - t, y1 + c + t, z0, z1) - block(
        x0 - c, x1 + c, y0 - c, y1 + c, z0 - 1, z1 + 1
    )


PRINTED = {
    "base": base,
    "key_bed": key_bed,
    "key_plate": key_plate,
    "front": front,
    "body": body,
}
