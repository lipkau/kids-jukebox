"""Face-down shell with a continuous recessed bonding land for the flat back."""

from build123d import (
    Axis,
    Circle,
    Part,
    Plane,
    Polygon,
    RectangleRounded,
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


def _shell_shape(d: Dims) -> Part:
    x, y0, y1, _, z = _frame(d)
    zc = _body_z(d)
    part = _outline(d)
    part -= face_slab(_cavity(d), x, zc, y0 + d.relief + d.back_thickness, y1 + 1)
    part -= face_slab(
        _cavity(d, d.cassette_skin - d.back_rim), x, zc, y1 - d.back_thickness - d.bond_gap, y1 + 1
    )
    # The tube that keeps the tag in its ring.
    stop = d.tag_y - d.tag_thickness - d.tag_clearance
    root = y0 + d.relief + d.back_thickness - 0.01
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
    inner = d.tag_diameter + 2 * d.tag_clearance
    ring = rod(x, d.tag_z, d.tag_y - d.tag_ring_height, d.tag_y + 0.01, inner + 2 * d.tag_ring_wall)
    return part + ring - rod(x, d.tag_z, d.tag_y - d.tag_ring_height - 1, d.tag_y, inner)


def bond(d: Dims) -> Part:
    """Continuous adhesive film between the shoulder and the recessed back."""
    outer = _cavity(d, d.cassette_skin - d.back_rim - d.back_clearance)
    return face_slab(outer - _cavity(d), d.cassette_x, _body_z(d), d.tag_y - d.bond_gap, d.tag_y)
