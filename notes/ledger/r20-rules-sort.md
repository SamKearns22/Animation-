# Ledger: r20-rules-sort

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 1.81%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-10 | 6b3d3b6e | est | sonnet | auto |  | 1.81 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-10 6b3d3b6e (auto): 161 steps, history 276k at the end; Claude's words (thinking and writing) 36.7%, tool search 23.5%, memory lapses (re-paying for the whole chat after a gap) 11.6%, start-up reading 11.3%, renders 5.8%, messages and reminders 4.5%, running checks and tools 2.9%, reading guides 1.9%, small shell commands (listing, moving, copying) 1.4%, app tools (chats, files sent) 0.3%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-10 6b3d3b6e (auto): new writes 28.9%, Claude's words 28.8%, carried history 26.8%, start-up floor 15.5%. Biggest origins: Claude's words 50.3%, cache re-write 15.9%, start-up floor 15.5%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 15% of the film (0.27% of a week over 1 chats: start 0.27, re-learning 0.00; 0.27% a chat; step-1 context re-read is 14% of a chat on average).
- 2026-12-10 6b3d3b6e: step-1 context 57k; first real work at step 39 (0.27% of a week); read before it: guides/film-quality-rules.md 2.8k, guides/rule-history.md 2.3k, notes/critic-bench.tsv 0.6k
