# Ledger: keyboard-karen

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 23.71%; 4 chats, 0 rounds, 14 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-29 | 65e5beaa | est | opus | auto |  | 5.87 |  | 4 | 0 |
| 2026-12-29 | dcebf1f7 | est | opus | auto |  | 1.38 |  | 0 | 0 |
| 2026-12-29 | 5f0f7183 | app | opus | final |  | 14.89 | 54.51 | 10 | 0 |
| 2026-12-29 | 3c00bfc8 | est | opus | auto |  | 1.57 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-29 65e5beaa (auto): 185 steps, history 237k at the end; Claude's words (thinking and writing) 32%, start-up reading 20.5%, tool search 18.3%, memory lapses (re-paying for the whole chat after a gap) 7.2%, pictures 5.8%, renders 5.2%, film-file search 4.6%, app tools (chats, files sent) 2.4%, messages and reminders 1.6%, reading chat records 0.7%, small shell commands (listing, moving, copying) 0.4%, page.py 0.3%, reading guides 0.3%, routine 0.2%, tool lookups 0.2%, running checks and tools 0.1%, reading notes 0.1%
- 2026-12-29 dcebf1f7 (auto): 48 steps, history 282k at the end; Claude's words (thinking and writing) 32.1%, start-up reading 20%, tool search 16.9%, pictures 12.1%, renders 7.4%, app tools (chats, files sent) 3.2%, film-file search 2.6%, messages and reminders 1.9%, git and saving 1.4%, page.py 0.7%, whole-file .py read 0.6%, routine 0.5%, reading chat records 0.5%, small shell commands (listing, moving, copying) 0.2%
- 2026-12-29 5f0f7183 (final): 343 steps, history 302k at the end; Claude's words (thinking and writing) 26.3%, memory lapses (re-paying for the whole chat after a gap) 23.6%, start-up reading 17.8%, tool search 11.9%, pictures 7.4%, renders 3.7%, film-file search 3.5%, messages and reminders 2.6%, app tools (chats, files sent) 0.9%, reading chat records 0.9%, page.py 0.3%, reading notes 0.3%, running checks and tools 0.3%, whole-file .py read 0.2%, routine 0.2%, small shell commands (listing, moving, copying) 0.1%, tool lookups 0.1%
- 2026-12-29 3c00bfc8 (auto): 54 steps, history 299k at the end; Claude's words (thinking and writing) 31.7%, tool search 19.8%, start-up reading 18%, messages and reminders 8.5%, film-file search 7.6%, pictures 5.7%, app tools (chats, files sent) 4.4%, renders 2.5%, page.py 1%, reading chat records 0.6%, small shell commands (listing, moving, copying) 0.2%, tool lookups 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-29 65e5beaa (auto): new writes 34.1%, carried history 24.1%, start-up floor 22.1%, Claude's words 19.7%. Biggest origins: Claude's words 34.4%, start-up floor 22.1%, result: tool search 18.3%. Leftover 0%
- 2026-12-29 dcebf1f7 (auto): new writes 36.4%, carried history 26.9%, start-up floor 18.6%, Claude's words 18.2%. Biggest origins: Claude's words 29.9%, result: tool search 18.8%, start-up floor 18.6%. Leftover 0%
- 2026-12-29 5f0f7183 (final): new writes 43.8%, carried history 23%, start-up floor 18.2%, Claude's words 14.9%. Biggest origins: Claude's words 26.9%, cache re-write 24.1%, start-up floor 18.2%. Leftover 0%
- 2026-12-29 3c00bfc8 (auto): new writes 34.3%, carried history 30.3%, Claude's words 18.1%, start-up floor 17.3%. Biggest origins: Claude's words 30.5%, result: tool search 21%, start-up floor 17.3%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 10% of the film (2.32% of a week over 4 chats: start 2.22, re-learning 0.10; 0.58% a chat; step-1 context re-read is 9% of a chat on average); checked against the app on 1 chats: measured 11.66% vs app 14.89% (-22%). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-29 65e5beaa: step-1 context 50k; first real work at step 21 (0.86% of a week); read before it: guides/kit-catalogue.md 8.1k, source/blocks_uniforms.py 9.1k, guides/film-quality-rules.md 5k, guides/job-packs.md 2.4k, source/film_plan.py 2.3k, source/blocks_people.py 2.6k
- 2026-12-29 dcebf1f7: step-1 context 53k; first real work at step 3 (0.18% of a week); read before it: /home/user/Animation-/references/keyboard-karen/sam/karen-crossed-arms-29dec.jpg 1.6k, story/keyboard_karen-plan.txt 1.1k
- 2026-12-29 5f0f7183: step-1 context 49k; first real work at step 24 (0.63% of a week); read before it: source/blocks_face.py 6.3k, source/blocks_uniforms.py 5.2k, source/film_plan.py 4.3k, guides/film-quality-rules.md 3k, source/keyboard_karen.py 2.6k, guides/job-packs.md 2.4k
- 2026-12-29 3c00bfc8: step-1 context 53k; first real work at step 13 (0.55% of a week); read before it: source/places_gaza.py 6k, source/film_plan.py 4.1k, source/blast.py 3.2k, source/blocks_poses.py 3.2k, source/karen_bits.py 2.2k, source/karen_sound.py 1.6k
