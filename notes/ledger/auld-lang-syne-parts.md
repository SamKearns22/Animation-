# Ledger: auld-lang-syne-parts

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 3.63%; 2 chats, 0 rounds, 10 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-31 | 422413e8 | est | opus | auto |  | 1.33 |  | 2 | 0 |
| 2026-12-31 | 2a07d681 | est | opus | auto |  | 2.3 |  | 8 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-31 422413e8 (auto): 41 steps, history 289k at the end; Claude's words (thinking and writing) 37%, tool search 26%, start-up reading 12.2%, reading chat records 11.3%, app tools (chats, files sent) 6.5%, renders 3.2%, pictures 2%, messages and reminders 0.5%, page.py 0.4%, small shell commands (listing, moving, copying) 0.4%, reading notes 0.3%, whole-file .py read 0.2%
- 2026-12-31 2a07d681 (auto): 76 steps, history 155k at the end; Claude's words (thinking and writing) 37%, app tools (chats, files sent) 17.4%, start-up reading 14.3%, tool search 13%, reading chat records 5.4%, renders 5.2%, small shell commands (listing, moving, copying) 5.1%, messages and reminders 1.3%, pictures 1%, page.py 0.4%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-31 422413e8 (auto): new writes 39.6%, carried history 24.8%, Claude's words 23.4%, start-up floor 12.3%. Biggest origins: Claude's words 37.3%, result: tool search 30.2%, result: other 16.1%. Leftover 0%
- 2026-12-31 2a07d681 (auto): new writes 34.8%, Claude's words 27.4%, carried history 20.9%, start-up floor 16.9%. Biggest origins: Claude's words 43.7%, result: other 26%, start-up floor 16.9%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 5% of the film (0.20% of a week over 2 chats: start 0.19, re-learning 0.01; 0.10% a chat; step-1 context re-read is 8% of a chat on average).
- 2026-12-31 422413e8: step-1 context 47k; first real work at step None (None% of a week); read before it: guides/kit-catalogue.md 8.2k, story/status.md 3.6k, guides/satire.md 2.7k, guides/job-packs.md 2.5k, guides/film-quality-rules.md 2.3k, notes/archive/power-crime-action.md 1.9k
- 2026-12-31 2a07d681: step-1 context 46k; first real work at step 4 (0.19% of a week); read before it: notes/ledger/sam/ubhdnw2w.md 1.4k
