# Sundae · printing Concept B

For adult prototype testing. Each 3MF contains one bed-oriented object in millimetres. Use your own printer and filament
profiles at 100% scale. There is no embedded G-code or profile. `cassette` stores a pause.
**Open it with File › Open project.** An import discards the pause.

Start with a 0.4 mm nozzle, 0.2 mm layers including the first, four walls and five top and bottom layers.
Allow 196 × 166 mm plus any skirt or brim. Print each file once in the material named by its folder.
The tray fits PN532 boards with 3 mm and 5 mm holes. Check the 27.8 × 25.2 mm mounting centres on the actual board.

The optional Play/Pause LED trial ships in this package under `Lichtprobe/`:
one cap (light window under the symbols) for the three-LED moving strip,
plus the guide model. It has its own instructions (`00-Liesmich.txt`) and uses
overlapping colour layers; print it at 100 % infill (or enable detect thin
walls) so the 0.6 mm black mask keeps its extruder. The folder also carries
`02-LED-Klemme.3mf`, a single-tool U-clamp pressed into the key channel after
the strip is inserted (web against the strip back, legs press-fit the channel
walls); it changes no other part. The single filament change
below applies only to the standard keys in this package.

## Two-colour keys in PrusaSlicer

Keep each key together as **one object with two parts**. Expand the object in the sidebar to see
`Cap` and `Symbol`. Do not split them into separate objects or move the symbol down to the bed.
The raised symbol prints directly onto the cap. All three keys share `key_deck`.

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

These general files leave tool selection to the slicer. Print `surround`
in TPU, separately from PETG and with the correct profile, and everything else in PETG.
The suggested Prusament colour and amount for every part are in the guide's
[five-tool table](https://github.com/lipkau/kids-jukebox/blob/main/docs/concept-b-sundae.md#five-tool-setup-for-the-complete-player).

## Mounts and flexible parts

- Print `seat_shoe_button` flange down and `seat_shoe_plate` flat in solid PETG.
  Check the 17 mm bridge and the plunger hole in the floor.
  The flange must stay captive under the floor and the button must return freely.
- Print `key_deck` flat back down in solid PETG and keep its twelve square holes clear.
  They take snap-in **CHERRY MX2A-11NN** switches. No crossbars, glue or Omron sockets.
  The small channel underneath is for the optional Play light and needs no support.
- Check the six tray tongues at the case seam, both braced reader supports, the two cassette stops at the front of the well and the floor bridges.
  Check that the fork on the well floor and the two ribs inside the cover are solid and straight.
  Keep supports out of enclosed spaces and moving fits.
- Use 95A TPU for the surround. Keep the two 1.8 mm spring slots and four ramps clear.
- Check that the four 1.2 mm strip recesses under the tray print flat, with a closed lip
  around each. Their 16 mm ceilings are bridges. Reject sagging or loose strands. Self-adhesive rubber strips go in them after assembly.

## Cassette: tag, picture and film

**Print `PETG/cassette.3mf` bottom-down and the separate `PETG/shoe.3mf`
flat beside it — the body prints without its foot, so no frame and no glue.**
It pauses after 3.05 mm, once the Ø27 × 1 mm pocket above the 2 mm bottom skin
is complete. Park the nozzle clear and stick a nominal Ø25 mm NFC tag, up to
0.4 mm thick, flat on the bottom of the pocket, below its rim, then resume; the following layers close the
tag in. Check in Preview that there is **no support material inside the
pocket** and that the ceiling over it bridges cleanly. Test the tag after
cooling. Press the shoe's tenon into the matching pocket in the body's bottom
until flush and reject a loose fit.
The 78 × 16 mm shoe projects 9 mm below the body.
Use the matching tray, floor, button and cassette with the rearward NFC pocket.

The cassette is two volumes like a key: the upper band and the six noses in
Lipstick Red, the lower body in Jet Black. White and yellow accent variants
are in `variants/`. Keep the volumes together as one object.

After printing, seal the printed picture in an 86 × 54 mm laminating pouch
(2 × 125 µm; cut the print to the pouch's inner window — measure your pouch)
and drop the pouch into the ≈ 87 × 55 × 1 mm recess on the deck face. Three
noses per long side, in columns at ±30 mm and the centre, overhang the
opening and clamp the pouch; their 45° wedges print without support and
double as lead-ins. The side walls carry the ramped detent groove the TPU
surround's cams seat in, so the cassette clicks into place; elsewhere the
walls stay smooth. No pane, wiper, pusher or adhesive is involved.

The stored pause sits before the first layer above 3.05 mm at any layer
height. Each further cassette needs one printed body, one shoe, a tag and
a laminated picture.

See the [assembly and bench checks](https://github.com/lipkau/kids-jukebox/blob/main/docs/concept-b-sundae.md)
before use. Keep the prototype away from children.

Hardware and documentation © 2026 Oliver Lipkau, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
