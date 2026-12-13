"""The whole box: printed parts and bought parts, in place."""

from dataclasses import dataclass

from build123d import Part

from . import vitamins
from .dims import Dims
from .parts import PRINTED


@dataclass(frozen=True)
class Item:
    name: str
    shape: Part
    color: str
    printed: bool = False
    metal: bool = False


COLORS = {
    "base": "#5b6770",
    "key_bed": "#f2c14e",
    "key_plate": "#e4572e",
    "front": "#f7ede2",
    "body": "#76b041",
}


def assemble(d: Dims) -> list[Item]:
    items = [Item(name, build(d), COLORS[name], printed=True) for name, build in PRINTED.items()]
    items += [
        Item("card", vitamins.card(d), "#4f9dde"),
        Item("reader", vitamins.reader(d), "#c0392b"),
        Item("esp32", vitamins.esp32(d), "#2c3e50"),
        Item("usb_plug", vitamins.usb_plug(d), "#222222"),
        Item("switch_board", vitamins.switch_board(d), "#2e7d32"),
        Item("weight", vitamins.weight(d), "#9e9e9e", metal=True),
    ]
    items += [Item(f"switch_{i}", s, "#333333") for i, s in enumerate(vitamins.switches(d))]
    items += [
        Item(f"screw_{i}", s, "#b0b0b0", metal=True) for i, s in enumerate(vitamins.screws(d))
    ]
    return items
