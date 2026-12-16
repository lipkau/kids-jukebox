"""The printed parts of the player.

The front (face, window, pocket, the top with the keys and the slot) and the back cover (with the
handle) meet behind the keys. The base carries the reader and the sole hides its screws.
The switch tray clamps the key plate. The cassette is in cassette.py.
"""

from functools import cache
from math import cos, pi, sin

from build123d import (
    Align,
    Axis,
    Box,
    Circle,
    Cylinder,
    FontStyle,
    Part,
    Plane,
    Polygon,
    Pos,
    Rectangle,
    RectangleRounded,
    Rot,
    Sketch,
    Text,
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


def _roof(d: Dims, clearance: float) -> Part:
    # Continue the back cover right up to the slot so the slot never bridges.
    w = d.roof_half_width + clearance
    return block(
        d.cassette_x - w, d.cassette_x + w, d.pocket_back_y, d.seam_y + 1, d.under_top_z, d.height
    )


def _key_outline(d: Dims, gap: float = 0.0) -> RectangleRounded:
    return RectangleRounded(d.key_width + 2 * gap, d.key_depth + 2 * gap, d.key_radius + gap)


@cache
def _front_shape(d: Dims) -> Part:
    """The front, colours not yet split off."""
    shell = _shell(d) & _region(d, -1, d.seam_y)
    for x, y in d.boss_positions["front"]:
        shell += _boss(d, x, y, _front_boss_top(d), end=0) & outer(d)
    # The fins that hold the switch tray up.
    for x in d.hanger_xs:
        w = d.hanger_width / 2
        fin = block(x - w, x + w, 1.0, d.key_plate_y[0] - 0.4, d.switch_seat_top_z, d.height)
        shell += fin & outer(d)
        shell -= _pilot(d, x, d.hanger_y, d.switch_seat_top_z, 8.5)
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
        part += block(s * pw, s * sw, d.pocket_front_y, d.carrier_back_y + 1.2, z0, top) & here
    part -= block(-pw, pw, d.pocket_front_y, d.pocket_back_y, -1, d.height + 1)
    groove = pw + d.pocket_back_wall + d.carrier_groove_clearance
    for s in (-1, 1):
        part -= block(
            s * (pw - 0.01),
            s * groove,
            d.pocket_back_y,
            d.carrier_back_y + d.carrier_groove_clearance,
            z0 - 1,
            top,
        )
    part -= _funnel(d)
    part -= Pos(-d.cassette_x, 0, 0) * _roof(d, d.lip_clearance)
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
    wide_y1 = d.pocket_back_y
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


def _triangle(x: float, y: float, size: float, pointing: int) -> Sketch:
    back, tip = x - pointing * size / 2, x + pointing * size / 2
    corners = [(back, y - size / 2), (tip, y), (back, y + size / 2)]
    if pointing < 0:
        corners.reverse()  # keep the outline anticlockwise, so it extrudes upwards
    return rounded_polygon(corners, [0.6] * 3)


def key_symbols(d: Dims) -> Part:
    """◀◀  ▶‖  ▶▶, raised on the caps: the plate's last layers, printed in another colour."""
    size, y = 7.5, d.key_y
    previous, play, following = d.key_xs
    shapes = [
        _triangle(previous - size * 0.6, y, size, -1),
        _triangle(previous + size * 0.6, y, size, -1),
        _triangle(play - 3.6, y, size, 1),
        Pos(play + 3.0, y) * Rectangle(2.2, size),
        Pos(play + 6.4, y) * Rectangle(2.2, size),
        _triangle(following - size * 0.6, y, size, 1),
        _triangle(following + size * 0.6, y, size, 1),
    ]
    z = d.height + d.key_proud
    return Part() + [Pos(0, 0, z) * extrude(s, d.key_symbol_height) for s in shapes]


def _board_box(d: Dims) -> tuple[float, float, float, float]:
    half = d.key_plate_half_width
    return (d.deck_x - half, d.deck_x + half, d.key_tray_front_y, d.key_plate_y[1])


def switch_tray(d: Dims) -> Part:
    """A drilled floor, switch pockets and stops under the free ends of the tongues."""
    z0, z1 = d.switch_seat_top_z, d.key_plate_bottom_z
    x0, x1, y0, y1 = _board_box(d)
    t = d.spacer_wall
    spacer = block(x0, x1, y0, y1, z0, z1) - block(
        x0 + t, x1 - t, y0 + t, y1 - d.lip_thickness, z0 - 1, z1 + 1
    )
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
    floor = block(x0, x1, y0, y1, d.switch_seat_bottom_z, z0)
    for x in d.hanger_xs:
        floor -= _clearance(d, x, d.hanger_y, d.switch_seat_bottom_z - 1, z0 + 1)
    r = d.switch_size / 2 + d.switch_clearance
    outer_r = r + d.seat_wall
    y = d.key_y
    for x in d.key_xs:
        rim = block(x - outer_r, x + outer_r, y - outer_r, y + outer_r, z0, z0 + d.seat_depth)
        rim -= block(x - r, x + r, y - r, y + r, z0 - 1, z1)
        if x == d.deck_x:
            rim -= block(x - r, x + r, y - outer_r - 1, y, z0 - 1, z1)
            # A shroud holds the lamp upright and sends its light into the Play tongue, which
            # the slots part from the other keys on three sides.
            bore = d.led_bore
            floor += post(x, d.led_y, z0, d.led_shroud_top_z, bore + 2 * d.led_wall)
            floor -= post(x, d.led_y, z0, z1, bore)
            for sign in (-1, 1):
                floor -= post(
                    x + sign * d.led_pitch / 2,
                    d.led_y,
                    d.switch_seat_bottom_z - 1,
                    z0 + 1,
                    d.led_wire_hole,
                )
        for side in (-1, 1):
            v = y + side * d.locator_pitch / 2
            floor -= post(
                x,
                v,
                d.switch_seat_bottom_z - 1,
                z0 + 1,
                d.locator_diameter + 2 * d.switch_clearance,
            )
            for row in (-1, 1):
                u, v = x + side * d.lead_span / 2, y + row * d.lead_pitch / 2
                a = d.lead_slot / 2
                slot = block(u - a, u + a, v - a, v + a, d.switch_seat_bottom_z - 1, z1)
                floor -= slot
                rim -= slot
        floor += rim
    return spacer + floor


# ---------------------------------------------------------------------------------- reader


def reader_carrier(d: Dims) -> Part:
    """The wall behind the pocket and the rails the reader slides down, grown from the base.
    Ledges on the wall under the board's side edges hold it off the wall, so the solder joints of
    its header clear it."""
    half = d.pocket_inner_width / 2 + d.pocket_back_wall
    y0, y1 = d.pocket_back_y, d.carrier_back_y
    z0, z1 = d.base_thickness, d.under_top_z - d.lip_clearance
    carrier = block(-half, half, y0, y1, z0, z1)
    c = d.reader_clearance
    y_lip = d.reader_front_y + d.reader_thickness + c
    y_back = y_lip + d.reader_rail_wall
    board = d.reader_width / 2
    inner, outer = board - d.reader_rail_depth, board + c + d.reader_rail_wall
    for s in (-1, 1):
        carrier += block(s * (board + c), s * outer, y1, y_back, z0, z1)
        carrier += block(s * inner, s * outer, y_lip, y_back, z0, z1)
        carrier += block(s * inner, s * (board + c), y1 - 0.01, d.reader_front_y, z0, z1)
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


@cache
def _body_shape(d: Dims) -> Part:
    """The back cover: the back wall, the top behind the keys, and the web behind the handle."""
    part = _shell(d) & _region(d, d.seam_y, d.depth + 1)
    for x, y in d.boss_positions["body"]:
        part += _boss(d, x, y, d.under_top_z, end=d.depth)
    part += _lip(d, d.seam_y, z1=d.switch_seat_bottom_z - 4)
    part &= outer(d)
    # Behind the handle the back face runs straight up into the web: no rounded edge to bridge.
    w = d.handle_width / 2
    part += block(-w, w, d.depth - 8, d.depth, d.height - 8, d.height) - outer(d)
    opening = _handle_outline(d, d.height - 8, inner=0.01)
    part += Pos(0, d.depth, 0) * extrude(Plane.XZ * opening, d.web_thickness)
    part += _roof(d, 0)
    x0, x1, y0, _ = weight_box(d)
    top = weight_tray_top(d) + d.lip_clearance
    part += block(x0, x1, y0, d.back_inner_y, top, top + d.weight_shelf_thickness)
    for x, y in d.boss_positions["body"]:
        part -= _pilot(d, x, y, d.base_thickness)
    # The jack's thread fills a bore through a panel as thick as the thread is long: its collar
    # bears on the inside for pulls, the bore takes side loads, and a plug of any size rests on
    # the flat back. A cradle on the base takes pushes (ADR 0010).
    x, z = d.jack_x, d.jack_z
    # Low on the back, the cable leaves at shelf level and a yank has little leverage to tip the
    # box. The boss stands on the base there, so it stops at the base's top.
    r = d.jack_boss / 2
    boss = rod(x, z, d.jack_seat, d.depth, d.jack_boss)
    part += boss & block(x - r, x + r, d.jack_seat, d.depth, d.base_thickness, z + r)
    part -= rod(x, z, d.jack_seat - 1, d.depth + 1, d.jack_thread + 2 * d.jack_clearance)
    return part


def _power_label(d: Dims) -> Sketch:
    """ "5V" and the centre-positive symbol, as read from behind, left of the jack. Strokes are at
    least 1.2 mm, so a 0.4 mm nozzle draws them with three lines."""
    t, r = d.label_stroke, d.label_symbol / 2
    # Centre positive: the dot leads to +, the open ring to -.
    # The ring opens wide enough to leave 1.6 mm of blue either side of the line through it.
    ring = Circle(r) - Circle(r - t) - Pos(r / 2, 0) * Rectangle(r, 3 * t + 2 * 0.4)
    symbol = ring + Circle(t) + Pos(r / 2 + 1.5, 0) * Rectangle(r + 3, t)
    # The lead to - runs into the ring's wall, not just to its edge: a touching point would leave
    # the mesh non-manifold.
    symbol += Pos(-r - 1.5 + t / 4, 0) * Rectangle(3 + t / 2, t)
    symbol += Pos(-r - 3 - d.label_sign / 2, 0) * Rectangle(d.label_sign, t)
    plus = Pos(r + 3 + d.label_sign / 2, 0) * (
        Rectangle(d.label_sign, t) + Rectangle(t, d.label_sign)
    )
    symbol += plus
    text = Text("5V", d.label_text, font_style=FontStyle.BOLD)
    width = symbol.bounding_box().size.X
    # The row ends label_gap short of the jack's axis; in the view from behind, -X is to the right.
    end = -d.jack_x - d.label_gap
    sketch = Pos(end - width / 2, 0) * symbol
    sketch += Pos(end - width - d.label_spacing - text.bounding_box().size.X / 2, 0) * text
    return sketch


def _power_label_region(d: Dims) -> Part:
    y0 = d.depth - d.inlay_depth
    plane = Plane(origin=(0, y0, d.jack_z), x_dir=(-1, 0, 0), z_dir=(0, 1, 0))
    return extrude(plane * _power_label(d), d.inlay_depth + 1)


def body(d: Dims) -> Part:
    return _body_shape(d) - _power_label_region(d)


def power_label(d: Dims) -> Part:
    """Cream inlay in the back's first layers: the adapter's voltage and polarity."""
    return _body_shape(d) & _power_label_region(d)


def handle(d: Dims) -> Part:
    """Cream region fused to the cover along the web and both feet."""
    arch = _handle_outline(d, d.height) - _handle_outline(d, d.height - 1, inner=0.01)
    part = Pos(0, d.depth, 0) * extrude(Plane.XZ * arch, d.depth - d.handle_y)
    front_edges = [
        e
        for e in part.edges().filter_by_position(Axis.Y, d.handle_y - 0.01, d.handle_y + 0.01)
        if d.height + 0.01 < e.center().Z
    ]
    part = fillet(front_edges, d.handle_round)
    return part


# -------------------------------------------------------------------------------------- base


def _footprint(d: Dims, inset: float = 0.0) -> Sketch:
    plan = _profiles(d)[0]
    return offset(plan, -inset) if inset else plan


def base(d: Dims) -> Part:
    part = extrude(_footprint(d), d.base_thickness)
    part = fillet(part.edges().group_by(Axis.Z)[0], 1.0)
    top = d.base_thickness

    part += reader_carrier(d)
    # Keepers under the reader board's corners stop it sliding down its rails.
    keeper_x = d.reader_width / 2 - 3.0
    y0, y1 = d.carrier_back_y, d.reader_front_y + d.reader_thickness + 1.5
    for x in (d.cassette_x - keeper_x, d.cassette_x + keeper_x):
        part += block(x - 2, x + 2, y0, y1, top - 0.1, d.reader_bottom_z - 0.2)
    part += esp_cradle(d)
    part += jack_cradle(d)
    part += _weight_tray(d)

    pw = d.pocket_inner_width / 2
    # Whatever falls down the chute leaves through here.
    part -= block(
        d.cassette_x - pw, d.cassette_x + pw, d.pocket_front_y, d.pocket_back_y, -1, top + 1
    )
    for positions in d.boss_positions.values():
        for x, y in positions:
            part -= _clearance(d, x, y, -1, top + 1)
            part -= post(x, y, -1, d.screw_head_height + 0.2, d.screw_head_diameter + 0.4)
    return part


def sole(d: Dims) -> Part:
    """A TPU sheet stuck over the whole underside: grip, and a cover for every screw."""
    part = Pos(0, 0, -d.sole_thickness) * extrude(_footprint(d, d.sole_inset), d.sole_thickness)
    pw = d.pocket_inner_width / 2
    return part - block(
        d.cassette_x - pw, d.cassette_x + pw, d.pocket_front_y, d.pocket_back_y, -5, 5
    )


def esp_clips(d: Dims, bend: float = 0.0) -> Part:
    """Four posts with hooks over the board's ends. A ramp on each hook pushes it aside as the
    board goes in; its square underside holds the board down. With `bend`, each hook stands that
    far outward, as the board's edge pushes it."""
    x, y0, y1 = d.esp_x, d.esp_start, d.esp_end
    c, t = d.clip_clearance, d.clip_thickness
    z = d.base_thickness - 0.1
    top = d.esp_board_z + d.esp_thickness + c
    w = d.clip_width / 2
    clips = Part()
    for side in (-1, 1):
        a = x + side * d.clip_offset
        for sign, end in ((-1, y0), (1, y1)):
            inner = end + sign * c
            outer = inner + sign * t
            tip = inner - sign * d.clip_barb
            hook = Polygon(
                (outer, top),
                (tip, top),
                (tip, top + d.clip_land),
                (outer, top + d.clip_land + d.clip_ramp),
                align=None,
            )
            clip = block(a - w, a + w, inner, outer, z, top)
            clip += Pos(a, 0, 0) * extrude(Plane.YZ * hook, w, both=True)
            if bend:
                angle = -sign * bend / (top - z) * 180 / pi
                clip = Pos(0, outer, z) * Rot(angle, 0, 0) * Pos(0, -outer, -z) * clip
            clips += clip
    return clips


def esp_stops(d: Dims) -> Part:
    """Solid blocks just off both ends of the board, below its top, so the board can't slide and
    the clips only ever hold it down. The socket overhangs the near end above them."""
    x, c = d.esp_x, d.esp_stop_clearance
    z0, z1 = d.base_thickness - 0.1, d.esp_board_z + d.esp_thickness - c
    w = d.esp_stop_width / 2
    far = block(x - w, x + w, d.esp_start - c - d.esp_stop_depth, d.esp_start - c, z0, z1)
    # The near stop ends short of the back wall, so the shell lowers past it.
    back = min(d.esp_end + c + d.esp_stop_depth, d.back_inner_y - d.lip_clearance)
    near = block(x - w, x + w, d.esp_end + c, back, z0, z1)
    return far + near


def esp_cradle(d: Dims) -> Part:
    """The board stands on two ledges between side rails, clipped down at its ends, with stops
    off both ends. Both pin rows stay free for wires."""
    x, y0, y1 = d.esp_x, d.esp_start, d.esp_end
    c, t = d.clip_clearance, d.clip_thickness
    z = d.base_thickness - 0.1
    top = d.esp_board_z + d.esp_thickness + c
    cradle = esp_clips(d) + esp_stops(d)
    for side in (-1, 1):
        a = x + side * d.clip_offset
        cradle += block(a - side * t, a, y0 + 3, y1 - 3, z, d.esp_board_z)
        edge = x + side * (d.esp_width / 2 + c)
        cradle += block(edge, edge + side * t, y0 + 3, y1 - 3, z, top)
    return cradle


def jack_cradle(d: Dims) -> Part:
    """Rises from the base behind the jack's collar as the shell goes on, open above for the
    jack's body: it takes pushes on the plug. Two ribs either side of terminal 1 stop the jack
    turning. A chamfer on its top front edge pushes a collar that sits back a little home."""
    x, z, seat = d.jack_x, d.jack_z, d.jack_seat
    front = seat - d.jack_collar_length - d.jack_clearance
    back = front - d.jack_fork
    body_rear = seat - d.jack_body_length - d.jack_key_clearance
    key_end = body_rear - d.jack_key_length
    w = d.jack_cradle_width / 2
    r = d.jack_body / 2 + d.jack_clearance
    low = d.jack_terminal_radius + d.jack_terminal_thickness + d.jack_key_clearance
    rise = z + d.jack_fork_rise
    cradle = block(x - w, x + w, key_end, front, d.base_thickness - 0.1, z - low)
    fork = block(x - w, x + w, back, front, z - low - 0.01, rise)
    fork -= rod(x, z, back - 1, front + 1, 2 * r) + block(
        x - r, x + r, back - 1, front + 1, z, rise
    )
    lead = d.jack_lead_in
    chamfer = Polygon(
        (front + 0.01, rise + 0.01), (front - lead, rise + 0.01), (front + 0.01, rise - lead),
        align=None,
    )  # fmt: skip
    fork -= Pos(x, 0, 0) * extrude(Plane.YZ * chamfer, w + 1, both=True)
    cradle += fork
    a = d.jack_terminal_width / 2 + d.jack_key_clearance
    top = z - d.jack_terminal_radius + d.jack_key_rise
    for s in (-1, 1):
        cradle += block(
            x + s * a, x + s * (a + d.jack_key_rib), key_end, body_rear, z - low - 0.01, top
        )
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


def weight_tray_top(d: Dims) -> float:
    return d.base_thickness + d.weight_height + 0.3


def _weight_tray(d: Dims) -> Part:
    x0, x1, y0, y1 = weight_box(d)
    t, c = d.weight_tray_wall, 0.3
    z0, z1 = d.base_thickness - 0.1, weight_tray_top(d)
    tray = block(x0 - c - t, x1 + c + t, y0 - c - t, y1 + c + t, z0, z1) - block(
        x0 - c, x1 + c, y0 - c, y1 + c, z0 + 0.1, z1 + 1
    )
    return tray


# ------------------------------------------------------------------------------------ reels


def reel_teeth(diameter: float) -> list[tuple[float, float]]:
    """A toothed hub, like a cassette reel's, as an outline round (0, 0)."""
    teeth = []
    for i in range(12):
        radius = diameter * (0.16 if i % 2 else 0.25)
        teeth.append((radius * cos(i * pi / 6), radius * sin(i * pi / 6)))
    return teeth
