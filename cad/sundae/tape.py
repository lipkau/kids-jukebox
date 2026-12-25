"""A permanently closed NFC core, a card insert behind a pane printed into the frame,
and a replaceable TPU surround with two spring detents.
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

from .dims import Deck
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


def _ring(d, inset, width, z, height):
    outer = pad(0, 0, z, d.tape_w - 2 * inset, d.tape_d - 2 * inset, d.tape_r - inset, height)
    w, r = width + inset, d.tape_r - inset - width
    inner = pad(0, 0, z - 1, d.tape_w - 2 * w, d.tape_d - 2 * w, r, height + 2)
    return outer - inner


def _card_path(d, margin):
    # The joint stops short of the card's exit on the right and the push port on the left.
    x = d.tape_w / 2
    exit_ = Pos(x, d.window_y, 0) * Box(14, d.card_w + 2 * margin, 40)
    port = Pos(-x, d.window_y, 0) * Box(14, d.port_w + 2 * margin, 40)
    return exit_ + port


def groove(d: Deck):
    z = d.tape_h - d.frame
    ring = _ring(d, d.groove_inset, d.groove_w, z - d.groove_depth, d.groove_depth + 1)
    return ring - _card_path(d, 1)


def tongue(d: Deck):
    z = d.tape_h - d.frame
    inset = d.groove_inset + d.tongue_clear
    width = d.groove_w - 2 * d.tongue_clear
    return _ring(d, inset, width, z - d.tongue_h, d.tongue_h + 0.01) - _card_path(
        d, 1 + d.tongue_clear
    )


def cassette(d: Deck):
    z = d.tape_h - d.frame
    body = pad(0, 0, 0, d.tape_w, d.tape_d, d.tape_r, z)
    body = fillet(level(body, 0), 1.6)
    body -= pin(0, 0, d.sticker_skin, d.sticker_d + 2 * d.sticker_clearance, d.sticker_depth)
    shoe = pad(0, d.shoe_y, -d.shoe, d.shoe_w, d.shoe_d, 3, d.shoe)
    body += fillet(level(shoe, -d.shoe), 1.4)
    for s in (-1, 1):
        body -= pad(s * 40, -32, -1, 8, 10, 1, 6)
        # Extend the cutter past the side. The two lips meet the wall 2.3 mm
        # above and below the cam centre, clear of the lower corner round.
        profile = Plane.XZ * Polygon((1, -4.4), (-1, -0.2), (-1, 0.2), (1, 4.4), align=None)
        notch = Pos(d.tape_w / 2, d.detent_y, d.detent_z) * extrude(profile, 7, both=True)
        body -= _hand(s, notch)
    lips = [
        e
        for e in body.edges()
        if abs(abs(e.center().X) - d.tape_w / 2) < 0.01
        and abs(e.center().Y - d.detent_y) < 0.01
        and abs(abs(e.center().Z - d.detent_z) - 2.3) < 0.01
    ]
    body = fillet(lips, 0.6)
    return Pos(0, d.tape_y, d.seat) * (body - groove(d))


def frame(d: Deck):
    # Printed face down. Pause at d.pane_pause, drop the pane in, then the
    # ledge prints over its long edges. The pane needs no adhesive.
    z = d.tape_h - d.frame
    a = pad(0, 0, z, d.tape_w, d.tape_d, d.tape_r, d.frame)
    a = fillet(level(a, d.tape_h), d.tape_round)
    a -= pad(0, d.window_y, z - 1, 88, 36, 4, d.frame + 2)
    a = fillet(
        [e for e in level(a, d.tape_h) if abs(e.center().X) < 45 and -15 < e.center().Y < 25], 0.8
    )
    w, depth = d.window_w + 2 * d.pane_margin, d.window_d + 2 * d.pane_margin
    floor, height = z + d.card_gap, d.lens + d.pane_clear
    a -= pad(0, d.window_y, floor, w, depth, 0.3, height)
    for sx in (-1, 1):
        for sy in (-1, 1):
            # Corner reliefs take a square-cut pane.
            a -= pin(sx * w / 2, d.window_y + sy * depth / 2, floor, 2, height)
    # One card height from the push port on the left, under the pane, out through the right.
    right = d.tape_w / 2 + 1
    a -= Pos((right - w / 2) / 2, d.window_y, z) * Box(right + w / 2, d.card_w, 2 * d.card_gap)
    a -= Pos(-(right + w / 2) / 2, d.window_y, z) * Box(right - w / 2 + 2, d.port_w, 2 * d.card_gap)
    a -= Pos(d.wiper_x, d.window_y, z) * Box(3.2, 33, 2 * d.wiper_groove)
    # The thick edge also reads as the cassette's head block from above.
    a -= pad(0, -22.5, d.tape_h - 1, 69, 11, 3, 2)
    for s in (-1, 1):
        a -= pin(s * 42, -22.5, d.tape_h - 1.6, 5.2, 2)
    details = [e for e in level(a, d.tape_h) if -29 < e.center().Y < -16 and abs(e.center().X) < 46]
    a = fillet(details, 0.6).fuse(tongue(d)).clean()
    return Pos(0, d.tape_y, d.seat) * a


def label_parts(d):
    y = d.window_y + d.tape_y
    z = d.seat + d.tape_h - d.frame
    return {
        "clear_lens": Pos(0, y, z + d.card_gap + d.lens / 2) * Box(d.window_w, d.window_d, d.lens),
        "paper_label": pad(2.5, y, z, 97, 39, 2, d.card),
        "sticker": pin(
            0,
            d.tape_y,
            d.seat + d.sticker_skin + d.sticker_depth - d.sticker_thickness,
            d.sticker_d,
            d.sticker_thickness,
        ),
    }


def card_wiper(d: Deck):
    """TPU strip held in the frame's groove. Its lip leans away from the exit, so a card
    slides in under it and drags it on the way out. Printed base down, lip up."""
    z = d.seat + d.tape_h - d.frame
    y = d.tape_y + d.window_y
    base_h = 0.8
    top = z + d.wiper_groove
    # 0.05 mm wider than the groove on each side, so the soft base presses in and stays.
    base = Pos(d.wiper_x, y, top - base_h / 2) * Box(3.3, 32, base_h)
    root, tip = d.wiper_x + 0.1, d.wiper_x - 1.0
    bottom = z - d.wiper_press
    w = d.wiper_lip
    profile = Polygon(
        (root - w / 2, top - base_h),
        (root + w / 2, top - base_h),
        (tip + w / 2, bottom),
        (tip - w / 2, bottom),
        align=None,
    )
    lip = Pos(0, y, 0) * extrude(Plane.XZ * profile, 16, both=True)
    return base + lip


def card_pusher(d: Deck):
    """Printed flat in PETG. The single-layer blade fits the cassette's push port."""
    # 61 mm overall, longer than the 57 mm small-parts cylinder.
    grip = pad(0, 10, 0, 30, 32, 3, 3)
    # One 0.2 mm layer: thinner than the card space, wide enough not to twist.
    blade = pad(0, -20, 0, d.port_w - 3, 30, 1.5, d.card)
    # Shown lying on the table in front of the player.
    return Pos(0, -d.depth / 2 - 30, d.table) * (grip + blade)


def floor(d: Deck):
    base = d.seat - d.liner_floor
    a = Pos(0, 0, base) * extrude(mouth(d, d.border + d.flange), d.liner_floor)
    y = d.tape_y + d.shoe_y
    a += pad(0, y, base - d.shoe - 0.4, d.shoe_w + 6, d.shoe_d + 5, 4, d.shoe + 0.4)
    a -= pad(0, y, d.seat - d.shoe - 0.4, d.shoe_w + 1.6, d.shoe_d + 1.6, 3.8, d.shoe + 1)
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
    return a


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
        tooth = pad(s * 40, d.tape_y - 32, d.seat, 5.6, 7, 1.2, 4.2)
        a += chamfer(level(tooth, d.seat + 4.2), 0.9)
    # Centre on short lands outside the moving springs. Narrowing the entire
    # pocket would increase drag and change the preload at both cams.
    guides = [_guide(d, y, length) for y, length in d.guides]
    return a.fuse(*guides, *(_hand(-1, guide) for guide in guides)).clean()
