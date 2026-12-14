# ADR 0011: Bond the cassette back on a continuous shoulder

Status: superseded by [ADR 0012](0012-tag-sealed-at-a-print-pause.md), 2026-12-15. Superseded the
hooks in [ADR 0007](0007-picture-cassettes.md).

Keep the ring and stop. Recess a 2 mm back inside a 1.6 mm rim and bond it all around.
Both prints lie flat. A broad joint avoids bending small hooks across layer lines. It costs
a clamping and curing operation per title. A failed joint could release a swallowable tag.
CAD checks containment with a full bond only. Validate adhesive compatibility, ageing,
peel strength and impact resistance before use. Discard damaged titles.

A slide-in slot needs a closure that teeth cannot remove. A loose plug is itself a hazard.
Printing over a tag at a pause would bridge 25 mm but exposes the inlay and adhesive to
hot PETG and risks a nozzle strike if it curls. Larger snaps still flex across layers and
concentrate load at a few points. The continuous joint keeps heat away from the inlay.
