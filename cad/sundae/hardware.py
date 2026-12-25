"""Mechanical envelopes for headerless boards and a trapped rear jack. All in mm."""

from build123d import Box, Pos, Rot, chamfer

from .dims import Deck
from .shapes import level, pad, pin


def esp_holes(d):
    return [(d.esp_x, d.esp_y - 31), (d.esp_x, d.esp_y + 39)]


def esp_support(d: Deck):
    x, y, z = d.esp_x, d.esp_y, d.esp_z
    # Leave the two rows of solder joints clear underneath. Walls at both
    # ends register the PCB without bearing on its USB socket or antenna.
    shelf = pad(x, y, d.floor, d.esp_w + 4, d.esp_l + 4, 2, z + d.board - d.floor)
    shelf -= pad(x, y, z, d.esp_w + 0.6, d.esp_l + 0.6, 0.6, d.board + 1)
    shelf -= pad(x, y, d.floor - 1, 18.6, 44, 1, 16)
    for s in (-1, 1):
        shelf -= pad(x + s * d.esp_row_pitch / 2, y, d.floor - 1, 3.7, 51, 0.5, z - d.floor + 1)
        # Lead exits through the end wall.
        shelf -= pad(x + s * d.esp_row_pitch / 2, y - d.esp_l / 2, d.floor - 1, 3.7, 9, 0.5, 6)
    shelf -= pad(x, y - 24, z, 11, 8, 1, 5)
    shelf += pad(x, y + 30, d.floor, 7, 12, 1, 5)
    for a, b in esp_holes(d):
        shelf += pin(a, b, d.floor, 11, z + d.board - d.floor)
        shelf -= pin(a, b, d.floor + 1, d.pilot, 12)
    return shelf


def esp_clamp(d: Deck):
    x, y, z = d.esp_x, d.esp_y, d.esp_z + d.board
    clamp = pad(x, y, z, 31, 71, 6, 3.2)
    clamp += pad(x, y + 38, z, 13, 13, 3, 3.2)
    clamp -= pad(x, y + 3, z - 1, 20, 59, 1.8, 6)
    # Solder can wick through both header rows. Bear on the strips inboard of them.
    for side in (-1, 1):
        row = x + side * d.esp_row_pitch / 2
        clamp -= Pos(row, y, z) * Box(2.6, d.esp_l + 2, 1.6)
    for a, b in esp_holes(d):
        clamp -= pin(a, b, z - 1, d.screw_clearance, 6)
    return clamp


def controller(d: Deck):
    x, y, z = d.esp_x, d.esp_y, d.esp_z
    pcb = Pos(x, y, z + d.board / 2) * Box(d.esp_w, d.esp_l, d.board)
    top = z + d.board
    return (
        pcb
        + pad(x, y + 15, top, 18, 30, 1, 3.5)
        + pad(x, y - 22, top, 8, 6, 0.5, 3)
        + pad(x, y - 10, top, 18, 15, 0.8, 3)
    )


def reader(d: Deck):
    y, z = d.reader_y, d.reader_z
    board = pad(0, y, z, d.reader_w, d.reader_d, 3.8, d.board)
    for x, cy in d.reader_holes:
        board -= pin(x, cy, z - 1, d.reader_hole_d, d.board + 2)
    # Components face down. Include the switch and hand-soldered I2C end.
    board += pad(0, y, z - 5, 21, 19, 1, 5)
    board += pad(15, y, z - 5, 3, 11, 0.8, 5)
    board += pad(12, y - 11, z - 4, 9, 6, 1, 4)
    return board


def reader_support(d: Deck):
    for x, y in d.reader_holes:
        # Brace the tall pedestal against the adjacent floor support. Leave
        # room for the downward-facing chips, solder joints and lead exit.
        shoulder = d.reader_z - 6.4
        base = pad(x, y, d.floor, 15, 15, 4, shoulder - d.floor)
        tip, cy, _ = min(d.pier_ends, key=lambda p: (p[0] - x) ** 2 + (p[1] - y) ** 2)
        web = pad((x + tip) / 2, cy, d.floor, abs(tip - x) + 6, 4.8, 1, shoulder - d.floor - 4)
        top = d.reader_z + d.board + 0.2
        peg = pin(x, y, d.reader_z, d.reader_pin_d, top - d.reader_z)
        yield (
            chamfer(level(base, shoulder), 3.2)
            + web
            + pin(x, y, shoulder, 7.2, d.reader_z - shoulder)
            + chamfer(level(peg, top), 0.3)
        )


def jack_holes(d):
    return [(s * 11, d.depth / 2 - 12) for s in (-1, 1)]


def _axial(d, y, dia, length):
    return Pos(0, y, d.jack_z) * Rot(-90, 0, 0) * pin(0, 0, 0, dia, length)


def jack_face(d):
    return d.depth / 2 - d.jack_length + 0.5


def jack_support(d: Deck, part):
    seat = jack_face(d)
    part += pad(0, (seat + d.depth / 2) / 2, d.floor, 18, d.depth / 2 - seat, 1, d.split - d.floor)
    part -= _axial(d, seat - 1, d.jack_thread + 0.4, d.jack_length + 2)
    for x, y in jack_holes(d):
        part += pin(x, y, d.floor, 9, d.jack_seat - d.floor)
        part += pad(x, y + 3, d.floor, 7, 13, 1, d.jack_seat - d.floor)
        part -= pin(x, y, d.mat_recess + 1, d.pilot, d.jack_seat)
    return part


def jack_bridge(d: Deck):
    # This fork drops over the body after the barrel has entered the rear wall.
    # Its two cheeks take plug insertion loads against the back of the collar.
    back = jack_face(d) - d.jack_collar - 0.3
    a = pad(0, back - 4, d.jack_seat, 31, 8, 2, 22 - d.jack_seat)
    a -= Pos(0, back - 4, d.jack_z - 5) * Box(d.jack_body + 0.4, 10, 10)
    a -= _axial(d, back - 9, d.jack_body + 0.4, 10)
    # Crush ribs take up the 0.3 mm drop-in clearance as the fork is pressed down,
    # so the jack needs no shim or glue. Three bear on the back of the collar and
    # four pinch the body against turning.
    rib = 0.8
    for x, z, h in ((-4.9, d.jack_z - 2, 4), (4.9, d.jack_z - 2, 4), (0, d.jack_z + 4.5, 0.8)):
        a += Pos(x, back + 0.2, z + h / 2) * Box(rib, 0.45, h)
    for x in (-1, 1):
        for y in (back - 2, back - 6):
            a += Pos(x * (d.jack_body / 2 + 0.05), y, d.jack_z - 2) * Box(0.3, rib, 4)
    for x, y in jack_holes(d):
        a -= pin(x, y, 6, d.screw_clearance, 17)
        a -= pin(x, y, 19, d.head, 5)
    return a


def jack(d: Deck):
    """PJ-005A, with space for the entire P1J barrel inside the contact housing."""
    seat = jack_face(d)
    entry = seat + d.jack_length
    jack = _axial(d, seat, d.jack_thread, d.jack_length)
    jack += _axial(d, seat - d.jack_collar, d.jack_shoulder, d.jack_collar)
    jack += _axial(d, seat - 10, d.jack_body, 10 - d.jack_collar)
    jack -= _axial(d, entry - d.insertion, d.jack_mouth, d.insertion + 1)
    jack += _axial(d, entry - d.insertion - 0.1, d.jack_pin, d.insertion - 0.4)
    for dz in (-3.7, 0, 3.7):
        jack += Pos(0, seat - 12.75, d.jack_z + dz) * Box(3, 5.5, 0.5)
    return jack


def plug(d: Deck):
    end = jack_face(d) + d.jack_length - d.insertion
    barrel = _axial(d, end, 5.5, d.plug_length)
    barrel -= _axial(d, end - 1, 2.1, d.plug_length + 2)
    grip = _axial(d, end + d.plug_length, 12, 23)
    return barrel + grip + _axial(d, end + d.plug_length + 23, 6, 12)


def grip_mats(d: Deck):
    """Hand-cut strips of self-adhesive rubber mat, square cornered, standing proud."""
    for x, y, w, h in d.mat_strips:
        yield Pos(x, y, d.table + d.mat / 2) * Box(w - 2 * d.mat_gap, h - 2 * d.mat_gap, d.mat)
