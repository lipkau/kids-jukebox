# Prior art

## radio-gaga by ivannson (nvkv.makes)

[ivannson/radio-gaga](https://github.com/ivannson/radio-gaga) (MIT): an ESP32 player with an MFRC522
reader, NFC cassettes, an SD card, a DAC and a speaker. It plays locally; ours drives a networked
speaker. The video description says the 3D models and component list are open source, but as of
2026-12-12 neither branch of the repository holds them, nor a schematic.

The [build video](https://www.youtube.com/watch?v=hf311daZqMk) ("Building a Screen-Free Music Player
Was Harder Than I Thought", 2026-06-06) confirms the behaviour we chose (out pauses, same back
resumes, a different one starts from the beginning) and the lookup table over data written onto the
tag. Lessons that apply to us:

- **Buttons went through more iterations than anything else in the case.** Separate button caps
  rotated in their holes and stuck. The fix was one plate that carries all buttons and moves as a
  unit: more reliable and a better click. Ours uses one button plate too, which also leaves no
  loose cap to pry off.
- **Print the case on its back.** Designed to print upright, it came out faster, with less material
  and a better finish on every visible surface when sliced lying on its back. Ours designs for that
  orientation from the start.
- **Magnets hold the cassette.** 6 × 3 mm magnets were the sweet spot between holding and pulling
  out without sticking. Useful if a card carrier or concept B needs a detent; keep them clear of the
  antenna.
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
- **Unknown card: red light, three flashes.** A good, cheap signal we keep.

## radio-gaga by nbr23

[nbr23/radio-gaga](https://github.com/nbr23/radio-gaga): an old Panasonic radio whose dials drive a
networked speaker through a REST server. The same idea as ours (the box is a remote), without NFC.
Lessons from its [write-up](https://nbr23.com/posts/turning-a-cheap-panasonic-radio-into-a-toddler-jukebox-controller/):
hysteresis on the dial zones, and a boot under a second with a static IP and cached Wi-Fi channel.

## Toniebox and Yoto

The behaviour we started from: a card or figure in starts it, out pauses it, the same one back
continues. We kept the last two; a cassette going in only loads it
([ADR 0008](adr/0008-play-key-no-auto-play.md)).
