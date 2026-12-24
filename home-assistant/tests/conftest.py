"""Runs the blueprint in a real Home Assistant, with a speaker that imitates Music Assistant."""

import asyncio
import json
import logging
import shutil
from collections.abc import AsyncIterator, Awaitable, Callable
from datetime import timedelta
from itertools import count
from pathlib import Path
from unittest.mock import Mock

import pytest
from homeassistant import bootstrap, loader
from homeassistant.components import media_player
from homeassistant.components.media_player import (
    MediaPlayerDeviceClass,
    MediaPlayerEntity,
    MediaPlayerEntityFeature,
    MediaPlayerState,
)
from homeassistant.components.music_assistant.services import async_setup_services
from homeassistant.config_entries import ConfigEntries
from homeassistant.core import CoreState, HomeAssistant
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.entity_platform import EntityPlatform
from homeassistant.setup import async_setup_component

BLUEPRINT = Path(__file__).parent.parent / "cassette_player.yaml"

CASSETTE = "sensor.cassette"
KEYS = {key: f"binary_sensor.{key}" for key in ("previous", "play", "next")}
MEMORY = "input_text.memory"

BEDTIME = "04-A1-B2-C3-D4-E5-F6"
STORY = "04-0A-0B-0C-0D-0E-0F"
DIGITS = "12-34-56-78"
CASSETTES = [
    {"name": "Bedtime", "uid": BEDTIME, "media_type": "playlist", "media_id": "Bedtime"},
    # Typed by hand, without separators and in lower case.
    {"name": "Story", "uid": "040a0b0c0d0e0f", "media_type": "audiobook", "media_id": "Story"},
    {"name": "Digits", "uid": DIGITS, "media_type": "album", "media_id": "Digits"},
]


class Speaker(MediaPlayerEntity):
    """A Music Assistant player: a queue that keeps its place, and a log of the commands."""

    _attr_should_poll = False
    _attr_device_class = MediaPlayerDeviceClass.SPEAKER
    _attr_supported_features = (
        MediaPlayerEntityFeature.PLAY
        | MediaPlayerEntityFeature.PAUSE
        | MediaPlayerEntityFeature.NEXT_TRACK
        | MediaPlayerEntityFeature.PREVIOUS_TRACK
        | MediaPlayerEntityFeature.VOLUME_SET
        | MediaPlayerEntityFeature.PLAY_MEDIA
    )
    _item_ids = count()

    def __init__(self) -> None:
        self.entity_id = "media_player.speaker"
        self._attr_state = MediaPlayerState.IDLE
        self._attr_volume_level = 0.2
        self.log: list[str] = []
        self.queue: list[str] = []
        self.line_in = False
        self.may_start = asyncio.Event()
        self.may_start.set()

    def set_state(self, state: MediaPlayerState) -> None:
        self._attr_state = state
        self.async_write_ha_state()

    def load(self, title: str) -> None:
        """Replace the queue, as this automation or anyone else in the house can."""
        self.queue = [f"{title}-{next(self._item_ids)}" for _ in range(3)]
        self.line_in = False
        self.set_state(MediaPlayerState.PLAYING)

    async def async_media_play(self) -> None:
        self.log.append("resume")
        self.set_state(MediaPlayerState.PLAYING)

    async def async_media_pause(self) -> None:
        self.log.append("pause")
        self.set_state(MediaPlayerState.PAUSED)

    async def async_media_next_track(self) -> None:
        self.log.append("next")
        self.set_state(MediaPlayerState.PLAYING)

    async def async_media_previous_track(self) -> None:
        self.log.append("previous")
        self.set_state(MediaPlayerState.PLAYING)

    async def async_set_volume_level(self, volume: float) -> None:
        self.log.append(f"volume {volume}")
        self._attr_volume_level = volume
        self.async_write_ha_state()

    async def _async_handle_play_media(
        self, media_id: list[str], media_type: str, enqueue: str, shuffle: bool
    ) -> None:
        assert (enqueue, shuffle) == ("replace", False)
        await self.may_start.wait()
        self.log.append(f"start {media_type} {media_id[0]}")
        self.load(media_id[0])

    async def _async_handle_get_queue(self, limit: int, offset: int) -> dict:
        if self.line_in:
            raise HomeAssistantError("No active queue found")
        return {"queue_items": [{"queue_item_id": item} for item in self.queue[:limit]]}


class Player:
    """The box on the shelf, as Home Assistant sees it through ESPHome."""

    def __init__(self, hass: HomeAssistant, speaker: Speaker) -> None:
        self.hass = hass
        self.speaker = speaker

    async def cassette(self, state: str) -> None:
        self.hass.states.async_set(CASSETTE, state)
        await self.hass.async_block_till_done()

    async def press(self, key: str) -> None:
        self.press_without_waiting(key)
        await self.hass.async_block_till_done()

    def press_without_waiting(self, key: str) -> None:
        self.hass.states.async_set(KEYS[key], "on")
        self.hass.states.async_set(KEYS[key], "off")

    async def remap(self, cassettes: list[dict]) -> None:
        """Edit the list of cassettes, as a parent does in the automation editor."""
        path = Path(self.hass.config.path("configuration.yaml"))
        config = json.loads(path.read_text())
        config["automation"][0]["use_blueprint"]["input"]["cassettes"] = cassettes
        path.write_text(json.dumps(config))
        await self.hass.services.async_call("automation", "reload", blocking=True)
        await self.hass.async_block_till_done()

    def log(self) -> list[str]:
        """Return what the speaker was told since the last call."""
        log, self.speaker.log = self.speaker.log, []
        return log


type SetUp = Callable[..., Awaitable[Player]]


@pytest.fixture
async def set_up(tmp_path: Path) -> AsyncIterator[SetUp]:
    started: list[HomeAssistant] = []

    async def set_up(**inputs: object) -> Player:
        blueprints = tmp_path / "blueprints" / "automation"
        blueprints.mkdir(parents=True)
        shutil.copy(BLUEPRINT, blueprints)

        hass = HomeAssistant(str(tmp_path))
        started.append(hass)
        hass.config.skip_pip = True
        hass.config_entries = ConfigEntries(hass, {})
        loader.async_setup(hass)
        await bootstrap.async_load_base_functionality(hass)
        hass.set_state(CoreState.running)

        # The media player component only needs the web server for artwork.
        hass.http = Mock()
        assert await media_player.async_setup(hass, {})
        hass.config.components.add("media_player")
        # The integration's own action schemas, so that a change to them fails here.
        async_setup_services(hass)
        platform = EntityPlatform(
            hass=hass,
            logger=logging.getLogger(__name__),
            domain="media_player",
            platform_name="music_assistant",
            platform=None,
            scan_interval=timedelta(minutes=1),
            entity_namespace=None,
        )
        speaker = Speaker()
        await platform.async_add_entities([speaker])

        hass.states.async_set(CASSETTE, "")
        for key in KEYS.values():
            hass.states.async_set(key, "off")
        assert await async_setup_component(hass, "persistent_notification", {})
        assert await async_setup_component(hass, "input_text", {"input_text": {"memory": {}}})
        config = {
            "alias": "Cassette player",
            "use_blueprint": {
                "path": BLUEPRINT.name,
                "input": {
                    "cassette_sensor": CASSETTE,
                    "previous_key": KEYS["previous"],
                    "play_key": KEYS["play"],
                    "next_key": KEYS["next"],
                    "speaker": speaker.entity_id,
                    "memory": MEMORY,
                    "cassettes": CASSETTES,
                    **inputs,
                },
            },
        }
        # YAML is a superset of JSON. Only a reload reads the file.
        (tmp_path / "configuration.yaml").write_text(json.dumps({"automation": [config]}))
        assert await async_setup_component(hass, "automation", {"automation": [config]})
        await hass.async_block_till_done()
        # An invalid blueprint leaves the automation "unavailable".
        assert hass.states.get("automation.cassette_player").state == "on"
        return Player(hass, speaker)

    yield set_up
    for hass in started:
        await hass.async_stop(force=True)
