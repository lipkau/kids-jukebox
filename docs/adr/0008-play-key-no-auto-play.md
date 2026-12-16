# ADR 0008: A Play key; a cassette going in only loads it

Status: accepted, 2026-12-13

## Decision

The box gets a third key, **Play/Pause**, between **Previous** and **Next**. Putting a cassette in
loads its title and lights the Play key; the music starts when she presses it. Taking the cassette
out still pauses, and the same cassette back still continues, after a press of Play.

## Why

The owner asked for it. A cassette player that starts by itself does not behave like one: on a
tape deck you load the tape, then press Play. She also gets a way to pause without pulling the
cassette, and can put a cassette in to look at it without starting anything. The status light
moves into the Play key, so the one light she sees says "press me".

The cost is one more key and switch, and one more step before the music: a two-year-old who has
learnt "in means music" has to learn "in, then Play".

## Alternatives

- **Start on insert, no Play key** (the Toniebox way, and this brief until now). One step fewer,
  but no pause short of taking the cassette out.
- **Start on insert, plus a Pause key.** Pause without pulling the cassette, but still not how a
  tape deck works, and the key would do nothing until something plays.
- **Start on insert after a delay.** Gives time to change her mind, but invisible, and a wait is
  hard to explain to a two-year-old.
