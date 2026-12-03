# Ledger: tool-audit-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 4.1%; 2 chats, 0 rounds, 3 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-02 | 50bdc5a7 | est | opus | plan |  | 2.3 |  | 3 | 0 |
| 2026-12-02 | pDqe89wL | app | opus | process |  | 1.8 | 6.57 | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-02 pDqe89wL (process): 113 steps, history 189k at the end; Claude's words (thinking and writing) 30.7%, tool search 22.8%, messages and reminders 22.6%, start-up reading 10.6%, renders 2.4%, whole-file .py read 2.3%, running checks and tools 2.2%, small shell commands (listing, moving, copying) 1.7%, reading chat records 1.1%, reading notes 1%, reading guides 0.9%, app tools (chats, files sent) 0.7%, edit results 0.6%, page.py 0.3%, pictures 0.1%, tool lookups 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-02 pDqe89wL (process): new writes 38.4%, carried history 25.9%, Claude's words 23.1%, start-up floor 12.6%. Biggest origins: Claude's words 36.8%, messages and reminders 27.1%, result: tool search 15.9%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 5% of the film (0.19% of a week over 1 chats: start 0.19, re-learning 0.00; 0.19% a chat; step-1 context re-read is 13% of a chat on average); checked against the app on 1 chats: measured 1.69% vs app 1.80% (-6%).
- 2026-12-02 pDqe89wL: step-1 context 41k; first real work at step 20 (0.19% of a week); read before it: notes/tool-audit-findings.md 2.2k, notes/tool-audit-job.md 2.1k, guides/job-packs.md 0.4k
