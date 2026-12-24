# Cost cutting job (process job, filed apart from films; Sam, 23 Dec 2026)

## Where things stand (15 lines at most; overwrite at every handover)
- **Rules that bite next:** 85 (cost), 90 (only the kit tests a change touches), 30 (a note given twice)
- **Done (chat 1, 23 Dec): A to E.** `source/meter.py`, `source/kitlist.py`, `film_engine._seen`, `source/rounds.py` + chainguard.
- **Done (chat 2, 23 Dec): F measured, NOT adopted** (helper 27 of 37, finder 26; notes/learn/kit-finder/README.md). **G built:** `source/facesize.py`, on the shot board
  (`rough.py board`); liked films in notes/face-sizes.tsv; on Vetoed it says Trump 181 dots, MidTerminal 312, SMALLER 58%. **H built:** `source/prevents.py`, table
  notes/tool-jobs.tsv, printed by `handover.py start` for a NAME-job page. Tests: face_size_on_the_board, tool_job_names_its_notes. Full kit check NOT run.
- **Done (chat 3, 24 Dec): I built.** `source/film_plan.py`: a film is its people, places and plan texts (`new`, `faults`, `times NAME`); film_engine keeps a drawing until what is ON it changes; flat heads
  reported (facesize works on flat films); the clipping job's tools plugged in (paint inside cover.nearest, flatsolid.solids in scene). satire_template.py is three lines on it. Tests: source/kittests_engine.py (8).
  Proof: story/engine-proof-*.txt, 65 lines of text and no code of its own (Coplifting: 2,385 lines of code; Vetoed: 1,335). One plan line changed: 16 of 120 drawings made again, every kept one the same dot for dot.
- **Full kit check run (24 Dec, 569 tests, 33 min):** three unmarked reds: set_lines_keep_still read the old template (mended, green), claude_md_sentences_never_lost (red on the main line without this work too; marked),
  open_jaw_mouths (red only beside other tests, green alone here and on the main line; marked). The other reds were marked before.
- **Limits of I:** the plan has no words for fights, crowds, cars, passing a thing from hand to hand or a turned camera's people behind an angled piece (a film adds `extra(t)`); no real take has been through it
  yet (times were stand-ins); the first new film is the true measure of cost. Slow part of a preview: drawing people (3 s each drawing on one processor) and the clipping check (as long again, every time;
  it looks at unchanged drawings too: keep its answer by `frame_key` next).
- **Limits of G:** 6 of 32 liked shots also read SMALLER (meant wide shots), so it is a line to look at, not a stop.
- **Next:** the next new film starts with `film_plan.py new NAME`; measure it with the meter. After it: search share (F), "too far away" (G).
- **Needs Sam:** nothing. **Account A matches his screen:** 23 Dec, about 23:08 UTC, "This account is 69%"; our last reading (22:35) 69%. **B fits, not a same-minute match:**
  about 23:09 UTC, "Account B is on 19%"; our last B reading (21:58) 17%, rising about 3 points an hour. Compare with B's next reading near 23:09 when a chat there files one.
- **Read:** this page; guides/job-packs.md "A tool job". **Open rule requests:** none

## Sam's words
- 23 Dec, to F, G, H and I (asked as questions 1 to 4) and to "what does your usage screen say? The meter read 67% at 9:35pm": "Y to all". So F to I are agreed; G replaces his N of 18 Dec. He gave no number, so it was asked again; his answers are in Where things stand.
- 23 Dec: "Real cost measures in the past have proven consistently inaccurate in terms of actual spend and predicted costs, this is my concern"
- 23 Dec, to the five questions: "Yes that would all be fine but please note I have a few different accounts working on the films and they all need to maintain an accurate record." Then:
  "Most of your points have been about cost tracking rather than cost reduction by making tools processes and information more intelligent and capable"

## Agreed: build these
- **A. The weekly meter, on every account.** A chat calls `list_events` (own session id, kinds ["rate_limit_event"], limit 100) and the newest `unifiedWindows.seven_day` gives
  `utilization` and `resetsAt`. No file on the machine holds it (looked), so a script cannot read it alone. Plan: the start card asks for that one call; a PostToolUse hook on list_events
  files the reading by itself (UTC time, account letter by `ledger.account_code`, session, film or job, percent, reset time) in ONE shared file on the main line, merged by union as the
  ledgers are. A chat opened by another also reads its parent's last reading (same account). A film's cost = the rises between readings on each account, summed over accounts; a rise
  while two jobs ran on one account is marked shared, never split by guess; a reset starts a new count. No new stop at a chat's end (Sam, 7 Dec). An account with no letter: ask Sam once.
  Our own estimates stay for comparing chats, never quoted to Sam as real cost. Rulebook lines on "real cost" (2 Dec) corrected to match. Prove: replayed readings from two accounts, a
  reset, two jobs at once.
- **B. No predicted prices to Sam** until three films are measured by A. With each script he gets one list: what we have, what we can adapt, what is new.
- **C. That list is read, not word-matched.** `kitfilm.lookups` runs catalogue.lookup on every brief line, dialogue too: Patriot Christmas got "mothers: nothing fits", "fathers: nothing
  fits", and "little boy" -> a dark jacket sleeve. guides/kit-catalogue.md is 15,000 words: the planning chat reads it whole once and fills the list by meaning. Prove on three past scripts against
  what those films really used or built.
- **D. The closer look by itself.** `blocks_look.py pack --film` draws the film again; have the animatic's own drawing save the record it needs. Every film only if it does well on Patriot
  Christmas (that film's chats do the comparison; do not touch that film's code while they work).
- **E. Medium effort for the next four notes rounds,** set when the chat is opened (chainguard checks the model only). Record each round's effort and whether Sam gave a note again; then compare for Sam.

## Agreed 23 Dec ("Y to all"): build after A to E, in this order: F, G, H, I
- **F. A code helper on the cheapest current model.** Hand searching: tool search 18-25% plus film files 4-6% of every film since DWP'd (Birthday 13 + 5); the once-a-chat line did not lower it. The finder: 22 of 27
  known questions, 6 of 10 new ones (notes/r16-startup-trim.md). A read-only helper (as .claude/agents/critic.md) answers "where is it, how is it called" in a few lines. Bench first:
  the 37 saved questions (notes/learn/kit-finder). Adopt only if clearly better, then measure the next film's search share.
- **G. Face size at phone size on the shot board,** beside a film he liked. "Too far away": Vetoed 3, Dumbsday 3 (line-up), Birthday 1. His N of 18 Dec (vetoed-lessons-job 7) came before the last four.
- **H. A tool job names the past notes it would have prevented,** proven on those saved cases, before it starts; most prevented goes first.
- **I. Step 5 of the 22 Dec plan (one engine for new films) straight after the body kit.** Not on film_engine: vetoed, dwp_screen, huangderful, disgraced, commons.

## Step I, the plan (chat 3, 24 Dec; built by it unless a line says otherwise)
**In one line:** a new film is text: its people (`story/NAME-people.txt`), its places (`story/NAME-places.txt`) and its shot plan (`story/NAME-plan.txt`). `source/film_plan.py` reads them and gives film_engine
everything it needs; `source/NAME.py` is three lines. satire_template.py becomes that, so there is one road, not two.
- **Joined, as they are:** film_engine.render (kept drawings, progress lines, house look, checks), blocks_people (people file, Actor, draw), places.paint_with (sets, one camera in metres, who is behind what),
  blocks_poses / blocks_acts / blocks_dance / the recorded walk, actingset's passed feelings, subtitles, audiokit, takes, the template's checks and audits.
- **New:** (1) the plan's words: shots, lines, marks in metres, looks, faces, arms, hands put ON a named thing, walks, sitting, holding, camera framings; times are words said ("reply" +0.2), so Sam's takes
  retime a film by themselves. (2) `blocks_look.flat`: a flat person tells the closer look, the face-size line and the eye pages where head, hands and feet are. (3) A kept drawing is stamped with what is ON it
  (`frame_key`), so a changed plan line redraws only the drawings it changes, with no --redo to remember. (4) `faults()`: a word not said, a hand that cannot reach, a walk too fast for its distance, somebody gone in
  the middle of a shot, a speaker nobody can see: said with the plan's line number, before anything is drawn.
- **Left for the clipping chat, joined by its own work:** distance per dot, solid against solid. Every person, thing and set piece goes through ONE place here (`film_plan.paint` -> places.paint_with ->
  blocks_people.draw), so what it builds in draw / cover / world reaches every plan film at once.
- **Order and proof:** a. the head report (facesize and the closer look on a flat film: numbers against the drawing's own dots). b. the reader and `faults` (a test per fault, each red on a broken plan). c. painting (one
  test scene, looked at). d. `frame_key` (change one line: only its drawings go; the same picture dot for dot as drawn afresh). e. the template moved over; its kit tests. f. a short scene from text alone, timed,
  beside an earlier film's record.
- **Past notes it should prevent (tried in f, into notes/tool-jobs.tsv):** vetoed 3 (a walk that glides, the paper floating), vetoed 12 and 13 on a flat film (too far away: NOT MEASURED today), patriot-christmas 24 (a man gone
  from the frame), huangderful 29 and 31 (people facing the wrong way).
- **Not in it:** fights, crowds and the car in plan words (a film adds them as `extra(t)` until then).

**Step I, how it goes (24 Dec, chat 3).** The proof scene (three people, three shots, 10 s) is drawn by the one engine from its three text files. Found and mended in the tools on the way: long sleeves bent to the chin or across the body had lost part of their line (blocks_flat); a planned walk's first foot slid half a metre (now it lifts first); the "does anybody jump" check drew everybody again at full size on every drawing and took longer than the film (now a sixteenth of the dots, the walk taken out). Tests: source/kittests_engine.py. Nothing is stuck.
