# Prior art

## radio-gaga by ivannson (nvkv.makes)

[ivannson/radio-gaga](https://github.com/ivannson/radio-gaga) (MIT): an ESP32 player with an MFRC522
reader, NFC cassettes, an SD card, a DAC and a speaker. It plays locally; ours drives a networked
speaker. The video description says the 3D models and component list are open source, but as of
2026-12-12 neither branch of the repository holds them, nor a schematic.

The [build video](https://www.youtube.com/watch?v=hf311daZqMk) ("Building a Screen-Free Music Player
Was Harder Than I Thought", 2026-06-06) describes playback on insertion and a lookup
table for tag IDs. Our [design brief](design-brief.md) specifies how we handle playback.

- **Buttons went through more iterations than anything else in the case.** Separate button caps
  rotated in their holes and stuck. The fix was one plate that carries all buttons and moves as a
  unit: more reliable and a better click. Check every proposed key for binding and retention.
- **Print the case on its back.** Designed to print upright, it came out faster, with less material
  and a better finish on every visible surface when sliced lying on its back. Check the orientation of each shell in the slicer.
- **Magnets hold the cassette.** 6 × 3 mm magnets were the sweet spot between holding and pulling
  out without sticking. Any retention design needs a check for loose parts after wear.
- **"Given enough volume, kids are extremely good at finding the upper limit."** He added a volume
  cap the same evening. Ours caps it in Home Assistant.
- **Mapping cards in a spreadsheet broke on typos.** He moved to a web page; ours maps in Home
  Assistant.
- **ESP32 variants are not interchangeable.** Ours needs only Wi-Fi and a few GPIOs, but the board
  choice still gets checked against the pin list before ordering.
- His other problems (audio stutter from polling the reader on the audio core, the speaker amplifier
  cutting out, the battery power switch) come from playing locally or from the battery, which ours
  doesn't do.

Lessons from its code and notes:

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
- **Unknown card: red light, three flashes.** One way to signal an unmapped title.

## radio-gaga by nbr23

[nbr23/radio-gaga](https://github.com/nbr23/radio-gaga): an old Panasonic radio whose dials drive a
networked speaker through a REST server. The same idea as ours (the box is a remote), without NFC.
Lessons from its [write-up](https://nbr23.com/posts/turning-a-cheap-panasonic-radio-into-a-toddler-jukebox-controller/):
hysteresis on the dial zones, and a boot under a second with a static IP and cached Wi-Fi channel.

## Toniebox and Yoto

Inserting a card or figure starts playback. Removing it pauses playback and returning it resumes it.
