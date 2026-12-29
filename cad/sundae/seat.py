"""One captive plunger over a normally open MX switch in the shoe recess.

The switch is clamped between the tray socket shelf below and a screwed-on
frame above (two M3x8 countersunk screws into heat-set inserts in the socket
bosses), replacing the drop-in plate and rails of ADR 0035.
"""

from build123d import Align, Box, Cone, Pos, Rectangle, Rot, extrude

from .shapes import pad, pin
from .transport import mx_switch

SCREW_X = 15.5


def plate_z(d):
    return d.trench_z - d.liner_floor - d.button_flange - d.mx_rest - d.seat_drop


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
    # Snap collar in the gap above the cap: OD 12.4 exceeds the 12.0 floor
    # window by 0.2 per side, slitted into four fingers so it compresses on
    # insertion and then sits under the slab (toddler safety: the button
    # cannot be pulled back out through the window).
    collar_z = d.trench_z - d.liner_floor - 1.4  # top flush with slab underside
    collar = pin(x, y, collar_z, 12.4, 1.4) - pin(x, y, collar_z, 10.0, 1.4)
    for rot in (0, 90):
        collar -= Pos(x, y, collar_z) * Rot(0, 0, rot) * Box(1.4, 16, 1.4)
    cap += collar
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
        a -= Pos(x + sx * SCREW_X, y, z + 1.6 - 1.25) * Cone(
            1.75, 3.0, 1.25, align=(Align.CENTER, Align.CENTER, Align.MIN)
        )
    return a


# Soldered lead pins of the MX switch, relative to the flange seat (plate_z):
# centre 4x4 plus two 1.2-wide pins, hanging below the housing.
LEADS = ((0.0, 0.0, 4.0, 4.0), (-3.81, 2.54, 1.2, 3.3), (2.54, 5.08, 1.2, 3.3))


def lead_pockets(d):
    """Clearance pockets for the switch leads, cut from above into the tray
    floor so the pins never touch it (seat_drop brought them into the slab)."""
    z = plate_z(d)
    return [
        Pos(dx, d.contact_y + dy, z - 9.2 + 2.45) * Box(wx + 0.4, wy + 0.4, 4.9)
        for dx, dy, wx, wy in LEADS
    ]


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
        a -= pin(x + sx * SCREW_X, y, plate_z(d) + 1.0 - 5.0, d.pilot, 5.1)
    # Lead channel: the closed socket bore has no exit for the soldered leads.
    a -= Pos(x, y - 8, 8.0) * Box(6, 12, 4)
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
