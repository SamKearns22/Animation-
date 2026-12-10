# Ledger: r20-rules-sort

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 2.03%; 4 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-10 | 6b3d3b6e | est | sonnet | auto |  | 1.81 |  | 0 | 0 |
| 2026-12-10 | 6e761308 | est | opus | auto |  | 0.06 |  | 0 | 0 |
| 2026-12-10 | 2defe685 | est | opus | auto |  | 0.06 |  | 0 | 0 |
| 2026-12-10 | 93a91f8a | est | sonnet | auto |  | 0.1 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-10 6b3d3b6e (auto): 161 steps, history 276k at the end; Claude's words (thinking and writing) 36.7%, tool search 23.5%, memory lapses (re-paying for the whole chat after a gap) 11.6%, start-up reading 11.3%, renders 5.8%, messages and reminders 4.5%, running checks and tools 2.9%, reading guides 1.9%, small shell commands (listing, moving, copying) 1.4%, app tools (chats, files sent) 0.3%
- 2026-12-10 6e761308 (auto): 5 steps, history 45k at the end; start-up reading 57.5%, Claude's words (thinking and writing) 18.8%, tool search 10.8%, app tools (chats, files sent) 9.6%, messages and reminders 3.2%
- 2026-12-10 2defe685 (auto): 6 steps, history 45k at the end; start-up reading 57%, Claude's words (thinking and writing) 18.9%, tool search 11.2%, app tools (chats, files sent) 7.1%, messages and reminders 3.2%, git and saving 2.5%
- 2026-12-10 93a91f8a (auto): 12 steps, history 64k at the end; start-up reading 48.8%, tool search 28.1%, Claude's words (thinking and writing) 18.8%, messages and reminders 4.3%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-10 6b3d3b6e (auto): new writes 28.9%, Claude's words 28.8%, carried history 26.8%, start-up floor 15.5%. Biggest origins: Claude's words 50.3%, cache re-write 15.9%, start-up floor 15.5%. Leftover 0%
- 2026-12-10 6e761308 (auto): start-up floor 67.7%, Claude's words 17.1%, new writes 14.7%, carried history 0.5%. Biggest origins: start-up floor 67.7%, Claude's words 22.2%, result: tool search 4.8%. Leftover 0%
- 2026-12-10 2defe685 (auto): start-up floor 67.6%, Claude's words 17.1%, new writes 14.3%, carried history 1%. Biggest origins: start-up floor 67.6%, Claude's words 22.4%, result: tool search 4.6%. Leftover 0%
- 2026-12-10 93a91f8a (auto): start-up floor 55.8%, new writes 23.5%, Claude's words 16.7%, carried history 3.9%. Biggest origins: start-up floor 55.8%, Claude's words 21.5%, result: tool search 17.9%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 17% of the film (0.34% of a week over 4 chats: start 0.34, re-learning 0.00; 0.09% a chat; step-1 context re-read is 14% of a chat on average).
- 2026-12-10 6b3d3b6e: step-1 context 57k; first real work at step 39 (0.27% of a week); read before it: guides/film-quality-rules.md 2.8k, guides/rule-history.md 2.3k, notes/critic-bench.tsv 0.6k
- 2026-12-10 6e761308: step-1 context 41k; first real work at step None (None% of a week); read before it: 
- 2026-12-10 2defe685: step-1 context 41k; first real work at step None (None% of a week); read before it: 
- 2026-12-10 93a91f8a: step-1 context 41k; first real work at step 5 (0.07% of a week); read before it: source/filmkit.py 0.3k, source/rule_proofs.json 0.3k, source/terfwarts.py 0.3k, source/ad_vanced_notice.py 0.3k, guides/satire.md 0.3k, source/kittests_drawing.py 0.3k
