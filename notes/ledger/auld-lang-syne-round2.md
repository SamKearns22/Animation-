# Ledger: auld-lang-syne-round2

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 18.06%; 9 chats, 0 rounds, 17 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-31 | 6c7af8bf | est | opus | auto |  | 4.65 |  | 3 | 0 |
| 2026-12-31 | 0ea478e5 | est | opus | auto |  | 1.08 |  | 1 | 0 |
| 2026-12-31 | 19d9102d | est | opus | auto |  | 1.69 |  | 2 | 0 |
| 2026-12-31 | c64089ea | est | opus | auto |  | 1.76 |  | 1 | 0 |
| 2026-12-31 | fe85aac9 | est | opus | auto |  | 1.86 |  | 1 | 0 |
| 2026-12-31 | 0b0ecc77 | est | sonnet | auto |  | 2.33 |  | 3 | 0 |
| 2026-12-31 | 426445ef | est | opus | auto |  | 1.23 |  | 3 | 0 |
| 2026-12-31 | 26997ce1 | est | opus | auto |  | 2.54 |  | 3 | 0 |
| 2026-12-31 | 40ccccbd | est | opus | auto |  | 0.92 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-31 6c7af8bf (auto): 225 steps, history 240k at the end; Claude's words (thinking and writing) 37.7%, start-up reading 18.8%, tool search 11%, app tools (chats, files sent) 10.3%, pictures 6%, messages and reminders 5.3%, reading chat records 3.5%, renders 3.4%, reading notes 2%, page.py 0.8%, whole-file .py read 0.5%, small shell commands (listing, moving, copying) 0.4%, tool lookups 0.2%, reading kit code 0.1%
- 2026-12-31 0ea478e5 (auto): 68 steps, history 200k at the end; Claude's words (thinking and writing) 30%, start-up reading 22.8%, tool search 19.2%, pictures 10.6%, messages and reminders 9.9%, app tools (chats, files sent) 2.6%, whole-file .py read 1.7%, routine 1.1%, reading chat records 0.9%, renders 0.6%, small shell commands (listing, moving, copying) 0.4%, tool lookups 0.2%, running checks and tools 0.2%
- 2026-12-31 19d9102d (auto): 77 steps, history 269k at the end; Claude's words (thinking and writing) 34.2%, tool search 22%, start-up reading 18.9%, pictures 10.3%, messages and reminders 5.9%, renders 4.1%, app tools (chats, files sent) 2.3%, reading notes 0.7%, small shell commands (listing, moving, copying) 0.7%, page.py 0.6%, tool lookups 0.1%, git and saving 0.1%, running checks and tools 0.1%
- 2026-12-31 c64089ea (auto): 65 steps, history 299k at the end; Claude's words (thinking and writing) 36.2%, tool search 19.3%, start-up reading 15.8%, pictures 9.4%, renders 7.9%, messages and reminders 4.9%, app tools (chats, files sent) 3%, routine 1.3%, running checks and tools 1.1%, page.py 0.6%, reading notes 0.5%, tool lookups 0.2%
- 2026-12-31 fe85aac9 (auto): 82 steps, history 295k at the end; Claude's words (thinking and writing) 34.9%, tool search 22.7%, start-up reading 17.5%, pictures 10.2%, messages and reminders 7.3%, app tools (chats, files sent) 2.2%, renders 2.1%, routine 0.8%, page.py 0.7%, reading chat records 0.5%, whole-file .py read 0.4%, small shell commands (listing, moving, copying) 0.3%, start-up and handover tools 0.2%, tool lookups 0.1%
- 2026-12-31 0b0ecc77 (auto): 81 steps, history 269k at the end; Claude's words (thinking and writing) 37.7%, renders 13%, memory lapses (re-paying for the whole chat after a gap) 10.4%, start-up reading 10%, pictures 9.8%, tool search 8.8%, messages and reminders 4.8%, app tools (chats, files sent) 1.4%, small shell commands (listing, moving, copying) 1.1%, routine 1%, reading notes 1%, page.py 0.4%, reading chat records 0.4%, running checks and tools 0.1%
- 2026-12-31 426445ef (auto): 61 steps, history 223k at the end; Claude's words (thinking and writing) 35.5%, start-up reading 18%, tool search 13.7%, pictures 12.4%, renders 9.1%, messages and reminders 6.2%, app tools (chats, files sent) 2.9%, routine 2%, reading kit code 0.1%
- 2026-12-31 26997ce1 (auto): 79 steps, history 94k at the end; Claude's words (thinking and writing) 36.7%, tool search 18.6%, start-up reading 16.4%, pictures 9.6%, renders 4.7%, messages and reminders 4.7%, app tools (chats, files sent) 3.1%, running checks and tools 1.4%, routine 1.3%, small shell commands (listing, moving, copying) 1.1%, reading notes 1%, page.py 0.7%, whole-file .py read 0.5%
- 2026-12-31 40ccccbd (auto): 52 steps, history 180k at the end; Claude's words (thinking and writing) 32.9%, tool search 27.4%, start-up reading 20.7%, pictures 9%, messages and reminders 3.6%, renders 2.2%, app tools (chats, files sent) 1.4%, whole-file .py read 1.3%, routine 1.1%, reading notes 0.4%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-31 6c7af8bf (auto): carried history 43%, new writes 23.2%, start-up floor 17.7%, Claude's words 16.2%. Biggest origins: Claude's words 35.5%, result: other 18.2%, start-up floor 17.7%. Leftover 0%
- 2026-12-31 0ea478e5 (auto): new writes 30.2%, carried history 28.9%, start-up floor 23.1%, Claude's words 17.8%. Biggest origins: Claude's words 30.4%, start-up floor 23.1%, result: tool search 17.3%. Leftover 0%
- 2026-12-31 19d9102d (auto): carried history 34.1%, new writes 28.2%, start-up floor 18.9%, Claude's words 18.7%. Biggest origins: Claude's words 34.2%, result: tool search 23.9%, start-up floor 18.9%. Leftover 0%
- 2026-12-31 c64089ea (auto): carried history 31.3%, new writes 30.7%, Claude's words 21.7%, start-up floor 16.3%. Biggest origins: Claude's words 37.4%, result: tool search 25.5%, start-up floor 16.3%. Leftover 0%
- 2026-12-31 fe85aac9 (auto): carried history 33.9%, new writes 28.3%, Claude's words 19.9%, start-up floor 17.9%. Biggest origins: Claude's words 35.7%, result: tool search 22.3%, start-up floor 17.9%. Leftover 0%
- 2026-12-31 0b0ecc77 (auto): new writes 35.1%, carried history 29.4%, Claude's words 23.5%, start-up floor 12%. Biggest origins: Claude's words 45.2%, cache re-write 12.5%, result: pictures 12.1%. Leftover 0%
- 2026-12-31 426445ef (auto): new writes 30.6%, carried history 29.1%, Claude's words 21.5%, start-up floor 18.8%. Biggest origins: Claude's words 37.1%, start-up floor 18.8%, result: pictures 17.6%. Leftover 0%
- 2026-12-31 26997ce1 (auto): carried history 29.8%, new writes 27.1%, Claude's words 24%, start-up floor 19.1%. Biggest origins: Claude's words 42.8%, start-up floor 19.1%, result: tool search 16.3%. Leftover 0%
- 2026-12-31 40ccccbd (auto): new writes 31%, carried history 25.7%, start-up floor 22.4%, Claude's words 21%. Biggest origins: Claude's words 35.7%, result: tool search 23.3%, start-up floor 22.4%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 13% of the film (2.41% of a week over 9 chats: start 2.23, re-learning 0.18; 0.27% a chat; step-1 context re-read is 12% of a chat on average).
- 2026-12-31 6c7af8bf: step-1 context 47k; first real work at step 4 (0.19% of a week); read before it: notes/auld-lang-syne-parts.md 2.4k, notes/auld-lang-syne.md 2.3k, notes/auld-lang-syne-handover.md 2.3k, source/auld_lang_syne.py 2.2k, notes/auld-lang-syne-scenes.md 1.8k, notes/auld-lang-syne-beats.md 1.8k
- 2026-12-31 0ea478e5: step-1 context 50k; first real work at step 4 (0.15% of a week); read before it: notes/auld-lang-syne-round2.md 2.4k, notes/auld-lang-syne-trump.md 2.4k, notes/auld-lang-syne-pics/trump-group.jpg 1.6k, source/blocks_epstein.py 1.4k, source/blocks_flat.py 1.1k, source/data/../../references/faces/trump/trace.py 1.1k
- 2026-12-31 19d9102d: step-1 context 50k; first real work at step 6 (0.28% of a week); read before it: source/film_plan.py 3.7k, notes/auld-lang-syne-round2.md 3.6k, source/blocks_auld_blessed.py 2.7k, source/blocks_poses.py 2.4k, notes/auld-lang-syne-blessed.md 1.9k, /tmp/w/bl.jpg 1.6k
- 2026-12-31 c64089ea: step-1 context 50k; first real work at step 3 (0.16% of a week); read before it: source/blocks_auld_hutt.py 10k, notes/auld-lang-syne-round2.md 3.7k, notes/auld-lang-syne-pics/hutt-group.jpg 1.6k, notes/auld-lang-syne-hutt.md 1.5k, source/places_auld_hutt.py 1.2k, source/auld_hutt.py 0.8k
- 2026-12-31 fe85aac9: step-1 context 50k; first real work at step 8 (0.3% of a week); read before it: source/film_plan.py 8.4k, source/blocks_auld_kyiv.py 5.4k, notes/auld-lang-syne-round2.md 3.6k, source/places_auld_kyiv.py 2k, /tmp/k/old.jpg 1.6k, source/actingset.py 1.6k
- 2026-12-31 0b0ecc77: step-1 context 50k; first real work at step 7 (0.4% of a week); read before it: notes/auld-lang-syne-round2.md 3.5k, guides/satire.md 3.3k, source/fireworks.py 2.1k, source/world.py 1.7k, /tmp/w/dam.png 1.6k, /tmp/claude-limits/sheet.jpg 1.6k
- 2026-12-31 426445ef: step-1 context 50k; first real work at step 6 (0.21% of a week); read before it: notes/auld-lang-syne-musk.md 4.4k, source/film_plan.py 4k, source/places_auld_musk.py 1.7k, /tmp/w/halo.jpg 1.6k, /tmp/claude-limits/sheet.jpg 1.6k, /tmp/claude-limits/sheet2.jpg 1.6k
- 2026-12-31 26997ce1: step-1 context 50k; first real work at step 7 (0.33% of a week); read before it: source/film_plan.py 5.4k, source/blocks_auld_boats.py 3.8k, story/auld_boats-plan.txt 3.1k, source/places_sea.py 2.9k, story/auld_boats-places.txt 2.6k, notes/auld-lang-syne-round2.md 2.1k
- 2026-12-31 40ccccbd: step-1 context 50k; first real work at step 5 (0.21% of a week); read before it: source/film_plan.py 5.6k, source/places_auld_binface.py 3.7k, notes/auld-lang-syne-round2.md 3.6k, source/fireworks.py 1.8k, /tmp/old.jpg 1.6k, story/auld_binface-places.txt 0.7k
