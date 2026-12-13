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
    for item in items:
        if item.printed:
            export_stl(item.shape, str(out / f"{item.name}.stl"))
            export_step(item.shape, str(out / f"{item.name}.step"))
    export_step(Compound(children=[i.shape for i in items]), str(out / "assembly.step"))

    printed = [i for i in items if i.printed or i.name == "card"]
    render(printed, out / "front.png", 22, -62, "Front")
    render(printed, out / "back.png", 28, 118, "Back")
    render(
        items, out / "section.png", 8, 180, "Section through the middle, from the left", cut_x=0.0
    )
    explode = {
        "sole": (0, 0, -30),
        "key_bed": (0, -45, 25),
        "key_plate": (0, 0, 40),
        "key_spacer": (0, 0, 20),
        "front": (0, 0, 70),
        "body": (0, 60, 40),
        "weight_lid": (0, 0, 15),
        "cable_clamp": (0, 0, 15),
        "card": (0, 0, 130),
    }
    render(items, out / "exploded.png", 25, -55, "Exploded", offsets=explode)
    inside = [i for i in items if not i.outside or i.name in ("base", "key_plate")]
    render(inside, out / "inside.png", 40, -50, "Without the shell")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("out"))
