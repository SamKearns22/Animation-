# Ledger: kit-test-marks

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 1.81%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-03 | 7bef46d7 | est | opus | auto |  | 1.81 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-03 7bef46d7 (auto): 112 steps, history 202k at the end; Claude's words (thinking and writing) 30.2%, messages and reminders 27.8%, tool search 24.7%, start-up reading 7.2%, page.py 2.4%, edit results 2.4%, small shell commands (listing, moving, copying) 2.3%, running checks and tools 0.9%, whole-file .py read 0.7%, reading kit code 0.6%, renders 0.2%, tool lookups 0.2%, app tools (chats, files sent) 0.2%, reading chat records 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-03 7bef46d7 (auto): new writes 34%, carried history 32.3%, Claude's words 24.9%, start-up floor 8.8%. Biggest origins: Claude's words 37.2%, messages and reminders 34.3%, result: tool search 15.7%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 17% of the film (0.30% of a week over 1 chats: start 0.30, re-learning 0.00; 0.30% a chat; step-1 context re-read is 12% of a chat on average).
- 2026-12-03 7bef46d7: step-1 context 41k; first real work at step 24 (0.3% of a week); read before it: source/kitstamps.py 2.4k, notes/kittest-stamps.tsv 2k, notes/logs/kittest-reds.log 2k, source/kittests.py 1.8k, source/handover.py 1.7k, guides/job-packs.md 1.3k
