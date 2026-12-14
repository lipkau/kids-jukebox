# ADR 0007: Printed picture cassettes for concept A

Status: accepted, 2026-12-13. Supersedes [ADR 0004](0004-cards-not-printed-cartridges.md)
for concept A.

Partly superseded for the closure: by [ADR 0011](0011-bonded-back.md), and then by
[ADR 0012](0012-tag-sealed-at-a-print-pause.md), which prints the cassette in one piece.

## Decision

Print a chunky cassette for each title: a shell with the picture recessed in its face and a thick
lip along its top edge, and a flat back that snaps into the shell for good. The tag lies sealed
between them, in a ring on the back's inside, close to the reader.

- **The lip is the grip.** It stands out 4 mm behind the body, as on a real cassette, and rides
  above the player's top, where she pinches it. It is too thick for the slot, so the cassette only
  goes in lip up.
- **The back snaps in; no glue.** Six hooks on the back spring into grooves inside the shell's
  walls. Their catches are square and nothing outside reaches them, so the back does not come off
  again. It sits flush in a rebate, with no edge to pry at.
- **No glue for the tag either.** A tube from the inside of the face stops the tag 0.2 mm short of
  lifting out of its ring.

## Why

The owner found the ID-1 card too thin and the player hard to recognise. A cassette gives a
toddler something to hold, leaves room for reels below the picture, and keeps the tag enclosed
even if the picture tears off. The owner asked for a cassette made of as few pieces as possible,
with the tag held without glue, and for the lip of a real cassette instead of grip grooves.

Each title costs print time, about 45 cm³ of plastic if printed solid, and two parts. The hooks need
testing: they bend less than 2 % as they snap in, but the back prints flat, so they bend across
their layer lines, PETG's weak direction. Print a back and a shell, click them together and pull
before printing a library, and test the grip after drops and chewing.

## Alternatives

- **One print, the tag dropped in at a pause.** One part and no assembly, but the print must
  bridge over the tag while it sits under the hot nozzle, and every title needs a printer stop.
- **A glued back.** Simple, but the joint depends on glue and clamping done well, every time.
- **Screws.** Easy to make and to undo, which is why not: a screwdriver opens the cassette.
- **The laminated card.** It costs less but has little to grip.
- **A removable sleeve.** Parents could swap the card, but a child can separate the two.
