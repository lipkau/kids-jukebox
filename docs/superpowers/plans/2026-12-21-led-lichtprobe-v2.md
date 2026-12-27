# Lichtprobe v2 — Moving LED beneath Play/Pause: Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Replace the owner's fixed-LED light trial (ADR 0021) with a moving 2-pixel LED mounted ~2 mm under the Play/Pause diffuser, a black PETG cavity liner (INDX tool 6), and a wire path protected by an inlet→slot→channel route, so the symbol is visible in daylight.

**Architecture:** `cad/sundae/led.py` grows a v2 build: the cap splits into three interlocking volumes (red Shell, black Liner lining the light well, white Diffuser), the stop loses its LED pocket and gains a 4.5 × 2.8 mm vertical wire slot feeding a widened bottom channel, and `printing.py`/`indx.py` generalise from two to N colour volumes/tools. All geometry stays in assembly coordinates; exports place parts on the bed as before.

**Tech Stack:** Python 3.14 via uv, build123d/OCP (OpenCascade), lib3mf, pytest. Repo gates: `uv run ruff check .`, `uv run ruff format --check .`, `uv run python -m pytest -q`, `uv run python -m sundae.build`, `uv run python -m sundae.indx <sha>`.

**Spec:** `docs/adr/0022-sundae-play-light-v2.md` (created by Task 1). Decisions fixed in the 2026-12-21 conversation: wire channel 4–5 mm wide (user: "4-5mm wide to accommodate +5v, GND and data"); generous tolerances for the LED strip ("no idea how well the manufacturer sticks to their proclaimed measurements"); silicone measurement wire accepted for flexing; 8-tool INDX justifies one more black PETG (tool 6); LED as close to the white diffuser as possible for daylight visibility; cut the strip half a pitch between LEDs; solder blobs on one side only; optional capacitor moved to the ESP32 side because it cannot fit in the key (2.5 mm under the cradle — see Review Focus).

## Global Constraints

- Work on branch `led-lichtprobe-v2` (create from `main` before Task 1). Never commit to `main`.
- Run tests as `uv run python -m pytest` — bare `uv run pytest` fails on this machine (the console launcher resolves the mapped Z: drive as `\\?\UNC\…` and the OCP DLL import breaks).
- Build commands run from `cad/`: `uv run python -m sundae.build` then `uv run python -m sundae.indx "$(git rev-parse HEAD)"`.
- Millimetres everywhere; `Deck` in `dims.py` is the single source of dimensions; LED-related numbers live as named fields, never as literals inside `led.py`.
- Every printed part must remain a single valid solid (`led.build` raises `ValueError` otherwise — keep that guard).
- The standard 2-volume key path (`export_3mf` → `export_key_3mf` with two layers) must not regress: `cad/tests/test_key_colours.py` is the guard and must stay green **unchanged**.
- Tool numbers are one-based PrusaSlicer extruders. New tool 6 = Prusament PETG Jet Black, swatch hex `#292B2B` (Prusa's published HueForge value).
- German instruction files are written `utf-8-sig`. Markdown changes must pass `npm run lint` (run `npm ci` once if `node_modules` is missing).
- CI artifact `concept-b-led` uploads `cad/out/sundae2/Lichtprobe/` — keep the directory and all file names (`00-Liesmich.txt`, `01-Lichttaste.3mf`, `02-LED-Passprobe.3mf`, `Lichtprobe.step`) unchanged.
- Commit after every task. Commit messages: imperative, scoped, e.g. `led: ...`.

## Review Focus

Things the conversation implies but no single task's happy path exercises — each line gets a test in the owning task:

1. **The real strip differs from nominal.** Manufacturer tolerance is unknown (user's explicit concern). → Task 4 pins a generous envelope (18 × 14 × 5 mm vs nominal 13.9 × 12 × ~3.6 mm with blobs); Task 8 mandates measuring the delivered part in the German sheet. Tests use the envelope, never nominal numbers.
2. **Wire crushed at full press.** The cap lip meets the stop top at 3 mm travel; anything outside the aligned inlet/slot voids gets pinched. → Task 4 tests the bundle envelope clear of shell, liner and stop at rest _and_ pressed; Task 3 tests the slot void is continuous and its mouth sits under the inlet.
3. **Service-loop space runs out.** 3 mm of travel slack must stow below the cradle (2.5 mm funnel region) or push the LED away from the diffuser. → Task 4 asserts the loop zone stays free; Task 8 adds the bench check "wire never touches the diffuser underside at full press".
4. **Liner/Shell split is not watertight or the liner detaches.** The three volumes must stay disjoint, connected, and tile the cap without swallowing the cradle ribs. → Task 2 tests disjointness, single-solid union, volume bounds and ±0.2 mm diffuser capture (port of the owner's test).
5. **N-volume generalisation regresses the standard keys.** → Task 5 keeps `test_key_colours.py` green untouched and adds a 3-volume read-back test.
6. **A dead pixel bricks the cap.** Retention is provisional (gravity + cradle + wires); a failed pixel means reprinting the cap. → ADR 0022 (Task 1) records this explicitly as accepted for the trial; no test, it is a documented decision.

---

### Task 1: Decision record + v2 dimensions

**Files:**

- Create: `docs/adr/0022-sundae-play-light-v2.md`
- Modify: `cad/sundae/dims.py` (replace the owner's `light_*` block, lines ~139–147)
- Test: `cad/tests/test_led.py` (new test functions; adapt the owner's pocket-dependent ones minimally so the suite stays importable)

**Interfaces:**

- Consumes: existing `Deck` fields `height=46`, `skin=4`, `key_proud=5`, `play_extra=1.6`, `key_bottom` (39.6), `diffuser_inset=1.2`, `diffuser_thickness=1.0`, `travel=3`, `plate_z` (29.6), `module_w(0)=46`.
- Produces (used by Tasks 2–4):
  - `Deck` fields: `light_gap: float = 2.0`, `light_section_l: float = 18.0`, `light_section_w: float = 14.0`, `light_section_h: float = 5.0`, `light_rib_x: float = 8.0`, `light_rib_w: float = 3.0`, `light_rib_h: float = 1.5`, `light_rib_span: float = 20.0`, `light_well_in: tuple = (22.0, 16.0)`, `light_well_out: tuple = (25.6, 16.8)`, `liner_t: float = 1.2`, `light_slot_x: float = 5.25`
  - `Deck` fields replacing the owner's: `wire_width: float = 4.5` (was 3.0), `wire_height: float = 2.8` (was 1.6)
  - `Deck` properties: `light_face_z` = `height + key_proud + play_extra` (52.6); `light_diffuser_z` = `light_face_z - diffuser_inset - diffuser_thickness` (50.4); `light_cradle_top_z` = `light_diffuser_z - light_gap - light_section_h` (43.4)
  - Removed fields: `light_pocket`, `light_depth`, `light_port`, `light_taper` (the v2 stop has no LED pocket)

**ADR 0022 content (write as its own document, superseding 0021):**

- Status: bench trial, replaces the fixed-LED trial of ADR 0021.
- Decision: one moving 2-pixel section cut from a 144 LED/m WS2812B strip (BTF-LIGHTING B01CDTEJR0), cut half a pitch (6.94 mm) between LEDs on both sides so the two complete pixels keep intact pads; mounted emitter-up on two cradle ribs ~2 mm under the white co-printed diffuser; black PETG liner (tool 6) lines the light well for daylight contrast; wires (3 × silicone-insulated, ~1.2 mm OD) soldered to the +X end pads run down through the well inlet into a vertical slot in the stop, feeding the 4.5 × 2.8 mm bottom channel to the plate; a JST disconnect at the plate keeps the cap removable.
- Why: daylight visibility demands proximity (0021's LED sits ~10 mm plus an air well below the symbol; v2: ~2 mm). Wire flexing is accepted because silicone measurement wire is rated for millions of cycles at 3 mm travel. Tool 6 exists because the CORE One L+ INDX has 8 tools and the design plan used 5.
- Alternatives considered: keep 0021's three (RGB MX2A switches, pixel on the moving cap without a protected route, separate cover indicator) and add — fixed LED with shortened well (2–3× brighter than 0021, zero routing risk; the fallback if the slot proves unbuildable); in-key capacitor rejected: the 2.5 mm zone under the cradle cannot hold one and a 470 µF cap at the ESP32 5 V side serves the same purpose for two pixels at ~40 mA.
- Consequences: a dead pixel means reprinting the cap (accepted for the trial); permanent board retention, insulation and strain relief still need design before anything goes near a child; standard keys and the `concept-b-3mf`/`concept-b-indx` packages are untouched; the ESPHome side (2 pixels, GRB, one GPIO) is a separate follow-up, not part of this trial kit.

- [ ] **Step 1: Create the branch**

Run: `git checkout -b led-lichtprobe-v2` (from `main`). Expected: branch created.

- [ ] **Step 2: Write ADR 0022**

Write `docs/adr/0022-sundae-play-light-v2.md` with the content above, in the house style of `docs/adr/0021-sundae-play-light.md` (Decision / Alternatives / Consequences, ~25–35 lines, link 0016/0018/0021).

- [ ] **Step 3: Write the failing test for the parameter contract**

Add to `cad/tests/test_led.py`:

```python
def test_light_v2_parameter_contract():
    d = SIZE
    assert d.wire_width >= 3 * 1.2 + 0.8          # three 1.2 mm wires + margin
    assert d.wire_height >= 2.5
    assert d.light_gap == pytest.approx(2.0)
    # Cradle top sits light_gap + section height below the diffuser underside.
    assert d.light_cradle_top_z == pytest.approx(d.light_diffuser_z - 7.0)
    # Slot mouth (wire_width wide, centred light_slot_x) lies inside the well inlet.
    inlet_w, _ = d.light_well_in
    assert d.light_slot_x + d.wire_width / 2 <= inlet_w / 2
    assert d.light_slot_x - d.wire_width / 2 >= -inlet_w / 2
```

- [ ] **Step 4: Run it to verify it fails**

Run: `uv run python -m pytest tests/test_led.py::test_light_v2_parameter_contract -v`
Expected: FAIL — `Deck` has no `light_gap`.

- [ ] **Step 5: Implement the dims changes**

In `cad/sundae/dims.py`: remove `light_pocket/light_depth/light_port/light_taper`; add the fields and the three properties listed above; change `wire_width` to 4.5 and `wire_height` to 2.8. Keep `diffuser_inset`/`diffuser_thickness` unchanged.

- [ ] **Step 6: Keep the suite importable, then commit**

`led.stop` reads the removed fields, so the owner's `test_led.py` tests that call it now fail — that is expected. Adapt minimally: mark the owner's `test_pixel_and_wiring_clear_the_four_switches`, `test_contact_pads_and_travel` and `test_diffuser_capture_and_light_path` with `@pytest.mark.skip(reason="rewritten for v2 in tasks 3-4")` (Tasks 3–4 replace them). Run `uv run python -m pytest -q` → all green (skips allowed). Run `npm run lint` (after `npm ci` once if needed) for the new ADR. Commit:

```bash
git add docs/adr/0022-sundae-play-light-v2.md cad/sundae/dims.py cad/tests/test_led.py
git commit -m "led: define Lichtprobe v2 parameters and ADR 0022"
```

---

### Task 2: Cap v2 — well, Shell/Liner split, cradle ribs (additive)

**Files:**

- Modify: `cad/sundae/led.py` (add `key_layers_v2`, `well`, `well_expanded`, `cradle_ribs`; leave `key_layers`, `stop`, `assembly`, `build` untouched until Tasks 3–4 and 7)
- Test: `cad/tests/test_led.py`

**Interfaces:**

- Consumes: Task 1 `Deck` fields/properties; `player.key_layers(d, 0)` → `(body, glyph)`; `player.pad`; the owner's flange/neck construction from `led.key_layers` (flange = `player.pad(0, d.key_y, light_diffuser_z, 30, 21, 3, d.diffuser_thickness)`; neck = glyph section at `light_face_z + 0.1` extruded down by `d.diffuser_inset + 0.1`).
- Produces (assembly coordinates, play key x=0):
  - `led.well(d) -> Part` — single ruled loft: inlet `RectangleRounded(*d.light_well_in, 2)` at `d.key_bottom - 0.2`, outlet `RectangleRounded(*d.light_well_out, 2)` at `d.light_diffuser_z`
  - `led.well_expanded(d) -> Part` — same loft, each cross-section grown by `d.liner_t` per side (w/d `+ 2*liner_t`, radius `+ liner_t`), z range extended by `liner_t` at both ends
  - `led.cradle_ribs(d) -> Part` — two pads `player.pad(±d.light_rib_x, d.key_y, d.light_cradle_top_z - d.light_rib_h, d.light_rib_w, d.light_rib_span, 0.5, d.light_rib_h)` (span 20 mm deliberately reaches past the cavity into the walls so they fuse)
  - `led.key_layers_v2(d) -> tuple[Part, Part, Part]` — `(shell, liner, diffuser)`:
    - `base = player.key_layers(d, 0)[0]` cut by `well`, flange and neck (the owner's Key solid)
    - `liner = (base ∩ well_expanded) ∪ cradle_ribs` (ribs live in the cavity, anchored through the liner ring into the walls)
    - `shell = base − well_expanded`
    - `diffuser = flange ∪ neck ∪ glyph` (owner's construction, unchanged)

- [ ] **Step 1: Write the failing tests**

```python
@pytest.fixture(scope="module")
def cap_v2():
    return led.key_layers_v2(SIZE)

def test_cap_v2_shell_and_liner_disjoint(cap_v2):
    shell, liner, _ = cap_v2
    assert overlap(shell, liner) < 1e-5

def test_cap_v2_union_connected_and_bounded(cap_v2):
    d = SIZE
    shell, liner, _ = cap_v2
    union = shell + liner
    assert union.is_valid and len(union.solids()) == 1
    key = led.key_layers(d, 0)[0]
    rib_max = 2 * d.light_rib_w * d.light_rib_h * d.light_rib_span
    # Ribs add material inside the cavity; nothing else may appear or vanish.
    assert key.volume < union.volume < key.volume + rib_max

def test_cap_v2_liner_lines_the_well(cap_v2):
    d = SIZE
    _, liner, _ = cap_v2
    assert len(liner.solids()) == 1
    bb = liner.bounding_box()
    assert bb.size.X == pytest.approx(d.light_well_out[0] + 2 * d.liner_t, abs=0.5)

def test_cap_v2_diffuser_still_captured(cap_v2):
    # Port of the owner's capture test: +/-0.2 mm shift still overlaps the shell.
    shell, _, diffuser = cap_v2
    for shift in (-0.2, 0.2):
        assert overlap(shell, Pos(0, 0, shift) * diffuser) > 1
```

- [ ] **Step 2: Run to verify failure**

Run: `uv run python -m pytest tests/test_led.py -k cap_v2 -v`
Expected: FAIL — `led.key_layers_v2` does not exist.

- [ ] **Step 3: Implement `well`, `well_expanded`, `cradle_ribs`, `key_layers_v2`**

Per the interface. Do not touch `key_layers`, `stop`, `assembly` or `build` — `build` still produces the v1 kit until Task 7.

- [ ] **Step 4: Run tests to verify pass**

Run: `uv run python -m pytest tests/test_led.py -k cap_v2 -v` → PASS. Then `uv run python -m pytest -q` → suite green.

- [ ] **Step 5: Commit**

```bash
git add cad/sundae/led.py cad/tests/test_led.py
git commit -m "led: split Play/Pause cap into shell, black liner and diffuser volumes"
```

---

### Task 3: Stop v2 — vertical slot + widened channel, no pocket

**Files:**

- Modify: `cad/sundae/led.py` (rewrite `stop(d)`)
- Test: `cad/tests/test_led.py`

**Interfaces:**

- Consumes: `transport.stop(d, 0)` (the standard stop — `transport.py` stays untouched); Task 1 dims.
- Produces: `led.stop(d) -> Part` — the standard stop minus:
  - **vertical slot**: `Box(d.wire_width, d.wire_height, height)` centred at `(d.light_slot_x, d.key_y)`, z from `d.plate_z + d.wire_height - 1` up through the stop top (`d.key_bottom - d.travel` = 36.6) with 1 mm overshoot both ends. Slot spans x 3.0…7.5, y ±1.4.
  - **bottom channel** (owner's pattern, new dims): `Box(length, d.wire_width, d.wire_height + 1)` with `length = d.module_w(0)/2 + 2 = 25`, centred at `(12.5, d.key_y)`, z centred at `d.plate_z + (d.wire_height - 1)/2`; plus the owner's vault-roof loft scaled to `wire_width`/`wire_height` (bridge relief over the channel).
  - Removed vs the owner's stop: pocket, taper, port (no fixed LED any more).

- [ ] **Step 1: Write the failing tests**

```python
def test_stop_v2_is_one_solid_and_bed_flat():
    d = SIZE
    s = Pos(0, -d.key_y, -d.plate_z) * led.stop(d)
    assert len(s.solids()) == 1 and s.is_valid
    assert s.bounding_box().min.Z == pytest.approx(0, abs=1e-6)

def test_stop_v2_slot_connects_top_to_channel():
    d = SIZE
    s = led.stop(d)
    # A 4.3 x 2.6 probe from above the channel up through the stop top must not
    # touch stop material: the wire void is continuous.
    top = d.key_bottom - d.travel
    probe = Pos(d.light_slot_x, d.key_y, (d.plate_z + d.wire_height + top) / 2) * Box(
        d.wire_width - 0.2, d.wire_height - 0.2, top - d.plate_z - d.wire_height + 2
    )
    assert overlap(probe, s) < 1e-5

def test_stop_v2_switch_holes_intact():
    d = SIZE
    s = led.stop(d)
    for sx, sy in transport.positions(d, 0):
        hole = Pos(sx, sy, d.plate_z + 2) * Box(14.6, 14.6, 4)
        assert overlap(hole, s) < 1e-5    # the 14.8 holes keep 0.1 mm/side clear

def test_cap_v2_travel_unchanged(cap_v2):
    # Port of the owner's travel test: the full moving cap (shell+liner+diffuser)
    # clears the stop at 3 mm and overlaps by >1 mm^3 at 3.1 mm.
    d = SIZE
    shell, liner, diffuser = cap_v2
    cap = shell + liner + diffuser
    stop = led.stop(d)
    down = Pos(0, 0, -d.travel) * cap
    assert overlap(down, stop) < 1e-5
    assert overlap(Pos(0, 0, -0.1) * down, stop) > 1
    # Contact pads under the cap lip stay untouched by the widened inlet.
    for x, y in transport.positions(d, 0):
        pad_box = Pos(x, y, d.key_bottom + 1) * Box(4.8, 4.8, 2)
        assert overlap(cap, pad_box) == pytest.approx(pad_box.volume)
```

- [ ] **Step 2: Run to verify failure**

Run: `uv run python -m pytest tests/test_led.py -k "stop_v2 or travel_unchanged" -v`
Expected: FAIL — `led.stop` still cuts the v1 pocket (missing dims) or the tests error.

- [ ] **Step 3: Implement `stop()` v2**

Per the interface. Delete the unskipped owner tests replaced by `test_cap_v2_travel_unchanged` / the v2 tests (`test_pixel_and_wiring_clear_the_four_switches` and `test_diffuser_capture_and_light_path` stay skipped until Task 7 re-adds assembly-level equivalents).

- [ ] **Step 4: Run tests to verify pass**

Run: `uv run python -m pytest tests/test_led.py -k "stop_v2 or travel_unchanged" -v` → PASS; then `uv run python -m pytest -q` → suite green.

- [ ] **Step 5: Commit**

```bash
git add cad/sundae/led.py cad/tests/test_led.py
git commit -m "led: route wires through protected slot and channel in the v2 stop"
```

---

### Task 4: LED strip envelope, wire bundle, placement contract

**Files:**

- Modify: `cad/sundae/led.py` (add `strip_envelope`, `wire_bundle`)
- Test: `cad/tests/test_led.py`

**Interfaces:**

- Consumes: Task 2 `key_layers_v2`; Task 3 `stop`; Task 1 dims; `build123d.Box/Pos`.
- Produces:
  - `led.strip_envelope(d) -> Part` — `Box(d.light_section_l, d.light_section_w, d.light_section_h)` centred at `(0, d.key_y)`, bottom at `d.light_cradle_top_z`. Emitter faces +Z; the **+X end is the wire/solder side** (blobs on that side only). Envelope is deliberately generous: nominal 2-pixel section ≈ 13.9 × 12 × ~3.6 mm with blobs.
  - `led.wire_bundle(d, pressed: bool = False) -> Part` — union of three axis-aligned boxes with `wire_width × wire_height` (4.5 × 2.8) cross-section: (1) vertical leg from the strip's +X end at mid-height down to the inlet plane, (2) crossing leg through the inlet into the slot mouth (x `d.light_slot_x ± d.wire_width/2`, y `d.key_y`), (3) horizontal leg along the channel to x = 25. Legs **must overlap at both corners** so the bundle is one solid. `pressed=True` shifts only leg (1)'s top down by `d.travel`.
  - Optional in-key capacitor: **not modelled** — the 2.5 mm zone under the cradle stays reserved for the wire service loop (Review Focus 3). Recorded in ADR 0022 (Task 1) and the German sheet (Task 8).

- [ ] **Step 1: Write the failing tests**

```python
def test_strip_envelope_fits_cavity_at_rest_and_pressed(cap_v2):
    shell, liner, diffuser = cap_v2
    d = SIZE
    env = led.strip_envelope(d)
    for shift in (0, -d.travel):
        moved = Pos(0, 0, shift) * env
        assert overlap(moved, shell) < 1e-5
        assert overlap(moved, liner) < 1e-5
        assert overlap(moved, diffuser) < 1e-5

def test_led_top_is_two_mm_under_the_diffuser(cap_v2):
    d = SIZE
    top = led.strip_envelope(d).bounding_box().max.Z
    assert d.light_diffuser_z - top == pytest.approx(d.light_gap)

def test_wire_bundle_is_one_solid_and_never_crushed(cap_v2):
    shell, liner, _ = cap_v2
    d = SIZE
    stop = led.stop(d)
    bundle = led.wire_bundle(d)
    assert len(bundle.solids()) == 1 and bundle.is_valid
    for pressed in (False, True):
        b = led.wire_bundle(d, pressed=pressed)
        assert overlap(b, shell) < 1e-5
        assert overlap(b, liner) < 1e-5
        assert overlap(b, stop) < 1e-5

def test_service_loop_zone_free(cap_v2):
    shell, liner, _ = cap_v2
    d = SIZE
    # The funnel region under the cradle ribs must stay open for wire slack.
    zone = Pos(0, d.key_y, d.key_bottom + 1.0) * Box(16, 12, 1.8)
    assert overlap(zone, shell) < 1e-5
    assert overlap(zone, liner) < 1e-5
```

- [ ] **Step 2: Run to verify failure**

Run: `uv run python -m pytest tests/test_led.py -k "strip_envelope or wire_bundle or loop_zone" -v`
Expected: FAIL — `led.strip_envelope` / `led.wire_bundle` missing.

- [ ] **Step 3: Implement `strip_envelope` and `wire_bundle`**

Per the interface. Choose leg extents so every leg stays inside its documented void (inlet 22 × 16, slot 4.5 × 2.8, channel 4.5 × 2.8) and adjacent legs overlap by ≥ 1 mm at each corner.

- [ ] **Step 4: Run tests to verify pass**

Run: `uv run python -m pytest tests/test_led.py -k "strip_envelope or wire_bundle or loop_zone" -v` → PASS; then `uv run python -m pytest -q` → suite green.

- [ ] **Step 5: Commit**

```bash
git add cad/sundae/led.py cad/tests/test_led.py
git commit -m "led: place 2-pixel strip envelope and protected wire bundle"
```

---

### Task 5: N-volume key export in `printing.py`

**Files:**

- Modify: `cad/sundae/printing.py:51-107` (`_assign_volumes`, `export_key_3mf`)
- Test: `cad/tests/test_led.py` (new); `cad/tests/test_key_colours.py` must stay green **unchanged**

**Interfaces:**

- Consumes: lib3mf mesh API as used today.
- Produces:
  - `export_key_3mf(destination, d, name, colours, layers)` — `colours`/`layers` are length-N sequences (N ≥ 2); layers export in order, triangles concatenate in that order, extruder numbers stay positional (1..N) in the intermediate file; the two-layer path behaves exactly as before.
  - `_assign_volumes(model, mesh, splits, colours, labels)` — `splits`: cumulative triangle-count boundaries (N−1 entries); `labels`: N role names for the volume metadata.

- [ ] **Step 1: Write the failing test**

```python
def test_key_3mf_three_volumes(tmp_path):
    d = SIZE
    shell, liner, diffuser = led.key_layers_v2(d)
    printing.export_key_3mf(
        tmp_path, d, "play_pause",
        ("#BB2E32", "#292B2B", "#E5E0E1"),
        (shell, liner, diffuser),
    )
    path = tmp_path / "play_pause.3mf"
    model = lib3mf.get_wrapper().CreateModel()
    reader = model.QueryReader("3mf")
    reader.SetStrictModeActive(True)
    reader.ReadFromFile(str(path))
    assert reader.GetWarningCount() == 0
    items = model.GetBuildItems()
    assert items.Count() == 1 and items.MoveNext()
    mesh = model.GetMeshObjectByID(items.GetCurrent().GetObjectResourceID())
    assert mesh.IsManifoldAndOriented()
    with ZipFile(path) as archive:
        cfg = ET.fromstring(archive.read("Metadata/Slic3r_PE_model.config"))
    volumes = cfg.findall(".//volume")
    assert len(volumes) == 3
    tools = [int(v.find("metadata[@key='extruder']").get("value")) for v in volumes]
    assert tools == [1, 2, 3]
    counts = [int(v.get("lastid")) - int(v.get("firstid")) + 1 for v in volumes]
    assert sum(counts) == mesh.GetTriangleCount()
```

- [ ] **Step 2: Run to verify failure**

Run: `uv run python -m pytest tests/test_led.py::test_key_3mf_three_volumes -v` → FAIL (current `_assign_volumes` hard-codes two volumes).

- [ ] **Step 3: Generalise `_assign_volumes` and `export_key_3mf`**

`_assign_volumes(model, mesh, splits, colours, labels)`: build N ranges from `splits` + total triangle count, one `<volume>` per range with `labels[i]` and positional extruder `i+1`. `export_key_3mf`: loop over `layers` (export STL → read mesh per layer), concatenate vertices/triangles in layer order, compute cumulative splits, one material per layer, call `_assign_volumes` with N ranges; keep the manifold assertion. The existing call site in `export_3mf` passes two colours/layers — behaviour unchanged.

- [ ] **Step 4: Run new test + regression guard**

Run: `uv run python -m pytest tests/test_led.py::test_key_3mf_three_volumes tests/test_key_colours.py -v` → all PASS (`test_key_colours.py` untouched and green).

- [ ] **Step 5: Commit**

```bash
git add cad/sundae/printing.py cad/tests/test_led.py
git commit -m "printing: export N colour volumes for the Lichtprobe key"
```

---

### Task 6: INDX tool 6 + Lichtprobe tool mapping

**Files:**

- Modify: `cad/sundae/indx.py` (`FILAMENTS`, `export_single_key`, `_plate`)
- Test: `cad/tests/test_led.py` (new); `cad/tests/test_key_colours.py` regression, untouched

**Interfaces:**

- Consumes: Task 5's 3-volume intermediate `play_pause.3mf`.
- Produces:
  - `FILAMENTS[6] = ("Prusament PETG Jet Black", "#292B2B")`
  - `LIGHT_TOOLS = (3, 6, 4)`, `LIGHT_ROLES = ("Shell", "Liner", "Symbol")`
  - `export_single_key(part, path, tools=None, roles=None)` → `_plate(..., tools=tools or KEY_TOOLS[part.stem], roles=roles or ("Cap", "Symbol"))`; `_plate` gains `tools`/`roles` parameters used in its existing strict `zip(...)` (N materials, N volumes, N tools, N roles must agree).

- [ ] **Step 1: Write the failing test**

```python
def test_lichttaste_tool_assignment(tmp_path):
    d = SIZE
    shell, liner, diffuser = led.key_layers_v2(d)
    src = tmp_path / "src"
    src.mkdir()
    printing.export_key_3mf(src, d, "play_pause", ("#BB2E32", "#292B2B", "#E5E0E1"),
                            (shell, liner, diffuser))
    indx.export_single_key(src / "play_pause.3mf", tmp_path / "01-Lichttaste.3mf",
                           tools=indx.LIGHT_TOOLS, roles=indx.LIGHT_ROLES)
    with ZipFile(tmp_path / "01-Lichttaste.3mf") as archive:
        cfg = ET.fromstring(archive.read("Metadata/Slic3r_PE_model.config"))
    volumes = cfg.findall(".//volume")
    tools = [int(v.find("metadata[@key='extruder']").get("value")) for v in volumes]
    assert tools == [3, 6, 4]
    names = [v.find("metadata[@key='name']").get("value") for v in volumes]
    assert names == ["Shell · Prusament PETG Lipstick Red",
                     "Liner · Prusament PETG Jet Black",
                     "Symbol · Prusament PETG Signal White"]
```

- [ ] **Step 2: Run to verify failure**

Run: `uv run python -m pytest tests/test_led.py::test_lichttaste_tool_assignment -v` → FAIL (`LIGHT_TOOLS` missing; `_plate` signature).

- [ ] **Step 3: Implement**

Add `FILAMENTS[6]`, `LIGHT_TOOLS`, `LIGHT_ROLES`; thread `tools`/`roles` through `export_single_key` → `_plate`. The standard plate export (`export_plates`) keeps calling without them — defaults reproduce today's behaviour exactly.

- [ ] **Step 4: Run tests + regression**

Run: `uv run python -m pytest tests/test_led.py::test_lichttaste_tool_assignment tests/test_key_colours.py -v` → PASS.

- [ ] **Step 5: Commit**

```bash
git add cad/sundae/indx.py cad/tests/test_led.py
git commit -m "indx: add Jet Black tool 6 and Lichtprobe volume mapping"
```

---

### Task 7: `led.build` v2 — assembly STEP + trial kit export

**Files:**

- Modify: `cad/sundae/led.py` (`assembly`, `build`); re-enable/replace the owner's skipped tests with v2 assembly-level equivalents
- Test: `cad/tests/test_led.py`

**Interfaces:**

- Consumes: Tasks 2–6.
- Produces:
  - `led.assembly(d) -> dict[str, Part]` with keys `"Shell"`, `"Liner"`, `"Diffuser"`, `"Travel stop"`, `"Strip envelope"`, `"Wire bundle"`, `"Switch plate"`, `"MX 1"`…`"MX 4"` — **11 solids**. Colours: Shell `FILAMENTS[3][1]`, Liner `FILAMENTS[6][1]`, Diffuser `FILAMENTS[4][1]`, Travel stop `FILAMENTS[2][1]`, Strip envelope `"#113849"`, Wire bundle `"#C46B20"`, others `"#25272B"`.
  - `led.build(out, d)` — same signature; writes `00-Liesmich.txt` (from `led-de.txt`), `01-Lichttaste.3mf` (via `export_key_3mf` with the three v2 volumes + `export_single_key(..., tools=LIGHT_TOOLS, roles=LIGHT_ROLES)`), `02-LED-Passprobe.3mf` (stop STL → `export_3mf` single-colour → `export_single_part`; `PART_TOOLS["play_pause_stop"] = 2` unchanged), `Lichtprobe.step` (Compound of the 11 solids, each labelled/coloured, per-part single-valid-solid guard as today). Stop placement for STL: `Pos(0, -d.key_y, -d.plate_z) *` as the owner does.

- [ ] **Step 1: Write the failing test**

```python
def test_build_v2_kit(tmp_path):
    led.build(tmp_path, SIZE)
    for name in ("00-Liesmich.txt", "01-Lichttaste.3mf",
                 "02-LED-Passprobe.3mf", "Lichtprobe.step"):
        assert (tmp_path / name).is_file()
    module = import_step(tmp_path / "Lichtprobe.step")
    assert module.is_valid and len(module.solids()) == 11
    # 01-Lichttaste: one object, three volumes, tools (3,6,4), manifold, min Z 0,
    # diffuser volume min Z 10.8 (export coords) — extend the owner's
    # test_indx_light_trial read-back pattern to three volumes.
    # 02-LED-Passprobe: one volume, tool 2, manifold, min Z 0.
```

Replace the owner's `kit`/`parts` fixtures with v2 equivalents (11 solids; keys per `assembly`), and re-add assembly-level versions of the skipped tests: pixel/strip-envelope clearance vs plate + 4 MX switches (owner's `test_pixel_and_wiring_clear_the_four_switches` pattern, using `strip_envelope` and `wire_bundle` instead of the Adafruit envelopes) and the light-path ray check (rays from the strip envelope's top face to the diffuser underside, unobstructed at rest and pressed).

- [ ] **Step 2: Run to verify failure**

Run: `uv run python -m pytest tests/test_led.py::test_build_v2_kit -v` → FAIL (`build` still writes the v1 kit / raises on removed dims).

- [ ] **Step 3: Implement `assembly` + `build` per the interface**

Keep the owner's `TemporaryDirectory` pattern for the intermediate key 3MF and the `led-de.txt` copy. Remove the now-dead v1 code (`key_layers` v1 body is still used by nothing in `led` after `assembly` switches — delete `led.key_layers` if unreferenced, else keep).

- [ ] **Step 4: Run tests**

Run: `uv run python -m pytest tests/test_led.py -v` → PASS; then `uv run python -m pytest -q` → all green.

- [ ] **Step 5: Commit**

```bash
git add cad/sundae/led.py cad/tests/test_led.py
git commit -m "led: export the v2 Lichtprobe trial kit"
```

---

### Task 8: German instructions + doc updates

**Files:**

- Modify: `cad/sundae/led-de.txt` (full v2 rewrite), `cad/sundae/printing.md` (LED trial paragraph), `docs/concept-b-sundae.md` ("Play/Pause light trial" section), `CONTRIBUTING.md` (light-trial section); `README.md` only if a sentence becomes wrong (file names are unchanged)
- Test: `npm run lint` + full pytest

**led-de.txt v2 must contain (German, terse, imperative, v1's house style):**

1. Header: LICHTPROBE 02, "Prusa CORE One L+ INDX · 0,4 mm · 1,75 mm PETG · Optischer Versuch", adult bench warning, keep parts separate from the regular print set (v1 posture).
2. **Toleranzregel**: measure the delivered strip, solder blobs and wires before fitting; every cavity number is an envelope with ≥ 1 mm margin per side (owner's precedent: "Vor dem Einbau das gelieferte Teil … messen").
3. **Zuschnitt**: cut the 144 LEDs/m strip half a pitch (6,94 mm) between two LEDs on both sides so both neighbouring pixels keep intact pads → a section of two complete pixels, ~13,9 mm between cuts. Solder 3 × silicone wire (~1,2 mm OD) to the +X end pads; blobs on one side only.
4. **Druck `01-Lichttaste.3mf`**: tool 3 Lipstick Red (Shell), tool 6 Jet Black (Liner), tool 4 Signal White (Diffuser); one object, three volumes; flange down, symbol up; 4 perimeters, 0,20 mm, 5 top/bottom, 20 % infill. **Pause at Z ≈ 4,0 mm** (rib tops at 3,8 mm): lay the section emitter-up onto the ribs, wires out at +X, resume. Inspect the first white bridge at Z = 11,0 mm (~17 mm span, unchanged from v1) and the rib-underside bridges (~16 mm each).
5. **Schlange / Service loop**: form a gentle S-loop (~10 mm) under the cradle; acceptance checks in v1's checklist style: symbol recognisable from a flat angle, readable with light off, no distracting red glow, two soft pulses after release, and at full press the wire never touches the diffuser underside and never pinches at the slot mouth.
6. **Kabelweg**: 5 V / GND / data through the 4,5 × 2,8 mm slot; the bundle may twist 90° at the corner (vertical slot lays wires side-by-side in X, the channel in Y) — silicone wire tolerates this; no strain on the blobs (loop, not tension). Optional 100–470 µF capacitor belongs at the ESP32 5 V side, **not** in the key.
7. **02-LED-Passprobe.3mf**: tool 2 Ocean Blue, flat pressure face on the bed, 100 % infill in the channel region; compare `Lichtprobe.step` (11 solids incl. strip/wire envelopes) with the delivered parts.
8. **ESPHome note**: no firmware in the package; when adopted: `esp32_rmt_led_strip`, `num_leds: 2`, `rgb_order: GRB` (the strip is GRB), free GPIO (18 suggested), 5 V from the DevKit pin, ~330 Ω data line.
9. Supplier links (Amazon B01CDTEJR0; berrybase for the Adafruit 1612 alternative), `{revision}` placeholder kept, © line updated: "Änderungen für die Lichtprobe v2: wandernde 2-Pixel-LED, schwarzer Kavitäts-Liner, geschützter Kabelkanal."

**Doc updates:**

- `printing.md`: LED trial paragraph — moving LED, three volumes/tools (3/6/4), pause at 4,0 mm, tool 6 only needed for this trial.
- `concept-b-sundae.md`: rewrite the "Play/Pause light trial" section for v2 (keep the SVG link and the "keep this trial out of the player" + failed-command-feedback intent; replace Adafruit-centric text with the strip section; numbered procedure: cut section → pause-and-place → service loop → channel probe → ESPHome note).
- `CONTRIBUTING.md`: light-trial section — three volumes, tools 3/6/4, pause Z, `test_led.py` coverage.

- [ ] **Step 1: Rewrite `led-de.txt`** per the list above (utf-8, the build writes it as utf-8-sig).
- [ ] **Step 2: Update the markdown files.**
- [ ] **Step 3: Verify** — `npm run lint` (after `npm ci` if needed) and `uv run python -m pytest -q` → all green.
- [ ] **Step 4: Commit**

```bash
git add cad/sundae/led-de.txt cad/sundae/printing.md docs/concept-b-sundae.md CONTRIBUTING.md README.md
git commit -m "led: document the v2 Lichtprobe trial (German sheet, concept, notes)"
```

---

### Task 9: Full rebuild + independent verification

**Files:** none committed (outputs under `cad/out/` are gitignored).

- [ ] **Step 1: Lint + format + tests**

Run from `cad/`: `uv run ruff check . && uv run ruff format --check . && uv run python -m pytest -q`
Expected: all green — report the test count.

- [ ] **Step 2: Build both packages**

`uv run python -m sundae.build` then `SHA=$(git rev-parse HEAD); uv run python -m sundae.indx "$SHA"`.
Expected: exit 0; `out/sundae2/Lichtprobe/` contains the four v2 files; `out/indx/03_Alternativen/Lichtprobe/` mirrors them; the standard bundles are unchanged in file count.

- [ ] **Step 3: Independent mesh audit**

Run the multi-object audit script (`C:\Users\Christoph\AppData\Local\Temp\opencode\verify_3mf_multi.py`, created earlier this session) over `out/sundae2/3mf`, `out/sundae2/Lichtprobe` and `out/indx`.
Expected: 0 failing — every object manifold+oriented, unit mm (1), minZ ≥ 0. Additionally verify `01-Lichttaste.3mf`: three triangle-volume ranges, tools (3,6,4), diffuser volume min Z = 10.8 mm.

- [ ] **Step 4: Report**

Summarise: test count, audit table, INDX bundle contents, and the open bench questions for the owner's trial protocol (real strip measurement, bridge quality, daylight visibility, press force, retention, wire loop behaviour at full press).
