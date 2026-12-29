# ADR 0031 · Guide the cassette onto one recessed switch

Status: Concept B bench prototype.
Supersedes [the three-switch seat](0030-sundae-cassette-seat.md) and the shoe dimensions in [the separate shoe decision](0028-sundae-cassette-bottom-down-shoe.md).

## Decision

Keep the straight drop and the two TPU detents.
A 78 × 16 mm shoe projects 9 mm below the cassette and presses one captive button in the well.
Its 2 mm lower bevel and the 1.4 mm flared entrance guide a skewed start.
Once seated, 5.6 mm of parallel walls overlap with 0.5 mm clearance per side.
The cassette rests on the well floor with 0.4 mm left below the shoe.

The previous front location would cut into the orientation notches.
Moving the shoe centre 11.5 mm towards the middle leaves those notches intact and puts the button 12 mm forward of the cassette centre.
Moving the PN532 and tag rearward leaves 3 mm between their centres in plan and keeps the deep channel clear of the reader.
The new tray moves the reader supports and the front cross braces together.
Use a matched set of prints.

## What the switch proves

At full seat the button depresses the stem 2.2 mm.
A nominal 2 mm make point leaves 0.2 mm of travel after closure.
For a rigid cassette, lifting the rear 1 mm around the front edge of the flat underside raises even the nearest edge of the button footprint by about 0.26 mm.
The nominal margin is therefore small.
The CAD tests check initial closure in eight tilted poses, not the release point of a real switch.
Print variation, flex and switch hysteresis can erase that margin.
Measure make and release separately with the actual switch and reject early closure, late release or unreliable operation at rest.
Changing the plunger length changes both thresholds.

## Alternatives

- Three switches sample three points directly but add wiring and spring force.
- A single switch at the old front position can close while the back remains raised.
- Rear retaining lips require angled insertion and introduce projecting edges that can break.
- A fully tapered shoe can wedge under pressure, making removal difficult.
