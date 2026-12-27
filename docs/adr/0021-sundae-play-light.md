# ADR 0021 · Test a stationary light beneath Play/Pause

Status: bench trial for Concept B. Extends [ADR 0016](0016-sundae-keys.md)
and [ADR 0018](0018-sundae-key-colours.md). Extended by [ADR 0024](0024-sundae-play-liner.md).
[ADR 0029](0029-sundae-strip-route.md) supersedes the stationary LED trial.

## Decision

Use the Play/Pause symbol to show a child when a command failed. Test one
stationary RGB pixel between the four switches, with its leads routed
through the travel stop. A single flange joins the three printed marks
inside the key. It is wider than the light well so the cap captures it.
The stop carries the press load and the switch stems keep their contact pads.

Keep the trial separate from the standard print jobs. The diffuser and
cap share layers, so the original single filament change cannot reproduce
this key. Check light transmission, bridge quality, press force and retention
before deciding whether to adopt the design. The LED board needs mechanical
restraint before installation.

## Alternatives

- [CHERRY MX2A RGB Black](https://www.cherry.de/en-gb/product/mx2a-black)
  directs light from a separate PCB-mounted LED. The four switches sit
  near the corners, away from the centre of the symbol.
- A pixel on the moving cap would flex its wires on every press.
- A separate indicator on the cover would be visible during a press but
  would require a new opening or a thin section in the enclosure. For the
  trial, show the error after release so the child's hand clears the key.
