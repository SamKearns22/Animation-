# Auld Lang Syne, part "hutt": Prince Andrew the Hutt, the five women, the palace room

## Where it stands (31 Dec, second chat, on the other account)
- **Sam, 31 Dec, about 14:45, typed in this chat, word for word:** "Have Charles looking on at Andy from across the stage and shaking his head in disappointment, just like Christmas Preach". Done: King Charles (his Christmas Preach head, suit and Pikachu badge) stands near us on the left, body side on, face turned in, eyes across at Andrew; he shuts his eyes and shakes his head after the belch (1.4 s) and again after the next mouthful (4.2 s). The women stand a hand closer together and a little to the right to leave him the room (Added: Charles. Lost: nobody).
- **Timed to the corrected words** (main chat, 14:39: For 1.40, auld 2.10, lang 3.50, syne 4.92, my 5.94, dear 6.30): he is munching at the cut, belches at .52 to 1.37 before he sings, stuffs in the next bite on the closed end of "auld" (2.45), and "lang syne, my dear" is clear. By hand: `ACTS[0]` in source/auld_hutt.py.
- **Done:** the group picture, notes/auld-lang-syne-pics/hutt-group.jpg (3.92 s of the scene); the scene clip, animations/parts/auld-hutt.mp4 (540 x 960, 6.3333 s, 76 drawings, each shown twice; the words go on with the joined film). Looked at as stills from start to end; not watched at playing speed, sound not listened to. Clipping check: 26 frames, clean.
- **Also changed:** each chain comes round in front of the woman who wears it and ends on her cuff, on the hand nearer him; with food at his lips and no word to sing, Andrew's mouth opens for it and shuts on each bite (it stayed shut behind the pizza); a new plan word for any film, `shakes: big at TIME`, for a small face whose plain head shake a phone hardly shows (source/film_plan.py).
- **Not done:** no fresh-eye critique (time); the views `palace waist` and `palace him` have not been looked at since he became vile, and Charles is not placed for them; the film does not use them. No cost line (the app gives this chat no figure). No full-size render: it waits for Sam's yes to the joined film.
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
| King Charles, looking on and shaking his head (Sam, 31 Dec: a brother's disappointment) | KNOWN, story/christmas_preach-people.txt (K), the pose of its shot 5 | - | flat; body side on, face turned in, as Sam asked | drawn |
| five women in gold gowns, chained at the wrist | NEW, story/auld_hutt-people.txt, blocks_auld_hutt | - | flat; face us, stand | drawn |
