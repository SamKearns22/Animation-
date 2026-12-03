# Ledger: huang

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 2.93%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-03 | 9e3c9fac | est | opus | auto |  | 2.93 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-03 9e3c9fac (auto): 163 steps, history 254k at the end; Claude's words (thinking and writing) 29.9%, tool search 20.6%, memory lapses (re-paying for the whole chat after a gap) 17.4%, start-up reading 16.2%, pictures 7.9%, renders 3.1%, messages and reminders 1%, small shell commands (listing, moving, copying) 0.9%, app tools (chats, files sent) 0.7%, running checks and tools 0.5%, reading notes 0.5%, film-file search 0.4%, page.py 0.4%, whole-file .py read 0.2%, tool lookups 0.1%, reading chat records 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-03 9e3c9fac (auto): new writes 33.3%, carried history 32.7%, start-up floor 17.2%, Claude's words 16.8%. Biggest origins: Claude's words 31.7%, result: tool search 19.7%, cache re-write 18.5%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 15% of the film (0.43% of a week over 1 chats: start 0.43, re-learning 0.00; 0.43% a chat; step-1 context re-read is 15% of a chat on average).
- 2026-12-03 9e3c9fac: step-1 context 55k; first real work at step 34 (0.43% of a week); read before it: source/facehouse_c.py 2.5k, source/people_famous.py 1.9k, /tmp/huang/strip.jpg 1.6k, /tmp/huang/strip2.jpg 1.6k, /tmp/huang/raw/forbes.jpg 1.6k, source/facehouse.py 1.7k
