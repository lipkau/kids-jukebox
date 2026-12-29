# 0039 · USB-C cable pass-through: tray notch plus cover nose

Date: 2026-12-29
Status: accepted

## Context

The ESP32 devkit is powered and flashed over USB from the bench. The owner
wants the cable to leave the case instead of dangling out an open seam: the
tray must be open at the rear top and the cover must carry a nose at the same
place that closes the opening and traps the cable.

## Decision

- The back tray wall (the wall the devkit's USB socket faces, at `esp_x`)
  gets an open-top slot: `usb_slot_w` (20.4 mm) wide, through the wall, from
  the cable axis (`usb_cable_z`, the socket centre height) up through the
  wall top. At the axis a round channel (`usb_chan_d`, 4.6 mm over the 4.0 mm
  jacket) runs through the wall, so the cable drops in from above and seats
  in the lower channel half.
- The cover skirt segment at the same x becomes a nose: `usb_nose_w`
  (19.6 mm, 0.2 mm clearance per side into the slot) wide, exactly the wall
  band so its faces sit flush with the wall outside and inside, reaching from
  the cable axis (its lower edge exactly on the axis, no bite into the slot
  floor) up and fused into the skirt above, with the same round channel cut
  out of its lower edge. With the cover on, the two channel halves close
  around the cable: it cannot drop, lift or slide sideways.
- Centre correction: with the jack gone (ADR 0040) the back-wall centre is
  free, so `usb_x = 0`: the cable leaves at the centre, clamped between tray
  and cover.
- Side correction after the first build: the pass-through was first cut in
  the -Y wall, but at `esp_x` that side is an open low deck, not a wall - the
  slot left only a stepped graze. The owner confirmed the cable leaves the
  BACK of the machine: the notch, channel and nose now sit in the +Y wall,
  centred on the socket axis.
- The nose prints in the tray colour (tool 2, Ocean Blue), so the cover
  becomes a two-volume part exported through the deterministic XML path.
- No internal ribs: the cable corridor behind the notch is exactly the space
  the cable needs to bend; ribs would block it. The nose is fused across its
  full width into the skirt, which is its support.

## Alternatives

- Closed hole instead of an open-top notch: the cable could not be seated
  without threading the connector through a tight hole.
- Ribs behind the nose: block the cable bend space (owner allowed ribs only
  "wenn Platz ist" - there is none).
- Nose in the cover's own colour: the owner asked for the tray colour so the
  closure reads as part of the tray line.

## Consequences

- Cover needs two extruders; INDX packing and the colour tests updated.
- Horizontal pull-out is limited by the cable's own strain at the connector,
  not by the geometry; the capture is vertical.
- Cable jacket diameter was taken as the 4.0 mm standard (owner approved);
  re-check against the real cable before the first print.
