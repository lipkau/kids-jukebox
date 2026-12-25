# ADR 0015 · Trapped barrel jack on Sundae

Status: accepted for Concept B, 2026-12-16. Implements
[ADR 0013](0013-external-power.md).

## Decision

Use an external 5 V supply with a 5.5 × 2.1 mm plug. The rear wall captures
the jack shoulder under pull. A separate fork takes the insertion load. The
controller is wired with slack and has no mechanical connection to the plug.

## Alternatives

- The controller USB socket would put cable loads on the PCB.
- An external panel nut could loosen within reach.
- A battery adds a charging circuit and cell compartment. The player stays on a shelf.
