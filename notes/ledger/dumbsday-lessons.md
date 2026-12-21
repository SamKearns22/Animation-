# Ledger: dumbsday-lessons

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 12.74%; 6 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-20 | 44aa9e63 | est | opus | process |  | 2.22 |  | 0 | 0 |
| 2026-12-20 | 7f4615a3 | est | opus | auto |  | 2.75 |  | 0 | 0 |
| 2026-12-20 | 2242b20a | est | opus | auto |  | 2.87 |  | 0 | 0 |
| 2026-12-20 | 560945ab | est | sonnet | auto |  | 0.5 |  | 0 | 0 |
| 2026-12-20 | f5198d69 | est | opus | auto |  | 3.6 |  | 0 | 0 |
| 2026-12-21 | dd43e547 | est | opus | auto |  | 0.8 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-20 7f4615a3 (auto): 160 steps, history 294k at the end; tool search 41.1%, Claude's words (thinking and writing) 35.1%, start-up reading 14.1%, messages and reminders 6.2%, small shell commands (listing, moving, copying) 1.3%, renders 0.8%, pictures 0.5%, running checks and tools 0.4%, reading kit code 0.4%, reading notes 0.1%
- 2026-12-20 2242b20a (auto): 177 steps, history 267k at the end; Claude's words (thinking and writing) 37.4%, tool search 30.4%, start-up reading 16.6%, reading kit code 5.3%, messages and reminders 5.2%, small shell commands (listing, moving, copying) 1.5%, pictures 1.4%, reading notes 0.8%, running checks and tools 0.6%, app tools (chats, files sent) 0.4%, edit results 0.3%
- 2026-12-20 560945ab (auto): 44 steps, history 115k at the end; memory lapses (re-paying for the whole chat after a gap) 41.6%, start-up reading 24.3%, Claude's words (thinking and writing) 13.3%, tool search 13.1%, messages and reminders 5.7%, app tools (chats, files sent) 1.1%, running checks and tools 0.8%
- 2026-12-20 f5198d69 (auto): 125 steps, history 240k at the end; Claude's words (thinking and writing) 26.6%, tool search 24.3%, memory lapses (re-paying for the whole chat after a gap) 18.2%, start-up reading 15.5%, messages and reminders 6.8%, page.py 1.4%, app tools (chats, files sent) 1.3%, small shell commands (listing, moving, copying) 1.1%, edit results 1%, helper results 1%, renders 0.9%, reading notes 0.7%, reading kit code 0.5%, whole-file .py read 0.4%, reading chat records 0.2%, pictures 0.1%
- 2026-12-21 dd43e547 (auto): 68 steps, history 143k at the end; tool search 37.3%, Claude's words (thinking and writing) 29.7%, start-up reading 23.3%, messages and reminders 5.2%, reading notes 1.5%, renders 1.3%, small shell commands (listing, moving, copying) 0.9%, page.py 0.4%, app tools (chats, files sent) 0.3%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-20 7f4615a3 (auto): carried history 37.2%, Claude's words 25.3%, start-up floor 18.8%, new writes 18.7%. Biggest origins: Claude's words 46.9%, result: tool search 25.1%, start-up floor 18.8%. Leftover 0%
- 2026-12-20 2242b20a (auto): carried history 34.3%, Claude's words 26.9%, start-up floor 23%, new writes 15.8%. Biggest origins: Claude's words 51.8%, start-up floor 23%, result: tool search 15.9%. Leftover 0%
- 2026-12-20 560945ab (auto): new writes 57.8%, start-up floor 26.8%, Claude's words 10.7%, carried history 4.7%. Biggest origins: cache re-write 45.9%, start-up floor 26.8%, Claude's words 14.7%. Leftover 0%
- 2026-12-20 f5198d69 (auto): new writes 38%, carried history 25.9%, Claude's words 18%, start-up floor 18%. Biggest origins: Claude's words 30.9%, cache re-write 21.1%, result: tool search 18.7%. Leftover 0%
- 2026-12-21 dd43e547 (auto): start-up floor 31.3%, Claude's words 26%, new writes 22.8%, carried history 19.9%. Biggest origins: Claude's words 39.8%, start-up floor 31.3%, result: tool search 18.4%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 35% of the film (4.51% of a week over 5 chats: start 4.39, re-learning 0.12; 0.90% a chat; step-1 context re-read is 18% of a chat on average). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-20 7f4615a3: step-1 context 60k; first real work at step 50 (0.65% of a week); read before it: source/people.py 7.3k, source/kitmarks.py 2.5k, notes/dumbsday-lessons.md 2.3k, source/people_before.py 1.9k, source/freeze.py 1.5k, source/kittests_store.py 1.4k
- 2026-12-20 2242b20a: step-1 context 60k; first real work at step 136 (2.11% of a week); read before it: notes/dumbsday-lessons.md 3.3k, source/kittests_dumbsday_lessons.py 1.6k, /tmp/claude-0/s/361529886864/scratchpad/vance.png 1.6k, /tmp/claude-0/s/361529886864/scratchpad/eleven.png 1.6k, /tmp/claude-0/s/361529886864/scratchpad/huw2.png 1.6k, /tmp/claude-0/s/361529886864/scratchpad/huwm.png 1.6k
- 2026-12-20 560945ab: step-1 context 60k; first real work at step 18 (0.14% of a week); read before it: notes/dumbsday-lessons.md 1.4k, source/kittests_bob.py 1.4k
- 2026-12-20 f5198d69: step-1 context 60k; first real work at step 85 (1.18% of a week); read before it: notes/dumbsday-lessons.md 5.5k, source/finish.py 1.5k, source/hookcheck.py 1.5k, notes/ledger/dumbsday.md 1.2k, source/cutmatch.py 1.1k, source/satire_template.py 0.7k
- 2026-12-21 dd43e547: step-1 context 60k; first real work at step 27 (0.31% of a week); read before it: notes/learn/dumbsday-lessons/run2/suggestions-final.md 2.2k, source/finish.py 2.2k, notes/dumbsday-lessons.md 1.7k, source/hookcheck.py 1.2k, source/kittests_faces.py 1k, source/ready.py 0.8k
