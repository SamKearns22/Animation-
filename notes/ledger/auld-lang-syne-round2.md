# Ledger: auld-lang-syne-round2

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 2.1%; 3 chats, 0 rounds, 1 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-31 | 6c7af8bf | est | opus | auto |  | 1.15 |  | 1 | 0 |
| 2026-12-31 | 0ea478e5 | est | opus | auto |  | 0.26 |  | 0 | 0 |
| 2026-12-31 | 19d9102d | est | opus | auto |  | 0.69 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-31 6c7af8bf (auto): 41 steps, history 211k at the end; Claude's words (thinking and writing) 39.1%, tool search 18%, start-up reading 14.7%, renders 8.7%, app tools (chats, files sent) 5.8%, reading notes 4.1%, page.py 3.2%, reading chat records 1.8%, pictures 1.6%, messages and reminders 1%, whole-file .py read 0.9%, small shell commands (listing, moving, copying) 0.6%, reading kit code 0.4%, tool lookups 0.1%
- 2026-12-31 0ea478e5 (auto): 11 steps, history 99k at the end; start-up reading 36.9%, Claude's words (thinking and writing) 24.2%, tool search 21.9%, pictures 6.9%, whole-file .py read 3.6%, routine 2.7%, messages and reminders 1.6%, renders 1%, tool lookups 0.7%, app tools (chats, files sent) 0.5%
- 2026-12-31 19d9102d (auto): 24 steps, history 169k at the end; Claude's words (thinking and writing) 31.9%, tool search 28.5%, start-up reading 23.2%, pictures 8.8%, renders 3.8%, page.py 1%, reading notes 1%, app tools (chats, files sent) 0.8%, messages and reminders 0.8%, small shell commands (listing, moving, copying) 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-31 6c7af8bf (auto): new writes 31.2%, Claude's words 29.3%, carried history 21.3%, start-up floor 18.2%. Biggest origins: Claude's words 48.2%, start-up floor 18.2%, result: tool search 14.3%. Leftover 0%
- 2026-12-31 0ea478e5 (auto): new writes 41.7%, start-up floor 35.8%, Claude's words 16.3%, carried history 6.2%. Biggest origins: start-up floor 35.8%, Claude's words 23.5%, result: tool search 23.1%. Leftover 0%
- 2026-12-31 19d9102d (auto): new writes 37.9%, start-up floor 25.2%, Claude's words 22.9%, carried history 14%. Biggest origins: Claude's words 34.6%, result: tool search 25.8%, start-up floor 25.2%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 30% of the film (0.63% of a week over 3 chats: start 0.62, re-learning 0.01; 0.21% a chat; step-1 context re-read is 10% of a chat on average).
- 2026-12-31 6c7af8bf: step-1 context 47k; first real work at step 4 (0.19% of a week); read before it: notes/auld-lang-syne-parts.md 2.4k, notes/auld-lang-syne.md 2.3k, notes/auld-lang-syne-handover.md 2.3k, source/auld_lang_syne.py 2.2k, notes/auld-lang-syne-scenes.md 1.8k, notes/auld-lang-syne-beats.md 1.8k
- 2026-12-31 0ea478e5: step-1 context 50k; first real work at step 4 (0.15% of a week); read before it: notes/auld-lang-syne-round2.md 2.4k, notes/auld-lang-syne-trump.md 2.4k, notes/auld-lang-syne-pics/trump-group.jpg 1.6k, source/blocks_epstein.py 1.4k, source/blocks_flat.py 1.1k, source/data/../../references/faces/trump/trace.py 1.1k
- 2026-12-31 19d9102d: step-1 context 50k; first real work at step 6 (0.28% of a week); read before it: source/film_plan.py 3.7k, notes/auld-lang-syne-round2.md 3.6k, source/blocks_auld_blessed.py 2.7k, source/blocks_poses.py 2.4k, notes/auld-lang-syne-blessed.md 1.9k, /tmp/w/bl.jpg 1.6k
