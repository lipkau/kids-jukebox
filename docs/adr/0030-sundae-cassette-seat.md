# ADR 0030 · Require three mechanical contacts before selecting a cassette

Status: Concept B bench prototype.
Extends [explicit Play](0011-explicit-play.md) and [the cassette guides](0017-sundae-service.md).

Superseded by [ADR 0031](0031-sundae-guided-shoe.md).

## Decision

Use the keyed shoe at the front and two separated points near the back to press three captive plungers.
Their normally open MX contacts form one series circuit to ground.
The ESP32 pull-up holds GPIO33 high if a lead breaks or any switch opens.
An 11 mm flange behind a 6.6 mm hole retains each plunger.
The floor carries the cassette weight once seated.
The shoe button is 0.4 mm longer because the shoe clears the bottom of its recess.

The [MX Black](https://www.cherry.de/en-us/product/mx2a-black) has nominal 2 mm pre-travel and 60 cN operating force.
The design gives each stem 2.6 mm of travel at the seat, so the nominal closing point is 0.6 mm above it.
Three springs need about 1.8 N together at actuation and more at full seating.
Measure the actual release point, friction, detent retention and spring lift before accepting the design.
A closed circuit cannot prove zero gap, detect a short across the contacts or distinguish a nearby tag from the intended one.

Require stable closure and repeated matching reads after closure.
The reader can see a tag before insertion and suppress repeated tag announcements.
A dynamically matched PN532 binary sensor reports each scan of the candidate instead.
A different UID after selection invalidates the selection until the contacts open again.
Opening the circuit clears the title immediately, even during the grace period for missed reads.
A controller reset requires fresh confirmation.

## Alternatives

- A single switch can close while the opposite side is raised.
- Two contacts leave a pivot line around which the cassette can rock.
- A magnetic sensor would require a magnet in each cassette.
- NFC range and timing alone cannot establish that the cassette has engaged the detents.
