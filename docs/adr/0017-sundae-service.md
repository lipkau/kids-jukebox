# ADR 0017 · Guide the cassette and replace wear parts from inside

Status: prototype decision for Concept B, 2026-12-17. Extends
[ADR 0014](0014-sundae-cassette.md) and [ADR 0016](0016-sundae-keys.md). Extended by [ADR 0025](0025-sundae-sourced-parts.md)
and [ADR 0026](0026-sundae-grip-strips.md).
[ADR 0032](0032-sundae-fewer-parts.md) supersedes the separate switch modules.

## Decision

Print four short guide ramps and both spring cams in the captured TPU surround.
Leave the flexible strips and their slots clear. A parent can replace the whole
surround without touching the NFC reader or opening any cassette.

The shell screws clamp rigid plastic and hide under peel-off grip strips
([ADR 0026](0026-sundae-grip-strips.md)). Service needs only a driver. Each
switch plate has open wire exits and its own restrained inline plug so a wired
replacement can be fitted without soldering inside the case.

## Alternatives

- A tighter well all the way around increases sliding contact. The four short
  ramps limit lateral skew while leaving the existing cam travel at centre.
- Individual guide pads or screw covers add small parts that could come free.
  Burying magnets adds a hazard if the plastic breaks and leaves alignment unresolved.
- Direct wiring saves space and three connector pairs. Replacing a failed key
  would then require disturbing solder joints near the other electronics.

## Guides and spring slots

![Four tapered guides highlighted in gold with sections of the cassette entering and seating](../images/concept-b/guides.png)

The gold highlights locate the guides in the drawings. The entire surround prints
as a single part in one material.

![Empty well from above with two narrow slots just inside the left and right rims](../images/concept-b/springs.jpg)

Look along the two short sides of the dark surround, just forward of centre.
Each vertical slit in this view is 26 mm long and 1.8 mm wide. The slit goes
through all 8.8 mm of TPU and ends against the rigid 2 mm floor. There is no
straight opening to the electronics. The joint between the parts is unsealed.

![Right spring in section with the cassette seated and the air gap highlighted in yellow](../images/concept-b/spring-section.svg)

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
