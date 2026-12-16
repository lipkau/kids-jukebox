# ADR 0011 · Separate cassette selection from playback

Status: accepted for prototype comparison, 2026-12-16

## Decision

Inserting a cassette selects it. Play/Pause controls playback. Removal pauses the speaker after
a short debounce. Previous and Next remain separate keys.

## Why

A reader can see the tag while a child is still positioning the cassette. Waiting for Play lets
her handle it without starting music and pause without taking it out.

## Alternatives

The original card sketch starts on insertion and pauses only on removal. This saves one key but
makes a deliberate pause require handling the card. Starting on insertion with a separate pause
key still lets a passing tag start playback.
