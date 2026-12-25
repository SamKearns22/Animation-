# Job: the House of Commons floor is too wide (Opus, high)

## Sam's words (25 Dec, on animatic v7)
- "Y. Please check references again to make sure room dimensions are right, the central space may be too wide. Otherwise good."
- So: v7 is passed (its fourteen shots, lengths, words, people and what they do); only the room's width is to be put right. `CLAUDE.md`: fix the drawing, never the shot.

## What was measured (25 Dec; `python3 notes/learn/commons-room-width-measure.py`, the empty chamber through TV camera 2, 16:47)
- **The floor's own proportions are right:** bench foot to red line 1.25 on the picture, 1.27 in our room; benches' gap to the Table's foot 1.91, ours 1.95.
- **Its true size is not.** Every camera was solved with the red lines taken as 3.7 m apart, a guess (construction-plan.md, "(b)"). Ours is 4.70 m from bench to bench. Published: 3.96 m between the government and opposition benches (one source found: ianvisits.co.uk, 30 Oct 2013).
- Two things on the pictures agree with 3.96, not 4.70: the front bench's back comes out 1.16 m high (at 4.70 it would be 1.49), and the Table is 4.8 despatch boxes wide on Sam's photo empty-2 (ours is 6.3: 2.655 / 0.42).
- It looks wider still because our people are drawn at .85: to them the gap is 5.5 m.
- Not certain: only one published source; the upper rows' heights were picked by eye. The side walls (13.9 m apart) are published and stay.

## What to do
1. `source/commons_set.py` SPEC, the middle narrowed by .843, everything keeping its proportions: `bench_x` 1.98, `red_x` 1.56, `table_w` 2.24, `row_d` .994 (so the fifth row still meets the wall). The boxes keep their size: check each still sits at the Table's edge. Look for anything that names these widths by number (the Mace, books, cross benches, bench ends, galleries' dressing).
2. `story/ready-places.txt`, house-of-commons: the Table and boxes ("stands here"), the marks in its comment. Places are the measured room's metres / .85. A leader stands .0525 m (measured) out from the Table's edge, as now.
3. `story/commons-plan.txt`: the leaders' marks at the boxes; Burnham's seat (`python3 source/places_chamber.py seats burnham`); mp145 and mp71 in front of their own seats, as now.
4. **Cameras.** The wide ones (1, 2, 8) stay exactly where they are: the narrower floor is what Sam asked for. Those aimed at one person (3, 4, 6, 7, 9, 10, 11, 12) stay where they stand, and are turned and their lens set so that person is the same size and in the same place in the picture as in v7. 5 and 5-stood: the Speaker does not move, nothing changes.
5. Proof: a sheet of all fourteen, v7 beside now, at the times 1.65 4.65 7.65 14.2 17.05 20.05 23.05 27.15 31.05 33.775 37.1 40.55 43.55 46.55; our camera 2 beside the real picture and beside Sam's photos empty-4 and full-1. Look for: hands on the box, nobody through a bench, nobody standing in the Table, seats still full. Then the animatic (v8) through the shared render, captions by `finish.burn_subtitles` at its true length.
6. Send Sam the sheet and v8 in one message. No final.

## Bounds
No new check or kit test. Bench rise (.30 m a row) looks steep beside the picture (nearer .2): look, and say so to Sam, but change it only if the narrowed room clearly shows it wrong. Aim under 3% of a week.

## Where things stand
- **Built (25 Dec), v8 sent to Sam: animations/drafts/commons-scene-animatic-v8.mp4, sheet animations/commons-room-width-v7-v8.jpg. Sam, 25 Dec: "Yes it's a lot better."**
- Room (`commons_set.SPEC`): bench to bench 3.96 m, red lines 3.12 apart, Table 2.24 wide, rows .994 deep, the boxes their own size and as far in from the Table's edge as before. People, box marks, own seats, the group at the Bar (their old marks ran into the narrower benches): moved in with it.
- Cameras: 1, 2, 5 as they were. 3, 4, 6, 7, 9, 11, 12 turned and their lens set so the person is the same size in the same place.
- **Cameras 8 and 10 moved, against step 4 of this page:** left where they stood, the nearer bench came between them and the speaker (10: Healey over half the PM's face; 8: two MPs in front of Badenoch). Each went in .37 m with its bench; the pictures are framed as v7's.
- One new rule in the place (`places_chamber.Shot`): on the bench under a camera's own lens, somebody of whom only the top of a huge head would show at the picture's foot is not drawn (it happened on cameras 3 and 4 as the benches came nearer).
- The bench rise (.30 m a row): looked at beside the real picture; a little steep, not clearly wrong, left.
- The beards and moustaches differ from v7: that is the beards job's new drawing, not this one.
- **Sam, 25 Dec: "And is the central table the right size for the room?"** Measured, nothing changed yet; asked him Y/N to shorten it. Width right (benches' gap to the Table's foot 1.91 on the picture, 1.98 ours). Length too long: its top, door end to the clerks' desk, is .90 to 1.02 of its width on the real picture (still end-164700, lens 480 to 600), ours 1.17 (2.62 / 2.24); it was solved at the old guessed scale and not narrowed with the floor. True: `table_l` 4.56 x .843 = 3.84, `clerk_l` 1.94 x .843 = 1.64; the door end, boxes and marks stay. `chair_z` 7.4 was solved at the same scale: measure it in the same job. No published size of the Table found. Its height (two thirds of life) is on purpose (chat 15).
- **Sam's Y, 25 Dec ("Y, shorten the Table"): done.** `table_l` 3.84, `clerk_l` 1.64, from the Speaker's end; animatic v9 sent (animations/drafts/commons-scene-animatic-v9.mp4; sheet animations/commons-table-length-v8-v9.jpg). The row of books on it is shorter with it (seen in shot 9). The red lines keep their old end (5.16).
- **Asked Sam, Y/N: the Speaker's chair about 1.2 m nearer** (`chair_z` 7.4 to 6.24 = 7.4 x .843; picture animations/commons-speaker-chair-a-b.jpg). It could not be measured by itself (its foot is hidden on every picture); it follows from the same guessed scale, and on the real picture the clerks sit right in front of the chair, as in B. On his Y: the Speaker's marks in the plan (depth 9.0706 less 1.3647), and cameras 5 and 5-stood moved in by the same so the Speaker's picture stays.
