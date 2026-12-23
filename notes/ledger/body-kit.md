# Ledger: body-kit

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 3.67%; 2 chats, 0 rounds, 1 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-23 | 783d7c50 | app | opus | process |  | 1.55 | 5.66 | 0 | 0 |
| 2026-12-23 | 92d5a1f2 | est | opus | auto |  | 2.12 |  | 1 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-23 783d7c50 (process): 57 steps, history 395k at the end; Claude's words (thinking and writing) 36.8%, tool search 21.4%, renders 15.7%, pictures 8%, start-up reading 6.9%, messages and reminders 4.6%, whole-file .py read 3.7%, small shell commands (listing, moving, copying) 1.1%, reading kit code 0.9%, reading chat records 0.5%, app tools (chats, files sent) 0.3%, page.py 0.2%
- 2026-12-23 92d5a1f2 (auto): 76 steps, history 357k at the end; Claude's words (thinking and writing) 35.9%, tool search 20.6%, pictures 13.3%, messages and reminders 9.6%, start-up reading 9.1%, renders 7.6%, reading notes 1.1%, whole-file .py read 0.8%, app tools (chats, files sent) 0.7%, running checks and tools 0.6%, reading chat records 0.3%, tool lookups 0.3%, git and saving 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-23 783d7c50 (process): Claude's words 34.1%, new writes 32.4%, carried history 23.9%, start-up floor 9.6%. Biggest origins: Claude's words 51.2%, result: tool search 21.3%, start-up floor 9.6%. Leftover 0%
- 2026-12-23 92d5a1f2 (auto): carried history 35.1%, new writes 32.2%, Claude's words 23.1%, start-up floor 9.6%. Biggest origins: Claude's words 38%, result: tool search 23.3%, result: pictures 16.1%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 34% of the film (1.23% of a week over 2 chats: start 1.13, re-learning 0.10; 0.62% a chat; step-1 context re-read is 7% of a chat on average); checked against the app on 1 chats: measured 2.36% vs app 1.55% (+52%). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-23 783d7c50: step-1 context 46k; first real work at step 17 (0.75% of a week); read before it: source/blocks_body.py 16.3k, source/blocks_face.py 15.8k, /tmp/patbare.png 3.2k, source/patriots5_cast.py 2.7k, notes/body-kit.md 2.4k, notes/blocks-body.md 2.4k
- 2026-12-23 92d5a1f2: step-1 context 45k; first real work at step 11 (0.38% of a week); read before it: source/blocks_face.py 8.1k, source/blocks_body.py 7.6k, source/blocks_wear.py 5.5k, notes/body-kit.md 3k, /tmp/bk/b.jpg 1.7k, notes/learn/body-kit/seven-so-far.jpg 1.6k
