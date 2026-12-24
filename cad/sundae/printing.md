# Sundae · printing Concept B

For adult prototype testing. Each 3MF contains one bed-oriented object in millimetres. Use your own printer and filament
profiles at 100% scale. There is no embedded G-code or profile. `cassette` and `frame` each store a pause.
**Open both with File › Open project.** An import discards the pause.

Start with a 0.4 mm nozzle, 0.2 mm layers including the first, four walls and five top and bottom layers.
Allow 196 × 166 mm plus any skirt or brim. Print each file once in the material named by its folder.
Choose **one tray**. For 5 mm reader holes use `PETG/tray.3mf`. For 3 mm holes use
`variants/tray-for-3mm-reader-holes.3mf` in PETG instead. Check the 27.8 × 25.2 mm mounting centres on the actual PN532 board.

The optional Play/Pause LED trial is a separate CI download, `concept-b-led`.
It has its own instructions and uses overlapping colour layers. The single
filament change below applies only to the standard keys in this package.

## Two-colour keys in PrusaSlicer

Keep each key together as **one object with two parts**. Expand the object in the sidebar to see
`Cap` and `Symbol`. Do not split them into separate objects or move the symbol down to the bed.
The raised symbol prints directly onto the cap. The three plates and stops are separate parts.

- **Two filaments** — Select a printer profile with at least two filaments before importing.
  Assign filament 1 to Cap and 2 to Symbol. Match the loaded spools to the colours below.
  Preview by filament and verify the last three layers print the symbol in the second colour.
- **Single filament** — Keep both parts on filament 1. Seeing one colour in the editor is expected.
  Slice, then use the layer slider's **+** in Preview to [add a colour change](https://help.prusa3d.com/article/color-change_1687)
  at the first symbol layer. Check your printer supports the configured change command.
  Print the two skip keys together and Play/Pause separately. A manual change affects the whole bed.

| Keys           | Cap          | Symbol            | Last cap layer | First symbol layer at 0.2 mm |
| -------------- | ------------ | ----------------- | -------------- | ---------------------------- |
| previous, next | Gold #FBB633 | Dark teal #153644 | 11.4 mm        | 11.6 mm                      |
| play_pause     | Red #EF5035  | Cream #FFEFCF     | 13.0 mm        | 13.2 mm                      |

At other layer heights locate the first symbol paths in Preview. The swatches in PrusaSlicer can reflect
your filament presets even when the file contains the design colours.

### Prusament PETG samples

For one trial of the three keys, the test slices fit within one 25 g sample
of each colour. Use 1.75 mm filament. Allow extra for feeding, purging and retries.

- Previous and Next — [Mango Yellow](https://www.prusa3d.com/de/produkt/prusament-petg-mango-yellow-25g-sample/)
  for both caps and [Ocean Blue](https://www.prusa3d.com/de/produkt/prusament-petg-ocean-blue-25g-sample/)
  or existing black PETG for the marks.
- Play/Pause — [Lipstick Red](https://www.prusa3d.com/product/prusament-petg-lipstick-red-25g-sample/)
  for the cap and [Signal White](https://www.prusa3d.com/de/produkt/prusament-petg-signal-white-25g-sample/)
  for the mark.

Check that the printer can feed short samples. The skip caps use about 5.65 m
of yellow, leaving about 2.5 m for loading and purging at the tested settings.

### Filament for the rest of the player

Suggested Prusament colours for the single-material files are below.
Choose one tray. Each set of plates or stops includes `previous`, `next`
and `play_pause`. These general files leave tool selection to the slicer.

| Filament                                                                                      | Parts                                                            | Approximate total including keys |
| --------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- | -------------------------------- |
| [PETG Mango Yellow](https://www.prusa3d.com/de/produkt/prusament-petg-mango-yellow-1kg/)      | Three `*_plate` switch plates                                    | 24.4 g                           |
| [PETG Ocean Blue](https://www.prusa3d.com/de/produkt/prusament-petg-ocean-blue-1kg/)          | Either tray, `floor`, three `*_stop` travel stops, `card_pusher` | 319 g                            |
| [PETG Lipstick Red](https://www.prusa3d.com/de/produkt/prusament-petg-lipstick-red-1kg/)      | `cassette`, `frame`                                              | 70 g                             |
| [PETG Signal White](https://www.prusa3d.com/de/produkt/prusament-petg-signal-white-1kg/)      | `cover`, `esp_clamp`, `jack_bridge`                              | 147 g                            |
| [TPU 95A Jet Black](https://www.prusa3d.com/de/produkt/prusament-tpu-95a-jet-black-500g-nfc/) | `surround`, `card_wiper`                                         | 21 g                             |

Estimates cover one player and one cassette, including the three keys above.
They use the standard tray, solid plates and stops and 20% infill elsewhere.
Add a margin for loading, supports and retries. One yellow sample is tight
for both caps and all three plates. Use another sample or print the hidden
plates in white PETG. Keep TPU separate from PETG and use the correct profile
for each material. The black TPU is for the flexible parts only.

## Mounts and flexible parts

- Keep the four square holes in each `*_plate` clear. They take snap-in **CHERRY MX2A-11NN** switches.
  No crossbars, glue or Omron sockets. Print a plate and its matching stop first and verify all four clips seat.
- Check the six tray tongues at the case seam, both braced reader supports,
  the floor bridges and the label channel. Keep supports out of enclosed spaces and moving fits.
- Use 95A TPU for the surround. Keep the two 1.8 mm spring slots and four ramps clear.
- Check that the four 1.2 mm strip recesses under the tray print flat, with a closed lip
  around each. Their 16 mm ceilings are bridges. Reject sagging or loose strands. Self-adhesive rubber strips go in them after assembly.

## NFC, pane and card

**Print `PETG/cassette.3mf` separately. It pauses after 10.0 mm, before the 10.2 mm bridge.**
Park the nozzle clear. Stick a nominal Ø25 mm NFC tag up to 0.4 mm thick flat inside the central
Ø27 × 1 mm pocket. Keep it below the rim. PrusaSlicer may warn about a long bridge. Check in Preview that
there is **no support material inside the pocket**. It would block the sticker and be sealed inside the core.
Verify your PETG can bridge 27 mm on a test print before embedding a tag. Test the tag after cooling.

**Print `PETG/frame.3mf` face down. It pauses after 3.6 mm.** Lay a square-cut 94 × 42 mm pane,
1.4–1.5 mm thick, flat in the pocket and resume. The ledge prints over its long edges. Glue the
frame's tongue into the core's groove with slow two-part epoxy, after pressing the TPU
`card_wiper` into its groove beside the card exit. Slide in a 97 × 39 mm card of
120–150 g/m² from the right. The blade of the PETG `card_pusher` pushes it back out.

The stored pause is placed before the first layer above 10.0 mm or 3.6 mm at any layer height.
Each additional cassette needs another core, frame and `card_wiper`, a clear pane, a tag and a card.

See the [assembly and bench checks](https://github.com/lipkau/kids-jukebox/blob/main/docs/concept-b-sundae.md)
before use. Keep the prototype away from children.

Hardware and documentation © 2026 Oliver Lipkau, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
