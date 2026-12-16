"""A permanently closed NFC core, a printed insert behind a captured clear lens,
and a replaceable TPU surround with two spring detents.
"""

from build123d import Box, Pos, RectangleRounded, chamfer, extrude, fillet, loft

from .dims import Deck
from .player import level, mouth, pad, pin


def _bump(x, y, z, reach, w, half):
    # A two-sided cam. Sloped in both print directions, with a round-ended nose.
    sections = []
    for dz, depth in ((-half, 0), (-0.2, reach), (0.2, reach), (half, 0)):
        sections.append(Pos(x - depth / 2, y, z + dz) * RectangleRounded(1.6 + depth, w, 0.75))
    return loft(sections, ruled=True)


def _hand(side, part):
    from build123d import Plane, mirror

    return part if side == 1 else mirror(part, about=Plane.YZ)


def cassette(d: Deck):
    z = d.tape_h - d.frame
    body = pad(0, 0, 0, d.tape_w, d.tape_d, d.tape_r, z)
    body = fillet(level(body, 0), 1.6)
    body -= pin(0, 0, d.sticker_skin, d.sticker_d + 2 * d.sticker_clearance, d.sticker_depth)
    shoe = pad(0, d.shoe_y, -d.shoe, d.shoe_w, d.shoe_d, 3, d.shoe)
    body += fillet(level(shoe, -d.shoe), 1.4)
    for s in (-1, 1):
        body -= pad(s * 40, -32, -1, 8, 10, 1, 6)
        notch = _bump(d.tape_w / 2 + 0.8, d.detent_y, d.detent_z, 1.6, 14, 3.8)
        body -= _hand(s, notch)
    return Pos(0, d.tape_y, d.seat) * body


def frame(d: Deck):
    # Printed face down. The pane cannot pass through the smaller front aperture.
    z = d.tape_h - d.frame
    a = pad(0, 0, z, d.tape_w, d.tape_d, d.tape_r, d.frame)
    a = fillet(level(a, d.tape_h), d.tape_round)
    a -= pad(0, d.window_y, z - 1, 88, 36, 4, d.frame + 2)
    a = fillet(
        [e for e in level(a, d.tape_h) if abs(e.center().X) < 45 and -15 < e.center().Y < 25], 0.8
    )
    a -= pad(0, d.window_y, z - 1, d.window_w + 0.6, d.window_d + 0.6, 2, 1 + 0.6 + d.lens)
    # Right-hand feed slot, left-hand push port for an adult's thin plastic shim.
    a -= Pos(27, d.window_y, z - 0.2) * Box(56, 40, 1.6)
    a -= Pos(-49, d.window_y, z - 0.2) * Box(14, 12, 1.6)
    a -= Pos(49.5, d.window_y, z + 0.5) * Box(3.2, 33, 1.6)
    # The thick edge also reads as the cassette's head block from above.
    a -= pad(0, -22.5, d.tape_h - 1, 69, 11, 3, 2)
    for s in (-1, 1):
        a -= pin(s * 42, -22.5, d.tape_h - 1.6, 5.2, 2)
    details = [e for e in level(a, d.tape_h) if -29 < e.center().Y < -16 and abs(e.center().X) < 46]
    return Pos(0, d.tape_y, d.seat) * fillet(details, 0.6)


def label_parts(d):
    y = d.window_y + d.tape_y
    z = d.seat + d.tape_h - d.frame
    return {
        "clear_lens": pad(0, y, z + 0.6, d.window_w, d.window_d, 2, d.lens),
        "paper_label": pad(2.5, y, z, 97, 39, 2, d.card),
        "wiper": Pos(49.5, y, z + (1.3 + d.card) / 2) * Box(3, 32, 1.3 - d.card),
        "sticker": pin(0, d.tape_y, d.seat + d.sticker_skin + 0.4, d.sticker_d, 0.4),
    }


def floor(d: Deck):
    base = d.seat - d.liner_floor
    a = Pos(0, 0, base) * extrude(mouth(d, d.border + d.flange), d.liner_floor)
    y = d.tape_y + d.shoe_y
    a += pad(0, y, base - d.shoe - 0.4, d.shoe_w + 6, d.shoe_d + 5, 4, d.shoe + 0.4)
    a -= pad(0, y, d.seat - d.shoe - 0.4, d.shoe_w + 1.6, d.shoe_d + 1.6, 3.8, d.shoe + 1)
    # The PCB bears on its posts. Limit upward lift at the mounting holes.
    for x, cy in d.reader_holes:
        a += pin(x, cy, base - 0.6, 7.2, 0.6) - pin(x, cy, base - 1, 5.4, 2)
    return a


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
        a -= pad(s * (x + d.bow_wall + 0.9), y, d.seat - 1, 1.8, d.bow_span, 0.8, d.sink + 2)
        a += _hand(s, _bump(x + 0.8, y, d.seat + d.detent_z, d.bulge, 10, 2.1))
        tooth = pad(s * 40, d.tape_y - 32, d.seat, 5.6, 7, 1.2, 4.2)
        a += chamfer(level(tooth, d.seat + 4.2), 0.9)
    return a
