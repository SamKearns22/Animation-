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
- **Done (chat 4, 29 Nov):** sections 8-9: causes of planning and building steps; the code lookup reaches 362 of 362 files (building questions 10 -> 22 of 27, real notes 12/12, kittest finder_reaches_whole_project); why 22/27 answered (2 fair answers the key refused, 3 real misses: word endings, descriptions cut at 600 characters, other films' hand code outranking views.hands_onto).
- **Next:** chat 5 (Opus medium: building from a clear plan, Sam's Y 29 Nov): first write 10 NEW building questions with their answer files into notes/learn/kit-finder/qs.py as Q3 and commit them BEFORE any change; then in page.py find(..., 'all') only: 1 word endings folded (ing, ed, es, feet/foot), 2 whole file and def descriptions read (no 600/240 cut) in the shared map, 3 a short same-meaning list for building words (bed bunk cot, hands palms, climb step) beside SAME; 4 report Q1+Q2 and Q3 top-3 scores; real notes (toolhealth finder_use) must stay 12/12 and kittests round_page, code_finder_replay, finder_reaches_whole_project, finder_reaches_shared_nod, places_from_a_description, finder_knows_sams_words must pass; raise the kittest bar to the new score. Then tell Sam the numbers in plain words.
- **Needs Sam:** questions 2 and 3 of chat 4's first message (picture checks before he sees stills; every camera roughed out in planning).
- **Read:** guides/job-packs.md, A tool job; this file, sections 8-9 and the lines under them.
- **Open rule requests:** none.
- **For Claude:** page.py find()/files()/_codemap()/show(); notes/learn/kit-finder/replay_page.py (run it); toolhealth.finder_use; no app cost figure on record for chat 4.

## 6. Chat 1 again: the whole start-up measured, and a cost model of The Patriot 5 (29 Nov, Opus high)
Asked by the parent chat session_01GznaATLeW8dSRuKsmMj9DX, relaying Sam (twice): break down the whole start-up,
model a film's cost by stage, measure each lever, sum only measured savings, say plainly if 15% is out of reach.

**Start-up, measured on three fresh test chats (Sonnet, prompt "reply OK", first-step usage, 29 Nov 08:59-09:02):**
| Chat | Settings | First-step tokens |
|---|---|---|
| session_01GznaATUV3YzsRd62wEVpy5 | main line (chat 3's C1b: 36 unused app tools blocked) | **55,442** |
| session_01GznaAVJfFbot3yq8NJ4Hph | branch claude/r16-floor-deny: a different block list (adds Claude Docs, TinyFish, NotebookEdit, worktrees, Cron; leaves the environment tools, set_session_title, interrupt_session, connector tools) | 58,759 |
| session_01GznaARczTmQ5Je67wVbmJB | branch claude/r16-floor-all: that list + ENABLE_TOOL_SEARCH=true + enabledPlugins anthropic-skills off | 58,031 |
Before any block: Sonnet chats on record 93k (01Gzna family, 28-29 Nov), Opus 97-98k. **Measured: the floor fell
from ~93k to ~55k (-40%).** The environment tools (create/update/switch/get/list_environment) are the heaviest
single group: the list without them came out 3.3k higher despite also blocking the two add-ons. Load-tools-when-named
plus skills-pack-off saved only 0.7k: the skills pack setting most likely did not take; the skills list (~4.5k) could
not be hidden from the project (Sam's idea 3: not possible from here, measured).
Proof the app obeys project blocks: when this chat checked out the trial branch, the app removed the blocked tools
from this chat live ("Denied by a permission rule").
Test branches claude/r16-floor-deny and claude/r16-floor-all: test only, never to merge.

**The Patriot 5 by stage (24 chats, 2,042 steps, 43.53% of a week; plan 15.4%):**
| Stage | Chats | Steps | % of week | Planned |
|---|---|---|---|---|
| Learning new pieces before the plan (Patriot redraw, tower, walking boat) | 5 | 429 | 8.91 | 0 |
| Plan | 1 | 204 | 3.84 | (in cast) |
| Cast, sets, stills and Sam's notes on them (chats 6-13c) | 12 | 1,086 | 22.51 | 5.9 (cast+sets+board) |
| Moves and joining the film (14-15) | 2 | 238 | 4.70 | 5.0 |
| Pre-flight and its fixes (16-18) | 3 | ~60+ | 3.42 | ~0.5 |
| Animatic (Sonnet) | 1 | 25 | 0.15 | 0.5 |
By cause (whole film): start-up floor 21.1%, carried history 27.5%, new writes 21.9%, Claude's words 21.8%, rest 7.7%.
Chat 17 (2.38) was mostly making checks follow the drawing (20 pre-flight faults, most false alarms).

**Levers, each with how it was measured:**
1. Floor cut (blocks already on the main line): measured 93-98k -> 55k. At 120-step chats, floor + carried cost per
   step falls 22% (records' history growth, median 1.6k a step; project prices); those two are 48.6% of the film ->
   **about 10% of a film's cost, measured on fresh chats, arithmetic on the records.** Proof on a real film: the next
   chats' floor_k in the ledger (FLOOR line).
2. Shorter chats: computed, not proven. Cheapest length with the new floor is 75 steps (if a chat re-learns ~20 steps)
   or 60 (if the start card cuts re-learning to ~8): 7-14% less overhead per step than 120 -> 3-7% of a film.
   Needs: the start card's re-learning steps measured on the next film (ledger work_step).
3. Sam's idea 1, fewer steps (batched commands, no file opened before the start card names it): not yet proven;
   the records cannot tell which steps could have been merged. Needs: count steps per chat on the next film against
   Patriot 5's median (the start card is built; C2).
4. Sam's idea 2, less written reasoning on routine steps: measured ceiling is small. Sonnet routine chats were 1.17 of
   43.53 (2.7%); halving their words saves under 1% of a film. Lowering effort on Opus building chats risks the
   drawing: not proposed.
5. Sam's idea 3, hide unused skills: measured, cannot be done from the project (0.7k at most with the settings tried;
   whole list ~4.5k = ~8% of the new floor, ~1.7% of a chat if it ever could be).
6. Catching faults earlier: pre-flight fixes cost 3.42 (7.9%); about two thirds was checks misjudging the drawing
   (chat 17's own log). Not yet proven: needs pre-flight run on set stills during building (as the cover check now
   does), measured on the next film's pre-flight chat count.
7. Less new building per film: the 8.91 learning chats and much of the 22.51 stills stage built shared pieces
   (walking boat, tower, bunk climb, night room, painter order, new checks). Not measured exactly: the records do
   not split building from film work.

**Sum of what is measured: about 10% of a film's cost (lever 1).** Patriot 5 at 43.5% would have been about 39%.
**15% is not reachable by token savings: short by about 24 points.** At about 1.4-1.7% a chat after the floor cut,
15% allows 9-11 chats; Patriot 5 took 24. What the project would need to learn or have (Statement Two): a film whose
pieces already exist (the kit catalogue covers the brief before the plan), stills right before Sam sees them, checks
that do not misjudge drawings. These are not proven; each needs a film to test on.

Cost line (recorded every handover; shown to Sam only on a problem): film so far 4.26% of a week (2026-11-29)
