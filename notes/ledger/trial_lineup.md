# Ledger: trial_lineup

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 5.62%; 3 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-11 | eea64ed9 | est | opus | auto |  | 2.65 |  | 0 | 0 |
| 2026-11-11 | 04a6b8d9 | est | opus | auto |  | 1.56 |  | 0 | 0 |
| 2026-11-29 | e8d3a9d2 | est | opus | auto |  | 1.41 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-11-29 e8d3a9d2 (auto): 102 steps, history 197k at the end; Claude's words (thinking and writing) 33.1%, start-up reading 24.1%, tool search 15.8%, reading chat records 9.9%, edit results 6.2%, whole-file .py read 3%, running checks and tools 2.1%, page.py 1.6%, small shell commands (listing, moving, copying) 1.4%, pictures 1%, reading kit code 0.7%, messages and reminders 0.6%, reading notes 0.3%, app tools (chats, files sent) 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-11-29 e8d3a9d2 (auto): start-up floor 27.5%, carried history 25.7%, Claude's words 24.4%, new writes 22.3%. Biggest origins: Claude's words 37.8%, start-up floor 27.5%, result: other 15.2%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 16% of the film (0.90% of a week over 1 chats: start 0.90, re-learning 0.00; 0.90% a chat; step-1 context re-read is 19% of a chat on average). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-11-29 e8d3a9d2: step-1 context 54k; first real work at step 69 (0.9% of a week); read before it: source/cover.py 3.2k, notes/ledger/app-costs.tsv 1.4k, source/kittests_late_nov.py 2k, source/still.py 1.7k, source/dearest.py 0.8k, source/stepcost.py 0.7k
