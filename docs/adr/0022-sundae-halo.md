# ADR 0022 · Hold the Play halo in the lid

Status: Concept B prototype, 2026-12-21. Supersedes [ADR 0021](0021-sundae-play-light.md)
and extends [ADR 0020](0020-sundae-tool-assignments.md) with one rigid black material.

## Decision

Keep the printed Play key and travel stop interchangeable with the unlit player.
Seat one 3 mm light guide against a shoulder inside the lid. Its rounded inner
edge borders the key clearance. A black PETG mask and two screwed carriers
trap the guide and keep both two-pixel strips fixed. Use tool 6 for rigid
black PETG. Keep tool 5 for flexible parts. The original lid remains an
alternative for builds without the complete stack.

The lid takes the wiring with it during service. A harness needs slack and
strain relief. Machining the optical step costs more effort than a through-cut.
Confirm light distribution, print tolerances, physical retention and wear
before adopting the design for use. See the [bench checks](../concept-b-sundae.md#stationary-playpause-halo).

## Alternatives

- A light through the printed symbol depends on transmission through pigmented
  filament and a bridge under the symbol.
- A band in the moving key disappears below the deck on a full press. Mounting
  LEDs directly on the cap would flex the wires.
- Recessed windows add pockets around a surface the child handles.
- A bonded strip or ring alone makes retention depend on the adhesive.
