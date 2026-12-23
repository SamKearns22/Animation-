# Ledger: building-blocks

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 4.36%; 1 chats, 0 rounds, 7 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-22 | 29cf12ea | est | opus | auto |  | 4.36 |  | 7 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-22 29cf12ea (auto): 101 steps, history 233k at the end; Claude's words (thinking and writing) 27.9%, tool search 23%, start-up reading 16.8%, memory lapses (re-paying for the whole chat after a gap) 8%, app tools (chats, files sent) 7.2%, messages and reminders 4.6%, renders 3.1%, pictures 3.1%, reading chat records 2.4%, running checks and tools 1%, small shell commands (listing, moving, copying) 0.8%, reading guides 0.7%, reading notes 0.6%, page.py 0.3%, whole-file .py read 0.2%, tool lookups 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-22 29cf12ea (auto): new writes 43.4%, Claude's words 24.3%, start-up floor 20.3%, carried history 12%. Biggest origins: Claude's words 33.7%, result: tool search 20.5%, start-up floor 20.3%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 19% of the film (0.84% of a week over 1 chats: start 0.84, re-learning 0.00; 0.84% a chat; step-1 context re-read is 5% of a chat on average). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-22 29cf12ea: step-1 context 44k; first real work at step 21 (0.84% of a week); read before it: guides/film-quality-rules.md 9.2k, guides/job-packs.md 4.5k, notes/process-breakdown.md 3.6k, notes/ledger/dumbsday.md 2.8k, guides/methods.md 2.2k, guides/preflight.md 2.2k
