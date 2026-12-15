# ADR 0013: Let the barrel supply and USB be plugged in together

Status: superseded by [ADR 0015](0015-no-usb-opening.md), 2026-12-15: there is no USB opening, so
the diode and the 5.25 V adapter are gone. Its jack mounting was superseded by
[ADR 0014](0014-jack-held-without-its-nut.md).

## Decision

- Wire the barrel jack's centre pin to the DevKitC's 5V pin through a Schottky diode
  (1N5822, anode at the jack). The board already has one (D3, a BAT760) between its USB socket and
  the 5V pin. Whichever supply is higher powers the board, and neither feeds the other.
- Buy a regulated **5.25 V** adapter (5.2 to 5.3 V), not a 5.0 V one: the diode's drop comes out
  of the regulator's headroom.
- Plugging in USB with the barrel supply in is the goal, not yet a fact: Espressif's guide says
  the board's supplies are mutually exclusive. Until the prototype passes the checks below, unplug
  the barrel before connecting USB.
- Lead the Micro-USB opening through a sleeve to the board's socket.
- The jack's nut, which this ADR seated in a hexagonal pocket at the bottom of an outside well, is
  gone: see ADR 0014.

## Why

ADR 0010 allowed USB only with the barrel unplugged, following Espressif's warning that "the power
supply must be provided using one and only one of the options". That is a trap: a parent flashing
the box where it stands, or a cable left in, feeds the supply into the computer or the computer
into the supply. The DevKitC V4 schematic shows the USB side already behind D3, so one diode in
the barrel lead closes the other side. The same diode blocks a centre-negative plug. The warning
is general, though, and the checks show whether this board, wired this way, is safe.

### Voltage budget

The board draws its peaks with Wi-Fi transmitting while the PN532 polls: allow 0.5 A at the 5V
pin. The AMS1117-3.3 needs up to 1.3 V of headroom at 0.8 A (1.1 V typical, less at lower
current), so 4.6 V at its input holds 3.3 V. Its load regulation is only specified from 4.75 V.

| From a 5.25 V adapter         | Worst case | Typical |
| ----------------------------- | ---------- | ------- |
| Adapter, ±3 %                 | 5.09 V     | 5.25 V  |
| Cable, plug and jack at 0.5 A | −0.05 V    | −0.03 V |
| 1N5822 (max 0.39 V at 1 A)    | −0.39 V    | −0.29 V |
| At the 5V pin                 | 4.65 V     | 4.93 V  |

The worst case clears the regulator's 4.6 V by 0.05 V, and the typical case sits inside its
tested range. From a 5.0 V adapter the typical case gives 4.68 V, already below 4.75 V, and the
worst case 4.41 V, which can leave 3.1 V on the 3V3 rail: too close to the ESP32's 3.0 V minimum.
Hence the 5.25 V adapter.

Lower-drop parts were considered. A 1N5820 drops 0.37 V at 1 A, no real gain. An LM66100 ideal
diode drops about 0.05 V at 0.5 A, but used alone it blocks reverse current only above 0.5 to
1 A, so a dead adapter or a sleeping computer can draw a trickle that the Schottky stops. A
power-path controller is a board to buy and mount for one input.

### Checks on the prototype

1. From the barrel supply alone, with Wi-Fi transmitting (a stream or an OTA update) while the
   reader polls, the 3V3 pin stays at or above 3.2 V and the 5V pin at or above 4.6 V. Repeat
   from USB alone.
2. Barrel supply in, USB cable to a computer that is off: VBUS at the socket stays below 0.5 V.
3. USB in, the adapter in the jack but unplugged from the wall: no more than about 0.1 mA flows
   back into the adapter.
4. Both in: the board runs from the barrel supply, and pulling either plug does not reset it.

## Alternatives

- **Unplug the barrel before every USB connection** (ADR 0010). Correct, and easy to forget. It
  stays the rule until the checks pass.
- **A 5.0 V adapter.** Common, but see the budget: it leaves the regulator below its tested input.
- **An ideal-diode controller or a protection module.** Less drop, but weaker reverse blocking or
  a board to buy and mount for one input.
- **A fuse and an overvoltage cut-off as well**, as ADR 0010 asked. The adapter limits its own
  current, and a fuse and a crowbar add drop and parts the 5 V budget cannot spare. A 12 V adapter
  with the same plug would overheat the board's regulator and overstress its 10 V input capacitor,
  so the adapter stays with the box, labelled.
- **A data-only cable for flashing.** Moves the trap from the box to the cable drawer.
