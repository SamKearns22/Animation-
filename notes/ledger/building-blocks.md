# Ledger: building-blocks

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 4.71%; 2 chats, 0 rounds, 8 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-22 | 29cf12ea | est | opus | auto |  | 4.36 |  | 7 | 0 |
| 2026-12-23 | c738ef49 | est | opus | auto |  | 0.35 |  | 1 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-22 29cf12ea (auto): 101 steps, history 233k at the end; Claude's words (thinking and writing) 27.9%, tool search 23%, start-up reading 16.8%, memory lapses (re-paying for the whole chat after a gap) 8%, app tools (chats, files sent) 7.2%, messages and reminders 4.6%, renders 3.1%, pictures 3.1%, reading chat records 2.4%, running checks and tools 1%, small shell commands (listing, moving, copying) 0.8%, reading guides 0.7%, reading notes 0.6%, page.py 0.3%, whole-file .py read 0.2%, tool lookups 0.1%
- 2026-12-23 c738ef49 (auto): 13 steps, history 111k at the end; start-up reading 34.6%, Claude's words (thinking and writing) 22.7%, reading notes 8.4%, tool search 8%, messages and reminders 7.5%, reading chat records 6.3%, pictures 5.5%, renders 3.4%, small shell commands (listing, moving, copying) 2.4%, app tools (chats, files sent) 1.2%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-22 29cf12ea (auto): new writes 43.4%, Claude's words 24.3%, start-up floor 20.3%, carried history 12%. Biggest origins: Claude's words 33.7%, result: tool search 20.5%, start-up floor 20.3%. Leftover 0%
- 2026-12-23 c738ef49 (auto): new writes 41%, start-up floor 35%, Claude's words 17.8%, carried history 6.2%. Biggest origins: start-up floor 35%, Claude's words 23%, result: other 21.4%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 18% of the film (0.85% of a week over 2 chats: start 0.84, re-learning 0.01; 0.42% a chat; step-1 context re-read is 6% of a chat on average).
- 2026-12-22 29cf12ea: step-1 context 44k; first real work at step 21 (0.84% of a week); read before it: guides/film-quality-rules.md 9.2k, guides/job-packs.md 4.5k, notes/process-breakdown.md 3.6k, notes/ledger/dumbsday.md 2.8k, guides/methods.md 2.2k, guides/preflight.md 2.2k
- 2026-12-23 c738ef49: step-1 context 44k; first real work at step None (None% of a week); read before it: notes/birthday2.md 2.1k, notes/dumbsday-v2.md 2.1k, notes/blocks/faces/1-old-and-new.jpg 1.6k, /tmp/claude-limits/sheet.jpg 1.6k, /tmp/claude-limits/sheet3.jpg 1.6k, notes/blocks/results-seeing.md 1.3k
