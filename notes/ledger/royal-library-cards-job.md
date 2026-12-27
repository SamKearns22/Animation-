# Ledger: royal-library-cards-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 6.12%; 4 chats, 0 rounds, 11 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-26 | a678ed21 | est | opus | auto |  | 1.82 |  | 2 | 0 |
| 2026-12-26 | 7c3a7d0d | est | opus | auto |  | 3.07 |  | 5 | 0 |
| 2026-12-27 | 6b820abb | est | opus | auto |  | 0.34 |  | 1 | 0 |
| 2026-12-27 | 14bb96f7 | est | opus | auto |  | 0.89 |  | 3 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-26 a678ed21 (auto): 34 steps, history 270k at the end; Claude's words (thinking and writing) 30%, memory lapses (re-paying for the whole chat after a gap) 28.7%, tool search 16.7%, renders 9.6%, pictures 7%, start-up reading 4%, page.py 1.4%, app tools (chats, files sent) 1.2%, messages and reminders 0.8%, reading chat records 0.4%, small shell commands (listing, moving, copying) 0.1%
- 2026-12-26 7c3a7d0d (auto): 89 steps, history 121k at the end; Claude's words (thinking and writing) 35.6%, tool search 22.8%, memory lapses (re-paying for the whole chat after a gap) 11.5%, start-up reading 8.9%, pictures 7.1%, renders 3.9%, app tools (chats, files sent) 3.6%, reading chat records 3.1%, messages and reminders 1.8%, small shell commands (listing, moving, copying) 0.7%, page.py 0.4%, tool lookups 0.2%, git and saving 0.1%, reading notes 0.1%, reading guides 0.1%, edit results 0.1%, helper results 0.1%
- 2026-12-27 6b820abb (auto): 15 steps, history 92k at the end; Claude's words (thinking and writing) 31.9%, start-up reading 27.2%, tool search 17.9%, pictures 9.9%, page.py 5.5%, reading notes 4.3%, whole-file .py read 1.2%, renders 1%, messages and reminders 0.7%, app tools (chats, files sent) 0.5%
- 2026-12-27 14bb96f7 (auto): 22 steps, history 171k at the end; memory lapses (re-paying for the whole chat after a gap) 34.3%, tool search 22.8%, Claude's words (thinking and writing) 22.4%, start-up reading 7.9%, reading chat records 4.8%, messages and reminders 2.5%, pictures 1.9%, running checks and tools 1.5%, reading guides 0.6%, edit results 0.5%, whole-file .py read 0.4%, helper results 0.3%, tool lookups 0.2%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-26 a678ed21 (auto): new writes 60.4%, Claude's words 21.5%, carried history 13.6%, start-up floor 4.5%. Biggest origins: Claude's words 33.7%, cache re-write 32.3%, result: tool search 16.7%. Leftover 0%
- 2026-12-26 7c3a7d0d (auto): new writes 40.2%, Claude's words 25.5%, carried history 23.8%, start-up floor 10.5%. Biggest origins: Claude's words 42.1%, result: tool search 18.9%, cache re-write 13.6%. Leftover 0%
- 2026-12-27 6b820abb (auto): new writes 36.6%, start-up floor 31.2%, Claude's words 25.2%, carried history 7%. Biggest origins: Claude's words 36.6%, start-up floor 31.2%, result: tool search 16.7%. Leftover 0%
- 2026-12-27 14bb96f7 (auto): new writes 67.5%, Claude's words 15.1%, carried history 9.7%, start-up floor 7.7%. Biggest origins: cache re-write 33.4%, result: tool search 26.8%, Claude's words 21.8%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 17% of the film (1.05% of a week over 4 chats: start 1.02, re-learning 0.03; 0.26% a chat; step-1 context re-read is 5% of a chat on average).
- 2026-12-26 a678ed21: step-1 context 35k; first real work at step 8 (0.38% of a week); read before it: source/places_furniture.py 12k, source/places_parts.py 6.2k, source/blocks_poses.py 5.7k, source/proprows.py 2.2k, /home/user/Animation-/references/props/royal-library-cards/library-windsor-royal-library-arthistoryfestival.jpg 1.6k, /tmp/binders.png 1.6k
- 2026-12-26 7c3a7d0d: step-1 context 33k; first real work at step 5 (0.16% of a week); read before it: notes/arceus-practice-job.md 3.7k, notes/royal-library-cards-job.md 3.2k, notes/body-kit.md 1.3k, notes/ledger/sam/2zwtamh7.md 1.3k, notes/ledger/sam/za7vbgws.md 1.3k
- 2026-12-27 6b820abb: step-1 context 35k; first real work at step 3 (0.12% of a week); read before it: notes/royal-library-cards-job.md 2k, source/cards.py 1.6k, notes/ledger/sam/x2qtt9af.md 0.2k, notes/ledger/sam/7431nj8a.md 0.2k
- 2026-12-27 14bb96f7: step-1 context 33k; first real work at step 11 (0.36% of a week); read before it: guides/job-packs.md 4.1k, notes/arceus-practice-job.md 1.6k
