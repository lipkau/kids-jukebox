# 0038 · Reader board: screw mount instead of locating pins

Date: 2026-12-29
Status: accepted
Supersedes (in part): [0032](0032-sundae-fewer-parts.md), the 2.5 mm locating-pin bullet.

## Context

The PN532 board rests on two braced pedestals whose Ø2.5 mm pins pass through
two of its holes. The pins locate the board but do not clamp it: the board can
lift and rattle, and the keepers under the floor only limit upward lift by
0.4 mm. The owner wants the board screwed down instead.

## Decision

- The locating pins are removed. Each pedestal top becomes a flush seat for an
  M3 heat-set insert (Ø4.0 × 5.7 mm) pressed in from above; the pedestal is
  2 mm taller than before so the insert is buried with 2.7 mm of material
  beneath it.
- The board keeps its bearing height: the pedestal top stays at `reader_z`, so
  the coil coupling distance does not move.
- Two M3×8 pan-head screws pass from above through two of the board's holes
  (drilled to Ø3.4 mm) into the inserts. The screw shank, not a pin, centres
  the board once tightened.
- The 0.4 mm keeper rings under the floor stay: they limit lift before the
  screws are in and add stiffness afterwards.

## Alternatives

- Keep the pins and add screws beside them: the pins become redundant and the
  board would bear on two heights.
- Self-tapping M3 into the PETG pedestal: holds after one assembly, creeps and
  strips under service cycles; the repo precedent is heat-set inserts.
- Nut on the underside: no access under the tray floor at the pedestals.

## Consequences

- Hardware: two additional M3 heat-set inserts and two M3×8 pan-head screws per
  player (shopping list updated: 16 inserts).
- ADR 0032's pin bullet is superseded; its tray, keeper and shift reasoning
  otherwise stand (the board is now clamped, so shift before tightening is
  irrelevant).
