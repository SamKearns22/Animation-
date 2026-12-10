# R20: sort the rulebook (Sam, 9 Dec; process job, costed apart from any film)

Sam, 9 Dec: the rule sheet should be condensed, reorganised and sorted so less is read; rules a tool simply does should be
part of the kit, not rules to read ("Right first time").

## Where things stand
- Done: rules 8, 50, 48, 88, 63, 65 deleted; 39 rules moved to "Built in" (tags beside the code, `builtin.py`); 25 left as
  rules (17 to read, 8 marked ASK); rule 93 wins and every send advises; rule 89 advice only; rule 59 wins over the 26 Nov line.
- Next (Opus, medium; a fix): follow the newest "Sam, 10 Dec" and "R21" sections below, whose Next lines are the current ones.
- Needs Sam: the five ASK questions (small ones automatic Y/N; medium ones priced later Y/N; leave moves by numbers Y/N;
  rule 14 refusal advice only Y/N; saved example for rule 102 Y/N).
- Open: 23 built-in rules name no test (a listed gap, Sam's Y, 9 Dec); rule 90's two named tests do not exist (names removed).
- Read: `guides/film-quality-rules.md`; `guides/kit-catalogue.md` "Built in"; `guides/rule-history.md` "Changes of 9 Dec" and
  "Sorting pass".
- For Claude: source/builtin.py (tags, `check`, `untested`); kittest `built_in_table_from_tags`.

## Sam, 10 Dec
- Sam: "Explain 3" (moves by numbers: answered in chat) and "room tone shouldn't be a check we need anymore and can be deleted entirely from project."
- Next (Opus, medium; a fix): delete room tone entirely: rule S3 (already out of the rulebook? no: it is an ASK row), `filmkit.hiss_check` and its kittest `hiss_heard_only_between_lines`, the calls in the films (about 17 files: grep -il "room tone|hiss" source), `rule_proofs.json` entry, catalogue lines, and any code that ADDS room tone. Keep every film's output sound as it is today unless a film actually lays room tone. Tell Sam what went (one "Lost:" line). Then the other four ASK questions still wait on Sam.

## Sam, 10 Dec: "follow your recommendations for the ASK questions" (all five = Y to my pick)
1. Make the small ones automatic: likeness of famous heads (the cast sheet advises when a head has no likeness pass), woman or man marked on every person, voice polish (the finishing step applies it by default). Room tone is NOT in this list: Sam had it deleted entirely (another chat).
2. Hair, beards and eye-lines: one priced proposal each (what it makes, cost, steps), no building until Sam says Y to a price.
3. Moves by numbers: leave as a tool the film calls, with its warning. Nothing to do.
4. Rule 14: the pre-run check's refusal to run until the brief is filled in and the shot board is delivered becomes advice only (rule 93); say so in the rulebook's tool-list line and its history.
5. Add the saved example for rule 102 to source/rule_proofs.json from Sam's own words (notes/ledger/sam, rule-history "Rule 102"), so the saved-example test passes.
- Next (Opus, medium; chain after the room tone chat has pushed: fetch and merge the main line first): do 1, 3 (nothing), 4, 5; then price 2 as three plain proposals sent to Sam as one numbered Y/N message. Each automatic one: the old row leaves the rulebook, a BUILT-IN tag goes beside the code (`builtin.py`), a test is named.

## Chat 3 (10 Dec): done
- Done: rules 49, S12, S11 built in (tags, kittests); rule 14 refusal now advice only; rule 102 saved example added; room tone (S3) left to the other chat.
- Sent to Sam: three priced proposals (hair ~1.5%, beards ~1%, eye-lines ~1% of a week, estimates). Waiting on Y/N each. No building until Y.
- Open: rule_proofs_gate fails on an earlier rule ("No contact sheets", CLAUDE.md) with no proof entry: not mine, not fixed. Row S3 still in the rulebook until the room tone chat pushes.
## Done 10 Dec (chat 2): room tone deleted entirely (rule row S3, hiss_check, its kit test, proofs entry, catalogue lines, calls in 7 films). No film laid room tone, so no sound changes. The other four ASK questions: see 'follow your recommendations' above.
## R21 (Sam, 10 Dec): trim the watcher ("Y, go with the trimmed version")
Sam found the watcher's daily line meaningless ("Watcher: 42 systems checked, 17 still broken (on the list, each owned)") and asked if it is useful at all. Findings (source/watcher.py `stop()` about lines 384-425; `owned()` about line 373): "owned" matched by CATEGORY (the word before |), so any new fault in a category already on notes/logs/broken.md (rules, unlisted) was silently treated as owned, and the 7-day expiry in its docstring is never checked; 12 of the 17 faults were rule-paperwork (ruleproofs: a rule with no saved example, or naming a kittest that does not exist), 5 were "no promise written" for tools.
Sam's Y: keep only the core, drop the rest, tell Sam nothing unless a core check is broken.
- KEEP (live checks): the saver of Sam's messages; chat hand-offs (the chain opening the next chat, the main-line save); every automatic helper (hook) still runs; the code finder reminder if it is cheap.
- DROP from the watcher: the ruleproofs faults (ruleproofs.py and its handover-end gate stay as they are; only the watcher stops repeating them) and the "UNLISTED: has no promise" complaints.
- Stop step: silent unless a kept check is broken; then ONE plain line for Sam ("Broken: what, in plain words; fixing it first"). No daily count line.
- Ownership per fault (the whole id), expiring after 7 days, so a new fault is never silenced by an old entry.
- Update the kittest `watcher_catches_last_weeks_four`; the watcher's own docstring; the kit list line in handover start.
- Next (Opus, medium; a fix to a tool, process work costed apart): do the above; run `python3 source/watcher.py check` before and after and report both counts to Sam in plain words (numbers by topic, no codes).
## Done 10 Dec (R21): the watcher trimmed
- Before: 17 complaints (12 rule paperwork, 5 "no promise written"), 0 live faults. After: none; the core checks hold.
- Kept: every helper (hook) wired to a real file and seen running (this covers the message saver, the chain guard and the code finder reminder, each a hook); no built tool left switched off.
- Dropped from the watcher: the rule paperwork (ruleproofs.py and its handover-end gate unchanged), the "no promise" complaints (`watcher.py unlisted` by hand), the kit-list check (kit list vs Sam's Y; one fault ever, 17 Nov), the daily count line, and the RULES line at chat start.
- Ownership: per fault (kind:hash of its text), 7 days from its line on notes/logs/broken.md; the old kind-only lines own nothing now.
- Kittest `watcher_catches_last_weeks_four` rewritten (core only, ownership and expiry, silent Stop, one block per new fault); passes with `tools_switched_on` and `tool_health_report`.
- Next: nothing for R21. The R20 ASK work above (items 1, 4, 5, and pricing 2) is the open line.

## Chat 3 part 2 (10 Dec): Sam said "Do all 3" (beards, hair, eye-lines)
- Done: autolook.py (rule 43), castsheet beard_advice + hair_advice, tags and kittests; Coplifting test: the tool finds the officers looking the wrong way.
- Open: redraw officers' eyes (needs Sam's Y); officer 2 under the 15-degree limit; general hair photo comparison.
