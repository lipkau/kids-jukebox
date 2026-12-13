"""Every dimension of concept A, in millimetres.

Axes: X runs left to right as she faces the box, centred on 0. Y runs from the front of the key bed
(0) to the back. Z runs up from the table (0).
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Dims:
    # --- Card: ISO ID-1. Bare PVC cards are 0.76 mm, laminated ones up to about 1.5 mm.
    card_length: float = 85.6
    card_height: float = 54.0
    card_min_thickness: float = 0.76
    card_max_thickness: float = 1.5
    # How far the card sticks out of the top, for small fingers to pull it.
    card_protrusion: float = 18.0

    # --- Card pocket
    pocket_side_clearance: float = 0.8  # each end of the card
    pocket_face_clearance: float = 0.5  # each face of the thickest card
    pocket_side_wall: float = 1.6
    # Between the card and the reader. Thin, so the antenna sits close to the card.
    pocket_back_wall: float = 1.2
    # The window frame covers this much of the card's ends and bottom edge.
    window_overlap: float = 4.0
    # Below the funnel, the frame keeps this much material above the window.
    window_top_margin: float = 2.0
    # The funnel tapers from the top surface to the slot over this depth.
    funnel_depth: float = 4.0
    funnel_back: float = 4.0  # 45 degrees at the back, away from the picture
    funnel_front: float = 1.0  # limited by the front wall
    funnel_ends: float = 4.0
    # Material under the funnel; the reader stops against it.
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
    top_strip_depth: float = 16.0
    edge_radius: float = 4.0
    corner_radius: float = 8.0

    # --- Key bed: the step in front, holding Previous and Next.
    step_depth: float = 50.0
    step_height: float = 35.0
    key_diameter: float = 30.0
    key_hole_clearance: float = 0.6  # radial
    key_spacing: float = 56.0  # centre to centre
    key_proud: float = 3.0  # above the key bed top
    key_symbol_height: float = 0.8
    # The key plate: one printed part, both keys on flexing tongues.
    key_plate_thickness: float = 1.6
    key_tongue_width: float = 36.0
    key_slot_width: float = 1.2  # the cut that frees each tongue
    key_travel: float = 1.5
    key_plunger_diameter: float = 5.0
    key_plunger_gap: float = 0.3  # between the plunger and the switch at rest
    key_plunger_length: float = 3.0
    # Legs under the key plate stand on the switch board and press the plate up against the key
    # bed top, so the plate needs no screws of its own.
    key_plate_leg_diameter: float = 4.0
    # Pillars from the key bed top carry the switch board and locate the key plate.
    switch_pillar_diameter: float = 6.0

    # --- Tactile switches: 12 x 12 mm, 7.3 mm tall with the plunger. Verify against your part.
    switch_size: float = 12.0
    switch_height: float = 7.3
    switch_board_thickness: float = 1.6
    switch_board_depth: float = 24.0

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
    esp_cradle_wall: float = 1.6
    esp_cradle_height: float = 4.0
    esp_x: float = 30.0
    esp_usb_y: float = 84.5  # the board's USB end; the plug runs back from here
    usb_plug_length: float = 16.0  # plug and its strain boot

    # --- Power cable: strain relief posts the cable weaves around before the plug.
    cable_diameter: float = 4.0
    # Posts the cable weaves between, left and right of its line, so a pull drags the box.
    cable_post_diameter: float = 5.0
    cable_post_offset: float = 3.0
    cable_post_height: float = 9.0

    # --- Weight: steel in a tray at the back of the base, far from the antenna.
    weight_length: float = 40.0
    weight_depth: float = 35.0
    weight_height: float = 10.0
    weight_tray_wall: float = 1.6
    weight_x: float = -28.0  # centre; left of the cable and the ESP32, clear of the back boss
    weight_back_gap: float = 4.0  # from the inside of the back wall

    # --- Fasteners and feet
    screw_diameter: float = 2.5  # M2.5 self-tapping into printed bosses
    screw_length: float = 10.0
    boss_diameter: float = 7.0
    boss_inset: float = 7.0  # boss centre from the outer wall faces
    # Each screw head hides under a stick-on rubber foot.
    screw_head_diameter: float = 5.0
    screw_head_height: float = 1.6
    foot_diameter: float = 10.0
    foot_recess: float = 0.8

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
        """The front face of the window plate."""
        return self.step_depth

    @property
    def pocket_front_y(self) -> float:
        return self.window_face_y + self.wall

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
    def reader_top_z(self) -> float:
        # Under the funnel collar, which sits behind the slot.
        return self.height - self.funnel_depth - self.collar_floor - self.reader_top_clearance

    @property
    def reader_bottom_z(self) -> float:
        return self.reader_top_z - self.reader_height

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
    def switch_board_top_z(self) -> float:
        plunger_bottom = self.key_plate_top_z - self.key_plate_thickness - self.key_plunger_length
        return plunger_bottom - self.key_plunger_gap - self.switch_height

    @property
    def inner_half_width(self) -> float:
        return self.width / 2 - self.wall

    @property
    def body_front_y(self) -> float:
        """Where the body meets the front part."""
        return self.window_face_y + self.top_strip_depth

    @property
    def back_inner_y(self) -> float:
        return self.depth - self.wall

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
