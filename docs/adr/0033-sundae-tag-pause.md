# ADR 0033 · Pause for the tag once its pocket is complete

Status: Concept B prototype, 2026-12-28.
Supersedes the pause height in [ADR 0028](0028-sundae-cassette-bottom-down-shoe.md).

## Decision

`cassette` pauses after 3.05 mm instead of 2.05 mm.
At 2.05 mm only the 2 mm skin exists.
A 0.4 mm tag laid on it reaches 2.4 mm while the next layer prints at 2.2 mm, so the nozzle can hit it.
At 3.05 mm the 1 mm pocket walls are complete and the tag lies 0.6 mm below the last printed layer.
The next layer bridges the pocket.

## Alternatives

- Pausing at 2.4 mm clears a nominal tag but not a lifted edge or a thicker one.
- A shallower pocket shortens the gap above the tag but leaves less room for tag tolerance.
