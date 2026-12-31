# Ledger: auld-lang-syne-handover

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 1.96%; 3 chats, 0 rounds, 6 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-31 | 3cbff014 | est | opus | auto |  | 0.76 |  | 6 | 0 |
| 2026-12-31 | cdb7c928 | est | opus | auto |  | 0.46 |  | 0 | 0 |
| 2026-12-31 | edb7e4d0 | est | opus | auto |  | 0.74 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-31 3cbff014 (auto): 45 steps, history 167k at the end; Claude's words (thinking and writing) 35.6%, tool search 17.3%, start-up reading 16.6%, app tools (chats, files sent) 9.9%, reading chat records 6.4%, pictures 4.6%, reading notes 4.6%, renders 2.6%, messages and reminders 1.1%, small shell commands (listing, moving, copying) 0.7%, page.py 0.5%, whole-file .py read 0.2%, tool lookups 0.1%
- 2026-12-31 cdb7c928 (auto): 30 steps, history 116k at the end; Claude's words (thinking and writing) 34.3%, tool search 25.4%, start-up reading 18.1%, pictures 9%, renders 6.3%, reading chat records 2.3%, messages and reminders 2%, app tools (chats, files sent) 1.6%, page.py 0.8%, small shell commands (listing, moving, copying) 0.2%
- 2026-12-31 edb7e4d0 (auto): 27 steps, history 177k at the end; Claude's words (thinking and writing) 36%, tool search 35.5%, pictures 11.1%, start-up reading 9.1%, renders 3.3%, page.py 1.6%, messages and reminders 1.2%, reading chat records 1%, small shell commands (listing, moving, copying) 0.7%, app tools (chats, files sent) 0.6%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-31 3cbff014 (auto): new writes 38%, carried history 26.9%, Claude's words 19.9%, start-up floor 15.1%. Biggest origins: Claude's words 32.4%, result: tool search 23.7%, result: other 20.9%. Leftover 0%
- 2026-12-31 cdb7c928 (auto): new writes 38.4%, Claude's words 24.5%, start-up floor 19.9%, carried history 17.2%. Biggest origins: Claude's words 37.8%, result: tool search 23.8%, start-up floor 19.9%. Leftover 0%
- 2026-12-31 edb7e4d0 (auto): new writes 41.9%, Claude's words 29.7%, carried history 16.9%, start-up floor 11.5%. Biggest origins: Claude's words 45.8%, result: tool search 24.7%, start-up floor 11.5%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 57% of the film (1.12% of a week over 3 chats: start 1.11, re-learning 0.01; 0.37% a chat; step-1 context re-read is 10% of a chat on average).
- 2026-12-31 3cbff014: step-1 context 34k; first real work at step 41 (0.69% of a week); read before it: notes/auld-lang-syne-parts.md 4.3k, notes/auld-lang-syne-blessed.md 3.3k, notes/auld-lang-syne-scenes.md 2.7k, .claude/hooks/chainguard.py 2.5k, notes/auld-lang-syne.md 2k, notes/auld-lang-syne-handover.md 1.4k
- 2026-12-31 cdb7c928: step-1 context 36k; first real work at step 5 (0.11% of a week); read before it: source/blocks_auld_hutt.py 2.8k, notes/auld-lang-syne-pics/hutt-wip-group.jpg 1.6k, notes/auld-lang-syne-hutt.md 1.1k, source/auld_hutt.py 1k, notes/auld-lang-syne-beats.md 0.7k, story/auld_hutt-plan.txt 0.4k
- 2026-12-31 edb7e4d0: step-1 context 36k; first real work at step 8 (0.31% of a week); read before it: source/toys.py 5.6k, source/film_plan.py 3.8k, notes/auld-lang-syne-scenes.md 3k, source/blocks_flat.py 2.2k, source/auld_trump.py 1.8k, notes/auld-lang-syne-pics/trump-waist.jpg 1.6k
