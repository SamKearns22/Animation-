# Ledger: dumbsday-v2

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 4.64%; 2 chats, 0 rounds, 1 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-23 | ab97d88b | est | opus | auto |  | 4.56 |  | 1 | 0 |
| 2026-12-23 | a7b889f1 | est | sonnet | auto |  | 0.08 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-23 ab97d88b (auto): 145 steps, history 164k at the end; Claude's words (thinking and writing) 31.5%, tool search 21.9%, start-up reading 16.8%, film-file search 10%, renders 6.8%, messages and reminders 6.3%, pictures 4.7%, whole-file .py read 1%, running checks and tools 0.5%, app tools (chats, files sent) 0.3%, page.py 0.1%, small shell commands (listing, moving, copying) 0.1%, reading kit code 0.1%
- 2026-12-23 a7b889f1 (auto): 6 steps, history 81k at the end; start-up reading 61.8%, Claude's words (thinking and writing) 12.2%, tool search 9%, messages and reminders 4.8%, routine 3.7%, app tools (chats, files sent) 3.3%, pictures 3%, small shell commands (listing, moving, copying) 1.2%, tool lookups 1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-23 ab97d88b (auto): new writes 31.4%, Claude's words 24.2%, carried history 24.1%, start-up floor 20.3%. Biggest origins: Claude's words 38%, start-up floor 20.3%, result: tool search 18%. Leftover 0%
- 2026-12-23 a7b889f1 (auto): start-up floor 61.3%, new writes 27.5%, Claude's words 9.6%, carried history 1.6%. Biggest origins: start-up floor 61.3%, Claude's words 12.1%, result: tool search 11.4%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 14% of the film (0.65% of a week over 2 chats: start 0.64, re-learning 0.01; 0.32% a chat; step-1 context re-read is 10% of a chat on average).
- 2026-12-23 ab97d88b: step-1 context 60k; first real work at step 15 (0.59% of a week); read before it: source/dumbsday_v2.py 13.6k, source/views_d.py 11.9k, source/faces.py 5.9k, source/facepick.py 5.4k, source/turnhead.py 3.8k, notes/dumbsday-v2.md 3.1k
- 2026-12-23 a7b889f1: step-1 context 61k; first real work at step 2 (0.05% of a week); read before it: notes/dumbsday-v2.md 4.2k
