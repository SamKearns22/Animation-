# Auld Lang Syne, part "binface": the English village

## Where it stands (31 Dec, round two)
- **Done:** the whole scene again to Sam's round-two notes, two shots, 131 drawings (10.9167 s): `story/auld_binface-plan.txt`. Small clip: animations/parts/auld-binface.mp4, clean, without subtitles; looked at on sheets, not heard.
- **Not made:** a full-size version (the main chat says when).

## What happens
- 0 to 2.92 s, overhead: down over the whole village, roofs, green, pond, fireworks over the roofs below us, the ring of people small in the middle, singing; the camera sinks slowly.
- 2.92 (on "lang"): a CUT to Farage's face filling the page, nobody beside him; puzzled, eyes left (3.9), then right (4.8). A cut and not a dive: flying in passed Count Binface at full size and gave the reveal away.
- 5.7 to 6.7: out: Yusuf on one side, Count Binface on the other, holding his hands. 6.7 to 8.2: the awkward look, nobody singing, hardly swaying. 8.2 to 9.8: all three laugh. From 9.4: they sway together, happy, to the end.

## For the film
- People: farage, binface, yusuf, joan, colin, priya, ted, beth, marcus (story/auld_binface-people.txt; `source/blocks_auld_binface.py`). Place `village` (`source/places_auld_binface.py`), views `above`, `lower`, `close`, `three` (and `village`, not used now).
- **How the overhead is drawn, for any place seen from above:** no tilt. The camera is high (`up 70`) with its horizon far off the top of the page (`horizon -790`), so ground and roofs are seen from steeply above and walls stay upright. The cottages have a far roof slope for it, and extra ones down both sides that show only from above 8 m.
- **Fireworks under a high camera:** more `fireworks:` lines in the place, nearer and lower, starting at z 7 to 9 so no trail crosses anybody once we are down.
- `camera travels:` and `A laughs:` are at the top of `source/film_plan.py`. Binface has no mouth: the bin nods, turns and shakes.
- Farage's looks: `bewildered`, `wary`, `softening`, `merry`, `grinning` (references/faces/farage/trace.py).
- **`faults` says some hands fall short:** all looked at; they join on the page wherever they are seen, the big numbers are ring people out of the picture.
- A quiet far-off sound of fireworks under the song (`sound: fireworks`, Sam's own recording, no. 57): take that line out of the plan if it is not wanted. Photos: references/auld-binface.
