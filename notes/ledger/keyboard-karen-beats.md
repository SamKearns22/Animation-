# Ledger: keyboard-karen-beats

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 4.75%; 2 chats, 0 rounds, 2 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-29 | 1bc57c01 | est | opus | auto |  | 0.92 |  | 0 | 0 |
| 2026-12-29 | 65e5beaa | est | opus | auto |  | 3.83 |  | 2 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-29 1bc57c01 (auto): 28 steps, history 195k at the end; Claude's words (thinking and writing) 36%, renders 19.3%, tool search 16.1%, start-up reading 15.4%, pictures 8%, app tools (chats, files sent) 2.3%, reading chat records 1.4%, page.py 0.9%, messages and reminders 0.6%
- 2026-12-29 65e5beaa (auto): 113 steps, history 342k at the end; Claude's words (thinking and writing) 35.8%, tool search 26.8%, start-up reading 17.6%, pictures 6.7%, renders 6.3%, app tools (chats, files sent) 3.3%, messages and reminders 0.9%, page.py 0.5%, reading guides 0.5%, small shell commands (listing, moving, copying) 0.5%, reading chat records 0.4%, tool lookups 0.3%, running checks and tools 0.2%, reading notes 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-29 1bc57c01 (auto): new writes 33.7%, Claude's words 32.3%, start-up floor 21.1%, carried history 12.9%. Biggest origins: Claude's words 49.5%, start-up floor 21.1%, result: tool search 11.8%. Leftover 0%
- 2026-12-29 65e5beaa (auto): new writes 31.5%, carried history 25.5%, Claude's words 23.4%, start-up floor 19.6%. Biggest origins: Claude's words 39.8%, result: tool search 24%, start-up floor 19.6%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 30% of the film (1.44% of a week over 2 chats: start 1.41, re-learning 0.03; 0.72% a chat; step-1 context re-read is 8% of a chat on average). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-29 1bc57c01: step-1 context 53k; first real work at step 13 (0.55% of a week); read before it: source/arceus.py 4.9k, source/practice.py 3.2k, source/blocks_flat.py 2.1k, source/wolf.py 1.9k, source/rustic.py 1.6k, /home/user/Animation-/references/keyboard-karen/cat/01-running.jpg 1.6k
- 2026-12-29 65e5beaa: step-1 context 50k; first real work at step 21 (0.86% of a week); read before it: guides/kit-catalogue.md 8.1k, source/blocks_uniforms.py 9.1k, guides/film-quality-rules.md 5k, guides/job-packs.md 2.4k, source/film_plan.py 2.3k, source/blocks_people.py 2.6k
