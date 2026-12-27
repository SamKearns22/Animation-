# Ledger: royal-library-cards-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 3.13%; 2 chats, 0 rounds, 4 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-26 | a678ed21 | est | opus | auto |  | 1.82 |  | 2 | 0 |
| 2026-12-26 | 7c3a7d0d | est | opus | auto |  | 1.31 |  | 2 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-26 a678ed21 (auto): 34 steps, history 270k at the end; Claude's words (thinking and writing) 30%, memory lapses (re-paying for the whole chat after a gap) 28.7%, tool search 16.7%, renders 9.6%, pictures 7%, start-up reading 4%, page.py 1.4%, app tools (chats, files sent) 1.2%, messages and reminders 0.8%, reading chat records 0.4%, small shell commands (listing, moving, copying) 0.1%
- 2026-12-26 7c3a7d0d (auto): 37 steps, history 197k at the end; Claude's words (thinking and writing) 29.1%, memory lapses (re-paying for the whole chat after a gap) 27.9%, tool search 16.8%, renders 8.5%, start-up reading 6.2%, pictures 5.4%, reading chat records 4.1%, app tools (chats, files sent) 1.1%, messages and reminders 0.8%, git and saving 0.1%, small shell commands (listing, moving, copying) 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-26 a678ed21 (auto): new writes 60.4%, Claude's words 21.5%, carried history 13.6%, start-up floor 4.5%. Biggest origins: Claude's words 33.7%, cache re-write 32.3%, result: tool search 16.7%. Leftover 0%
- 2026-12-26 7c3a7d0d (auto): new writes 58.9%, Claude's words 21.7%, carried history 12.4%, start-up floor 7%. Biggest origins: Claude's words 32.9%, cache re-write 31.6%, result: tool search 16.8%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 18% of the film (0.55% of a week over 2 chats: start 0.54, re-learning 0.01; 0.28% a chat; step-1 context re-read is 4% of a chat on average).
- 2026-12-26 a678ed21: step-1 context 35k; first real work at step 8 (0.38% of a week); read before it: source/places_furniture.py 12k, source/places_parts.py 6.2k, source/blocks_poses.py 5.7k, source/proprows.py 2.2k, /home/user/Animation-/references/props/royal-library-cards/library-windsor-royal-library-arthistoryfestival.jpg 1.6k, /tmp/binders.png 1.6k
- 2026-12-26 7c3a7d0d: step-1 context 33k; first real work at step 5 (0.16% of a week); read before it: notes/arceus-practice-job.md 3.7k, notes/royal-library-cards-job.md 3.2k, notes/body-kit.md 1.3k, notes/ledger/sam/2zwtamh7.md 1.3k, notes/ledger/sam/za7vbgws.md 1.3k
