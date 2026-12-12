# Prior art

## radio-gaga by ivannson (nvkv.makes)

[ivannson/radio-gaga](https://github.com/ivannson/radio-gaga) (MIT): an ESP32 player with an MFRC522
reader, NFC cassettes, an SD card, a DAC and a speaker. It plays locally; ours drives a networked
speaker. The schematic, BOM and 3D files are not published. Lessons from its code and notes:

- **Tag presence flickers.** The reader misses a tag that stays on it now and then. radio-gaga polls
  every 100 ms and reports a removal only after several misses in a row. Ours needs the same
  debounce before it pauses.
- **Same tag back is its own state.** It keeps the last tag ID after removal, to tell "same card
  back, continue" from "new card, start". Ours keeps that state in Home Assistant.
- **A resistor ladder on one ADC pin** for four buttons needed calibration, and its notes list false
  presses and inconsistent readings. Ours gives each button its own GPIO.
- **GPIO0 is a strapping pin**; radio-gaga uses it for the amplifier shutdown. Ours keeps strapping
  pins free.
- **Mapping cards on the device** needed a setup mode over the serial monitor, later a web page.
  Ours maps cards in Home Assistant.
- **Unknown card: red light, three flashes.** A good, cheap signal we keep.

Not checked yet: the build video,
[Building a Screen-Free Music Player Was Harder Than I Thought](https://www.youtube.com/watch?v=hf311daZqMk),
which the author describes as covering "mistakes and design decisions".

## radio-gaga by nbr23

[nbr23/radio-gaga](https://github.com/nbr23/radio-gaga): an old Panasonic radio whose dials drive a
networked speaker through a REST server. The same idea as ours (the box is a remote), without NFC.
Lessons from its [write-up](https://nbr23.com/posts/turning-a-cheap-panasonic-radio-into-a-toddler-jukebox-controller/):
hysteresis on the dial zones, and a boot under a second with a static IP and cached Wi-Fi channel.

## Toniebox and Yoto

The behaviour we copy: a card or figure in starts it, out pauses it, the same one back continues.
