# ADR 0007: Printed picture cassettes, the tag sealed in at a print pause

Status: accepted, 2026-12-15. Supersedes [ADR 0004](0004-cards-not-printed-cartridges.md) for
concept A.

## Decision

Print a chunky cassette for each title, in one piece, face down. The picture is a sticker in a
recess in its face, and a thick lip along its top edge is the grip.

- **The lip is the grip.** It stands out 4 mm behind the body, as on a real cassette, and rides
  above the player's top, where she pinches it. It is too thick for the slot, so the cassette only
  goes in lip up.
- **The tag is sealed in at a pause.** A closed pocket, 25.6 mm across and 1.6 mm deep, sits 2 mm
  under the back. The print pauses after the layer at 10.0 mm, a 25 mm NTAG213/215 coin tag up to
  1 mm thick drops in, and the next layers bridge over it. That leaves 0.6 mm of air over the tag:
  a layer, plus the 0.2 mm a thick bridge can hang below its layer.
- **The 3MF carries the pause and the roof's settings**: thick bridges off and ten top layers on
  the cassette object, so the 2 mm over the tag is solid. Check both in the slicer's preview; a
  slicer that imports the file as geometry only drops them.
- Every cassette is the same print, so slice it once and save the project. Before a batch, break
  one open at the tag and check the roof is fused and the tag flat and readable.

## Why

The owner found the ID-1 card too thin and the player hard to recognise. A cassette gives a
toddler something to hold, leaves room for reels below the picture, and keeps the tag enclosed
even if the picture tears off.

The tag fits the small-parts cylinder, so it must never come out, and the owner wants it held
without glue. Any opening, a slot or a separate back, needs a closure, and the closure is the weak
point. A pause leaves no joint: the tag lies in fused plastic under 2 mm of solid layers. The
nozzle passes at least a layer above a flat coin tag, and coin tags embedded this way in PETG are
common practice.

The cost is one printer stop per title, and a tag that can never be swapped: a dead tag means
reprinting the cassette. A new title only means mapping a new ID in Home Assistant
([ADR 0003](0003-tag-is-only-an-id.md)).

## Alternatives

- **A separate back on snap hooks.** The back prints flat, so the hooks bend across their layer
  lines, PETG's weak direction, and small hooks break.
- **A glued back.** A structural adhesive qualified on PETG, a jig and a cure for every title, and
  when one joint fails the tag is free.
- **A slot in the edge, closed by a plug.** A plug a parent can push home is one a toddler's teeth
  can work on, and once out, the plug and the tag are both small parts.
- **Heat-staked pins** through holes in a back. No glue, but a soldering iron and a seam per title.
- **Screws.** A screwdriver opens the cassette.
- **A sticker tag under the picture.** It peels off with the picture.
- **The laminated card** of ADR 0004. It costs less but has little to grip.
