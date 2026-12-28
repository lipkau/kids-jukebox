# ADR 0036 · Stiffened floor collar with end buttresses

Status: Concept B bench prototype, 2026-12-29.
Amends the floor of [0032](0032-sundae-fewer-parts.md); no earlier ADR is
superseded.

## Decision

The floor collar stands 9.4 mm tall around the shoe trench and snapped-feared
in handling at its original 2.0/2.5 mm walls. The collar walls are doubled
where the assembly allows it: the end walls go 2.5 to 5 mm and the front wall
2 to 4 mm, the latter by cutting a 1.2 mm relief pocket into the tray well
wall under the collar front (the pocket leaves 2.1 mm of tray wall).

The rear wall stays 2 mm. The reader board sits 0.5 mm behind the original
rear face and cannot move: its position sets the coil coupling. A doubled
rear face would intersect the board by 1.5 mm.

Two buttress wedges per end face (left and right of the centre) carry the
stiffening outward: full 3 mm depth at the collar foot, tapering to zero
0.5 mm below the collar top. The 0.5 mm keeps the wedge vertex off the
collar/plate seam plane, where it duplicated directed edges in the STL
tessellation.

## Alternatives

- Doubling the rear wall and moving the reader board: changes the coil
  position and with it the read range; rejected.
- Doubling the rear wall with a local notch over the board: the notch would
  remove the shoe's rear retention exactly where the board spans.
- Keeping all walls at 2 mm and adding only wedges: leaves the standing
  walls as they were, which is the complaint being fixed.
