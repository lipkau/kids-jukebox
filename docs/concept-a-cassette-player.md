# Concept A: cassette player

A chunky blue boombox. Drop a picture cassette into the slot on the right, picture facing her,
and press the glowing **Play** key. **Previous** and **Next** sit either side of it, over the
speaker. The box is a remote for [Home Assistant](design-brief.md): the speaker is decoration,
there is no volume control, and taking the cassette out pauses.

![The player with a cassette in](images/concept-a/loaded.png)

The case is 240 mm wide, 64 mm deep and 112 mm high; the handle adds 36 mm and the TPU sole
1.6 mm. The cream arch prints with the cover. A web closes it from behind, because the
player lives on its cable: a handle she could carry it by would pull the plug.

![The back, with the web in the arch and the USB-C socket low down](images/concept-a/back.png)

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

1. Print the cassette shell face down and its back flat, hooks up.
2. Put a 25 mm NTAG213 or 215 into the ring on the back's inside. Push the back into the shell
   until all six hooks click. It does not come apart again, so check the tag's ID first.
3. Stick an 80 × 26 mm picture into the face's recess, within 0.6 mm thick. Use laminated
   adhesive vinyl, which does not tear, and press it down over its whole area: peeled off, it
   rolls up small enough to swallow.
4. Map the tag's ID to the title in Home Assistant.

The cassette is 100 mm wide and 76 mm high including its lip. Its body is 12 mm thick, and the
lip stands 4 mm proud of the back, so a rack for cassettes needs 16 mm slots. About 45 cm³ printed solid; expect around 35 g with normal walls and infill.
See [ADR 0007](adr/0007-picture-cassettes.md).

![A picture cassette](images/concept-a/cassette.png)

![The shell from behind, and the back turned over with the tag in its ring](images/concept-a/cassette_open.png)

## Loading and reading

The funnel leads into a 101.6 × 13 mm slot. The cassette stands on ribs, its lip floating 1 mm
above the top, where she pinches it. Upside down the lip does not fit the slot. The window shows
the picture and both reels. Crumbs fall between the ribs, down a chute and out through the base
and sole; lift the player to clear them.

The PN532 sits behind a 1.2 mm wall, its centre level with the tag. The tag lies 3.3 mm from
the antenna, or 3.8 mm with the cassette against the front of the slot. The fit tests keep every
other piece of metal at least 20 mm from the antenna. A cassette put in backwards has its tag about
12 mm from the antenna; whether it still reads is for the prototype to show.

![Section through the tag: the cassette on its ribs, the reader behind it](images/concept-a/section.png)

## Printing and assembly

Use a 0.4 mm nozzle and 0.2 mm layers. Allow 240 mm of usable bed width plus any brim.
The files are already oriented. Angles below are from vertical. A horizontal underside is 90°,
including the tangent at a bed round. The table gives nominal spans across the short direction.
Check bridge direction in preview, especially across the picture recess. Support recommendations
are estimates pending a test print.

| Print         | Bed face and build direction | Maximum overhang                               | Bridges in mm                                                                                           | Supports | Why separate                                                 |
| ------------- | ---------------------------- | ---------------------------------------------- | ------------------------------------------------------------------------------------------------------- | -------- | ------------------------------------------------------------ |
| front         | Face, +Y                     | 90° at openings and rounds, 45° bevels         | Three key openings 28.2, dots 3.6, screw pilots 2.13, guide grooves 1.4                                 | No       | The window and keys need access from behind                  |
| body          | Back including arch, −Y      | 90° at pilot crowns and bed rounds, 45° bevels | Two pilots 2.13                                                                                         | No       | Closes the slot from behind and traps the weight when fitted |
| base          | Underside, +Z                | 90° at counterbores and 0.8 clip ledges        | Six head recesses 5.4 outer diameter with 2.9 through holes                                             | No       | Reader slides in from above before the shell goes on         |
| sole          | Underside, +Z                | 0°                                             | None                                                                                                    | No       | Flexible screw cover comes off for service                   |
| key_plate     | Tongue undersides, +Z        | 0°                                             | None                                                                                                    | No       | Captive flexures must move and transmit light                |
| switch_tray   | Wiring side, +Z              | 0°                                             | None                                                                                                    | No       | Switches and wiring install before clamping the plate        |
| cassette      | Picture side, +Y             | 90° at relief and bed round                    | Label 28, reel rings 2.55, hubs ≤7.5, window 7.5, shoe 2.4, dimples 3.6, lip line 1.2, groove steps 0.5 | No       | Shell protects the tag and provides the grip                 |
| cassette_back | Outside, −Y                  | 90° at 0.5 barb steps                          | None                                                                                                    | No       | Seals the tag after printing without bridging over it        |

The rear cover reaches forward to the slot, eliminating the old 45 mm bridge. The 1.2 mm
hooks bend by 0.3 mm over 6 mm of free length, giving 1.5% nominal outer-fibre strain.
See [ADR 0009](adr/0009-integrated-mounts.md).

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
   and check continuity. Secure the prewired status LED in front of the centre switch and route
   its leads through the centre tray hole.
2. Fit the three keys through the top from inside. Clamp the plate with the tray using two
   M2.5 × 10 mm self-tappers into the front fins. Fit the back cover from behind.
3. Put the 50 × 24 × 12 mm steel weight in the base tray. Slide the PN532 down the rails,
   antenna toward the cassette. Clip in the ESP32 and seat the USB-C socket in the fork.
   Connect the pigtail, switches, LED and reader. Keep wiring away from the antenna face.
4. Lower the shell straight onto the base, aligning the reader wall with the grooves, the shelf
   over the weight and the rear notch over the socket. Fit six screws from below and stick the
   [one-piece sole](adr/0006-one-sole-instead-of-feet.md) over their heads.

![Section through Play with the tactile switch and light in the tray](images/concept-a/keys.png)

![Exploded](images/concept-a/exploded.png)

![Inside, without the shell](images/concept-a/inside.png)

## Prototype checks

The [fit tests](../cad/tests/test_fit.py) check the nominal geometry. Before she uses it, test:

- the cassette hooks: drops, chewing, and whether a back ever comes off;
- whether she can pick the picture's edge loose;
- the read range with the real board, and with a cassette put in backwards;
- the key stack's tolerances and the keys' feel after many presses;
- drop, chew and tip resistance, seam and sole retention, and a pull on the cable;
- the inlays' adhesion, if printed in several colours.
