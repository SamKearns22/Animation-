# Ledger: acting-learning

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 3.25%; 2 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-03 | 176210ab | est | opus | auto |  | 2.21 |  | 0 | 0 |
| 2026-12-03 | b5da54db | est | opus | process |  | 1.04 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-03 176210ab (auto): 144 steps, history 242k at the end; Claude's words (thinking and writing) 40.9%, tool search 23.9%, start-up reading 11.7%, renders 6.1%, reading notes 5.2%, small shell commands (listing, moving, copying) 4.4%, pictures 3.9%, reading kit code 1.1%, messages and reminders 1%, whole-file .py read 0.8%, app tools (chats, files sent) 0.4%, page.py 0.3%, reading chat records 0.2%, git and saving 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-03 176210ab (auto): carried history 36.3%, Claude's words 28.7%, new writes 19.9%, start-up floor 15.1%. Biggest origins: Claude's words 52.6%, result: tool search 19.1%, start-up floor 15.1%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 14% of the film (0.46% of a week over 1 chats: start 0.46, re-learning 0.00; 0.46% a chat; step-1 context re-read is 13% of a chat on average).
- 2026-12-03 176210ab: step-1 context 41k; first real work at step 34 (0.46% of a week); read before it: notes/learn/acting-library/README.md 6k, notes/learn/acting-library/out/facerange.json 1.7k, notes/learn/acting-library/facerange.py 1.4k, notes/acting-learning-handover.md 1.1k, guides/fix-pack.md 1.1k, source/actcheck.py 0.8k
