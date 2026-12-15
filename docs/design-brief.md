# Design brief

A screen-free music player for a two-year-old. She puts a picture cassette into the box, presses Play,
and her speaker plays the music or audiobook that belongs to the cassette. The box makes no sound itself: it reads the
cassette and Home Assistant does the rest.

Two concepts share this brief and the electronics. [Concept A](concept-a-cassette-player.md) (a
cassette player with the cassette in its front window) comes first; concept B (a flat tile on top, with
buttons) follows.

## Who uses it

- A two-year-old. Every part she can reach is bigger than a small-parts cylinder (31.7 mm across,
  57 mm deep), and nothing comes loose when chewed, pulled or thrown.
- A parent, who adds titles, maps them in Home Assistant and picks the speaker.

## Behaviour

Modelled on the Toniebox, without its ear-squeeze volume and tilt gestures, and with a tape deck's
Play key: a cassette going in only loads it. See [ADR 0008](adr/0008-play-key-no-auto-play.md).

| She does                         | What happens                                                                                    |
| -------------------------------- | ----------------------------------------------------------------------------------------------- |
| Puts a cassette in               | Its title loads and the **Play** key lights up. Nothing plays yet.                              |
| Presses **Play/Pause**           | The loaded title plays on her speaker. Pressed again, it pauses.                                |
| Takes the cassette out           | The speaker pauses and the **Play** key goes dark.                                              |
| Puts the same cassette back      | **Play** continues where it paused, even the next morning.                                      |
| Puts a different cassette in     | **Play** starts it. An audiobook resumes at its saved position; a playlist starts from track 1. |
| Presses **Next**                 | The next track.                                                                                 |
| Presses **Previous**             | The previous track.                                                                             |
| Puts in a cassette nobody mapped | The **Play** key flashes; the parent gets a notification with the cassette's tag ID.            |

- Volume has no control on the box. Home Assistant sets it when a title starts and caps it.
- Without a cassette, the keys do nothing.
- A short loss of the tag (a wobbling cassette) must not pause: the box reports a removal only after the
  tag has been missing for a while (tuned on the prototype, around 0.5 s).

## Physical media

- For concept A, each title gets a printed cassette, 100 × 76 × 16 mm, with a thick lip along its
  top edge to hold it by. Stick an 80 × 26 mm picture into the recess in its face. The recess is
  0.8 mm deep; the picture with any laminate is at most 0.6 mm thick.
- A round 25 mm NTAG213/215 coin tag is sealed inside while the cassette prints, so the cassette
  has no seam to open and removing the picture never exposes the tag. See
  [ADR 0012](adr/0012-tag-sealed-at-a-print-pause.md).
- The tag carries only its ID (NTAG213/215). See [ADR 0003](adr/0003-tag-is-only-an-id.md).

## Box

- Powered by a regulated 5.25 V barrel supply, always on. See [ADR 0010](adr/0010-power-and-controller.md).
- Three keys, **Previous**, **Play/Pause** and **Next**, about 27 × 24 mm, on one key plate held
  from inside, so there is no cap to pry off.
- One status light, shining through the translucent **Play** key.
- No exposed screws, no openings a finger or a crumb can get lost in, rounded edges.
- Heavy and grippy enough that pushing a cassette in does not slide or tip it.

## Electronics (first pick, to be confirmed on the prototype)

- An ESP32-DevKitC V4 running ESPHome, powered through its 5V pin from the barrel jack, behind a
  diode so a USB cable for flashing can stay plugged in once the prototype shows that is safe. See
  [ADR 0013](adr/0013-barrel-and-usb-together.md).
- An NFC reader that ESPHome supports and that reports tag removal (PN532 or RC522).
- One GPIO per button. No resistor ladder on one ADC pin: radio-gaga's notes list false presses and
  calibration drift with it.
- No ESP32 strapping pins (such as GPIO0) for buttons or the light.

## Software

- ESPHome sends the tag scan to Home Assistant, and a removal and the button presses as events.
- A Home Assistant automation maps tag IDs to Music Assistant content and a speaker, keeps the
  resume rules above, sets the volume and handles unknown titles. See
  [ADR 0001](adr/0001-playback-through-home-assistant.md).

## Open questions

- How the Play key's light tells loaded from playing (steady and breathing, perhaps).
- One fixed speaker, or a choice in Home Assistant?
