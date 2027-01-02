# Reserve job: what sitting people cannot do yet (Sam, 2 Jan 2027: "Add the missing sections of this work into a reserve job"; then "Does the sitting kit need any further improvements added to this list?": parts 7 to 13)

**BUILT, all 13 parts, 2 Jan (Sam: "Please complete reserve jobs in their entirety"). Waits for Sam to pass the sheet: notes/lap-kit-pics/gaps-sheet.jpg (made by gaps_sheet.py beside it).** On branch claude/dreamy-turing-samdxf only, nothing of it on the main line yet. Passed: merge that branch into the main line, then take "on branch ..." out of the catalogue row and lap-kit.md.
The moving clip (gaps-clip.mp4, by gaps_clip.py; `14-16` after the name repaints only those seconds) showed three faults no still had, all mended in the tools the same day: after getting up, `arms: lap` took his hands back to where the lap had been (film_plan.frame: no lap, they hang); a paper on the lap ran through the shoe of an ankle on the knee (blocks_laps.Lap: it leans on the shin, behind that shoe); the first drawing after a cut still had the last shot's chair (the chairs' own run, film_plan.things and physical.chair_at). Lesson: look at the first drawing of a clip before painting the rest, and at the drawing on each cut.
What was found for 5: the nick was the kit's fault, on everybody in a suit turned in; mended for all. For 6: somebody slumped gets up rightly; laps in a close crowd are right.
How each part is asked for, and what is still not drawn: `notes/lap-kit.md`, "The rest of sitting".
The lap itself is finished, passed and on the main line (2 Jan). Read first: `notes/lap-kit.md` (measurements, words, lessons), the MAP of `source/blocks_sat.py`, `guides/satire.md` "The look".

## The parts, the likeliest to be needed first
1. **A mug, a paper, a phone or a book resting on the lap.** Hands on the lap work; a thing on it has not been tried since the lap was made again.
   Do: try each, sat on a chair and a sofa, facing us and turned in, trousers and skirt. Done when it lies ON the thighs (nothing sinks in or floats), stays with them as he turns, and is in his hand before he gets up.
   Photos held: references/sitting/front-armchair-skirt.jpg (a book on a skirt), front-tub-chair-dress.jpg (a book under a hand).
2. **A suit worn unbuttoned, sat and stood.** The kit has no such garment: today a suit is always done up.
   Do: the garment first, stood up, from every side (blocks_wear.two_piece, the side and back views in blocks_flat); then sat (blocks_sat.coat_edge, drape): the two fronts fall beside the thighs, the shirt and tie show down to the belt. It needs its own word in a film's people file.
   Photo held: references/sitting/turned-left-chair-suit-open.jpg. To find: one facing us, one stood.
3. **Legs crossed in a dress or skirt, turned fully in.** A strip of the upper leg shows bare beside the cloth. Facing us or a little turned it is right.
   Do: blocks_skirts.cloth covers both thighs when one lies over the other. See it: `rig.one('d_slim', 'chair', legs='crossed', turned=1.)` in notes/lap-kit-pics/rig.py.
4. **An ankle resting on the other knee (the figure four).** Its own drawing: the shin lies across and the shoe's sole is turned to us.
   Do: a new `legs` word in blocks_poses.sit, beside `over`. Photos held: references/sitting/ankle-on-knee-bench (from behind). To find: facing us, and turned in.
5. **The tiny nick where Hegseth's collar meets his neck,** on the right of the picture (This Again, scene one). There before the laps. Look whether other people in suits have it: if so it is the collar's fault (blocks_flat, `_collar`), not his.
6. **Not looked at closely:** somebody slumped getting up; laps in a crowd on benches close to us (blocks_crowd draws its own).

## The rest of the sitting kit (looked at 2 Jan: notes/lap-kit-pics/sitting-gaps.jpg). Faults first, then what is missing
7. **FAULT: hands on the lap, seen from behind, look like hands on hips.** The elbows stick out. Do: from behind the upper arms hang close and the forearms go out of sight in front (blocks_poses `_st`, 'lap', view back). Photo held: references/sitting/behind-bench-four-people.jpg.
8. **FAULT: turned fully in with the hands on the lap, the near shoulder has a lump in its outline,** worst in a suit, also a jumper. It was there before the laps (the kit at 91ec763 draws the same). Hands by the sides: fine. Do: the shoulder's join in blocks_flat `_arm` when the arm swings forward.
9. **FAULT: leaning back hardly shows, and his back does not touch the chair.** Side on there is a gap; facing us it looks the same as sitting up. Do: `sit(lean=, slump=)` moves the hips forward and lays the back on the chair's back; facing us the shoulders drop and the chin comes down.
10. **Only some seats are in the kit:** chair, bench, desk and car. A film's plan draws only the plain chair by itself (blocks_seats, film_plan `on a chair`). The sofa, armchair, office chair, bar stool and throne on the lap sheet are stand-ins of the test rig. Do: each from every side like the chair, giving a little under him if it is soft, turning if it swivels, its back in front of him from behind.
11. **Hands on a chair's arms.** There is no such resting place for a hand.
12. **Sat on the floor facing us** (legs crossed, or out in front). The kit does it only from the side (blocks_acts).
13. **Somebody or something sat on a lap** (a child, a cat). Nothing exists. Only when a film asks.

## Rules that bite
- House style: flat, one colour a shape, one thin even line; no solid shapes.
- A real photo beside each new part, measured; only photos whose licence allows it are saved (references/sitting/sources.txt), the rest as links.
- Look at every part at the size Sam crops to (a pocket, a button, a hem) before he sees it.
- On your own branch; nothing that changes how a lap looks today goes on the main line until Sam passes the picture. This Again uses it: its scene one must stay as he passed it (compare with notes/lap-kit-pics/scene-one.jpg).
- Show Sam each part on one sheet, ours beside its photo; then its row in the kit catalogue ("A lap, from every angle") loses its "NOT yet".
