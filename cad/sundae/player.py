"""Case, drop pocket and keys. Shapes stay in assembly coordinates."""

from build123d import (
    Box,
    Circle,
    Cylinder,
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

from . import seat
from .dims import Deck
from .hardware import esp_ribs, esp_support, reader_support
from .shapes import level, pad, pin
from .transport import connector_cradle, connectors, plinth


def _shell(d, upper):
    start, end = (d.split, d.height) if upper else (0, d.split)
    outer = pad(0, 0, start, d.width, d.depth, d.corner, end - start)
    # A 45-degree transition leaves only the small bed round to overhang.
    face = end if upper else start
    bevel = 4.6 if upper else 3.2
    outer = chamfer(level(outer, face), bevel)
    outer = fillet(level(outer, face), 1.6)
    outer = fillet(level(outer, face + (-bevel if upper else bevel)), 5.0)
    # Seam edges stay square: tray top and cover skirt sit flat on each other.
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
            shell -= pin(x, y, -1, d.shell_head, d.head_depth + 1)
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
    part = _shell(d, True) - usb_nose(d, top=d.split)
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
    part = fillet(edges, 0.6)
    for rib in esp_ribs(d):
        part += rib
    part += cover_ribs(d)
    return part


def _register(d, length, side):
    width = 3.2
    # The backing below the seam starts at the tab's inner face - the six
    # noses read as one column from floor to rim - and runs into the wall so
    # the two stay fused.
    backing_w = width + d.wall - 0.18
    backing = pad(
        -side * (d.seam_clearance + width / 2) + side * 0.18 + side * (backing_w - width) / 2,
        0,
        d.floor,
        backing_w,
        length,
        0.8,
        d.split - d.floor,
    )
    # 0.18 outward: the tab outer face sits 0.1 mm clear of the cover skirt
    # inner face (was 0.28, too wobbly to guide the cover).
    tab = pad(
        -side * (d.seam_clearance + width / 2) + side * 0.18,
        0,
        d.split,
        width,
        length,
        0.8,
        d.rim,
    )
    return backing + chamfer(level(tab, d.split + d.rim), 0.6)


def _cassette_stops(d):
    # Only the tip fits through the floor. The wide body below keeps the post captive.
    shoulder = d.seat - d.liner_floor - 0.4
    top = d.seat + d.stop_h
    for side in (-1, 1):
        x, y = side * d.stop_x, d.tape_y + d.stop_y
        tip = pad(x, y, d.floor, d.stop_w, d.stop_d, 1.2, top - d.floor)
        yield chamfer(level(tip, top), 0.9) + pad(x, y, d.floor, 11, 11, 2, shoulder - d.floor)


def usb_cable_z(d: Deck) -> float:
    """Centre height of the ESP devkit's USB-C socket."""
    return d.esp_z + d.board + 1.5


def usb_channel(d: Deck):
    """Round cable channel through the back wall, centred on the socket axis."""
    y = d.depth / 2 - d.wall / 2
    return Pos(d.usb_x, y, usb_cable_z(d)) * Rot(90, 0, 0) * Cylinder(d.usb_chan_d / 2, d.wall + 4)


def usb_notch(d: Deck):
    """Open-top slot in the back tray wall; the round channel seats the cable."""
    y = d.depth / 2 - d.wall / 2
    seat = usb_cable_z(d)
    return Pos(d.usb_x, y, seat + 10) * Box(d.usb_slot_w, d.wall + 2, 20) + usb_channel(d)


def _rib_profile(inner: float, proud: float, z_lo: float, z_hi: float, wedge_at: str):
    """Rib cross-section in the y-z plane: proud band against the skirt with a
    45-degree wedge at the free end ("lo" or "hi"), so FFF needs no support."""
    if wedge_at == "hi":
        # Free end tapers out on a 45-degree ramp (lower end in print).
        pts = [
            (inner + 0.3, z_lo),
            (inner + 0.3, z_hi),
            (inner, z_hi),
            (inner - proud, z_hi - proud),
            (inner - proud, z_lo),
        ]
    else:
        # Runs straight through: in print the blue stub stands on the red
        # stub below it (same footprint), so it needs no wedge and finishes
        # flush with its red counterpart at the seam.
        pts = [
            (inner + 0.2, z_lo),
            (inner + 0.2, z_hi),
            (inner - proud, z_hi),
            (inner - proud, z_lo),
        ]
    return Polygon(*pts, align=None)


def cover_ribs(d: Deck):
    """Upper buttress stubs on the inner face of the cover's back skirt,
    behind the nose edges, from the seam up to mid-skirt: they tie the skirt
    wall back toward the lid. The free end (lower in print orientation)
    grows out of the skirt wall on a 45-degree wedge; the 0.3 mm band at the
    skirt inner face fuses the stub into the body volume."""
    inner = d.depth / 2 - d.wall
    base = usb_cable_z(d)
    stub_top = base + 13.0
    ribs = None
    for s in (-1, 1):
        x = s * (d.usb_nose_w / 2 - d.usb_rib_w / 2)
        rib = Pos(x, 0, 0) * extrude(
            Plane.YZ * _rib_profile(inner, d.usb_rib_proud, d.split, stub_top, "hi"),
            amount=d.usb_rib_w / 2,
            both=True,
        )
        ribs = rib if ribs is None else ribs + rib
    return ribs


def nose_stubs(d: Deck):
    """Lower buttress stubs in the nose volume (tool 2): behind the nose
    edges, from the nose bottom up to the seam, merged with the nose into one
    blue object so the clamp load passes from nose into stub. The stub runs
    straight through and finishes flush with its red counterpart at the
    seam; in print it stands on the red stub below, so no wedge is needed."""
    inner = d.depth / 2 - d.wall
    base = usb_cable_z(d)
    ribs = None
    for s in (-1, 1):
        x = s * (d.usb_nose_w / 2 - d.usb_rib_w / 2)
        rib = Pos(x, 0, 0) * extrude(
            Plane.YZ * _rib_profile(inner, d.usb_rib_proud, base, d.split, "lo"),
            amount=d.usb_rib_w / 2,
            both=True,
        )
        ribs = rib if ribs is None else ribs + rib
    return ribs


def usb_towers(d: Deck):
    """Two stiffening towers on the inner face of the back wall, outboard of
    the cover rib columns, from floor to seam: they back the pierced wall
    against the cable clamp and any pull on it."""
    y = d.depth / 2 - d.wall - d.usb_rib_proud / 2 + 0.25
    z = (d.floor + d.split) / 2
    towers = None
    for s in (-1, 1):
        box = Pos(s * (d.usb_slot_w / 2 + d.usb_rib_w * 1.5 + 0.4), y, z) * Box(
            d.usb_rib_w, d.usb_rib_proud + 0.5, d.split - d.floor
        )
        towers = box if towers is None else towers + box
    return towers


def usb_nose(d: Deck, top: float | None = None):
    """Cover skirt segment that closes the notch from above and traps the cable.

    Flush with the tray wall band at the notch (no proud faces), half a
    millimetre narrower than the slot so it seats with clearance, and its
    lower edge exactly on the channel axis so the two half-rounds meet.
    """
    y0, y1 = d.depth / 2 - d.wall, d.depth / 2
    bottom = usb_cable_z(d)
    # The nose ends exactly at the seam: one colour change there, no overlap
    # with the body volume.
    top = d.split if top is None else top
    return Pos(d.usb_x, (y0 + y1) / 2, (bottom + top) / 2) * Box(
        d.usb_nose_w, y1 - y0, top - bottom
    ) - usb_channel(d)


def tray(d: Deck):
    part = _shell(d, False) + esp_support(d) - usb_notch(d) + usb_towers(d)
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
    for x, y in connectors(d):
        part += connector_cradle(d, x, y)
    for post in _cassette_stops(d):
        part += post
    part += seat.socket(d)
    for cut in seat.lead_pockets(d):
        part -= cut
    # Relief pockets so the doubled collar front clears the well wall.
    for sx in (-1, 1):
        part -= pad(sx * 39, d.tape_y + d.shoe_y - 12.3, 25.4, 11, 1.2, 0.1, 9.8)
    return part.cut(*mat_recesses(d))


def mat_recesses(d: Deck, gap=0):
    # A sharp-cornered hand-cut strip still clears the 1.5 mm corner round.
    for x, y, w, h in d.mat_strips:
        yield pad(x, y, -1, w - 2 * gap, h - 2 * gap, 1.5 - gap, d.mat_recess + 1)


def key_layers(d: Deck, x: float):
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
    return body, fillet(level(mark, z + d.relief), 0.4)


def key(d: Deck, x: float):
    body, mark = key_layers(d, x)
    return body + mark
