# Ledger: body-kit

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 11.06%; 6 chats, 0 rounds, 5 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-23 | 783d7c50 | app | opus | process |  | 1.55 | 5.66 | 0 | 0 |
| 2026-12-23 | 92d5a1f2 | est | opus | auto |  | 2.12 |  | 1 | 0 |
| 2026-12-23 | 7032a6a7 | est | opus | auto |  | 3.01 |  | 2 | 0 |
| 2026-12-23 | cff1703c | est | opus | auto |  | 2.54 |  | 0 | 0 |
| 2026-12-23 | 8a4d5d7d | est | opus | auto |  | 1.79 |  | 2 | 0 |
| 2026-12-23 | 8aa9728f | est | opus | auto |  | 0.05 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-23 783d7c50 (process): 57 steps, history 395k at the end; Claude's words (thinking and writing) 36.8%, tool search 21.4%, renders 15.7%, pictures 8%, start-up reading 6.9%, messages and reminders 4.6%, whole-file .py read 3.7%, small shell commands (listing, moving, copying) 1.1%, reading kit code 0.9%, reading chat records 0.5%, app tools (chats, files sent) 0.3%, page.py 0.2%
- 2026-12-23 92d5a1f2 (auto): 76 steps, history 357k at the end; Claude's words (thinking and writing) 35.9%, tool search 20.6%, pictures 13.3%, messages and reminders 9.6%, start-up reading 9.1%, renders 7.6%, reading notes 1.1%, whole-file .py read 0.8%, app tools (chats, files sent) 0.7%, running checks and tools 0.6%, reading chat records 0.3%, tool lookups 0.3%, git and saving 0.1%
- 2026-12-23 7032a6a7 (auto): 70 steps, history 400k at the end; Claude's words (thinking and writing) 31.4%, tool search 19.2%, memory lapses (re-paying for the whole chat after a gap) 17.2%, pictures 10.5%, renders 7.2%, messages and reminders 6.5%, start-up reading 5.2%, small shell commands (listing, moving, copying) 0.9%, app tools (chats, files sent) 0.8%, whole-file .py read 0.4%, running checks and tools 0.2%, reading kit code 0.2%, page.py 0.1%, tool lookups 0.1%, reading chat records 0.1%
- 2026-12-23 cff1703c (auto): 71 steps, history 408k at the end; Claude's words (thinking and writing) 39.2%, tool search 18.3%, renders 13.6%, pictures 12.1%, start-up reading 6.3%, messages and reminders 5.9%, whole-file .py read 2.7%, app tools (chats, files sent) 1.4%, reading kit code 0.2%, reading notes 0.2%, small shell commands (listing, moving, copying) 0.1%, tool lookups 0.1%
- 2026-12-23 8a4d5d7d (auto): 68 steps, history 328k at the end; Claude's words (thinking and writing) 33.7%, tool search 19%, pictures 16.8%, messages and reminders 8.9%, start-up reading 8.6%, renders 4.1%, small shell commands (listing, moving, copying) 3.4%, app tools (chats, files sent) 2.1%, reading notes 1.7%, running checks and tools 0.8%, whole-file .py read 0.4%, reading kit code 0.3%, tool lookups 0.1%, git and saving 0.1%
- 2026-12-23 8aa9728f (auto): 2 steps, history 47k at the end; start-up reading 63%, Claude's words (thinking and writing) 21.1%, app tools (chats, files sent) 15.9%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-23 783d7c50 (process): Claude's words 34.1%, new writes 32.4%, carried history 23.9%, start-up floor 9.6%. Biggest origins: Claude's words 51.2%, result: tool search 21.3%, start-up floor 9.6%. Leftover 0%
- 2026-12-23 92d5a1f2 (auto): carried history 35.1%, new writes 32.2%, Claude's words 23.1%, start-up floor 9.6%. Biggest origins: Claude's words 38%, result: tool search 23.3%, result: pictures 16.1%. Leftover 0%
- 2026-12-23 7032a6a7 (auto): new writes 46.9%, Claude's words 24.7%, carried history 22%, start-up floor 6.4%. Biggest origins: Claude's words 38.8%, cache re-write 21.2%, result: tool search 14.1%. Leftover 0%
- 2026-12-23 cff1703c (auto): carried history 31.9%, new writes 31.1%, Claude's words 29.3%, start-up floor 7.7%. Biggest origins: Claude's words 47.8%, result: tool search 20%, result: pictures 14.1%. Leftover 0%
- 2026-12-23 8a4d5d7d (auto): new writes 34.4%, carried history 28.2%, Claude's words 26.8%, start-up floor 10.5%. Biggest origins: Claude's words 41.1%, result: pictures 17.5%, result: tool search 16.2%. Leftover 0%
- 2026-12-23 8aa9728f (auto): start-up floor 74.5%, Claude's words 19.9%, new writes 5.6%. Biggest origins: start-up floor 74.5%, Claude's words 24.9%, result: other 0.6%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 25% of the film (2.75% of a week over 6 chats: start 2.35, re-learning 0.40; 0.46% a chat; step-1 context re-read is 6% of a chat on average); checked against the app on 1 chats: measured 2.36% vs app 1.55% (+52%).
- 2026-12-23 783d7c50: step-1 context 46k; first real work at step 17 (0.75% of a week); read before it: source/blocks_body.py 16.3k, source/blocks_face.py 15.8k, /tmp/patbare.png 3.2k, source/patriots5_cast.py 2.7k, notes/body-kit.md 2.4k, notes/blocks-body.md 2.4k
- 2026-12-23 92d5a1f2: step-1 context 45k; first real work at step 11 (0.38% of a week); read before it: source/blocks_face.py 8.1k, source/blocks_body.py 7.6k, source/blocks_wear.py 5.5k, notes/body-kit.md 3k, /tmp/bk/b.jpg 1.7k, notes/learn/body-kit/seven-so-far.jpg 1.6k
- 2026-12-23 7032a6a7: step-1 context 46k; first real work at step 17 (0.62% of a week); read before it: source/blocks_body.py 10.2k, guides/figure-rig.md 5.1k, notes/body-kit.md 3.8k, source/blocks_wear.py 3.5k, guides/job-packs.md 3k, source/blocks_face.py 3.1k
- 2026-12-23 cff1703c: step-1 context 46k; first real work at step 8 (0.32% of a week); read before it: source/blocks_flat.py 10.5k, source/blocks_wear.py 7.4k, source/blocks_body.py 7.3k, ../../../source/blocks_body.py 5.6k, notes/body-kit.md 4.3k, notes/learn/body-kit/burnham-sizes.jpg 1.6k
- 2026-12-23 8a4d5d7d: step-1 context 46k; first real work at step 13 (0.28% of a week); read before it: source/blocks_flat.py 7.5k, notes/body-kit.md 5.1k, /tmp/res/m4.jpg 1.7k, /tmp/bk/before.jpg 1.6k, /tmp/res/m1.jpg 1.6k, /tmp/claude-limits/sheet.jpg 1.6k
- 2026-12-23 8aa9728f: step-1 context 45k; first real work at step None (None% of a week); read before it: 
