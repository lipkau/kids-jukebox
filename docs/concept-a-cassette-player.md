# Concept A: cassette player

A box shaped like a children's cassette player. Where the cassette would sit, a pocket in the front
holds the picture card upright, so the picture shows what is playing. The card goes in from the top
and sticks out far enough to pull it out again. The **Previous** and **Next** buttons sit where a
cassette player has its transport keys.

This is the original card-based sketch. It used ISO ID-1 cards (85.6 × 54 mm), automatic playback
on insertion, a diffused status light and USB-C power. The [shared brief](design-brief.md) records
the current requirements for comparing prototypes.

## Card pocket

- The card stands in landscape, like a cassette in its window.
- Opening width: card thickness plus clearance, with a funnel at the top so a two-year-old can drop
  it in without aiming. Accepts 0.76 to 1.5 mm cards.
- The card rests on a ledge, and sticks out at the top by about 20 mm, enough for small fingers.
- The window frame overlaps the card edges by a few millimetres and leaves most of the picture
  visible.
- She will post other things into it. The bottom has gaps narrower than a card, so crumbs and small
  objects fall through into a channel she can't reach and a parent can empty, or out of the box.

## Reader placement

- The reader's antenna stands parallel to the card, right behind the pocket's back wall, centred
  on the card. The tag sits in the middle of the card, so the card works either way round.
- Card to antenna: a few millimetres, through a thin wall.
- Nothing metal between or close to them: no screws, magnets or weights in front of the antenna, and
  the ESP32 board below or beside it.

## Body

- About the size of a small cassette player. The first CAD pass derives width and height from the
  pocket, the reader and the button.
- A handle shape on top, moulded solid and indented, with no gap she can get her hand through. A
  real handle would invite carrying a box that has a cable.
- The USB-C cable leaves at the back, low, with strain relief, so a pull drags the box instead of
  breaking the socket.
- Weight in the base, away from the antenna, and rubber feet.
- A speaker grille as decoration only, without holes, or with holes too small for a finger and
  closed off behind.

## Buttons

- The buttons sit on one plate that moves as a unit, hinged or guided inside the case, instead of
  separate caps. Separate caps rotated and stuck in radio-gaga (see [prior art](prior-art.md)).

## Printing

- The front shell prints lying on its back, so the visible faces come out clean without supports.
- The body prints in a few parts that screw together from below.
- The CAD is code (build123d). See [ADR 0005](adr/0005-cad-as-code-with-build123d.md).
