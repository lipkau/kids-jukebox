"""The whole box: printed parts and bought parts, in place."""

from dataclasses import dataclass

from build123d import Part

from . import vitamins
from .dims import Dims
from .parts import OUTSIDE, PRINTED


@dataclass(frozen=True)
class Item:
    name: str
    shape: Part
    color: str
    printed: bool = False
    # She can touch it with the box closed.
    outside: bool = False
    metal: bool = False


COLORS = {
    "cassette": "#ff6446",
    "cassette_back": "#bd3830",
    "sole": "#3a3a3a",
    "base": "#153c96",
    "key_bed": "#13378c",
    "key_plate": "#fff4dc",
    "key_spacer": "#8e8e8e",
    "front": "#245de4",
    "reader_carrier": "#c9b79c",
    "body": "#245de4",
    "weight_lid": "#8e8e8e",
    "cable_clamp": "#8e8e8e",
}


def assemble(d: Dims) -> list[Item]:
    items = [
        Item(name, build(d), COLORS[name], printed=True, outside=name in OUTSIDE)
        for name, build in PRINTED.items()
    ]
    items += [
        Item("picture", vitamins.picture(d), "#ffda78", outside=True),
        Item("tag", vitamins.tag(d), "#eeeeee"),
        Item("reader", vitamins.reader(d), "#c0392b"),
        Item("esp32", vitamins.esp32(d), "#2c3e50", metal=True),
        Item("usb_plug", vitamins.usb_plug(d), "#222222", metal=True),
        Item("cable", vitamins.cable(d), "#222222", metal=True),
        Item("switch_board", vitamins.switch_board(d), "#2e7d32", metal=True),
        Item("led", vitamins.led(d), "#ffffff", metal=True),
        Item("weight", vitamins.weight(d), "#9e9e9e", metal=True),
    ]
    items += [
        Item(f"switch_{i}", s, "#333333", metal=True) for i, s in enumerate(vitamins.switches(d))
    ]
    items += [
        Item(f"screw_{i}", s, "#b0b0b0", metal=True) for i, s in enumerate(vitamins.screws(d))
    ]
    return items
