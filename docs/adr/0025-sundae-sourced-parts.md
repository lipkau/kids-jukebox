# ADR 0025 · Print or source every part

Partly superseded by [ADR 0040](0040-no-jack-usb-at-the-back-wall-centre.md): the sourced jack and its bridge are gone.
Status: Concept B prototype, 2026-12-24. Extends [ADR 0017](0017-sundae-service.md)
and [ADR 0023](0023-sundae-cassette-joint.md).
[ADR 0029](0029-sundae-strip-route.md) supersedes the stationary LED trial.
[ADR 0032](0032-sundae-fewer-parts.md) moves the jack's crush ribs to the well floor.

## Decision

A builder on a budget must be able to buy every part of the bill of materials
from a listed shop, or print it. Where a part could only be had by enquiry or
was described loosely, design it out:

- **Card wiper.** A printed TPU strip with a 0.5 mm slanted lip replaces the
  silicone foam strip, which no shop sold to size. It sits in the frame's
  groove, needs no adhesive and uses the TPU already loaded for the surround.
- **Card pusher.** A printed PETG tool replaces a loose plastic shim. Its
  single-layer blade pushes a card out through the cassette's port. Its grip
  makes it 61 mm long, too long for the 57 mm small-parts cylinder, since it
  lies loose beside the player.
- **Jack crush ribs.** Ribs on the jack bridge take up the collar gap and stop
  the jack turning, in place of a hand-fitted shim and glue.
- **Screws.** CNC Kitchen's ISO 14580 low-head screws come from the same shop
  as the inserts. They are sold in 30 mm, not 25 mm, so the inserts' blind
  holes are 4 mm deeper.
- **Light trial.** A 10 mm round WS2812B mini board replaces the Adafruit 1612,
  which is out of stock at Adafruit and BerryBase. It fits the same pocket.

## Alternatives

- A spring hook printed into the frame would click behind the card's corner.
  Its tip must move 2.6 mm sideways, and beside the pane that only fits if the
  hook breaks through the frame's outer wall.
- A printed bump or ramp pressing down on the card can only step in 0.2 mm
  layers, the card's own thickness, so the card's edge catches on it.
- Keeping the foam strip with a custom-order supplier leaves one part without
  a price or a lead time.
- DIN 7984 screws in 25 mm are sold mostly in packs of 100 or more.
