# kids-jukebox

A screen-free music player for a toddler. She puts a picture card into the box, and a speaker in the
house plays the music or audiobook that belongs to the card. The box reads the card's NFC tag with an
ESP32 running ESPHome; Home Assistant and Music Assistant do the playing.

Work in progress: concept A has a first CAD draft in [`cad/`](cad/), not yet printed or tested
with real hardware. [`CONTRIBUTING.md`](CONTRIBUTING.md) explains how to build it.

- [Design brief](docs/design-brief.md): behaviour, physical media, box, electronics
- [Concept A: cassette player](docs/concept-a-cassette-player.md)
- [Prior art](docs/prior-art.md) and what we learned from it
- [Decisions](docs/adr/)

## Licence

- Software (ESPHome firmware, Home Assistant configuration, build scripts): [MIT](LICENSE).
- The hardware design (the CAD in `cad/`, its exported models and drawings) and the documentation:
  [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0.txt), © 2026 Oliver Lipkau.
