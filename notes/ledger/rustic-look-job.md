# Ledger: rustic-look-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 6.96%; 2 chats, 0 rounds, 2 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-26 | afa0412e | est | opus | auto |  | 2.74 |  | 1 | 0 |
| 2026-12-26 | f3682666 | est | opus | auto |  | 4.22 |  | 1 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-26 afa0412e (auto): 66 steps, history 293k at the end; memory lapses (re-paying for the whole chat after a gap) 36.6%, Claude's words (thinking and writing) 26.4%, tool search 14.7%, start-up reading 6.7%, pictures 5.7%, renders 5%, messages and reminders 1.4%, reading notes 1.3%, reading chat records 0.7%, app tools (chats, files sent) 0.5%, whole-file .py read 0.4%, page.py 0.4%, routine 0.1%, small shell commands (listing, moving, copying) 0.1%, tool lookups 0.1%
- 2026-12-26 f3682666 (auto): 111 steps, history 451k at the end; Claude's words (thinking and writing) 30.6%, memory lapses (re-paying for the whole chat after a gap) 23.3%, tool search 19.9%, pictures 7.8%, start-up reading 7.7%, renders 4.6%, messages and reminders 3.7%, whole-file .py read 0.6%, reading chat records 0.5%, app tools (chats, files sent) 0.5%, small shell commands (listing, moving, copying) 0.3%, reading kit code 0.3%, routine 0.1%, running checks and tools 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-26 afa0412e (auto): new writes 58.3%, carried history 18.8%, Claude's words 16%, start-up floor 6.9%. Biggest origins: cache re-write 37.6%, Claude's words 27.2%, result: tool search 13.1%. Leftover 0%
- 2026-12-26 f3682666 (auto): new writes 42.3%, carried history 37.9%, Claude's words 13.1%, start-up floor 6.8%. Biggest origins: Claude's words 27.1%, result: tool search 25.4%, cache re-write 20.7%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 51% of the film (3.52% of a week over 2 chats: start 3.22, re-learning 0.30; 1.76% a chat; step-1 context re-read is 5% of a chat on average). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-26 afa0412e: step-1 context 33k; first real work at step 62 (2.65% of a week); read before it: source/blocks_face.py 7.7k, source/house_look.py 3.2k, source/blocks_flat.py 3.4k, notes/next-jobs.md 3.5k, /tmp/rustic/rustic-look-combined.jpg 3.2k, guides/satire.md 2.1k
- 2026-12-26 f3682666: step-1 context 35k; first real work at step 13 (0.57% of a week); read before it: source/film_plan.py 9.1k, source/blocks_face.py 6.5k, source/blocks_flat.py 5.7k, notes/learn/look3d/rustic_move.py 5.3k, source/blocks_side.py 4.6k, source/house_look.py 4.3k
