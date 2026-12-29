# 0042. LED strip clamp: press-fit U pressed into the key channel

Date: 2026-12-29
Status: accepted
Supersedes: nothing - extends the 3-LED pocket design of ADR 0034.

## Decision

The 3-LED strip is retained twice: the CA bond between strip top and pocket
ceiling sets the optical gap and carries the optical duty, and a new single
printed part - the LED clamp - blocks the strip against falling out if the CA
ever fails. The clamp is a U in cross-section: an 8 x 2 mm web whose top face
contacts the strip back, a 1.2 mm shoulder band, and two 1.2 x 5 mm legs whose
outer faces press-fit the 12.4 mm key channel with 0.05 mm per side, with a
0.5 mm lead-in chamfer at the leg bottoms. It is pressed into the channel from
below after the strip is inserted; the pressure comes from the insertion
itself, the web carries no preload. It ships as its own file
(`02-LED-Klemme.3mf`, single tool, SUNLU PLA+ Ivory like the symbols) and
changes no other part.

## Alternatives considered

- Legs wrapping the strip sides: impossible in the channel - the pocket and
  channel give the 22 x 12 strip only 0.4 mm total clearance, so any side
  grip would sit in the cap wall.
- Detent snap features in the channel walls: a fussy second geometry for a
  part that only needs friction; rejected in favour of the plain press fit
  (user decision, 2026-12-29).
- Web preload on the strip back: rejected (user decision, 2026-12-29): the
  clamp is seated by pressing it in; a preload would fight the strip's own
  seat against the pocket ceiling.
- Integrating the clamp into the cap as a living feature: rejected - the cap
  prints in three tools and the clamp is a wear part; a separate part keeps
  both serviceable.

## Consequences

- One extra printed part and one extra file in the Lichtprobe package; the
  standard player parts are untouched.
- The clamp is printable web-down, legs up, no support.
- Service: the clamp can be prised out from below if a strip must be
  replaced; the press fit is sized for hand pressure, not for permanent
  retention.
