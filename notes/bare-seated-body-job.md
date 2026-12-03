# Bare seated male lower body: a kit job (Sam, 2 Dec 2026)

Sam's words: "draw the actual body part, draw it without clothes, just draw a model male lower body part sat down
that you can use for any conceivable male character that we can rely on, and that we can just attach at will, and
then we can put it onto that character and paint it the colours of its clothes."

Kind: a pose kit job (process work: costed on its own line, not against any film). Opus, high effort.
Read: CLAUDE.md; guides/job-packs.md "A pose kit job"; guides/pose-kits.md; source/solid_seat.py MAP; this file.

## Where it stands (what DWP'd chat 2 found)
The solid sitting body (source/solid_seat.py: the MakeHuman body posed on the sitting kit's joints) has only ever been
judged under a jacket and a chair back (Tony, Huw: their bottoms are hidden from the side and behind). Drawn bare,
with no clothes, from five sides (review/dwpd/bare-seated-now.jpg, Huw's build, made by /tmp code: solid_seat.pose
with cloth=False, mode 'legs', yaws 0/35/90/145/180) it fails:
- the waist top is a torn, jagged edge;
- the bottom is a flat shelf, not two round buttocks resting on the seat (side and back views);
- in three-quarter the thighs splay apart and look bent downwards; in the side view the thigh arches;
- the far leg goes dark in the turned views (a shade, reads as a different leg).
DWP'd's screen (source/dwp_screen.py, SEAT_SP = Huw's spec, cut_top) needs this: it wears a tucked shirt and no
jacket, so its bottom shows.

## The job
1. Reference: photos of a seated man in tight clothes (or a figure-drawing reference) from front, three-quarter,
   side, back three-quarter, back; seat at knee height, thighs level. Rules on finding photos: the Plan start card.
2. Build ONE bare seated male lower body (waist to feet) that any male character attaches to: a clean rounded waist
   top, two round buttocks resting on the seat, thighs level and together, knees, calves, feet; one outline; one tone
   per leg (no far-leg shade unless the legs are crossed). Recolour by the character's trouser and shoe colours.
   Prefer fixing solid_seat (the pose, the seat press, the waist) over a new tool; posted films must render the same.
3. A measured check that would have caught the five-sides picture above (torn top, flat shelf bottom, splayed
   thighs), and a kittest.
4. Sheet for Sam: bare, five sides, at phone size and close up; then the same in DWP'd's trousers under the screen.
Look as a viewer at full size at every meeting point before sending (CLAUDE.md, Seeing like Sam).

## Chat 1 (2 Dec): built
- Default tool said at the start: the measured body posed by its joints (solid_seat), clothes coloured on.
- Why it failed, in numbers: the seat top lay 1.5 cm above the thighs' own resting underside (pressed up, bent down
  over the edge: 29 units of sag past the edge); the standing buttocks stopped short of the seat and were flat behind;
  knee poles turned the knees out (1.31 of the hips apart); far leg shaded; the mesh cut along its triangles.
- Built (spec `bare_seat=True`): knees in and straight forward, seat under the thighs where they rest, the bottom's
  backward-facing skin pushed out to two round cheeks then dropped onto the seat, flesh settling onto the seat, one
  tone, a capped round waist, the line between the cheeks up to the waistband (none side-on), no line in the groin
  facing us, tiny line gaps bridged. Posted films: untouched (all behind the flag).
- Check `solid_seat.bare_faults` + kittest `bare_seated_body`: catches all five faults on Sam's picture (redrawn
  exactly), passes the kit from five sides.
- Sheets: review/kit/bare-seated-male-five-sides.jpg (bare), review/kit/dwpd-screen-seated-five-sides.jpg (on DWP'd).
- Left, told Sam: in three-quarter the near thigh's inner line starts in the groin (stray-ink check: one loose end;
  any shirt or jacket hem covers it). Already there before: DWP'd's 'lap' hands sit beside the chair seat, not on it.
- Branches the start listed (only logs and settings tries, no film or kit work; named, not merged):
  claude/wizardly-fermi-27yl91, claude/optimistic-hopper-u0w6tg, claude/r16-floor-all, claude/r16-floor-deny,
  claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc,
  claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9.
- Handover check items not this job's (a separate chat is auditing old tools; left for it, untouched here): the
  film-freeze lines (Disgraced's save, three animations with no film), kittests_faces.py's map, Disgraced's savings
  estimate. App cost: the session record carries no cost figure for this chat (get_session: none).
- Next: Sam's Y/N on the bare sheet; his question 1 (DWP'd's resting hands onto the seat). His answer returns to this
  chat (Opus, medium for notes on it).

## Sam's notes on the sheets (2 Dec), for chat 2 (Opus, medium)
Sam's words: "Much better. Make sure the waist connects to the screen, currently there is a gap. The butt has a line
that goes straight up the middle -- not needed."
- Note 1: DWP'd's screen: the kit's waist top (cut_top = BOT + 4, the capped waist, solid_seat._kit_waist) shows a gap
  under the lid's bottom edge. Find why the check missed it (rule 30: a new check first, red on the sheet Sam saw:
  review/kit/dwpd-screen-seated-five-sides.jpg), then close it (the waist meets the lid in every view).
- Note 2: no line between the buttocks at all (remove the bare-kit cleft labelling in solid_seat.draw, `bot` / `ls`).
  bare_faults' back-view 'shelf bottom' leaned on that line: give it another measure that still catches Sam's old
  picture from behind (e.g. the bottom's width at the seat against its widest), so kittest bare_seated_body holds.
- Chat 1's long test run (kittests.py --changed) was stopped unfinished when the chat handed over: run it again.
- Not yet on the main line: merge claude/bare-seated-body-kit first, then push both.
- Still open for Sam: question 1 (DWP'd's resting hands onto the chair seat: my pick Y). Send him the two sheets
  remade after the notes, with that question.

## Chat 2 (2 Dec): Sam's two notes done
- Merged claude/bare-seated-body-kit into the main line first (log clashes only: both sides kept). Other branches the
  start listed: the same logs-and-settings tries as chat 1 named, plus claude/nice-goodall-jm95e6 (a plain-words log only) and claude/tool-audit-chat2 (the separate tool-audit
  chat's own work: left for it, not merged here).
- Note 1 (gap under the screen). Why nobody saw it: no check looked at where the legs meet the lid; the legs were cut
  4 units under the lid's edge, so the waist's rounded top dropped below the edge where the edge runs higher (in
  perspective). New check `dwp_screen.waist_gap` (the waist's top edge open to the background just under the lid):
  red on the sheet Sam saw (three-quarter, 5 columns at the sheet's size, 17 close up). Fix: the legs are cut 25 units
  up inside the lid (`WAIST_INTO`) and the lid laid back over only what it really hides (the waist above its edge, and
  the body behind its plane; the bottom seen from behind and the lap from the front stay in front):
  `Rig._seated_under_lid`. Green in all five sides, upright and rocked, at sheet and close-up sizes.
- Note 2 (line up the middle of the bottom): removed (solid_seat.draw: the bottom is one soft mass). The back view's
  'shelf bottom' measure is now `_under_fold` (the outline curving back in under the buttocks, share of the width:
  Sam's old picture 0.00-0.02, the kit 0.04-0.05; limit 0.03). kittest bare_seated_body holds both notes.
- Sheets remade: review/kit/bare-seated-male-five-sides.jpg (python3 source/bare_seat_sheet.py OUT bare) and
  review/kit/dwpd-screen-seated-five-sides.jpg (python3 source/bare_seat_sheet.py OUT dwpd, new: reproducible now).
- Still left, as before: three-quarter's one loose line end in the groin (any hem covers it); question 1 (DWP'd's
  resting hands onto the seat, my pick Y) asked again.

Cost line (recorded every handover; shown to Sam only on a problem): film so far 2.5% of a week (2026-12-02)
- Long test run (kittests.py --changed): 56 passed, 9 failed. All 9 are other films' tests (head nods and sizes,
  Huw's mouth, Disgraced's animatic beats, the places paintings, one crash on a missing saved copy 'film/blessed');
  the 8 that ran fail exactly the same on the main line without this chat's changes (run there to compare): already
  there, not this job's; left for the tool-audit chat. kittest bare_seated_body: passes.
- App cost: $1.99 (ledger appcost, within 25% of the estimate). Next: Sam's Y/N on both sheets and question 1; his
  answer returns to this chat.

## Sam's notes after chat 2's sheets (2-3 Dec), done in chat 2
Sam (on a frame from DWP'd chat 4's set, not chat 2's sheet): "Torso still does not combine with screen, a floating
gap between them. It can go up and behind it. Conversely, the arms should come forward and attach to the black screen
side itself. Currently they are behind the screen and liable to clip through it."
- Waist (a note given before: rule 30): why it came back: the picture was drawn by DWP'd chat 4, started before chat 2's
  waist fix reached the main line, so it drew the old cut. Today's code at that angle: waist_gap passes (yaws -15, 10,
  20 tried too). Chat 4 told to merge the main line before drawing the screen again.
- Arms: shoulders moved from 14 inside the lid's edge to on its side (SH_X = HW + 34: the arm's inner edge touches the
  side, never over the page); from the front they are drawn over the lid (ARMS_FRONT), from behind behind it. Check
  `dwp_screen.arm_faults` (from the front none of an arm hidden by the lid; every arm seen touches it): red as Sam saw
  them (23-36% of each arm hidden), green now; kittest dwpd_arms_on_screen_side. Side-on, the poses 'open', 'hips',
  'chest' and both-hands 'note' were already refused by the arm check before (not used side-on); unchanged.
- Sam asked for a reminder to restart this work at 3:30am: it had already passed when the chat came back (5:32), so
  the work carried on; asked him whether to set one for 3:30am tomorrow (question 2, my pick N). DWP'd chat 4 told
  (message) to merge the main line before drawing the screen again.
