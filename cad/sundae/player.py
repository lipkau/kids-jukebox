"""Case, drop pocket and keys. Shapes stay in assembly coordinates."""

from build123d import (
    Axis,
    Circle,
    Polygon,
    Pos,
    RectangleRounded,
    Rot,
    SlotOverall,
    chamfer,
    extrude,
    fillet,
    offset,
)

from .dims import Deck


def pad(x, y, z, width, depth, radius, height):
    return Pos(x, y, z) * extrude(RectangleRounded(width, depth, radius), height)


def pin(x, y, z, diameter, height):
    return Pos(x, y, z) * extrude(Circle(diameter / 2), height)


def level(part, z):
    return part.edges().filter_by_position(Axis.Z, z - 0.001, z + 0.001)


def _shell(d, upper):
    start, end = (d.split, d.height) if upper else (0, d.split)
    outer = pad(0, 0, start, d.width, d.depth, d.corner, end - start)
    # A 45-degree transition leaves only the small bed round to overhang.
    face = end if upper else start
    bevel = 4.6 if upper else 3.2
    outer = chamfer(level(outer, face), bevel)
    outer = fillet(level(outer, face), 1.6)
    outer = fillet(level(outer, face + (-bevel if upper else bevel)), 5.0)
    outer = fillet(level(outer, d.split), 0.7)
    a, b = (start - 1, end - d.skin) if upper else (d.floor, end + 1)
    w = d.wall
    shell = outer - pad(0, 0, a, d.width - 2 * w, d.depth - 2 * w, d.corner - w, b - a)
    for x, y in d.screw_xys:
        z = start if upper else d.floor
        top = end - d.skin if upper else end
        boss = pin(x, y, z, d.boss, top - z)
        # Web all eight pillars to their nearest outside wall.
        if abs(x) > d.width / 3:
            web = pad(x * 1.04, y, z, 8, 7, 1, top - z)
        else:
            web = pad(x, y * 1.045, z, 7, 8, 1, top - z)
        shell += boss + web
        if upper:
            shell -= pin(x, y, start - 1, d.pilot, d.pilot_depth + 1)
        else:
            shell -= pin(x, y, -1, d.head, d.head_depth + 1)
            shell -= pin(x, y, -1, d.screw_clearance, d.split + 2)
    return shell


def mouth(d, expansion=0):
    """Expand the whole outline, including the two finger bays, by the same amount."""
    half = d.tape_d / 2 + d.gap
    shape = RectangleRounded(d.tape_w + 2 * d.gap, 2 * half, d.tape_r + d.gap)
    radius = ((d.scoop_width / 2) ** 2 + d.scoop**2) / (2 * d.scoop)
    for side in (-1, 1):
        shape += Pos(0, side * (half + d.scoop - radius)) * Circle(radius)
    corners = [
        v
        for v in shape.vertices()
        if abs(abs(v.X) - d.scoop_width / 2) < 0.001 and abs(abs(v.Y) - half) < 0.001
    ]
    profile = fillet(corners, d.scoop_blend)
    if expansion:
        profile = offset(profile, expansion)
    return Pos(0, d.tape_y) * profile


def _cap(d, x, offset, z, height):
    width = d.skip_w if x else d.play_w
    return pad(x, d.key_y, z, width + 2 * offset, d.key_d + 2 * offset, d.key_r + offset, height)


def cover(d: Deck):
    part = _shell(d, True)
    underside = d.height - d.skin
    part -= Pos(0, 0, underside - 1) * extrude(mouth(d, d.border + d.liner_gap), d.skin + 2)
    for x in d.keys.values():
        part -= _cap(d, x, d.key_clearance, underside - 1, d.skin + 2)
    holes = [e for e in level(part, d.height) if abs(e.center().X) < 82 and abs(e.center().Y) < 78]
    part = fillet(holes, 1)
    cutters = []
    for i, length in enumerate(d.flute_lengths):
        y = d.tape_y + (i - (len(d.flute_lengths) - 1) / 2) * d.flute_pitch
        for sign in (-1, 1):
            flute = SlotOverall(length, d.flute_width)
            cutters.append(
                Pos(sign * d.flute_x, y, d.height - d.flute_depth)
                * extrude(flute, d.flute_depth + 1)
            )
    part = part.cut(*cutters)
    edges = [
        e
        for e in level(part, d.height)
        if abs(abs(e.center().X) - d.flute_x) < 0.1 and abs(e.center().Y - d.tape_y) < 32
    ]
    return fillet(edges, 0.6)


def tray(d: Deck):
    from .hardware import esp_support, jack_support, reader_support
    from .transport import plinth

    part = jack_support(d, _shell(d, False)) + esp_support(d)
    for post in reader_support(d):
        part += post
    # Registration tabs stay clear of all the pillars and the socket.
    for sign in (-1, 1):
        x = sign * (d.width / 2 - d.wall - d.seam_clearance - 1)
        tab = pad(x, 0, d.floor, 2, 35, 0.8, d.split + d.rim - d.floor)
        part += chamfer(level(tab, d.split + d.rim), 0.6)
        for side in (-1, 1):
            y = side * (d.depth / 2 - d.wall - d.seam_clearance - 1)
            tab = pad(sign * 53, y, d.floor, 23, 2, 0.8, d.split + d.rim - d.floor)
            part += chamfer(level(tab, d.split + d.rim), 0.6)
    # Two open U-shaped piers support the cassette across the ends. The space in the
    # middle is clear for an antenna and wires, with no fasteners near the sticker.
    h = d.seat - d.liner_floor - d.floor
    for side in (-1, 1):
        x = side * (d.tape_w / 2 + d.gap + 1.6)
        part += pad(x, d.tape_y, d.floor, d.rib, 52, 1, h)
        for end in (-1, 1):
            part += pad(
                x - side * 14, d.tape_y + (25 if end > 0 else -13), d.floor, 30, d.rib, 1, h
            )

    for x in d.keys.values():
        part += plinth(d, x)
    return part


def sole(d: Deck):
    i = d.sole_inset
    part = pad(0, 0, -d.sole, d.width - 2 * i, d.depth - 2 * i, d.corner - i, d.sole)
    return fillet(level(part, -d.sole), 0.7)


def key(d: Deck, x: float):
    z = d.height + d.key_proud + (0 if x else d.play_extra)
    shoulder = d.height - d.skin
    body = _cap(d, x, 0, shoulder, z - shoulder)
    body = fillet(level(body, z), d.key_round) + _cap(d, x, d.key_lip, d.key_bottom, d.key_base)
    triangle = Polygon((-5.6, -7.8), (6.4, 0), (-5.6, 7.8), align=None)
    triangle = fillet(triangle.vertices(), 1.25)
    bar = RectangleRounded(3.6, 14.4, 1.3)
    if x:
        icon = Pos(-2.2, 0) * triangle + Pos(6, 0) * bar
        if x < 0:
            icon = Rot(0, 0, 180) * icon
    else:
        icon = Pos(-5.4, 0) * triangle + Pos(3.5, 0) * bar + Pos(10, 0) * bar
    mark = Pos(x, d.key_y, z) * extrude(icon, d.relief)
    return body + fillet(level(mark, z + d.relief), 0.4)
