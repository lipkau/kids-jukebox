# ADR 0028 · Cassette prints bottom-down; the shoe becomes a separate press-fit part

Status: Concept B prototype, 2026-12-26. Supersedes in part [ADR 0027](0027-sundae-cassette-top-load.md):
its upright one-piece orientation, its snap-notched nose reliefs, its
notch-seated detents and its body-versus-noses colour split. ADR 0027's
top-load decision — a recess whose stack is clamped from above by noses —
stands.

The shoe dimensions are superseded by [ADR 0031](0031-sundae-guided-shoe.md).
The pause height is superseded by [ADR 0033](0033-sundae-tag-pause.md).

## Decision

Print the cassette body **bottom-down, without its shoe**. With the shoe
integrated, ~89 % of the body underside (6 248 of 6 996 mm², measured) is an
unsupported overhang at the shoe step, and the print notes forbid support in
the detent gaps and the tag pocket. The shoe becomes its own part: a
68 × 11 × 5.2 mm block printed flat beside the body, tenon up. Its top 2 mm
press into a matching pocket in the body's bottom — interference fit, no glue,
because CA on PETG adheres weakly — and the remaining 3.2 mm key the cassette
into the player's trench exactly as the integrated shoe did.

With the shoe off, the body's bottom is a flat 106 × 66 mm face on the bed:
the Ø27 mm tag pocket sits 2 mm above it with its ceiling bridging 2–3 mm,
and the deck, recess and noses all face up. The insert pause moves to
2.05 mm, at the bottom skin.

The noses become 45° wedges rooted at the recess floor: the ramp rises from
the wall to a top flush with the deck, so every layer is carried by the wall
or by the solid floor below and nothing needs support. Three per long side,
in columns at ±30 mm and the centre. The fingernail reliefs are gone; the
side walls stay smooth apart from the detent groove below.

Retention keeps the original form-fit. A smooth-wall variant was tried on
this branch and reverted: the cams then only preloaded the flat wall, which
leaves friction retention and no perceptible seat. The ramped detent groove
(1 mm deep, ~64° ramps) is restored verbatim from the pre-rework design, so
the TPU cams seat in it and the cassette clicks into place. The bench tests
cover insertion, extraction force and orientation mistakes as before.

The picture window follows the laminating pouch: the recess becomes
87 x 55 mm - the 86 x 54 mm pouch plus 0.5 mm per side - re-centred on the
body. The vestigial head-block skin cut is removed; it lay under the loaded
pouch anyway, and the enlarged window would have intersected it.

The colour split moves to the top fillet tangent: upper band and noses in one
tool (default Lipstick Red, tool 3), lower body and shoe in another (default
Jet Black, tool 6). The split line lies on a tangent surface, so neither band
grows a ledge on the outer wall. Variants swap the upper band's tool, as they
swap the accent on the keys.

## Alternatives

- Printing the one-piece cassette upright on its shoe (ADR 0027 as written)
  leaves the body underside unsupported; the forbidden supports would sit in
  the tag pocket and the detent gaps.
- Printing the body deck-down — the original design-note intent — becomes
  viable once the shoe is separate, but the noses and recess face down into
  the bed and the tag pocket opens upward: the tag would sit loose in an open
  pocket instead of being closed in by the following layers, which the
  child-safety rules do not accept.
- Printing the side walls perfectly smooth and relying on cam friction alone
  (tried on this branch): no tactile seat, and the pull force cannot be
  quantified from CAD; rejected after the bench review.
- A snap bezel, spring arms or a peg-and-socket shoe reintroduce a seam, a
  weak-direction feature or an overhang on the joint.
- Gluing the shoe: CA on PETG is weak and hands the child a removable part.
