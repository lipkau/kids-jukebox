# ADR 0020 · Keep five tools assigned across the INDX package

Status: prototype decision for Concept B, 2026-12-20. Extends
[ADR 0019](0019-sundae-indx.md) and [ADR 0017](0017-sundae-service.md).

[ADR 0024](0024-sundae-play-liner.md) adds a sixth tool for the light trial's liner.
[ADR 0026](0026-sundae-grip-strips.md) drops the TPU sole.

## Decision

Use the four key colours for the rigid parts. Reserve a fifth tool for
Prusament TPU 95A Jet Black. The flexible surround and card wiper print as
independent replacement parts. Use the same slots for individual keys as
for grouped keys so reprinting a single part needs no remapping.

The INDX package describes the spools with Prusa's [measured swatches](https://help.prusa3d.com/article/hueforge-filament-transparency-values-and-hexcodes_762314)
and assigns tool numbers. The general download keeps the CAD colours and
two-tool key convention. Neither download sets machine or filament profiles.

## Alternatives

- Extra colours for the hidden brackets and switch hardware would use
  more spools without changing how the player looks when closed.
- Manually selecting a tool on each import risks printing the flexible
  parts in rigid PETG or loading the wrong colours for a replacement key.
- Printing TPU directly onto the rigid shell would complicate replacement
  of the wear parts. Their service life still needs testing.
