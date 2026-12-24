# Ledger: pause-cost-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 1.54%; 2 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-24 | 61dcff71 | est | sonnet | auto |  | 0.03 |  | 0 | 0 |
| 2026-12-24 | 1a599088 | est | opus | auto |  | 1.51 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-24 61dcff71 (auto): 2 steps, history 51k at the end; start-up reading 75.3%, Claude's words (thinking and writing) 13.5%, app tools (chats, files sent) 9.8%, tool lookups 1.4%
- 2026-12-24 1a599088 (auto): 37 steps, history 336k at the end; Claude's words (thinking and writing) 32.8%, tool search 24.4%, reading chat records 11%, messages and reminders 10.2%, app tools (chats, files sent) 7.9%, start-up reading 6.5%, whole-file .py read 3.5%, renders 2.1%, reading notes 0.9%, start-up and handover tools 0.3%, edit results 0.3%, small shell commands (listing, moving, copying) 0.2%, tool lookups 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-24 61dcff71 (auto): start-up floor 72.1%, new writes 16.9%, Claude's words 11.1%. Biggest origins: start-up floor 72.1%, result: other 15%, Claude's words 12.9%. Leftover 0%
- 2026-12-24 1a599088 (auto): new writes 42.2%, Claude's words 26.8%, carried history 23.3%, start-up floor 7.6%. Biggest origins: Claude's words 38.4%, result: other 25.8%, result: tool search 14.5%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 73% of the film (1.13% of a week over 2 chats: start 1.13, re-learning 0.00; 0.56% a chat; step-1 context re-read is 5% of a chat on average). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-24 61dcff71: step-1 context 46k; first real work at step None (None% of a week); read before it: 
- 2026-12-24 1a599088: step-1 context 45k; first real work at step 25 (1.13% of a week); read before it: .claude/hooks/chainguard.py 6.3k, notes/cost-cutting-job.md 2.6k, .claude/hooks/costwatch.py 2.5k, notes/ledger/kinds.tsv 2.2k, source/stepcost.py 1.8k, source/handover.py 1.4k
