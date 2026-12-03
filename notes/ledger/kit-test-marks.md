# Ledger: kit-test-marks

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 1.23%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-03 | 7bef46d7 | app | opus | process |  | 1.23 | 4.5 | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-03 7bef46d7 (process): 183 steps, history 285k at the end; messages and reminders 37%, Claude's words (thinking and writing) 25.2%, tool search 17.6%, memory lapses (re-paying for the whole chat after a gap) 9.3%, start-up reading 3.4%, edit results 1.7%, small shell commands (listing, moving, copying) 1.6%, page.py 1.1%, renders 1.1%, running checks and tools 0.9%, whole-file .py read 0.3%, reading kit code 0.3%, app tools (chats, files sent) 0.2%, tool lookups 0.1%, reading chat records 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-03 7bef46d7 (process): new writes 41.8%, carried history 34.6%, Claude's words 19.7%, start-up floor 3.9%. Biggest origins: messages and reminders 43.7%, Claude's words 29.8%, cache re-write 11%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 24% of the film (0.30% of a week over 1 chats: start 0.30, re-learning 0.00; 0.30% a chat; step-1 context re-read is 9% of a chat on average); checked against the app on 1 chats: measured 4.05% vs app 1.23% (+229%).
- 2026-12-03 7bef46d7: step-1 context 41k; first real work at step 24 (0.3% of a week); read before it: source/kitstamps.py 2.4k, notes/kittest-stamps.tsv 2k, notes/logs/kittest-reds.log 2k, source/kittests.py 1.8k, source/handover.py 1.7k, guides/job-packs.md 1.3k
