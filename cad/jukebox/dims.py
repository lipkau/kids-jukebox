"""Every dimension of concept A, in millimetres.

Axes: X runs left to right as she faces the player, centred on 0. Y runs from the front face (0)
to the back. Z runs up from the underside of the base (0); the rubber sole hangs below it.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Dims:
    # --- Player shell: a soft, chunky box.
    width: float = 240.0
    height: float = 112.0  # the top surface, without the handle
    depth: float = 64.0
    wall: float = 2.4
    base_thickness: float = 4.0
    # Rounded edges that still print without supports. The front prints face down and the back
    # cover back down, so where an edge meets the print bed it turns into a 45° bevel before it
    # rounds over: seen from above, the corners; seen from the side, the top edges.
    corner_radius: float = 16.0
    corner_bevel: float = 10.0
    edge_radius: float = 7.0
    edge_bevel: float = 4.5
    bed_radius: float = 1.5  # where a bevel meets the face on the bed
    # The front reaches back to here; the back cover starts here.
    seam_y: float = 46.0
    # Lips reach from the back cover into the front, so the seam cannot open or shift.
    lip_thickness: float = 1.2
    lip_length: float = 4.0
    lip_clearance: float = 0.2

    # --- Rubber sole: one TPU sheet over the whole underside, stuck on (ADR 0006).
    sole_thickness: float = 1.6
    sole_inset: float = 1.0

    # --- Cassette: a chunky body with a thick lip along its top edge, like a real cassette's.
    # The lip is the grip, and it only fits above the slot, so the cassette goes in lip up.
    cassette_width: float = 100.0
    cassette_body_height: float = 64.0  # below the lip
    cassette_thickness: float = 12.0
    lip_height: float = 12.0
    lip_back: float = 4.0  # how far the lip stands out behind the body
    cassette_radius: float = 5.0
    cassette_edge_radius: float = 1.0
    cassette_skin: float = 1.6  # face and walls
    # The back snaps into a rebate in the shell for good: hooks on the back spring into grooves
    # inside the walls, where nothing can reach to release them.
    back_thickness: float = 1.6
    back_rim: float = 0.8  # the shell wall left outside the rebate
    back_clearance: float = 0.2
    hook_width: float = 8.0
    hook_thickness: float = 1.2
    hook_length: float = 8.0
    hook_gap: float = 0.2  # between the straight hook and the wall it lies along
    hook_barb: float = 0.5  # how far the barb stands out from the hook
    barb_ramp: float = 1.2  # the lead-in, from the tip
    barb_land: float = 0.8  # flat, between the ramp and the square catch
    groove_clearance: float = 0.2
    hook_pad: float = 2.0  # the wall is thickened here, so the groove leaves it strong
    # The face details are recessed, so the shell prints face down. Print the first `relief` in a
    # second colour and the details show in the shell's colour.
    relief: float = 0.8
    label_width: float = 82.0
    label_height: float = 28.0
    label_bottom: float = 24.0  # from the cassette's bottom edge
    reel_z: float = 13.5
    reel_offset: float = 24.0
    reel_diameter: float = 15.0
    tape_window: float = 22.0
    shoe_width: float = 64.0  # the trapezoid along the bottom edge
    shoe_height: float = 4.6
    shoe_bottom: float = 2.2  # bed land beyond the 1 mm face round
    # NTAG213/215, 25 mm round. A ring on the back's inside holds it; a tube from the face stops
    # it lifting out of the ring.
    tag_diameter: float = 25.0
    tag_thickness: float = 0.4
    tag_clearance: float = 0.2
    tag_ring_wall: float = 1.2
    tag_ring_height: float = 1.4
    presser_diameter: float = 22.0
    # The lip floats this far above the player's top, so the cassette rests on its bottom edge.
    lip_float: float = 1.0

    # --- Cassette window and pocket
    cassette_x: float = 46.0  # the pocket's centre line
    pocket_side_clearance: float = 0.8
    pocket_face_clearance: float = 0.5
    pocket_side_wall: float = 3.2
    pocket_back_wall: float = 1.2  # the reader carrier, between the cassette and the antenna
    carrier_groove_clearance: float = 0.2
    # The frame in front of the slot: deeper than the top edge's bevel, so a flat land remains.
    window_frame_thickness: float = 9.5
    window_overlap: float = 4.0
    window_edge_radius: float = 2.0
    window_top_gap: float = 12.0  # from the top surface
    funnel_depth: float = 3.0
    funnel_front: float = 0.8
    funnel_ends: float = 2.5
    ledge_rib_width: float = 2.0
    ledge_rib_pitch: float = 10.0
    ledge_rib_height: float = 2.0

    # --- Colour. The front prints face down, so its coloured shapes are inlays as deep as its
    # first layers; the slicer gives them their colour.
    inlay_depth: float = 0.8
    bezel_width: float = 5.0  # round the window
    bezel_radius: float = 8.0
    # Speaker: a dark disc dotted with blind holes, in a light ring. Decoration only.
    grille_radius: float = 36.0
    grille_ring: float = 4.0
    dot_diameter: float = 3.6
    dot_pitch: float = 6.0
    dot_depth: float = 1.6  # through the disc's colour into the shell's

    # --- Keys on top: Previous, Play/Pause, Next, like a tape deck's. One plate carries all three
    # on tongues that flex at their back edge. Print it in translucent PETG: the status light shines
    # up through the Play key. The symbols are the plate's last layers, in another colour.
    deck_x: float = -61.0  # the Play key's centre
    key_y: float = 29.0
    key_width: float = 27.0
    key_depth: float = 24.0
    key_radius: float = 6.0
    key_pitch: float = 32.0
    key_proud: float = 5.0
    key_round: float = 3.0  # the caps' top edges
    key_hole_clearance: float = 0.6
    key_symbol_height: float = 1.0
    key_plate_thickness: float = 1.6
    key_tongue_width: float = 29.0
    key_tongue_length: float = 30.0
    key_slot_width: float = 1.5
    key_slot_root_diameter: float = 1.5
    key_plate_frame: float = 2.0
    key_stop_gap: float = 1.6  # under each tongue's free end
    switch_gap: float = 0.3
    spacer_wall: float = 2.0
    key_tray_front_y: float = 5.0  # clear of the bevelled corners
    # Screws through the printed switch tray into fins on the front wall.
    hanger_width: float = 6.0
    hanger_y: float = 8.5  # the screw's centre

    # Omron B3F-4050, pp. 2, 3, 6 (without ground terminal)
    # https://omronfs.omron.com/en_US/ecb/products/pdf/en-b3f.pdf
    switch_case_height: float = 3.5
    switch_stem: float = 3.8
    switch_base_diameter: float = 7.1
    switch_shoulder: float = 4.3
    locator_pitch: float = 9.0
    locator_diameter: float = 1.6
    locator_length: float = 1.0
    lead_pitch: float = 5.0
    lead_span: float = 12.5
    lead_length: float = 3.5
    lead_width: float = 0.9
    lead_gauge: float = 0.3
    switch_clearance: float = 0.4
    lead_slot: float = 2.4
    seat_wall: float = 2.4
    seat_depth: float = 2.4
    switch_size: float = 12.0
    switch_height: float = 7.3
    switch_travel: float = 0.3
    switch_seat_thickness: float = 1.6
    # --- Status light: a WS2812B-style RGB LED under the Play key, in front of its switch.
    led_size: float = 5.0
    led_height: float = 1.6
    led_offset: float = -9.0

    # --- NFC reader: Elechouse PN532 V3 module. Verify against your part.
    reader_width: float = 42.7
    reader_height: float = 40.4
    reader_thickness: float = 1.6
    reader_component_height: float = 3.5
    reader_header_length: float = 22.0
    reader_top_clearance: float = 0.5
    reader_rail_wall: float = 1.2
    reader_rail_depth: float = 3.0
    reader_clearance: float = 0.3

    # --- ESP32-C3 SuperMini, lying along X with its USB-C socket to the right. Verify.
    esp_length: float = 22.5
    esp_width: float = 18.0
    esp_thickness: float = 1.2
    esp_component_height: float = 3.2
    esp_socket_width: float = 9.0
    esp_standoff: float = 8.0  # high, so the clips are long enough to spring
    clip_thickness: float = 1.2
    clip_width: float = 4.0
    clip_clearance: float = 0.2
    clip_barb: float = 0.8  # from the post; 0.6 of it over the board
    esp_x0: float = 70.0  # the end away from the socket
    esp_y: float = 36.0
    usb_plug_length: float = 16.0  # the pigtail's plug and strain relief
    usb_plug_height: float = 6.5
    usb_plug_width: float = 12.0

    # --- USB-C panel socket, low in the back wall, on a short pigtail to the ESP32. Its flange
    # sits behind the wall, held there by a fork on the base: a pull on the cable loads the shell.
    socket_x: float = 60.0
    socket_z: float = 10.5
    socket_flange_width: float = 30.0
    socket_flange_height: float = 11.0
    socket_flange_thickness: float = 1.6
    socket_body_width: float = 12.5
    socket_body_height: float = 7.5
    socket_body_length: float = 14.0
    socket_nose_width: float = 9.4
    socket_nose_height: float = 3.6
    socket_clearance: float = 0.2
    socket_fork: float = 3.0

    # --- Weight: steel in a tray behind the reader, under a shelf on the back cover.
    weight_length: float = 50.0
    weight_depth: float = 24.0
    weight_height: float = 12.0
    weight_x: float = 15.0
    weight_tray_wall: float = 1.6
    weight_shelf_thickness: float = 2.0
    weight_back_gap: float = 4.0

    # --- Fasteners
    screw_diameter: float = 2.5  # M2.5 self-tapping into printed bosses
    screw_length: float = 10.0
    screw_head_diameter: float = 5.0
    screw_head_height: float = 1.6
    boss_diameter: float = 7.0

    # --- Handle: a light arch printed with the back cover. A web closes it, because
    # the player stays on its cable: a handle she can carry it by would pull the cable.
    handle_width: float = 200.0
    handle_height: float = 36.0
    handle_y: float = 50.0  # its front face
    handle_bar: float = 11.0
    handle_radius: float = 26.0
    handle_round: float = 3.0
    web_thickness: float = 2.4

    # --- Child safety limits (small-parts cylinder, 16 CFR 1501).
    small_parts_diameter: float = 31.7
    small_parts_depth: float = 57.0
    metal_keepout: float = 20.0  # no metal this close to the reader's antenna

    # ---------------------------------------------------------------- shell

    @property
    def under_top_z(self) -> float:
        return self.height - self.wall

    @property
    def back_inner_y(self) -> float:
        return self.depth - self.wall

    @property
    def boss_positions(self) -> dict[str, list[tuple[float, float]]]:
        """Screw bosses, by the part that carries them. Screws go up through the base."""
        corner = self.width / 2 - 9.5
        side = self.width / 2 - 5.5
        back = self.width / 2 - 12.0
        return {
            "front": [(-corner, 9.5), (corner, 9.5), (-side, 38.0), (side, 38.0)],
            "body": [(-back, self.seam_y + 6), (back, self.seam_y + 6)],
        }

    # ---------------------------------------------------------------- pocket and cassette

    @property
    def pocket_gap(self) -> float:
        return self.cassette_thickness + 2 * self.pocket_face_clearance

    @property
    def pocket_inner_width(self) -> float:
        return self.cassette_width + 2 * self.pocket_side_clearance

    @property
    def pocket_front_y(self) -> float:
        return self.window_frame_thickness

    @property
    def pocket_back_y(self) -> float:
        return self.pocket_front_y + self.pocket_gap

    @property
    def reader_front_y(self) -> float:
        return self.pocket_back_y + self.pocket_back_wall

    @property
    def cassette_front_y(self) -> float:
        return self.pocket_front_y + self.pocket_face_clearance

    @property
    def cassette_back_y(self) -> float:
        return self.cassette_front_y + self.cassette_thickness

    @property
    def cassette_height(self) -> float:
        return self.cassette_body_height + self.lip_height

    @property
    def cassette_bottom_z(self) -> float:
        return self.height + self.lip_float - self.cassette_body_height

    @property
    def ledge_z(self) -> float:
        return self.cassette_bottom_z

    @property
    def window_bottom_z(self) -> float:
        return self.cassette_bottom_z + self.window_overlap

    @property
    def window_top_z(self) -> float:
        return self.height - self.window_top_gap

    @property
    def window_width(self) -> float:
        return self.cassette_width - 2 * self.window_overlap

    @property
    def reader_top_z(self) -> float:
        return self.under_top_z - self.reader_top_clearance

    @property
    def reader_bottom_z(self) -> float:
        return self.reader_top_z - self.reader_height

    @property
    def tag_z(self) -> float:
        """The tag's centre, level with the reader's."""
        return (self.reader_top_z + self.reader_bottom_z) / 2

    @property
    def tag_y(self) -> float:
        """The tag's back face, on the inside of the cassette's back."""
        return self.cassette_back_y - self.back_thickness

    @property
    def hook_strain(self) -> float:
        """Peak bending strain in a hook as its barb rides over the wall: a cantilever from the
        back to where the barb's land meets the wall."""
        reach = self.hook_length - self.barb_ramp - self.barb_land
        bend = self.hook_barb - self.hook_gap
        return 1.5 * self.hook_thickness * bend / reach**2

    @property
    def clip_strain(self) -> float:
        """Bending strain in an ESP32 clip as the board's edge pushes its barb aside."""
        bend = self.clip_barb - self.clip_clearance
        length = self.esp_standoff + self.esp_thickness + self.clip_clearance
        return 1.5 * self.clip_thickness * bend / length**2

    @property
    def roof_half_width(self) -> float:
        return self.pocket_inner_width / 2 + self.funnel_ends

    # ---------------------------------------------------------------- grille

    @property
    def grille_z(self) -> float:
        return (self.base_thickness + self.height) / 2

    # ---------------------------------------------------------------- keys

    @property
    def key_xs(self) -> tuple[float, float, float]:
        """Previous, Play/Pause, Next."""
        return (self.deck_x - self.key_pitch, self.deck_x, self.deck_x + self.key_pitch)

    @property
    def key_plate_top_z(self) -> float:
        return self.under_top_z

    @property
    def key_plate_bottom_z(self) -> float:
        return self.key_plate_top_z - self.key_plate_thickness

    @property
    def switch_seat_top_z(self) -> float:
        return self.key_plate_bottom_z - self.switch_gap - self.switch_height

    @property
    def switch_seat_bottom_z(self) -> float:
        return self.switch_seat_top_z - self.switch_seat_thickness

    @property
    def key_tongue_front_y(self) -> float:
        return self.key_y - self.key_tongue_length / 2

    @property
    def key_hinge_y(self) -> float:
        return self.key_tongue_front_y + self.key_tongue_length

    @property
    def key_cap_travel(self) -> float:
        """How far a key's centre moves before its tongue lands on the stop."""
        lever = (self.key_hinge_y - self.key_y) / (self.key_hinge_y - self.key_tongue_front_y)
        return self.key_stop_gap * lever

    @property
    def key_hinge_strain(self) -> float:
        """Bending strain where a pressed tongue flexes: the stretch between the cap's back edge
        and the hinge, the only part of the tongue the cap does not stiffen."""
        flex = self.key_hinge_y - (self.key_y + self.key_depth / 2)
        angle = self.key_stop_gap / (self.key_hinge_y - self.key_tongue_front_y)
        return self.key_plate_thickness / 2 * angle / flex

    @property
    def key_plate_half_width(self) -> float:
        return (
            self.key_pitch + self.key_tongue_width / 2 + self.key_slot_width + self.key_plate_frame
        )

    @property
    def key_plate_y(self) -> tuple[float, float]:
        front = self.key_tongue_front_y - self.key_slot_width - self.key_plate_frame
        return (front, self.key_hinge_y + 1.8)

    @property
    def hanger_xs(self) -> tuple[float, float]:
        """Between the keys."""
        return (self.deck_x - self.key_pitch / 2, self.deck_x + self.key_pitch / 2)

    @property
    def led_y(self) -> float:
        return self.key_y + self.led_offset

    # ---------------------------------------------------------------- electronics

    @property
    def esp_board_z(self) -> float:
        return self.base_thickness + self.esp_standoff

    @property
    def esp_x1(self) -> float:
        """The socket end."""
        return self.esp_x0 + self.esp_length

    @property
    def esp_plug_z(self) -> float:
        return self.esp_board_z + self.esp_thickness + self.esp_component_height / 2

    @property
    def socket_flange_y(self) -> float:
        """The flange's face against the back wall."""
        return self.back_inner_y


DIMS = Dims()
