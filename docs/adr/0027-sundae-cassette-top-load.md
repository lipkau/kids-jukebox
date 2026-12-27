# ADR 0027 · One-piece cassette, top-loaded picture

Status: Concept B prototype, 2026-12-25. Extends [ADR 0014](0014-sundae-cassette.md)
and [ADR 0012](0012-reusable-media.md). Supersedes the glued joint and the
side-fed card of [ADR 0023](0023-sundae-cassette-joint.md). Superseded in
part by [ADR 0028](0028-sundae-cassette-bottom-down-shoe.md): the upright
one-piece orientation, the nose reliefs, the notch-seated detents and the
body-versus-noses colour split are amended there; the top-load decision stands.

## Decision

Print the cassette as one part, upright, without adhesive. The frame and the
core melt into a single body; the tongue-and-groove joint and its epoxy are
gone.

The picture and a transparent film of the same size load from above into a
≈ 94 × 42 mm recess ≈ 1 mm deep. Six noses (three per long side) overhang the
recess opening by 1–2 mm and clamp the stack by snap; 45° faces on both sides
keep the noses printable without support, act as lead-ins, and block tools.
Small reliefs at the noses let a parent lift the stack out. The film covers
the picture, closing the exposure gap that sank the one-piece rail idea in
ADR 0023.

The NFC sticker stays in the printed cylinder near the cassette floor, as in
the superseded design, so the tag stays enclosed and close to the reader. The
part now prints upright, so the cylinder starts 1–2 mm above the floor and the
insert pause moves from 10 mm to just above that skin; the following layers
close the sticker in.

A second print volume, the noses only, carries an accent colour. The colour is
a variant parameter: the build exports several colour variants of the same
geometry, as it does for the keys.

## Alternatives

- Gluing the frame to the core (ADR 0023) needs a parent with epoxy and gives
  the child a removable seam.
- A side-fed card needs a wiper and a pusher and traps the picture in a 0.4 mm
  slot a toddler can pick at.
- A removable snap-on bezel (considered in review) keeps a second component
  and a seam the user asked to remove.
- Printing the tag near the top on the picture lengthens the air-plus-plastic
  path to ~15–17 mm and was rejected on reception risk; a hollow underside was
  rejected because an opening, however small, invites a child at the tag.
- Spring arms instead of the snap rim print in the weak direction of the layer
  lines and break.
