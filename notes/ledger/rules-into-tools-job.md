# Ledger: rules-into-tools-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 2.97%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 73b49d87 | est | opus | auto |  | 2.97 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-24 73b49d87 (auto): 61 steps, history 419k at the end; Claude's words (thinking and writing) 29.1%, messages and reminders 28.4%, tool search 27.1%, renders 4.8%, pictures 4.6%, start-up reading 2.4%, whole-file .py read 1%, reading notes 0.9%, small shell commands (listing, moving, copying) 0.7%, reading chat records 0.6%, app tools (chats, files sent) 0.5%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-24 73b49d87 (auto): new writes 46.8%, Claude's words 26.6%, carried history 23.5%, start-up floor 3%. Biggest origins: Claude's words 36.6%, messages and reminders 35.6%, result: tool search 16.4%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 24% of the film (0.71% of a week over 1 chats: start 0.71, re-learning 0.00; 0.71% a chat; step-1 context re-read is 5% of a chat on average). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-24 73b49d87: step-1 context 45k; first real work at step 20 (0.71% of a week); read before it: source/film_plan.py 17k, source/places.py 7.4k, source/playing.py 3.6k, source/blocks_people.py 3.8k, source/sizes.py 3.1k, notes/checks-one-by-one-job.md 1.9k
