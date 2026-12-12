# ADR 0005: CAD as code with build123d

Status: accepted, 2026-12-12

## Decision

The enclosure and parts are Python code using build123d. The code exports STEP and STL and renders
preview images, and tests check fits and clearances.

## Why

The models are written by AI agents (Claude and GPT) and reviewed by a person. Code gives them
reviewable diffs, parameters for card size and tolerances, and tests that catch a pocket too narrow
for a laminated card. build123d runs on OpenCascade, so it does real fillets and chamfers (rounded,
child-safe edges) and exports STEP for touch-ups in FreeCAD or Fusion.

## Alternatives

- **OpenSCAD.** The most examples for models to learn from and very simple, but it exports only
  meshes and makes rounded edges awkward.
- **CadQuery.** The same kernel, with an older fluent API.
- **A GUI CAD tool.** The best for a person, but agents can't review or change it.
