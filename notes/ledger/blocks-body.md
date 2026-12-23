# Ledger: blocks-body

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 4.28%; 2 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-23 | 1ed41dcb | est | opus | auto |  | 2.58 |  | 0 | 0 |
| 2026-12-23 | cd3eec32 | est | opus | auto |  | 1.7 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-23 1ed41dcb (auto): 61 steps, history 393k at the end; Claude's words (thinking and writing) 37.7%, renders 20%, pictures 12.4%, tool search 10.1%, whole-file .py read 4.9%, start-up reading 3.8%, film-file search 2.9%, messages and reminders 2.9%, running checks and tools 2.1%, small shell commands (listing, moving, copying) 1.3%, app tools (chats, files sent) 0.6%, page.py 0.5%, reading notes 0.4%, git and saving 0.3%
- 2026-12-23 cd3eec32 (auto): 50 steps, history 327k at the end; Claude's words (thinking and writing) 35.3%, pictures 14.9%, tool search 13.5%, renders 10.1%, film-file search 6.5%, start-up reading 6.4%, messages and reminders 4.7%, running checks and tools 3.3%, whole-file .py read 2.7%, small shell commands (listing, moving, copying) 1.2%, page.py 1%, app tools (chats, files sent) 0.2%, reading chat records 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-23 1ed41dcb (auto): Claude's words 42.6%, new writes 29.5%, carried history 21.3%, start-up floor 6.5%. Biggest origins: Claude's words 64.9%, result: tool search 12.4%, result: pictures 8.7%. Leftover 0%
- 2026-12-23 cd3eec32 (auto): new writes 36.4%, Claude's words 32.2%, carried history 22.9%, start-up floor 8.5%. Biggest origins: Claude's words 47.2%, result: tool search 16.3%, result: pictures 10.1%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 19% of the film (0.82% of a week over 2 chats: start 0.81, re-learning 0.01; 0.41% a chat; step-1 context re-read is 6% of a chat on average).
- 2026-12-23 1ed41dcb: step-1 context 45k; first real work at step 12 (0.36% of a week); read before it: notes/learn/horse-gallop/README.md 4.9k, /tmp/w/six_s.jpg 1.6k, guides/job-packs.md 1k, notes/building-blocks.md 0.9k, notes/blocks-body.md 0.9k, /home/user/Animation-/source/paperlook.py 1k
- 2026-12-23 cd3eec32: step-1 context 45k; first real work at step 15 (0.45% of a week); read before it: source/blocks_body.py 12k, source/blocks_moves.py 8.6k, source/blocks_reel.py 7.4k, source/blocks_duel.py 4.4k, source/blocks_mocap.py 3.9k, notes/blocks-seeing.md 1.7k
