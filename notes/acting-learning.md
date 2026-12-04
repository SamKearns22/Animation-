# Notes for the acting learning job (process work, not a film; Sam's Y, 3 Dec)

Kind: practice. The job: notes/acting-learning-handover.md. Results: notes/learn/acting-library/ (README: the how-tos
and the face-part test).

## Where things stand
- **Rules that bite next:** 30 (a note given before: find why the first fix failed), 87, 89.
- **Done:** chats 1-6: how-tos, face parts, sheets 1-3, the open jaw, the Patriot's eyes (README). Chat 7: the five
  look-alike pairs pushed apart; the ten gestures as clips (gestures.py). Chat 8: the turned face's mouth corners
  DOWN and its smirk fixed in the shared face (faces.lips turned_acting; kit tests turned_corners_down_arch,
  turned_smirk_reads; README "Chat 8").
  Sent: out/pairs8-medium-turned.jpg, out/turned-corners-down8.png.
- **Spent:** chat 6 $9.67; chat 7 $9.09 (filed by chat 8, process); chat 8 filed by the next chat.
- **Next:** Sam's verdicts if they came (his words with a fail; passed rows and gestures into the kit, the head shake
  onto focus; the brows his way; his lids answer). Without them: the woman's turned faint pairs (curious/sincere,
  defeated/sad) wait on Sam's brows answer; a turned-face range test like chat 2's front one (facerange on 'three'
  for every channel, the 10-dot floor) to find any other part that fails turned, then fix the worst the same way.
  The work coach's first use waits for Sam's passes and DWP'd's own chat.
- **Needs Sam:** 1. Patriot's lids for sad, bored, smug, defeated: Y (my pick) or N. 2. woman's brows over her fringe
  (my pick) or fringe lifted. 3. pass or fail: sheets 1-3, open jaw, Patriot sheets, pairs7, the gesture clips,
  pairs8 turned.
- **Scheduled:** Sam (3 Dec 22:54): keep going until usage runs out; the 03:11 restart ran in chat 7.
- **Read:** this file; the README's chat 8 section (and chat 7's if the verdicts came); guides/job-packs.md "A tool job".
- **Open rule requests:** none. **Lost:** none. **Added:** turned_acting in the shared face (a turned sad mouth and smirk; finished films keep their saved copies; DWP'd's turned coach gets it).
- **For Claude:** feelings.py rows (chat 7 notes); gestures.py G/pose/WHO; acting.BODY 'head shake' under the floor
  at medium (README chat 7); faces.TURN_DOWN 1.5 / TURN_DOWN_LOWER 0.75 (1.8 read as a grimace).

## Chat 8 detail
- No Sam verdicts reached chats 7 or 8 (chat 7's last messages and this chat's notifications: none).
- Branches named, not merged (other jobs' logs and settings, each merges its own): tool-audit-chat4, wizardly-fermi,
  optimistic-hopper, r16-floor-all, r16-floor-deny, trusting-babbage, festive-archimedes, lucid-archimedes,
  jolly-ramanujan, upbeat-dirac. Chat 7's branch acting-chat7: already on the main line.
- Handover check, not this job's: the freeze count 34 to 35 (as chats 1-7). The 22:54 "schedule at 3:11" ask: done in
  chat 7 (carried here in Scheduled).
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

Cost line (recorded every handover; shown to Sam only on a problem): film so far 11.73% of a week (2026-12-04)
