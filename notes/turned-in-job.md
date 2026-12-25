# Tool job: a flat person turned a little towards us (for Christmas Preach shot 3, then every film; its own chat, Opus, high)

**Sam, 25 Dec, word for word:** "I want the shot from the side of the queue, counter at the end to the left, everyone turned slightly inwards rather than all pointing to the side, just like the queue in Patriot Christmas."
**Why a job:** in that queue (`references/christmas-preach/queue-patriot-christmas-1.jpg`, `-2.jpg`; posted film, shot 1) the people were the OLD solid ones, turned 45 degrees. The flat people have three drawings only: front, side, back. CLAUDE.md, "Fix the drawing, never the shot": the shot is his; what is missing is learned.
**It stays flat** (Statement Three; Sam, 24 Dec, on turned heads: "Those people are clearly 3D models and not our house 2D flat style"). No turned solid, no solid head: a fourth flat drawing.
**Read:** `guides/satire.md` "The look"; `guides/pose-kits.md` "Order of work"; `guides/figure-rig.md`; `notes/head-shake-job.md`; the MAPs of `source/blocks_flat.py`, `source/blocks_face.py`, `source/blocks_side.py`.

## What to make
1. **The head:** try first what is already passed. In a head shake the features of a front head slide sideways and the outline follows a third as far, all flat (`blocks_face.Draw(shake=)`, `_slid`; passed 24 Dec): the far cheek narrows, the near ear shows more, the nose points the way he faces. Held still, further along, it may be the turned head. If it falls short, trace a turned drawing (the King has a turned photo: `references/faces/charles/06-turned-purewow.jpg`).
2. **The body:** the front drawing a little narrower, its middle line (buttons, tie, zip) slid the way he faces, the far shoulder and arm partly behind, both feet pointing that way. Suit, winter coats, polo first.
3. **Either way round,** at every build; standing, weight shifting from foot to foot, arms hanging, a pointing arm, talking, a head shake, each feeling. It must swap cleanly to front and side.
4. **A word in the plan** for it (such as `faces left, turned in`), so any film can use it.
5. **Prove it on this film's queue:** C the cashier (right-facing, turned in, at the left end), M, W, K the King, P, Q, R (left-facing, turned in). Look at phone size and full size beside the two reference pictures. The King must still be the King at a glance.

## At its end
One picture to Sam in this chat: the seven in a row, turned in, beside the Patriot Christmas queue, with the paper look. Catalogue row; change "Three-quarter: never" there and rule 38's note only if Sam passes it. Then one message to the film's chat, session_01J1JB7ZU75FcPXjdvxvJaNQ, which is waiting for this (rule 106's exception).

## Alongside other chats
Yours: `source/blocks_flat.py`, `source/blocks_face.py`, `source/blocks_side.py`, `source/blocks_people.py`, the one new word in `source/film_plan.py`, this page. Not yours: the film's notes, plan, people and places files, the shop. The film's chat also edits `source/film_plan.py`: small edits, merge the main line before each push. `claude/dumbsday-v2-beards` changes `source/blocks_face.py` and is not on the main line: look at it first.

## Where it stands
- 25 Dec: opened by the film's first chat, on Sam's words above.
- 25 Dec (chat session_01J1JB7XyXabXWXJQBHb6m4X): **BUILT, on the main line, picture sent to Sam, waiting for his yes.** `notes/learn/turned-in/turned-in.jpg`.
  - In a plan: add `, turned in` after `faces left`, `faces right` or `faces C`. A fresh `faces` line without it turns them square again. Not for somebody sat (the plan refuses it); a walk is side on until it ends.
  - How: the front drawing slid the way he faces, most in the middle (body: `blocks_flat._inward`, so every garment has it; head: `blocks_face._inward`). The near ear comes in, the far one goes, the nose has its far edge, and the back of the head, bun and ponytail come from the person's own SIDE drawing, narrowed (`_backhead`). The photo of the King turned was used to check, not traced.
  - Looked at: the seven, both ways; pointing, arm aside, folded, hips, clasped, chin; talking, blinking, frowning, head shake; the real shop shot through the plan (people fit, the King is the King).
  - Checked: 24 people and views drawn front, side and back are the same dot for dot as before; over 10 s standing no arm changes side and nothing jumps.
  - Left as found, seen on the way: (1) an overcoat's sleeve loses its edge line when the hand is at the chin or clasped, from the front too; (2) a faint pale rim between a beard and a scarf from the front (gone when turned in).
  - Tried at phone size only, one way round: glasses, lab coat, The Patriot's balaclava (its back of head is not added), school robe, Thor's cape, three politicians. Not tried: children, held things, skirts.
  - `kittests.py knee_one_shape` fails, and fails the same on the main line without this work: the old solid figures' knee.
  - If Sam passes it: change "Three-quarter: never" in guides/kit-catalogue.md and rule 38.
  - Beards branch `claude/dumbsday-v2-beards`: looked at first; its beard work reached the main line another way, the rest is older code and that film's own video. Not merged.
- 25 Dec, Sam on the picture: "Face shapes are a bit weird and narrowed, possibly a problem with the 3/4 kit." NOT PASSED; being mended in the tool (blocks_face._inward).
  - His words while it was mended: "the faces immediately look less accurate when turned at 3/4 but really good from front and side. It must be a measurement issue." Then, of a half-mended state: "Still not quite accurate but better."
  - **Why:** the slide was set by eye. Measured, the eyes had gone about 20 degrees round, the nose and chin about 15, the far cheek hardly at all, and heads came out 5 to 17% narrower than from the front (they should be wider: a head is deeper than wide).
  - **Mended in the tool:** `blocks_face._measured`: every part goes where that person's own front width and depth (face points, side drawing) put it, all at ONE angle (`TURNED`, 27 degrees). Crown as round as their own front drawing (`_crown`), ear and back of the head from their measures. No numbers for one person.
  - Checked: 24 front, side and back drawings the same dot for dot; the poses, both ways, and The Patriot, Harry, Thor, Burnham, Badenoch, Farage looked at. New picture: `notes/learn/turned-in/turned-in-3.jpg`; waiting for his yes.
  - For the shoulders job (it changed turned-in bodies after this page was written; not touched here): turned to the right, the cashier's far sleeve now lies over half of her name badge; the yellow coat has a broken bit of line at the far armpit.
- 25 Dec, Sam on turned-in-3.jpg: "They are much better." Taken as a pass, and told him so; catalogue and rule 38 changed. **JOB CLOSED.** Left for the shoulders job: the two clothes faults above.
