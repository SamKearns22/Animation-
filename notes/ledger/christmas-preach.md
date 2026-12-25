# Ledger: christmas-preach

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 2.52%; 2 chats, 0 rounds, 4 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-25 | 4d02f2ee | est | opus | auto |  | 0.91 |  | 4 | 0 |
| 2026-12-25 | f0530f41 | est | opus | auto |  | 1.61 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-25 4d02f2ee (auto): 32 steps, history 188k at the end; Claude's words (thinking and writing) 35.4%, tool search 26.3%, start-up reading 11.7%, renders 9.9%, app tools (chats, files sent) 5.7%, reading chat records 4.8%, messages and reminders 2.8%, page.py 1.6%, helper results 0.7%, tool lookups 0.5%, git and saving 0.3%, reading guides 0.2%, small shell commands (listing, moving, copying) 0.1%
- 2026-12-25 f0530f41 (auto): 44 steps, history 278k at the end; Claude's words (thinking and writing) 40.9%, tool search 20.5%, renders 20%, start-up reading 7.1%, pictures 6.7%, whole-file .py read 0.9%, small shell commands (listing, moving, copying) 0.8%, page.py 0.6%, messages and reminders 0.6%, reading chat records 0.5%, running checks and tools 0.5%, app tools (chats, files sent) 0.4%, reading kit code 0.1%, tool lookups 0.1%, git and saving 0.1%, reading notes 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-25 4d02f2ee (auto): new writes 38%, Claude's words 29.9%, carried history 17.1%, start-up floor 15.1%. Biggest origins: Claude's words 45.5%, result: tool search 24.4%, start-up floor 15.1%. Leftover 0%
- 2026-12-25 f0530f41 (auto): Claude's words 34.9%, new writes 32.9%, carried history 22.2%, start-up floor 10%. Biggest origins: Claude's words 57.7%, result: tool search 17.7%, result: pictures 10.4%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 47% of the film (1.19% of a week over 2 chats: start 1.15, re-learning 0.04; 0.59% a chat; step-1 context re-read is 6% of a chat on average). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-25 4d02f2ee: step-1 context 33k; first real work at step 18 (0.56% of a week); read before it: guides/kit-catalogue.md 6.1k, guides/job-packs.md 4k, notes/next-jobs.md 3.4k, notes/christmas-preach.md 1.9k, notes/_template.md 1.6k, guides/satire.md 1k
- 2026-12-25 f0530f41: step-1 context 35k; first real work at step 11 (0.59% of a week); read before it: source/blocks_acts.py 7.6k, source/film_plan.py 5.1k, notes/arceus-practice-job.md 3.8k, source/blocks_flat.py 3.6k, guides/satire.md 1.8k, /home/user/Animation-/references/christmas-preach/sam-4-arceus-design.jpg 1.6k
