# Ledger: r19-true-sizes

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 1.56%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-10 | 2i3fWWEk | app | opus | process |  | 1.56 | 5.7 | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-10 2i3fWWEk (process): 101 steps, history 187k at the end; tool search 38.5%, Claude's words (thinking and writing) 35%, start-up reading 10%, memory lapses (re-paying for the whole chat after a gap) 5.3%, messages and reminders 4.7%, pictures 2.7%, reading notes 2%, page.py 0.6%, running checks and tools 0.6%, small shell commands (listing, moving, copying) 0.5%, reading chat records 0.2%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-10 2i3fWWEk (process): Claude's words 32.1%, new writes 28.2%, carried history 24.6%, start-up floor 15.1%. Biggest origins: Claude's words 53.1%, start-up floor 15.1%, result: tool search 13.2%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 28% of the film (0.43% of a week over 1 chats: start 0.43, re-learning 0.00; 0.43% a chat; step-1 context re-read is 13% of a chat on average); checked against the app on 1 chats: measured 1.57% vs app 1.56% (+1%).
- 2026-12-10 2i3fWWEk: step-1 context 42k; first real work at step 29 (0.43% of a week); read before it: source/world.py 5.7k, source/cover.py 3k, notes/r19-true-sizes.md 0.3k, guides/job-packs.md 0.2k, source/views_b.py 0.2k
