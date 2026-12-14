"""The picture cassette: one print, face down, with the tag sealed inside (ADR 0012).

The face's details are recessed, so print its first layers in a light colour and the reels, the
tape window and the shoe show in the body's colour. A closed pocket near the back holds the tag:
the printer pauses when the pocket's walls are done, the tag goes in, and the next layers bridge
over it. Nothing can open, so nothing needs glue.
"""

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


def tag_pocket(d: Dims) -> Part:
    """The closed hollow the tag lies in, as wide as the tag and its clearance."""
    floor, roof = d.tag_pocket_y
    return rod(d.cassette_x, d.tag_z, floor, roof, d.tag_diameter + 2 * d.tag_clearance)


def _shape(d: Dims) -> Part:
    return _outline(d) - tag_pocket(d) - _face_details(d)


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
    """The body, without its face's first layers."""
    return _shape(d) - _face_layer(d)


def cassette_face(d: Dims) -> Part:
    """The face's first layers, printed in a light colour."""
    return _shape(d) & _face_layer(d)
