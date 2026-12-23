"""The one printed tool a parent needs: it frees the sole's catches and pushes a card out."""

from build123d import Plane, Polygon, Pos, extrude

from .dims import Deck
from .player import pad


def service_key(d: Deck):
    """Printed flat. Two wedges slide into the front seam and press both sole catches
    out of their pockets at once. The single-layer blade fits the cassette's push port.
    """
    span = 2 * d.lock_x
    key = pad(0, 0, 0, span + 24, 12, 3, 3)
    # Side profile of a wedge: a short ramp reaches catch height before the catch,
    # then a flat holds it clear over the whole catch.
    ramp, hold = 4, 9
    clear = d.lock_height + 0.4
    profile = Polygon(
        (5, 0),
        (6 + ramp + hold, 0),
        (6 + ramp + hold, 0.3),
        (6 + hold, clear),
        (5, clear),
        align=None,
    )
    wedge = extrude(Plane.YZ * profile, 9, both=True)
    for side in (-1, 1):
        key += Pos(side * d.lock_x, 0, 0) * wedge
    # One 0.2 mm layer: thinner than the card space, wide enough not to twist.
    blade = pad(0, -6 - 14, 0, d.port_w - 3, 30, 1.5, d.card)
    # Shown lying on the table in front of the player.
    return Pos(0, -d.depth / 2 - 30, -d.sole) * (key + blade)
