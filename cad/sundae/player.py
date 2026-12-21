"""Case, drop pocket and keys. Shapes stay in assembly coordinates."""

from build123d import (
    Axis,
    Box,
    Circle,
    Plane,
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


def cap_profile(d, x, offset, z, height):
    width = d.skip_w if x else d.play_w
    return pad(x, d.key_y, z, width + 2 * offset, d.key_d + 2 * offset, d.key_r + offset, height)


def cover(d: Deck):
    part = _shell(d, True)
    underside = d.height - d.skin
    part -= Pos(0, 0, underside - 1) * extrude(mouth(d, d.border + d.liner_gap), d.skin + 2)
    for x in d.keys.values():
        part -= cap_profile(d, x, d.key_clearance, underside - 1, d.skin + 2)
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


def _register(d, length, side):
    width = 3.2
    inside = d.seam_clearance + width
    # Overlap the wall by 1 mm. Its outside edge stays clear of the seam round.
    backing = pad(side * (1 - inside) / 2, 0, d.floor, inside + 1, length, 0.8, d.split - d.floor)
    tab = pad(-side * (d.seam_clearance + width / 2), 0, d.split, width, length, 0.8, d.rim)
    return backing + chamfer(level(tab, d.split + d.rim), 0.6)


def tray(d: Deck):
    from .hardware import esp_support, jack_support, reader_support
    from .transport import connector_cradle, plinth

    part = jack_support(d, _shell(d, False)) + esp_support(d)
    for post in reader_support(d):
        part += post
    # The ledge is continuous with the wall below the seam. Only the short
    # locating tongue above it needs clearance to slide inside the cover.
    for sign in (-1, 1):
        part += Pos(sign * (d.width / 2 - d.wall), 0) * _register(d, 35, sign)
        for side in (-1, 1):
            part += (
                Pos(sign * 53, side * (d.depth / 2 - d.wall))
                * Rot(0, 0, 90)
                * _register(d, 23, side)
            )
    # Two open U-shaped piers support the cassette across the ends. The space in the
    # middle is clear for an antenna and wires, with no fasteners near the sticker.
    h = d.seat - d.liner_floor - d.floor
    for side in (-1, 1):
        part += pad(side * d.pier_x, d.tape_y, d.floor, d.rib, 52, 1, h)
    for tip, y, _ in d.pier_ends:
        centre = tip + (d.pier_arm / 2 if tip > 0 else -d.pier_arm / 2)
        part += pad(centre, y, d.floor, d.pier_arm, d.rib, 1, h)

    for x in d.keys.values():
        part += plinth(d, x)
        part += connector_cradle(d, x)
    return part.cut(*_sole_pockets(d))


def _dovetail_profile(d, clearance=0):
    # Keep the 0.8 mm lip and the full 1.6 mm undercut. At 0.2 mm layers
    # the TPU flank now steps out 0.16 mm per layer instead of 0.20 mm.
    neck = 2.4 + clearance
    z = d.rail_height + clearance
    head = neck + (z - 0.8) * 1.6 / (d.rail_height - 0.8)
    return Plane.XZ * Polygon(
        (-neck, -clearance),
        (neck, -clearance),
        (neck, 0.8),
        (head, z),
        (-head, z),
        (-neck, 0.8),
        align=None,
    )


def _sole_pockets(d):
    gap = d.rail_clearance
    slot = _dovetail_profile(d, gap)
    # Lower the entire sole into the wide ends, then slide it towards the jack.
    opening = Pos(0, -d.sole_slide, d.rail_height / 2) * Box(
        slot.bounding_box().size.X, d.rail_length + 2 * gap, d.rail_height + 2 * gap
    )
    # Extend the undercut through the short gap between window and seat.
    half = d.rail_length / 2 + gap
    channel = Pos(0, half) * extrude(slot, d.sole_slide + 2 * half, dir=(0, -1, 0))
    groove = opening + channel
    for x, y in d.sole_rails:
        yield Pos(x, y) * groove
    for side in (-1, 1):
        yield pad(
            side * d.lock_x,
            d.lock_y,
            -1,
            18 + 2 * gap,
            5 + 2 * gap,
            1 + gap,
            d.lock_height + gap + 1,
        )


def sole(d: Deck):
    i = d.sole_inset
    part = pad(0, 0, -d.sole, d.width - 2 * i, d.depth - 2 * i, d.corner - i, d.sole)
    part = fillet(level(part, -d.sole), 0.7)
    rail = extrude(_dovetail_profile(d), d.rail_length / 2, both=True)
    for x, y in d.sole_rails:
        part += Pos(x, y) * rail
    # These broad catches are integral with the flexible front edge. A pair
    # of flat shims releases them without exposing plugs or separate feet.
    for side in (-1, 1):
        lock = pad(side * d.lock_x, d.lock_y, 0, 18, 5, 1, d.lock_height)
        part += chamfer(level(lock, d.lock_height), 0.4)
    return part


def key_layers(d: Deck, x: float):
    z = d.height + d.key_proud + (0 if x else d.play_extra)
    shoulder = d.height - d.skin
    body = cap_profile(d, x, 0, shoulder, z - shoulder)
    body = fillet(level(body, z), d.key_round) + cap_profile(
        d, x, d.key_lip, d.key_bottom, d.key_base
    )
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
    return body, fillet(level(mark, z + d.relief), 0.4)


def key(d: Deck, x: float):
    body, mark = key_layers(d, x)
    return body + mark
