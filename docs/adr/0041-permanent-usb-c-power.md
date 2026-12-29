# 0041 · Permanent USB power

Date: 2026-12-29
Status: accepted
Supersedes: [ADR 0013](0013-external-power.md) (power through a retained barrel jack).

## Context

The rear jack and its retaining fork were removed in [ADR 0040](0040-no-jack-usb-at-the-back-wall-centre.md).
This also supersedes [ADR 0015](0015-sundae-power.md).

## Decision

Use the controller USB port for both permanent power and programming.
The [listed ESP32-DevKitC V4](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html) takes a USB-A to Micro-B data cable.
The Mean Well barrel supply and PJ-005A leave the bill of materials.

## Mechanical limit

The reinforced notch captures the cable vertically as described in [ADR 0039](0039-usb-c-passthrough.md).
A 4.6 mm passage around a 4 mm jacket leaves 0.3 mm radial clearance.
An axial pull can still load the board connector.
The internal cable route and independent strain relief need validation before child use.

## Alternatives

- Keep a barrel path with a panel socket elsewhere: rejected, no jack plug
  exists in the product any more.
- Internal battery: rejected by ADR 0002 already (toddler-openable box, no
  charging story).
