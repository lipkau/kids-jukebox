# ADR 0013 · Power through a retained barrel jack

Superseded by [ADR 0041](0041-permanent-usb-c-power.md): USB-C carries power permanently; no barrel jack.
Status: accepted for prototype comparison, 2026-12-16. Supersedes the connector choice in
[ADR 0002](0002-usb-power-no-battery.md).

## Decision

Keep the player on external power. Use a regulated 5 V supply with a centre-positive
5.5 × 2.1 mm plug. Each design specifies a mating socket, its retention and cable clearance.
Label the voltage and polarity because other supplies share this plug shape.

## Alternatives

Power through the controller's USB port saves a socket but transfers a cable pull to the board.
A panel USB connector could isolate the board but would need a different cable. A battery adds
a cell and charging circuitry to a device intended to stay by a speaker.
