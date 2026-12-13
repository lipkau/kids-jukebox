"""The printed parts of the player.

The front (face, window, pocket, the top with the keys and the slot) and the back cover (with the
handle's web) meet behind the keys. The base closes them from below; the sole hides its screws.
Inside: the reader carrier (the pocket's back wall, with the reader's rails), the key plate on its
spacer, and the weight's lid. The cassette is in `cassette.py`.
"""

from functools import cache
from math import cos, pi, sin

from build123d import (
    Align,
    Axis,
    Box,
    Circle,
    Cylinder,
    Part,
    Plane,
    Polygon,
    Pos,
    Rectangle,
    RectangleRounded,
    Rot,
    Sketch,
    Vector,
    extrude,
    fillet,
    loft,
    offset,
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


def face_slab(outline: Sketch, x: float, z: float, y0: float, y1: float) -> Part:
    """An outline drawn as seen from the front, centred on (x, z), filled from y0 to y1."""
    return Pos(0, y1, 0) * extrude(Plane.XZ * Pos(x, z) * outline, y1 - y0)


def rounded_polygon(points: list[tuple[float, float]], radii: list[float]) -> Sketch:
    """A polygon with each corner rounded by its own radius (0 keeps it sharp)."""
    sketch = Sketch() + Polygon(*points, align=None)
    for point, radius in zip(points, radii, strict=True):
        if radius:
            target = Vector(*point, 0)
            corner = min(sketch.vertices(), key=lambda v: (Vector(v) - target).length)
            sketch = fillet(corner, radius)
    return sketch


# ------------------------------------------------------------------------------------- shell


@cache
def _profiles(d: Dims) -> tuple[Sketch, Sketch, Sketch]:
    """The shell seen from above, from the side and from the front."""
    w, h, dp = d.width / 2, d.height, d.depth
    a, b = d.corner_bevel, d.edge_bevel
    plan = rounded_polygon(
        [(-w + a, 0), (w - a, 0), (w, a), (w, dp - a), (w - a, dp), (-w + a, dp), (-w, dp - a),
         (-w, a)],
        [d.bed_radius, d.bed_radius, d.corner_radius, d.corner_radius] * 2,
    )  # fmt: skip
    side = rounded_polygon(
        [(0, -20), (dp, -20), (dp, h - b), (dp - b, h), (b, h), (0, h - b)],
        [0, 0, d.bed_radius, d.edge_radius, d.edge_radius, d.bed_radius],
    )
    front = rounded_polygon(
        [(-w, -20), (w, -20), (w, h), (-w, h)], [0, 0, d.edge_radius, d.edge_radius]
    )
    return plan, side, front


@cache
def envelope(d: Dims, inset: float = 0.0) -> Part:
    """The shell's outer shape, shrunk by `inset`; open below the base."""
    plan, side, front = _profiles(d)
    if inset:
        plan, side, front = (offset(s, -inset) for s in (plan, side, front))
    return (
        Pos(0, 0, -20) * extrude(plan, d.height + 40)
        & extrude(Plane.YZ * side, d.width, both=True)
        & extrude(Plane.XZ * front, 2 * d.depth, both=True)
    )


@cache
def outer(d: Dims) -> Part:
    return envelope(d) & block(-d.width, d.width, -1, d.depth + 1, 0, d.height + 1)


@cache
def _shell(d: Dims) -> Part:
    return (
        outer(d)
        - envelope(d, d.wall)
        - block(-d.width, d.width, -1, d.depth + 1, -1, d.base_thickness)
    )


def _region(d: Dims, y0: float, y1: float) -> Part:
    return block(-d.width, d.width, y0, y1, -1, d.height + 1)


def _lip(d: Dims, seam: float, z1: float) -> Part:
    """A band just inside the shell walls that reaches forward across the seam at Y = `seam`.

    It stands clear of the walls it reaches into, and is rooted to the walls of its own part.
    """
    inner = d.wall + d.lip_clearance + d.lip_thickness
    reach = envelope(d, d.wall + d.lip_clearance) - envelope(d, inner)
    root = envelope(d, d.wall - 0.01) - envelope(d, inner)
    z0 = d.base_thickness
    reach &= block(-d.width, d.width, seam, seam - d.lip_length, z0, z1)
    root &= block(-d.width, d.width, seam, seam + 2.0, z0, z1)
    return reach + root


def _boss(d: Dims, x: float, y: float, z1: float, end: float) -> Part:
    """A screw boss, tied by webs to the side wall and to the front or back wall at Y = `end`."""
    r = d.boss_diameter / 2
    z0 = d.base_thickness
    side = d.width / 2 if x > 0 else -d.width / 2
    return (
        post(x, y, z0, z1, d.boss_diameter)
        + block(x, side, y - r, y + r, z0, z1)
        + block(x - r, x + r, y, end, z0, z1)
    )


def _pilot(d: Dims, x: float, y: float, z0: float, depth: float | None = None) -> Part:
    """A hole an M2.5 self-tapping screw cuts its thread into, from z0 upwards."""
    return post(x, y, z0 - 1, z0 + (depth or d.screw_length), d.screw_diameter * 0.85)


def _clearance(d: Dims, x: float, y: float, z0: float, z1: float) -> Part:
    return post(x, y, z0, z1, d.screw_diameter + 0.4)


# ------------------------------------------------------------------------------------- front


def _front_boss_top(d: Dims) -> float:
    return d.base_thickness + d.screw_length + 4.0


def _collar_x(d: Dims) -> float:
    """The funnel's back taper and its collar stay outside this half-width, clear of the reader."""
    return d.rail_half_width + 0.5


def _collar_z(d: Dims) -> float:
    return d.height - d.funnel_depth - d.collar_floor


def _key_outline(d: Dims, gap: float = 0.0) -> RectangleRounded:
    return RectangleRounded(d.key_width + 2 * gap, d.key_depth + 2 * gap, d.key_radius + gap)


@cache
def _front_shape(d: Dims) -> Part:
    """The front, colours not yet split off."""
    shell = _shell(d) & _region(d, -1, d.seam_y)
    for x, y in d.boss_positions["front"]:
        shell += _boss(d, x, y, _front_boss_top(d), end=0) & outer(d)
    # The fins that hold the switch board up.
    for x in d.hanger_xs:
        w = d.hanger_width / 2
        fin = block(x - w, x + w, 1.0, d.key_plate_y[0] - 0.4, d.switch_board_top_z, d.height)
        shell += fin & outer(d)
        shell -= _pilot(d, x, d.hanger_y, d.switch_board_top_z, 8.5)
    for x in d.key_xs:
        hole = extrude(_key_outline(d, d.key_hole_clearance), d.wall + 2)
        shell -= Pos(x, d.key_y, d.under_top_z - 1) * hole
    shell -= _dots(d)

    # Work in the cassette's frame until the window is cut and rounded.
    part = Pos(-d.cassette_x, 0, 0) * shell
    here = Pos(-d.cassette_x, 0, 0) * outer(d)
    pw = d.pocket_inner_width / 2
    sw = pw + d.pocket_side_wall
    z0, top = d.base_thickness, d.under_top_z

    # The frame round the window, continuing down as the front of the crumb chute.
    part += block(-sw, sw, 0, d.pocket_front_y, z0, top) & here
    for s in (-1, 1):
        # The pocket's side walls, holding the reader carrier in their grooves.
        part += block(s * pw, s * sw, d.pocket_front_y, d.reader_front_y + 1.2, z0, top) & here
        # A collar round the funnel's ends.
        part += (
            block(
                s * _collar_x(d),
                s * (pw + d.funnel_ends + 1.2),
                d.pocket_front_y,
                d.pocket_back_y + d.funnel_back + 1.2,
                _collar_z(d),
                top,
            )
            & here
        )
    part -= block(-pw, pw, d.pocket_front_y, d.pocket_back_y, -1, d.height + 1)
    groove = pw + d.pocket_back_wall + d.carrier_groove_clearance
    for s in (-1, 1):
        part -= block(
            s * (pw - 0.01),
            s * groove,
            d.pocket_back_y,
            d.reader_front_y + d.carrier_groove_clearance,
            z0 - 1,
            _collar_z(d),
        )
    part -= _funnel(d)
    # Between the collars the slot's back edge is straight: the reader sits right behind it.
    cx = _collar_x(d)
    part += here & block(
        -cx, cx, d.pocket_back_y, d.pocket_back_y + d.funnel_back + 0.01, top, d.height
    )
    window_h = d.window_top_z - d.window_bottom_z
    part -= face_slab(
        RectangleRounded(d.window_width, window_h, 4.0),
        0,
        (d.window_top_z + d.window_bottom_z) / 2,
        -1,
        d.pocket_front_y + 0.01,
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
    part = Pos(d.cassette_x, 0, 0) * part
    for x, y in d.boss_positions["front"]:
        part -= _pilot(d, x, y, d.base_thickness)
    return part


def _dot_centres(d: Dims) -> list[tuple[float, float]]:
    limit = d.grille_radius - d.dot_diameter / 2 - 1.5
    row = d.dot_pitch * 3**0.5 / 2
    n = int(limit / row) + 1
    centres = []
    for i in range(-n, n + 1):
        shift = d.dot_pitch / 2 if i % 2 else 0.0
        for j in range(-n - 1, n + 2):
            u, v = j * d.dot_pitch + shift, i * row
            if u * u + v * v <= limit * limit:
                centres.append((d.deck_x + u, d.grille_z + v))
    return centres


def _dots(d: Dims) -> Part:
    dots = Sketch() + [Pos(x - d.deck_x, z - d.grille_z) * Circle(d.dot_diameter / 2)
                       for x, z in _dot_centres(d)]  # fmt: skip
    return face_slab(dots, d.deck_x, d.grille_z, -1, d.dot_depth)


def _round_window(d: Dims, part: Part) -> Part:
    """Round the window's edge on the front face."""
    half = d.window_width / 2 + 0.1
    z0, z1 = d.window_bottom_z - 0.1, d.window_top_z + 0.1
    edges = [
        e
        for e in part.edges().filter_by_position(Axis.Y, -0.01, 0.01)
        if abs(e.center().X) <= half and z0 <= e.center().Z <= z1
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


def _front_colours(d: Dims) -> dict[str, Part]:
    """Where the front takes another colour: regions as deep as the inlays, at the face."""
    y0, y1 = -1, d.inlay_depth
    window_h = d.window_top_z - d.window_bottom_z
    bezel = RectangleRounded(
        d.window_width + 2 * d.bezel_width, window_h + 2 * d.bezel_width, d.bezel_radius
    )
    r = d.grille_radius
    return {
        "bezel": face_slab(bezel, d.cassette_x, (d.window_top_z + d.window_bottom_z) / 2, y0, y1),
        "speaker_ring": face_slab(
            Circle(r + d.grille_ring) - Circle(r), d.deck_x, d.grille_z, y0, y1
        ),
        "speaker": face_slab(Circle(r), d.deck_x, d.grille_z, y0, y1),
    }


@cache
def front_inlays(d: Dims) -> dict[str, Part]:
    shape = _front_shape(d)
    return {name: shape & region for name, region in _front_colours(d).items()}


def front(d: Dims) -> Part:
    part = _front_shape(d)
    for region in _front_colours(d).values():
        part -= region
    return part


# --------------------------------------------------------------------------------------- keys


def key_plate(d: Dims) -> Part:
    """All three keys on one plate, each on a tongue that flexes at its back edge."""
    top, bottom = d.key_plate_top_z, d.key_plate_bottom_z
    half = d.key_plate_half_width
    plate = block(d.deck_x - half, d.deck_x + half, *d.key_plate_y, bottom, top)
    front, hinge = d.key_tongue_front_y, d.key_hinge_y
    s, w = d.key_slot_width, d.key_tongue_width / 2
    cap_top = d.height + d.key_proud
    for x in d.key_xs:
        plate -= block(x - w - s, x - w, front - s, hinge, bottom - 1, top + 1)
        plate -= block(x + w, x + w + s, front - s, hinge, bottom - 1, top + 1)
        plate -= block(x - w - s, x + w + s, front - s, front, bottom - 1, top + 1)
        for root_x in (x - w - s / 2, x + w + s / 2):
            plate -= post(root_x, hinge, bottom - 1, top + 1, d.key_slot_root_diameter)
        cap = Pos(x, d.key_y, top - 0.01) * extrude(_key_outline(d), cap_top - top + 0.01)
        plate += fillet(cap.edges().group_by(Axis.Z)[-1], d.key_round)
    return plate


def _triangle(x: float, y: float, size: float, pointing: int) -> Polygon:
    back, tip = x - pointing * size / 2, x + pointing * size / 2
    corners = [(back, y - size / 2), (tip, y), (back, y + size / 2)]
    if pointing < 0:
        corners.reverse()  # keep the outline anticlockwise, so it extrudes upwards
    return Polygon(*corners, align=None)


def key_symbols(d: Dims) -> Part:
    """◀◀  ▶‖  ▶▶, raised on the caps: the plate's last layers, printed in another colour."""
    size, y = 7.5, d.key_y
    previous, play, following = d.key_xs
    shapes = [
        _triangle(previous - size * 0.45, y, size, -1),
        _triangle(previous + size * 0.45, y, size, -1),
        _triangle(play - 3.6, y, size, 1),
        Pos(play + 3.0, y) * Rectangle(2.2, size),
        Pos(play + 6.4, y) * Rectangle(2.2, size),
        _triangle(following - size * 0.45, y, size, 1),
        _triangle(following + size * 0.45, y, size, 1),
    ]
    z = d.height + d.key_proud
    return Part() + [Pos(0, 0, z) * extrude(s, d.key_symbol_height) for s in shapes]


def _board_box(d: Dims) -> tuple[float, float, float, float]:
    half = d.key_plate_half_width
    return (d.deck_x - half, d.deck_x + half, d.key_board_front_y, d.key_plate_y[1])


def key_spacer(d: Dims) -> Part:
    """A frame between the switch board and the key plate, with stops under each tongue.

    Notches round the fins locate it; it prints standing on its board side.
    """
    z0, z1 = d.switch_board_top_z, d.key_plate_bottom_z
    x0, x1, y0, y1 = _board_box(d)
    t = d.spacer_wall
    spacer = block(x0, x1, y0, y1, z0, z1) - block(x0 + t, x1 - t, y0 + t, y1 - t, z0 - 1, z1 + 1)
    fin_back = d.key_plate_y[0] - 0.4
    for x in d.hanger_xs:
        w = d.hanger_width / 2 + 0.2
        spacer += block(x - w - t, x + w + t, y0, fin_back + 0.2 + t, z0, z1)
        spacer -= block(x - w, x + w, y0 - 1, fin_back + 0.2, z0 - 1, z1 + 1)
    for x in d.key_xs:
        for dx in (-10.5, 10.5):
            spacer += block(
                x + dx - 1.5,
                x + dx + 1.5,
                y0 + 0.01,
                d.key_tongue_front_y + 2,
                z0,
                z1 - d.key_stop_gap,
            )
    return spacer


# ---------------------------------------------------------------------------------- reader


def reader_carrier(d: Dims) -> Part:
    """The pocket's back wall, with rails the reader board slides up into.

    It slides up the grooves in the pocket's side walls before the base goes on; the base holds it
    up. Printed lying on the face the cassette touches.
    """
    half = d.pocket_inner_width / 2 + d.pocket_back_wall
    cx = _collar_x(d) - 0.2
    y0, y1 = d.pocket_back_y, d.reader_front_y
    carrier = block(-half, half, y0, y1, d.base_thickness, _collar_z(d))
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
    return Pos(d.cassette_x, 0, 0) * carrier


# ------------------------------------------------------------------------- back and handle


def _handle_outline(d: Dims, z0: float, inner: float = 0.0) -> Sketch:
    """The arch's outline; with `inner`, its opening, grown by `inner` beyond the bar."""
    w, top = d.handle_width / 2, d.height + d.handle_height
    r = d.handle_radius
    if inner:
        shrink = d.handle_bar - inner
        w, top, r = w - shrink, top - shrink, r - shrink
    return rounded_polygon([(-w, z0), (w, z0), (w, top), (-w, top)], [0, 0, r, r])


WEB_REBATE = 1.5  # how far the web reaches into the arch, all round its opening


def handle_screws(d: Dims) -> list[tuple[float, float]]:
    x = d.handle_width / 2 - d.handle_bar / 2
    return [(-x, d.handle_y + 3.0), (x, d.handle_y + 3.0)]


def body(d: Dims) -> Part:
    """The back cover: the back wall, the top behind the keys, and the web behind the handle."""
    part = _shell(d) & _region(d, d.seam_y, d.depth + 1)
    for x, y in d.boss_positions["body"]:
        part += _boss(d, x, y, d.under_top_z, end=d.depth)
    part += _lip(d, d.seam_y, z1=d.switch_board_bottom_z - 4)
    part &= outer(d)
    # Behind the handle the back face runs straight up into the web: no rounded edge to bridge.
    w = d.handle_width / 2
    part += block(-w, w, d.depth - 8, d.depth, d.height - 8, d.height) - outer(d)
    # The web fills the arch's opening, flush with the back, its edges in a rebate in the arch.
    opening = _handle_outline(d, d.height - 8, inner=0.01 + WEB_REBATE)
    part += Pos(0, d.depth, 0) * extrude(Plane.XZ * opening, d.web_thickness)
    for x, y in d.boss_positions["body"]:
        part -= _pilot(d, x, y, d.base_thickness)
    for x, y in handle_screws(d):
        part -= _clearance(d, x, y, d.under_top_z - 1, d.height + 1)
    # The socket's opening: a notch up from the wall's foot, so the wall drops over the socket.
    c = d.socket_clearance
    nose_w, nose_h = d.socket_nose_width / 2 + c, d.socket_nose_height / 2 + c
    part -= block(
        d.socket_x - nose_w,
        d.socket_x + nose_w,
        d.back_inner_y - 1,
        d.depth + 1,
        d.base_thickness - 1,
        d.socket_z + nose_h,
    )
    return part


def handle(d: Dims) -> Part:
    """An arch on the top, flush with the back. Screws from inside the back cover hold it.

    Prints lying on its back face.
    """
    arch = _handle_outline(d, d.height) - _handle_outline(d, d.height - 1, inner=0.01)
    part = Pos(0, d.depth, 0) * extrude(Plane.XZ * arch, d.depth - d.handle_y)
    rebate = _handle_outline(d, d.height - 1, inner=WEB_REBATE + 0.2)
    part -= Pos(0, d.depth + 1, 0) * extrude(Plane.XZ * rebate, d.web_thickness + 1.2)
    front_edges = [
        e
        for e in part.edges().filter_by_position(Axis.Y, d.handle_y - 0.01, d.handle_y + 0.01)
        if d.height + 0.01 < e.center().Z
    ]
    part = fillet(front_edges, d.handle_round)
    for x, y in handle_screws(d):
        part -= _pilot(d, x, y, d.height, 8.0)
    return part


# -------------------------------------------------------------------------------------- base


def _footprint(d: Dims, inset: float = 0.0) -> Sketch:
    plan = _profiles(d)[0]
    return offset(plan, -inset) if inset else plan


def base(d: Dims) -> Part:
    part = extrude(_footprint(d), d.base_thickness)
    part = fillet(part.edges().group_by(Axis.Z)[0], 1.0)
    top = d.base_thickness

    # Keepers under the reader board's corners, outside its header, stop it sliding down its rails.
    keeper_x = d.reader_width / 2 - 3.0
    y0 = d.reader_front_y + 0.1
    for x in (d.cassette_x - keeper_x, d.cassette_x + keeper_x):
        part += block(
            x - 2, x + 2, y0, y0 + d.reader_thickness + 1.5, top - 0.1, d.reader_bottom_z - 0.2
        )
    part += _esp_cradle(d)
    part += _weight_tray(d)
    part += _socket_fork(d)

    pw = d.pocket_inner_width / 2
    # Whatever falls down the chute leaves through here.
    part -= block(
        d.cassette_x - pw, d.cassette_x + pw, d.pocket_front_y, d.pocket_back_y, -1, top + 1
    )
    for positions in d.boss_positions.values():
        for x, y in positions:
            part -= _clearance(d, x, y, -1, top + 1)
            part -= post(x, y, -1, d.screw_head_height + 0.2, d.screw_head_diameter + 0.4)
    # Open at the posts' tops, where the lid's screws come down into them.
    pilot_bottom = weight_tray_top(d) + d.weight_lid_thickness - d.screw_length - 1
    for x, y in weight_lid_screws(d):
        part -= _pilot(d, x, y, pilot_bottom, weight_tray_top(d) - pilot_bottom + 1)
    return part


def sole(d: Dims) -> Part:
    """A TPU sheet stuck over the whole underside: grip, and a cover for every screw."""
    part = Pos(0, 0, -d.sole_thickness) * extrude(_footprint(d, d.sole_inset), d.sole_thickness)
    pw = d.pocket_inner_width / 2
    return part - block(
        d.cassette_x - pw, d.cassette_x + pw, d.pocket_front_y, d.pocket_back_y, -5, 5
    )


def _esp_cradle(d: Dims) -> Part:
    """Holds the ESP32 on two ledges, between an end stop and two corner stops, under four clips.

    The clips stand free of everything else, tall enough to spring aside as the board is pushed
    down past them.
    """
    c, t = 0.2, d.clip_thickness
    x0, x1 = d.esp_x0 - c, d.esp_x1 + c
    y0, y1 = d.esp_y - d.esp_width / 2, d.esp_y + d.esp_width / 2
    z0 = d.base_thickness - 0.1
    board_top = d.esp_board_z + d.esp_thickness
    cradle = Part()
    for y in (y0, y1 - 1.5):
        cradle += block(x0 + 0.5, x1 - 0.5, y, y + 1.5, z0, d.esp_board_z)
    cradle += block(x0 - t, x0, y0, y1, z0, board_top + 1.0)
    for y in (y0, y1 - 2.0):
        cradle += block(x1, x1 + t, y, y + 2.0, z0, board_top + 1.0)
    w = d.clip_width / 2
    for x in (x0 + 5.0, x1 - 7.0):
        for side, edge in ((-1, y0), (1, y1)):
            inner = edge + side * c
            outer = inner + side * t
            cradle += block(x - w, x + w, inner, outer, z0, board_top + 0.1)
            barb = Polygon(
                (outer, board_top + 0.1),
                (inner - side * d.clip_barb, board_top + 0.1),
                (outer, board_top + 0.1 + 2.0),
                align=None,
            )
            cradle += Pos(x, 0, 0) * extrude(Plane.YZ * barb, w, both=True)
    return cradle


def _socket_fork(d: Dims) -> Part:
    """Holds the panel socket's flange against the back wall, and fills the notch under its nose."""
    c = d.socket_clearance
    flange_back = d.socket_flange_y - d.socket_flange_thickness - c
    fw = d.socket_flange_width / 2
    body_w = d.socket_body_width / 2 + c
    z0, z1 = d.base_thickness - 0.1, d.socket_z + d.socket_flange_height / 2
    fork = block(d.socket_x - fw, d.socket_x + fw, flange_back - d.socket_fork, flange_back, z0, z1)
    fork -= block(
        d.socket_x - body_w,
        d.socket_x + body_w,
        flange_back - d.socket_fork - 1,
        flange_back + 1,
        d.socket_z - d.socket_body_height / 2 - c,
        z1 + 1,
    )
    # The flange stands on this ledge.
    flange_bottom = d.socket_z - d.socket_flange_height / 2
    fork += block(d.socket_x - fw, d.socket_x + fw, flange_back, d.back_inner_y, z0, flange_bottom)
    nose_w = d.socket_nose_width / 2
    fork += block(
        d.socket_x - nose_w,
        d.socket_x + nose_w,
        d.back_inner_y - 0.01,
        d.depth - 0.3,
        z0,
        d.socket_z - d.socket_nose_height / 2,
    )
    return fork


def weight_box(d: Dims) -> tuple[float, float, float, float]:
    """X and Y extents of the steel weight."""
    y1 = d.back_inner_y - d.weight_back_gap
    return (
        d.weight_x - d.weight_length / 2,
        d.weight_x + d.weight_length / 2,
        y1 - d.weight_depth,
        y1,
    )


def weight_tray_top(d: Dims) -> float:
    return d.base_thickness + d.weight_height + 0.3


def weight_lid_screws(d: Dims) -> list[tuple[float, float]]:
    x0, x1, y0, _ = weight_box(d)
    out = 0.3 + d.weight_tray_wall + 3.0
    return [(x0 - out, y0 + 5), (x1 + out, y0 + 5)]


def _weight_tray(d: Dims) -> Part:
    x0, x1, y0, y1 = weight_box(d)
    t, c = d.weight_tray_wall, 0.3
    z0, z1 = d.base_thickness - 0.1, weight_tray_top(d)
    tray = block(x0 - c - t, x1 + c + t, y0 - c - t, y1 + c + t, z0, z1) - block(
        x0 - c, x1 + c, y0 - c, y1 + c, z0 + 0.1, z1 + 1
    )
    for x, y in weight_lid_screws(d):
        tray += post(x, y, z0, z1, 7.0)
    return tray


def weight_lid(d: Dims) -> Part:
    """Screwed over the weight tray, so the steel stays put when the box is dropped or upended."""
    x0, x1, y0, y1 = weight_box(d)
    out = 0.3 + d.weight_tray_wall
    z0 = weight_tray_top(d)
    z1 = z0 + d.weight_lid_thickness
    lid = block(x0 - out, x1 + out, y0 - out, y1 + out, z0, z1)
    for x, y in weight_lid_screws(d):
        lid += post(x, y, z0, z1, 8.0)
        lid -= _clearance(d, x, y, z0 - 1, z1 + 1)
    return lid


# ------------------------------------------------------------------------------------ reels


def reel_teeth(diameter: float) -> list[tuple[float, float]]:
    """A toothed hub, like a cassette reel's, as an outline round (0, 0)."""
    teeth = []
    for i in range(12):
        radius = diameter * (0.16 if i % 2 else 0.25)
        teeth.append((radius * cos(i * pi / 6), radius * sin(i * pi / 6)))
    return teeth
