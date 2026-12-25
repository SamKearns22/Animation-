# Job R24: falling, to the best quality we can (Sam's Y to start, 24 Dec; its own chat, Opus, high)

The full entry, his words, what we have, what to research and what to answer: notes/archive/next-jobs-to-24-dec.md, "R24. Falling" (`grep -n "R24" -A 12`). His no: no stretching of a falling body.
Asked 24 Dec: "Start researching falls: a plan and a price before anything is built?" Sam: "Y".
**So: research and analyse only. Then one message to Sam: the plan, the price, and his choices as numbered questions. Build nothing before his answer** (a rough test of one fall made two ways is allowed if the research needs it).
Statement Three binds: flat 2D (`blocks_acts`, `blocks_moves`, `blocks_flat`), never the 3D lying body.

## Where it stands
- **BUILT 25 Dec (session_01J1JB7ZEVGiJKWXw2rWf5JY): `source/blocks_falls.py`. Clip: animations/falls-v2.mp4 (falls.mp4 is the first one). Waits for his Y or notes.**
- **Sam's note, 25 Dec:** "The falls are really good but sometimes body parts don't make full contact with the ground". Why the first tool missed it: he was set down by his lowest point alone, and checked by it. Now `_rest` lays head, shoulders, seat or belly, hands and feet each on the floor, read off the drawing (`_look`), by turning joints only; face down the feet lie back; a big belly, and hair under a head, press flat at the floor (blocks_flat.person cuts them there, with a line). `parts(G)` says how far each part is off; `notes/learn/falling/contact.py OUT.jpg WHO,WHO` measures and draws it. Fifty falls on five builds: all within 2 cm but ten face-down ones, 2 to 4.4 cm at the hips or shoulders, where the thighs, chest or belly touch.
- **Sam's answers (24 Dec):** by weight only ("Weight looked better to me, the others looked cartoonish and didn't land right"); all of them; a thud then dead still is the default, "If a script needs something else it will say".
- **In a plan:** `A does: slip, drops mug from TIME`. Falls and the words after them: the MAP of blocks_falls.py. Tried in a real plan (notes/learn/falling/plantest.py): drawn, the thud on the landing, and the plan itself refused a slip through a desk.
- **How a landing is kept right, in the tool:** tried at several strengths and the best kept; slack the moment he is down; back, head, feet and hands each measured off the drawing and set on the floor; `faults()` says in words what it could not do. No kit test was added (they need Sam's Y).
- **Known:** Kit test knee_one_shape fails with or without this work (tried on a clean copy of the main line).
- **Not in it:** seen from the front or from above; two people falling into each other (blocks_bouts has the fight, not the heap); a chair or rug takes the kit's own look, not the set's.
- **Look:** `python3 notes/learn/falling/zoom.py OUT.jpg "m_heavy|slip|.5,.8,1.2"`; `clip2.py` the clip. pymunk (MIT) is installed by .claude/hooks/setup.sh; falls worked out once are kept in blocks_falls.npz.
- **Next:** Sam's notes on the clip, in a fresh chat (Opus, medium for notes): the pages above are enough to start.
