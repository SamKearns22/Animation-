# Ledger: fond-look

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 1.37%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2027-01-01 | 78cc9af3 | est | opus | auto |  | 1.37 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2027-01-01 78cc9af3 (auto): 53 steps, history 232k at the end; Claude's words (thinking and writing) 35.4%, tool search 22.6%, start-up reading 13.8%, pictures 11.8%, renders 7.2%, messages and reminders 3.4%, page.py 2.7%, whole-file .py read 1.6%, reading chat records 0.7%, helper results 0.5%, app tools (chats, files sent) 0.3%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2027-01-01 78cc9af3 (auto): new writes 35.1%, carried history 27.5%, Claude's words 22.7%, start-up floor 14.7%. Biggest origins: Claude's words 37.8%, result: tool search 22.7%, start-up floor 14.7%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 21% of the film (0.29% of a week over 1 chats: start 0.29, re-learning 0.00; 0.29% a chat; step-1 context re-read is 8% of a chat on average).
- 2027-01-01 78cc9af3: step-1 context 35k; first real work at step 10 (0.29% of a week); read before it: source/blocks_side.py 4.6k, source/blocks_hold.py 4.1k, source/blocks_flat.py 3.6k, notes/fond-look.md 2.8k, guides/satire.md 2.1k, source/blocks_fond.py 2k
