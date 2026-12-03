# Kit-test marks (tool job, Sam's Y, 2 Dec 2026)

Kind: a tool job (process work, its own cost line; no film shot touched). Opus. Chat session_01U3pKR1GzKRcnbHFWwQSeD5,
branch claude/kit-test-marks. Merged at start: claude/nice-goodall-jm95e6 (logs and a plain-words example, Sam's Y).
Other branches the start listed hold only log lines (plainwords.log, chainguard.log) or the two r16-floor settings
trials: named here, not merged.

## Where things stand
- [x] 1. Every kit-test red gets one word (source/kitmarks.py, notes/kittest-marks.tsv): real / out-of-date / known
  (owner, 7 days). Unmarked or overdue reds stop the handover; known ones print as one KNOWN line. See Details.
- [x] 2. head_moves_not_comic, early_move_size: caught a real break in the move-size check (blinks, 29 Nov); fixed in
  movesize.py. Open Wounds is POSTED (Sam, 3 Dec: "That film is finished"; I had marked its small nods "known,
  unfinished": wrong, I read its stale notes, not the finished-films list). Tests now accept exactly its five shipped
  small moves (BREXIT_POSTED_SMALL); both green, marks closed. kitmarks refuses "known" on a finished film.
- [x] Found: the finder sent "head-bob" to the new bob haircut (bob3d.py); fixed in page.py; marked real, closed.
- [x] 3. Sam Y to all (3 Dec): guard_one_correction, guard_labelled_list, estimate_checked_after_next_film removed.
  My Lost line for 1 was wrong (I said the live stop's one-resend rule was tested apart; it was not): rule N29 now has
  plain_words_one_resend on the live plain-words stop. estimate_faults keeps a 'named' watcher promise.
- [x] Account: C (ledger account set C; appcost rerun).
- [x] Sam, 3 Dec (third time): the film is "Open Wounds": the old title replaced in every file but Sam's own saved
  words; source/data/titles.json; plain-words stop on old names and file labels (kittest plain_words_film_title).
  File labels (brexit-is-done, brexit_is_done) unchanged: the posted film's saved copy is recorded under them.
- [x] Found: watcher_catches_last_weeks_four red (catalogue_faults and costbook.py had no promise): lines added, green.
- Open rule requests: none.
- Branches the start listed, named (log lines or settings trials only, not merged): claude/wizardly-fermi-27yl91,
  claude/optimistic-hopper-u0w6tg, claude/r16-floor-all, claude/r16-floor-deny, claude/trusting-babbage-a1n892,
  claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc, claude/jolly-ramanujan-2lcl2o,
  claude/upbeat-dirac-w16tn9. Merged: claude/nice-goodall-jm95e6.

## Details
- [x] 1. Every kit-test red gets one word, kept in notes/kittest-marks.tsv (source/kitmarks.py): real (fix before the
  film goes on), out-of-date (update the test), known (owner, 7-day limit). The printout: an unmarked red has a
  ">>> NEW RED, NOT MARKED" line under it; known ones in their limit print as ONE line (`KNOWN a,b: ...`); a known one
  past its limit prints in full again. The handover stops on an unmarked red, a known one past its limit, and a real
  or out-of-date one red at two handovers in a row; a known one in its limit never stops it. A chat's start prints
  the open marks (watcher.start_lines). A marked test that passes gets a 'green' row; `kitmarks.py count` says per
  test how often it went red and how often it caught a real break. The final's gate is unchanged: a known red still
  blocks any final (it guards shared drawing code). Kittests kit_reds_marked, kittest_red_twice_stops_handover
  (rewritten for the marks); rulebook row 90 and the catalogue name them; watcher promise for kitmarks.py.
- [x] 2. The two long-red head-move tests (head_moves_not_comic, early_move_size): they caught a REAL break. On 29 Nov
  (commit 93cc8c4a, views_c._is_white) the recorder began to see house heads' eyes, so the move-size check measured a
  frame with eyes open at the eyes and a blink frame at the mid-face point, ~45 px away: Kemi's 6 px nod read 74 px.
  Fixed (movesize._travel: the same point in both frames, the mid-face point the house sizes were set on). Readings
  are back to exactly 27 Nov's; Disgraced's move-size result unchanged (none before, none after). head_moves_not_comic's
  old-amounts half was also out of date (chat 39's nod rescale, 26 Nov 22:44, makes 5 of the 6 old amounts too large,
  not 6): updated, each of the five named. What is left is the film's own small nods (Kemi 17.55 s 6 px, 22.82 s
  3 px, Blair's preen 28.83 s 7 px; need 10+): both marked known, owner Open Wounds, limit 10 Dec.
- [x] Found on the way: tool_health_finder_head_bob / finder_reaches_shared_nod red: the new solid bob haircut
  (bob3d.py, 2 Dec) took Sam's note "It's not a nod, it's a head-bob" away from the nod drawing. Fixed in page.py
  (HEAD_BOB: a head that bobs is a nod; 'bob' alone, the hairstyle, untouched). Marked real.
- [ ] 3. Paperwork tests that guard nothing: all 124 in kittests_handovers/_health/_proposals/_running checked (what
  each calls, whether that is still switched on or used). Three found, put to Sam as one numbered message; removal
  only on his Y, each with its Lost line:
  1. guard_one_correction: the automatic stop that held back an unchecked proposal and asked for one "Correction:"
     line. That stop is off since Sam's 26 Nov word ("on request, never an automatic stop"); the plain-words stop has
     its own one-line correction, tested apart. Lost: if the automatic stop is ever switched back on, that part is
     untested.
  2. guard_labelled_list: replays the same switched-off stop on its 51 past stops. Lost: the same.
  3. estimate_checked_after_next_film: the one-time reminder to bring back the 27 Nov savings estimate after the
     next posted film. Done 2 Dec (notes/cost-spike-fix.md "Estimate checked"). Lost: nothing (the reminder is spent);
     its watcher promise line goes with it.
  Kept (checked, still guard something): proposal_route_hook (also tests the by-hand proposal route Sam can ask
  for), practice_mode (tests that those stops stay off), the rest.

## Sam's reminder ask (3 Dec)
"Set reminder to restart this work at 3:30am on whatever chat it is on." Asked at 05:33 UK time (3:30 had passed).
This chat has no tool that can wake it at a set clock time (the longest wait it can set is about 2 hours); said so.

## Next
Read: this file only (not a round of film notes, so no fix pack: settled at this handover). On Sam's answers: delete the tests he says Y to (and the watcher promise for estimate_faults),
run kittests --touching on what goes, set the account letter, push to the main line. Opus medium.
