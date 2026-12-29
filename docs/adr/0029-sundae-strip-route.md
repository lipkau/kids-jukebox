# ADR 0029 · Route a moving strip through the Play stop

Status: adult bench trial only.
Supersedes the fixed light source in [0021](0021-sundae-play-light.md), [0024](0024-sundae-play-liner.md) and [0025](0025-sundae-sourced-parts.md).
[ADR 0032](0032-sundae-fewer-parts.md) moves the slot and channel into the standard key deck.

Two pixels move with the diffuser so the nominal 2 mm optical gap stays constant through a press.
Two black rails support the ends of the strip while the centre stays clear for insulated leads.
Keep the leads together through a single slot so they can bend together and leave the plate intact.
The switch contacts and the stop still carry the press load.

A stationary pixel avoids flexing the leads and remains the fallback if the strip shifts or the insulation wears.
Three separate holes would constrain the bends and make it harder to thread the leads.
Routing across the top of the stop risks trapping them under a corner press.
The model checks space for the leads, but a real strip, a flexible loop and secure retention must be tested before installation.
