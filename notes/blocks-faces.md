# Building blocks, job B: faces (step 3)
(Tool job, process cost: `ledger.py appcost blocks-faces COST_USD --stage process`. One of three side-by-side jobs of the building-blocks trial.
The whole trial, Sam's words and the finish are in `notes/archive/building-blocks.md`: read it first, it is one page.)

## Where things stand (overwrite at every handover; 15 lines at most)
- **Rules that bite next:** 86 (learn first), 93 (checks advise), 105 (a fix is checked by its own detector)
- **Done:** the whole brief, in one chat (session_01J1JB7Xyyrh371uWEubS92j): six people, turned, expressions, speech, small size, clip, old tool beside. Results: notes/blocks/results-B.md.
- **Done, 23 Dec:** the house finish and six new heads, passed by Sam (below).
- **Next:** the human body kit, notes/body-kit.md (Sam, 23 Dec). Its stage 1: join the heads to the bodies, tidy hair ends, a kittest, then one real cast.
- **Needs Sam:** nothing. Sam said "complete all work without stopping": make each choice, write it under Choices, go on.
- **Read:** notes/archive/building-blocks.md; guides/job-packs.md "A tool job"; the brief below. notes/archive/audit-22-dec.md, the faces evidence only.
- **Open rule requests:** none
- **For Claude:** facehouse*.py, likeness.py, facepick.py, wikifetch.py, whophotos.py, turnhead.py, hair3d.py, beardkit.py; new code in source/blocks_face.py

## Sam's verdict on the look, 23 Dec (this sets the finish for every new face)
Sam on the first trial heads: "The improvements are all noticeable and impressive. However, we have started to slip away from our house art style ... far more detailed
and identifiable (good) but now a lot more 'AI generated' in terms of some of the detailing, which is a style that puts me off. I want to ensure we keep the 'Filmcow' art
style despite the quality improvements, which is more deadpan, a little flatter, but still detailed enough to identify individuals."
On the house-finish heads (notes/blocks/faces/7-house-style-six.jpg, 8-house-style-talking.mp4): **"Okay. That is very very good."** So: `P = dict(house=True, ...)` in every trace; the first trial's finish is retired.
- **What made it look AI:** blushed cheeks, a ring, shine and sparkle in the eye, lashes, lid shadow, brow hairs, two-tone rimmed lips, shiny hair, thick lines that swell, wide eyes, a push on everything.
- **The house finish** (`blocks_face.house`): thin even line, one flat colour a shape, plain iris and pupil, lids a little lower, push halved, resting face deadpan. The likeness is all in the traced shapes.
- **Practise on these from now on (Sam, 23 Dec):** Andy Burnham, Kemi Badenoch, Nigel Farage, Thor, Harry Potter, Ron, and The Patriot (added later that day; no new-style head yet). Harry and Ron are the **HBO series'** ("as that's the one we will likely parody").
- `profile`, `both`, `skull`, `suit`, `uniform` start a trace quickly; HBO photos came from the Harry Potter Wiki's image search (harrypotter.fandom.com/api.php), which answers when Wikimedia does not.
- Not done: joined to the bodies; no blind name test on these six; expressions looked at only in the talking clip.

## The brief
Why: the face tool takes 16 width and height measures, pushes them 1.6 times, and gives everyone shared eye, nose and mouth shapes; it then judges
itself on the same 16. It passed 8 of 9 Dumbsday heads and Sam failed 7.
1. Pick four adults now in the news with no drawing anywhere in the project, as different as possible (ages, skin, one beard, one pair of glasses, one
   long hair, two women), plus two invented people. Do two first and get the method right before the rest. Photos through the project's photo tools, checked to be that person.
2. **Write the four things a stranger would know them by first, from the photos.** Then trace: outline, brow, eyes, nose, mouth, jaw, hair and
   resting expression from a real photo, each person with their OWN shapes, and exaggerate the four.
3. Judge by eye, phone size, drawing beside photo; redraw until right. Then the lookalike test: which of six photos (five similar people) is
   this? Measures are a hint, never the pass mark.
4. Then three-quarter and side views with true side noses and mouths, and six expressions, mouth shapes for speech, in the same house style and ink line.
5. **Small and moving:** each face at the size it has in a full-length shot, still recognisable, and one three-second clip of a head turning, talking and
   reacting without the likeness slipping.
6. Make it a tool: the next new face should need photos and one sitting. Time and cost the last two faces as the proof.
7. Beside each: today's tool on the same photos, so Sam sees old and new.
One head per person, never three. No realistic 3D. If the method fails, say so plainly and show it.
Pass mark (for Sam): all four are named at first sight, on a phone. Do NOT print the names on the picture; put them in the results note.
Expected cost 3 to 5% of a week.

## Choices made without asking (one line each: what, why)
- People: Sanders, Meloni, Mamdani, Abbott (never drawn here, in the news, very different faces); invented: a ferryman, a seaside landlady.
- Photos came mostly from official sites (Senate, governo.it, nyc.gov, UK Parliament): Wikimedia's search was refusing most requests that night. Each folder has who.txt.
- One traced drawing laid on a head shape built from the person's own face points, instead of separate front, side and three-quarter drawings: it turns without the likeness slipping.
- The line-up test used six names (nametest.py), not six photos. Blind helpers: eight looks, two for Meloni's and Mamdani's redraws each.
- The old tool ran untouched and by itself; its first head (A, house look) is the one shown.
- All in one chat, a little over the usual cost mark, because handing over the last steps would have cost more.

## How to draw a new face (source/blocks_face.py)
1. A sharp front photo and, if possible, a side one, into references/faces/NAME with who.txt; `blocks_face.py points PHOTO NAME`.
2. `blocks_face.py grid PHOTO OUT.png`, then again zoomed on eyes, nose and mouth. Write the four things at the top of trace.py, and trace every shape in grid units.
3. Look beside two photos (one of them turned), redraw, then `push` and `rest` (their own resting look); then the blind name test. trace.py of mamdani is the best one to copy.
Lessons: big round eyes and even features make a doll; heavy lids, nose lines and the resting look brought Meloni closer. A hairline drawn as its own surface over the skin
speckles: skin under hair is now made hair. The scratch scripts for the sheets and clip were not kept; render() is all they used.

## Notes
