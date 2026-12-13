# Concept A: cassette player

Drop a picture cassette into the slot on the right, picture facing forward. Pull it out to
pause. The two piano keys on the left skip back and forward. The box is a remote for
[Home Assistant](design-brief.md). The round grille is a pattern of blind grooves with
1.4 mm of plastic behind them. There is no speaker or volume control.

The blue case is 228 mm wide, 68 mm deep and 100 mm high. The solid arch adds 36 mm and
the TPU sole adds 1.5 mm. An 8 mm indentation suggests a handle without leaving a loop.
The renders show a proposed colour scheme and a sample train print. The cream frame, grille
accents and arrow colours are surface finishes. The STEP and STL files contain no paint.

## Making a title

1. Print the two halves of the 100 × 70 × 14 mm cassette. The reels, tape scale recess,
   lower trapezoid and three grip grooves are part of the face. The scale markings are paint.
2. Check the UID and read range of a 25 mm NTAG213 or 215 in the back pocket before bonding.
   The model allows a 0.4 mm inlay with 0.2 mm clearance. Fix it inside and permanently
   bond the full back to the face, including a continuous perimeter and a ring around the
   pocket. Clamp flat for the adhesive's full cure. The pocket has 1 mm of plastic behind it.
   See [ADR 0007](adr/0007-picture-cassettes.md).
3. Glue an 80 × 30 mm picture into the front recess. Keep the whole stack including laminate
   and adhesive within 0.6 mm. Trim for fit and bond every edge. The picture never retains
   the tag. Map the UID to the title in Home Assistant.

The filament target is about 20 g. Check slicer mass before committing to a library. The
full-size back alone takes about 14 g in solid PETG, so expect to exceed the target with
ordinary shells and sparse infill. Measure mass and test strength together.

## Loading and reading

The funnel leads to a 101.6 × 15 mm well. The cassette stands on ribs, with 12 mm exposed
and a 38 mm thumb opening. The window shows the whole print and both reels. The well walls
separate the electronics from a straight chute through the base and sole. Lift the player to
clear crumbs underneath.

The PN532 faces the tag through its 1.2 mm carrier. Even with the cassette against the front
frame, the tag plane is at most 3.8 mm away. The model centres the tag on the board and checks
20 mm clearance from the other metal hardware. Confirm the antenna location, harness routing
and read range with the actual board. A reversed cassette puts the tag further away.

## Printing and assembly

Use PETG except for the TPU sole. The intended orientations avoid separate supports. Check
the short bridges over grooves and rail lips in the slicer.

- Print the front on its face and the rear shell on its back. Print the reader carrier on
  the well face. Print the cassette face on its bond plane and the back with its pocket up.
- Print the inset key bed upside down, the translucent key plate keys up, and the spacer flat.
  Both 30 × 25 mm keys flex on tongues wider than their openings. The plate also diffuses
  one RGB light. Fit the plate, spacer and switch board over the pillars and screw the board
  down. The spacer stops the tongues after the switches click.
- Slide the reader up the carrier rails and the carrier into the front grooves. Wire the
  boards. Engage the side lips and bond the key bed against the underside of the roof across
  the seam. Its flange overlaps the roof by 3 mm. Service the internals through the base.
- Print the base, weight lid and sole flat and the cable clamp screw heads down. Screw the
  lid over the 40 × 35 × 10 mm steel weight. Clip the ESP32 into its cradle, connect USB-C,
  and screw the bar over the cable on its saddle. The nominal squeeze is 0.4 mm. Route the
  cable through the low rear notch.
- Align the reader keepers, fit the four base screws from below and bond the
  [one-piece sole](adr/0006-one-sole-instead-of-feet.md) over all four heads.

## Prototype checks

The [fit tests](../cad/tests/test_fit.py) check nominal geometry. Before child use, verify
adhesive and finish suitability, drop and chew resistance, finger access to the empty well,
seam and sole retention, cable pull, stability and repeated key travel. Check that the tag
stays inaccessible after abuse. The actual wiring, tolerances, flex life and strength of
the bonded joints remain unverified.
