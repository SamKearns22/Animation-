# Building blocks, job C: body, movement, acting, two people (steps 2, 4, 202)
(Tool job, process cost: `ledger.py appcost blocks-body COST_USD --stage process`. One of three side-by-side jobs of the building-blocks trial.
The whole trial, Sam's words and the finish are in `notes/building-blocks.md`: read it first, it is one page.)

## Where things stand (overwrite at every handover; 15 lines at most)
- **Rules that bite next:** 86 (learn first), 93 (checks advise), 105 (a fix is checked by its own detector)
- **Done (chat 1):** the body (nine builds, five outfits, any turn); everyday moves; twelve hard moves, two joined sequences; six feelings; fight, shove, carry. Pictures: notes/blocks/pictures/.
- **Next, in order:** (1) blind test FIRST, before the rest of these notes: name the 20 rows in notes/blocks/blind/sheet-1.jpg and sheet-2.jpg, write the guesses under Notes, then open key-open-last.json; redraw what you missed. (2) the small faults below. (3) part 6 stretched drawings on fight and trip, with and without. (4) part 7 the test scene, if job A has made version 0. (5) the reels, results-body.md, the finish.
- **Faults seen, not mended:** shove: she backs off out of the picture (shorten her steps, hit_back's travel; hold the end); a dot on top of a bald head seen from above; fingers clog black when a person is small (scale the hands' lines as the face's are, blocks_body.shapes); hands' turns jump a little in lift and throw; the fight has no sound or dust, and he should look at the man he floored.
- **Needs Sam:** nothing. Make each choice, write it under Choices, go on.
- **Read:** notes/building-blocks.md; the brief below; the MAP at the top of each blocks file.
- **Open rule requests:** none
- **For Claude:** `blocks_reel.py strip|clip|beside`, `blocks_duel.py strip|clip`; a clip takes about 5 s. Learned moves are in blocks_moves.npz (recordings are not in the project; LEARNED names each, `blocks_moves.py learn FOLDER` rebuilds from archive.org Huge_FBX_Mocap_Library).

## The brief
Why: the old body has a stiff trunk, five fixed angles and about seven separate versions (sitting, lying, leaning). The Birthday remake's dancer
(chest and hips blocks on a bending spine, planted feet, constant limb lengths, one depth buffer, one ink line, fingers) reads well in six
moves, but only for four people in suits, mostly front on.
In this order, each part looked at enlarged beside real pictures before the next, and pushed when it stands:
1. **The body for anyone:** an invented man and woman, then heavy, slight, tall, elderly; suit, jeans and T-shirt, dress, coat; any turn including
   side and back; the paper look and house line. Fingers (Sam's Y, 22 Dec).
2. **Everyday moves:** walk (side, three-quarter, towards camera), sit down and stand up, point, stumble. Pose by pose from real pictures, then
   in-betweens with weight, wind-up, follow-through, late cloth and hair. 12 drawings a second.
3. **Complex human movement: the heart of this job (one of Sam's three priorities).** At least eight hard moves, each beside its real reference: run and stop
   dead, trip and fall flat, get up off the floor, climb over something, throw, a full spin, lift something heavy, stagger back from a hit. Then two joined-up
   sequences of four or more moves with no pose jump between them (run, trip, fall, get up). Each needs: real key moments, weight on the right foot, chest
   against hips, arcs, wind-up, follow-through, overlap, contact that holds, clothes and hair arriving late. Then a five-line recipe for learning the next one.
4. **Acting with the whole body:** six feelings where face, shoulders, chest and hands act together, readable with no sound.
5. **Two people together, last:** a shove, a carry, and a fight of several exchanges. Each body gives and pushes back. Unproven: say honestly how it went.
6. **Stretched drawings (202)** on the fight and the fall: with and without, side by side, as a style choice for Sam.
7. Draw the test scene (job A makes version 0) with the new body, beside version 0.
Pass marks: an invented man and woman walk, sit, turn and stumble convincingly; each move, the hard ones above all, can be named from its strip by a chat that has not been told (this job's next chat).
No realistic 3D body (Sam, 25 Nov: "The 3D looks much worse"). Expected cost 9 to 13% of a week, over several chats.

## Choices made without asking (one line each: what, why)
- Movement comes from recordings of real people (Carnegie Mellon's motion library, "free for all uses"; the copy on archive.org "Huge FBX Mocap Library"), not only pictures: a photograph gives a pose, a recording gives the weight and timing too. The drawing stays flat and ours; only how the bones turned is used.
- A GitHub copy of the library was refused when asked for (22 Dec), so it was not used, nor the archive copy of that same GitHub project. The archive.org set holds subjects 1-15 and 102-144 only: no recorded fall, slip or two-person scene. Those are posed.
- New files beyond the two named: blocks_engine.c (drawing, cloth), blocks_mocap.py (reads recordings), blocks_reel.py (the moves put together), blocks_moves.npz (the learned moves' bones).
- Heads are simple stand-ins of the same kind as the body (any turn, a face that acts); job B's faces replace them.
- Muybridge's photographs (1907 book, archive.org) were looked at for throwing, wrestling and boxing poses, never saved: the people in them are undressed.

## Notes
- Chat 1 (22-23 Dec, session_01J1JB7VkUwuucLR8C4PaSWF): about 2.4% of a week by the cost watch. The handover check's four items (beat sheet, shots, camera plan, board) are for films; this trial has none.
### Recipe: learning the next move (five lines)
1. Find it in the recordings' list (cgspeed.com "motions list"); fetch that one file; look at its stick-figure strip (`blocks_mocap.py strip`).
2. Add it to LEARNED with its start and end; `learn`. Recorded on a raised mat: add 'settle'.
3. Set it down facing the right way, `push` the poses, `retime` so the strong pose is held and the change is quick.
4. `join` it to what comes before; add the face, the fingers and what is held; `fit` plants the feet.
5. Lay the strip under the real one (`beside`), look, and only then film it. No recording: `pose` key poses, starting from a real move's last drawing.
### Blind test (chat 2, 23 Dec): 18 of 20 named from the strips, before the key was opened
- **Missed 1:** row 1, the laugh: I wrote "a heavy man dancing at a party, arms up, sways, bows over" (arms overhead read as dancing).
- **Half, counted as missed:** row 5, the stagger back from a hit: I wrote "startled, recoils, then walks on; could be pushed or hit". Nothing shows the blow, and the end reads as a walk.
- **Right but unsure:** row 2, joy ("dancing or jumping for joy, unsure which"). Row 3: named the slip and the fall, not that a ball did it.
- Right and sure: sly, heavy, fury, climb, sad, stop, leap, spin ("a dance with a turn on one leg"), fear, dive, point, get up, trip, sit, throw, kick.
