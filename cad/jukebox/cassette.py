"""The picture cassette: a shell and a back that snaps into it for good, with the tag between.

The shell prints face down, so its face is flat and its details are recessed. Print its first
layers in a light colour and the reels, the tape window and the shoe show in the shell's colour.
The back prints flat with its hooks up. Push it into the shell's rebate until the hooks click: each
barb drops into a groove inside a wall, with a square face that nothing outside can reach. The tag
lies in a ring on the back's inside, and a tube from the face stops it lifting out. No glue.
"""

from build123d import (
    Axis,
    Circle,
    Part,
    Plane,
    Polygon,
    Pos,
    RectangleRounded,
    Rot,
    extrude,
    fillet,
)

from .dims import Dims
from .parts import block, face_slab, reel_teeth, rod, rounded_polygon


def _frame(d: Dims) -> tuple[float, float, float, float, float]:
    """X centre, front, back of the body, back of the lip, bottom."""
    y0 = d.cassette_front_y
    y1 = d.cassette_back_y
    return d.cassette_x, y0, y1, y1 + d.lip_back, d.cassette_bottom_z


def _lip_z(d: Dims) -> float:
    return d.cassette_bottom_z + d.cassette_body_height


def _cavity(d: Dims, grow: float = 0.0) -> RectangleRounded:
    s = d.cassette_skin - grow
    return RectangleRounded(
        d.cassette_width - 2 * s, d.cassette_body_height - 2 * s, d.cassette_radius - s
    )


def _body_z(d: Dims) -> float:
    return d.cassette_bottom_z + d.cassette_body_height / 2


def _outline(d: Dims) -> Part:
    x, y0, y1, y2, z = _frame(d)
    lip = _lip_z(d)
    top = z + d.cassette_height
    side = rounded_polygon(
        [(y0, z - 1), (y1, z - 1), (y1, lip), (y2, lip), (y2, top + 1), (y0, top + 1)],
        [0, 0, 2.0, 0, 0, 0],
    )
    profile = extrude(Plane.YZ * side, d.width, both=True)
    front = face_slab(
        RectangleRounded(d.cassette_width, d.cassette_height, d.cassette_radius),
        x,
        z + d.cassette_height / 2,
        y0,
        y2,
    )
    solid = profile & front
    solid = fillet(
        solid.edges().filter_by_position(Axis.Y, y0 - 0.01, y0 + 0.01), d.cassette_edge_radius
    )
    return fillet(solid.edges().filter_by_position(Axis.Y, y2 - 0.01, y2 + 0.01), 1.5)


# ------------------------------------------------------------------------------------ hooks


def _hook_sites(d: Dims) -> list[tuple[float, float, float]]:
    """Where each hook sits: a point on the cavity's wall (x, z) and the angle that turns a hook
    made for the bottom wall to face that wall."""
    x, z = d.cassette_x, _body_z(d)
    half_w = d.cassette_width / 2 - d.cassette_skin
    half_h = d.cassette_body_height / 2 - d.cassette_skin
    return [
        (x - 25, z - half_h, 0),
        (x + 25, z - half_h, 0),
        (x - 25, z + half_h, 180),
        (x + 25, z + half_h, 180),
        (x - half_w, z, 90),
        (x + half_w, z, -90),
    ]


def _hook_tip_y(d: Dims) -> float:
    return d.tag_y - d.hook_length


def _place(shape: Part, x: float, z: float, angle: float) -> Part:
    return Pos(x, 0, z) * Rot(0, angle, 0) * shape


def _pad(d: Dims) -> Part:
    """A thickening of the wall the hook's groove is cut into, made for the bottom wall at Z = 0."""
    w = d.hook_width / 2 + 1.0
    y0 = d.cassette_front_y + d.cassette_skin - 0.01
    return block(-w, w, y0, d.tag_y - 0.2, -0.5, d.hook_pad)


def _groove(d: Dims) -> Part:
    w = d.hook_width / 2 + d.groove_clearance
    tip = _hook_tip_y(d)
    catch = tip + d.barb_ramp + d.barb_land
    g = d.groove_clearance
    depth = d.hook_barb - d.hook_gap + g
    return block(-w, w, tip - g, catch + g, d.hook_pad - depth, d.hook_pad + 0.01)


def _hook(d: Dims) -> Part:
    w = d.hook_width / 2
    tip = _hook_tip_y(d)
    face = d.hook_pad + d.hook_gap
    arm = block(-w, w, tip, d.tag_y + 0.01, face, face + d.hook_thickness)
    land = tip + d.barb_ramp
    catch = land + d.barb_land
    barb = Polygon(
        (tip, face),
        (land, face - d.hook_barb),
        (catch, face - d.hook_barb),
        (catch, face + 0.01),
        align=None,
    )
    return arm + extrude(Plane.YZ * barb, w, both=True)


# ------------------------------------------------------------------------------------ parts


def _shell_shape(d: Dims) -> Part:
    x, y0, y1, _, z = _frame(d)
    zc = _body_z(d)
    part = _outline(d)
    part -= face_slab(_cavity(d), x, zc, y0 + d.cassette_skin, y1 + 1)
    part -= face_slab(
        _cavity(d, d.cassette_skin - d.back_rim), x, zc, y1 - d.back_thickness, y1 + 1
    )
    for hx, hz, angle in _hook_sites(d):
        part += _place(_pad(d), hx, hz, angle)
        part -= _place(_groove(d), hx, hz, angle)
    # The tube that keeps the tag in its ring.
    stop = d.tag_y - d.tag_thickness - d.tag_clearance
    root = y0 + d.cassette_skin - 0.01
    part += rod(x, d.tag_z, root, stop, d.presser_diameter) - rod(
        x, d.tag_z, root + 0.5, stop + 1, d.presser_diameter - 3.0
    )
    return part - _face_details(d)


def _face_details(d: Dims) -> Part:
    x, y0, _, _, z = _frame(d)
    y1 = y0 + d.relief
    cuts = face_slab(
        RectangleRounded(d.label_width, d.label_height, 2.0),
        x,
        z + d.label_bottom + d.label_height / 2,
        y0 - 1,
        y1,
    )
    reel_z = z + d.reel_z
    for cx in (x - d.reel_offset, x + d.reel_offset):
        ring = Circle(d.reel_diameter / 2) - Circle(d.reel_diameter * 0.33)
        cuts += face_slab(ring, cx, reel_z, y0 - 1, y1)
        cuts += face_slab(Polygon(*reel_teeth(d.reel_diameter)), cx, reel_z, y0 - 1, y1)
    window = RectangleRounded(d.tape_window, d.reel_diameter / 2, 1.0)
    cuts += face_slab(window, x, reel_z, y0 - 1, y1)
    w, h = d.shoe_width / 2, d.shoe_height
    shoe = Polygon((-w, d.shoe_bottom), (w, d.shoe_bottom), (w - h, h), (-w + h, h), align=None)
    cuts += face_slab(shoe, x, z, y0 - 1, y1)
    for sx in (-1, 1):
        for sz in (5.0, d.cassette_body_height - 6.0):
            cuts += face_slab(Circle(1.8), x + sx * 44, z + sz, y0 - 1, y1)
    # A line where the lip begins.
    cuts += face_slab(RectangleRounded(d.cassette_width - 8, 1.2, 0.5), x, _lip_z(d), y0 - 1, y1)
    return cuts


def _face_layer(d: Dims) -> Part:
    _, y0, _, _, _ = _frame(d)
    return block(-500, 500, y0 - 1, y0 + d.relief, -500, 500)


def cassette(d: Dims) -> Part:
    """The shell, without its face's first layers."""
    return _shell_shape(d) - _face_layer(d)


def cassette_face(d: Dims) -> Part:
    """The shell's first layers, printed in a light colour."""
    return _shell_shape(d) & _face_layer(d)


def cassette_back(d: Dims) -> Part:
    x, _, y1, _, _ = _frame(d)
    zc = _body_z(d)
    outline = _cavity(d, d.cassette_skin - d.back_rim - d.back_clearance)
    part = face_slab(outline, x, zc, d.tag_y, y1)
    for hx, hz, angle in _hook_sites(d):
        part += _place(_hook(d), hx, hz, angle)
    inner = d.tag_diameter + 2 * d.tag_clearance
    ring = rod(x, d.tag_z, d.tag_y - d.tag_ring_height, d.tag_y + 0.01, inner + 2 * d.tag_ring_wall)
    return part + ring - rod(x, d.tag_z, d.tag_y - d.tag_ring_height - 1, d.tag_y, inner)
