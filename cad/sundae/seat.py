"""One captive plunger over a normally open MX switch in the shoe recess."""

from build123d import Box, Pos, Rectangle, extrude

from .shapes import pad, pin
from .transport import mx_switch


def plate_z(d):
    return d.trench_z - d.liner_floor - d.button_flange - d.mx_rest


def button(d):
    x, y = 0, d.contact_y
    ceiling = d.trench_z - d.liner_floor
    stroke = d.seat_stroke
    return pin(x, y, ceiling - stroke - d.button_flange, d.button_d + 5, d.button_flange) + pin(
        x, y, ceiling - stroke, d.button_d, d.liner_floor + stroke + d.trench_gap
    )


def plate(d):
    x, y = 0, d.contact_y
    z = plate_z(d)
    return pad(x, y, z - d.plate, 20, 16.6, 0.6, d.plate) - Pos(x, y, z - 2) * extrude(
        Rectangle(d.mx_square, d.mx_square), 3
    )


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
    return [pad(x + s * 9, y, z, 1.8, 13, 0.4, under - z) for s in (-1, 1)]


def switch(d, lift=0):
    x, y = 0, d.contact_y
    return mx_switch(d, x, y, plate_z(d), d.seat_stroke - lift)
