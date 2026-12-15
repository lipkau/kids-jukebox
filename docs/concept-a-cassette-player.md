# Concept A: cassette player

A chunky blue boombox. Drop a picture cassette into the slot on the right, picture facing her,
and press the glowing **Play** key. **Previous** and **Next** sit either side of it, over the
speaker. The box is a remote for [Home Assistant](design-brief.md): the speaker is decoration,
there is no volume control, and taking the cassette out pauses.

![The player with a cassette in](images/concept-a/loaded.png)

The case is 240 mm wide, 64 mm deep and 112 mm high; the handle adds 36 mm and the TPU sole
1.6 mm. The cream arch prints with the cover. A web closes it from behind, because the
player lives on its cable: a handle she could carry it by would pull the plug.

![The back, with the web in the arch, the power jack flush in the back and the Micro-USB opening](images/concept-a/back.png)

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

1. Open `cassette.3mf` and slice it with 0.2 mm layers, the first layer 0.2 mm too. The file
   carries a pause before the layer at 10.2 mm, the first over the tag's round pocket, and two
   settings on the cassette object: thick bridges off, and ten top layers, so the 2 mm over the
   tag is solid. Check both in the preview: a slicer that imports the file as geometry only drops
   them, and then you add the pause on the layer slider (right-click its handle) and the settings
   on the object by hand. Save the project and reuse it for every cassette. Before a batch, print
   one, break it open across the pocket and check the roof is fused and the tag lies flat.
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

The PN532 stands on ledges 0.6 mm behind a 1.2 mm wall, its centre level with the tag, so the
solder joints of its header clear the wall. A 1 mm coin tag lies 4.9 mm from the antenna, a thin
sticker 5.5 mm, and 0.5 mm more with the cassette against the front of the slot. The reader's own
four wires leave its header straight back, away from the antenna; the fit tests keep them, once
they are 20 mm back, and every other piece of metal at least 20 mm from the antenna. A cassette
put in backwards has its tag about 10.7 mm from the antenna; whether it still reads is for the
prototype to show.

![Section through the tag: the cassette on its ribs, the reader behind it](images/concept-a/section.png)

## Printing and assembly

Use a 0.4 mm nozzle and 0.2 mm layers. Allow 240 mm of usable bed width plus any brim.
The files are already oriented. Angles below are from vertical. A horizontal underside is 90°,
including the tangent at a bed round. The table gives nominal spans across the short direction.
Check bridge direction in preview, especially across the picture recess. Support recommendations
are estimates pending a test print.

| Print       | Bed face and build direction | Maximum overhang                                      | Bridges in mm                                                                                          | Supports | Why separate                                                 |
| ----------- | ---------------------------- | ----------------------------------------------------- | ------------------------------------------------------------------------------------------------------ | -------- | ------------------------------------------------------------ |
| front       | Face, +Y                     | 90° at openings and rounds, 45° bevels                | Three key openings 28.2, dots 3.6, screw pilots 2.13, guide grooves 1.4                                | No       | The window and keys need access from behind                  |
| body        | Back including arch, −Y      | 90° at pilot crowns, the USB sleeve's end, bed rounds | Two pilots 2.13, the USB sleeve's end round the socket ≤2.9                                            | No       | Closes the slot from behind and traps the weight when fitted |
| base        | Underside, +Z                | 90° at counterbores and the 0.9 clip hooks            | Six head recesses 5.4 outer diameter with 2.9 through holes                                            | No       | Reader slides in from above before the shell goes on         |
| sole        | Underside, +Z                | 0°                                                    | None                                                                                                   | No       | Flexible screw cover comes off for service                   |
| key_plate   | Tongue undersides, +Z        | 0°                                                    | None                                                                                                   | No       | Captive flexures must move and transmit light                |
| switch_tray | Wiring side, +Z              | 0°                                                    | None                                                                                                   | No       | Switches and wiring install before clamping the plate        |
| cassette    | Picture side, +Y             | 90° at relief and bed round                           | Label 28, tag pocket 25.6, reel rings 2.55, hubs ≤7.5, window 7.5, shoe 2.4, dimples 3.6, lip line 1.2 | No       | One print per title, the tag sealed in at a pause            |

The rear cover reaches forward to the slot, eliminating the old 45 mm bridge.
See [ADR 0009](adr/0009-integrated-mounts.md).

### Parts to buy

| Qty    | Part                                                                                                                                        | Notes                                                                                                       |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| 1      | [Espressif ESP32-DevKitC V4](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html) with WROOM-32E | Without headers, or with them removed. No display; the box is screen-free.                                  |
| 1      | [Elechouse PN532 NFC module V3](https://www.elechouse.com/elechouse/images/product/PN532_module_V3/PN532_shematic_drowing.pdf)              | Set its switches to I²C. Leave its pin headers off: the wires solder into the four-pin I²C header's holes.  |
| 1      | [Same Sky PJ-005A](https://www.sameskydevices.com/product/resource/pj-005a.pdf) panel jack, 5.5 × 2.1 mm, 2.0 mm pin                        | Throw its nut and washer away: they are small enough to swallow, and the box does not use them.             |
| 1      | 1N5822 Schottky diode                                                                                                                       | In the jack's lead, so USB and the barrel supply can one day be plugged in together. 0.39 V at most at 1 A. |
| 1      | Regulated 5.25 V adapter (5.2 to 5.3 V), 2 A, straight 5.5 × 2.1 mm plug, centre positive                                                   | A barrel at least 9.5 mm long; any overmould. Label it and keep it with the box: 12 V adapters fit too.     |
| 3      | [Omron B3F-4050](https://omronfs.omron.com/en_US/ecb/products/pdf/en-b3f.pdf) tactile switch                                                | 12 × 12 mm, through-hole.                                                                                   |
| 1      | [Kingbright WP710A10SYD](https://www.kingbrightusa.com/images/catalog/SPEC/WP710A10SYD.pdf) 3 mm LED, diffused yellow                       | AlGaInP: bright from a 3.3 V pin.                                                                           |
| 1      | 220 Ω resistor                                                                                                                              | For the LED, about 6 mA.                                                                                    |
| 1      | Steel block, 50 × 24 × 12 mm                                                                                                                | The weight.                                                                                                 |
| 8      | M2.5 × 10 self-tapping pan-head screws                                                                                                      | Six through the base, two for the switch tray.                                                              |
| 1 each | NTAG213/215 coin tag, 25 mm, up to 1 mm thick                                                                                               | One per cassette.                                                                                           |
| —      | Flexible insulated wire, heat shrink, masking tape, adhesive for the TPU sole                                                               |                                                                                                             |

Check the [DevKitC drawing](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf)
against the board you get: the cradle assumes a 48.26 × 27.94 mm PCB, 1.6 mm thick, with the
Micro-USB socket standing 1 mm past its end and 3 mm tall.

### Wiring

| From                                            | To                                                        |
| ----------------------------------------------- | --------------------------------------------------------- |
| Jack terminal 1 (centre pin)                    | 1N5822 anode; its cathode, sleeved, to the board's 5V pin |
| Jack terminal 2 (sleeve)                        | GND. Terminal 3, the switch, stays unused and insulated   |
| PN532 VCC, GND, SDA, SCL                        | 3V3, GND, GPIO21, GPIO22                                  |
| Previous, Play, Next: terminal 1 of each switch | GPIO25, GPIO26, GPIO27, with the internal pull-ups        |
| Terminal 3 of each switch                       | GND                                                       |
| LED anode, through 220 Ω                        | GPIO32 (PWM, so the light can breathe or flash)           |
| LED cathode                                     | GND                                                       |

None of these is a strapping pin. The board's own Schottky diode (D3) sits between its USB socket
and the 5V pin, and the 1N5822 sits between the jack and the 5V pin: whichever supply is higher
powers the board, and neither should feed the other. Until the prototype passes the checks in
[ADR 0013](adr/0013-barrel-and-usb-together.md), unplug the barrel supply before connecting USB.
Add 4.7 kΩ pull-ups from SDA and SCL to 3V3 if the module has none.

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
3. Solder the 1N5822 to the jack's terminal 1, sleeve it, and wire the jack. Leave a service loop.
   From inside the back cover, push the jack's thread into its bore until the collar meets the
   boss, terminal 1 pointing down, and hold it there with a strip of masking tape across the back.
   The jack has no nut: the base's cradle holds it once the shell is on
   ([ADR 0014](adr/0014-jack-held-without-its-nut.md)).
4. Fit the weight in its tray. Solder four wires into the reader's I²C header from behind and
   trim them flush in front, so the joints stand no more than 0.4 mm proud. Slide the reader down
   its rails, antenna forward, the header on the side towards the middle of the box. Lead its
   wires straight back 20 mm from the board before they turn towards the controller, and keep all
   other wiring 20 mm from the antenna. Solder the controller's wires, then press it straight down
   between its four clips, antenna forward, USB to the back. To take it out, push the two clips at
   one end outward.
5. Mate the covers and lower them onto the base, guiding the reader wall into its grooves, the
   shelf over the weight, and the jack's body into the cradle's fork with terminal 1 between its
   two ribs. Remove the tape. Keep loops clear of seams, clips and screw bosses. Drive six screws
   from below and stick the TPU sole over their heads.
6. For service only, an adult flashes ESPHome through the Micro-USB opening at the back, with the
   barrel supply unplugged until ADR 0013's checks pass. A sleeve leads a slim plug, up to
   13 × 7 mm, onto the board's socket, and its end closes round the socket, so nothing posted into
   the opening gets inside. Update over the air after that.

A pull on the power cable pulls the jack's collar against the inside of the back cover. A push
presses it into the cradle on the base, a sideways lever bears on its thread in the bore, and a
twist turns terminal 1 against a rib. The cover and base are screwed together, and the leads to
the board are loose, so the board never carries these loads. A USB plug pushed in or pulled out
moves the board 0.2 mm onto solid stops at its ends before its clips, 0.3 mm away, take any.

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
- the four electrical checks in [ADR 0013](adr/0013-barrel-and-usb-together.md), before USB and
  the barrel supply are ever plugged in together;
- the jack you get against its 2017 drawing, which the cradle follows: an 11 mm collar, an 8.4 mm
  body, and terminal 1's 2.8 mm tab; and that a straight plug seats fully;
- that the reader's solder joints stand no more than 0.4 mm proud of its antenna's face;
- drop, chew and tip resistance, seam and sole retention, and axial, lateral and twisting cable
  pulls;
- the inlays' adhesion, if printed in several colours.
