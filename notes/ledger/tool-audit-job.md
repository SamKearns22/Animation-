# Ledger: tool-audit-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 1.88%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-02 | 50bdc5a7 | est | opus | auto |  | 1.88 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-02 50bdc5a7 (auto): 137 steps, history 220k at the end; Claude's words (thinking and writing) 40.1%, tool search 28.8%, start-up reading 15.2%, small shell commands (listing, moving, copying) 2.6%, running checks and tools 2.6%, whole-file .py read 2.2%, renders 2.1%, page.py 1.7%, messages and reminders 1.3%, reading notes 0.8%, reading kit code 0.8%, edit results 0.7%, app tools (chats, files sent) 0.3%, start-up and handover tools 0.2%, reading chat records 0.2%, git and saving 0.2%, tool lookups 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-02 50bdc5a7 (auto): carried history 30.5%, Claude's words 29.4%, new writes 20.8%, start-up floor 19.3%. Biggest origins: Claude's words 50.7%, result: tool search 21.9%, start-up floor 19.3%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 7% of the film (0.14% of a week over 1 chats: start 0.14, re-learning 0.00; 0.14% a chat; step-1 context re-read is 14% of a chat on average).
- 2026-12-02 50bdc5a7: step-1 context 40k; first real work at step 8 (0.14% of a week); read before it: notes/check-audit.md 1.3k, guides/job-packs.md 0.9k, notes/tool-audit-job.md 0.8k
