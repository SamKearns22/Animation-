# Ledger: instructions-cleanup

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 1.3%; 2 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-29 | 71436874 | est | opus | tool |  | 1.18 |  | 0 | 0 |
| 2026-11-29 | 025c5827 | est | sonnet | auto |  | 0.12 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-11-29 025c5827 (auto): 26 steps, history 75k at the end; start-up reading 48.5%, Claude's words (thinking and writing) 23.2%, tool search 21.4%, renders 4.1%, reading guides 0.8%, messages and reminders 0.7%, tool lookups 0.5%, git and saving 0.4%, app tools (chats, files sent) 0.4%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-11-29 025c5827 (auto): start-up floor 58%, Claude's words 20.9%, new writes 16.4%, carried history 4.7%. Biggest origins: start-up floor 58%, Claude's words 27.8%, result: tool search 11.8%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 4% of the film (0.05% of a week over 1 chats: start 0.05, re-learning 0.00; 0.05% a chat; step-1 context re-read is 35% of a chat on average).
- 2026-11-29 025c5827: step-1 context 58k; first real work at step 8 (0.05% of a week); read before it: guides/film-quality-rules.md 0.1k
