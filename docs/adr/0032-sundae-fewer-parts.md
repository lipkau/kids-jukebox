# ADR 0032 · Fold the small mounts into the large parts

Partly superseded by [ADR 0040](0040-no-jack-usb-at-the-back-wall-centre.md): the jack fork is gone; there is no jack.
Status: Concept B prototype, 2026-12-28.
Supersedes the separate switch modules in [ADR 0017](0017-sundae-service.md), the jack bridge in [ADR 0025](0025-sundae-sourced-parts.md) and the TPU orientation teeth.
Extends [ADR 0016](0016-sundae-keys.md) and [ADR 0031](0031-sundae-guided-shoe.md).

## Decision

A player and its first cassette take 12 printed parts instead of 19, and 12 screws and inserts instead of 18.

- **Key deck.** One flat print replaces three switch plates and three stops.
  The switches clip into square holes at the bottom of open pockets, so nothing bridges over them.
  Four screws at the skip keys hold it, and all three plinths carry the press load.
  It always has the slot and channel for the [optional Play light](0029-sundae-strip-route.md), so the light trial needs no stop of its own.
- **Jack fork.** The fork that traps the jack hangs from the well floor instead of being screwed to the tray.
  Two posts on the tray back it when the plug is pushed in.
- **Controller ribs.** Two ribs under the lid hold the ESP32 in its cradle on the same bare strips the clamp used.
  They stop 0.2 mm above the board so that they never hold the seam open.
- **One tray.** ~~2.5 mm pins fit PN532 boards with 3 mm and 5 mm holes.~~ Superseded in part: the locating pins are replaced by M3 screw fastening, see [0038](0038-reader-screw-mount.md).
  A board with 5 mm holes can shift 1.25 mm, stays on its posts and stays under the floor's keepers.
  The reader moves 1 mm further back, so a shifted board cannot sit under the shoe channel and hold the floor up.
  Its centre is now 4 mm behind the tag's instead of 3 mm.
- **Rigid stops.** Two posts on the tray pass through the floor into the notches in the cassette's front edge.
  They replace soft teeth in the surround, which could give way under a firm push.
  Below the floor each post is wider than its slot, so it cannot be pulled out if it breaks at the foot.

## Consequences

- The jack and the ESP32 are only held once the case is closed.
  Support the board by hand when flashing it over USB on the bench.
- Replacing one switch means lifting out the whole deck.
  Its harness needs two two-pole plugs, for three signals and a shared ground.
- The jack's crush ribs now press against the floor.
  The floor must sit down fully, because a raised floor changes when the seating switch closes.

## Alternatives

- Dropping the cassette's shoe would remove one more part per cassette and allow a centred seating switch.
  The shoe stays for now for its plug-in feel and because it shows which way round the cassette goes.
- Pegs on the tray that enter the cassette put the part that wears or snaps on the most expensive print.
- A tongue on the cassette's front edge prints without a separate part but fills a finger bay and changes the look.
- Clamping the jack between the tray and the cover needs supports inside the cover.
- Rigid stops on the floor itself would stand below its build face.
