# ADR 0009: Seven prints; the case holds the parts

Status: accepted, 2026-12-15

## Decision

Concept A is seven prints: front, back cover, base, sole, key plate, switch tray and cassette.
What other designs make as separate brackets grows from these.

- The back cover carries the cream handle, the roof over the cassette slot, a shelf that traps the
  steel weight, and the boss for the power jack.
- The base carries the reader's wall and rails, the controller's cradle with its clips and stops,
  the weight's tray, and the cradle behind the power jack.
- The switch tray holds three Omron B3F-4050 tactile switches directly, wired by hand, and clamps
  the key plate to fins on the front.

Each print that remains is separate for a reason: the front and back cover so the parts inside
can be reached; the base because everything inside is fitted to it before the shell goes on; the
sole because it is TPU and goes on over the screws ([ADR 0006](0006-one-sole-instead-of-feet.md));
the key plate because it is translucent and its tongues must flex; the tray because the switches
are wired before it clamps the plate; the cassette because it is the card
([ADR 0007](0007-picture-cassettes.md)).

## Why

The person printing it asked for fewer parts. Every part merged here prints without supports in
its part's orientation: the cover prints back down, so the handle, shelf and slot roof grow from
the bed or the back wall, and the base prints upright, so the rails, cradles and tray rise from
it. Compared with the first layout this saves four prints, four screws and a switch board.

Changing the reader or the controller now means reprinting the base.

## Alternatives

- **Separate brackets** for the reader, the weight and the handle. Easier to change one, but more
  prints, more screws and more to assemble.
- **A reader wall on the front.** It would bridge the width of the cassette pocket.
- **A fixed lid on the weight's tray.** It blocks putting the steel block in from above.
- **Keys and tray printed together.** The switches would be enclosed before they are wired.
- **A PCB for the switches.** Locates them well, but another fabricated part for three contacts.
