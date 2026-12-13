"""Export every printed part and render the views: `uv run python -m jukebox.build [out_dir]`."""

import sys
from pathlib import Path

from build123d import Compound, export_step, export_stl

from .assembly import assemble
from .dims import DIMS
from .render import render


def main(out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    items = assemble(DIMS)
    printed = [i for i in items if i.printed or i.name == "picture"]
    tape = [i for i in printed if i.name in {"cassette", "cassette_back", "picture"}]
    render(tape, out / "cassette.png", 16, -115, "Picture cassette")
    render(printed, out / "loaded.png", 18, -112, "Cassette player")
    render([i for i in printed if i not in tape], out / "front.png", 12, -78, "Empty player")
    render(printed, out / "back.png", 28, 118, "Back")
    render(
        items,
        out / "section.png",
        8,
        180,
        "Section through the tag, from the left",
        cut_x=DIMS.cassette_x,
    )
    explode = {
        "sole": (0, 0, -30),
        "key_bed": (0, -45, 25),
        "key_plate": (0, 0, 40),
        "key_spacer": (0, 0, 20),
        "front": (0, -55, 20),
        "body": (0, 60, 40),
        "weight_lid": (0, 0, 15),
        "cable_clamp": (0, 0, 15),
        **{i.name: (0, -30, 130) for i in tape},
        "tag": (0, -30, 130),
    }
    render(items, out / "exploded.png", 25, -55, "Exploded", offsets=explode)
    inside = [
        i for i in items if (not i.outside and i.name != "tag") or i.name in ("base", "key_plate")
    ]
    render(inside, out / "inside.png", 36, 118, "Without the shell")

    for item in items:
        if item.printed:
            export_stl(item.shape, str(out / f"{item.name}.stl"))
            export_step(item.shape, str(out / f"{item.name}.step"))
    export_step(Compound(children=[i.shape for i in items]), str(out / "assembly.step"))


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("out"))
