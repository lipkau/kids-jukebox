# Plan 2026-12-29 · Reader screws, USB-C pass-through, cleanup

Branch: continue on `seat-switch-mount` (or branch from it) — decide at start.
Gates as always: ruff + format, full pytest, clean build, mesh audit,
PrusaSlicer handoff.

## 1 · Reader board: screw holes instead of thin posts

Today the reader PCB rests on two thin pins on the floor (keeper pin with
5.4 mm relief, see `tape.floor` reader_holes loop) and the tray's reader
supports. Owner wants a screw hole at each post location instead of the
thin pin.

Open questions to settle before cutting:

- Screw size and direction: from below (head in the open tray underside,
  into a boss on the floor post) or from above into the board with a nut?
  Repo precedent is underside access (`screw_xys`, seat frame screws).
- Board hole size: 2.5 or 3.0 mm clearance? Board is the PN532 clone with
  4 holes? (measure `reader_holes` in dims, compare with the real board.)
- Keep the posts as spacers (boss height = old pin height) so the board
  stays at the same Z and the coil coupling does not move.

## 2 · USB-C cable through tray and cover

- Tray: open at the rear top (owner image 2 marks the rear wall region):
  a slot/notch the cable drops into, width = cable jacket + clearance.
- Cover: at the same place, a nose 20 mm wide in the TRAY colour (tool 2,
  Ocean Blue) that closes the slot and traps the cable. Consequences:
  - cover becomes a two-volume part -> export via the deterministic XML
    path (`export_key_3mf_xml`), INDX plate and colour tests updated.
  - nose supported by internal ribs/streben where space allows (owner).
- Cable: USB-C cable for the DOIT DevKit V1; measure the actual jacket
  diameter and connector overmould before fixing the slot width; the
  connector must pass or the slot must be open enough for it.
- Check print orientation of cover (flipped?) and tray for the new
  features; no support in the slot.

## 3 · Cleanup pass

Owner provides slicer screenshots of things he considers unnecessary;
remove step by step, one commit each, gates between steps.

## Notes carried from today

- Floor collar/gussets and seat clamp are done (ADR 0036/0037); do not
  reopen them in this plan.
- `bench/esphome-led-test.yaml` (PR #11) is unrelated to this branch.
