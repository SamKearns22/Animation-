# Notes for the next film (file name `huang` only: Sam gives the title; never title it before he does)

## Where things stand (3 Dec, chat 1, Opus: cast build)
- Sam asked (3 Dec): "Build Jason Huang in his iconic leather jacket for our next film. Do not title the film before I do."
  Read as Jensen Huang, NVIDIA's founder and boss (the leather jacket is his trademark); told Sam, waiting for his word.
- Built: his cast (story/huang-people.txt; head facehouse CAST 'huang', hair piece 'back' widened/lifted; face tool pick
  A, 91% likeness; half-rim glasses; the new 'leather' jacket extra in people_famous.py, front and back).
- Sheet sent to Sam: review/huang/huang-cast-v1.jpg (photos, head front and three-quarter, figure in five views).
- Not yet done: the fresh-eye critique (rule 89) on the jacket and the head; no screenplay, no title yet.
- Next: Sam's notes on the cast sheet (Opus, medium); then, when he gives the screenplay and title, the plan chat
  (kitfilm.py begin FILM; rename the files from `huang` to his title).
- Branches named, not merged (logs and settings tries only, no film work): claude/wizardly-fermi-27yl91,
  claude/optimistic-hopper-u0w6tg, claude/r16-floor-all, claude/r16-floor-deny, claude/trusting-babbage-a1n892,
  claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc, claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9.
- Freeze count 'old films reached by the people kit' reads 35 against a baseline of 34 with or without this chat's
  changes (checked by stashing them): the rise was already on the main line; not caused here.
- Cost: the app gave no cost figure for this chat (get_session has no usage); stage 'cast', account letter not asked yet.

## The brief as a checklist
- [x] Jensen Huang built (face from 4 captioned photos, references/faces/huang/who.txt)
- [x] His leather jacket: stand collar with the snap tab, zip off the middle, chest seams, pocket zips, black T-shirt
- [ ] Sam's yes on the likeness and the jacket
- [ ] No title until Sam gives it

## Notes
1. Lesson (3 Dec): the head measurer read his silver hair on light skin as one colour and put the hairline at his
   glasses, so the fringe hid his brows. Now refused (facehouse.measure_head, HAIRLINE_SLACK; kittest
   hairline_not_below_forehead); his head uses the house shape (head=False).
2. Lesson (3 Dec): turned, tall wide hair became a flat-topped shelf (the crown held to the skull and the shell's top rows
   square). Fixed with 'turn_dome' (the shell's top rounded); 'turn_prof' passes view settings per face.
3. Lesson (3 Dec): a piece standing above the body's top edge (the stand collar from behind) was squeezed to a strip by
   the wrapping pen; leather_back draws its collar with the plain pen.
4. Kit test head_moves_sized_from_distance fails on the main line BEFORE this chat's changes too (run on 3d335b9d,
   3 Dec): not caused here; it needs its own look (head nods sized from distance), named for the next chat.
5. Also red before this chat (checked on 3d335b9d): huw_closed_mouth_level. Red in the same run, an older film's own
   script test (Disgraced's lines and gestures), nothing this chat touched: disgraced_animatic3_beats.
6. Red in the same run: places_from_a_description (sets differ by ~1% of pixels). No set code was changed in this
   chat; NOT re-run on the old version to prove it was already red (cost): the next chat should check it.
7. Sam on cast v1 (3 Dec): (1) "The likeness needs work. Just like in DWP with the bob, you are clearly using the wrong
   tool for the hair" -> build his hair as ONE solid 3D haircut round the head, every view cut from it (bob3d's way),
   not flat pieces per view. (2) "I want an open jacket look, black t-shirt beneath." (3) three layers: Y.
   (4) body plan: explain further (sent). (5) other creatures' body plans only when needed: Y. (6) new pieces in BOTH
   the shared code and a frozen copy in the film's own files; the code checker must tell shared from film-specific.
   (7) goal: design so finished films cannot be compromised, making the re-check of old films pointless.
   Sam asked to synthesise and confirm before starting: summary sent, waiting for his Y.
