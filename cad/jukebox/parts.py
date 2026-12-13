"""The printed parts of concept A.

The shell is one rounded envelope, hollowed and split into three parts along Y: the key bed in
front, the front part (window and card pocket), and the body behind. Lips reach across each seam.
The base closes the bottom, and screws go up through it into bosses in all three. A rubber sole
covers the whole underside, screws included.

Inside: the reader carrier (the pocket's back wall, with the reader's rails), the key plate on its
spacer, the weight lid and the cable clamp.
"""

from functools import cache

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
    Rot,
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


def rod(x: float, z: float, y0: float, y1: float, diameter: float) -> Part:
    """A cylinder along Y."""
    return Pos(x, y0, z) * Rot(-90, 0, 0) * Cylinder(diameter / 2, y1 - y0, align=BOTTOM)


# ------------------------------------------------------------------------------------- shell


def _envelope(d: Dims, inset: float, z0: float) -> Part:
    """The outer shape of the shell, shrunk by `inset` for the inside of the walls."""
    footprint = RectangleRounded(d.width - 2 * inset, d.depth - 2 * inset, d.corner_radius - inset)
    solid = Pos(0, d.depth / 2, z0) * extrude(footprint, d.height - inset - z0)
    step = block(-d.width, d.width, -1, d.step_depth + inset, d.step_height - inset, d.height + 1)
    return solid - step


@cache
def _outer(d: Dims) -> Part:
    shape = _envelope(d, 0, 0)
    # Round every edge above the base, except the inside corner of the step: a cove there would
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


@cache
def _shell(d: Dims) -> Part:
    shell = _outer(d) - _envelope(d, d.wall, -1)
    return shell - block(-d.width, d.width, -1, d.depth + 1, -1, d.base_thickness)


def _region(d: Dims, y0: float, y1: float) -> Part:
    return block(-d.width, d.width, y0, y1, -1, d.height + d.handle_height + 1)


def _lip(d: Dims, seam: float, forward: bool, z1: float, z0: float | None = None) -> Part:
    """A band just inside the shell walls that reaches across the seam at Y = `seam`.

    It stands clear of the walls it reaches into, and is rooted to the walls of its own part.
    """
    inner = d.wall + d.lip_clearance + d.lip_thickness
    reach = _envelope(d, d.wall + d.lip_clearance, -1) - _envelope(d, inner, -2)
    root = _envelope(d, d.wall - 0.01, -1) - _envelope(d, inner, -2)
    sign = -1 if forward else 1
    z0 = d.base_thickness if z0 is None else z0
    reach &= block(-d.width, d.width, seam, seam + sign * d.lip_length, z0, z1)
    root &= block(-d.width, d.width, seam, seam - sign * 2.0, z0, z1)
    return reach + root


def _boss(d: Dims, x: float, y: float, z1: float, end: float | None = None) -> Part:
    """A screw boss, tied by webs to the side wall and, if `end` is given, a front or back wall."""
    r = d.boss_diameter / 2
    z0 = d.base_thickness
    side = d.width / 2 if x > 0 else -d.width / 2
    boss = post(x, y, z0, z1, d.boss_diameter)
    boss += block(x, side, y - r, y + r, z0, z1)
    if end is not None:
        boss += block(x - r, x + r, y, end, z0, z1)
    return boss


def _pilot(d: Dims, x: float, y: float, z0: float, depth: float | None = None) -> Part:
    """A hole an M2.5 self-tapping screw cuts its thread into, from z0 upwards."""
    return post(x, y, z0 - 1, z0 + (depth or d.screw_length), d.screw_diameter * 0.85)


# ----------------------------------------------------------------------------------- key bed


def key_bed(d: Dims) -> Part:
    part = _shell(d) & _region(d, -1, d.step_depth)
    for x, y in d.boss_positions["key_bed"]:
        part += _boss(d, x, y, d.key_plate_top_z, end=0.0)
    for y in d.pillar_ys:
        part += post(0, y, d.switch_board_top_z, d.key_plate_top_z + 0.1, d.pillar_diameter)
    # The lip reaches back into the front part, above its short screw bosses.
    part += _lip(
        d, d.step_depth, forward=False, z1=d.key_plate_bottom_z - 1, z0=_front_boss_top(d) + 1
    )
    part &= _outer(d)

    for x, y in d.boss_positions["key_bed"]:
        part -= _pilot(d, x, y, d.base_thickness)
    for y in d.pillar_ys:
        part -= _pilot(d, 0, y, d.switch_board_top_z, 7.0)
    for x in d.key_xs:
        part -= post(x, d.key_y, 0, d.height, d.key_diameter + 2 * d.key_hole_clearance)
    part -= post(0, d.key_y, 0, d.height, d.light_diameter + 0.6)
    top_hole_edges = [
        e
        for e in part.edges().filter_by_position(Axis.Z, d.step_height - 0.01, d.step_height + 0.01)
        if d.wall < e.center().Y and d.step_depth - d.wall > e.center().Y
    ]
    return fillet(top_hole_edges, 1.0)


def key_plate(d: Dims) -> Part:
    """Both keys and the status light's lens on one plate; each key on a tongue."""
    top, bottom = d.key_plate_top_z, d.key_plate_bottom_z
    half = d.key_plate_half_width
    y0, y1 = d.key_plate_y
    plate = block(-half, half, y0, y1, bottom, top)
    front, hinge = d.key_tongue_front_y, d.key_hinge_y
    s, w = d.key_slot_width, d.key_tongue_width / 2
    for x in d.key_xs:
        plate -= block(x - w - s, x - w, front - s, hinge, bottom - 1, top + 1)
        plate -= block(x + w, x + w + s, front - s, hinge, bottom - 1, top + 1)
        plate -= block(x - w - s, x + w + s, front - s, front, bottom - 1, top + 1)
        for root_x in (x - w - s / 2, x + w + s / 2):
            plate -= post(root_x, hinge, bottom - 1, top + 1, d.key_slot_root_diameter)
        cap_top = d.step_height + d.key_proud
        cap = post(x, d.key_y, top - 0.01, cap_top, d.key_diameter)
        cap = fillet(cap.edges().group_by(Axis.Z)[-1], 2.0)
        plate += cap + _symbol(d, x, cap_top)
    plate += post(0, d.key_y, top - 0.01, d.step_height, d.light_diameter)
    for y in d.pillar_ys:
        plate -= post(0, y, bottom - 1, top + 1, d.pillar_diameter + 0.6)
    return plate


def _symbol(d: Dims, x: float, z: float) -> Part:
    """Two raised triangles: pointing left on Previous, right on Next."""
    sign = 1 if x > 0 else -1
    size = 7.0
    symbol = Part()
    for shift in (-size / 2, size / 2):
        back, tip = x + shift - sign * size / 2, x + shift + sign * size / 2
        corners = [(back, d.key_y - size / 2), (tip, d.key_y), (back, d.key_y + size / 2)]
        if sign < 0:
            corners.reverse()  # keep the outline anticlockwise, so it extrudes upwards
        tri = Polygon(*corners, align=None)
        symbol += Pos(0, 0, z - 0.1) * extrude(tri, d.key_symbol_height + 0.1)
    return symbol


def key_spacer(d: Dims) -> Part:
    """A frame between the switch board and the key plate, with stops under each tongue."""
    z0, z1 = d.switch_board_top_z, d.key_plate_bottom_z
    half = d.key_plate_half_width
    y0, y1 = d.key_plate_y
    t = d.spacer_wall
    spacer = block(-half, half, y0, y1, z0, z1) - block(
        -half + t, half - t, y0 + t, y1 - t, z0 - 1, z1 + 1
    )
    spacer += block(-6, 6, y0, y1, z0, z1)  # carries the pillars and shades the light
    for x in d.key_xs:
        for dx in (-12, 12):
            spacer += block(
                x + dx - 2, x + dx + 2, y0 + 0.01, d.key_tongue_front_y + 2, z0, z1 - d.key_stop_gap
            )
    for y in d.pillar_ys:
        spacer -= post(0, y, z0 - 1, z1 + 1, d.pillar_diameter + 0.6)
    spacer -= post(0, d.key_y, z0 - 1, z1 + 1, d.light_diameter)
    return spacer


# ------------------------------------------------------------------------------------- front


def _front_boss_top(d: Dims) -> float:
    """Short, so the key bed's lip fits above them."""
    return d.base_thickness + d.screw_length + 4.0


def _collar_x(d: Dims) -> float:
    """The funnel's back taper and its collar stay outside this half-width, clear of the reader."""
    return d.rail_half_width + 0.5


def front(d: Dims) -> Part:
    part = _shell(d) & _region(d, d.window_face_y, d.body_front_y)
    pw = d.pocket_inner_width / 2
    sw = pw + d.pocket_side_wall
    z0, top = d.base_thickness, d.under_top_z
    collar_z0 = d.height - d.funnel_depth - d.collar_floor

    # The frame around the window, continuing down as the front of the crumb chute.
    part += block(-sw, sw, d.window_face_y, d.pocket_front_y, z0, top)
    # The pocket's side walls, holding the reader carrier in their grooves.
    for s in (-1, 1):
        part += block(s * pw, s * sw, d.pocket_front_y, d.reader_front_y + 1.2, z0, top)
        # Collar around the funnel's ends.
        part += block(
            s * _collar_x(d),
            s * (pw + d.funnel_ends + 1.2),
            d.pocket_front_y,
            d.pocket_back_y + d.funnel_back + 1.2,
            collar_z0,
            top,
        )
    for x, y in d.boss_positions["front"]:
        part += _boss(d, x, y, _front_boss_top(d), end=d.window_face_y)
    part &= _outer(d)

    for x, y in d.boss_positions["front"]:
        part -= _pilot(d, x, y, z0)
    part -= block(-pw, pw, d.pocket_front_y, d.pocket_back_y, -1, d.height + 1)
    groove = pw + d.pocket_back_wall + d.carrier_groove_clearance
    for s in (-1, 1):
        part -= block(
            s * (pw - 0.01),
            s * groove,
            d.pocket_back_y,
            d.reader_front_y + d.carrier_groove_clearance,
            z0 - 1,
            collar_z0,
        )
    part -= _funnel(d)
    # Between the collars, the slot's back edge is straight: the reader sits right behind it.
    cx = _collar_x(d)
    part += _outer(d) & block(
        -cx, cx, d.pocket_back_y, d.pocket_back_y + d.funnel_back + 0.01, top, d.height
    )
    part -= block(
        -d.window_width / 2,
        d.window_width / 2,
        d.window_face_y - 1,
        d.pocket_front_y + 0.01,
        d.window_bottom_z,
        d.window_top_z,
    )
    # The finger notch opens the frame's top bar into the window, in front of the card.
    r = d.finger_notch_width / 2
    part -= block(
        -r, r, d.window_face_y - 1, d.pocket_front_y + 0.01, d.window_top_z - 0.01, d.height + 1
    )
    part = _round_window(d, part)

    rib = d.ledge_rib_width / 2
    x = -pw + d.ledge_rib_pitch / 2
    while x < pw:
        part += block(
            x - rib,
            x + rib,
            d.pocket_front_y - 0.01,
            d.pocket_back_y,
            d.ledge_z - d.ledge_rib_height,
            d.ledge_z,
        )
        x += d.ledge_rib_pitch
    return part


def _round_window(d: Dims, part: Part) -> Part:
    """Round the window's and the finger notch's edges on the front face."""
    half = d.window_width / 2 + 0.1
    edges = [
        e
        for e in part.edges().filter_by_position(
            Axis.Y, d.window_face_y - 0.01, d.window_face_y + 0.01
        )
        if abs(e.center().X) <= half and d.window_bottom_z - 0.1 <= e.center().Z <= d.height - 1
    ]
    return fillet(edges, d.window_edge_radius)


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


def reader_carrier(d: Dims) -> Part:
    """The pocket's back wall, with rails the reader board slides up into.

    It slides up the grooves in the pocket's side walls before the base goes on; the base holds it
    up. Printed lying on the face the card touches.
    """
    half = d.pocket_inner_width / 2 + d.pocket_back_wall
    cx = _collar_x(d) - 0.2
    y0, y1 = d.pocket_back_y, d.reader_front_y
    collar_z0 = d.height - d.funnel_depth - d.collar_floor
    carrier = block(-half, half, y0, y1, d.base_thickness, collar_z0)
    carrier += block(-cx, cx, y0, y1, d.base_thickness, d.under_top_z)
    c = d.reader_clearance
    y_lip = y1 + d.reader_thickness + c
    y_back = y_lip + d.reader_rail_wall
    board = d.reader_width / 2
    for s in (-1, 1):
        carrier += block(
            s * (board + c),
            s * (board + c + d.reader_rail_wall),
            y1,
            y_back,
            d.reader_bottom_z,
            d.under_top_z,
        )
        carrier += block(
            s * (board - d.reader_rail_depth),
            s * (board + c + d.reader_rail_wall),
            y_lip,
            y_back,
            d.reader_bottom_z,
            d.under_top_z,
        )
    return carrier


# -------------------------------------------------------------------------------------- body


def body(d: Dims) -> Part:
    part = _shell(d) & _region(d, d.body_front_y, d.depth + 1)
    part += _handle(d)
    for x, y in d.boss_positions["body"]:
        part += _boss(d, x, y, d.under_top_z, end=d.depth)
    part += _lip(d, d.body_front_y, forward=True, z1=d.height)
    part &= _outer(d) + block(
        -d.width, d.width, -1, d.depth + 1, d.height - 1, d.height + d.handle_height + 1
    )
    for x, y in d.boss_positions["body"]:
        part -= _pilot(d, x, y, d.base_thickness)
    gap = d.cable_diameter / 2 + 0.2
    part -= block(
        d.esp_x - gap,
        d.esp_x + gap,
        d.back_inner_y - 1,
        d.depth + 1,
        d.base_thickness - 1,
        d.cable_z + gap,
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
    recess = block(
        -rw, rw, y0 - 1, y0 + d.handle_recess_depth, d.height - 1, d.height + d.handle_recess_height
    )
    recess = fillet(recess.edges().filter_by(Axis.Y), 3.0)
    handle -= recess
    # Keep the back face flush with the body, inside its rounded corners.
    return handle & (
        _outer(d)
        + block(-d.width, d.width, -1, d.depth + 1, d.height - 1, d.height + d.handle_height + 1)
    )


# -------------------------------------------------------------------------------------- base


def _footprint(d: Dims, inset: float = 0.0) -> RectangleRounded:
    return Pos(0, d.depth / 2) * RectangleRounded(
        d.width - 2 * inset, d.depth - 2 * inset, d.corner_radius - inset
    )


def base(d: Dims) -> Part:
    part = extrude(_footprint(d), d.base_thickness)
    part = fillet(part.edges().group_by(Axis.Z)[0], 1.0)
    top = d.base_thickness

    # Keepers under the reader board's corners, outside its header, stop it sliding down its rails.
    keeper_x = d.reader_width / 2 - 3.0
    y0 = d.reader_front_y + 0.1
    for x in (-keeper_x, keeper_x):
        part += block(
            x - 2, x + 2, y0, y0 + d.reader_thickness + 1.5, top - 0.1, d.reader_bottom_z - 0.2
        )
    part += _esp_cradle(d)
    part += _weight_tray(d)
    part += _cable_saddle(d)

    pw = d.pocket_inner_width / 2
    # Whatever falls down the chute leaves through here.
    part -= block(-pw, pw, d.pocket_front_y, d.pocket_back_y, -1, top + 1)
    for positions in d.boss_positions.values():
        for x, y in positions:
            part -= post(x, y, -1, top + 1, d.screw_diameter + 0.4)
            part -= post(x, y, -1, d.screw_head_height + 0.2, d.screw_head_diameter + 0.4)
    for x, y in _weight_lid_screws(d):
        part -= _pilot(d, x, y, top + 2)
    for x, y in cable_clamp_screws(d):
        part -= _pilot(d, x, y, top, d.cable_z - top)
    part -= _cable_bore(d)
    return part


def sole(d: Dims) -> Part:
    """A TPU sheet stuck over the whole underside: grip, and a cover for every screw."""
    part = Pos(0, 0, -d.sole_thickness) * extrude(_footprint(d, d.sole_inset), d.sole_thickness)
    pw = d.pocket_inner_width / 2
    return part - block(-pw, pw, d.pocket_front_y, d.pocket_back_y, -5, 5)


def _esp_cradle(d: Dims) -> Part:
    """Holds the ESP32 on two ledges, with clips over its short ends; the USB end stays open."""
    c, t = 0.3, d.esp_cradle_wall
    x0, x1 = d.esp_x - d.esp_width / 2 - c, d.esp_x + d.esp_width / 2 + c
    y0, y1 = d.esp_usb_y - d.esp_length - c, d.esp_usb_y + c
    z0 = d.base_thickness - 0.1
    board_top = d.esp_board_z + d.esp_thickness
    z1 = board_top + 1.2
    cradle = block(x0 - t, x1 + t, y0 - t, y1 + t, z0, z1) - block(x0, x1, y0, y1, z0, z1 + 1)
    plug = d.usb_plug_width + 0.5
    cradle -= block(d.esp_x - plug / 2, d.esp_x + plug / 2, y1 - 0.01, y1 + t + 1, z0 + 0.1, z1 + 1)
    for x in (x0, x1 - 1.5):
        cradle += block(x, x + 1.5, y0, y1, z0, d.esp_board_z)
    # Clips over the short ends, outside the socket.
    cradle += block(x0, x1, y0 - 0.01, y0 + 1.0, board_top + 0.1, z1)
    for x in (x0, d.esp_x + plug / 2):
        cradle += block(x, x + (x1 - d.esp_x - plug / 2), y1 - 1.0, y1 + 0.01, board_top + 0.1, z1)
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


def _weight_tray_top(d: Dims) -> float:
    return d.base_thickness + d.weight_height + 0.3


def _weight_lid_screws(d: Dims) -> list[tuple[float, float]]:
    x0, x1, y0, _ = weight_box(d)
    out = 0.3 + d.weight_tray_wall + 3.0
    return [(x0 - out, y0 + 5), (x1 + out, y0 + 5)]


def _weight_tray(d: Dims) -> Part:
    x0, x1, y0, y1 = weight_box(d)
    t, c = d.weight_tray_wall, 0.3
    z0, z1 = d.base_thickness - 0.1, _weight_tray_top(d)
    tray = block(x0 - c - t, x1 + c + t, y0 - c - t, y1 + c + t, z0, z1) - block(
        x0 - c, x1 + c, y0 - c, y1 + c, z0 + 0.1, z1 + 1
    )
    for x, y in _weight_lid_screws(d):
        tray += post(x, y, z0, z1, 7.0)
    return tray


def weight_lid(d: Dims) -> Part:
    """Screwed over the weight tray, so the steel stays put when the box is dropped or upended."""
    x0, x1, y0, y1 = weight_box(d)
    out = 0.3 + d.weight_tray_wall
    z0 = _weight_tray_top(d)
    z1 = z0 + d.weight_lid_thickness
    lid = block(x0 - out, x1 + out, y0 - out, y1 + out, z0, z1)
    for x, y in _weight_lid_screws(d):
        lid += post(x, y, z0, z1, 8.0)
        lid -= post(x, y, z0 - 1, z1 + 1, d.screw_diameter + 0.4)
    return lid


def _clamp_y(d: Dims) -> tuple[float, float]:
    y0 = d.esp_usb_y + 0.5 + d.usb_plug_length + 2.0
    return (y0, y0 + d.cable_clamp_length)


def cable_clamp_screws(d: Dims) -> list[tuple[float, float]]:
    y0, y1 = _clamp_y(d)
    dx = d.cable_clamp_width / 2 - 3.0
    return [(d.esp_x - dx, (y0 + y1) / 2), (d.esp_x + dx, (y0 + y1) / 2)]


def _cable_bore(d: Dims) -> Part:
    y0, y1 = _clamp_y(d)
    return rod(d.esp_x, d.cable_z, y0 - 1, y1 + 1, d.cable_diameter - d.cable_squeeze)


def _cable_saddle(d: Dims) -> Part:
    """The lower half of the cable clamp, and a filler under the cable in the back wall's notch."""
    y0, y1 = _clamp_y(d)
    w = d.cable_clamp_width / 2
    z0 = d.base_thickness - 0.1
    saddle = block(d.esp_x - w, d.esp_x + w, y0, y1, z0, d.cable_z)
    r = d.cable_diameter / 2
    saddle += block(d.esp_x - r, d.esp_x + r, y1 - 0.01, d.depth - 0.3, z0, d.cable_z - r - 0.2)
    return saddle


def cable_clamp(d: Dims) -> Part:
    y0, y1 = _clamp_y(d)
    w = d.cable_clamp_width / 2
    z0, z1 = d.cable_z, d.cable_z + d.cable_clamp_height
    clamp = block(d.esp_x - w, d.esp_x + w, y0, y1, z0, z1) - _cable_bore(d)
    for x, y in cable_clamp_screws(d):
        clamp -= post(x, y, z0 - 1, z1 + 1, d.screw_diameter + 0.4)
        clamp -= post(x, y, z1 - d.screw_head_height - 0.2, z1 + 1, d.screw_head_diameter + 0.4)
    return clamp


# Parts she can reach once the box is closed, and those only a screwdriver reaches.
OUTSIDE = {
    "sole": sole,
    "base": base,
    "key_bed": key_bed,
    "key_plate": key_plate,
    "front": front,
    "body": body,
}
INSIDE = {
    "key_spacer": key_spacer,
    "reader_carrier": reader_carrier,
    "weight_lid": weight_lid,
    "cable_clamp": cable_clamp,
}
PRINTED = OUTSIDE | INSIDE
