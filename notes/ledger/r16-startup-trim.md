# Ledger: r16-startup-trim

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 6.03%; 5 chats, 0 rounds, 1 notes, 1 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-29 | 37924a16 | est | opus | auto |  | 1.34 |  | 0 | 0 |
| 2026-11-29 | cb7be13a | est | sonnet | auto |  | 0.42 |  | 0 | 0 |
| 2026-11-29 | 726efac6 | est | opus | tool |  | 2.5 |  | 1 | 1 |
| 2026-11-29 | 40b02d9d | est | opus | auto |  | 0.67 |  | 0 | 0 |
| 2026-11-29 | 71436874 | est | opus | auto |  | 1.1 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-11-29 37924a16 (auto): 69 steps, history 201k at the end; Claude's words (thinking and writing) 27.7%, start-up reading 24.3%, tool search 23.8%, memory lapses (re-paying for the whole chat after a gap) 15.8%, renders 3.4%, start-up and handover tools 1.8%, app tools (chats, files sent) 1.3%, messages and reminders 0.9%, reading notes 0.5%, small shell commands (listing, moving, copying) 0.3%, reading chat records 0.2%
- 2026-11-29 cb7be13a (auto): 29 steps, history 118k at the end; start-up reading 37.3%, memory lapses (re-paying for the whole chat after a gap) 27.2%, Claude's words (thinking and writing) 17%, tool search 12.4%, messages and reminders 5%, running checks and tools 0.5%, app tools (chats, files sent) 0.3%, reading chat records 0.3%
- 2026-11-29 726efac6 (tool): 116 steps, history 248k at the end; Claude's words (thinking and writing) 32.4%, memory lapses (re-paying for the whole chat after a gap) 17.7%, tool search 17.4%, start-up reading 12.8%, page.py 12%, messages and reminders 3.1%, reading chat records 2.1%, reading notes 1.7%, running checks and tools 0.5%, tool lookups 0.1%, app tools (chats, files sent) 0.1%, small shell commands (listing, moving, copying) 0.1%
- 2026-11-29 40b02d9d (auto): 57 steps, history 125k at the end; Claude's words (thinking and writing) 33.8%, start-up reading 23.9%, page.py 18.9%, tool search 16.3%, reading kit code 3.6%, small shell commands (listing, moving, copying) 1%, messages and reminders 0.9%, whole-file .py read 0.7%, app tools (chats, files sent) 0.4%, reading chat records 0.4%, reading notes 0.1%, tool lookups 0.1%
- 2026-11-29 71436874 (auto): 60 steps, history 190k at the end; Claude's words (thinking and writing) 35.3%, tool search 25.7%, start-up reading 15.2%, page.py 6.9%, reading files outside the project (scratch, logs) 6%, reading guides 3.9%, messages and reminders 3.6%, start-up and handover tools 1.4%, renders 1.3%, running checks and tools 0.7%, git and saving 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-11-29 37924a16 (auto): new writes 35.5%, start-up floor 28.6%, Claude's words 20.8%, carried history 15.1%. Biggest origins: Claude's words 32.6%, start-up floor 28.6%, cache re-write 18.6%. Leftover 0%
- 2026-11-29 cb7be13a (auto): start-up floor 41.2%, new writes 41%, Claude's words 14.3%, carried history 3.5%. Biggest origins: start-up floor 41.2%, cache re-write 30%, Claude's words 18.8%. Leftover 0%
- 2026-11-29 726efac6 (tool): new writes 37.8%, carried history 24.1%, Claude's words 22.8%, start-up floor 15.3%. Biggest origins: Claude's words 38.7%, cache re-write 21.2%, start-up floor 15.3%. Leftover 0%
- 2026-11-29 40b02d9d (auto): start-up floor 32.1%, Claude's words 30.1%, new writes 22%, carried history 15.8%. Biggest origins: Claude's words 45.4%, start-up floor 32.1%, result: tool search 10.2%. Leftover 0%
- 2026-11-29 71436874 (auto): Claude's words 29.8%, new writes 26.3%, carried history 23.5%, start-up floor 20.3%. Biggest origins: Claude's words 47.3%, start-up floor 20.3%, result: tool search 15.4%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 23% of the film (1.39% of a week over 5 chats: start 1.37, re-learning 0.02; 0.28% a chat; step-1 context re-read is 19% of a chat on average).
- 2026-11-29 37924a16: step-1 context 97k; first real work at step 12 (0.22% of a week); read before it: source/stepcost.py 5.1k, notes/r16-startup-trim.md 2.4k, source/kittests.py 0.8k, source/kittests_body.py 0.8k, source/dearest.py 0.7k, guides/job-packs.md 0.1k
- 2026-11-29 cb7be13a: step-1 context 95k; first real work at step 16 (0.22% of a week); read before it: notes/r16-startup-trim.md 1.9k, .claude/settings.json 1.1k
- 2026-11-29 726efac6: step-1 context 58k; first real work at step 30 (0.47% of a week); read before it: guides/kit-catalogue.md 1.3k, guides/job-packs.md 1k, notes/r16-startup-trim.md 1k, source/stepcost.py 1k, source/page.py 0.9k, notes/archive/patriots5-kit-found.md 0.6k
- 2026-11-29 40b02d9d: step-1 context 58k; first real work at step 6 (0.1% of a week); read before it: notes/r16-startup-trim.md 1.9k, notes/learn/kit-finder/qs.py 0.4k, notes/learn/kit-finder/replay_page.py 0.4k
- 2026-11-29 71436874: step-1 context 58k; first real work at step 15 (0.36% of a week); read before it: .claude/projects/-home-user-Animation-/71436874-f429-5f42-a0ed-03a1698b8266/tool-results/byv6jvu94.txt 13.4k, guides/job-packs.md 3.3k, source/sentences.py 2.7k, source/ruleproofs.py 1.5k, source/handover.py 1.4k, source/checkaudit.py 0.8k

## Repeated notes (what would have caught them)
- the code lookup reaches 100% of the project | a reach check measured against every file, not the film's imports (kittest finder_reaches_whole_project)
