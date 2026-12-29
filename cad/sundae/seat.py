"""One captive plunger over a normally open MX switch in the shoe recess."""

from build123d import Box, Pos, Rectangle, extrude

from .shapes import pad, pin
from .transport import mx_switch


def plate_z(d):
    return d.trench_z - d.liner_floor - d.button_flange - d.mx_rest


def button(d):
    """Plug-on cap over the MX stem, modelled in the seated position.

    The cross socket grips the stem on four faces, so the column cannot cock
    when the shoe presses it; at rest the stem spring holds the cap
    seat_stroke higher. The finger ring lands on the housing top exactly at
    full press, which is the hard stroke stop.
    """
    x, y = 0, d.contact_y
    top = d.seat - d.shoe
    bottom = plate_z(d) + d.mx_housing + d.cap_gap
    cap = pin(x, y, bottom, d.button_d + 3, 3.6) + pin(
        x, y, bottom + 3.6, d.button_d + 4, top - bottom - 3.6
    )
    c = d.socket_clear
    socket = Pos(x, y, bottom - 0.1) * extrude(
        Rectangle(4 + 2 * c, 1.25 + 2 * c) + Rectangle(1.25 + 2 * c, 4 + 2 * c),
        d.socket_depth + 0.1,
    )
    return cap - socket


def plate(d):
    x, y = 0, d.contact_y
    z = plate_z(d)
    a = pad(x, y, z - d.plate, 20, 16.6, 0.6, d.plate) - Pos(x, y, z - 2) * extrude(
        Rectangle(d.mx_square, d.mx_square), 3
    )
    # A ring wall with 0.1 clearance to the switch flange keeps the switch
    # laterally captive; vertical retention is the flange seat itself.
    for dx in (-1, 1):
        a += pad(x + dx * 8.1, y, z, 0.4, 16.2, 0.1, 2.0)
    for dy in (-1, 1):
        a += pad(x, y + dy * 8.1, z, 16.6, 0.4, 0.1, 2.0)
    return a


def support(d):
    x, y = 0, d.contact_y
    # The plate drops into two open rails. Leave the underside open for solder and leads.
    z = plate_z(d) - d.plate
    rails = []
    for side in (-1, 1):
        cx = x + side * 9.5
        rail = pad(cx, y, d.floor, 3.8, 20.6, 0.5, z + d.plate - d.floor)
        rail -= Pos(x, y, z + 1) * Box(20.6, 17.2, 2)
        rails.append(rail)
    return rails


def guide(d):
    x, y = 0, d.contact_y
    # The inverted well floor traps each switch plate and limits outward button travel.
    z = plate_z(d) + 0.2
    under = d.trench_z - d.liner_floor
    return [pad(x + s * 10.4, y, z, 3.6, 13, 0.4, under - z) for s in (-1, 1)]


def switch(d, lift=0):
    x, y = 0, d.contact_y
    return mx_switch(d, x, y, plate_z(d), d.seat_stroke - lift)
