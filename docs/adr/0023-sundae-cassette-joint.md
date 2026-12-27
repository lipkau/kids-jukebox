# ADR 0023 · Key the cassette frame and print the pane in

Status: Concept B prototype, 2026-12-23. Superseded by
[ADR 0027](0027-sundae-cassette-top-load.md). Extends [ADR 0014](0014-sundae-cassette.md)
and [ADR 0018](0018-sundae-key-colours.md). Extended by [ADR 0025](0025-sundae-sourced-parts.md).

## Decision

Glue the frame to the core with a tongue in a groove that runs round the edge.
The tongue sets the frame's position, and the glue on the groove walls takes a
pull in shear rather than peel. The groove is 0.4 mm deeper than the tongue,
so excess epoxy collects in it instead of reaching the pane or the card.
Both parts of the joint stop at the card opening and the push port.

Drop a square-cut pane into the frame at a print pause and print a ledge over
its long edges. The card travels in one 0.4 mm space from the push port to the
right opening, sized for 120–150 g/m² card.

Store both insert pauses, for the NFC sticker and the pane, in the 3MF files.
Store each pause 0.05 mm above the last open layer. PrusaSlicer then pauses before
the next layer at any layer height. Mark the files as PrusaSlicer projects
without a printer, print or filament profile, because PrusaSlicer loads a stored pause
only from a project.

## Alternatives

- A flat bond needs alignment by eye. Both card openings interrupt it, and a
  thrown cassette loads it in peel.
- Screws, or a frame clamped over the whole core, need no glue. Thirty
  cassettes would need more than a hundred screws. A printed clamp bends across its
  layer lines, where PETG is weakest.
- A pane glued into the frame depends on adhesive near the viewing area.
- A card recess in the core puts a 40 mm bridge 0.4 mm above the bed. Any sag
  closes the card space.
- A one-piece cassette with the card under printed rails needs no pane, but
  leaves the picture exposed to a toddler.
- A manual pause is easy to forget. The cover over the NFC sticker then prints
  without the sticker inside.
