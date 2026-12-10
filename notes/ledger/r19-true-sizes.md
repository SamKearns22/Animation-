# Ledger: r19-true-sizes

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 1.73%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-09 | 6b3d3b6e | est | sonnet | auto |  | 1.73 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-09 6b3d3b6e (auto): 154 steps, history 270k at the end; Claude's words (thinking and writing) 36.2%, tool search 23.5%, memory lapses (re-paying for the whole chat after a gap) 12%, start-up reading 11.3%, renders 6%, messages and reminders 4.3%, running checks and tools 2.9%, reading guides 2%, small shell commands (listing, moving, copying) 1.5%, app tools (chats, files sent) 0.2%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-09 6b3d3b6e (auto): new writes 29.8%, Claude's words 29.2%, carried history 25.5%, start-up floor 15.6%. Biggest origins: Claude's words 50%, cache re-write 16.6%, start-up floor 15.6%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 16% of the film (0.27% of a week over 1 chats: start 0.27, re-learning 0.00; 0.27% a chat; step-1 context re-read is 14% of a chat on average).
- 2026-12-09 6b3d3b6e: step-1 context 57k; first real work at step 39 (0.27% of a week); read before it: guides/film-quality-rules.md 2.8k, guides/rule-history.md 2.3k, notes/critic-bench.tsv 0.6k
