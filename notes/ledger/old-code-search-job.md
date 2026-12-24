# Ledger: old-code-search-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 2.83%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 2ae2e0e0 | est | opus | auto |  | 2.83 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-24 2ae2e0e0 (auto): 105 steps, history 390k at the end; Claude's words (thinking and writing) 38.8%, tool search 28.7%, page.py 13.6%, start-up reading 8.7%, whole-file .py read 4.1%, messages and reminders 1.7%, pictures 1.2%, reading chat records 0.9%, reading kit code 0.8%, small shell commands (listing, moving, copying) 0.7%, running checks and tools 0.4%, app tools (chats, files sent) 0.3%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-24 2ae2e0e0 (auto): carried history 38.7%, new writes 26.7%, Claude's words 25.2%, start-up floor 9.5%. Biggest origins: Claude's words 42.4%, result: tool search 30.2%, start-up floor 9.5%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 8% of the film (0.23% of a week over 1 chats: start 0.23, re-learning 0.00; 0.23% a chat; step-1 context re-read is 8% of a chat on average).
- 2026-12-24 2ae2e0e0: step-1 context 45k; first real work at step 11 (0.23% of a week); read before it: source/page.py 10.9k, source/stepcost.py 4.7k, notes/archive/audit-22-dec.md 2.3k, guides/project-map.md 1.5k, notes/next-jobs.md 1k, notes/logs/disgraced-show.log 0.8k
