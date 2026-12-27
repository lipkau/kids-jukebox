"""Normally open MX contacts under the shoe and the two rear corners."""

from build123d import Box, Pos, Rectangle, extrude

from .shapes import pad, pin
from .transport import mx_switch


def plate_z(d, surface):
    return surface - d.liner_floor - d.button_flange - d.mx_rest


def button(d, x, y, surface, stroke):
    ceiling = surface - d.liner_floor
    gap = d.trench_gap if surface < d.seat else 0
    return pin(x, y, ceiling - stroke - d.button_flange, d.button_d + 5, d.button_flange) + pin(
        x, y, ceiling - stroke, d.button_d, d.liner_floor + stroke + gap
    )


def plate(d, x, y, surface, stroke):
    z = plate_z(d, surface)
    return pad(x, y, z - d.plate, 20, 16.6, 0.6, d.plate) - Pos(x, y, z - 2) * extrude(
        Rectangle(d.mx_square, d.mx_square), 3
    )


def support(d, x, y, surface, stroke):
    # The plate drops into two open rails. Leave the underside open for solder and leads.
    z = plate_z(d, surface) - d.plate
    rails = []
    for side in (-1, 1):
        cx = x + side * 9.5
        rail = pad(cx, y, d.floor, 3.8, 20.6, 0.5, z + d.plate - d.floor)
        rail -= Pos(x, y, z + 1) * Box(20.6, 17.2, 2)
        rails.append(rail)
    return rails


def guide(d, x, y, surface, stroke):
    # The inverted well floor traps each switch plate and limits outward button travel.
    z = plate_z(d, surface) + 0.2
    under = surface - d.liner_floor
    return [pad(x + s * 9, y, z, 1.8, 13, 0.4, under - z) for s in (-1, 1)]


def switch(d, x, y, surface, stroke):
    return mx_switch(d, x, y, plate_z(d, surface), stroke)
