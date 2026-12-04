# Notes for the acting learning job (process work, not a film; Sam's Y, 3 Dec)

Kind: practice. The job: notes/acting-learning-handover.md. Results: notes/learn/acting-library/ (README: the how-tos
and the face-part test).

## Where things stand
- **JOB DONE (Sam, 4 Dec, chat 10):** the passed set is in the shared kit and automatic for every film after DWP'd (README chat 10; guides/acting-set.md); full kit check run (Detail below). First real use: the next film (Sam dropped the DWP'd coach). No next chat needed. Lucia's brow test left as is (Sam: don't mind).
- **Rules that bite next:** 30 (a note given before: find why the first fix failed), 87, 89.
- **Done:** chats 1-8 (README). Chat 9: a far smirk swells the far cheek; side-on worried and cross brows slant
  (README "Chat 9"). Sent: out/far-cheek-smirk9.png, out/side-brows9.png.
- **Spent:** chat 7 $9.09, chat 8 $8.08 (filed by chat 9, process); chat 9 filed by the next chat.
- **Next (Opus, high):** Sam passed everything (4 Dec, "All pass"): move every feeling row (feelings.py, all 15 at
  three strengths, the Patriot's eyes-only rows, the pushed-apart pairs) and the ten gestures (gestures.py; the head
  shake onto the front-on turn, focus.py) into the shared kit with each how-to and its safe range (job step 8); then
  Lucia's side-on brow (README chat 9); then the full kit check (Sam: "at the end of the job"). Coach waits on DWP'd.
- **Needs Sam:** nothing (all passed, 4 Dec).
- **Chain:** chat 9 was the app's last; Sam starts the next chat (his 22:54 ask: keep going until usage runs out).
- **Read:** this file; the README's chat 9 section (chat 7's if the verdicts came); guides/job-packs.md "A tool job".
- **Open rule requests:** none. **Lost:** none. **Added:** turned_acting (8), cheek swell and side brows (9).
- **For Claude:** feelings.py; gestures.py; acting.BODY 'head shake'; faces.TURN_* (README 8); turnhead.CHEEK_*,
  SIDE_*, Person.cheek and .acting (people_turned, facehouse_c._turn_person) (README 9).

## Chat 9 detail
- **Sam's answers (4 Dec, his words):** "1. Looks good as it is." (the Patriot's top lids for sad, bored, smug,
  defeated: no change). "2. A fringe would cover the brows if they go high enough" (no brows over the fringe, no
  lifted fringe: the drawing already does this; kit test fringe_covers_raised_brows guards it, front, turned and
  side). "3. At the end of the job." (the full kit check: run it when the job ends). Then on all 15 pictures and
  clips (sheets 1-3 front and turned, open jaw, Patriot, pairs7, pairs8 turned, three gesture clips, chat 9's two):
  "All pass".
- No Sam verdicts reached chat 9 (chat 8's messages after its sheets: none from Sam; notifications: none).
- Chat 8's branch claude/acting-learning-chat8: already on the main line. Branches named, not merged (other jobs'
  logs and settings, each merges its own): wizardly-fermi, optimistic-hopper, r16-floor-all, r16-floor-deny,
  trusting-babbage, festive-archimedes, lucid-archimedes, jolly-ramanujan, upbeat-dirac.
- Chain: chat 9 is the last chat the app allows in this chain; Sam must start the next chat himself.
- Branches named at the end, not merged: claude/rft-step1-chat4, claude/right-first-time-limit2-chat6 (the right-first-time job's live chats, their own work).
- Handover check, not this job's: the freeze count 34 to 35 (as chats 1-8).
- Kit run (`kittests.py --changed HEAD`, 95 tests reach the cheek change, 30 min): 88 pass; red only the marked ones
  (huw_closed_mouth_level, disgraced_animatic3_beats, shoulder_cap_seen out of date; two known) and far_shoulder_
  one_line_weight and open_collar_from_the_side went red inside the run but pass alone, on this code and on the code
  before it (run order, as places_from_a_description); huw_closed_mouth_level and disgraced_animatic3_beats marked
  out of date already. After the side brows: the nine face and order-only tests rerun on the final code: all pass.

## Chat 8 detail
- No Sam verdicts reached chats 7 or 8 (chat 7's last messages and this chat's notifications: none).
- Branches named, not merged (other jobs' logs and settings, each merges its own): tool-audit-chat4, wizardly-fermi,
  optimistic-hopper, r16-floor-all, r16-floor-deny, trusting-babbage, festive-archimedes, lucid-archimedes,
  jolly-ramanujan, upbeat-dirac. Chat 7's branch acting-chat7: already on the main line.
- Handover check, not this job's: the freeze count 34 to 35 (as chats 1-7). The 22:54 "schedule at 3:11" ask: done in
  chat 7 (carried here in Scheduled).
- Chat 9 opened: session_01J1JB7VZLyiEpQ3c2hvHFGT (Opus high), the last the app allows in this chain.
- During the kit test run I briefly swapped the old drawing back in (about ten seconds, to draw the before picture);
  any test that failed is run again on its own before trusting it.

## Chat 7 detail
- No Sam verdicts reached this chat (chat 6's messages: none from Sam after the sheets).
- Branches: `branches.py scan` found none to merge. Main line was moving (another job's chats): merged before each push.
- Handover check, not this job's: the freeze count 34 to 35 (as chats 1-6); dwpd_note.py's map and the who-uses-this
  index out of date (DWP'd's own files).
- Chain depth: this chat is 6 of 8 the app allows, so the 03:11 restart comes into chat 7, not a new chat.
- 03:11 restart (Sam's): ran in chat 7; cost watch amber at 123 steps, so handed to chat 8 (session_01J1JB7ZdcZRME7WCwrUKPxu, Opus high).

## Chat 6 detail
- No Sam verdicts reached this chat (chat 5's own messages: none after the sheets were sent).
- Branches named at chat 6's start: the same nine as chats 3-5 (log files, two old settings tries), not merged.
- Kit run (`kittests.py --changed 02d14a77c`: 91 tests reach the change; stopped at 30 minutes after about 64): red
  only turned_heads_for_anyone (marked known: red before chat 5), huw_closed_mouth_level and
  disgraced_animatic3_beats (red before chat 2), places_from_a_description (red only after turned_heads in one run,
  chat 5). The new masked_eyes_act passes, and fails on the code before this chat for every fault it names.
- Handover check, not this job's: the freeze count 34 to 35 and the DWP'd animatic missing from the freeze list (as
  chats 1-5); dwpd_note.py's map out of date (DWP'd's own file); the Patriot 5 notes file and its one exception row
  without a reason (ALLOWED_POPS; a finished film, reached because chat 6 touched patriots5_cast.install).
- Branch named at the end, not merged: claude/gifted-cray-7gnb65 (DWP'd's live chat, its own work).

## Chat 5 detail
- No Sam verdicts reached this chat; the main line's new Sam messages were the Huang film's (hair), not this job.
- Photos: Openverse answered (one search a minute or so; Flickr's own links refused, Openverse's thumb link works).
- Chat 4 pushed one more commit after opening chat 5 (sheet background, claude/acting-chat4): merged here.
- Kit run (`kittests.py --changed HEAD~1`, 90 tests reach the change; stopped at 30 minutes after about 45): 41 pass;
  red huw_closed_mouth_level and disgraced_animatic3_beats (red before chat 2), turned_heads_for_anyone (red on the
  code before this chat too: Vance's turned heads md5, other work), places_from_a_description (passes alone on this
  code: red only when run after turned_heads_for_anyone in one run). The new open_jaw_mouths passes.
- Branches named at chat 5's start: the same nine as chats 3-4 (log files, two old settings tries), not merged.
- Handover check, not this job's: the freeze count 34 to 35 and the DWP'd animatic missing from the freeze list
  (as chats 1-4); dwpd_note.py's contents list out of date (DWP'd's own file).

## Chat 4 detail
- No Sam verdicts reached this chat (chat 3 asked; none passed on by its end). Photos: Wikimedia refused every
  search (429, even a minute apart); Openverse (api.openverse.org, no key, slow) answered but gave no usable face
  for sheet 3 (a drawing, a body shot, a fashion photo). Openverse is the second library to try next time.
- Kit run (`kittests.py --changed`: 87 tests reach this chat's code; stopped at its 29-minute limit after about 68,
  stamps in notes/kittest-stamps.tsv): red only huw_closed_mouth_level and disgraced_animatic3_beats, both red on the
  main line before chat 2 (chat 2 detail), not from this work. The new tests pass (eyes_look_down,
  forehead_lines_on_lifted_brows, blank_stare_caught).
- Handover check, not this job's: the freeze count 34 to 35 and the DWP'd animatic missing from the freeze list (as
  chats 1-3). Branches named at chat 4's start: the same nine as chat 3 (below), not merged.

## Chat 3 detail
- Handover check, not this job's: the freeze count 34 to 35 (as chats 1, 2); the DWP'd animatic missing from the
  freeze list (DWP'd's own chats). No cost figure: get_session carries no usage.
- **Branches named at chat 3's start, not merged (log files and two old settings tries, not this job's work):**
  wizardly-fermi-27yl91, optimistic-hopper-u0w6tg, r16-floor-all, r16-floor-deny, trusting-babbage-a1n892,
  festive-archimedes-c2uemp, lucid-archimedes-z91suc, jolly-ramanujan-2lcl2o, upbeat-dirac-w16tn9.

## Chat 2 detail
- Said plainly: nothing inside the eye reaches 10 dots at medium (the eye is 15 dots tall there); the frown 8.5.
- Found and fixed: the acting mouth's middle line doubled back as a flat second line (rest of the kit: reserve job
  R17, notes/next-jobs.md). The resting mouth, noses and creases stay exactly as approved (two held heads checked).
- Photos: sad, irritated, a real smile (photos/CREDITS.md); smug and bored none usable (Wikimedia kept refusing; a
  child's photo left out on purpose).
- Kit run (the 91 tests that reach the face, stopped part way when its code went stale; every red rechecked): red on the main line before chat 2 as well, not from this work: head_moves_sized_from_distance (marked
  known), turned_heads_for_anyone, huw_closed_mouth_level, disgraced_animatic3_beats, people_from_a_description (a
  missing bookmark in a fresh copy).
- Lost: the flat second mouth line on smiles. Added: white round the coloured part in a stare; a straight heavier
  lid past a quarter down; a soft cheek crease on squint; a wider smile and smirk range. Every setting Sam passed
  before looks the same.
- Handover check, older faults left for their own chats (as in chat 1): the freeze count 34 to 35, the missing map in
  the Huang hair code, the stale map in the house face code.

## Handover check (chat 1), settled
- Older faults the acting review already left for their own chats (no kit code changed here): the old-films freeze
  count (34 to 35), the missing map in the Huang hair code, the stale map in the house face code.
- Branches named, not merged (frozen copies of finished films; not this job's work): freeze/brexit-is-done,
  freeze/disgraced, freeze/disgraced+huwbris-story, freeze/patriots5.

## Branches named at chat 2's start (not merged: other jobs' and films' work, each merges its own)
claude/bold-ritchie-6rnqx2 claude/tool-audit-chat3 claude/tool-audit-chat4 claude/bare-seated-body-kit claude/dwpd-chat5-build claude/dwpd-chat4-build claude/catalogue-finder-job claude/kit-test-marks claude/tool-audit-chat2 claude/nice-goodall-jm95e6 claude/process-breakdown-shared claude/bob-3d-chat3 claude/tool-audit-chat1 claude/confident-newton-ohteff claude/wizardly-fermi-27yl91 claude/patriot-voice-words claude/sleepy-lovelace-cfi2fz claude/gifted-cori-ip6rdc claude/vibrant-bohr-atr9u5 claude/practical-turing-6ggbh0 claude/huwbris-chat9 claude/nice-dirac-bgth7m claude/disgraced-chat8 claude/disgraced-chat7 claude/patriots5-chat30 claude/patriots5-animatic8 claude/festive-gates-ag1qz3 claude/disgraced-chat4 claude/determined-carson-5o5kzf claude/patriots5-chat29 claude/patriots5-chat25-notes claude/disgraced-chat3 claude/patriots5-chat28 claude/optimistic-hopper-u0w6tg claude/tool-cost-chat2 claude/patriots5-chat27 claude/cool-mccarthy-iu3mp2 claude/instructions-cleanup-ch3 claude/instructions-cleanup-ch2 claude/p5-chat27-test claude/patriots5-chat26 claude/quirky-ptolemy-quk5hl claude/patriots5-chat25 claude/patriots5-chat23 claude/animation-acting-notes-dpbmzg claude/r16-chat4-plan claude/patriots5-chat21 claude/vigilant-mendel-jstxim claude/patriots5-chat20 claude/r16-startup-trim claude/admiring-galileo-3oorwx claude/r16-chat2 claude/r16-floor-all claude/r16-floor-deny claude/r16-chat3 claude/trusting-babbage-a1n892 claude/p5-chat18 claude/patriots5-chat17 claude/patriots5-chat16 claude/p5-chat15 claude/patriots5-chat14 claude/p5-chat13 claude/patriots5-chat13c claude/patriots5-chat13b claude/p5-chat12 claude/p5-chat11 claude/pensive-hamilton-ncunk2 claude/festive-archimedes-c2uemp claude/gallant-turing-d97dm5 claude/p5-chat9-savetest claude/patriots5-chat8-sets claude/patriots5-chat7-sets claude/patriots5-chat6-sets claude/lucid-archimedes-z91suc claude/cool-hopper-y3ou0f claude/patriots5-tower-notes claude/patriots5-walking-boat claude/patriot5-collar claude/practical-hamilton-bugpn8 claude/patriots5-chat2-tower claude/cost-tests-chat5 claude/cost-test-4 claude/cost-test-3 claude/cost-test-2 claude/cost-5c-split claude/open-wounds-chat43 claude/replay-test-27nov claude/four-yeses-27nov claude/cost-spike-fix claude/lucid-pasteur-qol4oi claude/open-wounds-chat42 claude/r8-chat5 claude/jolly-ramanujan-2lcl2o claude/open-wounds-chat41 claude/seeing-test-chat-2-d3di27 claude/r14-tool-health claude/seeing-test-chat1 claude/upbeat-dirac-w16tn9 claude/pensive-wozniak-3c4glz claude/brexit-chat39 claude/open-wounds-shot-2-a7cfu2 claude/upbeat-ritchie-3d3b2y claude/open-wounds-chat36 claude/brexit-chat38 claude/elegant-knuth-xlgo94 claude/exciting-babbage-lp7tgs claude/open-wounds-chat35 claude/open-wounds-chat34 claude/brexit-chat33 claude/brexit-chat32

Cost line (recorded every handover; shown to Sam only on a problem): film so far 16.42% of a week (2026-12-04)

## Chat 10 detail (4 Dec)
- Done: feelings and gestures into the shared kit (source/actingset.py, guides/acting-set.md); Lucia's side-on brow
  (turnhead.SIDE_END; README chat 10). Kit run (`--changed HEAD`, 99 tests): red only huw_closed_mouth_level and
  disgraced_animatic3_beats (marked out of date), people_from_a_description (a fresh copy lacks the git ref film/blessed:
  not this work), and my own side_brow test (measured in dots, which move with the run; now in eye widths, passes).
- Next: the full kit check (Sam: "at the end of the job"); the coach waits on DWP'd. Asked Sam: Y/N for a one-line
  pointer to guides/acting-set.md in the job guide.
- **Full kit check (Sam's Y, 4 Dec; `kittests.py`, 382 tests, 69 min):** 361 pass, 21 red. Mine, fixed after the run:
  watcher_catches_last_weeks_four (actingset.py had no promise: added to watcher.PROMISES), maps_on_big_files
  (kittests_faces MAP remade); acting_at_milburn_standard (brow pair crash, red before this work, fixed).
  Not from this job (same red on the start of the job or other jobs' work): pose_gallery, huw_closed_mouth_level,
  disgraced_animatic3_beats (marked out of date), moves_from_the_acting_list (passes alone, run order),
  plain_words_film_title, takes_cleaned_and_registered, movers_never_meet_head_on, side_by_side_out_of_reach,
  window_seen_through, checks_follow_the_drawing, shoulder_cap_seen (red at the job's start too), routine_words,
  old_sides_only_for_finished_films (BEFORE_BODY in kittests_faces, other job). lashes_ride_the_lid and
  side_brow_stops_at_the_temple crash only in a full run ("grand-theft-autism: the body line must say woman or man":
  the people loader's state); side_brow passes alone. **Design note:** acting.FILMS_BEFORE_SET names old films (the gate
  Sam asked for); tool audit chat 5's rule is that the acting kit names no film: a later tidy can move the gate to
  each film's registered side (new films' template sets it).
