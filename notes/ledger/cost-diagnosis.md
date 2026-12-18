# Ledger: cost-diagnosis

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 11.47%; 9 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-13 | b8292e2c | est | opus | auto |  | 1.63 |  | 0 | 0 |
| 2026-11-13 | 3fdc1b09 | est | opus | auto |  | 2.26 |  | 0 | 0 |
| 2026-11-13 | fad08afe | est | opus | auto |  | 1.46 |  | 0 | 0 |
| 2026-11-13 | fe5c762d | est | opus | auto |  | 1.07 |  | 0 | 0 |
| 2026-11-13 | 1f73e167 | est | opus | auto |  | 1.45 |  | 0 | 0 |
| 2026-11-16 | 523cd351 | est | opus | auto |  | 1.68 |  | 0 | 0 |
| 2026-11-16 | e992c7dc | est | opus | auto |  | 1.51 |  | 0 | 0 |
| 2026-12-08 | 3cbb79d5 | est | sonnet | auto |  | 0.15 |  | 0 | 0 |
| 2026-12-18 | 59c3ce95 | est | sonnet | auto |  | 0.26 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-11-16 e992c7dc (auto): 30 steps, history 116k at the end; other 78.5%, tool search 21.5%
- 2026-12-08 3cbb79d5 (auto): 12 steps, history 86k at the end; start-up reading 42.3%, Claude's words (thinking and writing) 23.5%, tool search 20.2%, renders 11.1%, messages and reminders 2.9%
- 2026-12-18 59c3ce95 (auto): 23 steps, history 110k at the end; tool search 35.7%, Claude's words (thinking and writing) 30%, start-up reading 24.2%, reading notes 4.4%, messages and reminders 2.5%, renders 2%, app tools (chats, files sent) 0.9%, pictures 0.2%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-08 3cbb79d5 (auto): start-up floor 49.4%, new writes 25.3%, Claude's words 22.3%, carried history 3%. Biggest origins: start-up floor 49.4%, Claude's words 27.5%, result: tool search 19.7%. Leftover 0%
- 2026-12-18 59c3ce95 (auto): start-up floor 37.1%, Claude's words 35.3%, new writes 21.8%, carried history 5.8%. Biggest origins: Claude's words 46%, start-up floor 37.1%, result: tool search 7.9%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 0% of the film (0.01% of a week over 2 chats: start 0.00, re-learning 0.01; 0.00% a chat; step-1 context re-read is 12% of a chat on average).
- 2026-12-08 3cbb79d5: step-1 context 52k; first real work at step None (None% of a week); read before it: notes/coplifting.md 4.2k, notes/ledger/coplifting.md 3.2k, notes/cost-diagnosis.md 1.5k, notes/ledger/app-costs.tsv 0.8k, source/ledger.py 0.4k, notes/cost-line-to-sam.txt 0.4k
- 2026-12-18 59c3ce95: step-1 context 57k; first real work at step None (None% of a week); read before it: notes/ledger/vetoed.md 2.8k, notes/cost-diagnosis.md 1.8k, source/ledger.py 1.6k, /home/user/Animation-/out/audit/pg-1.png 1.6k, source/stepcost.py 1k, guides/film-quality-rules.md 0.6k
