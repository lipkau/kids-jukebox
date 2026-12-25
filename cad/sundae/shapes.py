"""Primitive solids placed in assembly coordinates, shared by every part module."""

from build123d import Axis, Circle, Pos, RectangleRounded, extrude


def pad(x, y, z, width, depth, radius, height):
    return Pos(x, y, z) * extrude(RectangleRounded(width, depth, radius), height)


def pin(x, y, z, diameter, height):
    return Pos(x, y, z) * extrude(Circle(diameter / 2), height)


def level(part, z):
    return part.edges().filter_by_position(Axis.Z, z - 0.001, z + 0.001)
