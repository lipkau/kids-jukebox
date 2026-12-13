"""Every dimension of concept A, in millimetres.

Axes: X runs left to right as she faces the box, centred on 0. Y runs from the front of the player
(0) to the back. Z runs up from the underside of the base (0); the rubber sole hangs below it.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Dims:
    cassette_x: float = 54
    cassette_width: float = 100
    cassette_height: float = 70
    cassette_depth: float = 14
    cassette_radius: float = 5
    rim_radius: float = 1
    back_skin: float = 1.6
    tag_diameter: float = 25
    tag_thickness: float = 0.4
    tag_allowance: float = 0.2
    label_width: float = 80
    label_height: float = 30
    label_bottom: float = 21
    relief: float = 0.6
    reel_offset: float = 22
    reel_z: float = 12
    reel_diameter: float = 14
    tape_window: float = 21
    grip_pitch: float = 3
    shoe_width: float = 66
    shoe_height: float = 4
    cassette_protrusion: float = 12
    finger_notch_width: float = 38
    grille_radius: float = 40
    grille_pitch: float = 5
    grille_slot: float = 3
    grille_depth: float = 1
    grille_z: float = 51

    # --- Cassette pocket
    pocket_side_clearance: float = 0.8  # each end of the cassette
    pocket_face_clearance: float = 0.5  # each face of the cassette
    # The side walls carry the grooves the pocket's back wall slides up into.
    pocket_side_wall: float = 3.2
    # The pocket's back wall is its own part, the reader carrier: printed flat, it needs no bridge.
    # Thin, so the antenna sits close to the cassette.
    pocket_back_wall: float = 1.2
    carrier_groove_clearance: float = 0.2
    # The frame around the window. Thicker than the shell wall so the slot clears the rounded
    # front edge of the top by a flat land.
    window_frame_thickness: float = 6.0
    # The window frame covers this much of the cassette's ends and bottom edge.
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
    # The cassette rests on ribs; crumbs fall between them, down the chute and out of the base.
    ledge_rib_width: float = 2.0
    ledge_rib_pitch: float = 10.0
    ledge_rib_height: float = 2.0

    # --- Shell
    width: float = 228.0
    height: float = 100.0  # top surface, without the handle
    depth: float = 68.0
    wall: float = 2.4
    # The base covers the whole footprint; the walls stand on it.
    base_thickness: float = 4.0
    # The front part's top strip runs this far back from the window face.
    top_strip_depth: float = 34.0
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

    deck_x: float = -55
    deck_margin: float = 3
    key_depth: float = 25
    key_radius: float = 4
    arch_radius: float = 30
    key_width: float = 30.0
    key_hole_clearance: float = 0.6
    key_spacing: float = 53.0  # centre to centre
    key_proud: float = 5.0  # above the key bed top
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
    reader_component_height: float = 3.5  # on the back, away from the cassette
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
    esp_x: float = -18.0
    esp_usb_y: float = 36.0  # the board's USB end; the plug runs back from here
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
    weight_x: float = -67.0  # centre; left of the cable and the ESP32, clear of the back boss
    weight_back_gap: float = 4.0  # from the inside of the back wall

    # --- Fasteners
    screw_diameter: float = 2.5  # M2.5 self-tapping into printed bosses
    screw_length: float = 10.0
    screw_head_diameter: float = 5.0
    screw_head_height: float = 1.6
    boss_diameter: float = 7.0
    boss_inset: float = 7.0  # boss centre from the outer wall faces

    # --- Handle: solid, indented, no gap a hand fits through.
    handle_width: float = 210.0
    handle_depth: float = 14.0
    handle_height: float = 36.0
    handle_recess_width: float = 182.0
    handle_recess_height: float = 23.0
    handle_recess_depth: float = 8.0

    # --- Child safety limits (small-parts cylinder, 16 CFR 1501).
    small_parts_diameter: float = 31.7
    small_parts_depth: float = 57.0
    # No metal closer than this to the reader's antenna.
    metal_keepout: float = 20.0

    # ---------------------------------------------------------------- derived positions

    @property
    def cassette_back_y(self) -> float:
        return self.pocket_back_y - self.pocket_face_clearance

    @property
    def cassette_front_y(self) -> float:
        return self.cassette_back_y - self.cassette_depth

    @property
    def tag_z(self) -> float:
        return (self.reader_top_z + self.reader_bottom_z) / 2

    @property
    def pocket_gap(self) -> float:
        return self.cassette_depth + 2 * self.pocket_face_clearance

    @property
    def pocket_inner_width(self) -> float:
        return self.cassette_width + 2 * self.pocket_side_clearance

    @property
    def window_face_y(self) -> float:
        """The front face of the window frame."""
        return 0.0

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
    def cassette_bottom_z(self) -> float:
        return self.height + self.cassette_protrusion - self.cassette_height

    @property
    def ledge_z(self) -> float:
        """Top of the ledge ribs: the cassette rests here."""
        return self.cassette_bottom_z

    @property
    def window_bottom_z(self) -> float:
        return self.cassette_bottom_z + self.window_overlap

    @property
    def window_top_z(self) -> float:
        return self.height - self.funnel_depth - self.window_top_margin

    @property
    def window_width(self) -> float:
        return self.cassette_width - 2 * self.window_overlap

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
        return 28.0

    @property
    def key_xs(self) -> tuple[float, float]:
        """Previous on the left, Next on the right."""
        return (-self.key_spacing / 2, self.key_spacing / 2)

    @property
    def key_plate_top_z(self) -> float:
        return self.height - 2 * self.wall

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
        return (5.0, 51.0)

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
        return (13.0, 43.0)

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
            "front": [(-x, self.boss_inset), (x, self.boss_inset)],
            "body": [(-x, self.depth - self.boss_inset), (x, self.depth - self.boss_inset)],
        }


DIMS = Dims()
