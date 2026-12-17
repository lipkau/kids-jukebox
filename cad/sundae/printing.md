# Sundae · printing Concept B

These files are for adult prototype testing. Each 3MF contains one part in millimetres, oriented for the bed.
Select your own printer and filament profiles. **Add the NFC pause manually.** No G-code, pauses or colour
changes are embedded.

- Start with a 0.4 mm nozzle, 0.2 mm layers including the first, four walls and five top and bottom layers.
  Allow 196 × 166 mm plus any skirt or brim. Centre the model and keep its orientation and 100% scale.
- Print one of each file in PETG and TPU. Choose **one tray**. For 5 mm reader holes use `PETG/tray.3mf`.
  For 3 mm holes use `variants/tray-for-3mm-reader-holes.3mf` in PETG instead.
  Check the 27.8 × 25.2 mm mounting centres on the actual PN532 board.
- **Print `PETG/cassette.3mf` separately. Pause after 10.0 mm, before the 10.2 mm bridge.**
  Park the nozzle clear. Stick a Ø25 mm NFC tag up to 0.4 mm thick flat inside the central pocket.
  Keep it below the rim. Verify the bridge in the slicer, resume and test the tag after cooling.
  Each additional cassette needs another core and frame, a separate clear lens, wiper, tag and paper label.
- For contrasting symbols change colour after 11.4 mm on Previous and Next and after 13 mm on Play/Pause.
- Use 95A TPU for the surround and sole. Keep the two 1.8 mm spring slots, four ramps and sliding
  dovetails clear. Check first-layer expansion at the tray slots. Inspect the 9.6 mm slot roofs,
  floor bridges, label channel and tag pocket. Keep supports out of enclosed spaces and moving fits.

See the [assembly and bench checks](https://github.com/lipkau/kids-jukebox/pull/5)
before use. Keep the prototype away from children.

Hardware and documentation © 2026 Oliver Lipkau, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
