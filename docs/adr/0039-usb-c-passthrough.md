# 0039 · USB-C cable pass-through: tray notch plus cover nose

Date: 2026-12-29
Status: accepted

## Context

The ESP32 devkit is powered and flashed over USB from the bench. The owner
wants the cable to leave the case instead of dangling out an open seam: the
tray must be open at the rear top and the cover must carry a nose at the same
place that closes the opening and traps the cable.

## Decision

- The rear tray wall (the wall the devkit's USB socket faces, at `esp_x`)
  gets an open-top notch: `usb_slot_w` (4.5 mm, cable jacket 4.0 mm plus
  clearance) wide, through the wall, from 2.2 mm below the cable centre and
  open through the wall top. The cable drops in from above during assembly
  and rests on the notch floor.
- The cover skirt segment at the same x becomes a nose: `usb_nose_w`
  (20 mm) wide, full wall thickness, reaching from 2.5 mm above the cable
  centre down into the notch and fused into the skirt above. With the cover
  on, the cable is captured below by the notch floor and above by the nose.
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
