# 0040 · No jack; USB pass-through at the back-wall centre; square seam edges

Date: 2026-12-29
Status: accepted
Supersedes (in part): the jack fork of [ADR 0032](0032-sundae-fewer-parts.md) and,
through it, the sourced jack and its bridge of [ADR 0025](0025-sundae-sourced-parts.md).
Amends [ADR 0039](0039-usb-c-passthrough.md): the pass-through moves to the wall centre.

## Context

The owner dropped the audio/power jack from the product: there will be no jack
plug, so the PJ-005A, its bore through the back wall, the seat block and the
well-floor fork with crush ribs all become dead geometry. Power and data come
over the USB-C bench cable instead, and the owner wants that cable to leave the
case at the back-wall **centre** — the place the jack bore used to occupy —
clamped between tray and cover by the pass-through nose of ADR 0039.

Separately, the tray top rim and the cover skirt edge each carried a 0.7 mm
round-over at the case seam. With both rounded, the two halves meet on a groove
instead of on faces; the owner wants the seam edges square so the parts sit
flat on one another, with the part heights unchanged.

## Decision

- Remove `jack`, `plug`, `jack_support`, `jack_fork` and the `_axial` helper from
  `hardware.py`, the jack bore/posts/seat from the tray and the fork from the
  well floor, together with the jack dimensions in `dims.py` and the jack/plug
  proxies and tests. The back wall is solid wall again except for the USB
  pass-through.
- The USB pass-through (slot, round channel, cover nose) centres on the back
  wall: `usb_x = 0`. The cable drops in from above, seats in the lower channel
  half against the solid wall below the axis, and is closed round by the nose.
- The 0.7 mm seam round-over is removed from both shells in `_shell`; the bed
  chamfers stay. Tray top edge and cover skirt edge are now square and meet
  face-to-face at the seam. Part heights are unchanged.
- Reinforcement on both halves: two towers (3 mm wide, 2.5 mm proud) on the
  tray's inner back wall, floor to seam, outboard of the cover rib stubs so
  the two never interfere. The buttress stubs behind the nose edges are split
  at the seam into two volumes with a single colour change there: the lower
  stubs (model z 15.1..20) live in the nose volume (tool 2) and merge with
  the nose into one blue object, carrying 0.2 mm into the nose face so the
  cable-clamp load passes nose-into-stub; the upper stubs (z 20..28.1) live
  in the body volume (tool 4) and tie the skirt wall back toward the lid.
  The blue stubs run straight through and finish flush with their red
  counterparts at the seam plane - in print the blue stub stands on the red
  stub below it (same footprint), so no wedge is needed there; the red
  stubs' free end tapers on a 45-degree wedge growing out of the skirt wall
  (FFF self-supporting). The slicer shows exactly one red-to-blue change, at
  the seam.
- The nose volume overlaps the body 0.5 mm across the seam (the body slot
  stops at the seam) so nose and shell fuse into one solid instead of
  touching on a plane.
- The ribs stop short of the key-window rim: the TPU surround seats at that
  rim in the cover and keeps the clearance there.
- Power: USB-C is the permanent supply ([ADR 0041](0041-permanent-usb-c-power.md));
  the Mean Well row left the bill of materials.

## Alternatives

- Keep the jack and put the USB pass-through beside it: rejected, the owner
  confirmed there is no jack plug.
- Keep the seam round-over and shim the groove: hides the misfit instead of
  removing it, and the owner asked for flat seating.
- Move the pass-through to the socket axis (`esp_x`): the cable would run
  straight out of the devkit, but the owner wants the centre; with the jack
  gone the centre is free.
