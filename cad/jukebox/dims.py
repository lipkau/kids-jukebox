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
    # The face details are recessed, so the cassette prints face down. Print the first `relief` in
    # a second colour and the details show in the body's colour.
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
    # NTAG213/215, 25 mm round, sealed into the cassette at a print pause (ADR 0012). The pocket
    # takes a coin tag up to 1 mm thick and leaves 0.6 mm of air above it: a layer, and the
    # 0.2 mm more that a thick bridge, a nozzle wide, hangs below its layer.
    tag_diameter: float = 25.0
    tag_thickness: float = 1.0
    tag_clearance: float = 0.3
    tag_pocket_depth: float = 1.6
    tag_cover: float = 2.0  # solid layers between the tag and the cassette's back
    layer_height: float = 0.2  # the first layer's too
    nozzle: float = 0.4
    max_bridge: float = 30.0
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
    # Kingbright WP710A10SYD: 3 mm, diffused AlGaInP yellow, about 2 V, so it runs from a 3.3 V pin.
    # https://www.kingbrightusa.com/images/catalog/SPEC/WP710A10SYD.pdf
    led_size: float = 3.2
    led_lens: float = 2.9
    led_height: float = 4.6
    led_flange: float = 1.0
    led_pitch: float = 2.54
    led_offset: float = -9.6
    led_bore: float = 3.8
    led_wire_hole: float = 1.2
    led_wall: float = 1.2
    led_tail: float = 5.0
    led_shroud_gap: float = 0.3  # under the Play tongue at full travel, where it comes lowest

    # --- NFC reader: Elechouse PN532 V3 module, drawing p.2.
    # https://www.elechouse.com/elechouse/images/product/PN532_module_V3/PN532_shematic_drowing.pdf
    # It hangs half a turn from the drawing, seen from behind: its four-pin I²C header runs up the
    # side towards the controller, and the eight-pin row of holes, left empty, is at the bottom.
    reader_width: float = 42.7
    reader_height: float = 40.4
    reader_thickness: float = 1.6
    reader_component_height: float = 3.5
    # Where the parts sit on its back, from its centre as it hangs: X min, X max, Z min, Z max.
    reader_components: tuple[float, float, float, float] = (-8.25, 17.85, -7.7, 7.8)
    reader_header_inset: float = 6.4  # pin centres from the board's side edge
    reader_pin_pitch: float = 2.54
    # The wires solder in from behind, trimmed flush: their joints stand this proud of the front.
    reader_tail: float = 0.4
    reader_tail_diameter: float = 1.7  # the pad
    reader_standoff: float = 0.6  # the board rests on ledges this far behind the wall
    reader_lead_diameter: float = 1.2  # insulated wire
    reader_lead_rise: float = 14.0  # where the wires turn down to the controller's pins
    reader_top_clearance: float = 0.5
    reader_rail_wall: float = 1.2
    reader_rail_depth: float = 3.0
    reader_clearance: float = 0.3

    # ESP32-DevKitC V4, without headers. No mounting holes.
    # https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf
    esp_length: float = 48.26
    esp_width: float = 27.94
    esp_pitch: float = 2.54
    esp_rows: float = 25.40
    esp_first: float = 1.29
    esp_overhang: float = 6.04
    # https://documentation.espressif.com/esp32-wroom-32e_esp32-wroom-32ue_datasheet_en.pdf
    module_width: float = 18
    module_length: float = 25.5
    module_height: float = 3.2
    # Assembly allowances. The board drawing is a plan view only.
    esp_thickness: float = 1.6
    esp_drill: float = 1.0
    esp_socket_width: float = 8.0
    esp_socket_height: float = 3.0
    esp_socket_length: float = 6.0
    usb_projection: float = 1.0
    esp_components: float = 4.0
    esp_standoff: float = 10.0
    esp_x: float = -64
    esp_end: float = 58.0
    # Four clips hold the board down; they spring outward as it goes in. Hooks over its ends.
    clip_thickness: float = 1.6
    clip_width: float = 2.0
    clip_clearance: float = 0.3
    clip_barb: float = 0.9  # from the post, so it reaches 0.6 over the board
    clip_land: float = 0.6  # the hook's square front edge, below its ramp
    clip_ramp: float = 2.2
    clip_offset: float = 10.5
    # Solid stops just off both ends of the board take the push and pull of a USB plug, so the
    # clips only ever hold it down. They stand clear of the clips and of the module's overhang.
    esp_stop_clearance: float = 0.2
    esp_stop_width: float = 10.0
    esp_stop_depth: float = 4.0
    usb_plug_height: float = 7
    usb_plug_width: float = 13
    usb_margin: float = 0.6
    # A sleeve from the back wall to the socket: it guides the plug, and its end closes round the
    # socket, so nothing posted into the opening reaches the inside.
    usb_tunnel_wall: float = 1.2
    usb_socket_clearance: float = 0.25
    # The fit tests post a probe this wide into the opening: it must find no way past the socket.
    usb_probe: float = 1.0

    # Same Sky (formerly CUI) PJ-005A, drawing p.2 of the datasheet dated 09/01/2017. The current
    # revision could not be fetched, so check your jack against these numbers. 5/16-32 bushing.
    # https://www.sameskydevices.com/product/resource/pj-005a.pdf
    # Its nut and washer go unused (ADR 0014): the collar bears on the inside of a thick panel
    # for pulls, and a cradle on the base bears on its back for pushes.
    jack_x: float = -23
    jack_z: float = 33
    jack_thread: float = 7.9375  # 5/16 in
    jack_length: float = 5.7  # thread, in front of the collar's face
    jack_collar: float = 11.0
    jack_collar_length: float = 2.7
    jack_body: float = 8.41
    jack_body_length: float = 7.8  # behind the collar's face
    jack_bore: float = 5.7
    jack_bore_depth: float = 9.5  # from the thread's tip
    jack_pin: float = 2.0
    jack_pin_tip: float = 3.9  # in front of the collar's face
    # Three flat terminals round the axis, 2.8 wide: terminal 1 (centre pin) at the bottom, as
    # hung, terminal 2 (sleeve) on the left seen from the back, terminal 3 (switch) on top.
    jack_terminal_width: float = 2.8
    jack_terminal_thickness: float = 0.4
    jack_terminal_radius: float = 3.9  # the inner face, from the axis
    jack_terminal_long: float = 15.2  # terminal 1, behind the collar's face
    jack_terminal_short: float = 10.4  # terminals 2 and 3
    jack_insertion: float = 9.0  # how far the drawing's mating plug goes in
    jack_tip_recess: float = 0.2  # the thread's tip, below the back face
    jack_boss: float = 28
    jack_clearance: float = 0.2
    jack_fork: float = 4.0  # the cradle's plate behind the collar
    jack_cradle_width: float = 16.0
    jack_fork_rise: float = 2.5  # above the axis
    jack_key_length: float = 3.4  # ribs beside terminal 1, behind the body
    jack_key_rib: float = 1.2
    jack_key_rise: float = 1.0  # above the tab's inner face
    jack_key_clearance: float = 0.3
    jack_lead_in: float = 1.5  # chamfer on the cradle's top front edge
    # A common straight 5.5 × 2.1 mm plug has a 9.5 mm barrel. Its overmould rests on the flat
    # back face, so any size fits; the tests try one 16.5 mm across.
    plug_barrel: float = 5.5
    plug_hole: float = 2.1
    plug_length: float = 9.5
    plug_overmould: float = 16.5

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
    def carrier_back_y(self) -> float:
        """The back of the wall between the cassette and the reader."""
        return self.pocket_back_y + self.pocket_back_wall

    @property
    def reader_front_y(self) -> float:
        """The antenna's face, standing off the wall so the header's joints clear it."""
        return self.carrier_back_y + self.reader_standoff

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
    def tag_pocket_y(self) -> tuple[float, float]:
        """The tag pocket's floor, on the face side, and its roof, under the cassette's back."""
        roof = self.cassette_back_y - self.tag_cover
        return roof - self.tag_pocket_depth, roof

    @property
    def tag_y(self) -> float:
        """The tag's back face, nearest the reader. It prints face down, so the tag lies on the
        pocket's floor."""
        return self.tag_pocket_y[0] + self.tag_thickness

    @property
    def tag_pause_z(self) -> float:
        """Height above the bed of the last layer printed before the tag goes in."""
        return self.tag_pocket_y[1] - self.cassette_front_y

    @property
    def clip_overlap(self) -> float:
        """How far each hook reaches over the board: how far the clip bends to let it by."""
        return self.clip_barb - self.clip_clearance

    @property
    def clip_strain(self) -> float:
        """Bending strain in an ESP32 clip as the board's edge pushes its hook aside, going in or
        coming out: the same bend either way."""
        length = self.esp_standoff + self.esp_thickness + self.clip_clearance
        return 1.5 * self.clip_thickness * self.clip_overlap / length**2

    @property
    def clip_root(self) -> float:
        """The hook's thickness where it leaves the post, above its square underside."""
        reach = self.clip_barb / (self.clip_barb + self.clip_thickness)
        return self.clip_land + self.clip_ramp * reach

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

    def key_tongue_low_z(self, y: float) -> float:
        """The underside of a tongue, at Y = `y`, with its key pressed onto the stops."""
        lever = (self.key_hinge_y - y) / (self.key_hinge_y - self.key_tongue_front_y)
        return self.key_plate_bottom_z - self.key_stop_gap * lever

    @property
    def led_shroud_top_z(self) -> float:
        """The shroud round the lamp stops short of the pressed Play tongue over its front edge,
        nearest the tongue's free end, where the tongue comes lowest."""
        front = self.led_y - self.led_bore / 2 - self.led_wall
        return self.key_tongue_low_z(front) - self.led_shroud_gap

    # ---------------------------------------------------------------- electronics

    @property
    def esp_board_z(self) -> float:
        return self.base_thickness + self.esp_standoff

    @property
    def esp_start(self) -> float:
        return self.esp_end - self.esp_length

    @property
    def esp_plug_z(self) -> float:
        return self.esp_board_z + self.esp_thickness + self.esp_socket_height / 2

    def esp_pin(self, side: int, n: int) -> tuple[float, float]:
        """X and Y of the board's `n`th pin from its antenna end. Side +1 is the row from 3V3 to
        5V, -1 the row from GND to CLK."""
        last = 18 - n  # the holes are counted from the USB end
        return (
            self.esp_x + side * self.esp_rows / 2,
            self.esp_end - self.esp_first - last * self.esp_pitch,
        )

    @property
    def reader_pins(self) -> list[tuple[float, float]]:
        """X and Z of the reader's I²C pins, top to bottom as it hangs: SCL, SDA, VCC, GND."""
        x = self.cassette_x - self.reader_width / 2 + self.reader_header_inset
        return [(x, self.tag_z + (1.5 - i) * self.reader_pin_pitch) for i in range(4)]

    @property
    def jack_panel(self) -> float:
        """The back cover round the jack: as thick as the thread is long, and a little more."""
        return self.jack_length + self.jack_tip_recess

    @property
    def jack_seat(self) -> float:
        """The inside face of the panel, where the jack's collar bears."""
        return self.depth - self.jack_panel


DIMS = Dims()
