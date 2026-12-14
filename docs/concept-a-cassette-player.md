# Concept A: cassette player

A chunky blue boombox. Drop a picture cassette into the slot on the right, picture facing her,
and press the glowing **Play** key. **Previous** and **Next** sit either side of it, over the
speaker. The box is a remote for [Home Assistant](design-brief.md): the speaker is decoration,
there is no volume control, and taking the cassette out pauses.

![The player with a cassette in](images/concept-a/loaded.png)

The case is 240 mm wide, 64 mm deep and 112 mm high; the handle adds 36 mm and the TPU sole
1.6 mm. The cream arch prints with the cover. A web closes it from behind, because the
player lives on its cable: a handle she could carry it by would pull the plug.

![The back, with the web in the arch, the recessed power jack and the Micro-USB opening](images/concept-a/back.png)

## Printing in colour

Open each of the seven 3MF files in Bambu Studio or OrcaSlicer. Keep the named parts of each
object together. Check the filament assignments in the Objects panel before slicing, especially
when importing geometry into an existing printer profile. Each file numbers its own filaments
from one. The six filaments are

- **Blue PETG** for the front, back cover, base and switch tray
- **Cream PETG** for the bezel, speaker ring, handle and cassette face
- **Navy PETG** for the speaker with blind holes
- **Translucent PETG** for the key plate so the light shows through Play
- **Red PETG** for the symbols and the cassette's body
- **Charcoal TPU** for the sole

The front inlays and cassette face occupy the first four 0.2 mm layers. The symbols occupy
the last five. For a single colour, assign the same filament to all bodies of an object.
Leaving out a body leaves a hole.

## Making a title

Every cassette is the same print; the picture makes the title. The tag goes in while it prints,
so the cassette has no back to fit and nothing to glue. See
[ADR 0012](adr/0012-tag-sealed-at-a-print-pause.md).

1. Slice `cassette.3mf` with 0.2 mm layers, and the first layer 0.2 mm too. Drag the layer slider
   to 10.2 mm, the first layer over the tag's round pocket, and add a pause there (right-click
   its handle). Save the project and reuse it for every cassette.
2. When the printer stops, drop a 25 mm NTAG213/215 coin tag, up to 1 mm thick, into the pocket.
   It must lie flat, below the pocket's rim. Resume. A sticker tag works too, stuck flat to the
   pocket's floor by its own adhesive, so it cannot curl into the nozzle's path.
3. Read the finished cassette with a phone to check the tag survived, and note its ID.
4. Stick an 80 × 26 mm picture into the face's recess, within 0.6 mm thick. Use laminated
   adhesive vinyl, which does not tear, and press it down over its whole area: peeled off, it
   rolls up small enough to swallow.
5. Map the tag's ID to the title in Home Assistant.

The cassette is 100 mm wide and 76 mm high including its lip. Its body is 12 mm thick, and the
lip stands 4 mm proud of the back, so a rack for cassettes needs 16 mm slots. The tag lies under
2 mm of solid layers. See [ADR 0007](adr/0007-picture-cassettes.md).

![A picture cassette](images/concept-a/cassette.png)

![The cassette at the pause, face down on the bed, and the tag going into its pocket](images/concept-a/cassette_pause.png)

## Loading and reading

The funnel leads into a 101.6 × 13 mm slot. The cassette stands on ribs, its lip floating 1 mm
above the top, where she pinches it. Upside down the lip does not fit the slot. The window shows
the picture and both reels. Crumbs fall between the ribs, down a chute and out through the base
and sole; lift the player to clear them.

The PN532 sits behind a 1.2 mm wall, its centre level with the tag. A 1 mm coin tag lies 3.9 mm
from the antenna, a thin sticker 4.5 mm, and 0.5 mm more with the cassette against the front of
the slot. The fit tests keep every other piece of metal at least 20 mm from the antenna. A
cassette put in backwards has its tag about 10.5 mm from the antenna; whether it still reads is
for the prototype to show.

![Section through the tag: the cassette on its ribs, the reader behind it](images/concept-a/section.png)

## Printing and assembly

Use a 0.4 mm nozzle and 0.2 mm layers. Allow 240 mm of usable bed width plus any brim.
The files are already oriented. Angles below are from vertical. A horizontal underside is 90°,
including the tangent at a bed round. The table gives nominal spans across the short direction.
Check bridge direction in preview, especially across the picture recess. Support recommendations
are estimates pending a test print.

| Print       | Bed face and build direction | Maximum overhang                                               | Bridges in mm                                                                                          | Supports | Why separate                                                 |
| ----------- | ---------------------------- | -------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ | -------- | ------------------------------------------------------------ |
| front       | Face, +Y                     | 90° at openings and rounds, 45° bevels                         | Three key openings 28.2, dots 3.6, screw pilots 2.13, guide grooves 1.4                                | No       | The window and keys need access from behind                  |
| body        | Back including arch, −Y      | 90° at pilot crowns, the jack well's two 2.4 steps, bed rounds | Two pilots 2.13                                                                                        | No       | Closes the slot from behind and traps the weight when fitted |
| base        | Underside, +Z                | 90° at counterbores and 0.9 clip ledges                        | Six head recesses 5.4 outer diameter with 2.9 through holes                                            | No       | Reader slides in from above before the shell goes on         |
| sole        | Underside, +Z                | 0°                                                             | None                                                                                                   | No       | Flexible screw cover comes off for service                   |
| key_plate   | Tongue undersides, +Z        | 0°                                                             | None                                                                                                   | No       | Captive flexures must move and transmit light                |
| switch_tray | Wiring side, +Z              | 0°                                                             | None                                                                                                   | No       | Switches and wiring install before clamping the plate        |
| cassette    | Picture side, +Y             | 90° at relief and bed round                                    | Label 28, tag pocket 25.6, reel rings 2.55, hubs ≤7.5, window 7.5, shoe 2.4, dimples 3.6, lip line 1.2 | No       | One print per title, the tag sealed in at a pause            |

The rear cover reaches forward to the slot, eliminating the old 45 mm bridge.
See [ADR 0009](adr/0009-integrated-mounts.md).

### Parts to buy

| Qty    | Part                                                                                                                                        | Notes                                                                                                         |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| 1      | [Espressif ESP32-DevKitC V4](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html) with WROOM-32E | Without headers, or with them removed. No display; the box is screen-free.                                    |
| 1      | Elechouse PN532 NFC module V3                                                                                                               | Set its switches to I²C. Check the outline and header against the CAD.                                        |
| 1      | [Same Sky PJ-005A](https://www.sameskydevices.com/product/resource/pj-005a.pdf) panel jack, 5.5 × 2.1 mm, 2.0 mm pin                        | With its washer and nut.                                                                                      |
| 1      | 1N5822 Schottky diode                                                                                                                       | In the jack's lead, so USB and the barrel supply can be plugged in together.                                  |
| 1      | Regulated 5 V adapter, 2 A, 5.5 × 2.1 mm plug, centre positive                                                                              | 5.1 or 5.2 V gives the diode some margin. Label it and keep it with the box: 12 V adapters use the same plug. |
| 3      | [Omron B3F-4050](https://omronfs.omron.com/en_US/ecb/products/pdf/en-b3f.pdf) tactile switch                                                | 12 × 12 mm, through-hole.                                                                                     |
| 1      | [Kingbright WP710A10SYD](https://www.kingbrightusa.com/images/catalog/SPEC/WP710A10SYD.pdf) 3 mm LED, diffused yellow                       | AlGaInP: bright from a 3.3 V pin.                                                                             |
| 1      | 220 Ω resistor                                                                                                                              | For the LED, about 6 mA.                                                                                      |
| 1      | Steel block, 50 × 24 × 12 mm                                                                                                                | The weight.                                                                                                   |
| 8      | M2.5 × 10 self-tapping pan-head screws                                                                                                      | Six through the base, two for the switch tray.                                                                |
| 1 each | NTAG213/215 coin tag, 25 mm, up to 1 mm thick                                                                                               | One per cassette.                                                                                             |
| —      | Flexible insulated wire, heat shrink, medium threadlocker, adhesive for the TPU sole                                                        |                                                                                                               |

Check the [DevKitC drawing](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf)
against the board you get: the cradle assumes a 48.26 × 27.94 mm PCB, 1.6 mm thick, with the
Micro-USB socket standing 1 mm past its end and 3 mm tall.

### Wiring

| From                                            | To                                                        |
| ----------------------------------------------- | --------------------------------------------------------- |
| Jack tag 1 (centre pin)                         | 1N5822 anode; its cathode, sleeved, to the board's 5V pin |
| Jack tag 2 (sleeve)                             | GND. Tag 3, the switch, stays unused and insulated        |
| PN532 VCC, GND, SDA, SCL                        | 3V3, GND, GPIO21, GPIO22                                  |
| Previous, Play, Next: terminal 1 of each switch | GPIO25, GPIO26, GPIO27, with the internal pull-ups        |
| Terminal 3 of each switch                       | GND                                                       |
| LED anode, through 220 Ω                        | GPIO32 (PWM, so the light can breathe or flash)           |
| LED cathode                                     | GND                                                       |

None of these is a strapping pin. The board's own Schottky diode (D3) sits between its USB socket
and the 5V pin, and the 1N5822 sits between the jack and the 5V pin: whichever supply is higher
powers the board, and neither feeds the other. Flash with the barrel supply plugged in or not.
See [ADR 0013](adr/0013-barrel-and-usb-together.md). Add 4.7 kΩ pull-ups from SDA and SCL to 3V3
if the module has none.

### Switches and assembly

The B3F-4050's 12 × 12 mm case has a projected plunger, 7.3 mm overall height and 1.27 N nominal
force. The plate moves 0.8 mm at the centre before the stop, allowing a 0.3 mm gap and 0.3 mm
nominal pretravel. Height varies by ±0.2 mm and travel ranges from 0.2 to 0.5 mm. Check each
switch for release and actuation before closing the case. Adjust the seat height and reprint the
tray if necessary.

1. Seat the switches in the tray with the two bosses in the round holes. Feed the four legs
   through the square holes and bend them against the underside. Wire them as above, insulate the
   joints and check continuity. Push the LED down its shroud in front of the Play switch, its legs
   through the two small holes; bend them under the floor, trim and sleeve them. Lead the bundle
   down the left bay with slack for lifting the shell.
2. Put the key plate in from inside the front and clamp the tray to the front's fins with two
   screws.
3. Drop the jack's washer, then its nut, into the hexagonal pocket at the bottom of the well in
   the back cover, and tape over the well. From inside, put a drop of threadlocker on the jack's
   thread, push it through and screw it into the nut by its body until its shoulder clamps the
   cover. The nut cannot turn, so no tool goes into the well. Remove the tape. Solder the 1N5822
   to tag 1, sleeve it, and wire the jack. Leave a service loop.
4. Fit the weight in its tray. Slide the wired reader down its rails, antenna forward, header
   down. Keep its leads, and all other wiring, 20 mm from the antenna. Solder the board's wires,
   then press it straight down between its four clips, antenna forward, USB to the back. To take
   it out, push the two clips at one end outward.
5. Mate the covers and lower them onto the base, guiding the reader wall into its grooves and
   the shelf over the weight. Keep loops clear of seams, clips and screw bosses. Drive six
   screws from below and stick the TPU sole over their heads.
6. Flash ESPHome through the Micro-USB opening at the back: a sleeve leads a slim plug, up to
   13 × 7 mm, onto the board's socket. Update over the air after that.

Pulls, pushes and side loads on the power cable go from the plug into the jack, through its
shoulder and nut into a 28 mm boss on the back cover, and from there into the base's screws. The
leads to the board are loose, so the board and its clips never carry them.

![Section through Play with the tactile switch and light in the tray](images/concept-a/keys.png)

![Exploded](images/concept-a/exploded.png)

![Inside, without the shell](images/concept-a/inside.png)

## Prototype checks

The [fit tests](../cad/tests/test_fit.py) check the nominal geometry. Before she uses it, test:

- that tags read after being printed over, and that a cassette survives drops and chewing at the
  layer where the print paused;
- whether she can pick the picture's edge loose;
- the read range with the real board, and with a cassette put in backwards;
- the key stack's tolerances and the keys' feel after many presses;
- the Play key's glow in daylight, and how much light reaches Previous and Next;
- the 5V pin's voltage from each supply alone and both together, and that the board runs from a
  5.0 V adapter through the diode;
- drop, chew and tip resistance, seam and sole retention, and axial and lateral cable pulls;
- the inlays' adhesion, if printed in several colours.
