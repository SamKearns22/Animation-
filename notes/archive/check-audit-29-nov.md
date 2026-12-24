# Check audit, 29 Nov (Sam's ask: combine, streamline, delete what serves no purpose)

## What exists (counted from the code itself, not typed by hand)
About 620 automatic checks: 284 small trials of the drawing tools ("kit tests": each proves a tool still catches the
fault that taught it), about 120 shared drawing checks, 60 checks that live inside one film, 28 hand-over checks,
18 background watchers on every message, and a handful of others. Full list: notes/checks/audit.tsv.

## What the records show
- Hand-over checks stopped a hand-over 102 times in the log: cast sheet 48, rulebook 21, kit tests that could not
  run 16, "move this fix to the shared tools" 7, the rest 10. Most of the other ~20 hand-over checks stopped nothing.
- A full run of all kit tests costs 44 minutes of machine time. 172 of 287 take under a second; ten tests take
  1.5 to 4 minutes each (about 17 minutes together).
- The reply checker for plain words stopped 77 replies and let 21 through after one rewrite (mostly unexplained words).
- Sam typed "Override" 25 times, skipping 34 checks: the send guard 6, the proposal route 7, pre-flight 3.
- The background watchers take about 0.05 seconds each; trimming them saves no time, only upkeep.
- Limit: only one film (Brexit) has a per-check record of what each check caught, so "never fired" is a hint,
  not proof that a check is useless.

## Done now
- Deleted two checks nothing ever called: a "man on the ground" contact check (Advance Notice street scene) and
  a "eyes on the horizon" check (stage). 
- Fixed the audit list tool, which crashed on a notes line (so it could not be re-run); it works again and its
  kit test passes.

## Proposed (nothing below done yet; my pick first)
1. One weekly "is the machinery working" report. Today four things report on the same records: the watcher
   (71 promises), the tool health report (14 tools), the rulebook proofs and the audit list.
2. Join the three model guards (model, chat chain, scheduled tasks) into one hook. Same behaviour, one place to maintain.
3. Delete about 15 watcher entries whose "proof" is "used by hand": they check nothing.
4. Join the two code-finder kit tests (150 s and 98 s) into one; stop the 222 s head-move test running until
   Open Wounds is revived (it has been red since 26 Nov).
5. Move the 60 film-only checks into the shared tools as films finish (the hand-over already demands it).
6. Name the cost line what it is, a recorder not a check, and fix the real gap: 43 of 185 cost rows lack a chat id.
Kept on purpose: the seated-leg checks (apart_faults, seated_example_faults) because that work is not closed.

---
## Deeper pass (after Sam's Y) and revised recommendations
Evidence: Open Wounds' flags (24 answered: 20 meant/fine, 4 real; the depth-order check alone printed 270 lines in
13 runs); rule_proofs.json (124 rules: 54 proven, 14 partly, 5 taste, 27 buildable but not built, 24 cannot yet);
kit-test stamps (172 of 287 under 1 s; 10 slow ones about 17 min; critique's 11 tests all instant, merging gains
nothing); 22 of the last 40 saves on the shared copy were only self-written logs; the plain-words checker blocked
77 replies, 117 of its flags single words ("guard", "hook", "eyes"); five older films (russiadent, poker_mon,
shocking, elder_swindon, patriots2) hold 27 checks no other code uses.
Order of value: 1 meant-marks for depth/doorway flags; 2 auto-save of logs; 3 build the checks Sam's notes show
missing (how a head moves, who is a woman, lost background action), ranked from his notes; 4 plain-words list learns
Sam's own words; 5 merge four reports; 6 merge three model stops; 7 delete ~15 empty watcher entries; 8 merge two
finder tests, give the four red tests a saved copy, drop three stale stamp lines; 9 archive five old films' checks;
10 cost-row chat ids. Dropped from the first list: "move all 60 film-only checks to shared" (only ones that can recur).

---
## Stage 1 result: report cards (29 Nov)
Tool: source/checkcards.py -> notes/checks/cards.tsv (331 checks; the 284 kit tests are the proofs, not cards). Kit test
check_cards_cover_every_check passed. Verdicts: ok 127, no kit test found 98, no label 80, not found by the index 26
(checks inside "parts" files; the index cannot see them yet).
Caveats: "no kit test found" means no call path or name in any kit test; a test that runs a whole command may still
cover it. Only Open Wounds has per-check catch records, so false-alarm shares are for that film only. Times exist only
for kit tests, not for each check.
Nothing was changed or deleted in Stage 1.

## Stage 1, part 2 (29 Nov, after Sam's note on recording)
- Per-check records exist for 6 films (Open Wounds 112 lines, Milburn 22, Patriots 5 12, Flying Whales 10, Halo 8,
  Remakes 5); my first statement "only Open Wounds" was wrong in degree. Disgraced has none (pre-flight not yet run
  on it), Grand Theft Autism predates the record (20 Nov). Recording is automatic once a film name is known.
- The gap: the record holds what each check SAID, not whether it was real or meant; that verdict lives by hand in the
  notes tables (Open Wounds: 20 of 24 answered flags meant, 4 real). So "what each check caught" cannot be counted
  automatically for other films.
- Done: each record line now carries 'secs' (the time since the run's previous check ended); kit test
  check_record_times_each_check passed; faults_said_once still passes.
- Sort of the 98 checks with no test: 25 rulebook rows (stage 3 builds them); 29 film-only (22 belong to five
  finished films: archive; 7 others keep until their film is posted); about 12 shared checks the index finds no
  caller for (unreliable: it wrongly lists viewchecks.layer_faults, which does run; each must be confirmed by running
  a film's pre-flight before any retirement); about 30 that run but have no saved example (add one from the fault
  each was built for; docstrings name the note or rule).

## 30 Nov: Sam's answer ("go ahead; no Russia Dent checks; the crowd pack covers rule 2; the rest can stay; continue")
- Moved to shared (source/passcheck.py, kittest pass_checks_catch_their_faults): boxes_pass (cars/vans/bikes), fingers_on_keys,
  neck_in_body. Not moved: Russia Dent's close-up-seen-in-wide (not needed), dressed-alike (the crowd pack covers it).
- Archived (notes/checks/archived-checks.tsv, 22 checks of five finished films; code stays in the film files so a rebuild
  works; cards skip them).
- What each check caught, from the notes (source/checkverdicts.py, kittest verdicts_counted_from_notes): 20 meant and 11 real
  across every film's answered flags; cards.tsv has a real/meant column.
- Found: ten shared checks nothing ever calls (figure.check_feet_on, check_seated, check_on; moves.check_feet, check_facing,
  check_head, check_strike, check_reaction, check_on_floor; solid_seat.rugged_faults). The index's "no caller" list was
  wrong for aliased calls (viewchecks.layer_faults runs as VC.layer_faults); these ten are confirmed by a plain search.
- Not mine, seen on the way: the rule gate refuses CLAUDE.md's new rule "No quick looks; animatics only" (no proof entry).
