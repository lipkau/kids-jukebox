# Design brief

A screen-free music player for a two-year-old. She puts a picture card into the box, and her speaker
plays the music or audiobook that belongs to the card. The box makes no sound itself: it reads the
card and Home Assistant does the rest.

Two concepts share this brief and the electronics. [Concept A](concept-a-cassette-player.md) (a
cassette player with the card in its front window) comes first; concept B (a flat tile on top, with
buttons) follows.

## Who uses it

- A two-year-old. Every part she can reach is bigger than a small-parts cylinder (31.7 mm across,
  57 mm deep), and nothing comes loose when chewed, pulled or thrown.
- A parent, who adds cards, maps them in Home Assistant and picks the speaker.

## Behaviour

Modelled on the Toniebox, without its ear-squeeze volume and tilt gestures.

| She does                     | What happens                                                                                                    |
| ---------------------------- | --------------------------------------------------------------------------------------------------------------- |
| Puts a card in               | The card's content plays on her speaker.                                                                        |
| Takes the card out           | The speaker pauses.                                                                                             |
| Puts the same card back      | Playback continues where it paused.                                                                             |
| Puts a different card in     | That card's content starts. An audiobook resumes at its saved position; a playlist starts from the first track. |
| Presses **Next**             | The next track.                                                                                                 |
| Puts in a card nobody mapped | The status light flashes; the parent gets a notification with the card's tag ID.                                |

- Volume has no control on the box. Home Assistant sets it when a card starts and caps it.
- Taking the card out is the only pause. There is no play/pause button.
- A short loss of the tag (a wobbling card) must not pause: the box reports a removal only after the
  tag has been missing for a while (tuned on the prototype, around 0.5 s).

## Physical media

- A card with a printed picture glued or laminated on. Extending the library costs a card, a print
  and a laminating pouch.
- Default size: ISO ID-1 (85.6 × 54 mm), the size of blank NFC PVC cards and printable label sheets.
  The CAD keeps it a parameter.
- Thickness: 0.76 mm (bare card) to about 1.5 mm (laminated). Every slot or pocket accepts both.
- The tag sits inside the card or under the laminate, never as a bare sticker she can peel off.
- The tag carries only its ID (NTAG213/215). See [ADR 0003](adr/0003-tag-is-only-an-id.md).

## Box

- Powered by a USB-C cable, always on. See [ADR 0002](adr/0002-usb-power-no-battery.md).
- Buttons: a big **Next**, about 30 mm across, on one button plate held from inside, so there is no
  cap to pry off.
  Whether to add **Previous** is open.
- One diffused status light.
- No exposed screws, no openings a finger or a crumb can get lost in, rounded edges.
- Heavy and grippy enough that pushing a card in does not slide or tip it.

## Electronics (first pick, to be confirmed on the prototype)

- An ESP32 board running ESPHome, powered through its USB-C port.
- An NFC reader that ESPHome supports and that reports tag removal (PN532 or RC522).
- One GPIO per button. No resistor ladder on one ADC pin: radio-gaga's notes list false presses and
  calibration drift with it.
- No ESP32 strapping pins (such as GPIO0) for buttons or the light.

## Software

- ESPHome sends the tag scan to Home Assistant, and a removal and the button presses as events.
- A Home Assistant automation maps tag IDs to Music Assistant content and a speaker, keeps the
  resume rules above, sets the volume and handles unknown cards. See
  [ADR 0001](adr/0001-playback-through-home-assistant.md).

## Open questions

- A **Previous** button, or only **Next**?
- What the status light shows, beyond "unknown card".
- One fixed speaker, or a choice in Home Assistant?
- Same card back after a long time (say, the next morning): continue, or treat it as a new start?
