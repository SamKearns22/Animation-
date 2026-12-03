# Notes for the next film (file name `huang` only: Sam gives the title; never title it before he does)

## Where things stand (3 Dec, end of chat 2; chat 3 next: Opus, high effort, a new build)
- Sam on cast v4: "good enough" (catalogue rows written). Asked 1 (hair: do the better hair next?) and 2 (after:
  screenplay or the frozen-copy job); Sam answered "1" (3 Dec): taken as question 1, answer 1 = do the better hair
  next. Question 2 still open: ask it again with the hair result, in the same message.
- Chat 3, in order: make his hair truer to the photos (note 14): (a) loose ends and tufts made ON the solid cut
  (hair3d), so they turn with his head; (b) the cut's numbers fitted to his hair's outline traced off each photo
  (front, three-quarter) instead of by eye; (c) a side parting and a sideways sweep with a wave over the forehead,
  a little fullness above the ears. Check side by side with the photos at one size (as a viewer, phone size first,
  then full size), every view 0-180, before Sam sees it. Keep the frozen copy (frozen.py freeze huang) and the kit
  tests solid_haircut, grin_small_same, solid_bob green. Then send Sam cast v5 (house_look.for_sam) and ask Y/N plus
  question 2. Estimate given to Sam: roughly 3% of a week.
- Chat 2 built (Opus, high): (1) his hair as ONE solid swept-back 3D cut (source/hair3d.py, CUTS 'swept_back';
  bob3d's way made general: a haircut = edge, thickness over the top front to back, thickness near the edge; every
  view, front included, cut from it). His CAST entry: cut='swept_back' (the 'back' piece tweaks dropped).
  (2) The jacket worn OPEN (people_famous.leather_top): fronts apart collar to hem, the black T-shirt all the way
  down, the zip's teeth on his left front's edge, its pull at the hem. (3) Frozen copies: source/huang_hair3d.py and
  source/huang_jacket.py (source/frozen.py freeze/status: the film's own copy vs the shared code, with the shared
  fingerprint); page.py already counts source/huang_* as the film's own. (4) Cast v2 sent with the paper look:
  review/huang/huang-cast-v2.jpg. Kittest solid_haircut (rule 97's proof) passes; solid_bob passes.
- Next: Sam's Y/N on cast v2. On Y: the catalogue rows (hair3d 'swept_back', the open leather jacket, frozen.py).
  On notes: a notes round (Opus, medium).
- After: the frozen-copy system for finished films (Sam's 6 and 7), its own job, stage "process", costed apart:
  the film's drawing routed through its own copies (now the copies are kept, not yet drawn from).
- Kit tests red before or outside this chat: notes 4-6, 11.
- Open rule requests: none.
- Branches named, not merged (logs and settings tries only): claude/wizardly-fermi-27yl91,
  claude/optimistic-hopper-u0w6tg, claude/r16-floor-all, claude/r16-floor-deny, claude/trusting-babbage-a1n892,
  claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc, claude/jolly-ramanujan-2lcl2o,
  claude/upbeat-dirac-w16tn9. Merged at the start of chat 2: claude/tender-newton-ocheri (DWP'd notes).

## The brief as a checklist
- [x] Jensen Huang built (face from 4 captioned photos, references/faces/huang/who.txt)
- [x] His leather jacket: stand collar with the snap tab, zip off the middle, chest seams, pocket zips, black T-shirt
- [x] Sam's yes on the likeness and the jacket (cast v4, 3 Dec: "good enough"; the hair could be truer)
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
8. Lesson (chat 2): the solid hair's points bunch where the head's rings turn side-on, leaving thin gaps across
   the screen; read as "head nearer", they split the side hair up to the crown. Grown over, then the outside taken
   back (hair3d.seen_mask). And the head's depth must never be spread wide (it stood up through thin side hair).
9. Lesson (chat 2): thickness read by ANGLE round the head stood up as a spike at the crown (every angle meets there);
   read by where the point is front to back, it cannot.
10. Lesson (chat 2): the pixel check could not tell the old flat hair from the solid one (both one piece, no ink
   inside, same top). Sam's note was about the TOOL, so the guard reads how hair is built: hair3d.flat_hair flags a
   new film's person with no solid cut (kittest solid_haircut). And the cast match check called his skin "0.52 tall
   front, 0.17 turned": his hands were 11% / 10% of his skin, either side of its 90th-row cut; now a real part
   (2% of the colour) counts whole (castsheet.measures; selftest still catches Sam's saved notes).
11. Chat 2's run of the tests its changes touch (94 run, 39 min): 85 passed; red head_moves_sized_from_distance,
   huw_closed_mouth_level, disgraced_animatic3_beats (notes 4-5, red before), and solid_crop_same (no module
   sheet_solid), fold_stub (a missing example picture), people_from_a_description (no git ref film/blessed in this
   copy), shoulder_cap_seen: these four checked on 46aa03b9 (before chat 2): red there too. Not caused here.
12. Lesson (chat 2, Sam on cast v2's full figure: the grin "too wide and weird"; the close-up "okay"): the grin was
   the same width (59% of the face) at both sizes, but the house's lines shrink slower than the drawing (Pen.w), so
   on the small figure the outline and top lip took 24% of the mouth against 11% close up and covered the teeth: a
   flat wide band. Why nobody saw it: no check compared a face part between the close-up and the full figure, and I
   looked at the close-ups. Now: a new film's grin (kit_house grin_scaled, people.install) shrinks its lines with the
   mouth below the close-up's size and drops the top-lip line when small (faces.house_mouth); kittest grin_small_same
   (catches 24%, passes 17%). Frozen: source/huang_mouth.py. Looking lesson: compare each face part at full figure
   size against the close-up, side by side at one size.
13. Lesson (chat 2, rule 30: the same mouth noted twice): the first fix read "too wide" as a LOOK (the lines) and,
   having measured the width as the same share at both sizes, never touched the width. Sam meant the width: his grin
   was 1.12 times the mouth measured off his photos (house_mouth's default). Now wide=1.0 (his CAST entry), 11%
   narrower. Lesson: when Sam names a size, change that size; a measurement that says "the same at both sizes" says
   nothing about whether it is right.
14. What his hair still lacks against the photos (said to Sam, 3 Dec): the photos' hair has a soft, uneven outline
   (tufts and loose ends), sweeps up from a side parting and over to one side with a wave over the forehead, and puffs
   out a little above the ears; ours is a clean, even, nearly symmetric shell with a hard edge across the forehead.
   To learn: (a) an uneven edge made ON the solid (tufts that turn with the head, never painted per view); (b) the
   solid's numbers fitted to his hair's outline traced off each photo (front, three-quarter) instead of set by eye;
   (c) a parting and a sideways sweep in the cut. Then a side-by-side check against the photos at one size.
7. Sam on cast v1 (3 Dec): (1) "The likeness needs work. Just like in DWP with the bob, you are clearly using the wrong
   tool for the hair" -> build his hair as ONE solid 3D haircut round the head, every view cut from it (bob3d's way),
   not flat pieces per view. (2) "I want an open jacket look, black t-shirt beneath." (3) three layers: Y.
   (4) body plan: explain further (sent). (5) other creatures' body plans only when needed: Y. (6) new pieces in BOTH
   the shared code and a frozen copy in the film's own files; the code checker must tell shared from film-specific.
   (7) goal: design so finished films cannot be compromised, making the re-check of old films pointless.
   Sam asked to synthesise and confirm before starting: summary sent; Sam: "Y. Make this our standard way of
   building hair for the future. Y to all."


| kit | huang-people.txt | Jensen Huang cast v4, Sam: "good enough" (catalogue rows written 3 Dec) |

Cost line (recorded every handover; shown to Sam only on a problem): film so far 3.08% of a week (2026-12-03)
