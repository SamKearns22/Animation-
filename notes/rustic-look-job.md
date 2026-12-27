# Tool job: the rough paper look, built in for every new film (Sam's Y, 26 Dec; its own chat, Opus, medium)

## Where things stand
- **BUILT 26 Dec, chat 1.** All of it is in `source/rustic.py` (its MAP says what is where) and called by blocks_face, blocks_side, blocks_flat, blocks_people, house_look, film_plan, film_engine. The clip drawn by the finished tools alone: `animations/rough-look-clip.mp4` (story/rough-look-*.txt). **PASSED for every new film (Sam, 26 Dec: "Y and please rerender our latest film in this style").** Christmas Preach redrawn in it the same evening.
- **One setting:** `look: smooth` in a plan keeps the clean line (Christmas Preach with it: eight drawings dot for dot the same): The Patriots 2 rebuilt, the Commons scene. Nothing written: rough. A film older than the plan files is always smooth.
- **Tried and looked at, phone size and full size:** a face close-up, someone from behind, a push in, side and turned-in heads (snips there now too), a full beard, stubble, moustaches, bald heads, a child, a balaclava in the dark and on a trolley, a full House of Commons, a boat at sea, ropes and magic at night, hands on a desk, small signs.
- **Mended (rough look only):** long hair over a collar has a pen line, no ragged edge and no specks at the collar (Rayner); no specks under the jaw as a head shakes (the King). The shadow under a full lip is one clean shape.
- **Time:** the drawing costs about 4 to 6 s more a picture at full size, the paper about 6 s less (it is laid at the finished size now, not at twice that): the same film time as before.
- **A slip, put right:** the look was first saved as `source/rough.py`, over the shot-board tool of that name, and pushed for about an hour (26 Dec). The board tool is back exactly as it was and draws a board; the look is `source/rustic.py`.
- **Checks:** clipping and solid room clean on the clip; the film's audits say the same with the look on and off (the clip); shadows: the near-hard edge of the passed clip blinked on and off as heads moved (shadowtest, four heads by day and in the dark: 9,079 dots, a clean line about 500 or less), so the edge is soft again, as before 26 Dec, and only the reach is longer: 1,086. What is left is mostly dark hair and dark coats in dim light. Sam is told. Tried and worse: finding shapes on a blurred picture, slivers of hair borrowing the shadow beside them.
- **Caught on the first film:** a person drawn on a window of another sheet (blocks_haul) was painted on a copy and vanished; put right in blocks_flat.person (26 Dec).
- **Shadow flicker, again (Sam, 27 Dec, on Christmas Preach's queue):** `patch_big` let a cheek of over 30% of the face cast a shadow of its own. In the rough look the same colour is always one piece (patch, patch_big), pencil lines belong to the hair (lines_join), thin_px 2.6, same .08. Tried and worse: slivers up to 4 dots joined, thinner things casting sooner (thin_fade under 4), same at .12. A `look: smooth` film keeps the old rule. Seen in the film's queue scene, all 101 drawings, 27 Dec: 9,220 blinking dots round his face before, 768 now, none by the nose.
- **Not done:** a hat on a flat head (no person in the kit wears one but the hard-hatted boat crew, seen small).

**Sam's words**
- 26 Dec: "we are moving slightly away from the paper cut-out, rustic art style of Milburn, Advanced Notice, Patriot films, etc, and are bordering too close to a glossy, dead-eyed AI look. Could you come up with suggestions on how we can align the intended art style with the updated technical elements of the project?" (answered 26 Dec with the pictures and the clip)
- 26 Dec, his pick: "I think I want the original option 1 with the scissor cut edges. I like the calmer eyes too but Charles's become too closed?"
- 26 Dec, on the moving clip and "Shall I build it in?": "Y"

**What he said yes to** is the clip `animations/rustic-look-moving.mp4` and "Now" in `animations/rustic-king-eyes.jpg`. The built look must match them: rough uneven pen line, straight scissor snips on every outside edge, pencil in the hair (lighter on white hair), duller warmer colours, near-hard shadows, stronger grain, calmer eyes with a floor. Ordinary heads. The faces, necks, mouths, and the way a head shakes and nods stay as they are now (his "Keep it with how it is now", 26 Dec).

**Told to him:** Christmas Preach keeps today's look unless he tells its own chat otherwise (he did, here, 26 Dec); new films get the rough look by themselves; the dark specks at Rayner's collar get mended here.

## Working code
`notes/learn/look3d/rustic_move.py`: everything he saw. `run DIR [T0 T1]` draws the clip, `still OUT.png T ...` stills, `LOOK=0` today's look. It patches the tools while it runs; the build moves each part into its tool:
| part | where it belongs |
|---|---|
| `_snip`: the head's edges cut in head units, so they never crawl | `blocks_face.Draw`, after `solids()` |
| `pencil`: hair lines as strands of the trace; they may cross (`crosses` left some out, and they came and went in a head shake) | `blocks_face.Face` |
| `eye`: lids to .84, never past 72% of the iris showing; eyes already that low are left alone; iris 14% smaller only where lids came down; off-white | `blocks_face.Draw.eye` |
| `rough`: wobble and uneven pen in the place of the head, body and each half limb, from `Sheet.follow`'s part map | `blocks_flat.person` |
| `finish` and `draw_`: the set's own rough line, people left out of it; colours; shadows, grain; an outline is dark and up to 11 dots thick, not 7 (a rough glasses rim threw specks) | `house_look`, `blocks_people.draw` |

## Do (all done, 26 Dec)
1. **One setting, a film's own.** Rough for every new film with nothing to write; a film under way says `smooth` in its plan. Christmas Preach gets that word first, and eight of its drawings (2, 7, 16, 18.5, 28, 35, 41, 50 s) must come out dot for dot the same before and after. Finished films are frozen (`source/freeze.py`): leave them.
2. **Build it in**, then draw the clip from the tools alone and set it beside the one he passed.
3. **Not tried yet; make each work, looking at phone size and full size:** a camera that zooms or pans (the wobble is in picture dots, so it would slide: tie it to the scene's scale); side and turned-in heads (wobble only there now, no snips: `blocks_side`); beards, balaclavas, hats, children, bald heads; props held or lying; people drawn by another road than `FL.person` (crowds, `places_chamber`, falls, `draw` of their own); someone tiny and someone very close; dark scenes; the set's small lettering (it must stay readable); hands over a desk (`only=`).
4. **Mend** the dark specks at Rayner's collar beside her hair and the ragged inner edge of her hair (there in today's look too), the King's at the end of a head shake, and the blotchy shadow under a full lip.
5. **Time:** a drawing with the look took about 7 to 9 s of one processor at full size. Measure it beside today's; say so if a film's render grows by more than a quarter, and bring it down.
6. **Checks that read edges, colours or outlines** (clipping, `humancheck`, `fixcheck`, `shadowtest`, `kittests`) were made for clean lines: run them; a check that now cries wolf is taught the new line, never switched off.
7. **Write it down:** `guides/satire.md` "The look" (its lines on a thin even outline, on people staying as the kit draws them, on lids; keep it short), the catalogue, this page, `notes/next-jobs.md`, one line in notes/christmas-preach.md.
8. **To Sam, in that chat:** one moving clip drawn by the finished tools (a beard, a balaclava, a side view, a crowd, a slow zoom, a night scene), 10 lines, one numbered question: is it passed for every new film.

## Limits
- Ask Sam only about this look. Do not offer flatter faces or odder heads again: he turned both down (26 Dec).
- Christmas Preach, chat 4 uses the same files: merge the main line often, small edits.
- Do not message the chat that opened you; write it here.
- Branches the start lists, not merged by this job: dumbsday-v2-beards, patriots-2-new-chat5, dumbsday-v2-final, commons-build-9.

---
# How it was arrived at (26 Dec; only if something above is unclear)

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
