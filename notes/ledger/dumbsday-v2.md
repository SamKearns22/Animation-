# Ledger: dumbsday-v2

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 3.51%; 1 chats, 0 rounds, 1 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-23 | ab97d88b | est | opus | auto |  | 3.51 |  | 1 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-23 ab97d88b (auto): 101 steps, history 334k at the end; Claude's words (thinking and writing) 32.2%, tool search 22.1%, start-up reading 13.1%, film-file search 11.5%, renders 7.7%, messages and reminders 6%, pictures 5.1%, whole-file .py read 1.2%, running checks and tools 0.6%, app tools (chats, files sent) 0.2%, page.py 0.1%, small shell commands (listing, moving, copying) 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-23 ab97d88b (auto): new writes 35.2%, Claude's words 26.3%, carried history 22.3%, start-up floor 16.2%. Biggest origins: Claude's words 39.7%, result: tool search 19.5%, start-up floor 16.2%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 17% of the film (0.59% of a week over 1 chats: start 0.59, re-learning 0.00; 0.59% a chat; step-1 context re-read is 8% of a chat on average). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-23 ab97d88b: step-1 context 60k; first real work at step 15 (0.59% of a week); read before it: source/dumbsday_v2.py 13.6k, source/views_d.py 11.9k, source/faces.py 5.9k, source/facepick.py 5.4k, source/turnhead.py 3.8k, notes/dumbsday-v2.md 3.1k
