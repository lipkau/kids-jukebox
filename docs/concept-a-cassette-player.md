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
  and give each its filament. With a single-colour printer, load them all the same and give them
  one filament: `front.stl` alone has 0.8 mm hollows in its face, and its first solid layer would
  have to bridge them.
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

PETG throughout, TPU for the sole. No part needs supports. Where a rounded edge meets the print
bed, it starts with a 1.5 mm round and turns into a 45° bevel before it rounds over, so the
corners and top edges look round without steep overhangs. The cassette's face edge is a 1 mm round
on the bed. Two kinds of bridge remain, both across the top in the front: the back edge of each
key hole (28 mm) and the back edge of the slot between its collars (45 mm). Check them in the
slicer. The front and the base need a 240 mm bed.

- Print the front face down, the back cover on its back, the handle on its back, the reader
  carrier on the face the cassette touches, the key spacer on its board side, and the base, the
  sole, the weight lid and the key plate flat.
- The key plate carries three 27 × 24 mm keys, each on a tongue that flexes at its back edge and is
  wider than its hole, so no key can come out. The spacer's stops take a slammed key just after
  the switch bottoms out.

Put it together in this order:

1. Screw the handle onto the back cover from inside.
2. Slide the back cover onto the front from behind, so its lips go in under the front's walls.
3. From below: lay the key plate under the top, keys through their holes, then the spacer, then
   the switch board, and screw the board to the fins on the front wall. Slide the reader up the
   carrier's rails and the carrier up into the pocket's grooves.
4. On the base: screw the lid over the 50 × 24 × 12 mm steel weight. Press the ESP32 down past
   its four clips. Drop the USB-C panel socket into its fork and plug its pigtail into the ESP32.
   Wire the reader and the switch board to the ESP32.
5. Lower the shell onto the base. The back wall's notch comes down over the socket's nose; a pull
   on the cable then loads the flange against the wall, never the ESP32. Fit the six base screws
   from below and stick the [one-piece sole](adr/0006-one-sole-instead-of-feet.md) over their
   heads.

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
