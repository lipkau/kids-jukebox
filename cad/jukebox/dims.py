"""Every dimension of concept A, in millimetres.

Axes: X runs left to right as she faces the box, centred on 0. Y runs from the front of the key bed
(0) to the back. Z runs up from the underside of the base (0); the rubber sole hangs below it.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Dims:
    # --- Card: ISO ID-1. Bare PVC cards are 0.76 mm, laminated ones up to about 1.5 mm.
    card_length: float = 85.6
    card_height: float = 54.0
    card_min_thickness: float = 0.76
    card_max_thickness: float = 1.5
    # How far the card sticks out of the top. Kept short so the card's centre, where a small tag
    # sits, stays close to the reader's centre; the finger notch makes up the grip.
    card_protrusion: float = 12.0
    # A notch through the frame's top bar in front of the card, for her thumb.
    finger_notch_width: float = 24.0

    # --- Card pocket
    pocket_side_clearance: float = 0.8  # each end of the card
    pocket_face_clearance: float = 0.5  # each face of the thickest card
    # The side walls carry the grooves the pocket's back wall slides up into.
    pocket_side_wall: float = 3.2
    # The pocket's back wall is its own part, the reader carrier: printed flat, it needs no bridge.
    # Thin, so the antenna sits close to the card.
    pocket_back_wall: float = 1.2
    carrier_groove_clearance: float = 0.2
    # The frame around the window. Thicker than the shell wall so the slot clears the rounded
    # front edge of the top by a flat land.
    window_frame_thickness: float = 6.0
    # The window frame covers this much of the card's ends and bottom edge.
    window_overlap: float = 4.0
    window_edge_radius: float = 1.5
    # Below the funnel, the frame keeps this much material above the window.
    window_top_margin: float = 2.0
    # The funnel tapers from the top surface to the slot over this depth.
    funnel_depth: float = 4.0
    funnel_back: float = 4.0  # at the ends only: the reader sits right behind the middle
    funnel_front: float = 1.0
    funnel_ends: float = 4.0
    # Material under the funnel's ends.
    collar_floor: float = 1.0
    # The card rests on ribs; crumbs fall between them, down the chute and out of the base.
    ledge_rib_width: float = 2.0
    ledge_rib_pitch: float = 10.0
    ledge_rib_height: float = 2.0

    # --- Shell
    width: float = 130.0
    height: float = 80.0  # top surface, without the handle
    depth: float = 120.0
    wall: float = 2.4
    # The base covers the whole footprint; the walls stand on it.
    base_thickness: float = 4.0
    # The front part's top strip runs this far back from the window face.
    top_strip_depth: float = 20.0
    edge_radius: float = 4.0
    corner_radius: float = 8.0
    # Lips that reach from one part into the next across a seam, so the seam cannot open or shift.
    lip_thickness: float = 1.2
    lip_length: float = 4.0
    lip_clearance: float = 0.2

    # --- Rubber sole: one TPU sheet over the whole underside, stuck on. It covers every screw and
    # is too big to swallow, where separate feet would be small parts.
    sole_thickness: float = 1.5
    sole_inset: float = 1.0

    # --- Key bed: the step in front, holding Previous and Next.
    step_depth: float = 50.0
    step_height: float = 35.0
    key_diameter: float = 30.0
    key_hole_clearance: float = 0.6  # radial
    key_spacing: float = 56.0  # centre to centre
    key_proud: float = 3.0  # above the key bed top
    key_symbol_height: float = 0.8
    # The key plate: one printed part, both keys on tongues that flex at their back edge. Flat
    # underneath, so it prints without supports; print it in translucent PETG so the status light
    # shows through its lens.
    key_plate_thickness: float = 1.6
    key_tongue_width: float = 36.0
    key_slot_width: float = 1.2  # the cut that frees each tongue
    key_slot_root_diameter: float = 2.4  # a round end, so the flexing tongue does not crack there
    # A stop under each tongue's free end, measured there. The cap centre, halfway along the
    # tongue, moves half as far.
    key_stop_gap: float = 1.4
    switch_gap: float = 0.3  # between the tongue and the switch at rest
    # Below the key plate, a spacer frame stands on the switch board and holds the plate up against
    # the key bed top.
    spacer_wall: float = 2.0
    light_diameter: float = 10.0
    pillar_diameter: float = 6.0

    # --- Tactile switches: 12 x 12 mm, 7.3 mm tall with the plunger. Verify against your part.
    switch_size: float = 12.0
    switch_height: float = 7.3
    switch_travel: float = 0.25
    switch_board_thickness: float = 1.6
    # --- Status light: a WS2812B-style RGB LED on the switch board, under the lens.
    led_size: float = 5.0
    led_height: float = 1.6

    # --- NFC reader: Elechouse PN532 V3 module. Verify against your part.
    reader_width: float = 42.7
    reader_height: float = 40.4
    reader_thickness: float = 1.6
    reader_component_height: float = 3.5  # on the back, away from the card
    reader_header_length: float = 22.0  # pins and Dupont housings below the board
    reader_top_clearance: float = 0.5
    reader_rail_wall: float = 1.2
    reader_rail_depth: float = 3.0  # how far the rail lips cover the board edge
    reader_clearance: float = 0.3

    # --- ESP32: ESP32-C3 SuperMini. Verify against your part.
    esp_length: float = 22.5
    esp_width: float = 18.0
    esp_thickness: float = 1.2
    esp_component_height: float = 3.2  # the USB-C socket is the tallest part
    esp_socket_width: float = 9.0
    esp_standoff: float = 2.5  # room under the board for solder joints and the plug
    esp_cradle_wall: float = 1.6
    esp_x: float = 30.0
    esp_usb_y: float = 88.0  # the board's USB end; the plug runs back from here
    usb_plug_length: float = 16.0  # plug and its strain boot
    usb_plug_height: float = 7.0
    usb_plug_width: float = 12.0

    # --- Power cable: clamped between a saddle on the base and a screwed bar, so a pull drags
    # the box and never reaches the plug.
    cable_diameter: float = 4.0
    cable_squeeze: float = 0.4  # the clamp's bore is this much smaller than the cable
    cable_clamp_length: float = 8.0
    cable_clamp_width: float = 20.0
    cable_clamp_height: float = 5.0

    # --- Weight: steel in a tray at the back of the base, far from the antenna, under a lid.
    weight_length: float = 40.0
    weight_depth: float = 35.0
    weight_height: float = 10.0
    weight_tray_wall: float = 1.6
    weight_lid_thickness: float = 2.0
    weight_x: float = -28.0  # centre; left of the cable and the ESP32, clear of the back boss
    weight_back_gap: float = 4.0  # from the inside of the back wall

    # --- Fasteners
    screw_diameter: float = 2.5  # M2.5 self-tapping into printed bosses
    screw_length: float = 10.0
    screw_head_diameter: float = 5.0
    screw_head_height: float = 1.6
    boss_diameter: float = 7.0
    boss_inset: float = 7.0  # boss centre from the outer wall faces

    # --- Handle: solid, indented, no gap a hand fits through.
    handle_width: float = 100.0
    handle_depth: float = 18.0
    handle_height: float = 14.0
    handle_recess_width: float = 76.0
    handle_recess_height: float = 8.0
    handle_recess_depth: float = 8.0

    # --- Child safety limits (small-parts cylinder, 16 CFR 1501).
    small_parts_diameter: float = 31.7
    small_parts_depth: float = 57.0
    # No metal closer than this to the reader's antenna.
    metal_keepout: float = 20.0

    # ---------------------------------------------------------------- derived positions

    @property
    def pocket_gap(self) -> float:
        return self.card_max_thickness + 2 * self.pocket_face_clearance

    @property
    def pocket_inner_width(self) -> float:
        return self.card_length + 2 * self.pocket_side_clearance

    @property
    def window_face_y(self) -> float:
        """The front face of the window frame."""
        return self.step_depth

    @property
    def pocket_front_y(self) -> float:
        return self.window_face_y + self.window_frame_thickness

    @property
    def pocket_back_y(self) -> float:
        return self.pocket_front_y + self.pocket_gap

    @property
    def reader_front_y(self) -> float:
        return self.pocket_back_y + self.pocket_back_wall

    @property
    def card_bottom_z(self) -> float:
        return self.height + self.card_protrusion - self.card_height

    @property
    def ledge_z(self) -> float:
        """Top of the ledge ribs: the card rests here."""
        return self.card_bottom_z

    @property
    def window_bottom_z(self) -> float:
        return self.card_bottom_z + self.window_overlap

    @property
    def window_top_z(self) -> float:
        return self.height - self.funnel_depth - self.window_top_margin

    @property
    def window_width(self) -> float:
        return self.card_length - 2 * self.window_overlap

    @property
    def under_top_z(self) -> float:
        return self.height - self.wall

    @property
    def reader_top_z(self) -> float:
        return self.under_top_z - self.reader_top_clearance

    @property
    def reader_bottom_z(self) -> float:
        return self.reader_top_z - self.reader_height

    @property
    def rail_half_width(self) -> float:
        """Half the width the reader and its rails take up behind the pocket."""
        return self.reader_width / 2 + self.reader_clearance + self.reader_rail_wall

    @property
    def key_y(self) -> float:
        return self.step_depth / 2

    @property
    def key_xs(self) -> tuple[float, float]:
        """Previous on the left, Next on the right."""
        return (-self.key_spacing / 2, self.key_spacing / 2)

    @property
    def key_plate_top_z(self) -> float:
        return self.step_height - self.wall

    @property
    def key_plate_bottom_z(self) -> float:
        return self.key_plate_top_z - self.key_plate_thickness

    @property
    def switch_board_top_z(self) -> float:
        return self.key_plate_bottom_z - self.switch_gap - self.switch_height

    @property
    def key_plate_half_width(self) -> float:
        return self.key_spacing / 2 + self.key_tongue_width / 2 + self.key_slot_width + 4.0

    @property
    def key_plate_y(self) -> tuple[float, float]:
        return (self.wall + 0.5, self.step_depth - 1.0)

    @property
    def key_hinge_y(self) -> float:
        return self.key_y + self.key_tongue_width / 2

    @property
    def key_tongue_front_y(self) -> float:
        return self.key_y - self.key_tongue_width / 2

    @property
    def pillar_ys(self) -> tuple[float, float]:
        """Pillars at X = 0, between the keys, in front of and behind the light. The back one stays
        far enough forward that its screw keeps clear of the antenna."""
        return (9.0, 36.0)

    @property
    def body_front_y(self) -> float:
        """Where the body meets the front part."""
        return self.window_face_y + self.top_strip_depth

    @property
    def back_inner_y(self) -> float:
        return self.depth - self.wall

    @property
    def esp_board_z(self) -> float:
        return self.base_thickness + self.esp_standoff

    @property
    def cable_z(self) -> float:
        """The cable's centre line, level with the USB socket."""
        return self.esp_board_z + self.esp_thickness + self.esp_component_height / 2

    @property
    def boss_positions(self) -> dict[str, list[tuple[float, float]]]:
        """Screw bosses, by the part that carries them. Screws go up through the base."""
        x = self.width / 2 - self.boss_inset
        return {
            "key_bed": [(-x, self.boss_inset), (x, self.boss_inset)],
            "front": [
                (-x, self.window_face_y + self.top_strip_depth / 2),
                (x, self.window_face_y + self.top_strip_depth / 2),
            ],
            "body": [(-x, self.depth - self.boss_inset), (x, self.depth - self.boss_inset)],
        }


DIMS = Dims()
