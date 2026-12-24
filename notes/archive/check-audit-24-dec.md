# Check audit, 24 Dec (Sam: "are those checks pulling their weight and catching anything, otherwise they should just go")

Job sheet: notes/archive/check-audit-job.md. Counted from saved records, not opinion. "No record" is said where there is none.

## How many
837 rows in the code (checkaudit.py): 563 kit tests, 164 shared drawing checks (a few rows are drawing pieces matched by name),
21 hooks, 21 film-only, 30 rulebook rows, 38 others.

## What each group caught
| Group | Lines printed | Real | Cost | Verdict |
|---|---|---|---|---|
| Kit tests (563) | 95 test marks since 3 Dec (kittest-marks.tsv) | 7 marks, about 5 separate breaks: finder x2 = 1, size check x2 = 1, watcher promises, CLAUDE.md sentence, crossed knee | 122.6 machine min whole; 72 slow tests (20 s+) with no real mark = 91.8 of it | ask |
| ... the same | 47 marks "out of date" (the test was wrong), 48 "known" (red already, left) | 0 | | |
| ... before 3 Dec | kittests reds log: 19 tests red | not recorded which were real; notes name some catches while building | | no record |
| Solid room THROUGH | 565 (mostly one set re-saved: 72 x 6) | old robber film: door and post crossings. Coplifting's shop: Sam 9 Dec, "all false positives" | mended 10 Dec: 21 to 0; 0 lines since in the saved results | keep |
| Solid room SEEN | 46 | same mend; 7 to 0 in the shop, robber's vanishing hand caught | 0 since 10 Dec | keep |
| Solid room LAYER | 96 | 0 on record; 4 answered false (Coplifting) | loudest since 10 Dec | ask |
| Solid room LOOK | 53 | 0 on record since built (it was built for Sam's robber note, 8 Dec) | | ask |
| Clipping check (order by distance) | 37 | Vetoed: 9 answered, 9 false. Patriots 5's pre-flight: most false, 17 of 20 gone after mending. Mended again 24 Dec | | keep, watch the mended one |
| Body check | 153 (50 different) | 15 answered in the notes, 15 real (Brexit is Done) | | keep |
| Picture checks (hands, looks...) | 798 | Brexit about 3 answered real; Coplifting, Birthday, Vetoed none | already off by default (24 Dec) | done |
| Acting check | stopped Patriots 5 | 7 skips under Sam's overrides; Sam, 2 Dec: "not functional" | about 10 min a run | ask |
| Fresh-eye critique at the send | 16 send-guard skips in the log, with the body and clipping lines | not separable from the log | | no record: keep |
| Handover: notes row missing | 12 + 7 | real: Sam's notes not written down (Birthday, Dumbsday, Commons) | seconds | keep |
| Handover: catalogue row | 57 | real upkeep each time (a new tool the finder would miss) | seconds | keep |
| Handover: cast sheet | 526 (77 different) | not recorded | re-printed unchanged | no record |
| Handover: "move to shared" | 490 (158 different) | no fault in a picture; 176 lines were one posted film, 6 Dec | | ask |

Looked at (24 Dec): 18 saved frames where LOOK or LAYER spoke (Dumbsday animatics 4 and 6, Patriot Christmas animatic 4). None showed a
fault: LOOK reads a fighting stance as a reach; LAYER named hands that are drawn in front. A sample, not every line.

## Gone today (nothing called them, in code or tests; confirmed by plain search, first found 29 Nov)
figure.check_feet_on, check_seated, check_on; moves.check_feet, check_facing, check_head, check_strike, check_reaction, check_on_floor;
solid_seat.rugged_faults. Their lines in guides/figure-rig.md went too. No minutes saved: they never ran.
Kept: solid_seat's other picture tests, facehouse_c.doll_faults, touching.check_side, castsheet.seated_example_faults (a kit test uses each);
poker_mon's seven (a finished film's own file).

## Quieter today
The start and handover print finished videos with no film as one line, not one a file (24 of 40 lines at this chat's start).

## Not done
- Rulebook lines naming a check now gone: searched rules 6 and 59 in the rulebook's tables; the wording left is in rule-history (history, kept).
- 402 of 563 kit tests were already waiting to run before this chat changed anything (about 117 machine minutes).
- Job item 5 (shoulder_join_one_line fails after render_leaves_no_old_file): NOT reproduced. The pair passes in both orders (24 Dec). A before/after
  look at the drawing modules' settings found one thing left behind, views.HC_HOOK, which did not fail it. The neighbour that breaks it is not found.
- Tests run on this change: shoulder_join_one_line, render_leaves_no_old_file, stray_ink, leg_tone passed; knee_one_shape red with the same number as
  its 20 Dec mark (0.52 at 400,1456); finished_films_keep_their_bookmark and maps_on_big_files red, both known before. The whole kit was not run.

## Sam's answer, 24 Dec, and what went
"take out every single check that either is invalid, is not functional, has not caught anything for the last 10 films. Strip everything away that
doesn't serve a direct, consistent, and useful purpose. I am shocked by the idea that only 7 out of 563 checks are useful to us. As in the past, I've
asked over and over again for these checks to be analysed. But no matter, I'm glad you're catching them now, but we need to get all of this useless
stuff out of the way and only keep what creates quality, economical films."
- **Kit tests: 571 to 6.** Kept (a real catch on record): knee_one_shape (red since 20 Dec, a real fault still open), early_move_size,
  body_check_back_view, dearest_things_named, crowd_mix_sits_on_the_bench, finder_reaches_shared_nod. Four more had caught something once but were
  permanently red with nobody acting (crowd_pool, claude_md_sentences_never_lost, finished_films_keep_their_bookmark, head_moves_not_comic): gone.
  Honest limit: catches were only written down from 3 Dec, so an earlier catch by one of the others is not on record.
- **Solid room:** LOOK, LAYER, ITEMS, SIZE gone; THROUGH, SEEN, OWN (built 24 Dec) stay.
- **preflight.py** rewritten: 4 checks (captions, real sizes, Hook Text, head moves). The other 40-odd parts, the pass stamp and the render lock are gone.
- **finish.py:** proposal, kit-test, acting, screen-acting, paper-look, covered-sign and could-not-test gates gone. Kept: swears, note fixes, Hook Text, pop finder.
- **Send:** prop sheet, touch and clothes-photo nags gone. **Start and handover:** broken list, finished-film counts, ready card, kit marks gone.
- **Cast sheet:** crotch, teeth, seated, one-part and blind-judge looks gone; the build and front/three-quarter match stay.
- 28 whole tool files deleted; all of it is in git before 24 Dec.
- **Kept though under ten films old, because Sam asked for each this month:** swears beeped (19 Dec), a note's own detector (21 Dec), flat 2D (23 Dec), paper look on stills (3 Dec).

## Done last (Sam: "Go ahead", 24 Dec)
Reply-time hooks for propose.py, plangate.py, watcher.py, touch.py and triggerguard.py switched off; plangate.py, watcher.py, triggerguard.py deleted.
Not judged one by one: about 130 small check functions inside the drawing kits and finished films' code (nothing runs them as a step of their own),
and the cost guards (limits, model, search reminder, cost watch). The fresh-eye critique has no catch record.

## Why the checks piled up (Sam, 24 Dec), and what still fed it
"for the longest time in this project ... particularly in the months of October and November, whenever we encountered a problem, Claude's first response would be to, okay, we'll add a
check. ... It was an automated response." "if it's not going to accomplish anything or serve a purpose, we don't want it there. We don't want it to be a knee-jerk reaction to a problem
because if it goes against the philosophy of right first time."
Found in our own forms the same day, and changed: every note of his had to name "the check that should have caught it" before a chat could end; a rule counted only with "a working
check"; "first improve the check that missed it"; a repeat note meant "a check is missing: add it"; the end-of-film pass asked for "the check that missed it". Each now asks which tool,
step or guide let it happen, and what was changed there. Rule 105 (a detector for every note, his ask of 21 Dec): settled by his answer, "it's really contextual, because if the check is useful and it works,
then I'm open to it": before and after compared for every fix; a detector only where a fix has failed once, the eye can't judge it, or it will serve other films.

## Correction, 24 Dec 12:55 (found by the remaining-checks chat, confirmed here)
This audit kept the body check for its 15 real catches (Open Wounds, November). It had been off unless asked for since 26 Nov: all 66 saved records from 4 Dec on say "checked: False"
with 0 faults, yet each render printed "clean". The audit read the old catches and did not look at whether it still ran. Taken out that day (`notes/checks/verdicts.md`).
