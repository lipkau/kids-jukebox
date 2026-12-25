"""The playback table of docs/design-brief.md."""

import asyncio
import time

import pytest
from conftest import BEDTIME, CASSETTE, DIGITS, STORY, SetUp
from homeassistant.components import persistent_notification
from homeassistant.components.media_player import MediaPlayerState

UNKNOWN = "04-FF-FF-FF-FF-FF-FF"


async def test_a_cassette_waits_for_play(set_up: SetUp) -> None:
    player = await set_up()
    await player.cassette(BEDTIME)
    assert player.log() == []
    await player.press("play")
    assert player.log() == ["start playlist Bedtime"]


async def test_play_pauses_and_resumes(set_up: SetUp) -> None:
    player = await set_up()
    await player.cassette(BEDTIME)
    for _ in range(3):
        await player.press("play")
    assert player.log() == ["start playlist Bedtime", "pause", "resume"]


@pytest.mark.parametrize("key", ["previous", "next"])
async def test_track_keys_change_the_track(set_up: SetUp, key: str) -> None:
    player = await set_up()
    await player.cassette(BEDTIME)
    await player.press(key)
    assert player.log() == [], "nothing of this cassette is on the speaker yet"
    await player.press("play")
    await player.press(key)
    assert player.log() == ["start playlist Bedtime", key]


async def test_the_same_cassette_resumes_the_next_morning(set_up: SetUp) -> None:
    player = await set_up()
    await player.cassette(BEDTIME)
    await player.press("play")
    await player.cassette("")
    assert player.log() == ["start playlist Bedtime", "pause"]
    player.speaker.set_state(MediaPlayerState.OFF)
    await player.cassette(BEDTIME)
    assert player.log() == []
    await player.press("play")
    assert player.log()[-1] == "resume"


async def test_another_cassette_starts_its_own_title(set_up: SetUp) -> None:
    player = await set_up()
    await player.cassette(BEDTIME)
    await player.press("play")
    # Swapped so fast that the reader never reported an empty slot.
    await player.cassette(STORY)
    assert player.log() == ["start playlist Bedtime", "pause"]
    await player.press("next")
    assert player.log() == []
    await player.press("play")
    assert player.log() == ["start audiobook Story"]


async def test_a_remapped_cassette_starts_its_new_title(set_up: SetUp) -> None:
    player = await set_up()
    await player.cassette(BEDTIME)
    await player.press("play")
    await player.press("play")
    await player.remap(
        [{"name": "Songs", "uid": BEDTIME, "media_type": "playlist", "media_id": "Songs"}]
    )
    await player.press("play")
    assert player.log() == ["start playlist Bedtime", "pause", "start playlist Songs"]


async def test_a_tag_id_of_only_digits(set_up: SetUp) -> None:
    player = await set_up()
    await player.cassette(DIGITS)
    await player.press("play")
    await player.press("play")
    assert player.log() == ["start album Digits", "pause"]


async def test_an_unknown_cassette_stops_playback_and_tells_the_parent(set_up: SetUp) -> None:
    player = await set_up()
    await player.cassette(BEDTIME)
    await player.press("play")
    await player.cassette(UNKNOWN)
    await player.press("play")
    assert player.log() == ["start playlist Bedtime", "pause"]
    (notification,) = persistent_notification._async_get_or_create_notifications(
        player.hass
    ).values()
    assert UNKNOWN in notification["message"]


async def test_keys_without_a_cassette_do_nothing(set_up: SetUp) -> None:
    player = await set_up()
    player.speaker.load("Jazz")
    for key in ("previous", "play", "next"):
        await player.press(key)
    assert player.log() == []


async def test_somebody_elses_music_is_left_alone(set_up: SetUp) -> None:
    player = await set_up()
    await player.cassette(BEDTIME)
    await player.press("play")
    player.log()
    player.speaker.load("Jazz")
    player.speaker._attr_volume_level = 0.9
    player.speaker.async_write_ha_state()
    await player.press("next")
    await player.cassette("")
    assert player.log() == []

    # The queue no longer holds the title, so there is nothing to resume.
    await player.cassette(BEDTIME)
    await player.press("play")
    assert player.log() == ["volume 0.4", "start playlist Bedtime"]


async def test_play_takes_over_from_a_source_without_a_queue(set_up: SetUp) -> None:
    player = await set_up()
    player.speaker.line_in = True
    await player.cassette(BEDTIME)
    await player.press("play")
    assert player.log() == ["start playlist Bedtime"]


async def test_the_volume_stays_below_the_limit(set_up: SetUp) -> None:
    player = await set_up(max_volume=30)
    await player.cassette(BEDTIME)
    await player.speaker.async_set_volume_level(0.8)
    await player.hass.async_block_till_done()
    await player.press("play")
    assert player.log() == ["volume 0.8", "volume 0.3", "start playlist Bedtime"]
    await player.speaker.async_set_volume_level(0.5)
    await player.hass.async_block_till_done()
    assert player.log() == ["volume 0.5", "volume 0.3"]


async def test_a_player_that_goes_offline_keeps_playing(set_up: SetUp) -> None:
    player = await set_up()
    await player.cassette(BEDTIME)
    await player.press("play")
    await player.cassette("unavailable")
    await player.cassette(BEDTIME)
    assert player.log() == ["start playlist Bedtime"]
    # Taken out while the player was offline.
    await player.cassette("unavailable")
    await player.cassette("unknown")
    assert player.log() == ["pause"]


async def test_impatient_presses_do_not_pause_the_title_again(set_up: SetUp) -> None:
    player = await set_up()
    await player.cassette(BEDTIME)
    player.speaker.may_start.clear()
    for _ in range(4):
        player.press_without_waiting("play")
        await asyncio.sleep(0.01)
    player.speaker.may_start.set()
    await player.hass.async_block_till_done()
    assert player.log() == ["start playlist Bedtime"]
    await player.press("play")
    assert player.log() == ["pause"]


async def test_taking_the_cassette_out_while_it_starts(set_up: SetUp) -> None:
    player = await set_up()
    await player.cassette(BEDTIME)
    player.speaker.may_start.clear()
    player.press_without_waiting("play")
    await asyncio.sleep(0.01)
    player.hass.states.async_set("sensor.cassette", "")
    await asyncio.sleep(0.01)
    player.speaker.may_start.set()
    await player.hass.async_block_till_done()
    assert player.log() == ["start playlist Bedtime", "pause"]


async def test_taking_the_cassette_out_between_two_tracks(set_up: SetUp) -> None:
    player = await set_up()
    await player.cassette(BEDTIME)
    await player.press("play")
    await player.press("next")
    # Many speakers stop for a moment while they load the next track.
    player.speaker.set_state(MediaPlayerState.IDLE)
    await player.cassette("")
    player.speaker.set_state(MediaPlayerState.PLAYING)
    await player.hass.async_block_till_done()
    assert player.log() == ["start playlist Bedtime", "next", "pause"]


async def test_taking_the_cassette_out_while_music_assistant_is_offline(set_up: SetUp) -> None:
    player = await set_up()
    await player.cassette(BEDTIME)
    await player.press("play")
    player.speaker._attr_available = False
    player.speaker.async_write_ha_state()
    await player.cassette("")
    player.speaker._attr_available = True
    player.speaker.async_write_ha_state()
    await player.hass.async_block_till_done()
    assert player.log() == ["start playlist Bedtime", "pause"]


async def test_a_parent_can_resume_the_title_without_its_cassette(set_up: SetUp) -> None:
    player = await set_up()
    await player.cassette(BEDTIME)
    await player.press("play")
    player.hass.states.async_set(CASSETTE, "", timestamp=time.time() - 61)
    await player.hass.async_block_till_done()
    player.speaker.set_state(MediaPlayerState.PLAYING)
    await player.hass.async_block_till_done()
    assert player.log() == ["start playlist Bedtime", "pause"]


async def test_a_title_resumed_in_an_app_stays_below_the_volume_limit(set_up: SetUp) -> None:
    player = await set_up()
    await player.cassette(BEDTIME)
    await player.press("play")
    await player.press("play")
    await player.speaker.async_set_volume_level(0.9)
    await player.hass.async_block_till_done()
    player.log()
    player.speaker.set_state(MediaPlayerState.PLAYING)
    await player.hass.async_block_till_done()
    assert player.log() == ["volume 0.4"]
