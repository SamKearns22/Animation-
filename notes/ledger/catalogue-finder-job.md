# Ledger: catalogue-finder-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 1.78%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-03 | 1X7eM67H | app | opus | process |  | 1.78 | 6.5 | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-03 1X7eM67H (process): 107 steps, history 210k at the end; messages and reminders 29.7%, Claude's words (thinking and writing) 25.1%, tool search 23%, memory lapses (re-paying for the whole chat after a gap) 13.2%, start-up reading 4.4%, running checks and tools 1.8%, renders 0.7%, reading notes 0.6%, app tools (chats, files sent) 0.4%, whole-file .py read 0.3%, small shell commands (listing, moving, copying) 0.3%, reading chat records 0.2%, tool lookups 0.1%, reading kit code 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-03 1X7eM67H (process): new writes 46.1%, carried history 27.8%, Claude's words 20.9%, start-up floor 5.3%. Biggest origins: messages and reminders 35.7%, Claude's words 30.2%, cache re-write 15.9%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 7% of the film (0.12% of a week over 1 chats: start 0.12, re-learning 0.00; 0.12% a chat; step-1 context re-read is 9% of a chat on average); checked against the app on 1 chats: measured 2.36% vs app 1.78% (+33%).
- 2026-12-03 1X7eM67H: step-1 context 41k; first real work at step 9 (0.12% of a week); read before it: guides/kit-catalogue.md 4.5k, source/catalogue.py 2.4k, notes/archive/patriots5-kit-found.md 2.1k, source/kitfilm.py 1.7k, notes/tool-audit-job.md 1.3k
