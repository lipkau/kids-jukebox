# ADR 0010: Separate power and service

Status: accepted. Supersedes the USB supply in [ADR 0002](0002-usb-power-no-battery.md).
Partly superseded by [ADR 0013](0013-barrel-and-usb-together.md) for using USB with the barrel
supply plugged in, and by [ADR 0014](0014-jack-held-without-its-nut.md) for mounting the jack.

Use a screen-free Espressif DevKitC V4 with WROOM-32E. Its published outline and accessible
pins allow a four-clip seat with hand wiring. A generic SuperMini saves space but suppliers
vary. A display adds distraction. Keep one diffused Play lamp for the cue in
[ADR 0008](0008-play-key-no-auto-play.md). Lighting all three suggests three actions.

The PJ-005A shoulder and permanently secured washer and nut clamp 2.8 mm of cover inside
a 28 mm boss. The 5.7 mm thread leaves 0.4 mm nominal after hardware. Check engagement
on the print. A deeper panel loses thread. The recess shortens exposed leverage but a narrow
plug can still load the jack. Flexible leads isolate the base from plug loads.

Direct USB power would transfer a yank to the board. A panel USB extension adds another
plug. OTA alone cannot recover a failed flash. Keep rear Micro-USB for adult service only,
with the barrel disconnected. This relies on exclusive use and requires control of spare
cables. Reassess access and backfeed risk before child use.
