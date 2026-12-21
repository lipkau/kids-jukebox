# kids-jukebox

A screen-free music player for a two-year-old. She picks a picture cassette, puts it in the player
and presses Play. An ESP32 running ESPHome reads the NFC tag and the keys. Home Assistant and
Music Assistant play the title on a speaker in the house.

- [Shared design brief](docs/design-brief.md) covers playback, toddler use, electronics and the 0.4 mm FDM nozzle.
- [Concept A](docs/concept-a-cassette-player.md) records the first cassette-player sketch.
- [Concept B · Sundae](docs/concept-b-sundae.md) is a horizontal deck with a reusable cassette,
  three keys and an [ESPHome controller](sundae.yaml).
- [Prior art](docs/prior-art.md) and [design decisions](docs/adr/) explain the project's history.

[![Sundae with a picture cassette loaded](docs/images/concept-b/loaded.jpg)](docs/concept-b-sundae.md)

Sundae is an engineering prototype for adults to test. Download `concept-b-3mf` from the
CI run for the bed-oriented parts and [print notes](cad/sundae/printing.md).
For a Prusa CORE One L+ INDX, choose `concept-b-indx` instead. It includes
[a six-tool filament map](docs/concept-b-sundae.md#six-tool-setup-for-the-complete-player),
four-colour key layouts, all other parts and German print instructions.
The [stationary Play/Pause halo](docs/concept-b-sundae.md#stationary-playpause-halo)
holds the centre key in the lid. Download `concept-b-led` for this assembly alone.
Choose the unlit cover if omitting the ring. LED control still needs a driver and firmware.
The [build instructions](CONTRIBUTING.md) cover the full CAD exports.
Use the [A4 label sheet](docs/labels/Sundae-labels.pdf) for printable artwork.

## Licence

- Software (ESPHome firmware, Home Assistant configuration, build scripts): [MIT](LICENSE).
- The hardware design (the CAD in `cad/`, its exported models and drawings) and the documentation:
  [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0.txt), © 2026 Oliver Lipkau.
