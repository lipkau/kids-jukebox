"""Sundae dimensions. Origin at the centre of the base, +Y towards the cable."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Deck:
    width: float = 196
    depth: float = 166
    corner: float = 26
    height: float = 46
    split: float = 20
    skin: float = 4
    wall: float = 3.2
    floor: float = 4.8
    # Strips of 2 mm self-adhesive rubber mat, cut by hand, sit in recesses over
    # the shell screws. The recess lip hides each strip's edge from a fingernail.
    mat: float = 2
    mat_recess: float = 1.2
    mat_gap: float = 0.5
    rim: float = 2.4
    seam_clearance: float = 0.3
    # Long screws from the underside. The tray supports the joint at each boss.
    screw_xys: tuple = tuple(
        (sx * x, sy * y) for sx in (-1, 1) for sy in (-1, 1) for x, y in ((88, 52), (31.5, 74))
    )
    boss: float = 11
    screw_clearance: float = 3.5
    head: float = 6.8
    # Narrower than the switch screw wells, so the front and back strips keep
    # 0.8 mm of adhesive outside each counterbore. Still clears the 5.5 mm head.
    shell_head: float = 6.4
    # Deep enough for the 2.4 mm head to stay clear of the mat recess.
    head_depth: float = 3.8
    pilot: float = 4.0  # M3 x 5.7 heat-set insert
    # CNC Kitchen sells its low-head M3 screws in 30 mm, not 25 mm. The longer
    # screw passes through the insert into this deeper blind end.
    pilot_depth: float = 15
    shell_screw: float = 30
    jack_z: float = 14
    # The jack bridge sits on bosses this high. Each insert then ends above a
    # 1 mm roof over the back grip-strip recess instead of opening into it.
    jack_seat: float = 8.8
    jack_thread: float = 7.94
    jack_shoulder: float = 10.8
    jack_length: float = 5.7
    jack_body: float = 8.4
    jack_collar: float = 2.5
    jack_mouth: float = 5.7
    jack_pin: float = 2.0
    insertion: float = 10.1
    plug_length: float = 11
    # Headerless ESP32-DevKitC V4. The antenna points to +Y.
    esp_x: float = 75
    esp_y: float = 9
    esp_z: float = 12
    esp_w: float = 27.94
    esp_l: float = 48.26
    esp_row_pitch: float = 25.4
    board: float = 1.6
    reader_w: float = 42.7
    reader_d: float = 40.4
    reader_hole_d: float = 5
    reader_pin_d: float = 4.4
    reader_shift: float = 5
    reader_clear: float = 0.6
    # Face-up cassette and its drop pocket.
    tape_y: float = 24
    tape_w: float = 106
    tape_d: float = 66
    tape_h: float = 16
    tape_r: float = 9
    tape_round: float = 2.6
    sticker_d: float = 25
    sticker_clearance: float = 1
    sticker_depth: float = 1
    sticker_thickness: float = 0.4
    sticker_skin: float = 2
    frame: float = 4
    # The picture lives sealed in a laminating pouch (86 x 54 mm outer,
    # 2 x 125 micron); the recess is the pouch plus 0.5 mm per side.
    window_w: float = 87
    window_d: float = 55
    window_y: float = 0
    pouch_clear: float = 0.5
    # Top-loaded recess: picture + film drop in from above and clamp under noses.
    recess_depth: float = 1.0
    nose_len: float = 12.0

    lens: float = 1.5
    pane_clear: float = 0.1
    pane_margin: float = 0.3
    # 120-150 g/m² card. The space under the pane and both side openings share one height.
    card: float = 0.2
    card_gap: float = 0.4
    card_w: float = 40
    port_w: float = 12
    # Printed TPU wiper: a slanted lip presses the card onto the core near its exit.
    wiper_x: float = 49.5
    wiper_groove: float = 2.6
    wiper_lip: float = 0.5
    wiper_press: float = 0.1
    # Glued joint: a frame tongue in a core groove, with glue on its walls and floor.
    groove_inset: float = 1.9
    groove_w: float = 2.0
    groove_depth: float = 2.8
    tongue_clear: float = 0.2
    tongue_h: float = 2.4
    shoe: float = 3.2
    shoe_y: float = -25
    shoe_w: float = 68
    shoe_d: float = 11
    # The separate shoe sinks this far into a matching pocket in the bottom.
    shoe_tenon: float = 2.0
    relief: float = 0.6
    sink: float = 8.8
    gap: float = 0.8
    lead: float = 2.4
    guide_gap: float = 0.4
    guide_lead: float = 2
    # (offset from cassette centre, contact length) on each short side.
    guides: tuple = ((-23, 4), (18, 7))
    scoop: float = 13
    scoop_width: float = 44
    scoop_blend: float = 11
    border: float = 5
    flange: float = 3
    liner_gap: float = 0.35
    liner_floor: float = 2
    rib: float = 2.4
    pier_arm: float = 30
    floor_clearance: float = 0.3
    bow_span: float = 26
    bow_wall: float = 2
    bow_slot: float = 1.8
    bulge: float = 1.25
    cam_half: float = 2.6
    detent_z: float = 4.4
    detent_y: float = -7
    # Closed, pill-ended flutes on each side.
    flute_x: float = 76.5
    flute_depth: float = 2.4
    flute_width: float = 3.2
    flute_pitch: float = 5.6
    flute_lengths: tuple = (12, 19, 23, 25, 26, 26, 26, 25, 23, 19, 12)
    # Four MX switches support each loose cap. A mask bypasses overload into the plinth.
    key_y: float = -51.6
    key_step: float = 58
    skip_w: float = 36
    play_w: float = 48
    key_d: float = 34
    key_r: float = 10
    key_clearance: float = 0.55
    key_lip: float = 3
    key_base: float = 2.4
    key_proud: float = 5
    play_extra: float = 1.6
    key_round: float = 3.4
    travel: float = 3
    preload: float = 0.2
    stop_step: float = 0.2
    actuation: float = 2.0
    mx_y: float = 10.5
    mx_rest: float = 10.2
    mx_housing: float = 6.6
    mx_square: float = 14.1
    plate: float = 1.6
    module_depth: float = 40
    module_r: float = 4.4
    screw_y: float = 13
    button_d: float = 6
    button_flange: float = 1.6
    seat_stroke: float = 2.6
    trench_gap: float = 0.4

    @property
    def contacts(self):
        # The shoe stops above the trench floor. Its button needs that extra reach.
        return {
            "left": (-38, self.tape_y + 11, self.seat, self.seat_stroke),
            "right": (38, self.tape_y + 11, self.seat, self.seat_stroke),
            "shoe": (
                0,
                self.tape_y + self.shoe_y,
                self.seat - self.shoe - self.trench_gap,
                self.seat_stroke,
            ),
        }

    # Optional Play/Pause bench trial. Keep the four contact pads and outer flange.
    strip_length: float = 14
    strip_width: float = 12
    strip_height: float = 5  # Includes solder and insulation.
    strip_gap: float = 2
    rail_x: float = 7
    rail_width: float = 2.4
    rail_height: float = 1.4
    wire_width: float = 4.5
    wire_height: float = 2.8
    wire_x: float = 4.5
    lead_diameter: float = 1.2
    harness_y: float = -29
    diffuser_thickness: float = 1
    # 1.2 mm of red over a 0.6 mm black layer. Black also lines the well and the flange edge.
    diffuser_inset: float = 1.8
    liner_top: float = 0.6
    liner_wall: float = 0.8

    @property
    def table(self):
        return self.mat_recess - self.mat

    @property
    def mat_strips(self):
        # Recess centre and size. Each covers one pair of shell screws. The ends
        # stop short of the corner rounds.
        sides = [(x, 0, 16, 120) for x in (-85, 85)]
        ends = [(0, y, 84, 16) for y in (-70.5, 70.5)]
        return sides + ends

    def switch_x(self, x):
        return 12 if x else 16

    def module_w(self, x):
        return 46 if x else 56

    @property
    def plate_z(self):
        return self.key_bottom - self.mx_rest + self.preload

    @property
    def reader_y(self):
        return self.tape_y + self.reader_shift

    @property
    def reader_z(self):
        return self.seat - self.liner_floor - self.reader_clear - self.board

    @property
    def reader_holes(self):
        # Looking down through the antenna side mirrors the component-side drawing.
        return [(s * 13.9, self.reader_y + s * 12.6) for s in (-1, 1)]

    @property
    def pier_x(self):
        return self.tape_w / 2 + self.gap + 1.6

    @property
    def pier_ends(self):
        # Inner tips of the four horizontal arms, with the direction towards the rear.
        return [
            (side * (self.pier_x + 1 - self.pier_arm), self.tape_y + offset, end)
            for side in (-1, 1)
            for end, offset in ((-1, -13), (1, 25))
        ]

    @property
    def seat(self):
        return self.height - self.sink

    @property
    def keys(self):
        return {"previous": -self.key_step, "play_pause": 0, "next": self.key_step}

    @property
    def key_bottom(self):
        return self.height - self.skin - self.key_base

    @property
    def pause(self):
        # The cassette prints bottom-down without its shoe; the sticker lies
        # on the floor skin, so the pause sits just above the skin top.
        return self.sticker_skin + 0.05


SIZE = Deck()
# Some PN532 V3 sellers specify smaller mounting holes on the same board outline.
SMALL_HOLES = Deck(reader_hole_d=3, reader_pin_d=2.5)
