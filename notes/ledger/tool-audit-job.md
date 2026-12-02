# Ledger: tool-audit-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 0.96%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-02 | 50bdc5a7 | est | opus | auto |  | 0.96 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-02 50bdc5a7 (auto): 82 steps, history 140k at the end; Claude's words (thinking and writing) 35.9%, tool search 31%, start-up reading 20%, page.py 2.8%, running checks and tools 2.7%, whole-file .py read 1.6%, edit results 1.4%, renders 1.1%, small shell commands (listing, moving, copying) 1.1%, messages and reminders 0.8%, reading notes 0.7%, start-up and handover tools 0.3%, tool lookups 0.2%, reading chat records 0.2%, app tools (chats, files sent) 0.2%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-02 50bdc5a7 (auto): Claude's words 30.1%, start-up floor 26.1%, new writes 22.6%, carried history 21.1%. Biggest origins: Claude's words 46.9%, start-up floor 26.1%, result: tool search 20.4%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 15% of the film (0.14% of a week over 1 chats: start 0.14, re-learning 0.00; 0.14% a chat; step-1 context re-read is 17% of a chat on average).
- 2026-12-02 50bdc5a7: step-1 context 40k; first real work at step 8 (0.14% of a week); read before it: notes/check-audit.md 1.3k, guides/job-packs.md 0.9k, notes/tool-audit-job.md 0.8k
