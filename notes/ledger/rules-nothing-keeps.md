# Ledger: rules-nothing-keeps

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 5.39%; 2 chats, 0 rounds, 4 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 70fc8d63 | est | opus | auto |  | 5.25 |  | 4 | 0 |
| 2026-12-28 | f82f3646 | est | opus | auto |  | 0.14 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-24 70fc8d63 (auto): 105 steps, history 681k at the end; Claude's words (thinking and writing) 40.1%, tool search 29.5%, renders 8.5%, reading guides 6.4%, start-up reading 5.6%, page.py 2.5%, messages and reminders 1.6%, reading notes 1.5%, running checks and tools 0.9%, pictures 0.7%, reading chat records 0.6%, small shell commands (listing, moving, copying) 0.6%, whole-file .py read 0.5%, app tools (chats, files sent) 0.5%, routine 0.3%
- 2026-12-28 f82f3646 (auto): 4 steps, history 71k at the end; start-up reading 49.8%, tool search 25.7%, Claude's words (thinking and writing) 19.2%, reading guides 4.2%, messages and reminders 1.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-24 70fc8d63 (auto): carried history 48%, new writes 26.4%, Claude's words 20%, start-up floor 5.6%. Biggest origins: Claude's words 39.8%, result: tool search 34.1%, result: other 14.7%. Leftover 0%
- 2026-12-28 f82f3646 (auto): start-up floor 46.6%, new writes 38.1%, Claude's words 14.3%, carried history 1%. Biggest origins: start-up floor 46.6%, result: tool search 28.7%, Claude's words 18%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 3% of the film (0.17% of a week over 2 chats: start 0.17, re-learning 0.00; 0.09% a chat; step-1 context re-read is 5% of a chat on average).
- 2026-12-24 70fc8d63: step-1 context 45k; first real work at step 8 (0.17% of a week); read before it: guides/film-quality-rules.md 5k, guides/job-packs.md 3.4k, notes/next-jobs.md 1.4k, notes/rules-into-tools-job.md 1.4k, notes/rules-nothing-keeps.md 1.4k, notes/archive/audit-22-dec.md 1k
- 2026-12-28 f82f3646: step-1 context 46k; first real work at step None (None% of a week); read before it: notes/tool-jobs.tsv 3k, guides/project-map.md 2.2k
