# Ledger: keyboard-karen

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 10.86%; 4 chats, 0 rounds, 6 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-29 | 65e5beaa | est | opus | auto |  | 5.87 |  | 4 | 0 |
| 2026-12-29 | dcebf1f7 | est | opus | auto |  | 1.38 |  | 0 | 0 |
| 2026-12-29 | 5f0f7183 | est | opus | auto |  | 2.5 |  | 2 | 0 |
| 2026-12-29 | 3c00bfc8 | est | opus | auto |  | 1.11 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-29 65e5beaa (auto): 185 steps, history 237k at the end; Claude's words (thinking and writing) 32%, start-up reading 20.5%, tool search 18.3%, memory lapses (re-paying for the whole chat after a gap) 7.2%, pictures 5.8%, renders 5.2%, film-file search 4.6%, app tools (chats, files sent) 2.4%, messages and reminders 1.6%, reading chat records 0.7%, small shell commands (listing, moving, copying) 0.4%, page.py 0.3%, reading guides 0.3%, routine 0.2%, tool lookups 0.2%, running checks and tools 0.1%, reading notes 0.1%
- 2026-12-29 dcebf1f7 (auto): 48 steps, history 282k at the end; Claude's words (thinking and writing) 32.1%, start-up reading 20%, tool search 16.9%, pictures 12.1%, renders 7.4%, app tools (chats, files sent) 3.2%, film-file search 2.6%, messages and reminders 1.9%, git and saving 1.4%, page.py 0.7%, whole-file .py read 0.6%, routine 0.5%, reading chat records 0.5%, small shell commands (listing, moving, copying) 0.2%
- 2026-12-29 5f0f7183 (auto): 86 steps, history 129k at the end; Claude's words (thinking and writing) 34.7%, tool search 20.9%, start-up reading 19.7%, pictures 9.2%, film-file search 5.2%, renders 4.2%, messages and reminders 1.5%, page.py 1.3%, reading notes 1.2%, app tools (chats, files sent) 0.8%, reading chat records 0.6%, routine 0.4%, small shell commands (listing, moving, copying) 0.3%
- 2026-12-29 3c00bfc8 (auto): 34 steps, history 261k at the end; Claude's words (thinking and writing) 30.3%, tool search 20.5%, start-up reading 19.3%, film-file search 9%, messages and reminders 7.2%, pictures 4.9%, app tools (chats, files sent) 4.5%, renders 2.3%, page.py 1.1%, reading chat records 0.8%, tool lookups 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-29 65e5beaa (auto): new writes 34.1%, carried history 24.1%, start-up floor 22.1%, Claude's words 19.7%. Biggest origins: Claude's words 34.4%, start-up floor 22.1%, result: tool search 18.3%. Leftover 0%
- 2026-12-29 dcebf1f7 (auto): new writes 36.4%, carried history 26.9%, start-up floor 18.6%, Claude's words 18.2%. Biggest origins: Claude's words 29.9%, result: tool search 18.8%, start-up floor 18.6%. Leftover 0%
- 2026-12-29 5f0f7183 (auto): carried history 30.6%, new writes 30%, Claude's words 20%, start-up floor 19.5%. Biggest origins: Claude's words 34.4%, result: tool search 24.1%, start-up floor 19.5%. Leftover 0%
- 2026-12-29 3c00bfc8 (auto): new writes 41%, carried history 20.5%, Claude's words 19.3%, start-up floor 19.2%. Biggest origins: Claude's words 30.1%, result: tool search 21.3%, start-up floor 19.2%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 21% of the film (2.30% of a week over 4 chats: start 2.22, re-learning 0.08; 0.57% a chat; step-1 context re-read is 9% of a chat on average). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-29 65e5beaa: step-1 context 50k; first real work at step 21 (0.86% of a week); read before it: guides/kit-catalogue.md 8.1k, source/blocks_uniforms.py 9.1k, guides/film-quality-rules.md 5k, guides/job-packs.md 2.4k, source/film_plan.py 2.3k, source/blocks_people.py 2.6k
- 2026-12-29 dcebf1f7: step-1 context 53k; first real work at step 3 (0.18% of a week); read before it: /home/user/Animation-/references/keyboard-karen/sam/karen-crossed-arms-29dec.jpg 1.6k, story/keyboard_karen-plan.txt 1.1k
- 2026-12-29 5f0f7183: step-1 context 49k; first real work at step 24 (0.63% of a week); read before it: source/blocks_face.py 6.3k, source/blocks_uniforms.py 5.2k, source/film_plan.py 4.3k, guides/film-quality-rules.md 3k, source/keyboard_karen.py 2.6k, guides/job-packs.md 2.4k
- 2026-12-29 3c00bfc8: step-1 context 53k; first real work at step 13 (0.55% of a week); read before it: source/places_gaza.py 6k, source/film_plan.py 4.1k, source/blast.py 3.2k, source/blocks_poses.py 3.2k, source/karen_bits.py 2.2k, notes/keyboard-karen-part-two.md 1.6k
