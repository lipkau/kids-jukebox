# ADR 0018 · Keep the key and its raised symbol aligned in the 3MF

Status: prototype decision for Concept B, 2026-12-19.

## Decision

Export each key as one object with two closed volumes sharing the key face.
Assign standard 3MF base materials to both volumes. Also record the triangle
ranges, names and tool numbers for PrusaSlicer. Moving or arranging the object
then keeps the symbol above the cap. A two-filament profile can switch tools
at the first layer of the symbol.

Keep printer profiles and commands out of the download. With a single tool
the maker can set one colour change in Preview. Keep the raised marks on a
flat face so that change works across the whole layer.

## Alternatives

- A fused mesh with one display colour leaves the maker to locate the symbol
  and paint it or set a layer change. Keep that geometry for STL and STEP.
- Separate files for the cap and symbol require the maker to preserve their
  relative heights during import. Arranging them separately puts both on the bed.
- A slicer project with a machine profile and change commands would assume a
  printer, firmware and layer height that we do not know.
