# Ledger: kit-test-marks

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 1.23%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-03 | 7bef46d7 | app | opus | process |  | 1.23 | 4.5 | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-03 7bef46d7 (process): 156 steps, history 255k at the end; messages and reminders 36.8%, Claude's words (thinking and writing) 23.7%, tool search 17.7%, memory lapses (re-paying for the whole chat after a gap) 11.1%, start-up reading 3.9%, small shell commands (listing, moving, copying) 1.7%, page.py 1.3%, edit results 1.2%, running checks and tools 1.1%, renders 0.6%, whole-file .py read 0.4%, reading kit code 0.3%, tool lookups 0.1%, reading chat records 0.1%, app tools (chats, files sent) 0.1%, start-up and handover tools 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-03 7bef46d7 (process): new writes 46.8%, carried history 29.9%, Claude's words 18.7%, start-up floor 4.6%. Biggest origins: messages and reminders 42.9%, Claude's words 27.6%, cache re-write 12.9%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 24% of the film (0.30% of a week over 1 chats: start 0.30, re-learning 0.00; 0.30% a chat; step-1 context re-read is 9% of a chat on average); checked against the app on 1 chats: measured 3.47% vs app 1.23% (+182%).
- 2026-12-03 7bef46d7: step-1 context 41k; first real work at step 24 (0.3% of a week); read before it: source/kitstamps.py 2.4k, notes/kittest-stamps.tsv 2k, notes/logs/kittest-reds.log 2k, source/kittests.py 1.8k, source/handover.py 1.7k, guides/job-packs.md 1.3k
