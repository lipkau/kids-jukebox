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
cassette independently of the picture. See the decisions on [media](adr/0014-sundae-cassette.md), [the cassette joint](adr/0023-sundae-cassette-joint.md),
[power](adr/0015-sundae-power.md), [key travel](adr/0016-sundae-keys.md), [servicing](adr/0017-sundae-service.md),
[two-colour printing](adr/0018-sundae-key-colours.md), [sourcing every part](adr/0025-sundae-sourced-parts.md) and [grip strips](adr/0026-sundae-grip-strips.md).

## Hardware

![Open tray with the reader, controller, power inlet and three stages of key assembly](images/concept-b/inside.jpg)

The red PN532 board sits under the well. The ESP32 sits on the right.
From left to right the keys show the exposed switches, the travel stop and the cap.
The three narrow red blocks just behind the keys show clearance for the inline connectors.

Every part below is either printed or listed with a shop. The links were checked
in December 2026. Check the delivered boards against their drawings before printing.

| Quantity            | Part                                                                                                                                                           | Where                                                                                                                                                                                                    | Fit                                                                                                                  |
| ------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| 1                   | [Espressif ESP32-DevKitC V4](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html), WROOM-32E                        | [Reichelt](https://www.reichelt.de/de/de/shop/produkt/entwicklungsboard_esp32-wroom-32e-341303)                                                                                                          | [27.94 × 48.26 mm board](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf). Remove any headers |
| 1                   | PN532 NFC module V3, the common red board ([Elechouse drawing](https://www.elechouse.com/elechouse/images/product/PN532_module_V3/PN532_shematic_drowing.pdf)) | [HESTORE](https://www.hestore.eu/de/prod_10047990.html), ships from Hungary. Otherwise any in-stock seller on [Geizhals](https://geizhals.de/rfid-nfc-modul-pn532-verschiedene-hersteller-a1520286.html) | 42.7 × 40.4 mm, mounting centres 27.8 × 25.2 mm. Measure the holes and pick the tray to match                        |
| 12                  | [CHERRY MX2A Black MX2A-11NN](https://www.cherry.de/en-us/product/mx2a-black), plate mount                                                                     | [Reichelt](https://www.reichelt.de/de/de/shop/produkt/cherry_mx_black_-_tastenmodul_-_schnappbefestigung-361526)                                                                                         | Four per key, [full-height MX geometry](https://media.digikey.com/PDF/Data%20Sheets/Cherry%20PDFs/MX%20Series.pdf)   |
| 2 packs             | JST RCY two-pole leads, two pairs per pack ([JST drawing](https://www.jst-mfg.com/product/pdf/eng/eRCY.pdf))                                                   | [Androegg](https://www.androegg.de/shop/jst-300mm-anschlusskabel-2-polig-jst-300mm-bec-2-pin-male-female/)                                                                                               | One pair per key, one spare. Each mated pair must fit 24 × 7 × 5 mm                                                  |
| 1                   | [Same Sky PJ-005A](https://www.sameskydevices.com/product/resource/pj-005a.pdf) power jack                                                                     | [TME](https://www.tme.eu/en/details/pj005a/dc-power-connectors/same-sky-r/pj-005a/) or [DigiKey](https://www.digikey.de/de/products/detail/same-sky-formerly-cui-devices/PJ-005A/165838)                 | 5/16-32 bush, 10.8 mm shoulder, 2 mm centre pin                                                                      |
| 1                   | [Mean Well GST18E05-P1J](https://www.meanwell.com/Upload/PDF/GST18E/GST18E-SPEC.PDF), EU plug                                                                  | [Reichelt](https://www.reichelt.de/de/de/shop/produkt/steckernetzteil_15_w_5_v_3_a-171086)                                                                                                               | Regulated 5 V, centre positive, 5.5 × 2.1 mm barrel                                                                  |
| 1 pack of 100       | CNC Kitchen M3 × 5.7 heat-set inserts                                                                                                                          | [3DJake](https://www.3djake.de/cnc-kitchen/gewindeeinsatz-m3-standard)                                                                                                                                   | 18 per player, 4 mm bores. Calibrate on scrap first                                                                  |
| 3 packs of 25       | CNC Kitchen M3 low-head screws, ISO 14580, A2, Torx T10: **M3 × 30**, **M3 × 16**, **M3 × 10**                                                                 | [3DJake](https://www.3djake.de/cnc-kitchen/m3-zylinderschrauben-niedriger-kopf-iso-14580-edelstahl-a2-70)                                                                                                | 8 × 30 mm shell, 6 × 16 mm switch modules, 2 × 16 mm jack, 2 × 10 mm controller. Heads Ø5.5 × 2.4 mm                 |
| 2 × 10 m            | Stranded wire 0.14 mm², two colours                                                                                                                            | [BerryBase](https://www.berrybase.de/kupferlitze-isoliert-1x0-14mm-10m/farbe-gelb) (pick each colour on the page)                                                                                        | Switch banks, reader, controller and jack                                                                            |
| 1 set               | Heat-shrink set, 100 pieces, 1.5–13 mm                                                                                                                         | [BerryBase](https://www.berrybase.de/schrumpfschlauch-set-100-teilig-schwarz)                                                                                                                            | Insulate every joint                                                                                                 |
| 1 pack of 100       | Cable ties 100 × 2.5 mm                                                                                                                                        | [BerryBase](https://www.berrybase.de/kabelbinder-100-x-2-5mm-transparent-100-stueck)                                                                                                                     | One per switch connector, more to dress the wiring                                                                   |
| 1 roll              | Lead-free solder, 0.5 mm, 100 g                                                                                                                                | [BerryBase](https://www.berrybase.de/en/mcpower-solder-lead-free-oe0.5mm-100g-roll)                                                                                                                      | Every joint on the switch banks, reader, controller and jack                                                         |
| 1 bottle            | Isopropyl alcohol, 1 l                                                                                                                                         | [BerryBase](https://www.berrybase.de/en/teslanol-ip-isopropanol-1000ml)                                                                                                                                  | Degrease the strip recesses before the grip strips go in                                                             |
| 1                   | Micro-USB data cable, 1 m                                                                                                                                      | [BerryBase](https://www.berrybase.de/en/official-raspberry-pi-micro-usb-cable-black-1.0m)                                                                                                                | Flash the ESP32. A charge-only cable will not connect                                                                |
| 1 sheet             | SBR solid rubber, 2 mm, about 65 Shore A, self-adhesive one side, 200 × 300 mm                                                                                 | [fugendichtband24](https://www.fugendichtband24.de/SBR-Vollgummimatte-2mm-Staerke-0-5m-x-0-5m-einseitig-selbstklebend-ca-65-Shore.htm), the 200 × 300 mm variant on the page                             | Four grip strips per player over the shell screws. One sheet makes about eight sets                                  |
| Per cassette        | Ø25 mm NTAG213 NFC sticker, up to 0.4 mm thick                                                                                                                 | [nfc.supply](https://nfc.supply/de/p/2)                                                                                                                                                                  | Non-metallic, in a closed Ø27 × 1 mm pocket                                                                          |
| Per cassette        | Clear polycarbonate pane, 94 × 42 × 1.5 mm                                                                                                                     | [acrylstore24](https://acrylstore24.de/shop/kunststoffplatten/folie-polycarbonat-platten/), 1.5 mm, cut to size                                                                                          | Enter 9.4 × 4.2 cm, or 4.2 × 100 cm strips and cut ten panes from each. Use 1.4–1.5 mm                               |
| 1 per ~25 cassettes | UHU plus endfest, two-part epoxy, 90 min, 25 g syringe                                                                                                         | [toom](https://toom.de/p/2-k-epoxitkleber-endfest-90-min-25-g/8150324)                                                                                                                                   | About 0.5 ml per cassette joint                                                                                      |
| 1 pack              | White 120 g/m² A4 paper, laser and inkjet, 250 sheets                                                                                                          | [office-discount](https://www.office-discount.de/plano-kopierpapier-215673)                                                                                                                              | Five labels per sheet. 120–150 g/m² all fit                                                                          |

For 30 cassettes, order two epoxy syringes, 30 tags, 30 panes and two 1 kg
spools of Lipstick Red PETG. Each core and frame takes about 58 g.

Printed, so not on the list: the TPU `card_wiper` that holds each card and the
PETG `card_pusher` that pushes cards out. At 61 mm it is too long to be a small
part, but store it with the cassettes, out of the child's reach. The jack bridge holds
the jack with crush ribs, so the jack needs no shim or glue. Filament is in the
[five-tool table](#five-tool-setup-for-the-complete-player).

**Tools:** a soldering iron, a Torx T10 screwdriver, side cutters, a craft knife
and a steel rule. A standard conical tip sets the inserts. The
[CNC Kitchen insert tips](https://www.3djake.de/cnc-kitchen/einschmelzhilfen-ts100)
make it easier, but they fit only TS100, TS101 and Pinecil irons.

The model assumes 1.6 mm PCB stock and solder joints trimmed flush on the antenna
side. The ESP32 clamp requires a headerless board, and Reichelt's board comes with
pin headers, so desolder or cut them off before assembly.

### Prusament shopping list

For a trial of the **three keys only**, start with one 25 g sample of each
Prusament PETG colour (1.75 mm). For a second attempt, add another sample
each of Mango Yellow and Lipstick Red. The INDX slots below apply to the
four-colour layouts. Individual keys in the general download use slots 1 and 2.

| INDX slot | Colour       | Key part          | Estimated use | Order from Prusa                                                                                                                                                 |
| --------- | ------------ | ----------------- | ------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1         | Mango Yellow | Both skip caps    | 17.25 g       | [25 g](https://www.prusa3d.com/de/produkt/prusament-petg-mango-yellow-25g-sample/) · [1 kg](https://www.prusa3d.com/de/produkt/prusament-petg-mango-yellow-1kg/) |
| 2         | Ocean Blue   | Both skip symbols | 0.20 g        | [25 g](https://www.prusa3d.com/de/produkt/prusament-petg-ocean-blue-25g-sample/) · [1 kg](https://www.prusa3d.com/de/produkt/prusament-petg-ocean-blue-1kg/)     |
| 3         | Lipstick Red | Play/Pause cap    | 12.26 g       | [25 g](https://www.prusa3d.com/product/prusament-petg-lipstick-red-25g-sample/) · [1 kg](https://www.prusa3d.com/de/produkt/prusament-petg-lipstick-red-1kg/)    |
| 4         | Signal White | Play/Pause symbol | 0.14 g        | [25 g](https://www.prusa3d.com/de/produkt/prusament-petg-signal-white-25g-sample/) · [1 kg](https://www.prusa3d.com/de/produkt/prusament-petg-signal-white-1kg/) |

These estimates use the two recommended jobs sliced in PrusaSlicer 2.9.2
with 0.4 mm nozzles, 0.2 mm layers, four perimeters, five top and bottom
layers, 20% infill and [PETG density of 1.27 g/cm³](https://prusament.com/wp-content/uploads/2022/10/PETG_Prusament_TDS_2021_10_EN.pdf#page=2).
Check that short samples can feed through your printer. The two skip caps
use about 5.65 m of yellow, leaving roughly 2.5 m of a 25 g sample for the
feed path, priming and purging. Check the actual slice before ordering.

The selections approximate the design using [Prusa’s measured colours](https://help.prusa3d.com/article/hueforge-filament-transparency-values-and-hexcodes_762314).
Lipstick Red is darker than the design red and Signal White is cooler than
the cream. The marks are only 0.6 mm thick, so check the contrast on the cap.
If you have black PETG, try it in place of Ocean Blue for the skip symbols.
[Jet Black](https://www.prusa3d.com/de/produkt/prusament-petg-jet-black-25g-sample/) is more opaque.

### Five-tool setup for the complete player

Keep the four PETG colours loaded and use tool 5 for **Prusament TPU 95A Jet Black**.
The cassette surround shown in dark teal in the renders will print black.
The [eight-tool INDX](https://www.prusa3d.com/product/prusa-core-one-l-indx-8-tool/) can leave slots 6–8 free. Only the optional
[light trial](#playpause-light-trial) uses tool 6, for PETG Jet Black. Each 3MF in
`concept-b-indx` includes the suggested tool assignments and material swatches.
Select the printer and filament profiles yourself. Check the tool numbers in
Preview, including the tray variant. The general `concept-b-3mf` download keeps
its original single-part files and two-tool key assignments.

| Tool | Prusament · 1.75 mm                                                                           | Print once unless marked as an alternative                                          | Estimate |
| ---- | --------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- | -------- |
| 1    | [PETG Mango Yellow](https://www.prusa3d.com/de/produkt/prusament-petg-mango-yellow-1kg/)      | Previous and Next caps, all three `*_plate` switch plates                           | ~24.4 g  |
| 2    | [PETG Ocean Blue](https://www.prusa3d.com/de/produkt/prusament-petg-ocean-blue-1kg/)          | Skip symbols, **one** tray, `floor`, all three `*_stop` travel stops, `card_pusher` | ~319 g   |
| 3    | [PETG Lipstick Red](https://www.prusa3d.com/de/produkt/prusament-petg-lipstick-red-1kg/)      | Play/Pause cap, `cassette` and `frame`                                              | ~70 g    |
| 4    | [PETG Signal White](https://www.prusa3d.com/de/produkt/prusament-petg-signal-white-1kg/)      | Play/Pause symbol, `cover`, `esp_clamp` and `jack_bridge`                           | ~147 g   |
| 5    | [TPU 95A Jet Black](https://www.prusa3d.com/de/produkt/prusament-tpu-95a-jet-black-500g-nfc/) | `surround` and one `card_wiper` per cassette, separately from PETG                  | ~21 g    |

Each wildcard covers `previous`, `play_pause` and `next`. The two TPU parts
stay replaceable. Use the [Prusament TPU 95A guide](https://help.prusa3d.com/article/prusament-tpu-95a-material-guide_899653)
for the print surface and profile. The clear pane is cut from polycarbonate
and needs no tool slot.

The estimates include the keys, standard tray and one cassette for **one player**.
They use separate jobs for each non-key part, 100% infill for switch plates
and stops and 20% elsewhere. The other settings are listed above.
[TPU density is 1.25 g/cm³](https://storage.googleapis.com/prusa3d-content-prod-14e8-wordpress-prusament-prod/2025/05/80316f6d-tds-prusament_tpu_95a_en-1.pdf#page=2).
Allow extra for loading, purging, supports, brims and failed prints.
A single 25 g yellow sample leaves little margin for the three plates.
Use a second sample or print the hidden plates in another PETG colour.
Each additional cassette core and frame takes about 58 g of red PETG.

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
profiles. Open `cassette` and `frame` as projects to keep their [pauses](#cassette-and-artwork). Start with PETG,
a 0.4 mm nozzle, 0.2 mm layers including the first, four walls and five top
and bottom layers. Use a bed with room for 196 × 166 mm plus any skirt or brim.
Inspect bridge paths and first-layer expansion before starting. PrusaSlicer
flagged long bridges on `cover`, `cassette`, `esp_clamp` and `floor`. The ceilings
of the tray's four strip recesses also print as 16 mm bridges. The grille
grooves are blind. Keep supports out of the detent gaps, label channel and tag
pocket. Pilot the fit on one outer key module and one cassette first.

| Parts                      | Material and build face                                       | Check                                                                                                                |
| -------------------------- | ------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| tray, cover                | Ocean Blue PETG bottom down, Signal White PETG face down      | Jack bore, posts and 3.2 mm grille bridges. Four 1.2 mm strip recesses underneath, their 16 mm ceilings bridged flat |
| floor                      | Rigid dark PETG, tape side down                               | 12.6 mm bridge and four locating tabs underneath                                                                     |
| surround                   | 95A TPU, flange down                                          | Four guide ramps and clear 1.8 mm slots behind the bows                                                              |
| cassette, frame            | Lipstick Red PETG, label side down and face down respectively | Pauses at 10.0 and 3.6 mm. Keep groove and card ports clear                                                          |
| previous, play_pause, next | PETG, flanges down                                            | See the two-colour instructions below                                                                                |
| three plates, three stops  | Solid PETG, flat backs down                                   | Square cutouts 14.1 mm. Verify all switch clips engage                                                               |
| esp_clamp, jack_bridge     | PETG, strap flat and fork upside down                         | Bridge the 2.6 mm channels. Keep the crush ribs crisp                                                                |
| card_wiper                 | 95A TPU, base down                                            | One per cassette. The 0.5 mm lip prints as a single wall                                                             |
| card_pusher                | PETG, flat                                                    | The card blade is the first layer only. Keep it attached                                                             |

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

Print the remaining parts in `02_Teile/`, including all three switch plates
and stops. For 3 mm PN532 holes, substitute the tray in `03_Alternativen/`.
The STEP and DXF files under `04_CAD/` are for reference. Open `cassette.3mf`
and `frame.3mf` as projects so that their [pauses](#cassette-and-artwork) load.

### Play/Pause light trial

The standard player has no status light. The **`concept-b-led`** download
is an optional optical and fit test for adults. The same four files are
in `03_Alternativen/Lichtprobe/` in `concept-b-indx` and `Lichtprobe/` in
`concept-b`. Keep these parts off the standard build list.

![Play/Pause section with a stationary LED between the four switches and a moving diffuser](images/concept-b/play-light.svg)

A 10 mm round [WS2812B mini board](https://www.roboter-bausatz.de/p/10x-ws2812b-mini-board-led-rgb-smd-5050)
(pack of ten) sits in the travel stop between the four MX Black switches.
It uses the same NeoPixel protocol as the Adafruit 1612 the trial started with,
which is out of stock at Adafruit and BerryBase. Only the cap
and its co-printed diffuser move. A black liner inside the cap keeps the
light in the symbol, because the first print lit the red surface as well.
The existing switch plate, switches and cover stay unchanged. See
[the trial](adr/0021-sundae-play-light.md) and [the liner](adr/0024-sundae-play-liner.md).
The black liner uses a 25 g [PETG Jet Black](https://www.prusa3d.com/de/produkt/prusament-petg-jet-black-25g-sample/) sample.

1. Read `00-Liesmich.txt` for the German instructions. Print
   `01-Lichttaste.3mf` flange down with Lipstick Red on tool 3,
   Signal White on tool 4 and PETG Jet Black on tool 6. Keep the three
   volumes together and use a wipe tower. **All three colours share
   layers.** A single manual swap at 13.2 mm won't work here.
   Inspect the first white bridge at Z = 10.4 mm with 0.2 mm layers.
   PrusaSlicer flags a long bridge across the 16.8 mm opening.
2. Hold a small light under the centre at 5 mm from the bottom of the
   cap, then at 2 mm to mimic a full press. Check contrast with the
   light off, brightness in daylight, glare and light leaking through
   the red surface. If necessary try translucent PETG for the Symbol
   volume on tool 7. Reject a sagging bridge or separating diffuser.
3. Print `02-LED-Passprobe.3mf` in solid Ocean Blue PETG on tool 2
   with the large pocket against the bed. Compare `Lichtprobe.step`
   with the actual board, solder joints and insulated wires. The shop
   lists Ø10 mm and 3 mm in total. The model assumes a 1.4 mm PCB and
   a 1.6 mm 5050 emitter. The pocket is 10.6 mm square with
   a 7.2 mm light opening. The target clearance below the stop is 2 mm.
   Verify the full 3 mm travel and repeat corner presses on the bench.

**Keep this trial out of the player.** A secure board mount, insulation
and cable restraint still need design and testing. The proposed feedback
is a soft invitation to play and two gentle amber pulses after release
when a command fails. The ESPHome configuration has no LED output or
playback acknowledgement yet.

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

The Ø27 × 1 mm pocket for a Ø25 mm NFC sticker is at the centre of the core,
53 mm from either side and 33 mm from either end. A 2 mm skin covers the reader
side after printing. A centred Ø25 × 0.4 mm sticker has 1 mm of radial clearance
and 0.6 mm above it during printing. The reader sits 0.2 mm higher to keep the
far face of the tag 5.6 mm above the PCB. Use the matching tray and well floor.

![Label sliding out of the side of the cassette](images/concept-b/label.jpg)

Use the [A4 sheet](labels/Sundae-labels.pdf) or edit the [single label](../cad/sundae/label.svg).
Check the 50 mm scale line on the sheet before trimming.

`cassette.3mf` and `frame.3mf` each store one pause. Open each file with
**File › Open project** or choose **Open as project** when you drop it onto
PrusaSlicer. Importing, or loading the geometry only, discards the pause. Neither file carries
a printer, print or filament profile, so your selected profiles stay active.
Check that the pause appears on the layer slider in Preview. To print a core and a frame
together, open one as a project, add the other and set its pause on the slider. A pause
stops the whole bed, but the 6.4 mm frame is finished before the core's pause.

1. **Core.** Print `cassette` with the card side on the bed. A long-bridge
   warning in PrusaSlicer can prompt you to enable supports. Leave the sealed
   pocket empty. Check the bridge on a test core first. The print **pauses after
   10.0 mm**, before the bridge at 10.2 mm. Park the nozzle clear and stick the
   tag flat to the pocket floor, fully below the rim. Resume. Inspect the 27 mm
   bridge and check the tag after cooling. Section a sacrificial print to
   inspect roof fusion.
2. **Frame.** Measure the pane. The pocket takes 1.4–1.5 mm. Print `frame`
   face down. The print **pauses after 3.6 mm**. Peel both protective films,
   wipe the pane and lay it flat in the pocket on the lip, below the rim.
   Resume. The next two layers print a 1 mm ledge over both long edges and trap
   the pane. No adhesive touches it. Check that the nozzle clears the pane on
   the first layer after the pause.
3. **Wiper.** Press the printed TPU `card_wiper` base first into the narrow
   groove beside the right opening on the back of the frame. Its lip leans away
   from the opening. It needs no glue: the core traps it once joined.
4. **Join.** Dry fit first. The tongue under the frame drops into the groove
   round the core and sets its position. Clear any stringing from the groove
   if the frame rocks or sits high. Fill the groove about one third with slow
   two-part epoxy, keeping it out of both card openings and the wiper. The tongue
   fills most of the groove and pushes the epoxy up its walls. Press the frame home,
   wipe off any excess and allow a full cure. Avoid cyanoacrylate. It is brittle
   under impact and its vapour fogs the pane.
5. **Card.** Print the supplied rainbow label on 120–150 g/m² white card at
   actual size. Trim to 97 × 39 mm and round the corners to R2. Slide it through
   the **right** opening under the pane. It travels in one 0.4 mm space from
   the opening to the far end and slides under the wiper's lip. Push the
   trailing edge about 2 mm in with the blade of the `card_pusher`. Confirm
   it cannot slide out if shaken.
6. For a change, take the cassette away from the child. Feed the thin blade
   of the `card_pusher` about 10 mm into the narrow **left** port until the
   print protrudes on the right. Pull it out by that edge. Replace the print and reassign the same UID to the
   new playlist in Home Assistant. The artwork carries no data.

The 68 mm wide shoe adds 3.2 mm to the 16 mm body at the head end. Two keys
in the surround enter reliefs beside it. The 2.4 mm bevel guides the cassette
at the corners and ends. It narrows to 1 mm over each spring to preserve the
flexible wall. Four short side guides narrow the clearance from 0.8 mm to
0.4 mm per side. Each has a 2 mm high, 45° ramp with 0.6 mm rounds. These are
part of the replaceable surround. Backwards, the shoe
hits the floor. Picture down, the frame hits the two keys in either direction.
Both mistakes leave the cassette visibly high. Lift it out without forcing it.
This is a mechanical orientation cue. An NFC field can also read a hovering
or reversed tag. Have Home Assistant wait for Play before starting playback.

### Electronics and assembly

![Play/Pause cap, two screws, stop, four switches and mounting plate separated vertically](images/concept-b/switches.jpg)

The four square openings in each plate are the switch mounts. Use the three-pin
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

| From                              | To                                                          |
| --------------------------------- | ----------------------------------------------------------- |
| Jack terminal 1, centre           | DevKitC 5V                                                  |
| Jack terminal 2, sleeve           | DevKitC GND. Insulate unused switched terminal 3 separately |
| PN532 VCC, GND                    | DevKitC 3V3, GND                                            |
| PN532 SDA, SCL                    | GPIO21, GPIO22                                              |
| Previous, Play/Pause, Next groups | GPIO25, GPIO26, GPIO27 respectively, closing to GND         |

Verify polarity and 5 V before connecting the controller. Use only the designated
supply. Other voltages can share the plug shape. Unplug the adapter before USB
programming. Espressif specifies mutually exclusive power sources. Check the
3.3 V rail and regulator temperature with the reader polling and Wi-Fi active.
No mains voltage enters the case.

The [ESPHome configuration](../sundae.yaml) exposes a cassette UID and three binary sensors
via the native API. Use rising edges for transport commands. Brief tag losses
get 750 ms grace. A change of UID updates the state. Mapping the UID to a player
and playlist belongs in Home Assistant. The automation for playback, resume,
volume limits and unknown tags is outside this prototype. See the
[controller setup](../CONTRIBUTING.md#esphome).

## Force and wear

The skip keys are 36 × 34 mm and Play is 48 × 34 mm. Each gap between
the exposed key faces is 16 mm. The captive flanges extend under the cover.
Four [MX Black switches](https://www.cherry.de/en-us/product/mx2a-black) share a cap.
Each nominally closes at 2 mm and 0.60 N. The flat cap rests on their stems
with 0.2 mm preload. It can rock slightly. One contact closes the circuit.
The controller waits for 15 ms closed and 80 ms continuously open to avoid
retriggering as a finger rolls across the key.

| Press                         | Estimated finger force at first contact | Estimated finger movement |
| ----------------------------- | --------------------------------------- | ------------------------- |
| Dead centre                   | 2.4 N                                   | 1.8 mm                    |
| 4 mm inside a straight edge   | 1.3–1.4 N                               | 1.9–2.0 mm                |
| 4 mm inside a diagonal corner | About 1.2 N                             | 1.8–1.9 mm                |

These are design estimates. The edge model pivots a rigid key on the opposite
flange and balances moments. It assumes each spring rises linearly from 0.30 N
to 0.60 N at 2 mm. It omits cap weight, friction, flex, tolerances and contact
bounce. The centre stop acts at 3 mm and the outer rim at 3.2 mm. Under the
nominal tilt model the nearest stem can reach at least 2.64 mm before a stop
in any direction. The small extra margin is sensitive to print accuracy.
A switch life rating does not establish a life for this assembly.

### Guides and spring slots

![Four tapered guides highlighted in gold with sections of the cassette entering and seating](images/concept-b/guides.png)

The gold highlights locate the guides in the drawings. The entire surround prints
as a single part in one material.

![Empty well from above with two narrow slots just inside the left and right rims](images/concept-b/springs.jpg)

Look along the two short sides of the dark surround, just forward of centre.
Each vertical slit in this view is 26 mm long and 1.8 mm wide. The slit goes
through all 8.8 mm of TPU and ends against the rigid 2 mm floor. There is no
straight opening to the electronics. The joint between the parts is unsealed.

![Right spring in section with the cassette seated and the air gap highlighted in yellow](images/concept-b/spring-section.svg)

The yellow area in this section is empty space. The 2 mm strip between it and
the cassette is the spring. It is attached
at both ends. The cassette pushes its rounded cam out into the slot, then the
spring returns as the cam enters the side recess. The cam projects 1.25 mm
across a 0.8 mm gap. That leaves 0.45 mm of nominal movement per side on a
centred pass. The ramps are about 28° from vertical and the cassette lips have
a 0.6 mm radius. With a level cassette starting 0.8 mm to one side, the
guides should bring it to within 0.4 mm of centre before peak cam contact.
That limits the calculated stroke on the loaded side to 0.85 mm, down from
1.25 mm without the guides. This estimate assumes free sliding. Friction,
twist, flex and print tolerances can change the result. Inspect the cassette
and guides for scuffs or binding on both insertion and removal.

Check for trapped fibres, crumbs, liquid and edges that can be picked up or
torn. Inspect the moving gaps during insertion and removal. Reject any trapping,
damage, sticking or loss of the tactile seat. Remove the surround for cleaning
and dry completely before reassembly. Bridging a slot with TPU would tie the
moving strip to the rim and change its stiffness. Retest force and fatigue
after any change to the material or spring geometry.

## Prototype acceptance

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
  and correct UID after repeated swaps. Reject a loose label or a lifting pane.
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
  tipping on the intended surface. Check all seams, screw covers, wiper, printed
  details, label, pane, frame joint, tag containment and wiring after abuse. Check for pinching
  and [small parts after breakage](https://www.cpsc.gov/FAQ/Small-Parts-and-Choking-Hazard-Labeling-FAQs).
  Keep the [cord out of the child's reach](https://www.cpsc.gov/Safety-Education/Safety-Alerts).
  Keep untested and damaged units away from children.
