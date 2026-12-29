"""A permanently closed NFC cassette printed in one piece, upright, its picture
loaded from above and clamped under snap noses; and a replaceable TPU surround
with two spring detents.
"""

from build123d import (
    Axis,
    Box,
    Plane,
    Polygon,
    Pos,
    RectangleRounded,
    chamfer,
    extrude,
    fillet,
    loft,
)

from . import seat
from .dims import Deck
from .hardware import jack_fork
from .player import mouth
from .shapes import level, pad, pin


def _bump(x, y, z, reach, w, half):
    # A two-sided cam. Sloped in both print directions, with a round-ended nose.
    sections = []
    for dz, depth in ((-half, 0), (-0.2, reach), (0.2, reach), (half, 0)):
        sections.append(Pos(x - depth / 2, y, z + dz) * RectangleRounded(1.6 + depth, w, 0.75))
    return loft(sections, ruled=True)


def _hand(side, part):
    from build123d import Plane, mirror

    return part if side == 1 else mirror(part, about=Plane.YZ)


def _nose_centres(d: Deck):
    return [-30.0, 0.0, 30.0]


def _nose_walls(d: Deck):
    # y of each recess wall and the inboard direction (a 45-degree ramp leans with it).
    return [(d.window_y - d.window_d / 2, 1), (d.window_y + d.window_d / 2, -1)]


def cassette_layers(d: Deck):
    # Print volumes in assembly pose: lower body, upper band and noses. The
    # band and the noses print in one colour, the lower body in another; the
    # halves overlap 0.2 mm each side of the split so no face is shared.
    floor = d.tape_h - d.recess_depth
    body = pad(0, 0, 0, d.tape_w, d.tape_d, d.tape_r, d.tape_h)
    body = fillet(level(body, 0), 1.6)
    body = fillet(level(body, d.tape_h), d.tape_round)
    body -= pin(
        0, d.sticker_shift, d.sticker_skin, d.sticker_d + 2 * d.sticker_clearance, d.sticker_depth
    )
    # The separate shoe sinks shoe_tenon mm into a matching pocket.
    body -= pad(0, d.shoe_y, -0.5, d.shoe_w, d.shoe_d, 3, d.shoe_tenon + 0.5)
    for s in (-1, 1):
        body -= pin(s * 42, -22.5, d.tape_h - 1.6, 5.2, 1.6)
    # Clearance pockets for the tray's rigid stops at the front.
    for s in (-1, 1):
        body -= pad(s * d.stop_x, -32, -1, 8, 10, 1, 6)
        # Extend the cutter past the side. The two lips meet the wall 2.3 mm
        # above and below the cam centre, clear of the lower corner round.
        profile = Plane.XZ * Polygon((1, -4.4), (-1, -0.2), (-1, 0.2), (1, 4.4), align=None)
        notch = Pos(d.tape_w / 2, d.detent_y, d.detent_z) * extrude(profile, 7, both=True)
        body -= _hand(s, notch)
    # Top-loaded well for the picture and its film, open at the deck face.
    body -= pad(0, d.window_y, floor, d.window_w, d.window_d, 0.3, d.recess_depth + 1)
    noses = []
    for y_wall, inboard in _nose_walls(d):
        # A 45-degree wedge rooted at the recess floor: the ramp rises from
        # the wall to a top flush with the deck, so every layer is carried by
        # the wall or the solid floor below and nothing needs support.
        # The inner edge sinks 0.2 mm into the wall to fuse.
        profile = Plane.YZ * Polygon(
            (y_wall - 0.2 * inboard, floor),
            (y_wall, floor),
            (y_wall + inboard * d.recess_depth, d.tape_h),
            (y_wall - 0.2 * inboard, d.tape_h),
            align=None,
        )
        for x in _nose_centres(d):
            # Symmetric extrusion: the profile's winding flips with the inboard
            # direction, so a one-sided extrude would run opposite on the two
            # walls and stagger the noses by nose_len.
            noses.append(Pos(x, 0, 0) * extrude(profile, d.nose_len / 2, both=True))
    pose = Pos(0, d.tape_y, d.seat)
    big = Box(4 * d.tape_w, 4 * d.tape_d, 4 * d.tape_h)
    # Split exactly at the fillet tangent: the seam line lies on a tangent
    # surface, so neither colour band grows a ledge on the outer wall.
    split = d.tape_h - d.tape_round
    upper = body & (Pos(0, 0, split + 2 * d.tape_h) * big)
    lower = body & (Pos(0, 0, split - 2 * d.tape_h) * big)
    return pose * lower, pose * upper, [pose * nose for nose in noses]


def cassette(d: Deck):
    lower, upper, noses = cassette_layers(d)
    return lower.fuse(upper, *noses).clean()


def shoe_part(d: Deck):
    # A separate part printed flat beside the cassette, tenon up. The top
    # 2 mm sink into the cassette's bottom pocket; the rest keys the cassette
    # into the player's trench.
    a = pad(0, 0, 0, d.shoe_w, d.shoe_d, 3, d.shoe + d.shoe_tenon)
    a = chamfer(level(a, 0), d.shoe_lead)
    return chamfer(level(a, d.shoe + d.shoe_tenon), 0.5)


def label_parts(d):
    floor = d.tape_h - d.recess_depth
    y = d.window_y + d.tape_y
    # The laminated picture: one pouch stack, the print sealed inside.
    return {
        "label_pouch": pad(
            0,
            y,
            d.seat + floor,
            d.window_w - 2 * d.pouch_clear,
            d.window_d - 2 * d.pouch_clear,
            0.3,
            0.4,
        ),
        "sticker": pin(
            0,
            d.tape_y + d.sticker_shift,
            d.seat + d.sticker_skin + d.sticker_depth - d.sticker_thickness,
            d.sticker_d,
            d.sticker_thickness,
        ),
    }


def floor(d: Deck):
    base = d.seat - d.liner_floor
    a = Pos(0, 0, base) * extrude(mouth(d, d.border + d.flange), d.liner_floor)
    y = d.tape_y + d.shoe_y
    # Collar walls doubled where the assembly allows: ends 2.5 -> 5, front
    # 2 -> 4 (the tray well wall gets a matching relief pocket). The rear
    # wall stays 2: the reader board sits 0.5 behind it and cannot move.
    a += pad(
        0,
        y - 1.0,
        base - d.shoe - d.trench_gap,
        d.shoe_w + 11,
        d.shoe_d + 7,
        4,
        d.shoe + d.trench_gap,
    )
    # Buttress gussets on the outer face of each hanging guide rail: full at
    # the slab, tapering to zero towards the free end. In print orientation
    # the guides point up, so the gussets shrink upwards as asked.
    slab = base - d.shoe - d.trench_gap
    rail_end = seat.plate_z(d) + 2.8
    for sx in (-1, 1):
        tri = Polygon((sx * 11.2, slab), (sx * 14.7, slab), (sx * 11.2, rail_end), align=None)
        # both=True: the polygon winding flips with sx, and with it the extrude
        # direction; a symmetric extrude keeps both gussets centred on the rail.
        a += Pos(0, d.contact_y, 0) * extrude(Plane.XZ * tri, 3, both=True)
    gap = d.shoe_clear

    def opening(z, extra):
        g = gap + extra
        return Pos(0, y, z) * RectangleRounded(d.shoe_w + 2 * g, d.shoe_d + 2 * g, 3 + g)

    # Flare only the mouth. The lower walls stay parallel so the shoe cannot wedge.
    trench = loft(
        [
            opening(d.trench_z, 0),
            opening(d.seat - d.trench_lead, 0),
            opening(d.seat, d.trench_lead),
        ],
        ruled=True,
    )
    a -= trench
    # Window for the cap column: the column peeks through it with 0.3 per side.
    a -= pin(
        0,
        d.contact_y,
        d.trench_z - d.liner_floor - 1,
        d.button_d + 6.0,
        d.liner_floor + 2,
    )

    for keeper in seat.guide(d):
        a += keeper
    # Four short L-shaped fences register the floor even with the cassette removed.
    for tip, cy, end in d.pier_ends:
        side = 1 if tip > 0 else -1
        x = tip - side * d.floor_clearance
        y = cy - end * (d.rib / 2 + d.floor_clearance)
        outline = Polygon(
            *(
                (x + side * dx, y + end * dy)
                for dx, dy in ((-3, 4), (0, 4), (0, 0), (8, 0), (8, -3), (-3, -3))
            ),
            align=None,
        )
        foot = Pos(0, 0, base) * extrude(
            fillet(outline.vertices(), 0.7), amount=3.2, dir=(0, 0, -1)
        )
        a += chamfer(level(foot, base - 3.2), 0.5)
    # The PCB bears on its posts. Limit upward lift at the mounting holes.
    for x, cy in d.reader_holes:
        keeper = d.reader_clear - 0.2
        a += pin(x, cy, base - keeper, 7.2, keeper) - pin(x, cy, base - 1, 5.4, 2)
    for side in (-1, 1):
        a -= pad(
            side * d.stop_x,
            d.tape_y + d.stop_y,
            base - 1,
            d.stop_w + 0.8,
            d.stop_d + 0.8,
            1.6,
            d.liner_floor + 2,
        )
    return (a + jack_fork(d)).clean()


def _guide(d, offset, length):
    x = d.tape_w / 2 + d.guide_gap
    top = d.height
    z = top - d.guide_lead
    back = x + 4
    profile = Plane.XZ * Polygon(
        (x, d.seat), (x, z), (x + d.guide_lead, top), (back, top), (back, d.seat), align=None
    )
    corners = [
        v for v in profile.vertices() if abs(v.Z - z) < 0.001 or abs(v.X - x - d.guide_lead) < 0.001
    ]
    ramp = extrude(fillet(corners, 0.6), amount=length, dir=(0, 1, 0))
    ends = [e for e in ramp.edges().filter_by(Axis.Z) if abs(e.center().X - x) < 0.01]
    return Pos(0, d.tape_y + offset - length / 2, 0) * fillet(ends, 0.9)


def surround(d: Deck):
    shoulder = d.height - d.skin
    a = Pos(0, 0, d.seat) * extrude(mouth(d, d.border + d.flange), shoulder - d.seat)
    a += Pos(0, 0, shoulder) * extrude(mouth(d, d.border), d.skin)
    a -= Pos(0, 0, d.seat - 1) * extrude(mouth(d), d.sink + 2)
    edges = [
        e
        for e in level(a, d.height)
        if abs(e.center().X) < 1
        and abs(e.center().Y - d.tape_y - d.tape_d / 2 - d.gap - d.scoop) < 0.01
    ]
    a = chamfer(edges, d.lead)
    a = fillet(level(a, d.height), 0.6)
    for s in (-1, 1):
        x = d.tape_w / 2 + d.gap
        y = d.tape_y + d.detent_y
        # A full-depth entry bevel here would cut through the bow into its slot.
        lip = pad(s * (x + 2.2), y, shoulder, 4.4, d.bow_span + 6, 2, d.skin)
        a += chamfer(level(lip, d.height), 1)
        slot = s * (x + d.bow_wall + d.bow_slot / 2)
        a -= pad(slot, y, d.seat - 1, d.bow_slot, d.bow_span, 0.8, d.sink + 2)
        a += _hand(s, _bump(x + 0.8, y, d.seat + d.detent_z, d.bulge, 10, d.cam_half))
    # Centre on short lands outside the moving springs. Narrowing the entire
    # pocket would increase drag and change the preload at both cams.
    guides = [_guide(d, y, length) for y, length in d.guides]
    return a.fuse(*guides, *(_hand(-1, guide) for guide in guides)).clean()
