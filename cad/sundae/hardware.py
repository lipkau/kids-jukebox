"""Mechanical envelopes for headerless boards and board supports. All in mm."""

from build123d import Box, Pos, chamfer

from .dims import Deck
from .shapes import level, pad, pin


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
    return shelf - pad(x, y - 24, z, 11, 8, 1, 5)


def esp_ribs(d: Deck):
    """Two ribs under the lid keep the PCB in its cradle once the shell is closed."""
    x, z = d.esp_x, d.esp_z + d.board + d.esp_gap
    lid = d.height - d.skin + 0.5
    for y in (d.esp_y - 17, d.esp_y + 13):
        # The bridge clears the radio module. Only the feet reach the PCB, on the
        # bare strips inboard of the solder rows, where solder can wick through.
        rib = pad(x, y, z + 4.4, 25, 2.4, 0.6, lid - z - 4.4)
        for side in (-1, 1):
            rib += pad(x + side * 10.7, y, z, 1.6, 7, 0.4, lid - z)
        yield rib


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
        # The board bears on the pedestal top; an M3 heat-set insert pressed
        # in from above takes the screw, so the locating peg is gone. The
        # pedestal is 2 mm taller than before to bury the insert fully.
        shoulder = d.reader_z - 8.4
        base = pad(x, y, d.floor, 15, 15, 4, shoulder - d.floor)
        tip, cy, _ = min(d.pier_ends, key=lambda p: (p[0] - x) ** 2 + (p[1] - y) ** 2)
        web = pad((x + tip) / 2, cy, d.floor, abs(tip - x) + 6, 4.8, 1, shoulder - d.floor - 4)
        post = (
            chamfer(level(base, shoulder), 3.2)
            + web
            + pin(x, y, shoulder, 7.2, d.reader_z - shoulder)
        )
        # Insert seat flush with the pedestal top; the pilot void runs down
        # to the tip of the M3x16 screw so the screw never bottoms out.
        tip = d.reader_z + d.board - d.reader_screw_len
        post -= pin(x, y, tip, 4.0, d.reader_z + 0.2 - tip)
        yield post


def grip_mats(d: Deck):
    """Hand-cut strips of self-adhesive rubber mat, square cornered, standing proud."""
    for x, y, w, h in d.mat_strips:
        yield Pos(x, y, d.table + d.mat / 2) * Box(w - 2 * d.mat_gap, h - 2 * d.mat_gap, d.mat)
