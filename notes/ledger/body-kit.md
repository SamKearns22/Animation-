# Ledger: body-kit

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 36.82%; 18 chats, 0 rounds, 21 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-23 | 783d7c50 | app | opus | process |  | 1.55 | 5.66 | 0 | 0 |
| 2026-12-23 | 92d5a1f2 | est | opus | auto |  | 2.12 |  | 1 | 0 |
| 2026-12-23 | 7032a6a7 | est | opus | auto |  | 3.01 |  | 2 | 0 |
| 2026-12-23 | cff1703c | est | opus | auto |  | 2.54 |  | 0 | 0 |
| 2026-12-23 | 8a4d5d7d | est | opus | auto |  | 3.06 |  | 4 | 0 |
| 2026-12-23 | 8aa9728f | est | opus | auto |  | 0.58 |  | 4 | 0 |
| 2026-12-23 | 48a10e19 | est | opus | auto |  | 1.76 |  | 0 | 0 |
| 2026-12-23 | ada9d4cc | est | opus | auto |  | 1.0 |  | 0 | 0 |
| 2026-12-23 | bda52c41 | est | opus | auto |  | 2.27 |  | 0 | 0 |
| 2026-12-23 | 9462f8cd | est | opus | auto |  | 1.81 |  | 0 | 0 |
| 2026-12-23 | 7237662e | est | opus | auto |  | 2.96 |  | 5 | 0 |
| 2026-12-23 | 7dcbd649 | est | opus | auto |  | 2.35 |  | 0 | 0 |
| 2026-12-23 | 5903e30c | est | opus | auto |  | 2.42 |  | 0 | 0 |
| 2026-12-23 | d9d0e259 | est | opus | auto |  | 2.11 |  | 2 | 0 |
| 2026-12-23 | 3fd50a7f | est | sonnet | auto |  | 0.1 |  | 0 | 0 |
| 2026-12-23 | 28adb58c | est | opus | auto |  | 1.38 |  | 3 | 0 |
| 2026-12-23 | 330089eb | est | opus | auto |  | 2.28 |  | 0 | 0 |
| 2026-12-23 | SVNv8zKL | app | opus | process |  | 3.52 | 12.87 | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-23 783d7c50 (process): 57 steps, history 395k at the end; Claude's words (thinking and writing) 36.8%, tool search 21.4%, renders 15.7%, pictures 8%, start-up reading 6.9%, messages and reminders 4.6%, whole-file .py read 3.7%, small shell commands (listing, moving, copying) 1.1%, reading kit code 0.9%, reading chat records 0.5%, app tools (chats, files sent) 0.3%, page.py 0.2%
- 2026-12-23 92d5a1f2 (auto): 76 steps, history 357k at the end; Claude's words (thinking and writing) 35.9%, tool search 20.6%, pictures 13.3%, messages and reminders 9.6%, start-up reading 9.1%, renders 7.6%, reading notes 1.1%, whole-file .py read 0.8%, app tools (chats, files sent) 0.7%, running checks and tools 0.6%, reading chat records 0.3%, tool lookups 0.3%, git and saving 0.1%
- 2026-12-23 7032a6a7 (auto): 70 steps, history 400k at the end; Claude's words (thinking and writing) 31.4%, tool search 19.2%, memory lapses (re-paying for the whole chat after a gap) 17.2%, pictures 10.5%, renders 7.2%, messages and reminders 6.5%, start-up reading 5.2%, small shell commands (listing, moving, copying) 0.9%, app tools (chats, files sent) 0.8%, whole-file .py read 0.4%, running checks and tools 0.2%, reading kit code 0.2%, page.py 0.1%, tool lookups 0.1%, reading chat records 0.1%
- 2026-12-23 cff1703c (auto): 71 steps, history 408k at the end; Claude's words (thinking and writing) 39.2%, tool search 18.3%, renders 13.6%, pictures 12.1%, start-up reading 6.3%, messages and reminders 5.9%, whole-file .py read 2.7%, app tools (chats, files sent) 1.4%, reading kit code 0.2%, reading notes 0.2%, small shell commands (listing, moving, copying) 0.1%, tool lookups 0.1%
- 2026-12-23 8a4d5d7d (auto): 121 steps, history 403k at the end; Claude's words (thinking and writing) 34.7%, tool search 16.1%, pictures 14.1%, messages and reminders 12.7%, start-up reading 9.7%, app tools (chats, files sent) 4.8%, renders 2.7%, small shell commands (listing, moving, copying) 2.1%, reading notes 1.4%, reading chat records 0.8%, running checks and tools 0.5%, whole-file .py read 0.2%, reading kit code 0.2%
- 2026-12-23 8aa9728f (auto): 34 steps, history 144k at the end; Claude's words (thinking and writing) 34.6%, tool search 20.7%, renders 16.4%, start-up reading 14.3%, messages and reminders 4.7%, pictures 4.6%, app tools (chats, files sent) 4.2%, whole-file .py read 0.3%, small shell commands (listing, moving, copying) 0.3%
- 2026-12-23 48a10e19 (auto): 45 steps, history 360k at the end; Claude's words (thinking and writing) 36.2%, tool search 25.2%, pictures 11.5%, renders 9%, start-up reading 6.9%, messages and reminders 5.5%, whole-file .py read 2.3%, app tools (chats, files sent) 1.8%, small shell commands (listing, moving, copying) 0.8%, reading chat records 0.8%, git and saving 0.1%
- 2026-12-23 ada9d4cc (auto): 24 steps, history 238k at the end; Claude's words (thinking and writing) 34.7%, tool search 20.4%, renders 19%, pictures 13.3%, start-up reading 6%, messages and reminders 3.5%, whole-file .py read 1.6%, running checks and tools 0.6%, app tools (chats, files sent) 0.6%, reading notes 0.3%
- 2026-12-23 bda52c41 (auto): 68 steps, history 389k at the end; Claude's words (thinking and writing) 39.7%, tool search 27.9%, pictures 12.3%, start-up reading 7.4%, messages and reminders 6.7%, renders 4.6%, app tools (chats, files sent) 1%, reading notes 0.2%, small shell commands (listing, moving, copying) 0.1%, running checks and tools 0.1%
- 2026-12-23 9462f8cd (auto): 49 steps, history 357k at the end; Claude's words (thinking and writing) 37.4%, tool search 22.3%, pictures 12.7%, messages and reminders 7.9%, start-up reading 6.9%, renders 4%, whole-file .py read 2.2%, running checks and tools 1.6%, app tools (chats, files sent) 1.4%, git and saving 1.3%, reading kit code 1%, reading notes 0.8%, small shell commands (listing, moving, copying) 0.5%
- 2026-12-23 7237662e (auto): 127 steps, history 390k at the end; Claude's words (thinking and writing) 42.7%, messages and reminders 17.6%, tool search 15%, pictures 12.7%, app tools (chats, files sent) 5.1%, start-up reading 4.1%, renders 1.7%, reading chat records 0.7%, reading kit code 0.2%, small shell commands (listing, moving, copying) 0.1%
- 2026-12-23 7dcbd649 (auto): 67 steps, history 412k at the end; Claude's words (thinking and writing) 36.5%, tool search 32%, pictures 9.8%, start-up reading 7.2%, renders 6.2%, messages and reminders 6.2%, app tools (chats, files sent) 0.7%, whole-file .py read 0.4%, reading kit code 0.4%, git and saving 0.2%, reading notes 0.2%
- 2026-12-23 5903e30c (auto): 83 steps, history 384k at the end; Claude's words (thinking and writing) 33.3%, tool search 24.3%, messages and reminders 9.2%, renders 9%, pictures 8.5%, start-up reading 7.7%, whole-file .py read 1.9%, small shell commands (listing, moving, copying) 1.6%, app tools (chats, files sent) 1.4%, reading chat records 1.2%, reading notes 0.6%, reading kit code 0.5%, running checks and tools 0.4%, page.py 0.2%, routine 0.1%, tool lookups 0.1%
- 2026-12-23 d9d0e259 (auto): 76 steps, history 366k at the end; Claude's words (thinking and writing) 35.8%, tool search 23.4%, pictures 12.1%, start-up reading 8.3%, messages and reminders 7.5%, renders 6%, reading chat records 1.7%, page.py 1.6%, start-up and handover tools 1.5%, app tools (chats, files sent) 1.5%, whole-file .py read 0.3%, small shell commands (listing, moving, copying) 0.1%
- 2026-12-23 3fd50a7f (auto): 10 steps, history 60k at the end; start-up reading 56.7%, Claude's words (thinking and writing) 18.5%, tool search 5.9%, routine 5.3%, start-up and handover tools 4.5%, app tools (chats, files sent) 3.6%, messages and reminders 3.2%, reading guides 1.3%, tool lookups 1.1%
- 2026-12-23 28adb58c (auto): 94 steps, history 236k at the end; Claude's words (thinking and writing) 26.7%, tool search 17.9%, start-up reading 16.1%, messages and reminders 15.6%, app tools (chats, files sent) 7%, reading chat records 6.7%, pictures 6.5%, renders 1.5%, small shell commands (listing, moving, copying) 1.5%, reading kit code 0.4%, tool lookups 0.1%
- 2026-12-23 330089eb (auto): 52 steps, history 402k at the end; Claude's words (thinking and writing) 36.8%, tool search 25.1%, pictures 15.5%, renders 11%, messages and reminders 4.9%, start-up reading 4.6%, reading notes 1.5%, app tools (chats, files sent) 0.4%, running checks and tools 0.2%, tool lookups 0.1%
- 2026-12-23 SVNv8zKL (process): 112 steps, history 189k at the end; Claude's words (thinking and writing) 32.1%, tool search 24.9%, pictures 15.3%, start-up reading 10.7%, messages and reminders 7.8%, renders 4.5%, reading chat records 0.9%, small shell commands (listing, moving, copying) 0.8%, running checks and tools 0.7%, whole-file .py read 0.5%, reading kit code 0.5%, page.py 0.4%, app tools (chats, files sent) 0.4%, tool lookups 0.3%, start-up and handover tools 0.1%, reading notes 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-23 783d7c50 (process): Claude's words 34.1%, new writes 32.4%, carried history 23.9%, start-up floor 9.6%. Biggest origins: Claude's words 51.2%, result: tool search 21.3%, start-up floor 9.6%. Leftover 0%
- 2026-12-23 92d5a1f2 (auto): carried history 35.1%, new writes 32.2%, Claude's words 23.1%, start-up floor 9.6%. Biggest origins: Claude's words 38%, result: tool search 23.3%, result: pictures 16.1%. Leftover 0%
- 2026-12-23 7032a6a7 (auto): new writes 46.9%, Claude's words 24.7%, carried history 22%, start-up floor 6.4%. Biggest origins: Claude's words 38.8%, cache re-write 21.2%, result: tool search 14.1%. Leftover 0%
- 2026-12-23 cff1703c (auto): carried history 31.9%, new writes 31.1%, Claude's words 29.3%, start-up floor 7.7%. Biggest origins: Claude's words 47.8%, result: tool search 20%, result: pictures 14.1%. Leftover 0%
- 2026-12-23 8a4d5d7d (auto): carried history 43.6%, new writes 25.6%, Claude's words 21%, start-up floor 9.9%. Biggest origins: Claude's words 37.5%, result: pictures 17.5%, result: tool search 15.2%. Leftover 0%
- 2026-12-23 8aa9728f (auto): new writes 37%, Claude's words 32.5%, start-up floor 18.8%, carried history 11.7%. Biggest origins: Claude's words 45.6%, result: tool search 22.1%, start-up floor 18.8%. Leftover 0%
- 2026-12-23 48a10e19 (auto): new writes 39.1%, Claude's words 26.9%, carried history 26.4%, start-up floor 7.6%. Biggest origins: Claude's words 40.1%, result: tool search 27.9%, result: pictures 10.6%. Leftover 0%
- 2026-12-23 ada9d4cc (auto): new writes 42%, Claude's words 36.1%, carried history 13.2%, start-up floor 8.7%. Biggest origins: Claude's words 50.4%, result: tool search 23.4%, result: pictures 9.2%. Leftover 0%
- 2026-12-23 bda52c41 (auto): carried history 33.8%, new writes 33.2%, Claude's words 26.1%, start-up floor 6.9%. Biggest origins: Claude's words 41.1%, result: tool search 28%, result: pictures 15.1%. Leftover 0%
- 2026-12-23 9462f8cd (auto): new writes 37.6%, carried history 28.9%, Claude's words 27%, start-up floor 6.5%. Biggest origins: Claude's words 40.3%, result: tool search 28.7%, result: pictures 10.6%. Leftover 0%
- 2026-12-23 7237662e (auto): carried history 51.7%, new writes 25.2%, Claude's words 19.7%, start-up floor 3.4%. Biggest origins: Claude's words 38.5%, result: pictures 22.5%, messages and reminders 15.9%. Leftover 0%
- 2026-12-23 7dcbd649 (auto): new writes 34.1%, carried history 33.3%, Claude's words 24.8%, start-up floor 7.8%. Biggest origins: Claude's words 39.3%, result: tool search 33.6%, result: pictures 10.6%. Leftover 0%
- 2026-12-23 5903e30c (auto): carried history 35.8%, new writes 30.5%, Claude's words 24.4%, start-up floor 9.3%. Biggest origins: Claude's words 40.3%, result: tool search 26%, messages and reminders 11.1%. Leftover 0%
- 2026-12-23 d9d0e259 (auto): new writes 33%, carried history 30.6%, Claude's words 26.5%, start-up floor 9.8%. Biggest origins: Claude's words 42.3%, result: tool search 20.7%, result: pictures 13.5%. Leftover 0%
- 2026-12-23 3fd50a7f (auto): start-up floor 65.4%, Claude's words 16.6%, new writes 16.2%, carried history 1.7%. Biggest origins: start-up floor 65.4%, Claude's words 21.3%, result: other 8.6%. Leftover 0%
- 2026-12-23 28adb58c (auto): carried history 33%, new writes 29.8%, Claude's words 19.1%, start-up floor 18.1%. Biggest origins: Claude's words 30.1%, start-up floor 18.1%, messages and reminders 17.5%. Leftover 0%
- 2026-12-23 330089eb (auto): Claude's words 35.2%, new writes 34.1%, carried history 24%, start-up floor 6.7%. Biggest origins: Claude's words 53%, result: tool search 22.6%, result: pictures 8.1%. Leftover 0%
- 2026-12-23 SVNv8zKL (process): new writes 34.3%, Claude's words 28.8%, carried history 22.6%, start-up floor 14.3%. Biggest origins: Claude's words 42.9%, result: tool search 18.4%, start-up floor 14.3%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 22% of the film (7.98% of a week over 18 chats: start 7.03, re-learning 0.95; 0.44% a chat; step-1 context re-read is 8% of a chat on average); checked against the app on 2 chats: measured 5.27% vs app 5.07% (+4%).
- 2026-12-23 783d7c50: step-1 context 46k; first real work at step 17 (0.75% of a week); read before it: source/blocks_body.py 16.3k, source/blocks_face.py 15.8k, /tmp/patbare.png 3.2k, source/patriots5_cast.py 2.7k, notes/body-kit.md 2.4k, notes/blocks-body.md 2.4k
- 2026-12-23 92d5a1f2: step-1 context 45k; first real work at step 11 (0.38% of a week); read before it: source/blocks_face.py 8.1k, source/blocks_body.py 7.6k, source/blocks_wear.py 5.5k, notes/body-kit.md 3k, /tmp/bk/b.jpg 1.7k, notes/learn/body-kit/seven-so-far.jpg 1.6k
- 2026-12-23 7032a6a7: step-1 context 46k; first real work at step 17 (0.62% of a week); read before it: source/blocks_body.py 10.2k, guides/figure-rig.md 5.1k, notes/body-kit.md 3.8k, source/blocks_wear.py 3.5k, guides/job-packs.md 3k, source/blocks_face.py 3.1k
- 2026-12-23 cff1703c: step-1 context 46k; first real work at step 8 (0.32% of a week); read before it: source/blocks_flat.py 10.5k, source/blocks_wear.py 7.4k, source/blocks_body.py 7.3k, ../../../source/blocks_body.py 5.6k, notes/body-kit.md 4.3k, notes/learn/body-kit/burnham-sizes.jpg 1.6k
- 2026-12-23 8a4d5d7d: step-1 context 46k; first real work at step 13 (0.28% of a week); read before it: source/blocks_flat.py 7.5k, notes/body-kit.md 5.1k, /tmp/res/m4.jpg 1.7k, /tmp/bk/before.jpg 1.6k, /tmp/res/m1.jpg 1.6k, /tmp/claude-limits/sheet.jpg 1.6k
- 2026-12-23 8aa9728f: step-1 context 45k; first real work at step 24 (0.41% of a week); read before it: source/dumbsday_v2_set.py 6.2k, /tmp/look/sheet.png 1.6k, /tmp/look/before.png 1.6k, source/dumbsday_v2_coaster.py 1.6k, source/dumbsday_v2_plan.py 0.7k, source/dumbsday_v2.py 0.3k
- 2026-12-23 48a10e19: step-1 context 45k; first real work at step 13 (0.55% of a week); read before it: source/blocks_flat.py 21.2k, source/blocks_face.py 9.1k, source/blocks_wear.py 7.1k, notes/body-kit.md 4k, story/dumbsday-v2-people.txt 3.7k, notes/learn/body-kit/zoom.py 2.3k
- 2026-12-23 ada9d4cc: step-1 context 45k; first real work at step 10 (0.51% of a week); read before it: source/blocks_flat.py 20.6k, source/blocks_body.py 5.6k, source/dumbsday_v2_doom.py 4.7k, /home/user/Animation-/animations/dumbsday-costumes-v1.jpg 1.6k, /home/user/Animation-/references/dumbsday/03-doom-sentinels-hd.jpg 1.6k, /tmp/claude-limits/sheet.jpg 1.6k
- 2026-12-23 bda52c41: step-1 context 45k; first real work at step 7 (0.24% of a week); read before it: source/blocks_flat.py 20.8k, source/blocks_face.py 7.2k, source/blocks_body.py 0.9k, notes/learn/body-kit/zoom.py 0.9k, notes/learn/body-kit/flatarms.py 0.9k, notes/learn/body-kit/sheet7.py 0.9k
- 2026-12-23 9462f8cd: step-1 context 46k; first real work at step 15 (0.65% of a week); read before it: source/blocks_face.py 19.1k, source/blocks_flat.py 17.1k, source/blocks_wear.py 6.3k, source/blocks_body.py 3.4k, /home/user/Animation-/animations/dumbsday-costumes-v1.jpg 1.6k, /tmp/refs.jpg 1.6k
- 2026-12-23 7237662e: step-1 context 46k; first real work at step 2 (0.05% of a week); read before it: notes/dumbsday-flat-plan.md 1k
- 2026-12-23 7dcbd649: step-1 context 45k; first real work at step 10 (0.56% of a week); read before it: source/dumbsday_v2.py 15.3k, source/blocks_flat.py 11.8k, source/dumbsday_v2_moves.py 5k, source/dumbsday_v2_coaster.py 4.5k, source/blocks_body.py 4.4k, source/blocks_face.py 4k
- 2026-12-23 5903e30c: step-1 context 46k; first real work at step 8 (0.25% of a week); read before it: source/dumbsday_v2_flat.py 10.7k, notes/body-kit.md 3.5k, source/hook_text.py 2.9k, source/dumbsday_v2_moves.py 2k, story/dumbsday-v2-moves.txt 1.7k, source/mouths.py 1.7k
- 2026-12-23 d9d0e259: step-1 context 46k; first real work at step 13 (0.33% of a week); read before it: notes/body-kit.md 6.9k, source/blocks_flat.py 4.8k, notes/learn/body-kit/zoom.py 1.6k, notes/learn/body-kit/walkclip.py 1.6k, /tmp/w/before.jpg 1.6k, /tmp/w/films.jpg 1.6k
- 2026-12-23 3fd50a7f: step-1 context 46k; first real work at step None (None% of a week); read before it: guides/film-quality-rules.md 0.7k
- 2026-12-23 28adb58c: step-1 context 46k; first real work at step 25 (0.31% of a week); read before it: source/dumbsday_v2_flat.py 3.2k, story/dumbsday-v2-flat-moves.txt 2.3k, /tmp/cy.jpg 1.6k
- 2026-12-23 330089eb: step-1 context 46k; first real work at step 13 (0.45% of a week); read before it: source/blocks_flat.py 23.5k, guides/job-packs.md 7.3k, notes/body-kit.md 7.2k, source/blocks_body.py 4.2k, source/blocks_moves.py 2.8k, guides/satire.md 1.7k
- 2026-12-23 SVNv8zKL: step-1 context 44k; first real work at step 14 (0.37% of a week); read before it: notes/body-kit.md 2.6k, source/blocks_body.py 2.7k, source/handover.py 2.2k, source/blocks_shapes.py 2.2k, source/blocks_flat.py 1.7k, /home/user/Animation-/animations/body-kit-gestures.jpg 1.6k
