# Ledger: body-kit

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 3.2%; 2 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-23 | 783d7c50 | app | opus | process |  | 1.55 | 5.66 | 0 | 0 |
| 2026-12-23 | 92d5a1f2 | est | opus | auto |  | 1.65 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-23 783d7c50 (process): 57 steps, history 395k at the end; Claude's words (thinking and writing) 36.8%, tool search 21.4%, renders 15.7%, pictures 8%, start-up reading 6.9%, messages and reminders 4.6%, whole-file .py read 3.7%, small shell commands (listing, moving, copying) 1.1%, reading kit code 0.9%, reading chat records 0.5%, app tools (chats, files sent) 0.3%, page.py 0.2%
- 2026-12-23 92d5a1f2 (auto): 56 steps, history 325k at the end; Claude's words (thinking and writing) 35.6%, tool search 21.4%, pictures 14.5%, start-up reading 8.6%, renders 8.2%, messages and reminders 7.9%, reading notes 1.2%, whole-file .py read 1%, running checks and tools 0.8%, tool lookups 0.3%, app tools (chats, files sent) 0.3%, reading chat records 0.2%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-23 783d7c50 (process): Claude's words 34.1%, new writes 32.4%, carried history 23.9%, start-up floor 9.6%. Biggest origins: Claude's words 51.2%, result: tool search 21.3%, start-up floor 9.6%. Leftover 0%
- 2026-12-23 92d5a1f2 (auto): new writes 37%, carried history 27.6%, Claude's words 25.8%, start-up floor 9.6%. Biggest origins: Claude's words 39.8%, result: tool search 23.5%, result: pictures 15.6%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 38% of the film (1.21% of a week over 2 chats: start 1.13, re-learning 0.08; 0.61% a chat; step-1 context re-read is 6% of a chat on average); checked against the app on 1 chats: measured 2.36% vs app 1.55% (+52%). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-23 783d7c50: step-1 context 46k; first real work at step 17 (0.75% of a week); read before it: source/blocks_body.py 16.3k, source/blocks_face.py 15.8k, /tmp/patbare.png 3.2k, source/patriots5_cast.py 2.7k, notes/body-kit.md 2.4k, notes/blocks-body.md 2.4k
- 2026-12-23 92d5a1f2: step-1 context 45k; first real work at step 11 (0.38% of a week); read before it: source/blocks_face.py 8.1k, source/blocks_body.py 7.6k, source/blocks_wear.py 5.5k, notes/body-kit.md 3k, /tmp/bk/b.jpg 1.7k, notes/learn/body-kit/seven-so-far.jpg 1.6k
