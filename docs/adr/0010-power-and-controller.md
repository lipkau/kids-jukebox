# ADR 0010: An ESP32-DevKitC behind a barrel jack, the only opening in the back

Status: accepted, 2026-12-15. Supersedes the USB-C supply in
[ADR 0002](0002-usb-power-no-battery.md); the box still runs on mains, always on.

## Decision

- **Controller:** an Espressif ESP32-DevKitC V4 with a WROOM-32E, no display, in a cradle on the
  base: stops off both ends keep it from sliding, and four ramped clips hold it down. Its outline
  is published, its pins take hand wiring, and the box is meant to be screen-free.
- **Power:** a Same Sky PJ-005A 5.5 × 2.1 mm panel jack, wired straight to the board's 5V pin,
  from a regulated 5.0 V adapter, centre positive. A 5.0 V adapter leaves the board's AMS1117
  4.70 V at worst (±5 % adapter, 0.05 V in the cable at 0.5 A) against the 4.6 V it needs.
- **The jack is held without its nut.** Its thread fills a bore through a 5.9 mm panel in a 24 mm
  boss on the back cover, so the plug rests on a flat back. Its collar bears on the panel's
  inside for pulls, a cradle rising from the base takes pushes, the bore takes side loads, and two
  ribs beside the centre pin's tab stop it turning. Its leads to the board are loose, so no plug
  load reaches the board or its cradle. The nut and washer stay in the bag.
- **The jack sits low,** its axis 14 mm above the bottom of the case, as low as the cradle under
  the tab allows. The cable leaves at shelf level, and a yank has little leverage to tip the box.
- **A cream "5V" and the centre-positive symbol** are inlaid beside it, flush in the back's first
  layers, since the back prints face down.
- **No USB opening.** Flash ESPHome over USB on the bench before the shell goes on, and over the
  air after that. To recover a board that won't take an update, peel the sole, undo the six base
  screws and lift the shell.

## Why

The owner wants the cable to be the most robust thing on the box, and a toddler pulling or
pushing it must never break the board's holder. A barrel plug is sturdier than USB, and a jack
held by the case puts every load into the case. A nut would sit outside, where it can work loose
and be swallowed. A second opening is one more place for crumbs and fingers, and a USB plug left
in loads the board directly.

A 12 V adapter fits the same plug and would overheat the board's regulator: the label on the box
and a labelled adapter kept with it are the only guard. ESPHome's safe mode boots into an
OTA-only firmware after repeated failed boots, so a bad update rarely needs the case opened.

## Alternatives

- **USB-C straight to the board** (ADR 0002). A yank goes into the board.
- **A rear USB opening for service**, with or without a sleeve to the socket. Convenient, but a
  second hole, and a plug left in pulls on the board.
- **A Schottky diode in the jack's lead** so USB and the barrel could share the 5V pin, or to guard
  against a centre-negative adapter. Its 0.3 to 0.4 V drop would need an uncommon 5.25 V adapter;
  without USB in the closed box there is nothing to share with.
- **A fuse and an overvoltage cut-off.** More drop and parts than the 5 V budget can spare.
- **The jack's nut**, in a pocket outside or a trap under an outer skin. Loose hardware within her
  reach, or a nut nobody can see to thread.
- **A PCB-mount jack on a small board in a slot.** A second board, and the slot becomes the load
  path.
- **The jack higher on the back.** More leverage to tip the box, and it looked out of place.
- **A smaller board such as an ESP32-C3 SuperMini.** It saves space, but outlines vary between
  suppliers.
