# Concept B · Sundae

![Sundae with a cassette seated above the three transport keys](images/concept-b/loaded.jpg)

A 196 × 166 mm tabletop player. Drop the cassette in picture up, with its thick
edge towards the keys, and press until the two sides settle. Lift it at the
scoops. The case is 46.8 mm high from the table. The keys and a seated
cassette reach 54 mm.
Allow another 40 mm behind the case plus the bend and strain relief of the cord.

**Engineering prototype for adults to test.** The illustrations show the CAD,
including simplified component envelopes. Wiring, adhesive, heat-set inserts
and manufacturing variation are outside the solid model. No physical endurance,
force, RF, electrical or child-use tests have been performed.

This design implements the [shared brief](design-brief.md). The cassette loads flat.
Side detents in a replaceable surround grip the cassette. The tag is sealed in the
cassette independently of the picture; the picture and its film load from above
through six snap noses. See the decisions on [media](adr/0014-sundae-cassette.md), [the top-loaded cassette](adr/0027-sundae-cassette-top-load.md),
[power](adr/0015-sundae-power.md), [key travel](adr/0016-sundae-keys.md), [servicing](adr/0017-sundae-service.md),
[two-colour printing](adr/0018-sundae-key-colours.md), [sourcing every part](adr/0025-sundae-sourced-parts.md), [grip strips](adr/0026-sundae-grip-strips.md) and [fewer parts](adr/0032-sundae-fewer-parts.md).

## Hardware

![Open tray with the reader, controller, power inlet and key deck](images/concept-b/inside.jpg)

The red PN532 board sits under the well. The ESP32 sits on the right.
The key deck holds all twelve key switches. The Next cap is shown in place.
The two narrow red blocks just behind the deck show clearance for the inline connectors.

Every part below is either printed or listed with a shop. The links were checked
in December 2026. Check the delivered boards against their drawings before printing.

| Quantity      | Part                                                                                                                                                           | Where                                                                                                                                                                                                    | Fit                                                                                                                                    |
| ------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| 1             | [Espressif ESP32-DevKitC V4](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html), WROOM-32E                        | [Reichelt](https://www.reichelt.de/de/de/shop/produkt/entwicklungsboard_esp32-wroom-32e-341303)                                                                                                          | [27.94 × 48.26 mm board](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf). Remove any headers                   |
| 1             | PN532 NFC module V3, the common red board ([Elechouse drawing](https://www.elechouse.com/elechouse/images/product/PN532_module_V3/PN532_shematic_drowing.pdf)) | [HESTORE](https://www.hestore.eu/de/prod_10047990.html), ships from Hungary. Otherwise any in-stock seller on [Geizhals](https://geizhals.de/rfid-nfc-modul-pn532-verschiedene-hersteller-a1520286.html) | 42.7 × 40.4 mm, mounting centres 27.8 × 25.2 mm. Two of the holes take M3×8 screws from above into heat-set inserts in the tray pedestals (drill to Ø3.4 mm)                                        |
| 13            | [CHERRY MX2A Black MX2A-11NN](https://www.cherry.de/en-us/product/mx2a-black), plate mount                                                                     | [Reichelt](https://www.reichelt.de/de/de/shop/produkt/cherry_mx_black_-_tastenmodul_-_schnappbefestigung-361526)                                                                                         | Four per key and one for seating, [full-height MX geometry](https://media.digikey.com/PDF/Data%20Sheets/Cherry%20PDFs/MX%20Series.pdf) |
| 1 pack        | JST RCY two-pole leads, two pairs per pack ([JST drawing](https://www.jst-mfg.com/product/pdf/eng/eRCY.pdf))                                                   | [Androegg](https://www.androegg.de/shop/jst-300mm-anschlusskabel-2-polig-jst-300mm-bec-2-pin-male-female/)                                                                                               | Both pairs join the key deck to the controller. Each mated pair must fit 24 × 7 × 5 mm                                                 |
| 1             | [Same Sky PJ-005A](https://www.sameskydevices.com/product/resource/pj-005a.pdf) power jack                                                                     | [TME](https://www.tme.eu/en/details/pj005a/dc-power-connectors/same-sky-r/pj-005a/) or [DigiKey](https://www.digikey.de/de/products/detail/same-sky-formerly-cui-devices/PJ-005A/165838)                 | 5/16-32 bush, 10.8 mm shoulder, 2 mm centre pin                                                                                        |
| 1             | [Mean Well GST18E05-P1J](https://www.meanwell.com/Upload/PDF/GST18E/GST18E-SPEC.PDF), EU plug                                                                  | [Reichelt](https://www.reichelt.de/de/de/shop/produkt/steckernetzteil_15_w_5_v_3_a-171086)                                                                                                               | Regulated 5 V, centre positive, 5.5 × 2.1 mm barrel                                                                                    |
| 1 pack of 100 | CNC Kitchen M3 × 5.7 heat-set inserts                                                                                                                          | [3DJake](https://www.3djake.de/cnc-kitchen/gewindeeinsatz-m3-standard)                                                                                                                                   | 16 per player, 4 mm bores. Calibrate on scrap first                                                                                    |
| 2 packs of 25 | CNC Kitchen M3 low-head screws, ISO 14580, A2, Torx T10: **M3 × 30**, **M3 × 16**                                                                              | [3DJake](https://www.3djake.de/cnc-kitchen/m3-zylinderschrauben-niedriger-kopf-iso-14580-edelstahl-a2-70)                                                                                                | 8 × 30 mm shell, 4 × 16 mm key deck. Heads Ø5.5 × 2.4 mm                                                                                     |
| 1 pack | M3 × 8 countersunk screws (DIN 965), A2, Torx T10 | [3DJake](https://www.3djake.de/search?q=m3%20senkkopfschrauben) | 4 per player: 2 countersunk for the seat frame (heads flush), 2 pan head for the reader board |                                                                               |
| 2 × 10 m      | Stranded wire 0.14 mm², two colours                                                                                                                            | [BerryBase](https://www.berrybase.de/kupferlitze-isoliert-1x0-14mm-10m/farbe-gelb) (pick each colour on the page)                                                                                        | Switch banks, reader, controller and jack                                                                                              |
| 1 set         | Heat-shrink set, 100 pieces, 1.5–13 mm                                                                                                                         | [BerryBase](https://www.berrybase.de/schrumpfschlauch-set-100-teilig-schwarz)                                                                                                                            | Insulate every joint                                                                                                                   |
| 1 pack of 100 | Cable ties 100 × 2.5 mm                                                                                                                                        | [BerryBase](https://www.berrybase.de/kabelbinder-100-x-2-5mm-transparent-100-stueck)                                                                                                                     | One per deck connector, more to dress the wiring                                                                                       |
| 1 roll        | Lead-free solder, 0.5 mm, 100 g                                                                                                                                | [BerryBase](https://www.berrybase.de/en/mcpower-solder-lead-free-oe0.5mm-100g-roll)                                                                                                                      | Every joint on the switch banks, reader, controller and jack                                                                           |
| 1 bottle      | Isopropyl alcohol, 1 l                                                                                                                                         | [BerryBase](https://www.berrybase.de/en/teslanol-ip-isopropanol-1000ml)                                                                                                                                  | Degrease the strip recesses before the grip strips go in                                                                               |
| 1             | USB-C data cable, 1 m                                                                                                                                      | [BerryBase](https://www.berrybase.de/en/official-raspberry-pi-micro-usb-cable-black-1.0m)                                                                                                                | Flash the ESP32. A charge-only cable will not connect                                                                                  |
| 1 sheet       | SBR solid rubber, 2 mm, about 65 Shore A, self-adhesive one side, 200 × 300 mm                                                                                 | [fugendichtband24](https://www.fugendichtband24.de/SBR-Vollgummimatte-2mm-Staerke-0-5m-x-0-5m-einseitig-selbstklebend-ca-65-Shore.htm), the 200 × 300 mm variant on the page                             | Four grip strips per player over the shell screws. One sheet makes about eight sets                                                    |
| Per cassette  | Ø25 mm NTAG213 NFC sticker, up to 0.4 mm thick                                                                                                                 | [nfc.supply](https://nfc.supply/de/p/2)                                                                                                                                                                  | Non-metallic, in a closed Ø27 × 1 mm pocket                                                                                            |
| Per cassette  | Laminating pouch 86 × 54 mm, 2 × 125 µm                                                                                                                        | Any office supplier; card-format pouches                                                                                                                                                                 | The print is sealed inside; the noses clamp the pouch; no adhesive                                                                     |
| 1 pack        | White 120 g/m² A4 paper, laser and inkjet, 250 sheets                                                                                                          | [office-discount](https://www.office-discount.de/plano-kopierpapier-215673)                                                                                                                              | Five labels per sheet. 120–150 g/m² all fit                                                                                            |

For 30 cassettes, order 30 tags, 30 labels and enough film for 30. The red
filament they need is under the [tool table](#five-tool-setup-for-the-complete-player).

The fork under the well floor holds the jack with crush ribs, so the jack needs no shim or glue.
Filament is in the [tool table](#five-tool-setup-for-the-complete-player).

**Tools:** a soldering iron, a Torx T10 screwdriver, side cutters, a craft knife
and a steel rule. A standard conical tip sets the inserts. The
[CNC Kitchen insert tips](https://www.3djake.de/cnc-kitchen/einschmelzhilfen-ts100)
make it easier, but they fit only TS100, TS101 and Pinecil irons.

The model assumes 1.6 mm PCB stock and solder joints trimmed flush on the antenna
side. The ESP32 cradle and the ribs above it require a headerless board, and Reichelt's
board comes with pin headers, so desolder or cut them off before assembly.

### Five-tool setup for the complete player

Keep the four PETG colours loaded and use tool 5 for **Prusament TPU 95A Jet Black**.
The cassette surround shown in dark teal in the renders will print black.
The [eight-tool INDX](https://www.prusa3d.com/product/prusa-core-one-l-indx-8-tool/) can leave slots 7–8 free. The standard
cassette prints its upper band and noses in tool 3 and its body and shoe in
tool 6; the optional
[light trial](#playpause-light-trial) needs no slot beyond that. Each 3MF in
`concept-b-indx` includes the suggested tool assignments and material swatches.
Select the printer and filament profiles yourself. Check the tool numbers in
Preview. The general `concept-b-3mf` download keeps
its original single-part files and two-tool key assignments.

| Tool | Prusament · 1.75 mm                                                                           | Print once                                                                      | Estimate |
| ---- | --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- | -------- |
| 1    | [PETG Mango Yellow](https://www.prusa3d.com/de/produkt/prusament-petg-mango-yellow-1kg/)      | Previous and Next caps, `seat_frame` and `seat_shoe_button`                | ~17 g    |
| 2    | [PETG Ocean Blue](https://www.prusa3d.com/de/produkt/prusament-petg-ocean-blue-1kg/)          | Skip symbols, `tray`, `floor` and `key_deck`                                    | ~330 g   |
| 3    | [PETG Lipstick Red](https://www.prusa3d.com/de/produkt/prusament-petg-lipstick-red-1kg/)      | Play/Pause cap, cassette upper band and noses                                   | ~70 g    |
| 4    | [PETG Signal White](https://www.prusa3d.com/de/produkt/prusament-petg-signal-white-1kg/)      | Play/Pause symbol and `cover`                                                   | ~147 g   |
| 5    | [TPU 95A Jet Black](https://www.prusa3d.com/de/produkt/prusament-tpu-95a-jet-black-500g-nfc/) | `surround`, separately from PETG                                                | ~21 g    |
| 6    | [PETG Jet Black](https://www.prusa3d.com/de/produkt/prusament-petg-jet-black-1kg/)            | Cassette lower body and shoe; the variants swap the upper band to tools 4 and 1 | ~5 g     |

The TPU part
stays replaceable. Use the [Prusament TPU 95A guide](https://help.prusa3d.com/article/prusament-tpu-95a-material-guide_899653)
for the print surface and profile. The clear film is cut to size and
needs no tool slot.

The estimates include the keys, tray and one cassette for **one player**.
They use separate jobs for each non-key part, 100% infill for the seating plate
and key deck and 20% elsewhere. They were sliced in PrusaSlicer 2.9.2 with
0.4 mm nozzles, 0.2 mm layers, four perimeters, five top and bottom layers and
[PETG density of 1.27 g/cm³](https://prusament.com/wp-content/uploads/2022/10/PETG_Prusament_TDS_2021_10_EN.pdf#page=2).
[TPU density is 1.25 g/cm³](https://storage.googleapis.com/prusa3d-content-prod-14e8-wordpress-prusament-prod/2025/05/80316f6d-tds-prusament_tpu_95a_en-1.pdf#page=2).
Allow extra for loading, purging, supports, brims and failed prints.
The estimates predate the deeper shoe and its matching floor.
Tools 1 and 2 were then adjusted from the CAD volumes for the merged key deck and jack fork, without slicing again.
Slice the updated parts before ordering material for a batch.

The selections approximate the design using [Prusa’s measured colours](https://help.prusa3d.com/article/hueforge-filament-transparency-values-and-hexcodes_762314).
Lipstick Red is darker than the design red and Signal White is cooler than
the cream. The marks are only 0.6 mm thick, so check the contrast on the cap.
If you have black PETG, try it in place of Ocean Blue for the skip symbols.
[Jet Black](https://www.prusa3d.com/de/produkt/prusament-petg-jet-black-25g-sample/) is more opaque.

### Check the reader's holes

Measure the two PN532 mounting holes and confirm the centres match the drawing.
The tray pedestals take two M3×8 screws from above into heat-set inserts; drill the two used holes to Ø3.4 mm (the usual 5 mm holes and the 3 mm holes of [KAMAMI’s V3 modules](https://kamami.pl/en/rfid/564011-modrfid-nfc-pn532-non-contact-identification-module-rfid-nfc-5906623455966.html) both work as clearance).
A board with 5 mm holes can shift about 1.2 mm on the pins, which is expected.
If the centre spacing differs, adapt the mounts before printing.

## Print and build

For a Prusa CORE One L+ INDX, download **`concept-b-indx`** and follow the
[four-colour instructions](#four-colour-keys-on-indx). The general download
**`concept-b-3mf`** includes individual print files and
[print notes](../cad/sundae/printing.md). The full `concept-b` artifact also
includes the general files under `3mf/`, equivalent STLs in `print/`, STEP, DXF and
the labels. You can also [build locally](../CONTRIBUTING.md#cad). Import each
3MF at 100% in its supplied orientation. Choose your own machine and filament
profiles. Open `cassette` as a project to keep its [pause](#cassette-and-artwork). Start with PETG,
a 0.4 mm nozzle, 0.2 mm layers including the first, four walls and five top
and bottom layers. Use a bed with room for 196 × 166 mm plus any skirt or brim.
Inspect bridge paths and first-layer expansion before starting. PrusaSlicer
flagged long bridges on `cover`, `cassette` and `floor`. The ceilings
of the tray's four strip recesses also print as 16 mm bridges. The grille
grooves are blind. Keep supports out of the detent gaps and the tag
pocket. Pilot the fit on the key deck and one cassette first.

| Parts                      | Material and build face                                        | Check                                                                                                                                                         |
| -------------------------- | -------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| tray, cover                | Ocean Blue PETG bottom down, Signal White PETG face down       | Jack bore, posts, two cassette stops, two controller ribs and 3.2 mm grille bridges. Four 1.2 mm strip recesses underneath, their 16 mm ceilings bridged flat |
| floor                      | Rigid dark PETG, tape side down                                | 17 mm bridge around the plunger hole, four locating tabs and the jack fork with crisp crush ribs                                                              |
| surround                   | 95A TPU, flange down                                           | Four guide ramps and clear 1.8 mm slots behind the bows                                                                                                       |
| cassette                   | Jet Black PETG bottom down; upper band and noses in the accent | Body plus separate press-fit shoe, no glue. Pauses at 3.05 mm for the NFC tag. Keep the noses and the recess clear                                            |
| previous, play_pause, next | PETG, flanges down                                             | See the two-colour instructions below                                                                                                                         |
| key_deck, seat_frame  | Solid PETG, flat back down                                     | Square cutouts 14.1 mm. Verify all switch clips engage                                                                                                        |

The key deck is the switch plate and the travel stop in one print.
The 1.6 mm floor under each switch sets the preload, so check the first layer for squash.

### Four-colour keys on INDX

Use your own 0.4 mm INDX profile with the [five-tool setup](#five-tool-setup-for-the-complete-player). The
`concept-b-indx` archive includes German instructions in `00_Druckhinweise.txt`.
Print the two files in `01_Tasten/` as separate jobs. Leave the parts
of each key together. Check the tool colours in Preview before printing.

| Print job           | Cap      | Symbol        | First symbol layer at 0.2 mm |
| ------------------- | -------- | ------------- | ---------------------------- |
| `01-Skip.3mf`       | 1 · Gold | 2 · Dark teal | 11.6 mm                      |
| `02-Play-Pause.3mf` | 3 · Red  | 4 · Cream     | 13.2 mm                      |

For one job, use `03_Alternativen/Sundae-INDX-4-Farben.3mf` instead.
It uses the same four slots but [changes tools more often](adr/0019-sundae-indx.md).
The single keys in `03_Alternativen/Einzeltasten/` use the same pairs as
the two recommended jobs. Choose one layout to avoid printing extra keys.

Print every remaining part in `02_Teile/` once.
The STEP and DXF files under `04_CAD/` are for reference. Open `cassette.3mf`
as a project so that its [pause](#cassette-and-artwork) loads.

### Play/Pause light trial

The standard player has no status light. The **`concept-b-led`** download
is an optional optical and fit test for adults. The same three files are
in `03_Alternativen/Lichtprobe/` in `concept-b-indx` and `Lichtprobe/` in
`concept-b`. Keep these parts off the standard build list.

![Play/Pause strip, wire slot and exit toward the ESP32](images/concept-b/play-light.svg)

The [moving strip trial](adr/0029-sundae-strip-route.md) keeps two WS2812B pixels inside the black liner, facing the white symbol.
The standard lid, key deck and switches stay unchanged. The deck already has the slot and channel for the leads.

1. Print `01-Lichttaste.3mf` flange down with Lipstick Red on tool 3, Signal White on 4 and Jet Black on 6.
   Use a wipe tower and inspect the black rail bridges and the first white bridge at Z = 10.4 mm with 0.2 mm layers.
   Reject sagging bridges or a separating diffuser.
2. Use the standard `key_deck`. Check its slot and the channel underneath for strings and sharp edges.
3. Compare the insulated strip and joints with the 14 × 12 × 5 mm envelope in `Lichtprobe.step`.
   Use two adjacent pixels from a 144 LED/m strip with cut marks between pixels.
   With power disconnected, attach three flexible leads (up to 1.2 mm outside diameter each) to +5 V, GND and DIN at the right end.
   Insulate the joints and tuck the strip onto the two rails from underneath, emitters up.
   Check the nominal 2 mm gap to the diffuser and daylight contrast.
4. Feed the free ends through the rounded slot before fitting a connector.
   Lay them side by side in the 4.5 mm wide, 1.6 mm high underside channel.
   Leave a loose bend under the strip for the full 3 mm stroke.
   Turn down between Play and Next, run behind the Next key and enter the left ESP32 solder channel from the USB end.
   The orange STEP solids show space for the bundle up to the board entry, excluding slack, connectors and terminations.
5. Check centre and corner presses, return and repeated cycling with the actual leads.
   Stop if the strip shifts, the leads tighten, rub or pinch, or the solder joints move.
   Check the unlit symbol, glare, red light leakage and two gentle pulses after release.

**Keep this trial out of the player.**
The rails support the strip but cannot lock it in place.
Retention, strain relief, bend life and electrical operation still need bench validation.
ESPHome has no LED output or playback acknowledgement yet.

### Individual keys and colour

In the general `concept-b-3mf` download, the individual key 3MFs each contain one object with two aligned volumes, **Cap** on filament 1
and **Symbol** on filament 2. Open the object in PrusaSlicer's sidebar to select
them. The display colours depend on the active filament presets. Keep the two
volumes together so the raised marks print onto the key face. The STL is fused.

With a single filament, leave both volumes on the same tool. At 0.2 mm layers,
[add a colour change](https://help.prusa3d.com/article/color-change_1687) on the first
symbol layer in Preview. For Previous and Next, change from gold to dark teal at
11.6 mm, after the 11.4 mm face. Print Play/Pause separately and change from red
to cream at 13.2 mm, after the 13 mm face. Check the last three layers before printing.

### Cassette and artwork

![Thick shoe and two orientation notches facing the matching well](images/concept-b/fit.jpg)

Use a matching cassette body, shoe, floor, tray and plunger from the same download.
The larger shoe and the NFC pocket moved, so the earlier prints are incompatible.
The Ø27 × 1 mm pocket for a Ø25 mm NFC sticker sits 2 mm above the bed, 15 mm behind the cassette centre.
The reader sits 4 mm farther back with 5.6 mm from the PCB to the far face of the tag.

![The picture and film clamped under the six noses on the cassette deck](images/concept-b/label.jpg)

The [A4 sheet](labels/Sundae-labels.pdf) and the [single label](../cad/sundae/label.svg) carry the
artwork at the old 93.6 × 41.6 mm size. The picture now goes into a laminating pouch: scale the
artwork to your pouch's inner window — measure the seal border — before printing.

`cassette.3mf` stores one pause. Open the file with
**File › Open project** or choose **Open as project** when you drop it onto
PrusaSlicer. Importing, or loading the geometry only, discards the pause. The file carries
a printer, print or filament profile, so your selected profiles stay active.
Check that the pause appears on the layer slider in Preview.

1. **Body.** Print `cassette` bottom-down and `shoe` flat beside it, tenon
   up. The six noses and the pocket ceiling print as 45° faces and short
   bridges without support. Check the bridges on a test print first. The
   print **pauses after 3.05 mm**, once the 1 mm pocket above the 2 mm floor
   skin is complete. Park the nozzle clear and stick the tag flat on the
   bottom of the pocket, below its rim, then resume; the following layers close the tag in. Inspect the
   bridge over the pocket and check the tag after cooling. Press the shoe's
   tenon into the pocket in the body's bottom until flush; the friction fit
   holds, no glue.
2. **Load.** Print the picture on 120–150 g/m² white card, trimmed to the
   inner window of an 86 × 54 mm laminating pouch (measure your pouch's seal
   border), and seal it. Drop the pouch into the ≈ 87 × 55 × 1 mm recess on
   the deck, picture up. The six noses — three per long side in columns —
   overhang the opening and clamp the pouch. Their 45° wedges are lead-ins
   and block tools from reaching it.
3. For a change, take the cassette away from the child. Lift the pouch out
   at a nose. Replace the print and reassign the same UID to the new
   playlist in Home Assistant. The artwork carries no data.

The 78 × 16 mm shoe presses into a 2 mm pocket and projects 9 mm below the body.
Lower the cassette straight down, picture up and shoe towards the keys.
The bevel guides the shoe into the flared opening and the straight walls limit rocking.
The two side detents hold the cassette down.
Lift it straight out using the scoops.
Two rigid stops on the tray enter notches in front of the shoe.
The 2.4 mm
bevel guides the cassette at the corners and ends. It narrows to 1 mm over
each spring to preserve the flexible wall. Four short side guides narrow the
clearance from 0.8 mm to 0.4 mm per side. Each has a 2 mm high, 45° ramp with
0.6 mm rounds. These are part of the replaceable surround. Backwards, the
shoe hits the floor. Picture down, the deck hits the two stops in either
direction. Both mistakes leave the cassette visibly high. Lift it out without
forcing it.

### Cassette seating interlock

![Well floor lifted above the captive button, CHERRY switch and plate](images/concept-b/interlock.jpg)

The shoe presses a single recessed button near the cassette centre.
The nominal switch closes in the final 0.2 mm of travel.
See [the limits of this check](adr/0031-sundae-guided-shoe.md).

1. Print `seat_frame` flat and `seat_shoe_button` column-top-down in solid PETG.
   Check the 12 mm bridge over the floor window and the snap collar for sag or loose strands.
2. Clip one MX Black into the single-hole plate.
   With power disconnected, wire its two contacts to GPIO33 and GND.
   Insulate the joints and run the leads through the open end towards the keys, clear of the antenna.
   Seat the plate between the tray rails.
3. Before fitting the floor in step 6 below, put the flange on the stem and lower the floor over the narrow end.
   Check that the plate stays captive and the button returns freely below the main well surface.
   Account for the small plunger whenever lifting the floor and keep it away from children.

### Electronics and assembly

![Three key caps, twelve switches, four screws and the key deck separated vertically](images/concept-b/switches.jpg)

The square openings in the key deck are the switch mounts, four per key. Use the three-pin
[CHERRY MX2A-11NN with frame clips](https://www.cherry.de/fileadmin/media/Industrial/Switch/MX_BLACK/Data_sheet_MX2A_Black.pdf).
The switch housings pass through the deck. A bar across a hole would block one.
No Omron switch, glue or hot-swap socket is needed. The two electrical pins are
wired directly and the whole deck unplugs for service.

1. Fit the threaded inserts flush before fitting electronics.
   Eight go in the cover and four in the skip-key plinths.
   Check the tip of each screw clears the blind end.
   Dry assemble first.
2. Press each switch into the key deck from the top until both clips engage underneath and its flange seats flat.
   Reject loose or partly latched switches.
   Wire the two contact pins of each group of four in parallel, one side to its own signal lead, the other to a ground shared by all three groups.
   Insulate the joints.
   Join the four leads to two JST RCY pairs, Previous with ground and Play/Pause with Next.
   Fit the second pair the other way round, socket for plug, so that the two cannot be swapped.
   Route the leads through the open rear notches of the plinths and keep them clear of the stems.
   Secure the deck with four screws.
   Thread a 2.5 mm cable tie under each of the two bridges behind the deck.
   Plug in the pairs, lay them across the bridges and secure the housings with the ties.
   Leave slack on both ends.
   Trim flush and check that no cut edge can rub a lead.
3. With power disconnected, fit the PJ-005A from inside, without the supplied external nut or washer.
   Slide the thread into the bore until the shoulder sits against the wall.
   The fork under the well floor traps it in step 6, so the jack stays loose until then.
   Check the plug seats fully.
   The design allows 10.1 mm of insertion and the threaded nose projects 0.5 mm.
4. Solder the controller leads from below and route the wires along the two channels towards the USB end.
   Seat the PCB in its cradle, antenna towards the rear and USB towards the rear tray wall.
   Two ribs in the cover hold it down once the case is closed.
   Their feet must land on bare PCB just inside the solder rows, so trim any joint that spreads inwards.
   Drop the USB cable into the open-top notch in the rear tray wall; the
   cover's nose closes the notch from above and traps the cable.
   Use USB only on the bench.
5. Select I²C on the [PN532](https://www.elechouse.com/elechouse/images/product/PN532_module_V3/PN532_%20Manual_V3.pdf)
   with switch 1 ON, 2 OFF. Solder short leads on the component side. Set
   the board straight down onto the two braced pedestals and screw it down
   with two M3×8 screws from above, components down and I²C pads
   towards the controller. Leave the underside of the antenna free of loose
   loops. Dress the bundle down towards the base and across to the right.
   Secure insulated wires along the floor, away from moving caps and screw posts.
   Keep the jack leads slack and strain-relieved. Check for trapped wires.
6. Lower the well floor with its recess towards the keys.
   Its fork drops over the jack behind the shoulder, the two cassette stops come up through their slots and the four L-shaped tabs fit around the inner ends of the tray supports.
   Press down over the fork until its crush ribs take up the 0.3 mm collar gap.
   They stop the jack turning without a shim or glue.
   Keep the fork off the solder tabs.
   Check that the floor sits flat on all supports, because a raised floor changes when the seating switch closes. Allow 0.3 mm clearance per side.
   Its two small rings limit reader lift. Fit the TPU surround over it. Put each key
   on its four stems and lower the cover over the six wall-backed alignment
   tongues. Check for free return, then fasten the shell from underneath.
   Check all eight heads sit below the floor of their strip recess.

### Grip strips and wear parts

![Underside of the tray with two rubber strips in their recesses and two lifted off the screws they cover](images/concept-b/service.jpg)

Four strips of self-adhesive SBR rubber grip the table and hide the eight shell
screws ([ADR 0026](adr/0026-sundae-grip-strips.md)). Each sits in a 1.2 mm deep
recess and stands 0.8 mm proud of the tray, so a closed lip surrounds every edge.
Each recess ceiling prints as a bridge, so the strips stick to its ribbed underside.
Work with the player upside down on a folded towel, so its weight rests on the
case and not on the keys.

1. Cut two strips 15 × 119 mm and two strips 83 × 15 mm from the sheet with a craft
   knife and a steel rule. Keep the corners square. They are 0.5 mm smaller than
   each recess on every side. Cut 15 mm bands along the 300 mm side. Three bands,
   cut 119 + 83 + 83 or 119 + 119, make two sets.
2. Wipe each recess with isopropyl alcohol and let it dry. Peel the backing and
   press each strip into its recess, long strips at the sides, short strips across
   the front and back. Press hard along every edge and along the length, so the
   adhesive flows into the bridge's ribs. Leave the player upside down on the towel
   for an hour before it goes on the table.
3. Check that no strip edge stands clear of its lip and that the player does not
   slide when a key is pressed hard. Reject a strip that lifts at a corner.
4. For service, peel the strips off from a corner. Discard them. Cut and fit new
   strips after reassembly.
5. Remove the eight shell screws, turn the player upright and lift the cover.
   Lift out the surround as one piece, leaving the rigid floor, reader and wiring
   seated. A worn cam or guide needs only a replacement `surround.3mf`. Caps
   lift off separately. Keep the cassette closed.
6. For a switch failure, free the two connector ties, unplug by the housings and remove the four deck screws.
   Lift the wired deck out and replace the switch.
   Secure the plugs with fresh ties and check the key assignment.
   Reassemble and repeat the retention and input checks.

### Connections

| From                              | To                                                                 |
| --------------------------------- | ------------------------------------------------------------------ |
| Jack terminal 1, centre           | DevKitC 5V                                                         |
| Jack terminal 2, sleeve           | DevKitC GND. Insulate unused switched terminal 3 separately        |
| PN532 VCC, GND                    | DevKitC 3V3, GND                                                   |
| PN532 SDA, SCL                    | GPIO21, GPIO22                                                     |
| Previous, Play/Pause, Next groups | GPIO25, GPIO26, GPIO27 respectively, closing to GND                |
| Cassette seated                   | GPIO33 with internal pull-up, one normally open shoe switch to GND |

Verify polarity and 5 V before connecting the controller. Use only the designated
supply. Other voltages can share the plug shape. Unplug the adapter before USB
programming. Espressif specifies mutually exclusive power sources. Check the
3.3 V rail and regulator temperature with the reader polling and Wi-Fi active.
No mains voltage enters the case.

The [ESPHome configuration](../sundae.yaml) and [cassette gate](../cassette_gate.h) expose Cassette seated, Cassette UID and the three keys.
After 100 ms of continuous closure, two matching scans at 250 ms intervals enable the keys.
A missing UID leaves them locked.
Use rising edges for transport commands and pause playback when Cassette UID becomes empty.
Insertion alone never starts playback.
Opening the shoe switch clears the UID immediately.
While seated, the controller tolerates missed reads for 750 ms from the last match and checks expiry every 50 ms.
If the reader sees another UID after selection, lift and reseat the cassette.
Keep other tags away from the reader.
Mapping the UID to a player
and playlist belongs in Home Assistant. The automation for playback, resume,
volume limits and unknown tags is outside this prototype. See the
[controller setup](../CONTRIBUTING.md#esphome).

## Force and wear

The skip keys are 36 × 34 mm and Play is 48 × 34 mm. Each gap between
the exposed key faces is 16 mm. The captive flanges extend under the cover.
Four [MX Black switches](https://www.cherry.de/en-us/product/mx2a-black) share a cap,
and one contact closes the circuit. The controller waits for 15 ms closed and
80 ms continuously open to avoid retriggering as a finger rolls across the key.
The estimated finger forces are in [ADR 0016](adr/0016-sundae-keys.md#estimates).
The surround's guides and spring slots are described in
[ADR 0017](adr/0017-sundae-service.md#guides-and-spring-slots).

Check for trapped fibres, crumbs, liquid and edges that can be picked up or
torn. Inspect the moving gaps during insertion and removal. Reject any trapping,
damage, sticking or loss of the tactile seat. Remove the surround for cleaning
and dry completely before reassembly. Bridging a slot with TPU would tie the
moving strip to the rim and change its stiffness. Retest force and fatigue
after any change to the material or spring geometry.

## Prototype acceptance

- Test the actual switch and detents on the bench.
  Verify an empty UID and no key events while hovering, reversed, upside down, or missing the shoe.
  Insert a 1 mm shim under each edge and corner in turn before loading, then repeat by lifting an already seated cassette.
  Reject a player that enables the keys with a shim in place or fails to clear the UID on lifting.
  Check the button also closes consistently when fully seated and a disconnected lead keeps the keys locked.
  Let go after insertion and reject any spring lift, chatter or need to hold the cassette down.
  Verify selection after an early hovering read, a cold boot with a cassette present and a quick swap.
  Test a missing tag, two nearby tags, stalled reads and removal with a key held.
  Confirm the new selection waits for a fresh press of Play.

- Use a force gauge and a rounded probe at the centre, all edge midpoints
  and all corners of each key. Target one event per push, 1–3.5 N to operate,
  full return and no neighbour activation. Test rolls, simultaneous presses and
  firm holds. Check switch travel, stop contact and no stem bottoming at overload.
- Press a 10 mm round probe midway between each pair of keys at 5 N and
  monitor both inputs. Reject simultaneous triggers. Repeat while rolling
  the probe towards each key.
- Try 20 one-handed insertions without looking, starting slightly sideways,
  corner first and at an angle. Repeat with a narrow grip at each scoop.
  Require a clear tactile seat without wedging or a second hand. Try both
  face-down directions and the reversed shoe. All must stay high and lift free.
- Weigh the assembled player without a cassette. Measure peak insertion and
  extraction forces with a gauge on the intended surface when new and after
  100, 1,000, 5,000 and 10,000 changes. Pull vertically at each scoop separately. Target a peak pull no
  greater than 40% of the player's weight in newtons (2.35 N for 600 g).
  Reject any lifting, tipping or sliding even below that target. Tune the cam
  projection on the replaceable surround in 0.1 mm steps and retest.
- Check every cassette for positive seating, comfortable removal, tag detection
  and correct UID after repeated swaps. Reject a loose label or a stack that
  lifts out under a fingernail.
- Suggested screening run on sacrificial samples: 100,000 presses per key
  alternating centre and corners, 10,000 cassette changes and 100 label swaps.
  Recheck forces and captures periodically. Reject cracks, shedding, missed
  inputs, sticking or more than 20% force drift. Change a worn surround,
  switch or key independently. Retire a damaged cassette.
- Stick a strip to the underside of a 16 mm PETG test bridge, as in the tray's
  recesses, and pull it after a day. Leave the finished
  player on the intended table overnight and check the finish for marks. Try to
  lift each strip without tools. Reject any screw access, a lifting edge or a torn strip. Confirm every key harness
  stays restrained after servicing and that the other two keys still work.
- Push an upside-down cassette down firmly at each stop.
  Reject a stop that bends, whitens or cracks, and a cassette that sinks past it.
  Plug the supply in and out 50 times and check that the jack, its fork and the well floor stay put.
- Test drops, twisting, compression, cord pulls, socket rotation, sliding and
  tipping on the intended surface. Check all seams, screw covers, printed
  details, label, film, nose clamp, tag containment and wiring after abuse. Check for pinching
  and [small parts after breakage](https://www.cpsc.gov/FAQ/Small-Parts-and-Choking-Hazard-Labeling-FAQs).
  Keep the [cord out of the child's reach](https://www.cpsc.gov/Safety-Education/Safety-Alerts).
  Keep untested and damaged units away from children.
