# Concept A: cassette player

A box shaped like a children's cassette player. Where the cassette would sit, a pocket in the front
holds the picture card upright, so the picture shows what is playing. The card goes in from the top
and sticks out far enough to pull it out again. The **Previous** and **Next** buttons sit on a step
in front, where a cassette player has its transport keys.

Everything in [the design brief](design-brief.md) applies. This page adds what is specific to A. The
model is in [`cad/`](../cad/); every number below is a parameter in `cad/jukebox/dims.py`, and the
tests in `cad/tests/test_fit.py` check the rules marked _tested_.

About 130 × 120 × 80 mm, plus a 14 mm handle.

## Card pocket

- The card stands in landscape, like a cassette in its window.
- The slot is the thickest card plus 0.5 mm each side, so it takes 0.76 to 1.5 mm cards (_tested_).
  A funnel at the top tapers in from the ends and the front, and from the back where the reader
  isn't, so she can drop the card in without aiming.
- The card rests on ribs and sticks out 12 mm. A notch in the frame's top bar, 24 mm wide, opens the
  front of the card to her thumb, so there is about 18 mm to grip (_tested_). More sticking out
  would move the card's middle, where a small tag sits, above the reader.
- The window frame is 6 mm thick and overlaps the card's ends and bottom by 4 mm, and the picture
  shows for about three quarters of its area (_tested_). The thickness leaves a flat land between
  the slot and the rounded top edge, instead of a knife edge (_tested_).
- She will post other things into it. Between the ribs, crumbs and small objects fall down a chute
  and out through a slot in the base and the sole (_tested_).

## Reader placement

- The reader's antenna stands parallel to the card, 1.2 mm behind the pocket's back wall: at most
  3.7 mm from a card leaning against the frame (_tested_).
- The reader's middle sits within 10 mm of the card's middle, and covers a 25 mm tag there
  (_tested_). Geometry can't prove the read range: bench-test both card thicknesses and both ways
  round before printing the shell.
- No metal within 20 mm of the antenna: screws, weight and clamp sit low or far back (_tested_).
- The pocket's back wall is its own part, the reader carrier, with rails the board slides up into.
  The carrier slides up grooves in the pocket's side walls before the base goes on, and keepers on
  the base stop the board sliding down.

## Body

- Five shell parts: the key bed (the step), the front part (window, pocket, chute), the body (back,
  sides, top and handle), the base, and the sole. Lips reach across the seams between the key bed,
  the front part and the body to keep them aligned (_tested_ that they are there). Whether the
  seams stay shut when she pulls and twists is for the prototype to show.
- Six M2.5 screws go up through the base into bosses. A TPU sole covers the whole underside and
  every screw head (_tested_); see [ADR 0006](adr/0006-one-sole-instead-of-feet.md).
- A handle shape on top, moulded solid and indented, with no gap a hand fits through.
- The USB-C cable leaves at the back, low. Inside, a saddle on the base and a screwed bar clamp it
  0.4 mm tighter than its diameter, so a pull drags the box instead of the plug (_tested_).
- The ESP32 sits on ledges in a cradle, 2.5 mm above the base, with clips over its short ends.
- About 110 g of steel in a tray at the back of the base, under a screwed lid (_tested_), keeps the
  box from sliding or tipping when she pushes a card in.
- No speaker grille yet; it was decoration only, and can come later as relief without holes.

## Buttons and light

- Both keys and the light's lens are one printed plate. Each 30 mm key sits on a tongue that flexes
  at its back edge, with round ends to the slots so the root does not crack. The tongue is wider
  than the key's hole, so the key can't be pulled out (_tested_).
- A spacer frame under the plate stands on the switch board and holds the plate against the key
  bed's top. Stops on the spacer catch each tongue after the switch clicks, so a slammed key loads
  the stop, not the switch (_tested_).
- Previous shows two raised triangles pointing left, Next two pointing right (_tested_).
- The status light is an RGB LED on the switch board, under a lens in the key plate between the
  keys. Print the plate in translucent PETG.
- Untested: whether the tongues survive a two-year-old's pressing. Print a test plate in PETG first,
  press it a few thousand times, and check that it doesn't creep or crack.

## Printing

| Part           | Orientation                             | Material         |
| -------------- | --------------------------------------- | ---------------- |
| key bed        | upside down, its top on the bed         | PETG             |
| key plate      | flat, keys up                           | translucent PETG |
| key spacer     | flat                                    | PETG             |
| front part     | face down, the window face on the bed   | PETG             |
| reader carrier | flat, the card's side on the bed        | PETG             |
| body           | on its back                             | PETG             |
| base           | flat                                    | PETG             |
| sole           | flat                                    | TPU              |
| weight lid     | flat                                    | PETG             |
| cable clamp    | upside down, the screw heads' face down | PETG             |

None of these should need supports. The CAD is code (build123d); see
[ADR 0005](adr/0005-cad-as-code-with-build123d.md).

## Assembly

1. Slide the reader up the carrier's rails, and the carrier up the grooves in the front part.
2. Put the key plate into the key bed, the spacer on it, and screw the switch board to the pillars.
3. Put the weight in its tray and screw the lid on. Fit the ESP32 in its cradle, plug the cable in,
   and screw the clamp over it.
4. Stand the key bed, the front part and the body on the base, and screw them on from below.
5. Stick the sole on.

## Open

- The wiring: how the reader's and switch board's cables reach the ESP32, and their room.
- Whether the box slides or tips on a real table when she pushes a card in, with the weight in.
