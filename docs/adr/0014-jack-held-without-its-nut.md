# ADR 0014: Hold the jack by its collar and a cradle on the base, without its nut

Status: accepted, 2026-12-15. Supersedes the jack's mounting in
[ADR 0013](0013-barrel-and-usb-together.md) and [ADR 0010](0010-power-and-controller.md).

## Decision

Mount the PJ-005A panel jack without its nut and washer. They stay in the bag.

- Its thread fills a bore through a 5.9 mm panel, as long as the thread and 0.2 mm more, so the
  tip sits just below the back face and the plug's overmould rests on a flat back. The bore
  takes side loads.
- Its 11 mm collar bears on the inside of the panel, in a 28 mm boss. That takes pulls.
- A cradle on the base rises behind the collar as the shell goes on. Its fork, open above for the
  jack's body, takes pushes.
- Two ribs on the cradle flank the centre pin's solder tab, so the jack cannot turn.
- Nothing is loose behind the plug: the outside shows a flat back with an 8.3 mm hole and the
  thread's end in it.

## Why

ADR 0013 put the nut and washer in a hexagonal pocket at the bottom of a 16 mm well in the
outside of the cover. The review found the pocket too big for the nut in one reading of the
drawing, and there was a deeper fault in every reading: the nut and washer sat where she could
reach them. If the threadlocker let go, they came out, and both fit the small-parts cylinder.

The drawing (CUI, 2017) gives a 10.0 mm nut across its flats; the review read 10.8 mm across its
corners. The current Same Sky drawing could not be fetched to settle it. Without the nut, it
does not matter.

A plug pulled out pulls the collar against the panel. A plug pushed in pushes the collar into the
cradle, which stands on the base, which is screwed to the cover. A plug levered sideways bears on
the bore through the full 5.7 mm of thread. A plug twisted turns the solder tab against a rib.
The leads to the board are loose, so none of these loads reaches the board.

The cradle replaces the well's two unsupported annular steps with a flat back and a straight
bore, which prints without support. The fork rises from the base like the reader's carrier,
which already meets the shell the same way.

The jack must stay in the bore while the shell goes down, because the cradle only holds it once
the base is on: a strip of tape across the back face does it.

## Alternatives

- **The nut in a trap under an outer skin.** It cannot fall out, but the skin is a 10 mm bridge,
  the nut still loosens inside, and fitting it means threading the jack into a nut you cannot see.
- **The nut in a hexagonal pocket in an outside well** (ADR 0013). Loose hardware within her
  reach.
- **The nut outside, tightened with a socket and potted** (ADR 0010). Same, plus a mess of
  potting compound.
- **A PCB-mount jack on a small board in a slot.** A second board to buy and mount, and the slot
  becomes the load path.
