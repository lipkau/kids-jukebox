# ADR 0013: Let the barrel supply and USB be plugged in together

Status: accepted, 2026-12-15. Supersedes the USB rule and the jack's mounting in
[ADR 0010](0010-power-and-controller.md).

## Decision

- Wire the barrel jack's centre pin to the DevKitC's 5V pin through a Schottky diode
  (1N5822, anode at the jack). The board already has one (D3, a BAT760) between its USB socket and
  the 5V pin. The two diodes share the supply: whichever is higher powers the board, and neither
  feeds the other. The barrel supply and a USB cable may be plugged in at the same time.
- Seat the jack's nut in a hexagonal pocket at the bottom of its well, so it cannot turn. The jack
  screws into it from inside.
- Lead the Micro-USB opening through a sleeve to the board's socket.

## Why

ADR 0010 allowed USB only with the barrel unplugged, following Espressif's warning that the
board's three supply inputs are exclusive. That is a trap: a parent flashing the box where it
stands, or a cable left in, feeds the supply into the computer or the computer into the supply.
The DevKitC V4 schematic shows the USB side already behind D3, so one diode in the barrel lead
closes the other side. The same diode blocks a centre-negative plug.

The diode drops about 0.35 V at the board's few hundred milliamperes. From a 5.0 V supply that
leaves 4.65 V at the AMS1117 regulator, which needs about 4.3 V; a 5.1 or 5.2 V supply, as most
USB-style adapters give, adds margin. The reader runs from 3V3, so the regulator is all the 5V pin
feeds.

ADR 0010 also tightened the nut with a socket and potted it. A thin-wall socket barely fits a
16 mm well, and potting is messy. In a hexagonal pocket the nut drops in from outside, the jack
turns by hand from inside, and threadlocker on the metal thread keeps it. The pocket also replaces
a 16 mm bridge across the well's floor with two short overhangs. The panel shrinks from 2.8 to
2.4 mm, which leaves 0.8 mm of thread beyond the nut instead of 0.4, for a panel printed thick or
a drooping floor.

The sleeve stops crumbs and anything she posts into the opening at the socket, and guides the plug
onto it. It ends behind the board, so the shell still lowers straight down onto the base.

## Alternatives

- **Unplug the barrel before every USB connection** (ADR 0010). Correct, and easy to forget.
- **An ideal-diode controller or a protection module.** Less drop, but a board to buy and mount for
  one input.
- **A fuse and an overvoltage cut-off as well**, as ADR 0010 asked. The adapter limits its own
  current, and a fuse and a crowbar add drop and parts the 5 V budget cannot spare. A 12 V adapter
  with the same plug would overheat the board's regulator and overstress its 10 V input capacitor,
  so the adapter stays with the box, labelled.
- **A data-only cable for flashing.** Moves the trap from the box to the cable drawer.
