# ADR 0035 · Plug-on cap for the cassette seat switch

Status: Concept B bench prototype, 2026-12-29.
Supersedes the free-resting plunger of the seat switch introduced with the
integrated seat parts in [0032](0032-sundae-fewer-parts.md).

## Decision

The seat switch keeps its MX footprint in `seat_shoe_plate`, but the button
becomes a plug-on cap: a cross socket (0.2 mm clearance per side, 1.0 mm
deep) grips the stem on four faces, so the cap cannot cock when the cassette
shoe presses it. The Ø10 column top sits at the seated shoe bottom; at rest
the stem spring holds the cap one `seat_stroke` (2.2 mm) higher. The finger
ring lands on the housing top exactly at full press - a hard stroke stop at
the designed travel.

The plate carries a ring wall with 0.1 mm clearance to the switch flange,
which keeps the switch laterally captive; vertical retention is the flange
seat itself, so the switch stays serviceable. The floor window under the
trench widens to Ø10.6 so the column peeks through it with 0.3 mm per side -
the visual confirmation that the stack is seated.

No glue anywhere in this stack.

## Alternatives

- Gluing the plunger into the tray socket: rejected by the owner; adhesive
  on PETG does not hold against the shoe's shear.
- Free plunger on the stem cross (previous design): point contact on the
  cross arms lets the cap cock and the shoe miss it.
- Guiding the column through a boss in the floor: the trench void leaves no
  coaxial material at `contact_y`; a boss would need support or bridging and
  would fight the bottom-down print of the floor.
