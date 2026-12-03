# Ledger: next-chat-prompt

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 1.71%; 2 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-29 | b01e91ee | est | opus | auto |  | 0.14 |  | 0 | 0 |
| 2026-12-03 | 9e3c9fac | est | opus | auto |  | 1.57 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-11-29 b01e91ee (auto): 5 steps, history 56k at the end; start-up reading 85.8%, Claude's words (thinking and writing) 5.6%, tool search 5.1%, app tools (chats, files sent) 2.3%, messages and reminders 1.3%
- 2026-12-03 9e3c9fac (auto): 110 steps, history 224k at the end; Claude's words (thinking and writing) 33.1%, tool search 26.3%, start-up reading 20.2%, pictures 10.2%, renders 5.5%, app tools (chats, files sent) 0.9%, small shell commands (listing, moving, copying) 0.9%, running checks and tools 0.9%, page.py 0.7%, messages and reminders 0.5%, whole-file .py read 0.3%, reading chat records 0.2%, reading notes 0.2%, tool lookups 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-11-29 b01e91ee (auto): start-up floor 87.4%, new writes 7.8%, Claude's words 4.6%, carried history 0.2%. Biggest origins: start-up floor 87.4%, Claude's words 5.7%, result: tool search 5%. Leftover 0%
- 2026-12-03 9e3c9fac (auto): carried history 31.5%, new writes 23.5%, start-up floor 23%, Claude's words 22.1%. Biggest origins: Claude's words 37.6%, result: tool search 24.6%, start-up floor 23%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 26% of the film (0.44% of a week over 2 chats: start 0.43, re-learning 0.01; 0.22% a chat; step-1 context re-read is 13% of a chat on average).
- 2026-11-29 b01e91ee: step-1 context 51k; first real work at step None (None% of a week); read before it: notes/next-chat-prompt.md 0.1k
- 2026-12-03 9e3c9fac: step-1 context 55k; first real work at step 34 (0.43% of a week); read before it: source/facehouse_c.py 2.5k, source/people_famous.py 1.9k, /tmp/huang/strip.jpg 1.6k, /tmp/huang/strip2.jpg 1.6k, /tmp/huang/raw/forbes.jpg 1.6k, /home/user/Animation-/references/faces/huang/pick/huang-sheet.jpg 1.6k
