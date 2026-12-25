# kids-jukebox

An ESP32 running ESPHome reads a cassette for a two-year-old. Home Assistant plays the title
on a speaker. [`docs/design-brief.md`](docs/design-brief.md) is the requirements; read
it and the concept you are working on before you change a design.

## Validate

Run `npm run lint` before committing. For changes under `cad/`, run the
[CAD checks](CONTRIBUTING.md#cad) and inspect the rendered views.

## Rules

- Child safety wins over looks and print time: no part she can reach fits a small-parts cylinder
  (31.7 mm across, 57 mm deep), no exposed screws or bare NFC stickers, nothing that comes loose.
- A decision a future reader might reverse goes in `docs/adr/` with its alternatives. A changed
  decision gets a new ADR that supersedes the old one.
