# Ledger: clear-out-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 2.97%; 1 chats, 0 rounds, 2 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | a1aa3609 | est | opus | auto |  | 2.97 |  | 2 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-24 a1aa3609 (auto): 68 steps, history 380k at the end; memory lapses (re-paying for the whole chat after a gap) 29%, Claude's words (thinking and writing) 24.5%, tool search 22.9%, start-up reading 7.4%, small shell commands (listing, moving, copying) 4.2%, renders 2.3%, reading chat records 2.3%, messages and reminders 2%, page.py 1.7%, whole-file .py read 1%, app tools (chats, files sent) 1%, reading kit code 0.8%, reading notes 0.5%, pictures 0.2%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-24 a1aa3609 (auto): new writes 53.5%, carried history 26.9%, Claude's words 12.8%, start-up floor 6.8%. Biggest origins: cache re-write 26.7%, result: tool search 25.8%, Claude's words 22.6%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 9% of the film (0.27% of a week over 1 chats: start 0.27, re-learning 0.00; 0.27% a chat; step-1 context re-read is 6% of a chat on average).
- 2026-12-24 a1aa3609: step-1 context 45k; first real work at step 10 (0.27% of a week); read before it: notes/old-code-search-job.md 2.5k, source/builtin.py 1.5k, source/projectmap.py 1.4k, notes/clear-out-job.md 1.2k, notes/next-jobs.md 1k, notes/trim-guides-job.md 0.6k
