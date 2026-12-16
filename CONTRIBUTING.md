# Contributing

## CAD

The model is Python code using [build123d](https://build123d.readthedocs.io/), in `cad/`. Every
dimension lives in `cad/jukebox/dims.py`; change a number there, not in the part code.

You need [uv](https://docs.astral.sh/uv/) and `libGL.so.1` (Debian: `libgl1`), which OpenCascade's
wheels load even though nothing is drawn with OpenGL. uv installs the right Python by itself.

```sh
cd cad
uv sync
uv run pytest -q                      # fit and child-safety checks, about 90 s
uv run python -m jukebox.build out    # 3MF, STL and STEP per part, PNG views, about 2 min
uv run ruff check . && uv run ruff format --check .
```

`out/` gets one bed-oriented multipart 3MF per print, one STL and one STEP per printed part and per colour printed into a part
(`<part>-<colour>.stl`), `assembly.step` with the bought parts in place, and rendered views:
`loaded.png`, `front.png`, `back.png`, `cassette.png`, `cassette_pause.png`, `section.png`,
`keys.png`, `exploded.png` and `inside.png`. CI builds the same files for every pull request and
attaches them to the run as the `cad` artifact.

The concept doc shows some of these views from `docs/images/concept-a/`. When a change alters how
the player looks, copy the new PNGs there in the same commit.

When a change makes a requirement from the design brief checkable, add a test for it in
`cad/tests/test_fit.py`.

## Docs

Run `npm ci` once, then `npm run lint` before committing.
