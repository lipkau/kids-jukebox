# Concept A: cassette player

A chunky blue boombox. Drop a picture cassette into the slot on the right, picture facing her,
and press the glowing **Play** key. **Previous** and **Next** sit either side of it, over the
speaker. The box is a remote for [Home Assistant](design-brief.md): the speaker is decoration,
there is no volume control, and taking the cassette out pauses.

![The player with a cassette in](images/concept-a/loaded.png)

The case is 240 mm wide, 64 mm deep and 112 mm high; the handle adds 36 mm and the TPU sole
1.6 mm. The cream arch prints with the cover. A web closes it from behind, because the
player lives on its cable: a handle she could carry it by would pull the plug.

![The back, with the web in the arch and the recessed power jack and Micro-USB service opening](images/concept-a/back.png)

## Printing in colour

Open each of the eight 3MF files in Bambu Studio or OrcaSlicer. Keep the named parts of each
object together. Check the filament assignments in the Objects panel before slicing, especially
when importing geometry into an existing printer profile. Each file numbers its own filaments
from one. Print the sole separately. The six filaments are

- **Blue PETG** for the front, back cover, base and switch tray
- **Cream PETG** for the bezel, speaker ring, handle and cassette face
- **Navy PETG** for the speaker with blind holes
- **Translucent PETG** for the key plate so the light shows through Play
- **Red PETG** for the symbols, cassette shell and back
- **Charcoal TPU** for the sole

The front inlays and cassette face occupy the first four 0.2 mm layers. The symbols occupy
the last five. For a single colour, assign the same filament to all bodies of an object.
Leaving out a body leaves a hole.

## Making a title

1. Print the shell face down and the back ring up. Dry-fit and check for warp. Read the
   25 mm NTAG213/215 before laying it flat inside the ring.
2. Prepare both PETG lands per the adhesive maker. Apply a continuous bead of a structural
   adhesive qualified on printed PETG around the entire shoulder. Clamp the back flush in
   a flat jig through full cure. The land is 2.6 mm wide with a 0.2 mm bond line. Keep glue
   off the tag. Reject gaps, proud edges or squeeze-out. Qualify the process destructively
   on samples before making titles. See [ADR 0011](adr/0011-bonded-back.md).
3. Stick an 80 × 26 mm picture into the face's recess, within 0.6 mm thick. Use laminated
   adhesive vinyl, which does not tear, and press it down over its whole area: peeled off, it
   rolls up small enough to swallow.
4. Map the tag's ID to the title in Home Assistant.

The cassette is 100 mm wide and 76 mm high including its lip. Its body is 12 mm thick, and the
lip stands 4 mm proud of the back, so a rack for cassettes needs 16 mm slots.
See [ADR 0007](adr/0007-picture-cassettes.md).

![A picture cassette](images/concept-a/cassette.png)

![The shell from behind, and the back turned over with the tag in its ring](images/concept-a/cassette_open.png)

## Loading and reading

The funnel leads into a 101.6 × 13 mm slot. The cassette stands on ribs, its lip floating 1 mm
above the top, where she pinches it. Upside down the lip does not fit the slot. The window shows
the picture and both reels. Crumbs fall between the ribs, down a chute and out through the base
and sole; lift the player to clear them.

The PN532 sits behind a 1.2 mm wall, its centre level with the tag. The tag lies 3.7 mm from
the antenna, or 4.2 mm with the cassette against the front of the slot. The fit tests keep every
other piece of metal at least 20 mm from the antenna. A cassette put in backwards has its tag about
12 mm from the antenna; whether it still reads is for the prototype to show.

![Section through the tag: the cassette on its ribs, the reader behind it](images/concept-a/section.png)

## Printing and assembly

Use a 0.4 mm nozzle and 0.2 mm layers. Allow 240 mm of usable bed width plus any brim.
The files are already oriented. Angles below are from vertical. A horizontal underside is 90°,
including the tangent at a bed round. The table gives nominal spans across the short direction.
Check bridge direction in preview, especially across the picture recess. Support recommendations
are estimates pending a test print.

| Print         | Bed face and build direction | Maximum overhang                               | Bridges in mm                                                                         | Supports | Why separate                                                 |
| ------------- | ---------------------------- | ---------------------------------------------- | ------------------------------------------------------------------------------------- | -------- | ------------------------------------------------------------ |
| front         | Face, +Y                     | 90° at openings and rounds, 45° bevels         | Three key openings 28.2, dots 3.6, screw pilots 2.13, guide grooves 1.4               | No       | The window and keys need access from behind                  |
| body          | Back including arch, −Y      | 90° at pilot crowns and bed rounds, 45° bevels | Two pilots 2.13, jack recess 16 across its shoulder                                   | No       | Closes the slot from behind and traps the weight when fitted |
| base          | Underside, +Z                | 90° at counterbores and 0.9 clip ledges        | Six head recesses 5.4 outer diameter with 2.9 through holes                           | No       | Reader slides in from above before the shell goes on         |
| sole          | Underside, +Z                | 0°                                             | None                                                                                  | No       | Flexible screw cover comes off for service                   |
| key_plate     | Tongue undersides, +Z        | 0°                                             | None                                                                                  | No       | Captive flexures must move and transmit light                |
| switch_tray   | Wiring side, +Z              | 0°                                             | None                                                                                  | No       | Switches and wiring install before clamping the plate        |
| cassette      | Picture side, +Y             | 90° at relief and bed round                    | Label 28, reel rings 2.55, hubs ≤7.5, window 7.5, shoe 2.4, dimples 3.6, lip line 1.2 | No       | Shell protects the tag and provides the grip                 |
| cassette_back | Outside, −Y                  | 0°                                             | None                                                                                  | No       | Seals the tag after printing without bridging over it        |

The rear cover reaches forward to the slot, eliminating the old 45 mm bridge.
See [ADR 0009](adr/0009-integrated-mounts.md).

### Electronics and hardware

- One [Espressif ESP32-DevKitC V4](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html)
  with [WROOM-32E](https://documentation.espressif.com/esp32-wroom-32e_esp32-wroom-32ue_datasheet_en.pdf).
  Use bare holes or remove headers before fitting. Check the [board drawing](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf)
  against the delivered revision. The PCB is 48.26 × 27.94 with two 19-way rows on
  2.54 pitch, 25.4 apart and no mounting screws. Measure the assumed 1.6 PCB, 1 mm drills,
  1 mm socket projection and 3 mm socket height. The 4 mm electronics envelope is provisional.
- One [Same Sky PJ-005A](https://www.sameskydevices.com/product/resource/pj-005a.pdf)
  with supplied washer and nut, regulated current-limited 5 V centre-positive supply,
  5.5 × 2.1 plug (2 mm contact pin, 10.1 insertion depth). Check moulding fits the 16 mm well.
  Include an inline fuse sized for the supply, wiring and measured peak current, reverse-polarity
  MOSFET and overvoltage cutoff before 5V. Insulate and secure these inline parts clear of
  the controls. Do not rely on the common barrel size to identify voltage.
- One [Kingbright WP710A10YD](https://www.kingbrightusa.com/images/catalog/SPEC/WP710A10YD.pdf)
  diffused yellow LED and 330 Ω series resistor. One lit key tells her what to press.
  Mask the board power indicator internally if it leaks through. Use solid translucent
  infill over the lamp and check brightness and spill into adjacent keys on the print.
- Elechouse PN532 V3, 50 × 24 × 12 steel block, eight M2.5 × 10 self-tappers,
  flexible insulated wire, heat shrink, sole adhesive and cassette adhesive.
  Verify the reader outline, header orientation and solder heights against the actual module.

### Switches and assembly

Order three **Omron B3F-4050** through-hole switches from an electronics distributor such as
Mouser or DigiKey. Check the [Omron drawing, page 6](https://omronfs.omron.com/en_US/ecb/products/pdf/en-b3f.pdf).
The 12 × 12 mm case has a projected plunger, 7.3 mm overall height and 1.27 N nominal force.
The plate moves 0.8 mm at the centre before the stop, allowing a 0.3 mm gap and 0.3 mm nominal
pretravel. Height varies by ±0.2 mm and travel ranges from 0.2 to 0.5 mm. Check each switch
for release and actuation before closing the case. Adjust the seat height and reprint the tray
if necessary.

1. Seat the switches in the tray with the two bosses in the round holes. Feed the four legs
   through the square holes. Form the ends against the underside to retain them. Hand-wire
   terminals 1 and 3 of each switch to ground and its own GPIO with pull-up. Insulate the joints
   and check continuity. Use GPIO25, 26 and 27 in key order. Seat the lamp in the circular
   collar at X −61, Y 19.4, Z 100.4. Feed its legs through separate holes, bend below the
   floor, trim, sleeve and wire anode via 330 Ω to GPIO32, cathode to ground. Lead the
   bundle down the left bay with slack for lifting the shell.
2. Insert the keys from inside and clamp the tray to the front fins with two screws.
   Insert the jack from inside the loose rear cover. Fit washer and nut from the rear
   with a thin socket. Permanently lock the threads and encapsulate the nut to the well
   with compatible insulating potting compound, keeping the plug path clear. Reject any
   rotation or accessible loose hardware. Wire terminal 1 through protection to 5V,
   2 to ground and insulate unused 3. Leave a flexible service loop on the left.
3. Fit the weight in its tray. Slide the prewired reader down the rails, antenna forward,
   header down. Set I²C and route SDA/SCL to GPIO21/22 with 3.3 V pull-ups, common ground
   and module-rated supply. Run leads below the reader and around the weight, keeping
   unrelated wiring 20 mm from the antenna. Solder the controller before clipping it
   straight down, antenna forward, USB rearward. Check all four catches and both pin rows.
4. With barrel power disconnected, flash ESPHome by Micro-USB. The rear opening is
   14.2 × 8.2 for a slim 13 × 7 plug. Use OTA thereafter. **Disconnect the barrel supply
   before every USB connection** per [Espressif](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html#power-supply-options).
   Remove USB before reconnecting power. See [ADR 0010](adr/0010-power-and-controller.md).
5. Mate the covers and lower onto the base, guiding the reader wall into its grooves and
   the shelf over the weight. Keep loops clear of seams, clips and screw bosses. Drive six
   screws from below and bond the full TPU sole over their heads.

![Section through Play with the tactile switch and light in the tray](images/concept-a/keys.png)

![Exploded](images/concept-a/exploded.png)

![Inside, without the shell](images/concept-a/inside.png)

## Prototype checks

The [fit tests](../cad/tests/test_fit.py) check the nominal geometry. Before she uses it, test:

- the cured joint after drops, wet ageing, chewing and edge peeling;
- whether she can pick the picture's edge loose;
- the read range with the real board, and with a cassette put in backwards;
- the key stack's tolerances and the keys' feel after many presses;
- drop, chew and tip resistance, seam and sole retention, and axial and lateral cable pulls, nut retention and connector heating;
- the inlays' adhesion, if printed in several colours.
