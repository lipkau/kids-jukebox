# ADR 0012: Seal the tag into the cassette at a print pause

Status: accepted, 2026-12-15. Supersedes [ADR 0011](0011-bonded-back.md), and with it the
closure in [ADR 0007](0007-picture-cassettes.md).

## Decision

Print each cassette in one piece, face down, with a closed pocket 2 mm under its back. Pause the
print when the pocket's walls are done, drop a 25 mm NTAG213/215 coin tag in, and resume: the next
layers bridge over the tag and seal it in. No back, no glue, no hooks.

- The pocket is 25.6 mm across and 1.2 mm deep. It takes a tag up to 1 mm thick and leaves the
  nozzle at least one layer of air above it.
- Its floor and roof fall on 0.2 mm layer boundaries, so the pause goes between two layers: after
  the layer at 10.0 mm, before the one at 10.2 mm.
- The picture is a sticker, so every cassette is the same print. Slice it once with the pause,
  save the project and print it again for each title.

## Why

The tag fits the small-parts cylinder, so it must never come out. The owner wants it held without
glue, and asked whether a slot would be better. Any opening, a slot or a back, needs a closure, and
the closure is the weak point. Snap hooks on a flat-printed back bend across their layer lines.
A bonded back needs a structural adhesive qualified on PETG, a jig and a cure for every title, and
when one joint fails the tag is free. A pause leaves no joint: the tag lies in fused plastic under
2 mm of solid layers.

ADR 0011 rejected the pause for the heat and for a nozzle strike. The nozzle passes at least a
layer above a flat coin tag and bridges over it, and NTAG coins embedded in PLA and PETG prints
this way are common practice. Reading the tag of the first cassette after printing settles it.

The cost is one printer stop per title, and a tag that can never be swapped. A dead tag means
reprinting the cassette; a new title only means mapping a new ID in Home Assistant
([ADR 0003](0003-tag-is-only-an-id.md)). The cassette drops from two prints to one.

## Alternatives

- **A slot in the edge, closed by a plug.** The plug is glued, or it snaps, and a snap a parent
  can push home is a snap a toddler's teeth can work on. Once out, the plug and the tag are both
  small parts. A plug too big to swallow needs a slot as big, which weakens the cassette.
- **A bonded back** ([ADR 0011](0011-bonded-back.md)). Glue, a jig and a cure per title, and a
  joint that can fail.
- **Snap hooks on a separate back** ([ADR 0007](0007-picture-cassettes.md)). The hooks bend across
  their layers and break.
- **Heat-staked pins**, printed on the shell and melted over through holes in a back. No glue, but
  a soldering iron and a seam per title.
- **A sticker tag under the picture.** It peels off with the picture.
