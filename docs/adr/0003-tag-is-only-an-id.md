# ADR 0003: The tag is only an ID

Status: accepted, 2026-12-12

## Decision

The box sends the tag's UID. Home Assistant maps UIDs to content. Nothing is written to the tags.

## Why

Reassigning a card is an edit in Home Assistant, not a trip with a phone app. Any blank NTAG works,
and the firmware never changes when the library grows.

## Alternatives

- **Write the content URI onto the tag (NDEF).** The card carries its own meaning and needs no
  mapping, but every change means rewriting the tag, and the firmware must parse NDEF.
- **Mapping in the firmware**, as radio-gaga does. Needs a setup mode on the device and a firmware
  change or web page per new card.
