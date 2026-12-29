# ADR 0037 · Screw-clamped seat frame instead of the drop-in plate

Status: Concept B bench prototype, 2026-12-29.
Supersedes the retention portion of [0035](0035-seat-switch-plug-cap.md);
the plug-cap column and its stroke stop remain in force.

## Decision

The seat switch was retained by a drop-in plate between two open tray rails
and two hanging floor guides. That sandwich located the plate but never
preloaded it: the plate could rattle, and the switch had only its snap into
the plate bore. The owner asked for the key_deck approach instead: the
switch screwed down, from inside, with nothing visible outside.

The tray socket (`seat.socket`) is now a solid shelf block: its top face
seats the switch flange, its 14.1 mm bore centres the body, and two bosses
carry heat-set inserts (4.0 x 5.7 mm) for the frame screws. A new
`seat_frame` plate traps the flange between shelf and frame; two M3x8
countersunk screws pull it onto the bosses. The floor guides rise to
plate_z + 2.8 to clear the frame and double as its pop-out stop.

Service: the screws are reached from above with the floor lifted off; the
frame lifts off and the switch comes out upwards - its 15.6 mm flange is
wider than the 14.1 mm bore and the tray closes the bottom, so it cannot
drop downwards. The soldered leads leave through the lead channel cut
towards the keys and are freed there before the switch is lifted out.
No glue, no snap fit that creeps in PETG.

## Alternatives

- Keeping the drop-in plate and adding screws from below: no material under
  the seat for screw heads; rejected.
- Snap-fit frame with cantilever hooks: PETG creeps under permanent bend;
  rejected in favour of screws, matching the key_deck precedent.
- Moving the reader board to free the rear collar wall: changes coil
  coupling; unrelated to this fix (see ADR 0036).

## Consequences

- Part list: `seat_shoe_plate` becomes `seat_frame` (same tool, same colour).
- Hardware: two M3x8 countersunk screws and two heat-set inserts per player.
- The guides no longer trap a plate; their stated function is travel limiting
  and frame pop-out stopping.
