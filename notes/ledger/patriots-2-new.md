# Ledger: patriots-2-new

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 16.52%; 6 chats, 0 rounds, 2 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 64982a49 | est | opus | auto |  | 2.39 |  | 1 | 0 |
| 2026-12-25 | 8eadc7e1 | est | opus | auto |  | 2.65 |  | 0 | 0 |
| 2026-12-25 | f0f0e8f6 | est | opus | auto |  | 3.59 |  | 0 | 0 |
| 2026-12-25 | 81f721f1 | est | opus | auto |  | 3.52 |  | 0 | 0 |
| 2026-12-25 | 8e1ed9af | est | opus | auto |  | 2.2 |  | 0 | 0 |
| 2026-12-25 | 12908149 | est | opus | auto |  | 2.17 |  | 1 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-24 64982a49 (auto): 49 steps, history 345k at the end; memory lapses (re-paying for the whole chat after a gap) 30.7%, Claude's words (thinking and writing) 24.2%, tool search 16.6%, start-up reading 9.2%, film-file search 4.2%, renders 3.9%, app tools (chats, files sent) 3.4%, pictures 1.9%, running checks and tools 1.6%, reading guides 1.4%, reading chat records 1%, small shell commands (listing, moving, copying) 0.8%, messages and reminders 0.7%, page.py 0.3%, whole-file .py read 0.1%
- 2026-12-25 8eadc7e1 (auto): 72 steps, history 187k at the end; Claude's words (thinking and writing) 35.9%, tool search 18.3%, start-up reading 13%, pictures 10.1%, film-file search 9.3%, renders 8.8%, app tools (chats, files sent) 1.8%, reading chat records 1.3%, messages and reminders 0.9%, small shell commands (listing, moving, copying) 0.4%, reading kit code 0.1%
- 2026-12-25 f0f0e8f6 (auto): 150 steps, history 231k at the end; Claude's words (thinking and writing) 36.3%, tool search 19%, start-up reading 15%, film-file search 10.9%, pictures 6.3%, renders 6.2%, messages and reminders 2.5%, running checks and tools 0.9%, page.py 0.6%, routine 0.6%, app tools (chats, files sent) 0.6%, reading chat records 0.3%, reading notes 0.3%, small shell commands (listing, moving, copying) 0.3%, reading kit code 0.1%, helper results 0.1%
- 2026-12-25 81f721f1 (auto): 150 steps, history 193k at the end; Claude's words (thinking and writing) 34.3%, tool search 20.4%, start-up reading 17.6%, film-file search 8.2%, pictures 7.1%, messages and reminders 4.7%, renders 3%, reading notes 1.8%, reading chat records 0.6%, reading kit code 0.6%, small shell commands (listing, moving, copying) 0.5%, whole-file .py read 0.4%, app tools (chats, files sent) 0.4%, routine 0.1%, edit results 0.1%, tool lookups 0.1%, helper results 0.1%
- 2026-12-25 8e1ed9af (auto): 106 steps, history 300k at the end; Claude's words (thinking and writing) 33.4%, start-up reading 20.4%, tool search 14%, pictures 10.4%, messages and reminders 7.2%, film-file search 5.6%, renders 5.5%, app tools (chats, files sent) 1.1%, routine 0.8%, reading chat records 0.6%, helper results 0.3%, reading kit code 0.2%, small shell commands (listing, moving, copying) 0.2%, page.py 0.1%, tool lookups 0.1%
- 2026-12-25 12908149 (auto): 87 steps, history 294k at the end; memory lapses (re-paying for the whole chat after a gap) 26.7%, Claude's words (thinking and writing) 24.3%, start-up reading 14.9%, tool search 10%, pictures 8%, messages and reminders 5.7%, film-file search 5.1%, app tools (chats, files sent) 1.6%, routine 1%, page.py 0.7%, renders 0.7%, small shell commands (listing, moving, copying) 0.6%, reading chat records 0.4%, whole-file .py read 0.2%, reading kit code 0.2%, running checks and tools 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-24 64982a49 (auto): new writes 58.1%, carried history 17.6%, Claude's words 15.1%, start-up floor 9.2%. Biggest origins: cache re-write 30.7%, Claude's words 24.2%, result: tool search 20.6%. Leftover 0%
- 2026-12-25 8eadc7e1 (auto): new writes 36.2%, Claude's words 28.7%, carried history 19.4%, start-up floor 15.7%. Biggest origins: Claude's words 43.2%, result: tool search 22%, start-up floor 15.7%. Leftover 0%
- 2026-12-25 f0f0e8f6 (auto): new writes 31.4%, carried history 30.3%, Claude's words 22.4%, start-up floor 15.9%. Biggest origins: Claude's words 38.5%, result: tool search 23.1%, start-up floor 15.9%. Leftover 0%
- 2026-12-25 81f721f1 (auto): carried history 35.6%, new writes 29.6%, Claude's words 18.1%, start-up floor 16.7%. Biggest origins: Claude's words 32.5%, result: tool search 23.2%, start-up floor 16.7%. Leftover 0%
- 2026-12-25 8e1ed9af (auto): carried history 39.7%, new writes 27.3%, start-up floor 17.8%, Claude's words 15.2%. Biggest origins: Claude's words 29.1%, start-up floor 17.8%, result: pictures 17.1%. Leftover 0%
- 2026-12-25 12908149 (auto): new writes 49.6%, carried history 23.8%, start-up floor 13.9%, Claude's words 12.8%. Biggest origins: cache re-write 25%, Claude's words 22.7%, start-up floor 13.9%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 17% of the film (2.73% of a week over 6 chats: start 2.32, re-learning 0.41; 0.45% a chat; step-1 context re-read is 10% of a chat on average).
- 2026-12-24 64982a49: step-1 context 46k; first real work at step 24 (0.81% of a week); read before it: guides/kit-catalogue.md 4.9k, guides/film-quality-rules.md 3.3k, guides/satire.md 3.2k, guides/job-packs.md 2.3k, notes/ledger/patriots2.md 1.8k, notes/dumbsday-v2.md 1.8k
- 2026-12-25 8eadc7e1: step-1 context 49k; first real work at step 13 (0.66% of a week); read before it: source/places_furniture.py 9.9k, source/film_plan.py 8.4k, source/places.py 4.3k, source/blocks_acts.py 3.8k, notes/patriots-2-new.md 3.2k, story/ready-places.txt 2.9k
- 2026-12-25 f0f0e8f6: step-1 context 50k; first real work at step 13 (0.5% of a week); read before it: source/film_plan.py 20.9k, source/blocks_flat.py 6.3k, source/blocks_poses.py 4.3k, story/patriots-2-new-places.txt 3.5k, notes/patriots-2-new.md 3.3k, source/blocks_acts.py 2.8k
- 2026-12-25 81f721f1: step-1 context 50k; first real work at step 5 (0.16% of a week); read before it: notes/patriots-2-new.md 7.5k, story/patriots-2-new-plan.txt 3.7k, source/film_plan.py 1.8k, story/patriots-2-new-places.txt 1.7k, notes/patriots-2-new-beats.md 1.1k, guides/fix-pack.md 0.8k
- 2026-12-25 8e1ed9af: step-1 context 50k; first real work at step 2 (0.08% of a week); read before it: notes/patriots-2-new.md 2k, guides/fix-pack.md 1k
- 2026-12-25 12908149: step-1 context 50k; first real work at step 3 (0.11% of a week); read before it: guides/fix-pack.md 2.5k, story/patriots-2-new-plan.txt 0.8k, source/patriots_2_new.py 0.8k
