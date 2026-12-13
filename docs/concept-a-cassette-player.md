# Concept A: cassette player

A chunky blue boombox. Drop a picture cassette into the slot on the right, picture facing her,
and press the glowing **Play** key. **Previous** and **Next** sit either side of it, over the
speaker. The box is a remote for [Home Assistant](design-brief.md): the speaker is decoration,
there is no volume control, and taking the cassette out pauses.

![The player with a cassette in](images/concept-a/loaded.png)

The case is 240 mm wide, 64 mm deep and 112 mm high; the handle adds 36 mm and the TPU sole
1.5 mm. The handle is a cream arch screwed on from inside. A web closes it from behind, because the
player lives on its cable: a handle she could carry it by would pull the plug.

![The back, with the web in the arch and the USB-C socket low down](images/concept-a/back.png)

## Colours

The renders show the colours the files are made for, not paint.

- **Front:** blue, with a cream bezel round the window, a navy speaker dotted with blind holes and
  a cream ring round it. The front prints face down, so these are 0.8 mm inlays in its first
  layers. The build exports each as `front-<name>.stl`: load them with `front.stl` as one object
  and give each its filament. With a single-colour printer, leave them out and print `front.stl`
  alone.
- **Keys:** one plate in translucent PETG, so the status light shows through the Play key. The
  ◀◀ ▶‖ ▶▶ symbols are its last 1 mm; change filament at that height for red symbols
  (`key_plate-key_symbols.stl`).
- **Handle:** printed on its own, in cream.
- **Cassette:** print the shell's first 0.6 mm in cream and the rest in the cassette's colour. The
  reels, the tape window, the shoe and the screw dimples are recessed, so they show in the
  cassette's colour (`cassette-cassette_face.stl` is that first layer).

## Making a title

1. Print the cassette shell face down and its back flat, hooks up.
2. Put a 25 mm NTAG213 or 215 into the ring on the back's inside. Push the back into the shell
   until all six hooks click. It does not come apart again, so check the tag's ID first.
3. Stick an 80 × 26 mm picture into the face's recess, within 0.6 mm thick including laminate.
4. Map the tag's ID to the title in Home Assistant.

The cassette is 100 mm wide, 12 mm thick and 76 mm high including its lip, which stands 4 mm
proud of the back. About 45 cm³ printed solid; expect around 35 g with normal walls and infill.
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

PETG throughout, TPU for the sole. Every part prints without supports. Where a rounded edge
meets the print bed, it starts as a 45° bevel, so the corners and top edges look round without
overhangs. The front and the base need a 240 mm bed.

- Print the front face down, the back cover on its back, the handle on its back, the reader
  carrier on the face the cassette touches, the key spacer on its board side, and the base, the
  sole, the weight lid and the key plate flat.
- The key plate carries three 27 × 24 mm keys, each on a tongue that flexes at its back edge and is
  wider than its hole, so no key can come out. Lay the plate under the top, keys through their
  holes, then the spacer, then the switch board. Two screws from below clamp the stack to fins on
  the front wall. The spacer's stops take a slammed key after the switch has clicked.
- Slide the reader up the carrier's rails and the carrier into the pocket's grooves.
- Screw the lid over the 50 × 24 × 12 mm steel weight. Clip the ESP32 into its cradle. Drop the
  USB-C panel socket into its fork on the base and plug its pigtail into the ESP32. The back wall
  comes down over the socket's nose, and a pull on the cable loads the flange against the wall,
  never the ESP32.
- Screw the handle on from inside the back cover. Engage the back cover's lips in the front,
  fit the six base screws from below, and stick the
  [one-piece sole](adr/0006-one-sole-instead-of-feet.md) over their heads.

![Exploded](images/concept-a/exploded.png)

![Inside, without the shell](images/concept-a/inside.png)

## Prototype checks

The [fit tests](../cad/tests/test_fit.py) check the nominal geometry. Before she uses it, test:

- the cassette hooks: drops, chewing, and whether a back ever comes off;
- the read range with the real board, and with a cassette put in backwards;
- the key stack's tolerances and the keys' feel after many presses;
- drop, chew and tip resistance, seam and sole retention, and a pull on the cable;
- the inlays' adhesion, if printed in several colours.
