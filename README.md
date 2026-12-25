# kids-jukebox

A screen-free music player for a two-year-old. She picks a picture cassette, puts it in the player
and presses Play. An ESP32 running ESPHome reads the NFC tag and the keys. Home Assistant and
Music Assistant play the title on a speaker in the house.

- [Shared design brief](docs/design-brief.md) covers playback, toddler use, electronics and the 0.4 mm FDM nozzle.
- [Playback in Home Assistant](home-assistant/README.md) is the automation that plays the cassettes, and how to set it up.
- [Concept A](docs/concept-a-cassette-player.md) records the first cassette-player sketch.
- [Prior art](docs/prior-art.md) and [design decisions](docs/adr/) explain the project's history.

## Licence

- Software (ESPHome firmware, Home Assistant configuration, build scripts): [MIT](LICENSE).
- The hardware design (the CAD in `cad/`, its exported models and drawings) and the documentation:
  [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0.txt), © 2026 Oliver Lipkau.
