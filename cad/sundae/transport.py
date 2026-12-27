"""The switch plates and the clamped stop masks can be serviced one key at a time."""

from build123d import Box, Pos, Rectangle, extrude

from .dims import Deck
from .shapes import pad, pin


def positions(d, x):
    return [(x + sx * d.switch_x(x), d.key_y + sy * d.mx_y) for sx in (-1, 1) for sy in (-1, 1)]


def screws(d, x):
    return [(x, d.key_y + s * d.screw_y) for s in (-1, 1)]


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
        # The pre-wired plate must lift out with both branches of its harness.
        a -= pad(cx, d.key_y + 18, z - 1, 10, 9, 1, h + 2)
    for sx, sy in screws(d, x):
        a -= pin(sx, sy, d.plate_z - 14, d.pilot, 15)
    return a


def _connector_centre(d, x):
    # Stagger the right cradle away from the ESP32's forward mounting post.
    return (x - 13 if x > 0 else x, d.key_y + 29)


def connector_cradle(d, x):
    cx, cy = _connector_centre(d, x)
    # Thread a 2.5 mm cable tie under the bridge before laying in the connector.
    cradle = pad(cx, cy, d.floor, 22, 8, 1, 4)
    cradle -= Pos(cx, cy, d.floor + 0.6) * Box(3.6, 10, 3.2)
    return cradle


def connector(d, x):
    """Clearance envelope for a mated JST RCY pair, with room for the housing ribs."""
    cx, cy = _connector_centre(d, x)
    return Pos(cx, cy, d.floor + 4 + 2.5) * Box(24, 7, 5)


def plate_outline(d, x):
    from build123d import Circle, RectangleRounded

    profile = Pos(x, d.key_y) * RectangleRounded(d.module_w(x), d.module_depth, d.module_r)
    for sx, sy in positions(d, x):
        profile -= Pos(sx, sy) * Rectangle(d.mx_square, d.mx_square)
    for sx, sy in screws(d, x):
        profile -= Pos(sx, sy) * Circle(d.screw_clearance / 2)
    return profile


def plate(d: Deck, x):
    return Pos(0, 0, d.plate_z - d.plate) * extrude(plate_outline(d, x), d.plate)


def stop(d: Deck, x):
    z = d.plate_z
    h = d.key_bottom - d.travel - z
    # Inset first contact by one layer. A tilted cap can move a little farther at
    # its outer edge before the full perimeter catches it.
    a = pad(x, d.key_y, z, d.module_w(x), d.module_depth, d.module_r, h - d.stop_step)
    a += pad(x, d.key_y, z + h - d.stop_step, d.module_w(x) - 7, 35, 10, d.stop_step)
    for sx, sy in positions(d, x):
        a -= pad(sx, sy, z - 1, 16.4, 16.4, 0.6, 2.4)
        a -= pad(sx, sy, z, 14.8, 14.8, 0.4, h + 1)
    for sx, sy in screws(d, x):
        a -= pin(sx, sy, z - 1, d.screw_clearance, h + 2)
        a -= pin(sx, sy, z + h - 3, d.head, 4)
    return a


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
