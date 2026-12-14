# ADR 0002: USB power, no battery

Status: accepted, 2026-12-12

Partly superseded by [ADR 0010](0010-power-and-controller.md) for the supply connector.

## Decision

The box runs from a USB-C cable and stays on and connected.

## Why

The NFC reader has to poll to notice a card, and Wi-Fi plus the Home Assistant connection takes
seconds to come back after deep sleep. On a battery, a press of **Next** after sleep would do nothing
for 2 to 4 seconds, and a toddler presses again. The box plays through a speaker that needs power
anyway, so it lives in one place.

## Alternatives

- **Battery with deep sleep**, woken by a card switch or a button. Needs a charger, a fuel gauge, a
  wake mechanism a 5 g card can trigger, and accepts the slow first press.
- **Battery that stays awake while playing.** Hours of runtime, not days, and still a charger.
- **Charging dock.** Mostly plugged in anyway, with the cost of a battery and contacts.
