# Shared design brief

A two-year-old chooses music by the picture on a cassette. She can load it, feel when it seats,
press a key and take it out again without a parent holding the player steady. A parent maintains
the library and chooses the speaker. The box is a screen-free remote for Home Assistant.

Use these requirements to compare prototypes. Each concept documents its own dimensions, parts,
print orientations, assembly and test results. The [first sketch](concept-a-cassette-player.md)
records the earlier card-based design.

## Playback

| Action                             | Expected result                                                                              |
| ---------------------------------- | -------------------------------------------------------------------------------------------- |
| Insert a known cassette            | Select its title and wait for Play.                                                          |
| Press Play/Pause                   | Start or resume the selected title, or pause it if playing.                                  |
| Press Previous or Next             | Move one track in the indicated direction.                                                   |
| Remove the cassette                | Pause playback. Ignore a brief loss of the tag while it wobbles.                             |
| Return the same cassette           | Play resumes from the saved position, even the next morning.                                 |
| Change cassettes                   | Play starts a different playlist at track one or resumes an audiobook at its saved position. |
| Insert an unknown cassette         | Keep playback stopped and notify the parent with the tag ID.                                 |
| Press a key with no title selected | Leave the speaker alone.                                                                     |

Home Assistant sets and limits volume. There is no volume control on the player.
[ADR 0011](adr/0011-explicit-play.md) explains why loading and playing are separate actions.

## Cassette and controls

- Use the visual cues of a retro cassette player. A thick edge makes orientation easy to feel.
  Check that an upside-down cassette cannot be mistaken for a seated one or get stuck.
- Give positive tactile feedback at the end of insertion. A child should be able to lift the
  cassette without lifting the player. Keep fingers clear of pinch points.
- The picture identifies the title at a glance. A parent can reassign the cassette by replacing
  the artwork and changing its mapping. The NFC tag stays enclosed throughout a label change.
  See [ADR 0012](adr/0012-reusable-media.md).
- Give Previous, Play/Pause and Next large, distinct shapes or symbols. A press at the centre,
  edge or corner must register once. Check return, adjacent keys, long holds and rolling presses.
- Design for frequent use. Record which parts wear, how to replace them and whether service
  disturbs the electronics. A worn contact or catch should not cost a new case or cassette.

## Electronics and power

- An ESP32 running ESPHome reports the current tag ID, removal and each key to Home Assistant.
  Use an ESPHome-supported NFC reader with removal detection. Tune the removal delay on the bench.
- Keep the tag close and parallel to the reader. Check reception through the printed walls with
  all hardware in place. Test a hovering tag, a reversed cassette and a quick swap as well as a
  seated cassette.
- Use one digital input per key, avoid boot strapping pins and debounce each input. A parent maps
  the UID of an NTAG213 or NTAG215 to a title in Home Assistant. Music Assistant plays it on the
  chosen speaker. See [ADR 0001](adr/0001-playback-through-home-assistant.md) and
  [ADR 0003](adr/0003-tag-is-only-an-id.md).
- Use a regulated external 5 V supply with a centre-positive 5.5 × 2.1 mm barrel plug. Document
  the matching jack and insertion depth. Keep the player connected and battery-free.
  See [ADR 0013](adr/0013-external-power.md).
- Restrain the boards, switches, socket and insulated wiring inside. Route cable loads into
  the enclosure and keep the cord out of reach. Keep mains voltage outside the player.

## Printer and files

| Item                  | Design input                                                                                                                         |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| Process               | Fused deposition modelling (FDM)                                                                                                     |
| Nozzle                | 0.4 mm                                                                                                                               |
| Starting layer height | 0.2 mm, including the first layer when using a height-based pause                                                                    |
| Starting materials    | PETG for rigid parts and TPU where grip or flex is needed                                                                            |
| Build area            | Report the largest part in print orientation and allow for any skirt or brim. The printer model and usable bed size are unspecified. |

Check sliding fits, bridges, first-layer expansion and insert bores on the intended machine.
Slice a representative part before printing a set. Record any manual stops in millimetres and
check the first layer above each insert in the slicer. Recheck the tag after the print cools.

Keep dimensions and clearances in [build123d](adr/0005-cad-as-code-with-build123d.md).
Supply editable STEP geometry, bed-oriented STLs, assembly views and tests for measurable fits.

## Prototype checks

Treat prototypes as adult test pieces. A CAD fit check cannot establish safe use by a child.

1. Check for sharp edges, trapping gaps, exposed screws and accessible tags. Check again after
   drops, twisting, pulling and chewing loads. Screen every reachable or detached piece with a
   [small-parts cylinder](https://www.cpsc.gov/FAQ/Small-Parts-and-Choking-Hazard-Labeling-FAQs)
   (approximately 31.7 mm across and 57 mm deep). Reject anything that fits inside. Avoid
   [loose magnets](https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Magnets).
2. On the intended surface, try one-handed loading, removal and off-centre key presses. Check for
   sliding and tipping. Pull and twist the cable and inspect the socket, case and wire restraints.
3. Measure key force and travel at the centre, edges and corners. Measure seating and extraction
   forces. Repeat after cycling the keys, changing cassettes and replacing artwork. Record missed
   or repeated commands, force drift, damage and loosened parts.
4. Verify the playback table with real tags and a speaker. Check power polarity, regulator
   temperature and reliable Wi-Fi and NFC operation together.
