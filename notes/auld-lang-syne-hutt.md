# Auld Lang Syne, part "hutt": Prince Andrew the Hutt, the five women, the palace room

## Where it stands (31 Dec, second chat, on the other account)
- **Done:** the group picture, notes/auld-lang-syne-pics/hutt-group.jpg (5.4 s of the scene); the plan at its exact film length (76 frames, from 75.8400 of the song, no Hook Text); the scene clip, animations/parts/auld-hutt.mp4 (540 x 960, 6.3333 s, 76 drawings, each shown twice; the words go on with the joined film). Looked at as stills every 5 to 8 frames from start to end; not watched at playing speed, sound not listened to. Clipping check run on it: 26 frames, clean.
- **Changed this time:** each chain now comes round in front of the woman who wears it and ends on her cuff (before, they went out of sight behind the row); four cuffs moved to the hand nearer him so no chain crosses a face.
- **Not done:** no fresh-eye critique (time); the views `palace waist` and `palace him` have not been looked at since he became vile, and the film does not use them; no cost line (the app gives this chat no figure). No full-size render: it waits for Sam's yes to the joined film.
- **Front on only** (Sam, 31 Dec, about 14:00, passed on by the main chat: "only draw front on images of characters unless required by the scene"): no side or back views, no separate sheet of the people. This replaces "one sheet, front, side and singing" in the parts page.
- **Speed:** the 76-frame small clip takes about 3 minutes. Full size was 13 s a drawing; the chains are now drawn on a sheet cut to them.
- **Traps:** his line must be `line N andrew: ..., sung, off` and he is in nobody's `people:`; the film's own file needs an extra(t) that calls `blocks_auld_hutt.extra(FROM_PLAN, t)` (copy source/auld_hutt.py). He faces us only: no side view, and he cannot link hands. With no gap of .55 s between his words the belch falls 1.3 s before the shot ends; `ACTS[0] = dict(stuff=[times], belch=[times])` sets it by hand.

## For the film
- Copy: story/auld_hutt-people.txt, story/auld_hutt-places.txt (place palace; views palace, palace waist, palace him), the shot in story/auld_hutt-plan.txt. The words for each setting: top of source/blocks_auld_hutt.py. Room pieces: top of source/places_auld_hutt.py.
- Shared files touched, one entry each: blocks_people.py (`flat: hutt gown`), places_parts.py (the import), references/props.txt (five props).

## Choices made without asking
- The old film's red panel down the skirt is left out: against the red platform it read as a gap between trouser legs. Red sash, collar, cuffs and hem instead.
- The women never sing and he never looks at them (the scenes page: miserable and dejected; he doesn't leer).
- Chains go from his fist to each wrist, not neck to neck as in the old film.

## Plan extras (rules 24, 26, 28, 100)
| thing, build or risky move | KNOWN (where) or NEW | real size; drawn at (props) | why (3D? parts the camera sees) | stage |
|---|---|---|---|---|
| Andrew the Hutt, singing, eating, belching | NEW, blocks_auld_hutt.creature | - | flat; faces us | drawn |
| five women in gold gowns, chained at the wrist | NEW, story/auld_hutt-people.txt, blocks_auld_hutt | - | flat; face us, stand | drawn |
