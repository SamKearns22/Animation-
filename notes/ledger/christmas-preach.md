# Ledger: christmas-preach

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 2.07%; 2 chats, 0 rounds, 2 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-25 | 4d02f2ee | est | opus | auto |  | 0.46 |  | 2 | 0 |
| 2026-12-25 | f0530f41 | est | opus | auto |  | 1.61 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-25 4d02f2ee (auto): 14 steps, history 123k at the end; Claude's words (thinking and writing) 29.7%, tool search 29.3%, start-up reading 19.9%, app tools (chats, files sent) 7.8%, messages and reminders 4.3%, renders 3.7%, page.py 2.7%, helper results 1.3%, tool lookups 0.9%, reading guides 0.4%
- 2026-12-25 f0530f41 (auto): 44 steps, history 278k at the end; Claude's words (thinking and writing) 40.9%, tool search 20.5%, renders 20%, start-up reading 7.1%, pictures 6.7%, whole-file .py read 0.9%, small shell commands (listing, moving, copying) 0.8%, page.py 0.6%, messages and reminders 0.6%, reading chat records 0.5%, running checks and tools 0.5%, app tools (chats, files sent) 0.4%, reading kit code 0.1%, tool lookups 0.1%, git and saving 0.1%, reading notes 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-25 4d02f2ee (auto): new writes 45.8%, Claude's words 24.3%, start-up floor 23.1%, carried history 6.8%. Biggest origins: Claude's words 34.5%, result: tool search 26.1%, start-up floor 23.1%. Leftover 0%
- 2026-12-25 f0530f41 (auto): Claude's words 34.9%, new writes 32.9%, carried history 22.2%, start-up floor 10%. Biggest origins: Claude's words 57.7%, result: tool search 17.7%, result: pictures 10.4%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 29% of the film (0.60% of a week over 2 chats: start 0.59, re-learning 0.01; 0.30% a chat; step-1 context re-read is 5% of a chat on average).
- 2026-12-25 4d02f2ee: step-1 context 33k; first real work at step None (None% of a week); read before it: guides/kit-catalogue.md 6.1k, guides/job-packs.md 4k, notes/next-jobs.md 2.6k, notes/christmas-preach.md 1.9k, notes/_template.md 1.6k, guides/satire.md 1k
- 2026-12-25 f0530f41: step-1 context 35k; first real work at step 11 (0.59% of a week); read before it: source/blocks_acts.py 7.6k, source/film_plan.py 5.1k, notes/arceus-practice-job.md 3.8k, source/blocks_flat.py 3.6k, guides/satire.md 1.8k, /home/user/Animation-/references/christmas-preach/sam-4-arceus-design.jpg 1.6k
