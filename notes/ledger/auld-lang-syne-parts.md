# Ledger: auld-lang-syne-parts

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 4.93%; 3 chats, 0 rounds, 2 notes, 0 repeated.**
**Estimate ?% of a week; spent 16.63%; 9 chats, 0 rounds, 10 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-31 | 422413e8 | est | opus | auto |  | 1.33 |  | 2 | 0 |
| 2026-12-31 | ff0ede74 | est | opus | auto |  | 1.9 |  | 0 | 0 |
| 2026-12-31 | 1ab7c64d | est | opus | auto |  | 1.7 |  | 0 | 0 |
| 2026-12-31 | ed0ec857 | est | opus | auto |  | 2.12 |  | 0 | 0 |
| 2026-12-31 | 37fb4e7d | est | opus | auto |  | 1.76 |  | 0 | 0 |
| 2026-12-31 | 6127f65a | est | opus | auto |  | 1.9 |  | 0 | 0 |
| 2026-12-31 | 2bd7cdd1 | est | opus | auto |  | 1.95 |  | 0 | 0 |
| 2026-12-31 | 7190c07d | est | opus | auto |  | 1.57 |  | 0 | 0 |
| 2026-12-31 | 2a07d681 | est | opus | auto |  | 2.3 |  | 8 | 0 |
| 2026-12-31 | ef2a964e | est | opus | auto |  | 1.8 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-31 422413e8 (auto): 41 steps, history 289k at the end; Claude's words (thinking and writing) 37%, tool search 26%, start-up reading 12.2%, reading chat records 11.3%, app tools (chats, files sent) 6.5%, renders 3.2%, pictures 2%, messages and reminders 0.5%, page.py 0.4%, small shell commands (listing, moving, copying) 0.4%, reading notes 0.3%, whole-file .py read 0.2%
- 2026-12-31 ff0ede74 (auto): 54 steps, history 358k at the end; Claude's words (thinking and writing) 38.2%, tool search 27.6%, pictures 9.6%, start-up reading 9.4%, renders 8.1%, app tools (chats, files sent) 2.5%, page.py 1.9%, messages and reminders 0.7%, running checks and tools 0.6%, whole-file .py read 0.5%, small shell commands (listing, moving, copying) 0.4%, reading chat records 0.3%, start-up and handover tools 0.2%, reading kit code 0.1%
- 2026-12-31 1ab7c64d (auto): 57 steps, history 328k at the end; Claude's words (thinking and writing) 38.3%, tool search 24.4%, start-up reading 13.4%, renders 9.3%, pictures 7.4%, reading notes 1.9%, running checks and tools 1.4%, page.py 1.2%, messages and reminders 1%, app tools (chats, files sent) 0.9%, reading chat records 0.4%, small shell commands (listing, moving, copying) 0.2%, reading kit code 0.2%
- 2026-12-31 ed0ec857 (auto): 59 steps, history 154k at the end; Claude's words (thinking and writing) 36.2%, tool search 32.9%, start-up reading 13.8%, renders 5.5%, pictures 5.5%, app tools (chats, files sent) 1.4%, reading notes 1.2%, small shell commands (listing, moving, copying) 1%, reading guides 0.9%, page.py 0.7%, messages and reminders 0.6%, reading chat records 0.3%
- 2026-12-31 37fb4e7d (auto): 51 steps, history 349k at the end; Claude's words (thinking and writing) 39.1%, tool search 31.1%, start-up reading 10.7%, pictures 8.8%, renders 4.3%, app tools (chats, files sent) 2.3%, messages and reminders 1%, whole-file .py read 0.8%, small shell commands (listing, moving, copying) 0.5%, running checks and tools 0.5%, reading chat records 0.3%, page.py 0.2%, start-up and handover tools 0.2%
- 2026-12-31 6127f65a (auto): 58 steps, history 352k at the end; Claude's words (thinking and writing) 37.8%, tool search 31.9%, renders 11.4%, start-up reading 10.3%, pictures 5.4%, app tools (chats, files sent) 1.8%, messages and reminders 0.7%, reading chat records 0.3%, small shell commands (listing, moving, copying) 0.3%
- 2026-12-31 2bd7cdd1 (auto): 49 steps, history 62k at the end; Claude's words (thinking and writing) 37%, tool search 31.5%, start-up reading 14.1%, pictures 5%, app tools (chats, files sent) 4.8%, renders 3.9%, reading notes 1%, small shell commands (listing, moving, copying) 0.9%, messages and reminders 0.5%, page.py 0.4%, running checks and tools 0.4%, reading chat records 0.3%, whole-file .py read 0.1%
- 2026-12-31 7190c07d (auto): 50 steps, history 305k at the end; Claude's words (thinking and writing) 37.5%, tool search 29%, renders 12.8%, start-up reading 11.1%, pictures 5.3%, running checks and tools 1.2%, page.py 1.1%, messages and reminders 0.9%, reading chat records 0.6%, start-up and handover tools 0.2%, small shell commands (listing, moving, copying) 0.2%, reading kit code 0.1%, app tools (chats, files sent) 0.1%
- 2026-12-31 2a07d681 (auto): 76 steps, history 155k at the end; Claude's words (thinking and writing) 37%, app tools (chats, files sent) 17.4%, start-up reading 14.3%, tool search 13%, reading chat records 5.4%, renders 5.2%, small shell commands (listing, moving, copying) 5.1%, messages and reminders 1.3%, pictures 1%, page.py 0.4%
- 2026-12-31 ef2a964e (auto): 52 steps, history 347k at the end; Claude's words (thinking and writing) 38.7%, tool search 30.2%, start-up reading 10.7%, renders 8.4%, pictures 4.3%, app tools (chats, files sent) 2.9%, small shell commands (listing, moving, copying) 1.6%, page.py 1.3%, reading chat records 0.8%, messages and reminders 0.7%, whole-file .py read 0.5%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-31 422413e8 (auto): new writes 39.6%, carried history 24.8%, Claude's words 23.4%, start-up floor 12.3%. Biggest origins: Claude's words 37.3%, result: tool search 30.2%, result: other 16.1%. Leftover 0%
- 2026-12-31 ff0ede74 (auto): new writes 35.1%, Claude's words 27.5%, carried history 26.2%, start-up floor 11.2%. Biggest origins: Claude's words 45.3%, result: tool search 24%, start-up floor 11.2%. Leftover 0%
- 2026-12-31 1ab7c64d (auto): new writes 35.7%, carried history 28.9%, Claude's words 22.3%, start-up floor 13%. Biggest origins: Claude's words 37.1%, result: tool search 29.5%, start-up floor 13%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 28% of the film (1.38% of a week over 3 chats: start 1.27, re-learning 0.11; 0.46% a chat; step-1 context re-read is 8% of a chat on average).
- 2026-12-31 422413e8: step-1 context 47k; first real work at step None (None% of a week); read before it: guides/kit-catalogue.md 8.2k, story/status.md 3.6k, guides/satire.md 2.7k, guides/job-packs.md 2.5k, guides/film-quality-rules.md 2.3k, notes/archive/power-crime-action.md 1.9k
- 2026-12-31 ff0ede74: step-1 context 50k; first real work at step 22 (0.79% of a week); read before it: source/blocks_flat.py 7.6k, /tmp/ref/cmp.png 4.8k, source/blocks_people.py 3.6k, source/blocks_face.py 3k, source/blocks_uniforms.py 3.2k, source/blocks_beard.py 3.1k
- 2026-12-31 1ab7c64d: step-1 context 50k; first real work at step 18 (0.48% of a week); read before it: source/blocks_face.py 7.4k, notes/auld-lang-syne-parts.md 3.8k, source/blocks_folk.py 2.4k, source/blocks_uniforms.py 2.2k, story/archive.md 2k, /tmp/w/p5.jpg 1.6k
- 2026-12-31 ed0ec857 (auto): new writes 42%, Claude's words 24.6%, carried history 19%, start-up floor 14.5%. Biggest origins: Claude's words 37.9%, result: tool search 31.9%, start-up floor 14.5%. Leftover 0%
- 2026-12-31 37fb4e7d (auto): new writes 36.7%, Claude's words 26%, carried history 25.7%, start-up floor 11.6%. Biggest origins: Claude's words 42.4%, result: tool search 24.8%, start-up floor 11.6%. Leftover 0%
- 2026-12-31 6127f65a (auto): new writes 34.7%, carried history 26.8%, Claude's words 26.7%, start-up floor 11.8%. Biggest origins: Claude's words 43.5%, result: tool search 32.1%, start-up floor 11.8%. Leftover 0%
- 2026-12-31 2bd7cdd1 (auto): new writes 35.7%, Claude's words 27.7%, carried history 20.3%, start-up floor 16.3%. Biggest origins: Claude's words 42.7%, result: tool search 22.9%, start-up floor 16.3%. Leftover 0%
- 2026-12-31 7190c07d (auto): new writes 35.4%, Claude's words 26.9%, carried history 24.9%, start-up floor 12.8%. Biggest origins: Claude's words 43.3%, result: tool search 30%, start-up floor 12.8%. Leftover 0%
- 2026-12-31 2a07d681 (auto): new writes 34.8%, Claude's words 27.4%, carried history 20.9%, start-up floor 16.9%. Biggest origins: Claude's words 43.7%, result: other 26%, start-up floor 16.9%. Leftover 0%
- 2026-12-31 ef2a964e (auto): new writes 36.1%, carried history 27.1%, Claude's words 25.3%, start-up floor 11.5%. Biggest origins: Claude's words 41.6%, result: tool search 31.2%, start-up floor 11.5%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 33% of the film (5.42% of a week over 9 chats: start 4.91, re-learning 0.51; 0.60% a chat; step-1 context re-read is 8% of a chat on average). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-31 422413e8: step-1 context 47k; first real work at step None (None% of a week); read before it: guides/kit-catalogue.md 8.2k, story/status.md 3.6k, guides/satire.md 2.7k, guides/job-packs.md 2.5k, guides/film-quality-rules.md 2.3k, notes/archive/power-crime-action.md 1.9k
- 2026-12-31 ff0ede74: step-1 context 50k; first real work at step 22 (0.79% of a week); read before it: source/blocks_flat.py 7.6k, /tmp/ref/cmp.png 4.8k, source/blocks_people.py 3.6k, source/blocks_face.py 3k, source/blocks_uniforms.py 3.2k, source/blocks_beard.py 3.1k
- 2026-12-31 ed0ec857: step-1 context 50k; first real work at step 22 (0.89% of a week); read before it: source/blocks_flat.py 12.3k, source/blocks_face.py 6.6k, source/blocks_people.py 7.3k, guides/satire.md 4.5k, source/blocks_dd_c.py 4.3k, notes/auld-lang-syne-parts.md 3.8k
- 2026-12-31 37fb4e7d: step-1 context 50k; first real work at step 19 (0.61% of a week); read before it: source/blocks_face.py 4.4k, notes/auld-lang-syne-parts.md 3.8k, source/blocks_hegseth.py 2.9k, notes/archive/midterminal.md 2k, source/blocks_people.py 2.2k, guides/satire.md 1.7k
- 2026-12-31 6127f65a: step-1 context 50k; first real work at step 29 (0.89% of a week); read before it: source/film_plan.py 8.2k, source/blocks_face.py 7k, guides/kit-catalogue.md 5.3k, notes/auld-lang-syne-parts.md 4.1k, source/places_furniture.py 4.5k, source/blocks_people.py 3.8k
- 2026-12-31 2bd7cdd1: step-1 context 50k; first real work at step 23 (0.74% of a week); read before it: source/blocks_face.py 7.5k, notes/auld-lang-syne-parts.md 3.8k, source/blocks_uniforms.py 4.2k, notes/blocks-faces.md 2.8k, source/people.py 2.9k, /tmp/ph/p.jpg 1.6k
- 2026-12-31 7190c07d: step-1 context 50k; first real work at step 5 (0.15% of a week); read before it: notes/auld-lang-syne-parts.md 3.9k, source/people.py 3.3k, guides/satire.md 2.2k, notes/archive/power-crime-action.md 1.1k, story/first_strike-people.txt 1.1k
- 2026-12-31 2a07d681: step-1 context 46k; first real work at step 4 (0.19% of a week); read before it: notes/ledger/sam/ubhdnw2w.md 1.4k
- 2026-12-31 ef2a964e: step-1 context 50k; first real work at step 18 (0.65% of a week); read before it: source/blocks_flat.py 10.6k, source/blocks_uniforms.py 6.9k, source/blocks_people.py 4.8k, notes/auld-lang-syne-parts.md 3.8k, guides/satire.md 2.9k, source/blocks_hegseth.py 2.3k
