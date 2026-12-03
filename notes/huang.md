# Notes for the next film (file name `huang` only: Sam gives the title; never title it before he does)

## Where things stand (3 Dec, end of chat 1; chat 2 next: Opus, high effort, a new build)
- Sam said Y to all (3 Dec): the summary in note 7 is right; "the task outlined below" was the body plan; hair and
  jacket first, the frozen-copy system after. Hair rule made permanent: rulebook rule 97 (one solid 3D haircut).
- Chat 2, in order:
  1. Jensen's hair as ONE solid swept-back haircut (tall at the front, sloping to a short back, sides over the ears),
     every view cut from it: bob3d.py's method made general for any haircut (the start of the human body plan's
     hair part). Checked from 0, 45, 90, 135, 180 against his photos before Sam sees it. Drop the 'back' piece
     tweaks (back_wide, back_skew, turn_dome, turn_prof) from his CAST entry once the solid hair draws him.
  2. The jacket worn OPEN: fronts apart collar to hem, the black T-shirt showing all the way down, the zip on one edge.
  3. New pieces in BOTH the shared code and a frozen copy in this film's own files; the code checker told apart.
  4. Send Sam cast v2 (with the house paper look: house_look.for_sam) and ask Y/N.
- After: the frozen-copy system for finished films (Sam's 6 and 7), its own job, stage "process", costed apart.
- Kit tests red before or outside this chat: notes 4-6.
- Open rule requests: none (rule 97 written 3 Dec; its proof is planned for chat 2).
- Branches named, not merged (logs and settings tries only): claude/wizardly-fermi-27yl91,
  claude/optimistic-hopper-u0w6tg, claude/r16-floor-all, claude/r16-floor-deny, claude/trusting-babbage-a1n892,
  claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc, claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9.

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
   Sam asked to synthesise and confirm before starting: summary sent; Sam: "Y. Make this our standard way of
   building hair for the future. Y to all."


| not kit | huang-people.txt | Jensen Huang cast v1, not yet approved by Sam (his hair is being rebuilt, rule 97); it goes in the catalogue once he says Y |

Cost line (recorded every handover; shown to Sam only on a problem): film so far 3.08% of a week (2026-12-03)
