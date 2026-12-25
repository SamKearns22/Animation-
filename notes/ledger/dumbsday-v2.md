# Ledger: dumbsday-v2

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 7.64%; 4 chats, 0 rounds, 2 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-23 | ab97d88b | est | opus | auto |  | 5.19 |  | 1 | 0 |
| 2026-12-23 | a7b889f1 | est | sonnet | auto |  | 0.48 |  | 1 | 0 |
| 2026-12-23 | 6df8019e | est | sonnet | auto |  | 0.17 |  | 0 | 0 |
| 2026-12-25 | 2b4207ab | est | opus | auto |  | 1.8 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-23 ab97d88b (auto): 159 steps, history 193k at the end; Claude's words (thinking and writing) 29.9%, tool search 19.7%, start-up reading 16.1%, film-file search 8.9%, renders 6.3%, memory lapses (re-paying for the whole chat after a gap) 6.2%, messages and reminders 6%, pictures 4.5%, whole-file .py read 0.9%, app tools (chats, files sent) 0.6%, running checks and tools 0.5%, reading kit code 0.2%, page.py 0.1%, small shell commands (listing, moving, copying) 0.1%, reading chat records 0.1%
- 2026-12-23 a7b889f1 (auto): 47 steps, history 153k at the end; memory lapses (re-paying for the whole chat after a gap) 26.9%, start-up reading 21.8%, Claude's words (thinking and writing) 18.5%, tool search 9.1%, messages and reminders 8.6%, pictures 5.2%, app tools (chats, files sent) 3.2%, reading kit code 2.6%, routine 2%, film-file search 0.7%, small shell commands (listing, moving, copying) 0.6%, renders 0.3%, tool lookups 0.2%, git and saving 0.2%
- 2026-12-23 6df8019e (auto): 23 steps, history 111k at the end; start-up reading 37.3%, Claude's words (thinking and writing) 20.1%, tool search 11.4%, pictures 7.5%, messages and reminders 6.9%, film-file search 4.8%, routine 3.9%, page.py 3.8%, app tools (chats, files sent) 1.7%, renders 1.5%, reading kit code 0.8%, tool lookups 0.2%
- 2026-12-25 2b4207ab (auto): 67 steps, history 250k at the end; memory lapses (re-paying for the whole chat after a gap) 27.3%, Claude's words (thinking and writing) 25.6%, tool search 10.6%, start-up reading 9.3%, film-file search 8.2%, pictures 7.6%, messages and reminders 3.6%, renders 2%, app tools (chats, files sent) 1.5%, whole-file .py read 1.3%, routine 1.3%, small shell commands (listing, moving, copying) 1%, reading chat records 0.5%, tool lookups 0.2%, reading kit code 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-23 ab97d88b (auto): new writes 36.2%, Claude's words 22.7%, carried history 22%, start-up floor 19.2%. Biggest origins: Claude's words 35.5%, start-up floor 19.2%, result: tool search 16.3%. Leftover 0%
- 2026-12-23 a7b889f1 (auto): new writes 50.4%, start-up floor 24%, Claude's words 14.7%, carried history 10.9%. Biggest origins: cache re-write 29.6%, start-up floor 24%, Claude's words 20.3%. Leftover 0%
- 2026-12-23 6df8019e (auto): start-up floor 40.8%, new writes 32.6%, Claude's words 16.6%, carried history 10.1%. Biggest origins: start-up floor 40.8%, Claude's words 22%, result: tool search 9.1%. Leftover 0%
- 2026-12-25 2b4207ab (auto): new writes 50.4%, carried history 28.3%, Claude's words 12.9%, start-up floor 8.3%. Biggest origins: cache re-write 24.3%, Claude's words 22.8%, result: tool search 13.2%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 11% of the film (0.83% of a week over 4 chats: start 0.81, re-learning 0.02; 0.21% a chat; step-1 context re-read is 13% of a chat on average).
- 2026-12-23 ab97d88b: step-1 context 60k; first real work at step 15 (0.59% of a week); read before it: source/dumbsday_v2.py 13.6k, source/views_d.py 11.9k, source/faces.py 5.9k, source/facepick.py 5.4k, source/turnhead.py 3.8k, notes/dumbsday-v2.md 3.1k
- 2026-12-23 a7b889f1: step-1 context 61k; first real work at step 2 (0.05% of a week); read before it: notes/dumbsday-v2.md 4.2k
- 2026-12-23 6df8019e: step-1 context 60k; first real work at step 8 (0.08% of a week); read before it: notes/dumbsday-v2.md 4k, story/dumbsday-v2-people.txt 2.2k, source/page.py 0.7k, source/inshot.py 0.7k, source/dumbsday_v2.py 0.6k, source/dumbsday_v2_plan.py 0.6k
- 2026-12-25 2b4207ab: step-1 context 35k; first real work at step 3 (0.09% of a week); read before it: notes/dumbsday-flat-plan.md 1k, source/dumbsday_v2_flat.py 1k, source/blocks_beard.py 1k
