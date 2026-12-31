# Ledger: auld-lang-syne-round2

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 6.73%; 7 chats, 0 rounds, 3 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-31 | 6c7af8bf | est | opus | auto |  | 2.01 |  | 1 | 0 |
| 2026-12-31 | 0ea478e5 | est | opus | auto |  | 0.26 |  | 0 | 0 |
| 2026-12-31 | 19d9102d | est | opus | auto |  | 0.96 |  | 1 | 0 |
| 2026-12-31 | c64089ea | est | opus | auto |  | 1.08 |  | 0 | 0 |
| 2026-12-31 | fe85aac9 | est | opus | auto |  | 0.94 |  | 0 | 0 |
| 2026-12-31 | 0b0ecc77 | est | opus | auto |  | 0.92 |  | 1 | 0 |
| 2026-12-31 | 426445ef | est | opus | auto |  | 0.56 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-31 6c7af8bf (auto): 86 steps, history 289k at the end; Claude's words (thinking and writing) 41.5%, start-up reading 16.4%, tool search 14.7%, app tools (chats, files sent) 6.4%, renders 5.8%, pictures 3.9%, reading notes 3.4%, messages and reminders 2.6%, reading chat records 2%, page.py 1.9%, whole-file .py read 0.8%, small shell commands (listing, moving, copying) 0.5%, reading kit code 0.2%
- 2026-12-31 0ea478e5 (auto): 11 steps, history 99k at the end; start-up reading 36.9%, Claude's words (thinking and writing) 24.2%, tool search 21.9%, pictures 6.9%, whole-file .py read 3.6%, routine 2.7%, messages and reminders 1.6%, renders 1%, tool lookups 0.7%, app tools (chats, files sent) 0.5%
- 2026-12-31 19d9102d (auto): 41 steps, history 201k at the end; Claude's words (thinking and writing) 32.1%, tool search 24.7%, start-up reading 22.3%, pictures 8.2%, messages and reminders 4.8%, renders 3.9%, app tools (chats, files sent) 1.7%, reading notes 0.9%, page.py 0.8%, small shell commands (listing, moving, copying) 0.5%, tool lookups 0.1%
- 2026-12-31 c64089ea (auto): 41 steps, history 219k at the end; Claude's words (thinking and writing) 33.8%, tool search 24.2%, start-up reading 21.2%, renders 7.9%, pictures 6.3%, messages and reminders 1.8%, running checks and tools 1.4%, routine 1%, app tools (chats, files sent) 1%, page.py 0.6%, reading notes 0.6%, tool lookups 0.3%
- 2026-12-31 fe85aac9 (auto): 42 steps, history 201k at the end; Claude's words (thinking and writing) 30.2%, tool search 23.5%, start-up reading 23.3%, pictures 8%, messages and reminders 6.7%, renders 3.2%, app tools (chats, files sent) 1.4%, routine 1.3%, page.py 1.2%, whole-file .py read 0.6%, start-up and handover tools 0.2%, tool lookups 0.1%, small shell commands (listing, moving, copying) 0.1%
- 2026-12-31 0b0ecc77 (auto): 27 steps, history 198k at the end; Claude's words (thinking and writing) 37.4%, renders 25%, start-up reading 10%, tool search 8.5%, pictures 8.5%, messages and reminders 3.6%, small shell commands (listing, moving, copying) 2.3%, routine 1.8%, reading notes 1.4%, app tools (chats, files sent) 0.7%, page.py 0.6%, running checks and tools 0.1%
- 2026-12-31 426445ef (auto): 25 steps, history 148k at the end; Claude's words (thinking and writing) 32.8%, start-up reading 22.3%, tool search 16.5%, renders 14.4%, pictures 9.7%, routine 2.2%, messages and reminders 1.7%, app tools (chats, files sent) 0.4%, reading kit code 0.2%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-31 6c7af8bf (auto): carried history 37.2%, new writes 26.2%, Claude's words 20.4%, start-up floor 16.2%. Biggest origins: Claude's words 41%, start-up floor 16.2%, result: tool search 14.3%. Leftover 0%
- 2026-12-31 0ea478e5 (auto): new writes 41.7%, start-up floor 35.8%, Claude's words 16.3%, carried history 6.2%. Biggest origins: start-up floor 35.8%, Claude's words 23.5%, result: tool search 23.1%. Leftover 0%
- 2026-12-31 19d9102d (auto): new writes 34.4%, start-up floor 23%, carried history 22.5%, Claude's words 20.1%. Biggest origins: Claude's words 33.1%, result: tool search 24.5%, start-up floor 23%. Leftover 0%
- 2026-12-31 c64089ea (auto): new writes 34.2%, carried history 25.6%, start-up floor 20.5%, Claude's words 19.7%. Biggest origins: Claude's words 32.7%, result: tool search 31%, start-up floor 20.5%. Leftover 0%
- 2026-12-31 fe85aac9 (auto): new writes 35.1%, start-up floor 23.8%, carried history 22.2%, Claude's words 18.9%. Biggest origins: Claude's words 30.8%, start-up floor 23.8%, result: tool search 23.7%. Leftover 0%
- 2026-12-31 0b0ecc77 (auto): Claude's words 35.8%, new writes 35.4%, start-up floor 14.9%, carried history 13.9%. Biggest origins: Claude's words 55.8%, start-up floor 14.9%, result: pictures 9.9%. Leftover 0%
- 2026-12-31 426445ef (auto): new writes 38.2%, start-up floor 23.4%, Claude's words 22.4%, carried history 16%. Biggest origins: Claude's words 34.5%, start-up floor 23.4%, result: tool search 19.9%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 26% of the film (1.76% of a week over 7 chats: start 1.69, re-learning 0.07; 0.25% a chat; step-1 context re-read is 11% of a chat on average).
- 2026-12-31 6c7af8bf: step-1 context 47k; first real work at step 4 (0.19% of a week); read before it: notes/auld-lang-syne-parts.md 2.4k, notes/auld-lang-syne.md 2.3k, notes/auld-lang-syne-handover.md 2.3k, source/auld_lang_syne.py 2.2k, notes/auld-lang-syne-scenes.md 1.8k, notes/auld-lang-syne-beats.md 1.8k
- 2026-12-31 0ea478e5: step-1 context 50k; first real work at step 4 (0.15% of a week); read before it: notes/auld-lang-syne-round2.md 2.4k, notes/auld-lang-syne-trump.md 2.4k, notes/auld-lang-syne-pics/trump-group.jpg 1.6k, source/blocks_epstein.py 1.4k, source/blocks_flat.py 1.1k, source/data/../../references/faces/trump/trace.py 1.1k
- 2026-12-31 19d9102d: step-1 context 50k; first real work at step 6 (0.28% of a week); read before it: source/film_plan.py 3.7k, notes/auld-lang-syne-round2.md 3.6k, source/blocks_auld_blessed.py 2.7k, source/blocks_poses.py 2.4k, notes/auld-lang-syne-blessed.md 1.9k, /tmp/w/bl.jpg 1.6k
- 2026-12-31 c64089ea: step-1 context 50k; first real work at step 3 (0.16% of a week); read before it: source/blocks_auld_hutt.py 10k, notes/auld-lang-syne-round2.md 3.7k, notes/auld-lang-syne-pics/hutt-group.jpg 1.6k, notes/auld-lang-syne-hutt.md 1.5k, source/places_auld_hutt.py 1.2k, source/auld_hutt.py 0.8k
- 2026-12-31 fe85aac9: step-1 context 50k; first real work at step 8 (0.3% of a week); read before it: source/film_plan.py 8.4k, source/blocks_auld_kyiv.py 5.4k, notes/auld-lang-syne-round2.md 3.6k, source/places_auld_kyiv.py 2k, /tmp/k/old.jpg 1.6k, source/actingset.py 1.6k
- 2026-12-31 0b0ecc77: step-1 context 50k; first real work at step 7 (0.4% of a week); read before it: notes/auld-lang-syne-round2.md 3.5k, guides/satire.md 3.3k, source/fireworks.py 2.1k, source/world.py 1.7k, /tmp/w/dam.png 1.6k, /tmp/claude-limits/sheet.jpg 1.6k
- 2026-12-31 426445ef: step-1 context 50k; first real work at step 6 (0.21% of a week); read before it: notes/auld-lang-syne-musk.md 4.4k, source/film_plan.py 4k, source/places_auld_musk.py 1.7k, /tmp/w/halo.jpg 1.6k, /tmp/claude-limits/sheet.jpg 1.6k, /tmp/claude-limits/sheet2.jpg 1.6k
