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
    reader_screw_len: float = 16.0
    # The well floor's fork reaches down past the jack body to this height.
    # Headerless ESP32-DevKitC V4. The antenna points to +Y.
    esp_x: float = 75
    esp_y: float = 9
    esp_z: float = 12
    esp_w: float = 27.94
    esp_l: float = 48.26
    esp_row_pitch: float = 25.4
    board: float = 1.6
    # The cover's ribs stop just above the PCB so that they never hold the seam open.
    esp_gap: float = 0.2
    reader_w: float = 42.7
    reader_d: float = 40.4
    reader_hole_d: float = 5
    # Some PN532 V3 sellers specify 3 mm holes on the same outline, so the pins fit
    # those. A board with 5 mm holes can shift and turn on them. The reader shift keeps
    # it clear of the shoe trench even then, so the floor always seats.
    reader_shift: float = 19
    sticker_shift: float = 15
    reader_clear: float = 0.6
    usb_x: float = 0.0  # back-wall centre: the cable clamps between tray and cover
    usb_rib_w: float = 3.0
    usb_rib_proud: float = 2.5
    usb_slot_w: float = 20.4
    usb_chan_d: float = 4.6
    usb_nose_w: float = 19.6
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
    shoe: float = 9
    shoe_y: float = -13.5
    shoe_w: float = 78
    shoe_d: float = 16
    shoe_lead: float = 2
    shoe_clear: float = 0.5
    trench_lead: float = 1.4
    # The separate shoe sinks this far into a matching pocket in the bottom.
    shoe_tenon: float = 2.0
    # Rigid posts on the tray stop an upside-down cassette. They pass through the
    # floor and sit in two notches in the cassette's front edge.
    stop_x: float = 40
    stop_y: float = -30.8
    stop_w: float = 6.8
    stop_d: float = 5.4
    stop_h: float = 4.2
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
    # Four MX switches support each loose cap. The deck takes overload into the plinths.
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
    # Plug-on cap: cross-socket clearance on the stem, socket depth and the
    # gap between the finger ring and the housing top at full press.
    socket_clear: float = 0.2
    socket_depth: float = 1.8
    cap_gap: float = 0.0
    # Drops the seat switch below the deck slab so a snap skirt can sit in
    # the gap and retain the button under the slab (review PR #13).
    seat_drop: float = 3.0
    button_flange: float = 1.6
    seat_stroke: float = 2.2
    trench_gap: float = 0.4

    @property
    def contact_y(self):
        # Keep the button on the flat sole, close to the cassette centre.
        return self.tape_y + self.shoe_y + 1.5

    @property
    def trench_z(self):
        return self.seat - self.shoe - self.trench_gap

    # Optional Play/Pause bench trial. Keep the four contact pads and outer flange.
    # 3-LED Lichttaste (spec 2026-12-24): the LEDs move with the cap in a
    # strip-negative pocket and are inserted from below after the print.
    led_strip_w: float = 22
    led_strip_d: float = 12
    led_strip_t: float = 0.3
    led_h: float = 1.5
    led_pitch: float = 7
    pocket_clear: float = 0.4
    aperture_w: float = 20
    aperture_d: float = 6
    seat_depth: float = 1
    strip_gap: float = 2  # Optical gap: LED tops under the diffuser underside.
    wire_width: float = 4.5
    # Height below the sloping roof. The channel is open towards the bed.
    wire_height: float = 1.6
    wire_slot: float = 2.8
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
            for end, offset in ((-1, 4), (1, 25))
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
        # The cassette prints bottom-down without its shoe. Pause once the pocket
        # walls are complete: a tag laid on the bare skin would stand proud of the
        # next layer, in the path of the nozzle.
        return self.sticker_skin + self.sticker_depth + 0.05


SIZE = Deck()
