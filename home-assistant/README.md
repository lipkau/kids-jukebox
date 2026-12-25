# Playback in Home Assistant

`cassette_player.yaml` is an automation blueprint.
It plays the title of the loaded cassette on a Music Assistant speaker and follows the playback table in the [design brief](../docs/design-brief.md#playback).

## Set up

You need the Music Assistant integration and a player whose firmware gives Home Assistant four entities:

- a sensor with the tag ID of the loaded cassette, empty without one;
- a binary sensor for each of the Previous, Play/Pause and Next keys, on while the key is pressed.

1. Create a **Text** helper under **Settings > Devices & services > Helpers** and leave its maximum length at the default.
   The automation keeps the title on the speaker there.
   Use one helper per player.
2. [Import the blueprint](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Flipkau%2Fkids-jukebox%2Fblob%2Fmain%2Fhome-assistant%2Fcassette_player.yaml) and create an automation from it.
3. Choose the entities, the speaker, the helper and the volume limit.
4. Turn off the speaker's **Autoplay** switch if the music should stop at the end of a title.
   Music Assistant turns it on by default and then goes on with other music.

## Add a cassette

1. Load the new cassette.
   A notification shows its tag ID.
2. Open the automation and add an entry under **Cassettes** with that tag ID.
   The title is a name from the Music Assistant library or a URI, which also works when two titles share a name.

To reuse a cassette, change its entry.
Fill in **Unknown cassette** to be told on a phone instead: the variable `uid` holds the tag ID.

## What to expect

- Play resumes a title as long as nobody has played anything else on the speaker.
  After that, a playlist starts at its first track, and Music Assistant resumes an audiobook where it stopped.
- The player only controls its own title.
  Taking the cassette out doesn't pause music that somebody else started.
  A parent can resume the title in an app without its cassette, from a minute after it was taken out.
- The volume limit applies while a cassette plays, also to a volume set in an app or on the speaker.
- Music Assistant's Previous restarts a track that has played for more than a few seconds.
  A second press goes to the track before it.

## Change the blueprint

The tests run the blueprint in Home Assistant itself, with a speaker that imitates Music Assistant.
They need [uv](https://docs.astral.sh/uv/):

```sh
cd home-assistant
uv run ruff check .
uv run ruff format --check .
uv run pytest
```
