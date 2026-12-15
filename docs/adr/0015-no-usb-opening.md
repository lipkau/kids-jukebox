# ADR 0015: No USB opening; the barrel jack is the only way in

Status: accepted, 2026-12-15. Supersedes [ADR 0013](0013-barrel-and-usb-together.md) and the
service access in [ADR 0010](0010-power-and-controller.md).

## Decision

- The back has one opening: the 5.5 × 2.1 mm barrel jack. There is no opening or sleeve for the
  board's Micro-USB socket.
- Flash ESPHome over USB on the bench, before the shell goes on. Update over the air after that.
  To recover a board that won't take an update, peel the sole, undo the six base screws and lift
  the shell; the socket is then free.
- Wire the jack's centre pin straight to the DevKitC's 5V pin, with no diode, and use an ordinary
  regulated **5.0 V** adapter, centre positive.

## Why

The owner wants the jack as the only connection. A second opening is one more place for crumbs,
fingers and posted objects, and a USB plug left in loads the board directly, which is what the
barrel jack exists to avoid.

ADR 0013 put a 1N5822 in the jack's lead so USB and the barrel supply could be plugged in
together. With no USB opening, they can't be: the board is only on USB with the shell off, and
then the adapter is unplugged. The diode's 0.3 to 0.4 V drop forced an unusual 5.25 V adapter;
without it a common 5.0 V one has room to spare:

| From a 5.0 V adapter          | Worst case | Typical |
| ----------------------------- | ---------- | ------- |
| Adapter, ±5 %                 | 4.75 V     | 5.00 V  |
| Cable, plug and jack at 0.5 A | −0.05 V    | −0.03 V |
| At the 5V pin                 | 4.70 V     | 4.97 V  |

The AMS1117-3.3 holds 3.3 V from 4.6 V at the board's peaks (ADR 0013's budget).

ESPHome's safe mode boots into an OTA-only firmware after repeated failed boots, so a bad update
rarely needs the cable. When it does, the case opens with a screwdriver in a few minutes.

## Alternatives

- **A rear Micro-USB opening with a sleeve to the socket** (ADR 0010, 0013). Convenient for
  flashing, but a second hole, and a plug left in pulls on the board.
- **Keep the 1N5822 for reverse polarity.** It guards against a centre-negative adapter, but costs
  the headroom above. The adapter is labelled and stays with the box anyway, because a 12 V
  adapter fits the same plug.
- **A covered service port.** Another part, and a cover she can work at.
