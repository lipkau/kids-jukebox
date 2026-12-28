"""One key deck holds all twelve switches and stops the caps. It lifts out as a unit."""

from build123d import Box, Circle, Cylinder, Plane, Pos, Rectangle, extrude, loft

from .dims import Deck
from .shapes import pad, pin


def positions(d, x):
    return [(x + sx * d.switch_x(x), d.key_y + sy * d.mx_y) for sx in (-1, 1) for sy in (-1, 1)]


def screws(d):
    return [(x, d.key_y + s * d.screw_y) for x in d.keys.values() if x for s in (-1, 1)]


def plinth(d: Deck, x):
    z = d.floor
    h = d.plate_z - d.plate - z
    w = d.module_w(x)
    a = pad(x, d.key_y, z, w, d.module_depth, d.module_r, h)
    # Solder and heat shrink enter from the open underside of the module.
    # Route each pair out the back of the plinth.
    for sign in (-1, 1):
        cx = x + sign * d.switch_x(x)
        a -= pad(cx, d.key_y, z - 1, 17, 36.8, 1, h + 2)
        # The pre-wired deck must lift out with every branch of its harness.
        a -= pad(cx, d.key_y + 18, z - 1, 10, 9, 1, h + 2)
    if x:
        for sx, sy in screws(d):
            a -= pin(sx, sy, d.plate_z - 14, d.pilot, 15)
    return a


def connectors(d):
    """Two two-pole pairs carry the three signals and their shared ground."""
    return [(x, d.key_y + 29) for x in (-d.key_step, 0)]


def connector_cradle(d, cx, cy):
    # Thread a 2.5 mm cable tie under the bridge before laying in the connector.
    cradle = pad(cx, cy, d.floor, 22, 8, 1, 4)
    cradle -= Pos(cx, cy, d.floor + 0.6) * Box(3.6, 10, 3.2)
    return cradle


def connector(d, cx, cy):
    """Clearance envelope for a mated JST RCY pair, with room for the housing ribs."""
    return Pos(cx, cy, d.floor + 4 + 2.5) * Box(24, 7, 5)


def _wire_path(d):
    """Slot and channel for the leads of the optional Play light, clear of the switches."""
    y, z = d.key_y, d.plate_z - d.plate
    # Round ends (stadium section): the lead bundle bends into the slot
    # around smooth corners instead of square hole edges. RectangleRounded
    # rejects r = half the width, so the stadium is band plus two cylinders.
    r = d.wire_slot / 2
    h = d.key_bottom - (z - 1)
    zc = z - 1 + h / 2
    inlet = Pos(d.wire_x, y, zc) * Box(d.wire_slot, d.wire_width - 2 * r, h)
    for sy in (-1, 1):
        inlet += Pos(d.wire_x, y + sy * (d.wire_width / 2 - r), zc) * Cylinder(r, h)
    # Bell-mouth at the deck top: the opening flares from r=0 one radius below
    # the surface to full radius at it, so the leads bend around a trumpet
    # instead of a 90 deg edge. Seven 0.2 mm layers of 1.4 mm radius.
    top = d.key_bottom - d.travel

    def stadium(grow, zz):
        rr = r + grow
        sk = Rectangle(d.wire_slot + 2 * grow, d.wire_width - d.wire_slot)
        for sy in (-1, 1):
            sk += Pos(0, sy * (d.wire_width / 2 - r)) * Circle(rr)
        return Plane.XY.offset(zz) * Pos(d.wire_x, y) * sk

    inlet += loft([stadium(0, top - r), stadium(r, top), stadium(r + 1, top + 1)], ruled=True)
    # Run between the switch rows to the gap between the Play and Next plinths. The
    # sloping roof makes the slicer bridge across the channel, not along it.
    length = d.module_w(0) / 2 + 6
    slot = Pos(length / 2, y, z + (d.wire_height - 1) / 2) * Box(
        length, d.wire_width, d.wire_height + 1
    )
    roof = z + d.wire_height
    vault = loft(
        [
            Pos(length / 2, y, roof) * Rectangle(length, d.wire_width),
            Pos(length / 2, y, roof + 1.2) * Rectangle(length, 0.6),
        ],
        ruled=True,
    )
    return inlet, slot, vault


def deck(d: Deck):
    """Switch plate and travel stop for all three keys, printed flat with open pockets."""
    z = d.plate_z - d.plate
    top = d.key_bottom - d.travel
    width = 2 * d.key_step + d.module_w(d.key_step)
    a = pad(0, d.key_y, z, width, d.module_depth, d.module_r, top - d.stop_step - z)
    for x in d.keys.values():
        # Inset first contact by one layer. A tilted cap can move a little farther at
        # its outer edge before the full perimeter catches it.
        a += pad(x, d.key_y, top - d.stop_step, d.module_w(x) - 7, 35, 10, d.stop_step)
        for sx, sy in positions(d, x):
            a -= Pos(sx, sy, z - 1) * extrude(Rectangle(d.mx_square, d.mx_square), 3)
            a -= pad(sx, sy, d.plate_z, 16.4, 16.4, 0.6, top)
    for x, y in d.screw_xys:
        # Clear the front shell posts and their webs.
        if abs(x) < d.width / 3 and y < 0:
            a -= pin(x, y, z - 1, d.boss + 1.2, top) + pad(x, y * 1.045, z - 1, 8.2, 9.2, 1, top)
    for x, y in screws(d):
        a -= pin(x, y, z - 1, d.screw_clearance, top)
        a -= pin(x, y, top - 3, d.head, 4)
    return a.cut(*_wire_path(d))


def mx_switch(d, sx, sy, z, stroke):
    """Housing, stem and lead clearance relative to the top of the mounting plate."""
    housing = Pos(sx, sy, z - 2.5) * Box(14, 14, 5)
    housing += pad(sx, sy, z, 15.6, 15.6, 0.6, 1)
    housing += pad(sx, sy, z + 1, 13, 13, 1, d.mx_housing - 1)
    housing += pin(sx, sy, z - 9, 4, 4)
    for dx, dy in ((-3.81, 2.54), (2.54, 5.08)):
        housing += pin(sx + dx, sy + dy, z - 8.3, 1.2, 3.3)
    stem_z = z + d.mx_housing
    height = d.mx_rest - d.mx_housing - stroke
    stem = Pos(sx, sy, stem_z + height / 2) * (Box(4, 1.25, height) + Box(1.25, 4, height))
    return housing + stem


def switches(d: Deck, x):
    for sx, sy in positions(d, x):
        yield mx_switch(d, sx, sy, d.plate_z, d.preload)
