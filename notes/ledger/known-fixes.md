# Ledger: known-fixes

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 4.1%; 2 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-18 | a94d388e | est | opus | auto |  | 1.79 |  | 0 | 0 |
| 2026-12-18 | 861682c9 | est | opus | auto |  | 2.31 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-18 a94d388e (auto): 106 steps, history 235k at the end; Claude's words (thinking and writing) 30.7%, start-up reading 19.5%, tool search 15.3%, small shell commands (listing, moving, copying) 8%, pictures 7.9%, messages and reminders 5.1%, edit results 4.6%, app tools (chats, files sent) 4.5%, whole-file .py read 2.3%, helper results 0.7%, reading notes 0.7%, page.py 0.5%, reading kit code 0.2%
- 2026-12-18 861682c9 (auto): 132 steps, history 267k at the end; Claude's words (thinking and writing) 37.3%, tool search 14.5%, start-up reading 9.8%, pictures 9.3%, edit results 4.4%, whole-file .py read 4.3%, small shell commands (listing, moving, copying) 4.3%, messages and reminders 3.6%, app tools (chats, files sent) 3.2%, renders 3%, running checks and tools 2.6%, reading kit code 2.1%, reading notes 1.1%, helper results 0.3%, page.py 0.1%, tool lookups 0.1%, reading chat records 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-18 a94d388e (auto): carried history 29.3%, start-up floor 24.4%, Claude's words 24.2%, new writes 22.1%. Biggest origins: Claude's words 38.3%, start-up floor 24.4%, result: other 10.7%. Leftover 0%
- 2026-12-18 861682c9 (auto): carried history 32.5%, Claude's words 31.8%, new writes 21.5%, start-up floor 14.1%. Biggest origins: Claude's words 53.4%, start-up floor 14.1%, result: pictures 12.6%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 23% of the film (0.93% of a week over 2 chats: start 0.91, re-learning 0.02; 0.46% a chat; step-1 context re-read is 15% of a chat on average).
- 2026-12-18 a94d388e: step-1 context 58k; first real work at step None (None% of a week); read before it: notes/ledger/sam/q8xv6mey.md 1.4k, guides/job-packs.md 1.4k, guides/reference-pack.md 1.4k, /tmp/hoc/img/p1.jpg 1.6k, /tmp/claude-limits/sheet.jpg 1.6k, /tmp/hoc/sheets/s01.jpg 1.7k
- 2026-12-18 861682c9: step-1 context 44k; first real work at step 64 (0.91% of a week); read before it: notes/commons/construction-plan.md 3.3k, source/sets.py 4k, notes/commons/camera-angles.jpg 1.6k, source/prepper_set.py 1.9k, /tmp/claude-0/s/606228183539/scratchpad/compare2.jpg 1.8k, /tmp/claude-0/s/606228183539/scratchpad/portraits_sheet.jpg 1.6k
