# R16: trim the start-up reading and Claude's own writing (Sam's "Do it", 29 Nov)

Kind: tool job (shared, every film). No film, shot, camera or beat touched. Part 1 only (measure, propose); nothing
cut before Sam's Y.

## Brief checklist (Sam's asks)
- [x] 1. Measure what a chat reads at start, item by item, for 4-5 recent chats from different stages.
- [x] 2. Rank the items; propose cuts, each with what is lost, what is gained, and the kit test that would catch harm.
- [x] 3. Report to Sam in plain words, numbered questions, a Lost:/Added: line each. Nothing cut before his Y.

## Estimate
Predicted 2-4% of a week. This chat: about 45 steps, Opus.

## Open
- Guard misfire (not a slip): measuring `handover.py start` with Patriot 5's last chat as parent made chainguard tell
  this chat to stop and hand to Sonnet (the Patriot 5 handover's Next). This chat is R16 on Opus high (the job's
  own line); carried on. A fix for Part 2: chainguard should read the job the chat was opened for, not the film
  named to a measuring run.
- This chat's own waste: one look at an earlier chat's system events cost ~11k tokens (whole command texts are
  echoed). Lesson for the fix pack: read other chats with kinds ["assistant"], limit 10.
- story/status.md not changed: it holds Patriot 5's status, and its animatic chat is running now.

- Branches named, not merged (logs or old work, none for R16): claude/trusting-babbage-a1n892 (a plain-words example,
  bad-8-auto-29nov.md: the plain-words owner merges it), claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc,
  claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9, claude/gta-v5-sound-draft, claude/gta-chat46-build,
  claude/dreamy-fermi-vkhutz, claude/gta-chat31.
- App cost: get_session gave no usage figure for this chat (external_metadata has none), so no appcost line.

- Sam's answers (29 Nov): C2 "Okay", C3 Y, C4 Y. C1: "I use them on other parts of the app and I only ever use them here for image searching. Can they not just be used contextually rather than always being acknowledged when not planning to be used." Plan given to him: project-only settings (a deny rule for the TinyFish and Claude Docs tools, and the app's load-tools-only-when-named setting for Firecrawl), tested by measuring a fresh chat's floor; unproven until that test, said so to Sam.

## 1-3, 5: moved to notes/archive/r16-startup-trim-notes.md (chat 4, 29 Nov)

## 4. Built (chat 2, 29 Nov; Opus medium)
- C4 done: `stepcost.split` names "messages and reminders" by source: messages from Sam, the opening message, our
  hooks, background-job notices, the app's notices. Found while building: the app saves a copy of its whole
  instructions (~81k tokens) and its tool list into the chat record and never re-sends them; they were being counted
  as messages. That is most of the 11-37% "not yet explained" (and the 42-46% on some Sonnet chats). They are now not
  counted. Older ledger rows keep their old figure; new chats get the split. Kit test `reminders_split_by_source`
  (made-up chat tests/r16-reminders-chat.jsonl; fails on the old counting, checked).
- C2 done: the start card. `handover.py start` now prints the job pack's section and the notes sections the Read line
  names, word for word, and for each code name on "For Claude" the file and line numbers (touch.py index); a name
  not found says NOT FOUND. Kit test `start_card_steps` on two saved starts (tests/start-card/): cost-spike chat 3 ->
  chat d251ebda (28 steps reading facehouse, facepick, people) and R16 chat 1 -> this chat. For Claude lines should
  name `module.function` or `FILE.py command` so the card can find them.
- C3 done: routine writing rule in guides/job-packs.md (Checks and animatic; Final points to it). The handover check
  names a Sonnet chat whose own words are over 1.25 x the Sonnet median (19.3% now, 22 chats): `ROUTINE WORDS:` line,
  not a stop. Kit test `routine_words` (saved example: GTA animatic chat 46cfe473, 31.5%). Note: 4 of the 9 over the
  line are Sonnet chats that wrote code (proposal-route): the line names them too, which is right (wrong model).
- Watcher promises added for routine_faults and the two older checks with none (acting_sent_faults, crowd_offer_faults).
- C1 PAUSED and reverted (29 Nov, 08:58: Sam's word relayed by chat 1 via session_01GznaATLeW8dSRuKsmMj9DX: the add-ons are a small part of the start-up and tied to one of his accounts; chat 1 measures the whole start-up and brings a wider plan). Only chat 2's own five add-on entries are removed from the project deny list; chat 3's C1b entries (app tools, on Sam's "cut the costliest areas", 08:13) are not chat 2's and stay for chat 1 to decide; floor_faults and kit test `startup_floor` stay built but floor_faults is not run at the handover. What was built before the pause: C1 (Sam's Y, 29 Nov 07:44, his "Y" saved in notes/ledger/sam/n1sg4j36.md): .claude/settings.json
  permissions.deny blocks the web fetcher (TinyFish) and the documents tool (Claude Docs) in this project only, by
  their server ids and by the new names (TinyFish, Finish, Claude_Docs). Proof so far: the moment it was saved, this
  chat's tool list dropped both (48 tools). Unproven: the fresh chat's start-up size; the Sonnet chat reads it (FLOOR
  line at every handover over 90k). Firecrawl left on: honest answer, I know no project-only setting that makes one
  add-on's tools load only when named; most of its tools already load that way, 4 are always loaded. Kit test
  `startup_floor` (saved example: Patriot 5 chats at 97-98k). Kept for the main line's C1 note: names, not old ids.
- FLOOR line at this chat's end (97k) is expected: it started before the block; the next chat is the test.
- Chainguard did not misfire this chat (it read the R16 handover: Opus).
- Branches named (same nine as chat 1, logs and old work; none for R16).
- Handover check, answered: RECORD "pre-flight ran on NAME" is a false alarm (the routine-writing line added to
  job-packs.md names `preflight.py`; no pre-flight ran). COST: get_session gave no usage figure again (no appcost line).

## 7. Sam's answers (29 Nov, after the cost model)
- Q1 Y: six more unused tools blocked in .claude/settings.json (NotebookEdit, EnterWorktree, ExitWorktree, CronCreate,
  CronDelete, CronList); kit test startup_floor now checks them and that Firecrawl stays allowed (passes). The add-ons
  stay unblocked (C1 paused). Saving measured by the next fresh chat's floor.
- Q2, Q3: Sam: "2 and 3 seem just to be about forecasting and therefore aren't effective." Dropped.
- New ask: "Build a plan for cost reducing in the build stage via more intelligent and organised working" + "And the
  planning stage." Handed to chat 4 (Opus high, planning), section 6 as its data.

## 8. Chat 4: why planning and building took so many steps, and what removes it (29 Nov, Opus high)
Sam's ask (29 Nov), his words: "Build a plan for cost reducing in the build stage via more intelligent and organised
working" and "And the planning stage." Q2/Q3 were dropped: "2 and 3 seem just to be about forecasting and therefore
aren't effective." Nothing below is built; each needs Sam's Y.
Start-up of this chat (Opus, first step, its own record): 58,870 tokens; chat 1's fresh chats 55-59k, so the six
blocked tools made no visible difference (they are small; this chat's opening prompt is ~3k longer).
Old chat records: the 01J1JB7 chats (plan, learning, early sets) can no longer be opened ("not found"); one 01Gzna page
costs ~1k tokens an event, so the evidence is the ledger, the handovers, the notes tables and git.
Branches the start listed: all logs or test branches, none merged (floor-deny/floor-all: tests, never to merge; the
rest hold only plainwords/chainguard logs or notes already settled, plus dreamy-fermi's gta_story_post.py, an old GTA
draft). The 10:16 "handover log not found" line: chat 3's own log lookup timed out; nothing lost (its work is pushed).

**Cause A: hunting for code.** Planning and building chats (ledger rows 0-19): 1,269 of 1,968 tool calls were
searches (grep, sed ranges, partial reads), 9.53% of a week (~22% of the film). page.py (the one-step finder) was used
4 times in the whole film. Replay (notes/learn/kit-finder/): 27 building questions from the handovers; today's finder
puts the right file in its top 3 for 10, because it sees only files the film imports (no checks, no kit reached
indirectly). A throwaway index of every shared def (kit tests left out) gets 21 of 27 (16/20, held-out 5/7).
Change: the finder covers every shared file and check; building chats ask it before any grep (as notes rounds must).
Quality: no drawing changes; kit tests unchanged. Saving: NOT YET PROVEN, needs the next film's search-call count
(Patriot 5: 65% of calls). Ceiling 9.5% of a week.

**Cause B: Sam found drawing faults on stills that checks could have caught first.** Of the 9 drawing faults Sam
found on Patriot 5's stills and sheets (notes 1-5, 14-17), 6 are caught today by checks built during the film (collar
3 and 4, wrong person's photos 5, eyes 15, blankness 16, stilts 17); 12 of their kit tests pass on the saved
examples (69 s, this chat). None of them ran on a still before it was sent: note 16 "the gate stills never went
through it", note 17 "the cover check never ran on set stills"; every row says "no critique". Each note cost a round
(Sam looks, writes, a chat re-reads and re-sends). Change: one still gate, run before any still or sheet goes to
Sam: the picture checks that fit what is in it, faults fixed or named first. Quality: more checks before Sam, none
removed. Saving: NOT YET PROVEN, needs the next film's count of Sam's notes on stills (Patriot 5: 9 drawing faults).
Conflict to ask: CLAUDE.md "Checks are advised, not automatic" covers clips and animatics, not stills.

**Cause C: the plan priced new camera views as free, so the missing kit was found one view at a time.** Estimate row
102: the cell "KNOWN pieces ... in new views; one plan, 4 cameras". Building it needed six new shared pieces over
chats 6-15: the turned camera (chat 7), true-depth cot and the neck from behind (9), painter order by the lens and the
cover check on sets (13-14), yard pieces and blank check (13), the night room (15). The shot board, which draws every
camera rough, was sent in chat 16, after the building; the plan's catalogue lookup matched "sighing deeply" and
"grated window" to the car-chase rehearsal and "close up of the grate" to a space set (kit-found file), and rows 27
(audit) and 29 (benchmark) were never done. Cast/sets/board planned 5.9, cost 22.51. Change (order of work): the plan
draws every shot's camera rough from the places plan with grey stand-ins, runs the set checks on each, and any view
the kit can't draw becomes a NEW row, learned before building starts. Quality: the same views (Sam's shots locked),
found earlier. Saving: NOT YET PROVEN, needs the next plan to do it and count NEW rows found then vs during building.
Old code could not be replayed honestly (today's plan file and kit differ from 27 Nov's).

**Already fixed in the film, not counted again:** pre-flight false alarms (20 -> 1 -> 0, chats 17-18,
kittest checks_follow_the_drawing); the start card for re-learning (495 steps before real work, 8.64% of a week;
section 6 lever 2).
**Proven saving from this plan: none yet in % of a week.** Measured: the finder (10 -> 21 of 27), the still gate's
reach (6 of 9 of Sam's still faults). With section 6's floor cut (~10%), Patriot 5 would still be ~39%: about 24
points over 15%. Statement Two: what would close it is not yet known; the next film built this way, measured by its
ledger, is the test.

## 9. The code lookup made to reach the whole project (chat 4, 29 Nov, Sam's word)
Sam (29 Nov), his words: "This job has been run multiple times. On the 27th I was assured the code lookup could now
reach 100% of the project and that hand searching was no longer necessary. Before we go onto anything else, this needs
to be assured." A note given before (rule 30): why the first fix failed, then the fix.
**Why it failed:** R12 (26 Nov) made page.files reach only what a film's code imports (148 of 362 files for Patriot 5;
none for a new film with no code); checks run from outside (blankcheck, eyesread, whophotos, unison) and kit not yet
used stayed hidden. R14's health check measured reach against that same import list, so it said "working". Its
real-use test was mostly the finder's own trial runs (9 of 12 "fixes" were kit tests and still.py). No pack told
planning or building chats to use the finder; its reminder fired only on film-code searches. Patriot 5: 1,269 of 1,968
planning and building calls were hand searches; page.py used 4 times.
**Fixed (all films):** page.files reaches every file in source/ (362 of 362; a new film too); find(..., 'all') (the
CLI `find`) searches it with rarer words weighted, the def's and file's names double, each file's MAP and more of each
docstring (kept out of the notes page, which stays under 15%); show keeps a notes round's old ranking on the film and
its kit and lists up to 3 hits from the rest of the project ("elsewhere in the project"), still under 45 lines.
toolhealth: reach measured against every file; real-use counts only real drawing fixes. finderwarn: one line at the
first hand search of shared code too; `find` counts as using the finder. job-packs: Plan, Build and A tool job open
with "Find code in ONE step". **Measured:** building questions 10 -> 22 of 27 in the top 3; last week's 12 real notes
12 of 12 (unchanged); Sam's note 15 now leads to eyesread. Kittest finder_reaches_whole_project: fails on the old
finder naming each fault (214 out of reach, 362 for a new film, 10/27, note 15), passes now; the 10 tests touching
the change pass (4 min).
**Not done (Sam's call):** the reminder warns, it does not stop a hand search (his 17 Nov pick); 6 of 29 notes rounds
this week still searched by hand. Asked whether it should stop the search instead.

Handover check answered (chat 4):
finder reach: page.py (tool job: the finder's own code, reached from the tool health line, not a film note)
finder reach: toolhealth.py (tool job: the finder's health check, named by its own printed line)
 NOT SENT "picture before it was sent to you": my words about Sam's stills, no
file meant. Branch claude/vigilant-mendel-jstxim: another chat's live work (one wait per render, waitcheck), pushed by
that chat itself; not merged here. No app cost figure (get_session has no usage figure).

Sam (29 Nov, after section 9): "Y" (the reminder stays a warning). Then: "Why only 22/27?" Answered, nothing changed:
2 of the 5 misses are fair answers the key did not accept (people_famous for "a famous person's face"; nametest for
"three blind judges"); 3 are real: stepup (stepping/step, foot/feet, bed/bunk: only a final s is folded), facepick
("hair piece" at character 645 of its MAP, past the 600 read), views.hands_onto (right words, outranked by other
films' hands-on-armrest code). Plan offered: word endings, whole descriptions, a short same-meaning list for building
words, a fresh 10-question test written before the change; real notes must stay 12/12. Sam: "Y" (29 Nov). Handed
to chat 5 (this chat at amber, 117 steps).

## Where things stand
- **Locked by Sam:** no film touched; the reminder stays a warning (his Y); notes rounds' lookup must keep 12 of 12 real notes.
- **Rules that bite next:** 30 (a note given before: the why first), 13 (no rule without a working check), 86 (back-end proposals in plain words).
- **Done (chat 5, 29 Nov):** section 10: whole-project find folds word endings, reads whole descriptions (past the old cut at half weight), widens building words; old 27 questions 22 -> 22, 10 new ones (written first) 3 -> 6; real notes 12 of 12 (the replay had slipped to 9 of 12 on chat 4's own trials; fixed, kittest finder_use_skips_trials); 7 kit tests pass.
- **Done (part 2, 9 Dec):** section 11: the cost per chat checked against Coplifting; start card finds code in the whole handover and names an oversized one (kittest start_card_steps).
- **Next:** none for R16 until the next film's ledger shows its re-learning steps (against 33); then a short Sonnet check. Earlier: none until Sam answers; then the chat that gets his answers carries them (Opus high: planning the still gate / rough cameras, section 8 causes B and C).
- **Needs Sam:** nothing new (his Y, 9 Dec: chainguard.start_line built). Older: questions 2 and 3 of chat 4's first message (picture checks before he sees stills; every camera roughed out in planning), not asked again.
- **Read:** guides/job-packs.md, A tool job; this file, sections 8-11.
- **Open rule requests:** none.
- **For Claude:** handover.start_card, handover.STAND_CHARS, chainguard.decide; page.py _stem/_head/BUILD_SAME/TAIL in find(..., 'all'); toolhealth BOOKKEEPING; patriots5-page.md is 55% of its code (brexit 17%), unchanged by chat 5: older than this job, a later tool job's.

## 10. Word forms, whole descriptions, building words (chat 5, 29 Nov, Opus medium)
Sam's words carried from chat 4: "This job has been run multiple times." "Before we go onto anything else, this needs to be assured."
**Fair test first:** 10 new building questions (qs.py Q3), each with its answer file, committed (903ecfe6) before any
code change. Old finder on them: 3 of 10 in the top 3.
**Measured, each change alone (scratch replay of the real scoring):** word endings: Q3 3 -> 6, old 27 22 -> 21;
same-meaning words: Q3 3 -> 4, old 22; whole descriptions at full weight: old 22 -> 17 (long files matched
everything), length-scaled instead: worse (15-17). Kept: all three, the words past the old 600/240 cut at half
weight: **old 27: 22 (first 20: 18, held-out 7: 4), new 10: 6.** Tuning stopped there so Q3 stays a fair test.
Misses left: castjudge, handcheck, facepick, face, places (old); mouths, lying_flat, solid_seat, subtitles, readtime
(new; readtime's question names the wolf, so the wolf film wins, a fair miss).
**Real notes:** toolhealth said 9 of 12 with the old finder and the new alike: 4 of the 12 were chat 4 typing Sam's
old notes in as trials, then changing stepcost.py (measures chats, draws nothing). Fixed (all films): files that
measure chats count as tools (toolhealth BOOKKEEPING); a lookup inside a kit test is not logged as a note. Now 12 of
12. Kittest finder_use_skips_trials fails on the old code naming all 4 faults, passes now.
**Kit tests:** round_page, code_finder_replay, finder_reaches_whole_project (bar raised: 22 of 27 and 6 of 10),
finder_reaches_shared_nod, places_from_a_description, finder_knows_sams_words, finder_use_skips_trials: pass.
The notes page a round reads is unchanged (only the shared map, never read whole, grew).
**Honest limit:** it matches words, not meaning: a question in words no description uses still misses.

Handover check answered (chat 5):
finder reach: page.py (tool job: the finder's own code, named by the job itself, not a film note)
finder reach: toolhealth.py (tool job: the real-notes replay, found from its own printed 9 of 12, not a film note)
Branch claude/animation-acting-notes-dpbmzg: another chat's live patriots5 work (Sam's 15 notes, actcheck), 19 min old, pushed by that chat itself; not merged here.
Branches claude/r16-floor-deny and claude/r16-floor-all: chat 1's start-up test settings (section 6, archived), never to merge.
No app cost figure: get_session (no id) has no usage figure (only context and worker_epoch 1).

Cost line (recorded every handover; shown to Sam only on a problem): film so far 4.26% of a week (2026-11-29)

## 11. Part 2: did the cuts lower the cost per chat? (9 Dec, session_01U3pKQxnQ4jV2W84yWB9Lfw, Opus high)
Measured from the ledgers (chats of 20+ steps; usd from each chat's own usage):
| Chats | n | $ a chat | steps | $ a step | start-up | re-learning steps (median) |
|---|---|---|---|---|---|---|
| Patriot 5 before the cut (28-29 Nov) | 9 | 6.33 | 91 | 0.069 | 97k | 18 |
| Patriot 5 after | 22 | 6.40 | 111 | 0.058 | 58k | 18 |
| dwpd / huangderful (accounts B, C) | 14 / 12 | 6.98 / 7.97 | 131 / 153 | 0.053 / 0.052 | 42k | 14 / 20 |
| Coplifting (account A, newest) | 21 | 6.94 | 116 | 0.060 | 54k | **33** |
**Answer:** the start-up cut is real (97k -> 42k; 54k on account A, the add-ons Sam kept: C1 no) and a step costs
13-25% less, but a chat costs no less: chats run longer (91 -> 116-153 steps). This chat's own start-up: 41.8k.
**Coplifting's re-learning doubled:** median 33 steps (0.41% of a week, ~22% of each chat) before the first change.
Causes, measured: (1) none of its 18 handovers had a "For Claude" line (dwpd none either), so C2's card printed no
code; e.g. chat d30e6d65 hand-read world.py in 7 pieces and views_d's nod; (2) its handover grew to 14.7k
characters (~3.7k tokens; other films 1.7-2.9k), re-read at every step; it also has no Next line.
**Built (tool, kit test):** start card takes module.name from the whole handover when there is no For Claude line
(14 names, file:lines; views_d.x found as views.x) and prints HANDOVER SIZE over 4,000 characters (move finished
lines to the archive, open ones stay). Kittest start_card_steps: third saved start tests/start-card/coplifting-9dec.md
(fails on the old code, passes now). Found: start_card_steps had lost its @test line, so it never ran since 29 Nov;
put back. Proof of saving: NOT YET; the next film's median re-learning steps against 33 (and 14-20).
**Built on Sam's Y (9 Dec, same chat; the app had refused the hook change before his yes):** chainguard.start_line: when a chat opens
the next one, add `python3 source/handover.py start PARENT --film FILM` to an opening message that lacks it (parent
from CLAUDE_CODE_REMOTE_SESSION_ID, film from ledger.film_of; never refuses). Kittest in chainguard test(): Coplifting
chat 8's opening message gets the line; one that has it is left alone (kittest chain_model_lock runs it: passes; a live trial added the line with this chat's id and job).
Branches named at the Y (not merged, not R16's): claude/r18-clipping-mend (R18's live work), claude/stoic-einstein-ubj17q (plainwords and kittests_proposals, another chat's), claude/friendly-wozniak-c9upu6 and claude/epic-mayer-s9x95g (plainwords log only).
**Open, measured only:** "the app's notices" = 8.9% of Coplifting's cost (two chats 29% and 40%; 1-2% on most films).
Its chats are on account A and cannot be opened from here, so not explained; may be a measuring fault (records the
app never sends, shared in by size). Also: limits.py's rewritten commands are saved as hook records (~290 tokens each)
and counted as "our hooks" though likely never sent (R13's file; not touched).
