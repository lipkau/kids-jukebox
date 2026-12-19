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
alternative tray is in `variants/` in each bundle. The [print notes](cad/sundae/printing.md)
cover material choice, tray selection and the manual NFC pause.

### Views and 3D preview

From `cad/` after the export, run

```sh
uv run --python 3.13 --script render_sundae.py
```

The script uses its own Python environment for Blender and CairoSVG. On a minimal
Debian installation it also needs `libsm6`, `libice6` and `libcairo2`. For a quicker
preview append `--width 640 --samples 3`. Inspect the loaded deck, the empty well and spring slots,
the open tray, the cassette underside, the label change, the exploded switch assembly and the two sole mating faces.
The script also writes `Sundae.glb`.
Keep the small illustrations in `docs/images/concept-b/` in sync when a visible part changes.
CI attaches the models, renders and label sheets to each run as the `concept-b` artifact.

## ESPHome

Use ESPHome 2026.12 or newer. Copy [sundae.yaml](sundae.yaml) into your ESPHome
configuration directory. Set `wifi_ssid`, `wifi_password` and `sundae_api_key` in
the local `secrets.yaml`. Generate a unique API key with `openssl rand -base64 32`.
OTA encryption inherits that key.

```sh
esphome config sundae.yaml
esphome compile --only-generate sundae.yaml
```

The second command generates sources. Flash the controller over USB on the bench
with the barrel supply disconnected. Keep credentials and build outputs local.
