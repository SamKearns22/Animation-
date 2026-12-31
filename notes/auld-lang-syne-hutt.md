# Auld Lang Syne, part "hutt": Prince Andrew the Hutt, the five women, the palace room

## Where it stands (31 Dec, stopped part-way: the account's allowance was running out; nothing here is half-written, it all draws)
- **Done:** Andrew's head traced from 4 checked photos (references/faces/andrew); him as the creature, vile to Sam's 13:57 note (drool, tongue, eating, bits flying, belch, slime, wobble); chains from his fist to a cuff on each wrist; five women in gold gowns (silent, dejected); the palace room with 3 cameras. Pictures so far: notes/auld-lang-syne-pics/hutt-wip-group.jpg, hutt-wip-him.jpg, hutt-wip-women.jpg (this last is from before the sash moved to the waist).
- **Changed last, NOT looked at:** source/blocks_auld_hutt.py: `_mouth` now takes his mouth straight from his sung line (the numbers came out right, the picture was not seen); an ink line where a hanging arm crosses the sash (`_gown_arm`). The belch in the room (5.03 to 5.88 s) and the views `palace waist` and `palace him` since he became vile were not seen either.
- **Next:** look at stills at 1.4, 3.3, 5.4 s; `faults auld_hutt` again; the group picture (hutt-group.jpg, 1080 x 1920, through `auld_hutt.py stills`); then this scene as a SMALL clip, animations/parts/auld-hutt.mp4 (its length, place in the song and sung line: the table "Make your own scene" at the foot of notes/auld-lang-syne-scenes.md; no full-size render until Sam says yes to the joined film); the catalogue rows (guides/kit-catalogue.md: none written), the critique, the "Plan extras" table, the cost line (`ledger.py appcost auld-lang-syne`), then the one "done" message to whoever the parts page names. It was NOT sent.
- **Front on only** (Sam, 31 Dec, about 14:00, passed on by the main chat: "only draw front on images of characters unless required by the scene"): no side or back views, no separate sheet of the people. This replaces "one sheet, front, side and singing" in the parts page.
- **Slow:** about 13 s a drawing at full size; 5.5 s of it is `chain()` (each link inks the whole sheet: draw each chain on a sheet cropped to it).
- **Traps:** his line must be `line N andrew: ..., sung, off` and he is in nobody's `people:`; the film's own file needs an extra(t) that calls `blocks_auld_hutt.extra(FROM_PLAN, t)` (copy source/auld_hutt.py). He faces us only: no side view, and he cannot link hands. With no gap of .55 s between his words the belch falls 1.3 s before the shot ends; `ACTS[0] = dict(stuff=[times], belch=[times])` sets it by hand.

## For the film
- Copy: story/auld_hutt-people.txt, story/auld_hutt-places.txt (place palace; views palace, palace waist, palace him), the shot in story/auld_hutt-plan.txt. The words for each setting: top of source/blocks_auld_hutt.py. Room pieces: top of source/places_auld_hutt.py.
- Shared files touched, one entry each: blocks_people.py (`flat: hutt gown`), places_parts.py (the import), references/props.txt (five props).

## Choices made without asking
- The old film's red panel down the skirt is left out: against the red platform it read as a gap between trouser legs. Red sash, collar, cuffs and hem instead.
- The women never sing and he never looks at them (the scenes page: miserable and dejected; he doesn't leer).
- Chains go from his fist to each wrist, not neck to neck as in the old film.
