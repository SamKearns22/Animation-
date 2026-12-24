# Ledger: checks-one-by-one-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 3.59%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 454610b5 | est | opus | auto |  | 3.59 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-24 454610b5 (auto): 92 steps, history 552k at the end; Claude's words (thinking and writing) 37.8%, tool search 34.1%, start-up reading 6.8%, renders 6.2%, whole-file .py read 5.8%, reading notes 1.9%, messages and reminders 1.5%, running checks and tools 1.3%, app tools (chats, files sent) 1.2%, reading chat records 1.1%, reading kit code 0.9%, small shell commands (listing, moving, copying) 0.6%, pictures 0.5%, start-up and handover tools 0.2%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-24 454610b5 (auto): carried history 40%, new writes 30.8%, Claude's words 22.5%, start-up floor 6.6%. Biggest origins: result: tool search 38.2%, Claude's words 36.8%, result: other 7.8%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 2% of the film (0.07% of a week over 1 chats: start 0.07, re-learning 0.00; 0.07% a chat; step-1 context re-read is 6% of a chat on average).
- 2026-12-24 454610b5: step-1 context 45k; first real work at step 4 (0.07% of a week); read before it: notes/check-audit-24-dec.md 0.7k, notes/checks/audit.tsv 0.7k, .claude/settings.json 0.7k
