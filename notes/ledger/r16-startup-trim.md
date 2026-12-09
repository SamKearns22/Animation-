# Ledger: r16-startup-trim

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 12.21%; 7 chats, 0 rounds, 1 notes, 1 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-29 | 37924a16 | est | opus | auto |  | 1.34 |  | 0 | 0 |
| 2026-11-29 | cb7be13a | est | sonnet | auto |  | 0.42 |  | 0 | 0 |
| 2026-11-29 | 726efac6 | est | opus | tool |  | 2.5 |  | 1 | 1 |
| 2026-11-29 | 40b02d9d | est | opus | auto |  | 0.67 |  | 0 | 0 |
| 2026-12-05 | f291f9eb | est | sonnet | auto |  | 5.67 |  | 0 | 0 |
| 2026-12-09 | 0a592773 | est | sonnet | auto |  | 0.13 |  | 0 | 0 |
| 2026-12-09 | 4yWB9Lfw | app | opus | process |  | 1.48 | 5.4 | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-11-29 37924a16 (auto): 69 steps, history 201k at the end; Claude's words (thinking and writing) 27.7%, start-up reading 24.3%, tool search 23.8%, memory lapses (re-paying for the whole chat after a gap) 15.8%, renders 3.4%, start-up and handover tools 1.8%, app tools (chats, files sent) 1.3%, messages and reminders 0.9%, reading notes 0.5%, small shell commands (listing, moving, copying) 0.3%, reading chat records 0.2%
- 2026-11-29 cb7be13a (auto): 29 steps, history 118k at the end; start-up reading 37.3%, memory lapses (re-paying for the whole chat after a gap) 27.2%, Claude's words (thinking and writing) 17%, tool search 12.4%, messages and reminders 5%, running checks and tools 0.5%, app tools (chats, files sent) 0.3%, reading chat records 0.3%
- 2026-11-29 726efac6 (tool): 116 steps, history 248k at the end; Claude's words (thinking and writing) 32.4%, memory lapses (re-paying for the whole chat after a gap) 17.7%, tool search 17.4%, start-up reading 12.8%, page.py 12%, messages and reminders 3.1%, reading chat records 2.1%, reading notes 1.7%, running checks and tools 0.5%, tool lookups 0.1%, app tools (chats, files sent) 0.1%, small shell commands (listing, moving, copying) 0.1%
- 2026-11-29 40b02d9d (auto): 57 steps, history 125k at the end; Claude's words (thinking and writing) 33.8%, start-up reading 23.9%, page.py 18.9%, tool search 16.3%, reading kit code 3.6%, small shell commands (listing, moving, copying) 1%, messages and reminders 0.9%, whole-file .py read 0.7%, app tools (chats, files sent) 0.4%, reading chat records 0.4%, reading notes 0.1%, tool lookups 0.1%
- 2026-12-05 f291f9eb (auto): 74 steps, history 121k at the end; Claude's words (thinking and writing) 33.2%, start-up reading 30.4%, tool search 16.8%, helper results 6.8%, messages and reminders 5.9%, renders 3.4%, running checks and tools 1.8%, app tools (chats, files sent) 1.7%
- 2026-12-09 0a592773 (auto): 10 steps, history 85k at the end; start-up reading 51.5%, Claude's words (thinking and writing) 19.8%, reading notes 9.6%, tool search 7.1%, app tools (chats, files sent) 6.9%, renders 4.1%, messages and reminders 0.9%
- 2026-12-09 4yWB9Lfw (process): 111 steps, history 181k at the end; Claude's words (thinking and writing) 34.7%, tool search 34%, start-up reading 13.5%, messages and reminders 6.6%, reading notes 4%, start-up and handover tools 1.2%, renders 1.1%, page.py 1%, edit results 1%, reading chat records 0.8%, whole-file .py read 0.7%, running checks and tools 0.7%, small shell commands (listing, moving, copying) 0.4%, reading files outside the project (scratch, logs) 0.3%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-11-29 37924a16 (auto): new writes 35.5%, start-up floor 28.6%, Claude's words 20.8%, carried history 15.1%. Biggest origins: Claude's words 32.6%, start-up floor 28.6%, cache re-write 18.6%. Leftover 0%
- 2026-11-29 cb7be13a (auto): start-up floor 41.2%, new writes 41%, Claude's words 14.3%, carried history 3.5%. Biggest origins: start-up floor 41.2%, cache re-write 30%, Claude's words 18.8%. Leftover 0%
- 2026-11-29 726efac6 (tool): new writes 37.8%, carried history 24.1%, Claude's words 22.8%, start-up floor 15.3%. Biggest origins: Claude's words 38.7%, cache re-write 21.2%, start-up floor 15.3%. Leftover 0%
- 2026-11-29 40b02d9d (auto): start-up floor 32.1%, Claude's words 30.1%, new writes 22%, carried history 15.8%. Biggest origins: Claude's words 45.4%, start-up floor 32.1%, result: tool search 10.2%. Leftover 0%
- 2026-12-05 f291f9eb (auto): start-up floor 38.2%, Claude's words 28.1%, carried history 16.9%, new writes 16.8%. Biggest origins: Claude's words 41.8%, start-up floor 38.2%, result: tool search 11%. Leftover 0%
- 2026-12-09 0a592773 (auto): start-up floor 56.7%, new writes 23.3%, Claude's words 17.1%, carried history 2.8%. Biggest origins: start-up floor 56.7%, Claude's words 21.8%, result: other 14.9%. Leftover 0%
- 2026-12-09 4yWB9Lfw (process): carried history 31.5%, Claude's words 28%, new writes 21.9%, start-up floor 18.5%. Biggest origins: Claude's words 47.5%, result: tool search 21.1%, start-up floor 18.5%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 13% of the film (1.56% of a week over 7 chats: start 1.51, re-learning 0.05; 0.22% a chat; step-1 context re-read is 19% of a chat on average); checked against the app on 1 chats: measured 1.39% vs app 1.48% (-6%).
- 2026-11-29 37924a16: step-1 context 97k; first real work at step 12 (0.22% of a week); read before it: source/stepcost.py 5.1k, notes/r16-startup-trim.md 2.4k, source/kittests.py 0.8k, source/kittests_body.py 0.8k, source/dearest.py 0.7k, guides/job-packs.md 0.1k
- 2026-11-29 cb7be13a: step-1 context 95k; first real work at step 16 (0.22% of a week); read before it: notes/r16-startup-trim.md 1.9k, .claude/settings.json 1.1k
- 2026-11-29 726efac6: step-1 context 58k; first real work at step 30 (0.47% of a week); read before it: guides/kit-catalogue.md 1.3k, guides/job-packs.md 1k, notes/r16-startup-trim.md 1k, source/stepcost.py 1k, source/page.py 0.9k, notes/archive/patriots5-kit-found.md 0.6k
- 2026-11-29 40b02d9d: step-1 context 58k; first real work at step 6 (0.1% of a week); read before it: notes/r16-startup-trim.md 1.9k, notes/learn/kit-finder/qs.py 0.4k, notes/learn/kit-finder/replay_page.py 0.4k
- 2026-12-05 f291f9eb: step-1 context 53k; first real work at step None (None% of a week); read before it: notes/r16-startup-trim.md 4k, notes/next-jobs.md 1.8k, guides/film-quality-rules.md 0.9k
- 2026-12-09 0a592773: step-1 context 57k; first real work at step None (None% of a week); read before it: notes/next-jobs.md 9k, notes/ledger/sam/nhiztpsz.md 0.1k
- 2026-12-09 4yWB9Lfw: step-1 context 41k; first real work at step 43 (0.5% of a week); read before it: notes/r16-startup-trim.md 5.5k, source/stepcost.py 3.2k, notes/ledger/app-costs.tsv 2k, notes/next-jobs.md 0.4k, notes/ledger/kinds.tsv 0.4k, guides/job-packs.md 0.3k

## Repeated notes (what would have caught them)
- the code lookup reaches 100% of the project | a reach check measured against every file, not the film's imports (kittest finder_reaches_whole_project)
