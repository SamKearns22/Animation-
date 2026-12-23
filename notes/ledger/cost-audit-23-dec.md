# Ledger: cost-audit-23-dec

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 3.73%; 1 chats, 0 rounds, 3 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-23 | d0b11ed4 | est | opus | auto |  | 3.73 |  | 3 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-23 d0b11ed4 (auto): 65 steps, history 308k at the end; memory lapses (re-paying for the whole chat after a gap) 24.4%, Claude's words (thinking and writing) 22.5%, tool search 19.6%, start-up reading 12%, reading chat records 7.5%, messages and reminders 6.7%, reading notes 2.5%, whole-file .py read 2.1%, app tools (chats, files sent) 1.1%, pictures 0.9%, page.py 0.4%, renders 0.3%, tool lookups 0.1%, small shell commands (listing, moving, copying) 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-23 d0b11ed4 (auto): new writes 58.1%, Claude's words 17.9%, start-up floor 13.5%, carried history 10.5%. Biggest origins: cache re-write 27.4%, Claude's words 25.3%, result: tool search 14.6%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 0% of the film (0.00% of a week over 1 chats: start 0.00, re-learning 0.00; 0.00% a chat; step-1 context re-read is 5% of a chat on average).
- 2026-12-23 d0b11ed4: step-1 context 57k; first real work at step None (None% of a week); read before it: source/ledger.py 6.6k, notes/audit-22-dec.md 4.1k, notes/dumbsday.md 4.3k, notes/next-jobs.md 3.8k, source/handover.py 3.5k, guides/film-quality-rules.md 3k
