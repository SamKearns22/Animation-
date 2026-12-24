# Ledger: old-code-search-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 3.28%; 2 chats, 0 rounds, 1 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 2ae2e0e0 | est | opus | auto |  | 2.83 |  | 0 | 0 |
| 2026-12-24 | b6c12289 | est | opus | auto |  | 0.45 |  | 1 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-24 2ae2e0e0 (auto): 105 steps, history 390k at the end; Claude's words (thinking and writing) 38.8%, tool search 28.7%, page.py 13.6%, start-up reading 8.7%, whole-file .py read 4.1%, messages and reminders 1.7%, pictures 1.2%, reading chat records 0.9%, reading kit code 0.8%, small shell commands (listing, moving, copying) 0.7%, running checks and tools 0.4%, app tools (chats, files sent) 0.3%
- 2026-12-24 b6c12289 (auto): 19 steps, history 116k at the end; start-up reading 32.3%, tool search 30.1%, Claude's words (thinking and writing) 28.1%, renders 2.7%, app tools (chats, files sent) 1.9%, whole-file .py read 1.7%, page.py 1.7%, messages and reminders 0.9%, reading chat records 0.6%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-24 2ae2e0e0 (auto): carried history 38.7%, new writes 26.7%, Claude's words 25.2%, start-up floor 9.5%. Biggest origins: Claude's words 42.4%, result: tool search 30.2%, start-up floor 9.5%. Leftover 0%
- 2026-12-24 b6c12289 (auto): start-up floor 39.2%, new writes 28.3%, Claude's words 24.9%, carried history 7.6%. Biggest origins: start-up floor 39.2%, Claude's words 34.2%, result: tool search 21.2%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 15% of the film (0.49% of a week over 2 chats: start 0.49, re-learning 0.00; 0.25% a chat; step-1 context re-read is 10% of a chat on average).
- 2026-12-24 2ae2e0e0: step-1 context 45k; first real work at step 11 (0.23% of a week); read before it: source/page.py 10.9k, source/stepcost.py 4.7k, notes/archive/audit-22-dec.md 2.3k, guides/project-map.md 1.5k, notes/next-jobs.md 1k, notes/logs/disgraced-show.log 0.8k
- 2026-12-24 b6c12289: step-1 context 57k; first real work at step 6 (0.26% of a week); read before it: notes/old-code-search-job.md 2.1k, source/catalogue.py 1.8k, notes/next-jobs.md 1.1k, guides/kit-catalogue.md 1k, store/guides/kit-catalogue-stored.md 0.8k, source/projectmap.py 0.7k
