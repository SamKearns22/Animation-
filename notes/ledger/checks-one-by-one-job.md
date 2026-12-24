# Ledger: checks-one-by-one-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 3.99%; 1 chats, 0 rounds, 2 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 454610b5 | est | opus | auto |  | 3.99 |  | 2 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-24 454610b5 (auto): 101 steps, history 580k at the end; Claude's words (thinking and writing) 38.2%, tool search 33.7%, start-up reading 6.6%, renders 6.1%, whole-file .py read 5.5%, reading notes 1.8%, messages and reminders 1.7%, app tools (chats, files sent) 1.3%, running checks and tools 1.2%, reading chat records 1.1%, reading kit code 0.9%, small shell commands (listing, moving, copying) 0.6%, page.py 0.5%, pictures 0.5%, start-up and handover tools 0.2%, reading files outside the project (scratch, logs) 0.1%, edit results 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-24 454610b5 (auto): carried history 41.7%, new writes 29.2%, Claude's words 22.6%, start-up floor 6.5%. Biggest origins: result: tool search 37.8%, Claude's words 37.5%, result: other 7.6%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 2% of the film (0.07% of a week over 1 chats: start 0.07, re-learning 0.00; 0.07% a chat; step-1 context re-read is 6% of a chat on average).
- 2026-12-24 454610b5: step-1 context 45k; first real work at step 4 (0.07% of a week); read before it: notes/check-audit-24-dec.md 0.7k, notes/checks/audit.tsv 0.7k, .claude/settings.json 0.7k
