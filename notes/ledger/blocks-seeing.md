# Ledger: blocks-seeing

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 2.98%; 2 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-23 | 0f94508b | est | opus | auto |  | 2.21 |  | 0 | 0 |
| 2026-12-23 | 75bfb14b | est | opus | auto |  | 0.77 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-23 0f94508b (auto): 62 steps, history 384k at the end; Claude's words (thinking and writing) 34.6%, tool search 25.8%, renders 15.2%, pictures 6.9%, start-up reading 5.2%, messages and reminders 4.8%, small shell commands (listing, moving, copying) 2.2%, reading kit code 2%, page.py 1.8%, whole-file .py read 0.6%, reading notes 0.4%, app tools (chats, files sent) 0.3%, reading chat records 0.1%
- 2026-12-23 75bfb14b (auto): 35 steps, history 177k at the end; Claude's words (thinking and writing) 32.6%, tool search 21.9%, pictures 13.6%, start-up reading 10.1%, renders 8.6%, messages and reminders 5.3%, small shell commands (listing, moving, copying) 2.3%, running checks and tools 1.7%, reading notes 1.4%, whole-file .py read 1.1%, start-up and handover tools 1.1%, reading kit code 0.3%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-23 0f94508b (auto): Claude's words 33.9%, new writes 33.6%, carried history 24.8%, start-up floor 7.7%. Biggest origins: Claude's words 50.9%, result: tool search 22.2%, start-up floor 7.7%. Leftover 0%
- 2026-12-23 75bfb14b (auto): new writes 37.5%, Claude's words 32.4%, carried history 15.7%, start-up floor 14.4%. Biggest origins: Claude's words 46.3%, result: pictures 16.6%, start-up floor 14.4%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 32% of the film (0.94% of a week over 2 chats: start 0.93, re-learning 0.01; 0.47% a chat; step-1 context re-read is 8% of a chat on average).
- 2026-12-23 0f94508b: step-1 context 45k; first real work at step 14 (0.44% of a week); read before it: source/acting.py 2.4k, source/coplifting.py 2.3k, source/people.py 2.1k, source/places.py 2.2k, source/world.py 1.9k, source/views.py 1.9k
- 2026-12-23 75bfb14b: step-1 context 45k; first real work at step 21 (0.49% of a week); read before it: source/blocks_look.py 8.5k, notes/blocks-seeing.md 2k, /tmp/film-2/1-film-1.jpg 1.7k, notes/blocks/blind/film-1-todays-small-sheet.jpg 1.6k, notes/blocks/blind/film-2-todays-small-sheet.jpg 1.6k, /tmp/film-1/1-film-1.jpg 1.6k
