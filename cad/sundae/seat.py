"""One captive plunger over a normally open MX switch in the shoe recess.

The switch is clamped between the tray socket shelf below and a screwed-on
frame above (two M3x8 countersunk screws into heat-set inserts in the socket
bosses), replacing the drop-in plate and rails of ADR 0035.
"""

from build123d import Cone, Pos, Rectangle, extrude

from .shapes import pad, pin
from .transport import mx_switch

SCREW_X = 15.5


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


def frame(d):
    """Screw-on clamp frame over the switch.

    The switch flange is trapped between the socket shelf below (z = plate_z)
    and this frame above; two countersunk M3 screws pull the frame onto the
    socket bosses, so the switch cannot rattle or pop out.
    """
    x, y = 0, d.contact_y
    z = plate_z(d) + 1.0
    a = pad(x, y, z, 41, 19, 1.5, 1.6)
    a -= Pos(x, y, z - 1) * extrude(Rectangle(d.mx_square, d.mx_square), 4)
    for sx in (-1, 1):
        a -= pin(x + sx * SCREW_X, y, z - 1, d.screw_clearance, 4)
        a -= Pos(x + sx * SCREW_X, y, z + 1.6 - 1.25) * Cone(1.75, 3.0, 1.25)
    return a


def socket(d):
    """Tray socket: a shelf seats the switch flange and two bosses carry
    heat-set inserts for the frame screws. Underside open for solder and leads.
    """
    x, y = 0, d.contact_y
    h = plate_z(d) - d.floor
    a = pad(x, y, d.floor, 41, 19, 1.5, h)
    a -= Pos(x, y, d.floor - 1) * extrude(Rectangle(d.mx_square, d.mx_square), h + 2)
    for sx in (-1, 1):
        a += pin(x + sx * SCREW_X, y, d.floor, 8, h + 1.0)
        a -= pin(x + sx * SCREW_X, y, plate_z(d) + 1.0 - 5.8, d.pilot, 5.9)
    return a


def guide(d):
    x, y = 0, d.contact_y
    # Clears the screwed frame (top at plate_z + 2.6); limits outward button travel.
    z = plate_z(d) + 2.8
    under = d.trench_z - d.liner_floor
    return [pad(x + s * 10.4, y, z, 3.6, 13, 0.4, under - z) for s in (-1, 1)]


def switch(d, lift=0):
    x, y = 0, d.contact_y
    return mx_switch(d, x, y, plate_z(d), d.seat_stroke - lift)
