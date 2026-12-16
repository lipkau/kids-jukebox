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

The build writes the assembled STEP, individual STEPs, print-oriented STLs, cutting
outlines and display meshes to `out/sundae2/`. The default assembly uses the 5 mm
reader holes. The alternate tray for 3 mm holes goes in `variants/` so it cannot be
printed by accident with the other tray. The [build guide](docs/concept-b-sundae.md)
explains how to choose the tray and set the slicer pause.

### Views and 3D preview

From `cad/` after the export, run

```sh
uv run --python 3.13 --script render_sundae.py
```

The script uses its own Python environment for Blender and CairoSVG. On a minimal
Debian installation it also needs `libsm6`, `libice6` and `libcairo2`. For a quicker
preview append `--width 640 --samples 3`. Inspect the loaded deck, the empty well and spring slots,
the open tray, the cassette underside and the label change. The script also writes `Sundae.glb`.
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
