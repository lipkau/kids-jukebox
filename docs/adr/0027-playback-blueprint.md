# ADR 0027 · A blueprint that recognises its title in the speaker's queue

Status: accepted, 2026-12-24

## Decision

The playback rules are one Home Assistant automation blueprint.
When a title starts, the automation stores the title and the ID of the first item in the speaker's Music Assistant queue in a text helper.
Music Assistant gives every item it loads a new ID.
If the queue still starts with the stored one, the title is still on the speaker: Play resumes it, and removing the cassette pauses it.

## Why

The speaker is shared.
A plain `media_play` the next morning would resume whatever the parents played last, and removing a cassette would stop their music.
Music Assistant already keeps the position in its queue, so nothing here has to store it.

A parent sets up the blueprint and its cassettes in the Home Assistant interface.
The list has a form with fields, because [mapping cards in a spreadsheet broke on typos](../prior-art.md).

## Alternatives

- **Remember only the tag ID.** Resumes the wrong music as soon as someone else has used the speaker.
- **Compare the track that is playing.** Changes with every track, and other people can play the same one.
- **Store the track and position, and seek to them.** Survives other music on the speaker, but duplicates Music Assistant's queue and has to be updated all the time.
- **A YAML package.** Needs file access to Home Assistant for every new cassette, and one copy per player.
