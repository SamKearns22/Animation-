# Ledger: disgraced

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate 14.7% of a week; spent 21.71% (+7.01); 13 chats, 0 rounds, 34 notes, 6 repeated.**

**Stages (tracked quietly):**

| stage | planned % | done | spent at its end | steps |
|---|---|---|---|---|
| cast | 3 |  |  |  |
| sets | 3.2 |  |  |  |
| board | 2 |  |  |  |
| animatic1 | 2 |  |  |  |
| round | 3.5 |  |  |  |
| final | 1 |  |  |  |

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-29 | 6babd794 | est | opus | auto |  | 0.1 |  | 0 | 0 |
| 2026-11-29 | ea7cb424 | est | sonnet | auto |  | 1.15 |  | 0 | 0 |
| 2026-11-29 | aa9809b4 | est | sonnet | auto |  | 0.39 |  | 0 | 0 |
| 2026-11-30 | 1ea51afe | est | opus | auto |  | 8.23 |  | 0 | 0 |
| 2026-11-30 | 8e81bc8c | est | opus | round |  | 2.26 |  | 2 | 1 |
| 2026-11-30 | 4f6751af | est | sonnet | animatic |  | 0.17 |  | 11 | 0 |
| 2026-11-30 | 318d943a | est | opus | fix |  | 2.9 |  | 14 | 3 |
| 2026-11-30 | 4257ceb0 | est | opus | notes |  | 0.94 |  | 3 | 1 |
| 2026-11-30 | 10e8be0c | est | opus | fix |  | 1.28 |  | 4 | 1 |
| 2026-11-30 | 483490c4 | est | opus | auto |  | 0.78 |  | 0 | 0 |
| 2026-11-30 | 3c73831e | est | sonnet | auto |  | 2.13 |  | 0 | 0 |
| 2026-12-02 | 2c5a066f | est | sonnet | auto |  | 0.39 |  | 0 | 0 |
| 2026-12-04 | 083e0f9d | est | sonnet | auto |  | 0.99 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-11-29 6babd794 (auto): 5 steps, history 61k at the end; start-up reading 56.7%, Claude's words (thinking and writing) 22.1%, reading notes 11.7%, tool search 6%, app tools (chats, files sent) 3.2%, messages and reminders 0.2%
- 2026-11-29 ea7cb424 (auto): 137 steps, history 261k at the end; Claude's words (thinking and writing) 34.2%, tool search 19.9%, start-up reading 17.5%, messages and reminders 6.3%, pictures 5.4%, renders 5.1%, film-file search 4.8%, app tools (chats, files sent) 4.8%, small shell commands (listing, moving, copying) 1.2%, page.py 0.5%, reading chat records 0.2%
- 2026-11-29 aa9809b4 (auto): 51 steps, history 134k at the end; Claude's words (thinking and writing) 28.4%, messages and reminders 19.9%, start-up reading 18%, tool search 12.3%, pictures 9.8%, film-file search 3.8%, small shell commands (listing, moving, copying) 2.4%, renders 2.3%, page.py 1.3%, running checks and tools 1.1%, helper results 0.8%
- 2026-11-30 1ea51afe (auto): 322 steps, history 431k at the end; Claude's words (thinking and writing) 34.3%, messages and reminders 24.7%, tool search 17%, start-up reading 8.3%, pictures 5.4%, film-file search 3.2%, running checks and tools 1.7%, small shell commands (listing, moving, copying) 1.5%, renders 1.1%, app tools (chats, files sent) 0.5%, edit results 0.5%, whole-file .py read 0.4%, page.py 0.3%, routine 0.3%, reading kit code 0.3%, reading notes 0.2%, tool lookups 0.1%
- 2026-11-30 10e8be0c (fix): 96 steps, history 168k at the end; Claude's words (thinking and writing) 32.9%, start-up reading 20.5%, tool search 17.3%, film-file search 9.7%, messages and reminders 9.4%, small shell commands (listing, moving, copying) 2.5%, pictures 2.4%, running checks and tools 1.3%, page.py 1.1%, app tools (chats, files sent) 0.8%, edit results 0.8%, renders 0.5%, reading chat records 0.4%, reading notes 0.2%, reading film code 0.2%, tool lookups 0.1%
- 2026-11-30 483490c4 (auto): 50 steps, history 134k at the end; start-up reading 32.3%, Claude's words (thinking and writing) 27.8%, tool search 18.1%, film-file search 10.2%, pictures 3.4%, renders 2.9%, edit results 1.5%, messages and reminders 1%, page.py 0.8%, small shell commands (listing, moving, copying) 0.8%, helper results 0.5%, reading chat records 0.3%, app tools (chats, files sent) 0.3%
- 2026-11-30 3c73831e (auto): 149 steps, history 306k at the end; messages and reminders 30.4%, Claude's words (thinking and writing) 28.7%, tool search 11.8%, start-up reading 7.8%, pictures 5.5%, renders 4.7%, film-file search 3.1%, small shell commands (listing, moving, copying) 2.3%, routine 1.7%, whole-file .py read 1.1%, app tools (chats, files sent) 1.1%, reading kit code 1%, reading notes 0.5%, helper results 0.3%
- 2026-12-02 2c5a066f (auto): 61 steps, history 140k at the end; start-up reading 32.9%, Claude's words (thinking and writing) 31.8%, tool search 20.8%, reading chat records 6.8%, messages and reminders 3.7%, renders 2.4%, reading notes 1.5%
- 2026-12-04 083e0f9d (auto): 106 steps, history 185k at the end; Claude's words (thinking and writing) 33.6%, tool search 31.7%, memory lapses (re-paying for the whole chat after a gap) 14.3%, start-up reading 13.7%, running checks and tools 2%, film-file search 1.2%, pictures 1.1%, messages and reminders 1.1%, renders 0.8%, whole-file .py read 0.3%, small shell commands (listing, moving, copying) 0.2%, app tools (chats, files sent) 0.2%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-11-29 6babd794 (auto): start-up floor 68.4%, Claude's words 20.6%, new writes 10.5%, carried history 0.5%. Biggest origins: start-up floor 68.4%, Claude's words 26.7%, result: tool search 3.1%. Leftover 0%
- 2026-11-29 ea7cb424 (auto): carried history 33.7%, Claude's words 25.8%, start-up floor 21.2%, new writes 19.3%. Biggest origins: Claude's words 41.6%, start-up floor 21.2%, result: tool search 16.3%. Leftover 0%
- 2026-11-29 aa9809b4 (auto): carried history 28.6%, new writes 28.3%, Claude's words 23.2%, start-up floor 19.9%. Biggest origins: Claude's words 32.8%, messages and reminders 23%, start-up floor 20.8%. Leftover 0%
- 2026-11-30 1ea51afe (auto): carried history 52.3%, new writes 23.9%, Claude's words 15.1%, start-up floor 8.7%. Biggest origins: Claude's words 35.9%, messages and reminders 25.9%, result: tool search 19%. Leftover 0%
- 2026-11-30 10e8be0c (fix): carried history 26.9%, start-up floor 25.6%, Claude's words 25.5%, new writes 22%. Biggest origins: Claude's words 41.2%, start-up floor 25.6%, messages and reminders 11.8%. Leftover 0%
- 2026-11-30 483490c4 (auto): start-up floor 34.7%, new writes 26.6%, Claude's words 20.6%, carried history 18.2%. Biggest origins: start-up floor 34.7%, Claude's words 29.9%, result: tool search 16.7%. Leftover 0%
- 2026-11-30 3c73831e (auto): carried history 37.4%, new writes 30.3%, Claude's words 22.8%, start-up floor 9.5%. Biggest origins: messages and reminders 37%, Claude's words 35%, start-up floor 9.5%. Leftover 0%
- 2026-12-02 2c5a066f (auto): start-up floor 36.1%, new writes 24.7%, Claude's words 24.6%, carried history 14.5%. Biggest origins: start-up floor 36.1%, Claude's words 34.9%, result: tool search 17.3%. Leftover 0%
- 2026-12-04 083e0f9d (auto): new writes 32.9%, carried history 26.2%, Claude's words 24.4%, start-up floor 16.4%. Biggest origins: Claude's words 40.1%, result: tool search 22.2%, cache re-write 17.1%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 13% of the film (2.73% of a week over 9 chats: start 2.70, re-learning 0.03; 0.30% a chat; step-1 context re-read is 16% of a chat on average).
- 2026-11-29 6babd794: step-1 context 56k; first real work at step 2 (0.08% of a week); read before it: story/status.md 0.7k
- 2026-11-29 ea7cb424: step-1 context 58k; first real work at step 65 (0.43% of a week); read before it: guides/job-packs.md 2.9k, notes/_template.md 1.5k, guides/satire.md 1.4k, /home/user/Animation-/references/faces/huw-edwards/02-front-sky.jpg 1.6k, /tmp/claude-0/fp/m.jpg 1.6k, /home/user/Animation-/references/faces/huw-edwards/facepick-sheet.jpg 1.6k
- 2026-11-29 aa9809b4: step-1 context 53k; first real work at step 7 (0.06% of a week); read before it: /tmp/claude-0/-home-user-Animation-/aa9809b4-30f0-5aad-85b3-2558ad988429/scratchpad/st/still-two.jpg 1.6k, /tmp/claude-0/-home-user-Animation-/aa9809b4-30f0-5aad-85b3-2558ad988429/scratchpad/st/still-huw.jpg 1.6k, /tmp/claude-0/-home-user-Animation-/aa9809b4-30f0-5aad-85b3-2558ad988429/scratchpad/st/still-jour.jpg 1.6k
- 2026-11-30 1ea51afe: step-1 context 44k; first real work at step 64 (0.91% of a week); read before it: source/turnhead.py 3.9k, /tmp/claude-0/-home-user/1ea51afe-3e23-5cce-b20f-84fa52299b3b/scratchpad/faces.jpg 3.2k, source/views_d.py 2.8k, source/faces.py 2.7k, notes/ledger/sam/w3xnzebj.md 2.7k, source/disgraced.py 2.5k
- 2026-11-30 10e8be0c: step-1 context 53k; first real work at step 39 (0.45% of a week); read before it: guides/fix-pack.md 2.6k, source/facehouse_c.py 1.6k, source/page.py 1.1k
- 2026-11-30 483490c4: step-1 context 51k; first real work at step 15 (0.31% of a week); read before it: source/disgraced.py 3.1k, notes/disgraced.md 2.7k, guides/job-packs.md 1.8k, notes/ledger/sam/qe2d9ccu.md 1.8k, source/gta_delight_story.py 1.5k, story/disgraced-moves.txt 1.5k
- 2026-11-30 3c73831e: step-1 context 53k; first real work at step 15 (0.12% of a week); read before it: source/disgraced.py 5.5k, guides/fix-pack.md 2.1k, /tmp/claude-0/-home-user-Animation-/3c73831e-f539-56d1-97be-943adec77184/scratchpad/sheet.png 1.6k
- 2026-12-02 2c5a066f: step-1 context 51k; first real work at step 36 (0.22% of a week); read before it: notes/disgraced.md 3.3k, source/plainwords.py 2.6k, notes/ledger/sam/h5kkiuje.md 0.4k, .claude/settings.json 0.3k, notes/logs/plainwords.log 0.3k, notes/learn/plain-words/bad-9-auto-29nov.md 0.3k
- 2026-12-04 083e0f9d: step-1 context 41k; first real work at step 11 (0.12% of a week); read before it: notes/learn/acting-library/gestures.py 4.2k, notes/learn/acting-library/feelings.py 4k, notes/learn/acting-library/README.md 3.7k, notes/acting-learning.md 3.4k, source/acting.py 2.1k, notes/learn/acting-library/facerange.py 1.4k

## Repeated notes (what would have caught them)
- acting below Milburn's standard: blank faces, unseen nods | acting.face_faults and movesize on the film (it acted outside the moves kit)
- N4 Huw's lip | a check on the closed mouth's slant and hook (now huw_closed_mouth_level)
- S1 collar white bleed | shirt colour outside the flap's outline
- S2 hair edge gap and stray tick | an unbroken inked hair/skin border, no loose ink
- S1 collar white bleed | far_collar_flap_no_bleed (shirt white beside the flap)
- the take j3 called new | match takes to the film's full script LINES, not the unticked brief list

## After the film
disgraced: 20.72% of a week, against the last 3 films' average 62.7% (crowd-pool 2.0, r7 30.94, proposal-route 155.07): 0.3x.
