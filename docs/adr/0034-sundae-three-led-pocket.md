# ADR 0034 · Three-LED pocket cap for the moving Play strip

Status: Concept B bench prototype, 2026-12-28.
Supersedes the two-pixel cap and its two support rails in [0029](0029-sundae-strip-route.md).
The slot and channel routing of [0029](0029-sundae-strip-route.md) and
[0032](0032-sundae-fewer-parts.md) stay as they are; the deck keeps its wire path.

## Decision

The Play cap carries a rectangular pocket that is the negative of a three-LED strip
section (22 x 12 mm plus 0.4 mm clearance), open at the bottom. The strip is inserted
from below after the print and bonded with CA glue to the white symbols, which print
in SUNLU PLA+ IVORY WHITE. The pocket top face is the hard stop: the strip,
inserted from below, rests against it with its LED tops exactly `strip_gap` (2 mm)
under the diffuser underside, so the optical gap is set by geometry and stays
constant through a press. A drop of CA on the pocket ceiling fixes the strip.

One variant is exported (light window under the symbols); the A/B split was
identical geometry and collapsed. The black liner with its 0.6 mm top mask keeps
the light confined to the three white marks.

The two black support rails of the two-pixel trial are removed: they sit in the
insertion path of the strip and obstruct the bench test without carrying load.

The key deck lead inlet becomes a stadium section (2.8 x 4.5 mm, fully round ends)
so the lead bundle bends into the channel around smooth corners instead of square
hole edges. Its top opening flares into a bell-mouth - from zero radius one radius
(1.4 mm, seven 0.2 mm layers) below the deck top to full radius at the surface -
so the leads bend around a trumpet instead of a 90 degree edge.

## Alternatives

- Two-pixel cap with rails: the rails stand in the insertion path; the tested
  three-LED section already covers triangle and both bars with one strip.
- Co-printed LED pocket: the wires would flex with every press; [0021](0021-sundae-play-light.md)
  rejected flexing leads.
- Square inlet corners: the bundle cuts on the hole edges when it bends.
