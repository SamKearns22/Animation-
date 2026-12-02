# Tool audit, chat 1 (2 Dec): what was found

Evidence only; the plan and Sam's questions are in notes/tool-audit-job.md. Nothing was changed or moved.
Method: the import map of source/ (scripts that start other scripts by file name included); the call index
(~/.claude/touch/index.json, 17,993 names); roots = the two films in work (DWP'd: dwp_screen; Patriots 5: patriots5*,
shoulder_tower) + the chat routine (the hooks in .claude/settings.json and setup.sh, handover, page, catalogue, touch,
branches, plainwords, ledger, propose, watcher, notesteps, humancheck, override, toolhealth, preflight, finish, freeze,
cutmatch, kitfilm, satire_template, people); the finders run on the DWP'd case; git history; the branch scan at 60 days.

## In use
- Code files: 231 of 377 are reached by the two films and the routine; 39 more only by the kit tests.
- Posted films: 42, each with a saved copy (freeze/NAME branches; `freeze.py recut/check` draws from it, never from
  live code). `freeze.py count` today: not risen (20 kit files load a film file; 38 old films reached by the people kit).
- Old-way switches in live code (old way for the listed films, new way for the rest): people.BEFORE_DEFAULTS,
  BEFORE_SEX, BEFORE_SEATED, BEFORE_BODY (lists patriots5, in work), BEFORE_POOL; acting.BEFORE_MOVES_KIT;
  sitting.py ("old films keep moves.seated"); people_turned.FAITHFUL; faces.py's separate mouth channel.

## The DWP'd case, measured
- `catalogue.py find "seated lower body"`: top answer the old row (R7), even with its SUPERSEDED mark; the same row
  still ends "automatic for anyone seated on a lap ... in a new film" (guides/kit-catalogue.md:115).
- `page.py dwpd find "seated person legs on a chair"`: the 5 answers are prepper.py, patriots2.py, series.py (posted
  films) and sitting_b/c; solid_seat.py comes 10th. Posted films' code crowds out the kit.
- Old code still called by a film in work: views.seated_lower <- dwp_screen.Rig._seated_leg (dwp_screen.py:320).
  views.r7_on's own description still calls R7 "the new seated lower body". The touch index counts dwp_screen as
  shared kit, not a film.
- moves.seated (old seated pose): 15 posted-film callers and 11 shared ones (acting.pose, moves.stand_up ...).

## No longer in use (candidates; none moved)
- Tools with no use found (no guide, no note in 7 days, nothing loads them): regress.py (freeze.py does its job),
  assemble.py, lookbook_check.py; round.py (in the catalogue, unused for 7+ days; look.py looks like its successor,
  to confirm); add_title.py, pencil.py (one guide mention each).
- Shared-kit functions with no caller found: 220 (places_rooms 37, places_parts 23, places_site 19, places_outside
  19, ai_tells_lab 15, places_tables 13, moves 12 ...); 38 reached only by posted films; 84 only by kit tests.
  NOT reliable enough to act on: places_rooms.room shows no caller but the places kit picks pieces from tables by
  name. A recorded run (which functions actually run in a full render and the kit tests) must confirm first. A first
  recording on Patriots 5 was started in chat 1 and stopped unfinished (too slow under recording; nothing kept).
- Posted films' own files: 155; 79 of them are used by nothing else (not in the catalogue, not loaded by the kit or
  the tests); the other 76 hold reusable pieces (48 named in the catalogue).
- Notes: notes/next-chat-prompt.md (a start-up message for Open Wounds chat 12, 24 Nov) is stale and read by nothing;
  about 26 notes whose jobs ended by 23 Nov still sit beside the live ones (job-e-measurements, one-route-kit,
  proposal-route, morning-report, cost-diagnosis, job-k-ai-tells, check-repairs, budget-job, real-cost(-answer),
  remakes-final-handover, trim-speedup-handover, framing-research, system-audit-12-nov, system-audit-report,
  cost-fixes, overnight-run, tool-job-universal-handover, job-j-proposals, ranking-list, goals-review-14-nov,
  preflight-audit, house-look, trial_link, trial_lineup ...). Each to be confirmed finished before it moves.
- Catalogue rows for replaced things: the R7 legs (115), the old Patriot head (73); others to list from the switches.
- Guides: guides/archive holds 7 old plans; 4 are named by nothing. The live guides are all still named somewhere.
- GitHub copies: 580 branches; 65 are posted-film saves; 136 hold nothing the main line lacks; the scan at 60 days
  lists 422 with something not on the main line, but the copy's history starts 11 Nov, so older branches mostly show
  old versions of files. Not reachable by accident: the start-up lists only the last 7 days.
