# The old rough paper look on today's people (Sam, 26 Dec: suggestions asked for; nothing built)

**Sam's words:** the bodies, movement and acting are "undoubtedly superior now", but "we are moving slightly away from the paper cut-out, rustic art style of Milburn, Advanced Notice, Patriot films, etc, and are bordering too close to a glossy, dead-eyed AI look."

**His other answer, two minutes later** (26 Dec, 09:40, the "People that look 3D" chat, shown three flatter faces): "Keep it with how it is now". Taken together: flatter faces are not what he misses. So faces, necks and head movement stay; only 2 below touches eyes and edges, and he was told so.

**Sent to him:** `animations/rustic-look-test.jpg` (the three films he named; today; 1; 2). Waiting for: question 1 (1, 2 or leave it) and question 2 (pushed head shapes for new people, Y/N).

**26 Dec, his reply:** "Please show me 1 and 2 combined." Version 2 already holds version 1, so read as questions 1 and 2 together. Sent `animations/rustic-look-combined.jpg`: Burnham, Rayner, the King and an invented man, each today | version 2 | version 2 with an odder head. Waiting for: build the third column, Y/N; and if Y, who gets an odder head.
- How: `ODD=1 python3 notes/learn/look3d/rustic.py OUT.png 0,1,3,4` (and once without ODD), then `rustic_sheet2.py`. `odd()` moves the trace's own points before the head is built (outline, hair, features, ears), a few numbers a person in `ODD`: taller, other widths, eyes, nose and mouth 10 to 24% smaller, one or two features pushed.
- Not carried over yet: the King's `looks`, beards, side views, open mouths, hats. Also worth knowing: `blocks_face.HOUSE['push']` = .5 halves the exaggeration written in every trace since the 23 Dec finish.

## His pick (26 Dec): "I think I want the original option 1 with the scissor cut edges. I like the calmer eyes too but Charles's become too closed?"
- **So:** rough line and paper, scissor-cut edges, calmer eyes, ORDINARY heads. The odder heads are out: a choice, do not offer them again.
- **The King's eyes:** the lids came down by the same share on everybody, and his were low already (67% of his iris showing; 57% after). Now the lids come down to .84 but never past 72% of the iris: whoever is already there is left alone (the King and Mamdani; Burnham, Rayner and invented people still calm down).
- **The moving test:** `notes/learn/look3d/rustic_move.py` (still scratch, it patches the tools only while it runs), sent as `animations/rustic-look-moving.mp4`, with `animations/rustic-king-eyes.jpg`. Everything rough is fixed to its piece: the head's snips in head units (`_snip`), the hair's pencil lines as strands of the trace (`pencil`), the wobble and uneven pen read in the place of the head, body and each half limb (`rough`, laid on `Sheet` right after `FL.person`, by its own part map); the set has its own, still (`finish`).
- **Found and mended while testing:** pencil lines left out when they crossed came and went in a head shake (they may cross now); a rough glasses rim was half outline, half shape, so its shadow came in specks (dark and thin counts as outline up to 11 dots, not 7).
- **Waiting for:** Y to build it into the tools for every new film.
- **To build it:** the same code in `blocks_flat`/`blocks_face`/`house_look` (one setting), then try: a moving camera (the wobble is in picture dots: it would slide in a zoom), side heads (no snips there yet, only the wobble), beards, balaclavas, children, crowds, night, tiny people, held props; `places_chamber` and crowds that do not go through `FL.person`; time a drawing takes; `guides/satire.md` "The look"; catalogue.

## Found by looking (old films beside Patriot Christmas, Patriots 2 new, Dumbsday V2, Christmas Preach)
- Outlines: ours are perfectly smooth curves; the old ones are straight snips with a pen line that catches and breaks.
- Eyes: ours are realistic (white, coloured iris, round pupil) and rather open. Milburn's and Vance's are small and half shut; Patriots 2's are a plain dot.
- Heads: ours are traced at real proportions; the old ones are pushed (Milburn's tall block, tiny glasses, heavy brows). Shoulders were square blocks, ours slope like real ones.
- Shadows blurred round hair, brows and lips; tinted lips, black nostrils; hair is a clean flat colour, the old hair had pencil strokes.
- NOT the cause: how often the drawing changes. Measured over 25 s each: about 12 to 13 a second in old and new films alike (Patriots 3: 9).

## The test (`notes/learn/look3d/rustic.py`, scratch, patches the tools only while it runs; `rustic_sheet.py` makes the sheet)
- **1:** today's drawing untouched; pencil in the hair, a rough uneven line, colours a little warmer and duller, near-hard shadows (`house_look.LOOK`), stronger grain.
- **2:** 1, and lids at .84, iris a little smaller, off-white eyes, outlines cut in straight snips (CUT).
- Stills only, three people, front on. NOT tried: movement, side views, balaclavas, children, crowds, night scenes, phone-small people.
- **The roughness is laid over the finished picture here. In a film it must be fixed to each cut-out piece,** or the edges will crawl as people move: that is the real work.
- Faults left in it: a blotchy shadow under Rayner's lip; the ragged inner edge of her hair is there today too.
- Not in the test: pushed head shapes, squarer shoulders.

## Films under way
Christmas Preach is half drawn in today's look: its own chat asks him about that.

Branches the start listed, not merged (nothing built here): dumbsday-v2-beards, patriots-2-new-chat5, dumbsday-v2-final, commons-build-9.
