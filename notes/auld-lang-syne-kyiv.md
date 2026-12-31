# Auld Lang Syne, the part "kyiv": Zelensky, four invented officers, their bunker

## Where it stands (31 Dec, finished in the second account's chat)
- **Done, on the main line:** the picture `notes/auld-lang-syne-pics/kyiv-group.jpg`; the clip `animations/parts/auld-kyiv.mp4`, 67 pictures, 5.5833 s; Zelensky's traced head, his black trident top, the pixel uniform, four invented officers, the bunker.
- **Not checked:** the clip was looked at on sheets of its drawings, not heard; no blind name test on Zelensky's head. Captions on the two pictures are the film's own; the clip has none.
- **The arms** (`round_shoulders` in `source/blocks_auld_kyiv.py`): each body is drawn once more without the arms that reach behind a neighbour, and laid over them all; the arms show in the gaps (both sleeves: with one left out an arm looked missing) and over the shoulders behind the necks; the hands go on last. A hand is checked against the shoulder it lies on as both sway (12 cm).
- **The closer shot** (from 2.8533 s, on a beat) is on Zelensky, the general and the colonel, from the waist up; the brigadier stands .05 m further out in it, so that no slice of his face shows at the edge.

## For the film
- `story/auld_kyiv-plan.txt` is the whole shot, `source/auld_kyiv.py` makes it. People: `story/auld_kyiv-people.txt`; place: `story/auld_kyiv-places.txt`, views `bunker` and `bunker_close`.
- They can: sing together, sway, hold each other. Front only (Sam, 14:00). Not drawn for this: backs, sides, sitting.
- Seconds a picture: small about 10; full size about 25 to 50 (each person is drawn three times for the arms).
- **The clipping check will always name these arms** (`solid room THROUGH`, 6 to 7 cm): it thinks in solids, and arms round each other cross behind the backs; in the picture nothing passes through anything. Its other lines are worth reading: it found the missing sleeves.
- **Traps:** `on B` here means B's FAR shoulder. Check with `python3 source/auld_kyiv.py stills ...` (it prints what cannot be drawn): `film_plan.py faults auld_kyiv` goes round in circles, because two people hold each other and it does not load this film's own file. In a trace, `shades` with `over` that lie wholly left of the middle crash the side view of a beard, so his grey hairs are `lines`. Never add words or real places to the maps.

## Choices made without asking
- The black top with the small trident (his, March 2025), not the black jacket of Dec 2026: black on black would not read. The officers are nobody real; rank marks are plain gold bars and diamonds.
