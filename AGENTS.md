# kids-jukebox

An NFC card player for a two-year-old: an ESP32 with ESPHome reads a card and Home Assistant plays
its content on a speaker. [`docs/design-brief.md`](docs/design-brief.md) is the requirements; read
it and the concept you are working on before you change a design.

## Validate

Run `npm run lint` before committing. For a change under `cad/`, also run the checks in
[`CONTRIBUTING.md`](CONTRIBUTING.md#cad) and look at the rendered views. CI runs all of them.

## Rules

- Child safety wins over looks and print time: no part she can reach fits a small-parts cylinder
  (31.7 mm across, 57 mm deep), no exposed screws or bare NFC stickers, nothing that comes loose.
- A decision a future reader might reverse goes in `docs/adr/` with its alternatives. A changed
  decision gets a new ADR that supersedes the old one.
