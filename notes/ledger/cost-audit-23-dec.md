# Ledger: cost-audit-23-dec

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 2.71%; 1 chats, 0 rounds, 2 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-23 | d0b11ed4 | est | opus | auto |  | 2.71 |  | 2 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-23 d0b11ed4 (auto): 51 steps, history 235k at the end; Claude's words (thinking and writing) 22.9%, tool search 20.8%, memory lapses (re-paying for the whole chat after a gap) 16.5%, start-up reading 14.6%, reading chat records 9.5%, messages and reminders 8.2%, reading notes 3.4%, whole-file .py read 2.4%, app tools (chats, files sent) 1.1%, pictures 0.5%, tool lookups 0.1%, small shell commands (listing, moving, copying) 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-23 d0b11ed4 (auto): new writes 54.8%, Claude's words 18.6%, start-up floor 16.3%, carried history 10.3%. Biggest origins: Claude's words 25.6%, cache re-write 18.4%, start-up floor 16.3%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 0% of the film (0.00% of a week over 1 chats: start 0.00, re-learning 0.00; 0.00% a chat; step-1 context re-read is 5% of a chat on average).
- 2026-12-23 d0b11ed4: step-1 context 57k; first real work at step None (None% of a week); read before it: source/ledger.py 5.6k, notes/audit-22-dec.md 4.1k, source/handover.py 3.5k, guides/film-quality-rules.md 3k, notes/birthday.md 2.2k, notes/birthday2.md 2.2k
