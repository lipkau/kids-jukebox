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

### Filament

Choose one tray. Each set of plates or stops includes `previous`, `next` and `play_pause`.
These general files leave tool selection to the slicer. Print `surround` and `card_wiper`
in TPU, separately from PETG and with the correct profile, and everything else in PETG.
The suggested Prusament colour and amount for every part are in the guide's
[five-tool table](https://github.com/lipkau/kids-jukebox/blob/main/docs/concept-b-sundae.md#five-tool-setup-for-the-complete-player).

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
