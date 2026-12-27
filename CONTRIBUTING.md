# Contributing

Run `npm ci` once and `npm run lint` before committing. Use `npm run format` for Markdown.

## CAD

Concept B is in `cad/sundae/`. Dimensions in `dims.py` are in millimetres. Use
[uv](https://docs.astral.sh/uv/) and install the OpenCascade runtime library
(`libgl1` on Debian). From the repository root run

```sh
cd cad
uv sync --locked
uv run ruff check .
uv run ruff format --check .
uv run pytest -q
uv run python -m sundae.build
```

The build writes the assembly and part STEPs, print-oriented STLs, 3MF files,
cutting outlines and display meshes to `out/sundae2/`. The `3mf/` folder is
the standalone `concept-b-3mf` CI artifact. Single-colour files reuse their
STL triangulation. Each key has a fused STL and a 3MF with two closed volumes
in the same coordinates. Standard base materials hold the design colours.
PrusaSlicer reads its part names and filament numbers from triangle ranges
in `Metadata/Slic3r_PE_model.config`. Keep the interface flush and the symbol
on the cap when changing the shape. The default assembly uses 5 mm reader holes. The
alternative tray is in `variants/` in the general downloads. The [print notes](cad/sundae/printing.md)
cover material choice, tray selection and the two stored print pauses.

### Play/Pause light trial

`sundae.build` also writes the separate `concept-b-led` artifact to
`out/sundae2/Lichtprobe/`. Its STEP assembly contains the switch module
and clearance envelopes for the moving strip and leads up to the ESP32 entry.
The two 3MF files
use INDX tools 3, 4 and 6 for the key and 2 for the stop. In PrusaSlicer
check that the Symbol volume starts at 10.4 mm with 0.2 mm layers
and that the black Liner separates it from the red cap. Inspect the bridge below the diffuser
and the sloping roof of the lead channel. See the [bench procedure](docs/concept-b-sundae.md#playpause-light-trial).

### INDX print package

After `sundae.build`, run this from `cad/` to reproduce the `concept-b-indx` artifact.

```sh
uv run python -m sundae.indx "$(git rev-parse HEAD)"
```

The exporter places the individual key meshes on three layouts in `out/indx/`.
It also assigns a Prusament swatch and PrusaSlicer tool to each individual file,
including the alternative tray and keys. Each printed part has one row in
`PRINTS` in `cad/sundae/parts.py` for its colour, tools and bed orientation.
Change the material plan there, and the spools in `FILAMENTS` in
`cad/sundae/indx.py`.
The exporter copies the complete light trial to `03_Alternativen/Lichtprobe/`.
The revision pins the assembly link in the German instructions. CI uses the PR
head or push SHA. Keep this folder separate from `out/sundae2/` so that the
generic downloads retain their original file structure.

Check the two recommended jobs and the combined alternative in PrusaSlicer.
Each key should expand into a cap and a symbol. Verify the [tool assignments](docs/concept-b-sundae.md#four-colour-keys-on-indx)
and that the last three 0.2 mm layers of each key print on its cap.
Check the single-material jobs against the [complete tool list](docs/concept-b-sundae.md#five-tool-setup-for-the-complete-player).
Only the surround and card wiper should select tool 5. Leave the printer profile
to the person slicing the parts. `cassette` and `frame` keep the pause stored by `printing.pauses`.

### Views and 3D preview

From `cad/` after the export, run

```sh
uv run --python 3.13 --script render_sundae.py
```

The script uses its own Python environment for Blender and CairoSVG. On a minimal
Debian installation it also needs `libsm6`, `libice6` and `libcairo2`. For a quicker
preview append `--width 640 --samples 3`. Inspect the loaded deck, the empty well and spring slots,
the open tray, the exploded cassette interlock, the cassette underside, the label change, the exploded switch assembly and the tray underside with its grip strips.
The script also writes `Sundae.glb`.
Keep the small illustrations in `docs/images/concept-b/` in sync when a visible part changes.
CI attaches the models, renders and label sheets to each run as the `concept-b` artifact.

## ESPHome

Run `g++ -std=c++17 -Wall -Wextra -Werror tests/cassette_gate.cpp -o /tmp/cassette-gate && /tmp/cassette-gate` to test seating and UID transitions without hardware.

Use ESPHome 2026.12 or newer.
Copy [sundae.yaml](sundae.yaml) and [cassette_gate.h](cassette_gate.h) together into your ESPHome configuration directory.
Set `wifi_ssid`, `wifi_password` and `sundae_api_key` in the local `secrets.yaml`.
Generate a unique API key with `openssl rand -base64 32`.
OTA encryption inherits that key.

```sh
esphome config sundae.yaml
esphome compile --only-generate sundae.yaml
```

The second command generates sources. Flash the controller over USB on the bench
with the barrel supply disconnected. Keep credentials and build outputs local.
