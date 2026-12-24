# Check audit, 24 Dec (Sam: "are those checks pulling their weight and catching anything, otherwise they should just go")

Job sheet: notes/check-audit-job.md. Counted from saved records, not opinion. "No record" is said where there is none.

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

## Waiting for Sam (asked 24 Dec; nothing below is taken out without his Y)
1. The 26 kit tests of a minute or more with no real catch on record (65 of 122.6 machine min). List: kittest-stamps.tsv seconds >= 60, less
   head_moves_not_comic, early_move_size, knee_one_shape (real marks).
2. Solid room LOOK and LAYER (world.py); THROUGH and SEEN stay.
3. The acting check (actcheck.gate in finish.py).
4. Handover's "move to shared" lines.
5. Cast sheet lines and the fresh-eye review: no record of real or false; keep, and write real/false beside each from now on.
