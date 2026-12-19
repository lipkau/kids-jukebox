# ADR 0019 · Group the INDX keys by cap colour

Status: prototype decision for Concept B, 2026-12-19. Extends
[ADR 0018](0018-sundae-key-colours.md).

## Decision

Offer a separate INDX package. Put Previous and Next together on one plate
and Play/Pause on a second plate. Keep four PETG spools in fixed slots across
both jobs. Reuse the individual key meshes and translate every vertex of
both volumes together. Leave the 3MF build item at identity.

With PrusaSlicer 2.9.2, eight simulated 0.4 mm tools and 0.2 mm layers,
each job switched tools once. The combined layout switched 62 times because
two different cap colours occur on the same layers. These are slicer results.
Tool order and changes can vary by profile.

## Alternatives

- The combined layout needs one start and no plate clearing between keys.
  Include it as an alternative for anyone who prefers that trade-off.
- Assigning tools 1 and 2 to every key works for the general download.
  A four-colour run would require remapping Play/Pause.
- A build-item translation leaves vertex coordinates unchanged. In a
  PrusaSlicer 2.9.2 round trip the caps moved but their symbols stayed at
  the origin. Baking the translation into both volumes kept them aligned.
