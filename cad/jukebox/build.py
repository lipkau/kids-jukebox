"""Export every printed part and render the views: `uv run python -m jukebox.build [out_dir]`.

A colour printed into another part is exported on its own as `<part>-<colour region>.stl`: load
it into the slicer together with its part, as one object, and give it its filament.
"""

import sys
from dataclasses import replace
from pathlib import Path

from build123d import Compound, Pos, Rot, export_step, export_stl

from .assembly import CASSETTE, Item, assemble
from .dims import DIMS
from .render import render


def _opened(items: list[Item]) -> list[Item]:
    """The cassette's shell from behind, and its back turned over beside it, tag in its ring."""
    d = DIMS
    turn = Pos(2 * d.cassette_x + d.cassette_width + 15, 2 * d.cassette_back_y, 0) * Rot(0, 0, 180)
    shell = [i for i in items if i.name in {"cassette", "cassette_face"}]
    back = [replace(i, shape=turn * i.shape) for i in items if i.name in {"cassette_back", "tag"}]
    return shell + back


def main(out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    items = assemble(DIMS)
    printed = [i for i in items if i.printed or i.name == "picture"]
    outside = [i for i in printed if i.outside]
    tape = [i for i in printed if i.name in CASSETTE]
    render(tape, out / "cassette.png", 14, -112, "Picture cassette")
    render(_opened(items), out / "cassette_open.png", 30, 70, "The cassette open: shell and back")
    render(outside, out / "loaded.png", 20, -114, "Cassette player")
    empty = [i for i in items if i.name not in CASSETTE]
    render(empty, out / "front.png", 12, -78, "Empty player")
    render(outside, out / "back.png", 26, 120, "Back")
    render(
        items,
        out / "section.png",
        8,
        180,
        "Section through the tag, from the left",
        cut_x=DIMS.cassette_x,
    )
    render(
        items,
        out / "keys.png",
        8,
        180,
        "Section through the Play key, from the left",
        cut_x=DIMS.deck_x,
    )
    lift = {"key_plate": (0, 0, 40), "key_symbols": (0, 0, 40), "key_spacer": (0, 0, 20)}
    explode = {
        "sole": (0, 0, -30),
        **lift,
        "handle": (0, 30, 45),
        "front": (0, -60, 25),
        "bezel": (0, -60, 25),
        "speaker": (0, -60, 25),
        "speaker_ring": (0, -60, 25),
        "body": (0, 60, 40),
        "weight_lid": (0, 0, 15),
        **dict.fromkeys(CASSETTE, (0, -30, 140)),
    }
    render(items, out / "exploded.png", 25, -55, "Exploded", offsets=explode)
    inside = [i for i in items if not i.outside or i.name in ("base", "key_plate", "key_symbols")]
    render([i for i in inside if i.name != "tag"], out / "inside.png", 36, 118, "Without the shell")

    for item in items:
        if not item.printed:
            continue
        name = f"{item.fused_to}-{item.name}" if item.fused_to else item.name
        export_stl(item.shape, str(out / f"{name}.stl"))
        export_step(item.shape, str(out / f"{name}.step"))
    export_step(Compound(children=[i.shape for i in items]), str(out / "assembly.step"))


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("out"))
