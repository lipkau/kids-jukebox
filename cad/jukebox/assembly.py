"""The whole player: printed parts and bought parts, in place, in their colours."""

from collections.abc import Callable
from dataclasses import dataclass

from build123d import Part

from . import cassette, parts, vitamins
from .dims import Dims

BLUE = "#2459db"
CREAM = "#fff3dc"
NAVY = "#18307a"
RED = "#e5432f"
CLEAR = "#f4f1ea"  # translucent PETG
GREY = "#9a9a9a"


@dataclass(frozen=True)
class Item:
    name: str
    shape: Part
    color: str
    printed: bool = False
    # She can touch it with the box closed.
    outside: bool = False
    metal: bool = False
    # A colour printed as part of another part, not a part of its own.
    fused_to: str | None = None


# Printed parts: what each is made by, its colour, and whether she can reach it.
PRINTED: dict[str, tuple[Callable[[Dims], Part], str, bool]] = {
    "front": (parts.front, BLUE, True),
    "body": (parts.body, BLUE, True),
    "handle": (parts.handle, CREAM, True),
    "base": (parts.base, BLUE, True),
    "sole": (parts.sole, "#3b3b3b", True),
    "key_plate": (parts.key_plate, CLEAR, True),
    "cassette": (cassette.cassette, RED, True),
    "cassette_back": (cassette.cassette_back, "#c7392a", True),
    "key_spacer": (parts.key_spacer, GREY, False),
    "reader_carrier": (parts.reader_carrier, BLUE, False),  # seen through an empty window
    "weight_lid": (parts.weight_lid, GREY, False),
}

# Colours printed into another part: the region, its colour, and the part it belongs to.
COLOURED = {
    "bezel": (lambda d: parts.front_inlays(d)["bezel"], CREAM, "front"),
    "speaker_ring": (lambda d: parts.front_inlays(d)["speaker_ring"], CREAM, "front"),
    "speaker": (lambda d: parts.front_inlays(d)["speaker"], NAVY, "front"),
    "key_symbols": (parts.key_symbols, RED, "key_plate"),
    "cassette_face": (cassette.cassette_face, CREAM, "cassette"),
}

CASSETTE = {"cassette", "cassette_back", "cassette_face", "picture", "tag"}


def assemble(d: Dims) -> list[Item]:
    items = [
        Item(name, build(d), color, printed=True, outside=outside)
        for name, (build, color, outside) in PRINTED.items()
    ]
    items += [
        Item(name, build(d), color, printed=True, outside=True, fused_to=owner)
        for name, (build, color, owner) in COLOURED.items()
    ]
    items += [
        Item("picture", vitamins.picture(d), "#8edbff", outside=True),
        Item("tag", vitamins.tag(d), "#eeeeee"),
        Item("reader", vitamins.reader(d), "#c0392b"),
        Item("esp32", vitamins.esp32(d), "#2c3e50", metal=True),
        Item("usb_plug", vitamins.usb_plug(d), "#222222", metal=True),
        Item("usb_socket", vitamins.usb_socket(d), "#b8b8b8", metal=True),
        Item("switch_board", vitamins.switch_board(d), "#2e7d32", metal=True),
        Item("led", vitamins.led(d), "#ffffff", metal=True),
        Item("weight", vitamins.weight(d), "#7d7d7d", metal=True),
    ]
    items += [
        Item(f"switch_{i}", s, "#333333", metal=True) for i, s in enumerate(vitamins.switches(d))
    ]
    items += [
        Item(f"screw_{i}", s, "#b0b0b0", metal=True) for i, s in enumerate(vitamins.screws(d))
    ]
    return items
