# ADR 0016 · Four independent contacts under each Sundae key

Status: prototype decision, 2026-12-16

## Decision

Let the cap rock and wire four normally open switches in parallel. The first
contact closes the circuit. The last to release ends the press. The lower mask
limits movement and the cover retains the flange. Metal inserts allow servicing.

## Alternatives

- One switch is cheaper but a press near the corner requires a stabiliser or
  sliding guides. The fit of those guides would affect the force.
- Foam return strips can take a compression set. Printed hinges concentrate
  cyclic strain at the root. Both make it hard to predict the force over time.
- Four switches cost more and can produce an extra event if contacts chatter.
  A short delayed release bridges the handover. Check the effect on rapid taps.

## Estimates

Each [MX Black switch](https://www.cherry.de/en-us/product/mx2a-black) nominally
closes at 2 mm and 0.60 N. The flat cap rests on their stems with 0.2 mm
preload and can rock slightly.

| Press                         | Estimated finger force at first contact | Estimated finger movement |
| ----------------------------- | --------------------------------------- | ------------------------- |
| Dead centre                   | 2.4 N                                   | 1.8 mm                    |
| 4 mm inside a straight edge   | 1.3–1.4 N                               | 1.9–2.0 mm                |
| 4 mm inside a diagonal corner | About 1.2 N                             | 1.8–1.9 mm                |

These are design estimates. The edge model pivots a rigid key on the opposite
flange and balances moments. It assumes each spring rises linearly from 0.30 N
to 0.60 N at 2 mm. It omits cap weight, friction, flex, tolerances and contact
bounce. The centre stop acts at 3 mm and the outer rim at 3.2 mm. Under the
nominal tilt model the nearest stem can reach at least 2.64 mm before a stop
in any direction. The small extra margin is sensitive to print accuracy.
A switch life rating does not establish a life for this assembly.
