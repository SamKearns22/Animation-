# Ledger: auld-lang-syne-parts

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 4.93%; 3 chats, 0 rounds, 2 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-31 | 422413e8 | est | opus | auto |  | 1.33 |  | 2 | 0 |
| 2026-12-31 | ff0ede74 | est | opus | auto |  | 1.9 |  | 0 | 0 |
| 2026-12-31 | 1ab7c64d | est | opus | auto |  | 1.7 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-31 422413e8 (auto): 41 steps, history 289k at the end; Claude's words (thinking and writing) 37%, tool search 26%, start-up reading 12.2%, reading chat records 11.3%, app tools (chats, files sent) 6.5%, renders 3.2%, pictures 2%, messages and reminders 0.5%, page.py 0.4%, small shell commands (listing, moving, copying) 0.4%, reading notes 0.3%, whole-file .py read 0.2%
- 2026-12-31 ff0ede74 (auto): 54 steps, history 358k at the end; Claude's words (thinking and writing) 38.2%, tool search 27.6%, pictures 9.6%, start-up reading 9.4%, renders 8.1%, app tools (chats, files sent) 2.5%, page.py 1.9%, messages and reminders 0.7%, running checks and tools 0.6%, whole-file .py read 0.5%, small shell commands (listing, moving, copying) 0.4%, reading chat records 0.3%, start-up and handover tools 0.2%, reading kit code 0.1%
- 2026-12-31 1ab7c64d (auto): 57 steps, history 328k at the end; Claude's words (thinking and writing) 38.3%, tool search 24.4%, start-up reading 13.4%, renders 9.3%, pictures 7.4%, reading notes 1.9%, running checks and tools 1.4%, page.py 1.2%, messages and reminders 1%, app tools (chats, files sent) 0.9%, reading chat records 0.4%, small shell commands (listing, moving, copying) 0.2%, reading kit code 0.2%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-31 422413e8 (auto): new writes 39.6%, carried history 24.8%, Claude's words 23.4%, start-up floor 12.3%. Biggest origins: Claude's words 37.3%, result: tool search 30.2%, result: other 16.1%. Leftover 0%
- 2026-12-31 ff0ede74 (auto): new writes 35.1%, Claude's words 27.5%, carried history 26.2%, start-up floor 11.2%. Biggest origins: Claude's words 45.3%, result: tool search 24%, start-up floor 11.2%. Leftover 0%
- 2026-12-31 1ab7c64d (auto): new writes 35.7%, carried history 28.9%, Claude's words 22.3%, start-up floor 13%. Biggest origins: Claude's words 37.1%, result: tool search 29.5%, start-up floor 13%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 28% of the film (1.38% of a week over 3 chats: start 1.27, re-learning 0.11; 0.46% a chat; step-1 context re-read is 8% of a chat on average).
- 2026-12-31 422413e8: step-1 context 47k; first real work at step None (None% of a week); read before it: guides/kit-catalogue.md 8.2k, story/status.md 3.6k, guides/satire.md 2.7k, guides/job-packs.md 2.5k, guides/film-quality-rules.md 2.3k, notes/archive/power-crime-action.md 1.9k
- 2026-12-31 ff0ede74: step-1 context 50k; first real work at step 22 (0.79% of a week); read before it: source/blocks_flat.py 7.6k, /tmp/ref/cmp.png 4.8k, source/blocks_people.py 3.6k, source/blocks_face.py 3k, source/blocks_uniforms.py 3.2k, source/blocks_beard.py 3.1k
- 2026-12-31 1ab7c64d: step-1 context 50k; first real work at step 18 (0.48% of a week); read before it: source/blocks_face.py 7.4k, notes/auld-lang-syne-parts.md 3.8k, source/blocks_folk.py 2.4k, source/blocks_uniforms.py 2.2k, story/archive.md 2k, /tmp/w/p5.jpg 1.6k
