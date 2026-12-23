# Cost cutting job (process job, filed apart from films; Sam, 23 Dec 2026)

## Where things stand (15 lines at most; overwrite at every handover)
- **Rules that bite next:** 85 (cost), 90 (only the kit tests a change touches), 30 (a note given twice)
- **Done (chat 1, 23 Dec): A to E built, tested, on the main line.** A `source/meter.py`; B and C `source/kitlist.py` (replay: notes/learn/kit-list/replay.tsv);
  D `film_engine._seen` (record beside each animatic: VIDEO.mp4.look.json); E `source/rounds.py` + chainguard. Tests: weekly_meter, kit_list_by_reading,
  closer_look_kept_while_drawing, medium_effort_on_notes_rounds. The full kit check has NOT run: it runs once in this job's last chat.
- **Watch:** accounts B and C have no reading until their next chat starts (`toolhealth` says so). The closer look on Patriot Christmas is its own chats' to compare
  (its notes say "never finishes": that was the second drawing of 934 frames, 6-9 s each; the next animatic keeps the record itself).
- **Next (Opus, medium; chat 2):** build F, then G, then H, one at a time, each proven before the next. Then I in its own chat with its own plan, only once the body kit is
  finished. The full kit check (`--work-done "cost cutting job"`) runs once, in the last chat.
- **Needs Sam:** nothing. **The meter matches his screen** (23 Dec, 23:08 UTC, account A: he said "This account is 69%"; our last reading, 22:35, was 69%).
- **Read:** this page; guides/job-packs.md "A tool job". **Open rule requests:** none

## Sam's words
- 23 Dec, to F, G, H and I (asked as questions 1 to 4) and to "what does your usage screen say? The meter read 67% at 9:35pm": "Y to all". So F to I are agreed; G replaces his N of 18 Dec. He gave no number, so it was asked again; answered 23 Dec 23:08 UTC: "This account is 69%" (the meter read 69%: matched).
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
