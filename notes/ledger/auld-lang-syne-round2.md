# Ledger: auld-lang-syne-round2

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 9.88%; 7 chats, 0 rounds, 8 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-31 | 6c7af8bf | est | opus | auto |  | 2.89 |  | 1 | 0 |
| 2026-12-31 | 0ea478e5 | est | opus | auto |  | 0.56 |  | 0 | 0 |
| 2026-12-31 | 19d9102d | est | opus | auto |  | 1.69 |  | 2 | 0 |
| 2026-12-31 | c64089ea | est | opus | auto |  | 1.42 |  | 0 | 0 |
| 2026-12-31 | fe85aac9 | est | opus | auto |  | 0.94 |  | 0 | 0 |
| 2026-12-31 | 0b0ecc77 | est | opus | auto |  | 1.4 |  | 3 | 0 |
| 2026-12-31 | 426445ef | est | opus | auto |  | 0.98 |  | 2 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-31 6c7af8bf (auto): 125 steps, history 350k at the end; Claude's words (thinking and writing) 41.5%, start-up reading 16.3%, tool search 12.5%, app tools (chats, files sent) 7.7%, pictures 4.9%, renders 4.8%, messages and reminders 4.5%, reading notes 3%, reading chat records 2.1%, page.py 1.3%, whole-file .py read 0.7%, small shell commands (listing, moving, copying) 0.4%, reading kit code 0.2%
- 2026-12-31 0ea478e5 (auto): 39 steps, history 131k at the end; start-up reading 31.5%, Claude's words (thinking and writing) 27.5%, tool search 18.5%, pictures 10.1%, messages and reminders 4.1%, whole-file .py read 2.4%, routine 2%, app tools (chats, files sent) 2%, renders 1%, small shell commands (listing, moving, copying) 0.5%, tool lookups 0.3%
- 2026-12-31 19d9102d (auto): 77 steps, history 269k at the end; Claude's words (thinking and writing) 34.2%, tool search 22%, start-up reading 18.9%, pictures 10.3%, messages and reminders 5.9%, renders 4.1%, app tools (chats, files sent) 2.3%, reading notes 0.7%, small shell commands (listing, moving, copying) 0.7%, page.py 0.6%, tool lookups 0.1%, git and saving 0.1%, running checks and tools 0.1%
- 2026-12-31 c64089ea (auto): 52 steps, history 269k at the end; Claude's words (thinking and writing) 34.9%, tool search 21.2%, start-up reading 17.3%, pictures 8.4%, renders 8.2%, messages and reminders 4.4%, app tools (chats, files sent) 2.1%, running checks and tools 1.2%, routine 1.1%, page.py 0.5%, reading notes 0.5%, tool lookups 0.2%
- 2026-12-31 fe85aac9 (auto): 42 steps, history 201k at the end; Claude's words (thinking and writing) 30.2%, tool search 23.5%, start-up reading 23.3%, pictures 8%, messages and reminders 6.7%, renders 3.2%, app tools (chats, files sent) 1.4%, routine 1.3%, page.py 1.2%, whole-file .py read 0.6%, start-up and handover tools 0.2%, tool lookups 0.1%, small shell commands (listing, moving, copying) 0.1%
- 2026-12-31 0b0ecc77 (auto): 47 steps, history 247k at the end; Claude's words (thinking and writing) 39.9%, renders 20.5%, pictures 10.3%, start-up reading 9.8%, tool search 9.6%, messages and reminders 4%, small shell commands (listing, moving, copying) 1.7%, routine 1.5%, reading notes 1.2%, app tools (chats, files sent) 1.1%, page.py 0.5%, running checks and tools 0.1%
- 2026-12-31 426445ef (auto): 46 steps, history 205k at the end; Claude's words (thinking and writing) 34.8%, start-up reading 17.9%, tool search 13.9%, pictures 12.5%, renders 11%, messages and reminders 5.4%, app tools (chats, files sent) 2.6%, routine 1.9%, reading kit code 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-31 6c7af8bf (auto): carried history 45.9%, new writes 22.9%, Claude's words 16.4%, start-up floor 14.8%. Biggest origins: Claude's words 37.6%, result: other 15.6%, start-up floor 14.8%. Leftover 0%
- 2026-12-31 0ea478e5 (auto): new writes 31.9%, start-up floor 30.5%, carried history 21.2%, Claude's words 16.5%. Biggest origins: start-up floor 30.5%, Claude's words 26.6%, result: tool search 19%. Leftover 0%
- 2026-12-31 19d9102d (auto): carried history 34.1%, new writes 28.2%, start-up floor 18.9%, Claude's words 18.7%. Biggest origins: Claude's words 34.2%, result: tool search 23.9%, start-up floor 18.9%. Leftover 0%
- 2026-12-31 c64089ea (auto): new writes 33.6%, carried history 27.4%, Claude's words 21.4%, start-up floor 17.7%. Biggest origins: Claude's words 35.7%, result: tool search 27.3%, start-up floor 17.7%. Leftover 0%
- 2026-12-31 fe85aac9 (auto): new writes 35.1%, start-up floor 23.8%, carried history 22.2%, Claude's words 18.9%. Biggest origins: Claude's words 30.8%, start-up floor 23.8%, result: tool search 23.7%. Leftover 0%
- 2026-12-31 0b0ecc77 (auto): Claude's words 33.3%, new writes 30.8%, carried history 22.1%, start-up floor 13.7%. Biggest origins: Claude's words 55.8%, start-up floor 13.7%, result: pictures 11.9%. Leftover 0%
- 2026-12-31 426445ef (auto): new writes 34.5%, Claude's words 23.3%, carried history 22.9%, start-up floor 19.4%. Biggest origins: Claude's words 37.7%, start-up floor 19.4%, result: pictures 16.7%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 18% of the film (1.77% of a week over 7 chats: start 1.69, re-learning 0.08; 0.25% a chat; step-1 context re-read is 12% of a chat on average).
- 2026-12-31 6c7af8bf: step-1 context 47k; first real work at step 4 (0.19% of a week); read before it: notes/auld-lang-syne-parts.md 2.4k, notes/auld-lang-syne.md 2.3k, notes/auld-lang-syne-handover.md 2.3k, source/auld_lang_syne.py 2.2k, notes/auld-lang-syne-scenes.md 1.8k, notes/auld-lang-syne-beats.md 1.8k
- 2026-12-31 0ea478e5: step-1 context 50k; first real work at step 4 (0.15% of a week); read before it: notes/auld-lang-syne-round2.md 2.4k, notes/auld-lang-syne-trump.md 2.4k, notes/auld-lang-syne-pics/trump-group.jpg 1.6k, source/blocks_epstein.py 1.4k, source/blocks_flat.py 1.1k, source/data/../../references/faces/trump/trace.py 1.1k
- 2026-12-31 19d9102d: step-1 context 50k; first real work at step 6 (0.28% of a week); read before it: source/film_plan.py 3.7k, notes/auld-lang-syne-round2.md 3.6k, source/blocks_auld_blessed.py 2.7k, source/blocks_poses.py 2.4k, notes/auld-lang-syne-blessed.md 1.9k, /tmp/w/bl.jpg 1.6k
- 2026-12-31 c64089ea: step-1 context 50k; first real work at step 3 (0.16% of a week); read before it: source/blocks_auld_hutt.py 10k, notes/auld-lang-syne-round2.md 3.7k, notes/auld-lang-syne-pics/hutt-group.jpg 1.6k, notes/auld-lang-syne-hutt.md 1.5k, source/places_auld_hutt.py 1.2k, source/auld_hutt.py 0.8k
- 2026-12-31 fe85aac9: step-1 context 50k; first real work at step 8 (0.3% of a week); read before it: source/film_plan.py 8.4k, source/blocks_auld_kyiv.py 5.4k, notes/auld-lang-syne-round2.md 3.6k, source/places_auld_kyiv.py 2k, /tmp/k/old.jpg 1.6k, source/actingset.py 1.6k
- 2026-12-31 0b0ecc77: step-1 context 50k; first real work at step 7 (0.4% of a week); read before it: notes/auld-lang-syne-round2.md 3.5k, guides/satire.md 3.3k, source/fireworks.py 2.1k, source/world.py 1.7k, /tmp/w/dam.png 1.6k, /tmp/claude-limits/sheet.jpg 1.6k
- 2026-12-31 426445ef: step-1 context 50k; first real work at step 6 (0.21% of a week); read before it: notes/auld-lang-syne-musk.md 4.4k, source/film_plan.py 4k, source/places_auld_musk.py 1.7k, /tmp/w/halo.jpg 1.6k, /tmp/claude-limits/sheet.jpg 1.6k, /tmp/claude-limits/sheet2.jpg 1.6k
