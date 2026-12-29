# Sundae · printing Concept B

For adult prototype testing. Each 3MF contains one bed-oriented object in millimetres. Use your own printer and filament
profiles at 100% scale. There is no embedded G-code or profile. `cassette` stores a pause.
**Open it with File › Open project.** An import discards the pause.

Start with a 0.4 mm nozzle, 0.2 mm layers including the first, four walls and five top and bottom layers.
Allow 196 × 166 mm plus any skirt or brim. Print each file once in the material named by its folder.
The reader board is fixed with two M3×16 screws from above into M3 heat-set inserts in the braced pedestals; the pilot void runs down to the screw tip so the screw never bottoms out; drill two of its holes to Ø3.4 mm. Check the 27.8 × 25.2 mm mounting centres on the actual board.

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

- Print `seat_shoe_button` column-top down (the cross socket opens upward) and
  `seat_frame` flat in solid PETG. The cap's cross socket grips the MX stem on
  four faces so it cannot cock. The switch is clamped between the tray socket
  shelf and the frame: two M3x8 countersunk screws pull the frame onto heat-set
  inserts (4.0 x 5.7 mm) in the socket bosses, flange against shelf. Check that
  the column peeks through the floor window with 0.3 mm per side and returns
  freely. No glue anywhere in this stack.
- Print `key_deck` flat back down in solid PETG and keep its twelve square holes clear.
  They take snap-in **CHERRY MX2A-11NN** switches. No crossbars, glue or Omron sockets.
  The small channel underneath is for the optional Play light and needs no support.
- The back tray wall carries an open-top slot with a round cable channel at its
  centre, backed by two reinforcement towers outboard of the rib stubs; the
  cover's nose (tool 2) closes the channel from above and, together with the
  two lower buttress stubs behind the nose edges, forms one blue object that
  ends exactly at the seam - a single colour change there; the two upper
  stubs (tool 4) run from the seam up to mid-skirt and tie the skirt wall
  back toward the lid. The blue stubs run straight through and finish flush
  with their red counterparts at the seam (in print the blue stands on the
  red stub below); the red stubs' free end tapers on a 45-degree wedge, no
  support. Print the cover with both colours.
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
