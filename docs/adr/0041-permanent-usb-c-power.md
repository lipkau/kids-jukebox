# 0041 · Permanent USB-C power

Date: 2026-12-29
Status: accepted
Supersedes: [ADR 0013](0013-external-power.md) (power through a retained barrel jack).

## Context

With the jack gone (ADR 0040) there is no barrel path left. The owner
confirmed: USB-C takes over as the permanent power supply, not just the bench
feed. The cable is lightly clamped by tray and cover at the back-wall centre,
which also strain-relieves it.

## Decision

- The player is powered over USB-C for good. A data cable is required
  (charge-only cables do not connect), one metre, seated in the clamping
  channel of ADR 0039.
- The Mean Well barrel PSU and the PJ-005A leave the bill of materials; the
  concept doc's power rows follow.
- The clamping nose doubles as strain relief: a cable pull presses on the
  wall, which the two reinforcement towers behind the slot back up.

## Alternatives

- Keep a barrel path with a panel socket elsewhere: rejected, no jack plug
  exists in the product any more.
- Internal battery: rejected by ADR 0002 already (toddler-openable box, no
  charging story).
