# Ledger: dumbsday-lessons

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 8.08%; 4 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-20 | 44aa9e63 | est | opus | process |  | 2.22 |  | 0 | 0 |
| 2026-12-20 | 7f4615a3 | est | opus | auto |  | 2.75 |  | 0 | 0 |
| 2026-12-20 | 2242b20a | est | opus | auto |  | 2.87 |  | 0 | 0 |
| 2026-12-20 | 560945ab | est | sonnet | auto |  | 0.24 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-20 7f4615a3 (auto): 160 steps, history 294k at the end; tool search 41.1%, Claude's words (thinking and writing) 35.1%, start-up reading 14.1%, messages and reminders 6.2%, small shell commands (listing, moving, copying) 1.3%, renders 0.8%, pictures 0.5%, running checks and tools 0.4%, reading kit code 0.4%, reading notes 0.1%
- 2026-12-20 2242b20a (auto): 177 steps, history 267k at the end; Claude's words (thinking and writing) 37.4%, tool search 30.4%, start-up reading 16.6%, reading kit code 5.3%, messages and reminders 5.2%, small shell commands (listing, moving, copying) 1.5%, pictures 1.4%, reading notes 0.8%, running checks and tools 0.6%, app tools (chats, files sent) 0.4%, edit results 0.3%
- 2026-12-20 560945ab (auto): 40 steps, history 96k at the end; start-up reading 44.1%, tool search 26.8%, Claude's words (thinking and writing) 22.5%, messages and reminders 4.4%, running checks and tools 1.7%, app tools (chats, files sent) 0.4%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-20 7f4615a3 (auto): carried history 37.2%, Claude's words 25.3%, start-up floor 18.8%, new writes 18.7%. Biggest origins: Claude's words 46.9%, result: tool search 25.1%, start-up floor 18.8%. Leftover 0%
- 2026-12-20 2242b20a (auto): carried history 34.3%, Claude's words 26.9%, start-up floor 23%, new writes 15.8%. Biggest origins: Claude's words 51.8%, start-up floor 23%, result: tool search 15.9%. Leftover 0%
- 2026-12-20 560945ab (auto): start-up floor 54.6%, Claude's words 20.4%, new writes 16.4%, carried history 8.6%. Biggest origins: start-up floor 54.6%, Claude's words 27.9%, result: tool search 12%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 36% of the film (2.95% of a week over 3 chats: start 2.90, re-learning 0.05; 0.98% a chat; step-1 context re-read is 21% of a chat on average). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-20 7f4615a3: step-1 context 60k; first real work at step 50 (0.65% of a week); read before it: source/people.py 7.3k, source/kitmarks.py 2.5k, notes/dumbsday-lessons.md 2.3k, source/people_before.py 1.9k, source/freeze.py 1.5k, source/kittests_store.py 1.4k
- 2026-12-20 2242b20a: step-1 context 60k; first real work at step 136 (2.11% of a week); read before it: notes/dumbsday-lessons.md 3.3k, source/kittests_dumbsday_lessons.py 1.6k, /tmp/claude-0/s/361529886864/scratchpad/vance.png 1.6k, /tmp/claude-0/s/361529886864/scratchpad/eleven.png 1.6k, /tmp/claude-0/s/361529886864/scratchpad/huw2.png 1.6k, /tmp/claude-0/s/361529886864/scratchpad/huwm.png 1.6k
- 2026-12-20 560945ab: step-1 context 60k; first real work at step 18 (0.14% of a week); read before it: notes/dumbsday-lessons.md 1.4k, source/kittests_bob.py 1.4k
