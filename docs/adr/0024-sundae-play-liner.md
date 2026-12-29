# ADR 0024 · Line the lit Play key in black

Status: bench trial for Concept B, 2026-12-23. Extends
[ADR 0021](0021-sundae-play-light.md) and [ADR 0020](0020-sundae-tool-assignments.md).
[ADR 0029](0029-sundae-strip-route.md) supersedes the stationary LED trial.

## Decision

Return to the light through the printed symbol. The first bench print showed
the symbol lit well, but the red cap glowed around it. Print a black PETG
liner in the same key: 0.8 mm round the light well and the flange edge, and
0.6 mm over the flange, under 1.2 mm of red. Only the symbol's necks pass
through it. Use tool 6 for Prusament PETG Jet Black. A translucent symbol
filament, if the trial needs one, moves to tool 7.

The key stays one moving part with no wires, and the lid stays unchanged.
Three materials now share layers, so the key needs a wipe tower. The first
white bridge sits at Z = 10.4 mm with 0.2 mm layers.

## Alternatives

- A halo held in the lid round the key: a 3 mm light guide against a
  shoulder, a black mask, two screwed carriers and two-pixel strips. It needs
  a machined optical step and a harness that travels with the lid. The bench
  print already showed the symbol is bright enough.
- Paint or tape inside the well would wear off with every press and can't
  be reproduced from the print files.
- A black cap would not leak light, but it breaks the key colours of
  [ADR 0018](0018-sundae-key-colours.md).
- A thicker red wall would dim the glow but not stop it, and adds mass to
  the moving key.
