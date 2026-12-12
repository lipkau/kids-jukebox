# ADR 0001: Playback through Home Assistant and Music Assistant

Status: accepted, 2026-12-12

## Decision

The box has no speaker and plays nothing itself. ESPHome reports tag scans, tag removals and button
presses to Home Assistant. A Home Assistant automation looks up the card and plays its content on a
speaker through Music Assistant.

## Why

The house already has speakers in Home Assistant, and Music Assistant plays Spotify, local files and
radio on any of them with one action. Playlists give **Next** for free, and Music Assistant keeps
audiobook positions. The box stays a cheap, simple remote.

## Alternatives

- **Local playback** (SD card, DAC and speaker in the box), as radio-gaga does. Works without the
  network, but needs an amplifier, a speaker and a file library on the card, and the sound is only as
  good as a small box allows.
- **The box calls the speaker directly.** Ties the firmware to one speaker brand and duplicates what
  Music Assistant does.
- **The Home Assistant Spotify integration.** Only Spotify Connect speakers, needs Premium, no local
  files.
