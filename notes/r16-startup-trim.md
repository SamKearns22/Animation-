# R16: trim the start-up reading and Claude's own writing (Sam's "Do it", 29 Nov)

Kind: tool job (shared, every film). No film, shot, camera or beat touched. Part 1 only (measure, propose); nothing
cut before Sam's Y.

## Brief checklist (Sam's asks)
- [x] 1. Measure what a chat reads at start, item by item, for 4-5 recent chats from different stages.
- [x] 2. Rank the items; propose cuts, each with what is lost, what is gained, and the kit test that would catch harm.
- [x] 3. Report to Sam in plain words, numbered questions, a Lost:/Added: line each. Nothing cut before his Y.

## Estimate
Predicted 2-4% of a week. This chat: about 45 steps, Opus.

## 1. What a chat reads before its first step (this chat, 29 Nov: 98,070 tokens, exact, from its own record)
Sizes from the chat record in characters; tokens at about 3.7 characters a token for prose and 2.5 for tool names
(checked against this chat's own steps). Tool descriptions are not in the record: they are the remainder.

| Item | Chars | ~Tokens | Who controls it |
|---|---|---|---|
| The app's own tool descriptions (chats, artifacts, shell, files, ~70 tools) | not recorded | ~68,000 | the app (Anthropic) |
| The app's own instructions (system prompt) | 17,259 | ~4,700 | the app |
| Firecrawl web connector (4 loaded tools, notes, 30 names) | ~20,000 | ~6,400 | Sam (connector) |
| Skill list: built-in skills | 7,400 | ~2,000 | the app |
| Skill list: "anthropic-skills" pack (pdf, docx, pptx, browsers ...) | 9,502 | ~2,500 | Sam's account |
| TinyFish web connector (notes + 45 names) | 5,852 | ~1,900 | Sam (connector) |
| Claude Docs connector (notes + 3 tools) | ~4,200 | ~1,300 | Sam (connector) |
| Helper list (agents; ours are critic and namer, ~600 chars) | 5,513 | ~1,500 | the app (+ ours) |
| **CLAUDE.md** | 18,871 | **~5,100** | **us** |
| Start-up hook (branch list) | 1,081 | ~300 | us |
| The handover message that opened the chat | 1,756 | ~500 | us |
| Date, model, environment notes | ~2,000 | ~600 | the app |

**Ours is about 6,000 of 98,000 (6%).** The jump from 83-85k (before 28 Nov, every chat in the 01J1JB7 family) to
93-98k (from 28 Nov, the 01Gzna family; Sonnet 83k -> 93k) is about 12,000 tokens, which matches the three web
connectors plus the anthropic-skills pack arriving: they are the only new items in the list.

Then the start ritual each chat runs (measured): `handover.py start` prints 7,951 chars (~2,200 tokens); the job-pack
section 800-4,500 chars (~200-1,200); the film's Where things stand ~2,900 chars (~800); status 222 chars. ~4,000 tokens.

## 2. What the start-up costs, in the ledgers (8 chats, four stages)
| Chat | Stage, model | Steps | % of week | Floor k | Floor share of chat | Steps to first work | % of week before work | Read before work (k) |
|---|---|---|---|---|---|---|---|---|
| P5 plan | plan, Opus | 204 | 3.84 | 83 | 21.8% | 5 | 0.10 | 2 |
| P5 notes | notes, Opus | 88 | 1.90 | 83 | 25.8% | 40 | 0.62 | 33 (old film code, pictures) |
| P5 sets | sets, Opus | 124 | 2.30 | 97 | 25.7% | 26 | 0.60 | 11 |
| P5 chat 14 | build, Opus | 114 | 2.48 | 97 | 21.9% | 18 | 0.29 | 8 |
| P5 fix | fix, Opus | 60 | 0.86 | 97 | 36.7% | 26 | 0.38 | 6 |
| P5 places | build, Opus | 42 | 0.68 | 98 | 29.2% | 17 | 0.32 | 12 |
| cost-spike tool | tool, Opus | 121 | 2.29 | 85 | 22.5% | 28 | 0.44 | 25 (face code) |
| P5 animatic | routine, Sonnet | 4 | 0.05 | 93 | 14.5% | - | - | 2 |

Patriot 5, all 20 recorded chats, share of cost: start-up reading 22.6%; thinking 17.6%; writing code 11.3%; messages
and reminders 11.0% (37.5% in chat 14, 23.6% in the plan chat: not yet explained); reading kit code 7.6%; commands
5.8%; reading notes 4.5%; pictures 4.4%; writing notes 3.3%; messages to Sam 1.7%.

Findings, ranked by what they cost a chat:
1. **Claude's own words, 35-40%** (thinking, code, commands, notes). The biggest share we control.
2. **Getting going: 17-40 steps and 0.3-0.6% of a week per Opus chat (15-30% of it) before the first real change.**
   The rules read in that time are small (~4k); the rest is hunting in kit code and pictures the handover could name.
3. **The start-up floor, ~22% of a chat**, but 94% of it is the app's and the account's, not ours. The 28 Nov
   connectors add ~12k tokens to every step of every chat: ~2.5-3% of each chat (~0.05% of a week; ~1% a film).
4. **Messages and reminders, 11% (up to 37%)**: unexplained; measure before cutting anything.
5. CLAUDE.md, 5k tokens: halving it saves ~0.5% of a chat. Smallest lever, highest risk (rules fall out of view).

## 3. Proposed cuts (for Sam's Y; nothing built)
- C1. Turn off the unused web connectors (Sam, in claude.ai settings, Connectors): TinyFish and Claude Docs (no film
  uses them; ~3,200 tokens a step); Firecrawl too only if he agrees reference photos can come through the built-in web
  search (~6,400 more). Lost: those tools in every chat (Firecrawl is used for reference photos at planning).
  Added: ~3-9k fewer tokens on every step. Test: kit test `startup_floor` reads each chat's floor from the ledger and
  flags a chat over 90k (catches a connector coming back) and a planning chat that needed photos and had no web tool.
- C2. A start card: `handover.py start` prints, in one step, the pack section, the handover and the exact functions
  and lines the next step touches (from touch.py's index, named on the "For Claude" line). Lost: nothing; the chat
  still opens files the card does not name. Added: aim 17-40 -> under 10 steps before first work (~0.2% of a week a
  chat). Test: kit test `start_card_steps` replays saved starts (P5 notes, cost-spike tool) and fails if the card
  misses a file that chat went on to edit; the ledger's work_step is compared over the next film.
- C3. Shorter routine writing: on Sonnet routine stages one command per step (pre-flight + render + finish chained),
  no thinking written out for routine steps, notes lines in the handover's own words (no restating). Lost: some
  visible working on routine steps. Added: aim a fifth less of Claude's words there. Test: kit test
  `routine_words` flags a routine chat whose words share is over its film's median; plain-words check unchanged.
- C4. Measure the reminders first: split "messages and reminders" by source (Sam, the app's notices, our hooks,
  background-job notices) in stepcost.py. Lost: nothing. Added: knowing what the 11-37% is before cutting.
  Test: kit test on a made-up chat with one of each kind.
- C5 (not recommended now). Move the handover and file-size detail out of CLAUDE.md into the job packs (~1.5k tokens).
  Lost: those rules seen at every step. Added: ~0.3% of a chat. Test: kit test `rule_anchor` checks each rule's key
  phrase is still in CLAUDE.md or in the pack the handover names.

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

## 5. Chat 3 results (29 Nov, Sonnet)
- **Start-up size: 95k tokens (FLOOR line), still over 90k** (chat 2: 97k; the block took only 2-3k off).
- **mcp__ names loaded in this chat's own tool list (always loaded, schemas in the start-up):**
  - Firecrawl (server c48b1438...): mcp__c48b1438-a19b-4a97-9789-1cac9ceabdff__firecrawl_scrape, __firecrawl_search,
    __alexandria_library_read, __alexandria_library_search. Named-only (deferred, name list only): firecrawl_agent,
    _agent_status, _check_crawl_status, _crawl, _credit_usage, _developer_search, _feedback, _gov_search, _interact,
    _interact_stop, _map, _monitor_* (9), _parse, _research_* (5), _save_skill, _search_feedback, _usage_dashboard,
    jobs_search, people_company_enrich, people_company_search.
  - Claude Code Remote (server claude-code-remote), all always loaded, the biggest left: mcp__claude-code-remote__add_repo,
    archive_session, confirm_repository_trust, create_environment, create_session, create_trigger, delete_trigger,
    fire_trigger, get_environment, get_event, get_session, get_trigger, interrupt_session, list_computer_folders,
    list_environments, list_events, list_repos, list_sessions, list_triggers, read_documentation, register_repo_root,
    request_computer_folder, request_credential, send_later, send_message, set_session_tags, set_session_title,
    subscribe_pr_activity, switch_environment, unarchive_session, unsubscribe_pr_activity, unwatch_url,
    update_environment, update_trigger, watch_url (35).
  - **Still loaded: Firecrawl and Claude Code Remote.** TinyFish (server 193aa71a...) and Claude Docs (1a59c906...)
    tools are gone, but their long "MCP Server Instructions" text is still in the opening message: the deny list removes
    tools, not the instruction text. Sam kept Firecrawl on. Claude Code Remote is needed (chats open the next chat with it).
  - Settings not changed (as told). Not added to the deny list: Remote is how chats chain; Firecrawl is Sam's.
- **Next film comparison: not possible yet.** No chat in notes/ledger is dated after 29 Nov (newest rows 29 Nov:
  patriots5, proposal-route, cost-spike-fix, this job). Nothing to compare for cost per chat (1.9% of a week), steps
  before first work (17-40 before) or the messages-and-reminders split. Not waiting; no check-ins scheduled.
- **Handover check, settled:** FLOOR 95k = the above (the check asks to deny "an add-on back"; none came back, the two
  blocked stay blocked, the rest are the two kept on purpose; the check's wording fits only a returned add-on, so this
  FLOOR line stays until Sam decides on Remote/Firecrawl). COST: get_session shows only context_usage, no cost_usd, so
  no appcost line can be written (same as chat 2).
- **Branches named (not merged; logs and old work, none for R16):** trusting-babbage-a1n892 (plain-words example +
  log), festive-archimedes-c2uemp (chainguard/plainwords logs), lucid-archimedes-z91suc, jolly-ramanujan-2lcl2o,
  upbeat-dirac-w16tn9 (logs, a settled waiting list), gta-v5-sound-draft (unrouted proposals), gta-chat46-build and
  gta-chat31 (GTA logs, leanout.py), dreamy-fermi-vkhutz (gta_story_post.py).

- **Added on resume (29 Nov, same chat):** the add-ons came back under new names in this chat's start-up: Firecrawl as
  mcp__Firecrawl__* (4 always loaded, 31 by name), and the instruction text of "Finish" (TinyFish) and "Claude_Docs"
  is in the start-up again. So the block may not hold for the new names (the FLOOR line's "may have a new name").
  Not changed (told not to). For Sam to decide: add Finish and Claude_Docs by their new names to the project block.
- Branch also named: admiring-galileo-3oorwx (source/handcheck.py, kittests_late_nov.py; not R16's, left for its own job).

- **C1b built (Sam, 29 Nov, "drastically cut the areas that cost most"):** the project block list in .claude/settings.json
  now also removes the app tools no film or chat-chain step uses: Artifact (3), plugin/skill suggesters, ScheduleWakeup,
  connector/registry search, DesignSync, and 24 Claude Code Remote tools (triggers, environments, computer folders,
  credentials, PR watching, tags, titles, interrupt, unarchive, send_later). Kept: SendUserFile (clips), create_session,
  get_session, list_events, list_sessions, send_message, add_repo, register_repo_root, archive_session, read_documentation,
  Firecrawl (Sam's picture search). Expected saving: the tool descriptions are the biggest block (~68k, app's); Artifact
  and these ~24 are roughly 12-18k of it (estimate, not measured). Proof so far: the tools left this chat's list the
  moment it was saved. Unproven: the next fresh chat's FLOOR line. Test: kittest startup_floor extended (green).
  If a chat needs one back: remove its name from the list for that chat only.

- Branch claude/admiring-galileo-3oorwx (Patriot 5's animatic chat, running now): named, not merged; not R16 work. App cost again none from get_session.
- Test chats session_01GznaATUV3YzsRd62wEVpy5, session_01GznaAVJfFbot3yq8NJ4Hph, session_01GznaARczTmQ5Je67wVbmJB: done (each replied OK); archive when Sam allows.

## 7. Sam's answers (29 Nov, after the cost model)
- Q1 Y: six more unused tools blocked in .claude/settings.json (NotebookEdit, EnterWorktree, ExitWorktree, CronCreate,
  CronDelete, CronList); kit test startup_floor now checks them and that Firecrawl stays allowed (passes). The add-ons
  stay unblocked (C1 paused). Saving measured by the next fresh chat's floor.
- Q2, Q3: Sam: "2 and 3 seem just to be about forecasting and therefore aren't effective." Dropped.
- New ask: "Build a plan for cost reducing in the build stage via more intelligent and organised working" + "And the
  planning stage." Handed to chat 4 (Opus high, planning), section 6 as its data.

## Where things stand
- **Locked by Sam:** no film touched; nothing beyond C2-C4 and the main line's tool blocks without his Y.
- **Rules that bite next:** back-end proposals explained plainly; No rule without a working check; Every fix for all films.
- **Done (chat 1, 29 Nov):** start-up measured on three fresh chats (93k -> 55k with the project tool blocks); Patriot 5 cost model by stage and cause; levers measured or marked unproven (section 6). Chat 2 built C2-C4; C1 paused.
- **Next:** chat 4 (Opus high: planning a new way of working): a plan to cut the cost of the planning and building stages by working smarter (section 7), measured on Patriot 5's records, only what is shown to work, reported to Sam with numbered questions; nothing changed before his Y.
- **Needs Sam:** his answers to chat 4's plan.
- **Read:** guides/job-packs.md, A tool job; this file, section 6.
- **Open rule requests:** Q2 would change CLAUDE.md "Chat size" (Sam's rule): exact wording to him before writing.
- **For Claude:** test chats and branches in section 6; .claude/settings.json permissions.deny; ledger.py, stepcost.py.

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

Cost line (recorded every handover; shown to Sam only on a problem): film so far 1.76% of a week (2026-11-29)
