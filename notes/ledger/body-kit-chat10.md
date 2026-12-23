# Ledger: body-kit-chat10

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 5.66%; 2 chats, 0 rounds, 2 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-23 | 9c80f029 | est | opus | auto |  | 3.42 |  | 2 | 0 |
| 2026-12-23 | f6a4417d | est | opus | auto |  | 2.24 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-23 9c80f029 (auto): 139 steps, history 245k at the end; Claude's words (thinking and writing) 32%, tool search 23.7%, pictures 13.8%, start-up reading 11.1%, messages and reminders 9%, renders 4.6%, reading chat records 2.3%, small shell commands (listing, moving, copying) 0.7%, app tools (chats, files sent) 0.7%, running checks and tools 0.6%, whole-file .py read 0.4%, reading kit code 0.4%, page.py 0.3%, reading notes 0.2%, tool lookups 0.2%, start-up and handover tools 0.1%
- 2026-12-23 f6a4417d (auto): 64 steps, history 365k at the end; Claude's words (thinking and writing) 37.8%, tool search 21.2%, renders 17%, pictures 8.3%, start-up reading 6.5%, messages and reminders 3.8%, whole-file .py read 1.9%, reading notes 1.7%, running checks and tools 0.9%, page.py 0.3%, tool lookups 0.2%, small shell commands (listing, moving, copying) 0.1%, app tools (chats, files sent) 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-23 9c80f029 (auto): new writes 32.7%, Claude's words 27.1%, carried history 25.9%, start-up floor 14.3%. Biggest origins: Claude's words 41.4%, result: tool search 17.9%, start-up floor 14.3%. Leftover 0%
- 2026-12-23 f6a4417d (auto): new writes 31.1%, Claude's words 31%, carried history 29.5%, start-up floor 8.4%. Biggest origins: Claude's words 48.6%, result: tool search 24.6%, start-up floor 8.4%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 10% of the film (0.55% of a week over 2 chats: start 0.50, re-learning 0.05; 0.28% a chat; step-1 context re-read is 8% of a chat on average).
- 2026-12-23 9c80f029: step-1 context 44k; first real work at step 14 (0.37% of a week); read before it: notes/body-kit.md 2.6k, source/blocks_body.py 2.7k, source/handover.py 2.2k, source/blocks_shapes.py 2.2k, source/blocks_flat.py 1.7k, /home/user/Animation-/animations/body-kit-gestures.jpg 1.6k
- 2026-12-23 f6a4417d: step-1 context 45k; first real work at step 5 (0.13% of a week); read before it: notes/body-kit.md 7.9k, source/blocks_acts.py 5.1k, guides/job-packs.md 0.7k, guides/satire.md 0.7k, source/blocks_flat.py 0.7k, notes/body-kit-chat11.md 0.4k
