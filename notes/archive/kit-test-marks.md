# Kit-test marks (tool job, Sam's Y, 2 Dec 2026)

Kind: a tool job (process work, its own cost line; no film shot touched). Opus. Chat session_01U3pKR1GzKRcnbHFWwQSeD5,
branch claude/kit-test-marks. Merged at start: claude/nice-goodall-jm95e6 (logs and a plain-words example, Sam's Y).
Other branches the start listed hold only log lines (plainwords.log, chainguard.log) or the two r16-floor settings
trials: named here, not merged.

## Where things stand
- [x] 1. Every kit-test red gets one word (kitmarks.py): real / out-of-date / known (owner, 7 days; never a finished film).
- [x] 2. The two nod tests: real break in the size check fixed (blinks, 29 Nov); Open Wounds is posted, its five
  shipped small moves accepted; both green.
- [x] 3. Three paperwork tests removed (Sam Y, 3 Dec); rule "One message, never twice" tested on the live stop.
- [x] Open Wounds by its title in every file but Sam's own words; old names stopped in messages (titles.json).
- [x] Found and fixed: finder head-bob (bob haircut); two tools with no promise line. Account: C.
- [x] Right first time replaces Seeing like Sam (Sam's Y, 3 Dec): CLAUDE.md, rulebook, rule history, fix pack step 4,
  rule proofs RFT0-RFT6 (status next). Step 0 opened in a fresh chat (notes/proposals/right-first-time.md).
- Open rule requests: none.
- Named, not this job's: FREEZE lines at this handover (people kit reach 34 -> 35; animations/dwpd-animatic.mp4 not
  in films.json) and huang_hair3d.py with no MAP come from the DWP'd and Huang chats' work, not this one.
- Branches named: claude/wizardly-fermi-27yl91, claude/optimistic-hopper-u0w6tg, claude/r16-floor-all,
  claude/r16-floor-deny, claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp,
  claude/lucid-archimedes-z91suc, claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9 (logs or trials only).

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
     next posted film. Done 2 Dec (notes/archive/cost-spike-fix.md "Estimate checked"). Lost: nothing (the reminder is spent);
     its watcher promise line goes with it.
  Kept (checked, still guard something): proposal_route_hook (also tests the by-hand proposal route Sam can ask
  for), practice_mode (tests that those stops stay off), the rest.

## Sam's reminder ask (3 Dec)
"Set reminder to restart this work at 3:30am on whatever chat it is on." Asked at 05:33 UK time (3:30 had passed).
This chat has no tool that can wake it at a set clock time (the longest wait it can set is about 2 hours); said so.

## Next
None: the job is done. Sam's 3:30am reminder (4 Dec) comes back into this chat.

Cost line (recorded every handover; shown to Sam only on a problem): film so far 1.23% of a week (2026-12-03)
- READ line: no next chat (job done), so no fix pack; the handover's READ line is answered here.
