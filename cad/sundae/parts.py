"""One row per printed part: display colour, INDX tools and how it lies on the bed."""

from dataclasses import dataclass

from .dims import SIZE

TPU_TOOL = 5


@dataclass(frozen=True)
class Print:
    colour: str
    # One tool per volume. Keys have a cap and a symbol, every other part one.
    tools: tuple[int, ...]
    # Printed upside down from its place in the assembly.
    flipped: bool = False

    @property
    def material(self):
        return "TPU" if TPU_TOOL in self.tools else "PETG"


PRINTS = {
    "tray": Print("#12666B", (2,)),
    "cover": Print("#FFF1D2", (4,), flipped=True),
    "surround": Print("#14434A", (TPU_TOOL,)),
    "previous": Print("#FBB633", (1, 2)),
    "play_pause": Print("#EF5035", (3, 4)),
    "next": Print("#FBB633", (1, 2)),
    "cassette": Print("#EF5035", (3,), flipped=True),
    "frame": Print("#EF5035", (3,), flipped=True),
    "floor": Print("#14434A", (2,), flipped=True),
    "esp_clamp": Print("#92A5A9", (4,)),
    "jack_bridge": Print("#92A5A9", (4,), flipped=True),
    "card_wiper": Print("#232323", (TPU_TOOL,), flipped=True),
    "card_pusher": Print("#12666B", (2,)),
    **{f"{name}_plate": Print("#E1B059", (1,)) for name in SIZE.keys},
    **{f"{name}_stop": Print("#66B9B0", (2,)) for name in SIZE.keys},
}
# Alternatives print in place of the part they are named after.
SMALL_HOLE_TRAY = "tray-for-3mm-reader-holes"
VARIANTS = {SMALL_HOLE_TRAY: "tray"}
KEY_TOOLS = {name: p.tools for name, p in PRINTS.items() if len(p.tools) > 1}
COLOURS = {
    **{name: p.colour for name, p in PRINTS.items()},
    "clear_lens": "#BACDD0",
    "paper_label": "#FFF1D2",
    "controller": "#184438",
    "reader": "#C32B20",
    "sticker": "#EBBD69",
}


def tool(name):
    """The single INDX tool of a one-material part or variant."""
    (only,) = PRINTS[VARIANTS.get(name, name)].tools
    return only
