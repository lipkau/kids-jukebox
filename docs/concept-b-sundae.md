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
[two-colour printing](adr/0018-sundae-key-colours.md), [sourcing every part](adr/0025-sundae-sourced-parts.md) and [grip strips](adr/0026-sundae-grip-strips.md).

## Hardware

![Open tray with the reader, controller, power inlet and three stages of key assembly](images/concept-b/inside.jpg)

The red PN532 board sits under the well. The ESP32 sits on the right.
From left to right the keys show the exposed switches, the travel stop and the cap.
The three narrow red blocks just behind the keys show clearance for the inline connectors.

Every part below is either printed or listed with a shop. The links were checked
in December 2026. Check the delivered boards against their drawings before printing.

| Quantity      | Part                                                                                                                                                           | Where                                                                                                                                                                                                    | Fit                                                                                                                                      |
| ------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| 1             | [Espressif ESP32-DevKitC V4](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html), WROOM-32E                        | [Reichelt](https://www.reichelt.de/de/de/shop/produkt/entwicklungsboard_esp32-wroom-32e-341303)                                                                                                          | [27.94 × 48.26 mm board](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf). Remove any headers                     |
| 1             | PN532 NFC module V3, the common red board ([Elechouse drawing](https://www.elechouse.com/elechouse/images/product/PN532_module_V3/PN532_shematic_drowing.pdf)) | [HESTORE](https://www.hestore.eu/de/prod_10047990.html), ships from Hungary. Otherwise any in-stock seller on [Geizhals](https://geizhals.de/rfid-nfc-modul-pn532-verschiedene-hersteller-a1520286.html) | 42.7 × 40.4 mm, mounting centres 27.8 × 25.2 mm. Measure the holes and pick the tray to match                                            |
| 15            | [CHERRY MX2A Black MX2A-11NN](https://www.cherry.de/en-us/product/mx2a-black), plate mount                                                                     | [Reichelt](https://www.reichelt.de/de/de/shop/produkt/cherry_mx_black_-_tastenmodul_-_schnappbefestigung-361526)                                                                                         | Four per key and three for seating, [full-height MX geometry](https://media.digikey.com/PDF/Data%20Sheets/Cherry%20PDFs/MX%20Series.pdf) |
| 2 packs       | JST RCY two-pole leads, two pairs per pack ([JST drawing](https://www.jst-mfg.com/product/pdf/eng/eRCY.pdf))                                                   | [Androegg](https://www.androegg.de/shop/jst-300mm-anschlusskabel-2-polig-jst-300mm-bec-2-pin-male-female/)                                                                                               | One pair per key, one spare. Each mated pair must fit 24 × 7 × 5 mm                                                                      |
| 1             | [Same Sky PJ-005A](https://www.sameskydevices.com/product/resource/pj-005a.pdf) power jack                                                                     | [TME](https://www.tme.eu/en/details/pj005a/dc-power-connectors/same-sky-r/pj-005a/) or [DigiKey](https://www.digikey.de/de/products/detail/same-sky-formerly-cui-devices/PJ-005A/165838)                 | 5/16-32 bush, 10.8 mm shoulder, 2 mm centre pin                                                                                          |
| 1             | [Mean Well GST18E05-P1J](https://www.meanwell.com/Upload/PDF/GST18E/GST18E-SPEC.PDF), EU plug                                                                  | [Reichelt](https://www.reichelt.de/de/de/shop/produkt/steckernetzteil_15_w_5_v_3_a-171086)                                                                                                               | Regulated 5 V, centre positive, 5.5 × 2.1 mm barrel                                                                                      |
| 1 pack of 100 | CNC Kitchen M3 × 5.7 heat-set inserts                                                                                                                          | [3DJake](https://www.3djake.de/cnc-kitchen/gewindeeinsatz-m3-standard)                                                                                                                                   | 18 per player, 4 mm bores. Calibrate on scrap first                                                                                      |
| 3 packs of 25 | CNC Kitchen M3 low-head screws, ISO 14580, A2, Torx T10: **M3 × 30**, **M3 × 16**, **M3 × 10**                                                                 | [3DJake](https://www.3djake.de/cnc-kitchen/m3-zylinderschrauben-niedriger-kopf-iso-14580-edelstahl-a2-70)                                                                                                | 8 × 30 mm shell, 6 × 16 mm switch modules, 2 × 16 mm jack, 2 × 10 mm controller. Heads Ø5.5 × 2.4 mm                                     |
| 2 × 10 m      | Stranded wire 0.14 mm², two colours                                                                                                                            | [BerryBase](https://www.berrybase.de/kupferlitze-isoliert-1x0-14mm-10m/farbe-gelb) (pick each colour on the page)                                                                                        | Switch banks, reader, controller and jack                                                                                                |
| 1 set         | Heat-shrink set, 100 pieces, 1.5–13 mm                                                                                                                         | [BerryBase](https://www.berrybase.de/schrumpfschlauch-set-100-teilig-schwarz)                                                                                                                            | Insulate every joint                                                                                                                     |
| 1 pack of 100 | Cable ties 100 × 2.5 mm                                                                                                                                        | [BerryBase](https://www.berrybase.de/kabelbinder-100-x-2-5mm-transparent-100-stueck)                                                                                                                     | One per switch connector, more to dress the wiring                                                                                       |
| 1 roll        | Lead-free solder, 0.5 mm, 100 g                                                                                                                                | [BerryBase](https://www.berrybase.de/en/mcpower-solder-lead-free-oe0.5mm-100g-roll)                                                                                                                      | Every joint on the switch banks, reader, controller and jack                                                                             |
| 1 bottle      | Isopropyl alcohol, 1 l                                                                                                                                         | [BerryBase](https://www.berrybase.de/en/teslanol-ip-isopropanol-1000ml)                                                                                                                                  | Degrease the strip recesses before the grip strips go in                                                                                 |
| 1             | Micro-USB data cable, 1 m                                                                                                                                      | [BerryBase](https://www.berrybase.de/en/official-raspberry-pi-micro-usb-cable-black-1.0m)                                                                                                                | Flash the ESP32. A charge-only cable will not connect                                                                                    |
| 1 sheet       | SBR solid rubber, 2 mm, about 65 Shore A, self-adhesive one side, 200 × 300 mm                                                                                 | [fugendichtband24](https://www.fugendichtband24.de/SBR-Vollgummimatte-2mm-Staerke-0-5m-x-0-5m-einseitig-selbstklebend-ca-65-Shore.htm), the 200 × 300 mm variant on the page                             | Four grip strips per player over the shell screws. One sheet makes about eight sets                                                      |
| Per cassette  | Ø25 mm NTAG213 NFC sticker, up to 0.4 mm thick                                                                                                                 | [nfc.supply](https://nfc.supply/de/p/2)                                                                                                                                                                  | Non-metallic, in a closed Ø27 × 1 mm pocket                                                                                              |
| Per cassette  | Laminating pouch 86 × 54 mm, 2 × 125 µm                                                                                                                        | Any office supplier; card-format pouches                                                                                                                                                                 | The print is sealed inside; the noses clamp the pouch; no adhesive                                                                       |
| 1 pack        | White 120 g/m² A4 paper, laser and inkjet, 250 sheets                                                                                                          | [office-discount](https://www.office-discount.de/plano-kopierpapier-215673)                                                                                                                              | Five labels per sheet. 120–150 g/m² all fit                                                                                              |

For 30 cassettes, order 30 tags, 30 labels and enough film for 30. The red
filament they need is under the [tool table](#five-tool-setup-for-the-complete-player).

The jack bridge holds the jack with crush ribs, so the jack needs no shim or glue.
Filament is in the [tool table](#five-tool-setup-for-the-complete-player).

**Tools:** a soldering iron, a Torx T10 screwdriver, side cutters, a craft knife
and a steel rule. A standard conical tip sets the inserts. The
[CNC Kitchen insert tips](https://www.3djake.de/cnc-kitchen/einschmelzhilfen-ts100)
make it easier, but they fit only TS100, TS101 and Pinecil irons.

The model assumes 1.6 mm PCB stock and solder joints trimmed flush on the antenna
side. The ESP32 clamp requires a headerless board, and Reichelt's board comes with
pin headers, so desolder or cut them off before assembly.

### Five-tool setup for the complete player

Keep the four PETG colours loaded and use tool 5 for **Prusament TPU 95A Jet Black**.
The cassette surround shown in dark teal in the renders will print black.
The [eight-tool INDX](https://www.prusa3d.com/product/prusa-core-one-l-indx-8-tool/) can leave slots 7–8 free. The standard
cassette prints its upper band and noses in tool 3 and its body and shoe in
tool 6; the optional
[light trial](#playpause-light-trial) needs no slot beyond that. Each 3MF in
`concept-b-indx` includes the suggested tool assignments and material swatches.
Select the printer and filament profiles yourself. Check the tool numbers in
Preview, including the tray variant. The general `concept-b-3mf` download keeps
its original single-part files and two-tool key assignments.

| Tool | Prusament · 1.75 mm                                                                           | Print once unless marked as an alternative                                      | Estimate |
| ---- | --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------- | -------- |
| 1    | [PETG Mango Yellow](https://www.prusa3d.com/de/produkt/prusament-petg-mango-yellow-1kg/)      | Previous and Next caps, six plates and three seating buttons                    | ~24.4 g  |
| 2    | [PETG Ocean Blue](https://www.prusa3d.com/de/produkt/prusament-petg-ocean-blue-1kg/)          | Skip symbols, **one** tray, `floor`, all three `*_stop` travel stops            | ~319 g   |
| 3    | [PETG Lipstick Red](https://www.prusa3d.com/de/produkt/prusament-petg-lipstick-red-1kg/)      | Play/Pause cap, cassette upper band and noses                                   | ~70 g    |
| 4    | [PETG Signal White](https://www.prusa3d.com/de/produkt/prusament-petg-signal-white-1kg/)      | Play/Pause symbol, `cover`, `esp_clamp` and `jack_bridge`                       | ~147 g   |
| 5    | [TPU 95A Jet Black](https://www.prusa3d.com/de/produkt/prusament-tpu-95a-jet-black-500g-nfc/) | `surround`, separately from PETG                                                | ~21 g    |
| 6    | [PETG Jet Black](https://www.prusa3d.com/de/produkt/prusament-petg-jet-black-1kg/)            | Cassette lower body and shoe; the variants swap the upper band to tools 4 and 1 | ~5 g     |

Each wildcard covers `previous`, `play_pause` and `next`. The TPU part
stays replaceable. Use the [Prusament TPU 95A guide](https://help.prusa3d.com/article/prusament-tpu-95a-material-guide_899653)
for the print surface and profile. The clear film is cut to size and
needs no tool slot.

The estimates include the keys, standard tray and one cassette for **one player**.
They use separate jobs for each non-key part, 100% infill for switch plates
and stops and 20% elsewhere. They were sliced in PrusaSlicer 2.9.2 with
0.4 mm nozzles, 0.2 mm layers, four perimeters, five top and bottom layers and
[PETG density of 1.27 g/cm³](https://prusament.com/wp-content/uploads/2022/10/PETG_Prusament_TDS_2021_10_EN.pdf#page=2).
[TPU density is 1.25 g/cm³](https://storage.googleapis.com/prusa3d-content-prod-14e8-wordpress-prusament-prod/2025/05/80316f6d-tds-prusament_tpu_95a_en-1.pdf#page=2).
Allow extra for loading, purging, supports, brims and failed prints.
The estimates predate the seating hardware and the extra tray rails.
Allow extra yellow for the three seating plates and buttons.
Use a second sample or print the hidden plates in another PETG colour.
Each additional cassette takes about 55 g of Jet Black PETG for body and shoe
plus a few grams of accent for the upper band and noses, so 30 cassettes need
two 1 kg spools.

The selections approximate the design using [Prusa’s measured colours](https://help.prusa3d.com/article/hueforge-filament-transparency-values-and-hexcodes_762314).
Lipstick Red is darker than the design red and Signal White is cooler than
the cream. The marks are only 0.6 mm thick, so check the contrast on the cap.
If you have black PETG, try it in place of Ocean Blue for the skip symbols.
[Jet Black](https://www.prusa3d.com/de/produkt/prusament-petg-jet-black-25g-sample/) is more opaque.

### Choose one tray

Measure the two PN532 mounting holes and confirm the centres match the drawing.
In the general download, `PETG/tray.3mf` has 4.4 mm pins for 5 mm holes.
[KAMAMI’s V3 modules](https://kamami.pl/en/rfid/564011-modrfid-nfc-pn532-non-contact-identification-module-rfid-nfc-5906623455966.html)
list 3 mm holes. For those, substitute `variants/tray-for-3mm-reader-holes.3mf`
with 2.5 mm pins. Both versions use the same floor to limit lift. If the centre
spacing differs, adapt the mounts before printing.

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
flagged long bridges on `cover`, `cassette`, `esp_clamp` and `floor`. The ceilings
of the tray's four strip recesses also print as 16 mm bridges. The grille
grooves are blind. Keep supports out of the detent gaps and the tag
pocket. Pilot the fit on one outer key module and one cassette first.

| Parts                      | Material and build face                                        | Check                                                                                                                |
| -------------------------- | -------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| tray, cover                | Ocean Blue PETG bottom down, Signal White PETG face down       | Jack bore, posts and 3.2 mm grille bridges. Four 1.2 mm strip recesses underneath, their 16 mm ceilings bridged flat |
| floor                      | Rigid dark PETG, tape side down                                | 12.6 mm bridge and four locating tabs underneath                                                                     |
| surround                   | 95A TPU, flange down                                           | Four guide ramps and clear 1.8 mm slots behind the bows                                                              |
| cassette                   | Jet Black PETG bottom down; upper band and noses in the accent | Body plus separate press-fit shoe, no glue. Pauses at 2.05 mm for the NFC tag. Keep the noses and the recess clear   |
| previous, play_pause, next | PETG, flanges down                                             | See the two-colour instructions below                                                                                |
| six plates, three stops    | Solid PETG, flat backs down                                    | Square cutouts 14.1 mm. Verify all switch clips engage                                                               |
| esp_clamp, jack_bridge     | PETG, strap flat and fork upside down                          | Bridge the 2.6 mm channels. Keep the crush ribs crisp                                                                |

For repeated servicing, the plate DXFs also allow accurately cut 1.6 mm insulating
sheet. Measure actual thickness. A variation here changes switch preload.

The printed stop goes above each plate and covers the perimeter of each switch
flange. Keep each plate paired with its stop. The centre pair is wider.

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

Print the remaining parts in `02_Teile/`, including six switch plates, three seating buttons and three key stops. For 3 mm PN532 holes, substitute the tray in `03_Alternativen/`.
The STEP and DXF files under `04_CAD/` are for reference. Open `cassette.3mf`
as a project so that its [pause](#cassette-and-artwork) loads.

### Play/Pause light trial

The standard player has no status light. The **`concept-b-led`** download
is an optional optical and fit test for adults. The same four files are
in `03_Alternativen/Lichtprobe/` in `concept-b-indx` and `Lichtprobe/` in
`concept-b`. Keep these parts off the standard build list.

![Play/Pause strip, wire slot and exit toward the ESP32](images/concept-b/play-light.svg)

The [moving strip trial](adr/0029-sundae-strip-route.md) keeps two WS2812B pixels inside the black liner, facing the white symbol.
The standard lid, four switches and plate stay unchanged.

1. Print `01-Lichttaste.3mf` flange down with Lipstick Red on tool 3, Signal White on 4 and Jet Black on 6.
   Use a wipe tower and inspect the black rail bridges and the first white bridge at Z = 10.4 mm with 0.2 mm layers.
   Reject sagging bridges or a separating diffuser.
2. Print `02-LED-Passprobe.3mf` in solid Ocean Blue PETG on tool 2 with the channel against the bed.
   Check the slot and channel for strings and sharp edges.
3. Compare the insulated strip and joints with the 14 × 12 × 5 mm envelope in `Lichtprobe.step`.
   Use two adjacent pixels from a 144 LED/m strip with cut marks between pixels.
   With power disconnected, attach three flexible leads (up to 1.2 mm outside diameter each) to +5 V, GND and DIN at the right end.
   Insulate the joints and tuck the strip onto the two rails from underneath, emitters up.
   Check the nominal 2 mm gap to the diffuser and daylight contrast.
4. Feed the free ends through the rounded slot before fitting a connector.
   Lay them side by side in the 4.5 mm wide, 2.8 mm high underside channel.
   Leave a loose bend under the strip for the full 3 mm stroke.
   Turn down between Play and Next, pass in front of the Next connector and enter the left ESP32 solder channel from the USB end.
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

The cassette is one printed body plus its separate shoe — no frame, no glue
([ADR 0027](adr/0027-sundae-cassette-top-load.md)). The body prints
bottom-down, so the Ø27 × 1 mm pocket for a Ø25 mm NFC sticker sits in the
floor 2 mm above the bed, with the shoe's tenon pocket beside it. The reader
sits 0.2 mm higher to keep the far face of the tag 5.6 mm above the PCB. Use
the matching tray and well floor.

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
   print **pauses after 2.05 mm**, once the 2 mm floor skin is complete.
   Park the nozzle clear and stick the tag flat into the pocket in the
   floor, then resume; the following layers close the tag in. Inspect the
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

The 68 × 11 mm shoe prints separately and presses into a 2 mm pocket in the
body's bottom; its 3.2 mm protrusion keys the cassette into the player's
trench. Two keys in the surround enter reliefs beside the shoe. The 2.4 mm
bevel guides the cassette at the corners and ends. It narrows to 1 mm over
each spring to preserve the flexible wall. Four short side guides narrow the
clearance from 0.8 mm to 0.4 mm per side. Each has a 2 mm high, 45° ramp with
0.6 mm rounds. These are part of the replaceable surround. Backwards, the
shoe hits the floor. Picture down, the deck hits the two keys in either
direction. Both mistakes leave the cassette visibly high. Lift it out without
forcing it.

### Cassette seating interlock

![Well floor lifted above the three captive plungers, CHERRY switches and plates](images/concept-b/interlock.jpg)

Two yellow buttons beside the reader sense the back of the cassette.
The shoe presses a third button in the front recess when the cassette faces the right way.
All three contacts must stay closed before the controller accepts the tag.
See [the seat geometry and its limits](adr/0030-sundae-cassette-seat.md).

1. Print the matching tray, well floor and all six `seat_*` pieces.
   Each button prints flange down.
   Keep the longer `seat_shoe_button` with the front plate.
2. Clip one MX Black into each single-hole plate.
   With power disconnected, wire the normally open switches in series from GPIO33 through left, shoe and right to GND.
   Use the electrical pins and insulate the joints.
   Seat each plate between its tray rails and run the leads through the open ends, away from the antenna.
3. Before fitting the floor in step 6 below, put the three flanges on the switch stems and lower the floor over the narrow ends.
   Check that the floor traps each plate, all three buttons return freely and the shoe button stays below the main well surface.
   Account for all three small plungers whenever the floor is lifted.
   Keep loose parts away from children.

### Electronics and assembly

![Play/Pause cap, two screws, stop, four switches and mounting plate separated vertically](images/concept-b/switches.jpg)

The four square openings in each transport key plate are the switch mounts. Use the three-pin
[CHERRY MX2A-11NN with frame clips](https://www.cherry.de/fileadmin/media/Industrial/Switch/MX_BLACK/Data_sheet_MX2A_Black.pdf).
The switch housings pass through the plate. A bar across a hole would block one.
No Omron switch, glue or hot-swap socket is needed. The two electrical pins are
wired directly and the whole bank unplugs for service.

1. Fit the threaded inserts flush before fitting electronics. Eight go in the
   cover, six in the key plinths, two in the controller posts and two at the jack.
   Check the tip of each screw clears the blind end. Dry assemble first.
2. Press each switch down from the top until both clips engage under the plate
   and its flange seats flat. Reject loose or partly latched switches. Dry fit
   the stop above the flanges. Wire the two contact pins of each group
   in parallel, one side to ground, the other to its GPIO. Insulate the joints.
   Route the two branches through the open rear notches of each plinth.
   Join them to a short two-wire lead with one JST RCY pair per key. Mark
   the harnesses by key. Keep the leads clear of the stops and stems. Seat each
   plate, place its stop over the switches and secure the stack with two screws.
   Thread a 2.5 mm cable tie under the bridge behind each key. Plug in the pair,
   lay it across the bridge and secure the housings with the tie. Leave slack
   on both ends. Trim flush and check that no cut edge can rub a lead.
3. With power disconnected, fit the PJ-005A from inside, without the supplied
   external nut or washer. Slide the thread into the bore. The shoulder sits
   against the wall. Seat the bridge over its body behind the shoulder and
   screw down both ends. Press the bridge fully down first. Its crush ribs
   take up the 0.3 mm collar gap and stop the jack turning, without a shim
   or glue. Keep the fork off the solder
   tabs. Check the plug seats fully. The design allows 10.1 mm of insertion
   and the threaded nose projects 0.5 mm.
4. Solder the controller leads from below and route the wires along the two
   channels towards the USB end. Seat the PCB antenna towards the rear and
   USB towards the keys. Centre the two 2.6 mm wide, 0.8 mm deep grooves in the
   clamp over the solder rows, 25.4 mm apart. The narrow lands just inside the
   rows must sit flat on bare PCB. Check for solder contact, rocking or board
   flex before tightening the two 10 mm screws. Use USB only on the bench.
5. Select I²C on the [PN532](https://www.elechouse.com/elechouse/images/product/PN532_module_V3/PN532_%20Manual_V3.pdf)
   with switch 1 ON, 2 OFF. Solder short leads on the component side. Set
   the board straight down over the short locating pins on the two braced
   pedestals, with components down and I²C pads
   towards the controller. Leave the underside of the antenna free of loose
   loops. Dress the bundle down towards the base and across to the right.
   Secure insulated wires along the floor, away from moving caps and screw posts.
   Keep the jack leads slack and strain-relieved. Check for trapped wires.
6. Fit the four L-shaped tabs under the well floor around the inner ends
   of the tray supports, recess towards the keys. Check that the floor sits
   flat and cannot slide out of alignment. Allow 0.3 mm clearance per side.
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
6. For a switch failure, free only that connector's tie, unplug by the housings
   and remove the two module screws. Lift the stop and wired plate through the
   open wire exits. Swap the module, secure its plug with a fresh tie and check
   the key assignment. Reassemble and repeat the retention and input checks.

### Connections

| From                              | To                                                                          |
| --------------------------------- | --------------------------------------------------------------------------- |
| Jack terminal 1, centre           | DevKitC 5V                                                                  |
| Jack terminal 2, sleeve           | DevKitC GND. Insulate unused switched terminal 3 separately                 |
| PN532 VCC, GND                    | DevKitC 3V3, GND                                                            |
| PN532 SDA, SCL                    | GPIO21, GPIO22                                                              |
| Previous, Play/Pause, Next groups | GPIO25, GPIO26, GPIO27 respectively, closing to GND                         |
| Cassette seated                   | GPIO33 with internal pull-up, three normally open contacts in series to GND |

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
Opening any contact clears the UID immediately.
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

- Test with the actual contacts and detents before child use.
  Verify an empty UID and no key events while hovering, reversed, upside down, missing the shoe or lifting any one contact by 1 mm.
  Check each single open wire with the other switches closed.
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
  switch module or key independently. Retire a damaged cassette.
- Stick a strip to the underside of a 16 mm PETG test bridge, as in the tray's
  recesses, and pull it after a day. Leave the finished
  player on the intended table overnight and check the finish for marks. Try to
  lift each strip without tools. Reject any screw access, a lifting edge or a torn strip. Confirm every key harness
  stays restrained after servicing and that the other two keys still work.
- Test drops, twisting, compression, cord pulls, socket rotation, sliding and
  tipping on the intended surface. Check all seams, screw covers, printed
  details, label, film, nose clamp, tag containment and wiring after abuse. Check for pinching
  and [small parts after breakage](https://www.cpsc.gov/FAQ/Small-Parts-and-Choking-Hazard-Labeling-FAQs).
  Keep the [cord out of the child's reach](https://www.cpsc.gov/Safety-Education/Safety-Alerts).
  Keep untested and damaged units away from children.
