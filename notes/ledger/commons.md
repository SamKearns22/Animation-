# Ledger: commons

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 29.15%; 12 chats, 0 rounds, 13 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-18 | 2a921805 | est | opus | auto |  | 2.62 |  | 0 | 0 |
| 2026-12-18 | 861682c9 | est | opus | auto |  | 2.53 |  | 0 | 0 |
| 2026-12-19 | a0597b6c | est | opus | auto |  | 2.41 |  | 0 | 0 |
| 2026-12-19 | b15cc0d4 | est | opus | auto |  | 1.45 |  | 0 | 0 |
| 2026-12-19 | 8398688a | est | opus | auto |  | 2.22 |  | 0 | 0 |
| 2026-12-19 | 4cd22a45 | est | opus | auto |  | 2.73 |  | 0 | 0 |
| 2026-12-19 | 72966a35 | est | opus | auto |  | 0.79 |  | 0 | 0 |
| 2026-12-20 | 9f875a0e | est | opus | auto |  | 3.13 |  | 0 | 0 |
| 2026-12-20 | 40aaf320 | est | opus | auto |  | 2.43 |  | 1 | 0 |
| 2026-12-20 | 1e5d6c1f | est | opus | auto |  | 2.78 |  | 0 | 0 |
| 2026-12-20 | 3cbc74d3 | est | opus | auto |  | 3.43 |  | 12 | 0 |
| 2026-12-20 | 33590c4a | est | opus | auto |  | 2.63 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-18 2a921805 (auto): 145 steps, history 272k at the end; Claude's words (thinking and writing) 39.8%, film-file search 14.3%, tool search 12.6%, start-up reading 9.8%, pictures 7.5%, small shell commands (listing, moving, copying) 5.4%, messages and reminders 4.2%, whole-file .py read 2%, running checks and tools 1.8%, reading notes 0.8%, page.py 0.5%, app tools (chats, files sent) 0.5%, helper results 0.3%, renders 0.2%, reading chat records 0.2%, reading kit code 0.2%
- 2026-12-18 861682c9 (auto): 145 steps, history 278k at the end; Claude's words (thinking and writing) 38.2%, tool search 14.2%, start-up reading 10.2%, pictures 9.5%, messages and reminders 4.1%, whole-file .py read 4%, edit results 4%, small shell commands (listing, moving, copying) 3.9%, app tools (chats, files sent) 3.4%, renders 2.7%, running checks and tools 2.4%, reading kit code 1.9%, reading notes 1%, film-file search 0.2%, helper results 0.2%, page.py 0.1%, tool lookups 0.1%, reading chat records 0.1%
- 2026-12-19 a0597b6c (auto): 128 steps, history 264k at the end; Claude's words (thinking and writing) 36.1%, tool search 35.1%, start-up reading 16%, messages and reminders 4.1%, pictures 3.9%, renders 2.3%, page.py 0.6%, small shell commands (listing, moving, copying) 0.6%, film-file search 0.5%, app tools (chats, files sent) 0.5%, helper results 0.2%, reading kit code 0.1%
- 2026-12-19 b15cc0d4 (auto): 95 steps, history 178k at the end; Claude's words (thinking and writing) 28.1%, tool search 27.3%, memory lapses (re-paying for the whole chat after a gap) 15.8%, start-up reading 14.3%, pictures 5.5%, messages and reminders 5.2%, renders 2%, edit results 1.1%, app tools (chats, files sent) 0.6%, reading notes 0.1%
- 2026-12-19 8398688a (auto): 150 steps, history 261k at the end; Claude's words (thinking and writing) 33.6%, tool search 26.6%, start-up reading 15.7%, messages and reminders 6.8%, pictures 5.1%, small shell commands (listing, moving, copying) 4.3%, whole-file .py read 1.3%, renders 1.2%, reading notes 1.1%, film-file search 1%, edit results 1%, app tools (chats, files sent) 0.9%, running checks and tools 0.5%, page.py 0.3%, reading kit code 0.3%, tool lookups 0.1%
- 2026-12-19 4cd22a45 (auto): 157 steps, history 270k at the end; Claude's words (thinking and writing) 32.1%, tool search 22.5%, start-up reading 14.9%, messages and reminders 10.8%, pictures 6.8%, film-file search 3.5%, renders 2.9%, helper results 2.1%, app tools (chats, files sent) 1.6%, reading chat records 1%, small shell commands (listing, moving, copying) 0.6%, reading notes 0.6%, page.py 0.3%, reading kit code 0.3%, tool lookups 0.1%
- 2026-12-19 72966a35 (auto): 62 steps, history 118k at the end; Claude's words (thinking and writing) 26.7%, start-up reading 17.1%, memory lapses (re-paying for the whole chat after a gap) 17.1%, tool search 14.6%, renders 5.7%, messages and reminders 5.2%, film-file search 3.4%, reading chat records 2.7%, pictures 2.1%, app tools (chats, files sent) 1.9%, reading kit code 1.8%, reading notes 1.1%, page.py 0.6%, small shell commands (listing, moving, copying) 0.2%
- 2026-12-20 9f875a0e (auto): 177 steps, history 277k at the end; messages and reminders 32.7%, Claude's words (thinking and writing) 27.2%, tool search 15.9%, start-up reading 7.2%, pictures 3.6%, renders 3.5%, small shell commands (listing, moving, copying) 2.5%, app tools (chats, files sent) 1.6%, edit results 1%, film-file search 0.9%, running checks and tools 0.8%, reading kit code 0.7%, whole-file .py read 0.6%, reading notes 0.6%, page.py 0.5%, reading chat records 0.4%
- 2026-12-20 40aaf320 (auto): 177 steps, history 244k at the end; Claude's words (thinking and writing) 37.5%, tool search 27.2%, start-up reading 12.7%, pictures 5.9%, messages and reminders 5.6%, renders 3.2%, reading chat records 1.8%, small shell commands (listing, moving, copying) 1.5%, app tools (chats, files sent) 1.5%, running checks and tools 1.3%, film-file search 0.8%, whole-file .py read 0.4%, page.py 0.3%, helper results 0.2%
- 2026-12-20 1e5d6c1f (auto): 169 steps, history 268k at the end; Claude's words (thinking and writing) 39.6%, tool search 34.3%, start-up reading 10.9%, messages and reminders 6.1%, renders 3.3%, pictures 2.4%, reading chat records 0.7%, whole-file .py read 0.6%, page.py 0.6%, running checks and tools 0.5%, app tools (chats, files sent) 0.4%, film-file search 0.2%, reading notes 0.2%, routine 0.1%, helper results 0.1%, reading kit code 0.1%
- 2026-12-20 3cbc74d3 (auto): 160 steps, history 290k at the end; Claude's words (thinking and writing) 32%, memory lapses (re-paying for the whole chat after a gap) 14.7%, start-up reading 13.8%, film-file search 9.9%, tool search 9.5%, pictures 6.3%, running checks and tools 4.8%, messages and reminders 3.9%, reading notes 1.4%, renders 1.1%, small shell commands (listing, moving, copying) 1%, whole-file .py read 0.6%, app tools (chats, files sent) 0.4%, edit results 0.2%, reading kit code 0.2%, reading chat records 0.1%, reading guides 0.1%, git and saving 0.1%
- 2026-12-20 33590c4a (auto): 166 steps, history 268k at the end; Claude's words (thinking and writing) 37.7%, tool search 17.9%, start-up reading 15.8%, film-file search 9.3%, pictures 6.6%, messages and reminders 5.2%, small shell commands (listing, moving, copying) 2.4%, page.py 1.6%, renders 1.4%, reading notes 0.8%, running checks and tools 0.6%, app tools (chats, files sent) 0.3%, reading kit code 0.2%, edit results 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-18 2a921805 (auto): carried history 37%, Claude's words 29.6%, new writes 19.7%, start-up floor 13.7%. Biggest origins: Claude's words 55.5%, start-up floor 13.7%, result: pictures 11.2%. Leftover 0%
- 2026-12-18 861682c9 (auto): carried history 35.5%, Claude's words 29.9%, new writes 20.6%, start-up floor 14%. Biggest origins: Claude's words 52.5%, start-up floor 14%, result: pictures 12.9%. Leftover 0%
- 2026-12-19 a0597b6c (auto): carried history 31.9%, Claude's words 27.5%, start-up floor 21.5%, new writes 19.1%. Biggest origins: Claude's words 48.6%, start-up floor 21.5%, result: tool search 17.5%. Leftover 0%
- 2026-12-19 b15cc0d4 (auto): new writes 38.7%, carried history 23.8%, Claude's words 20.6%, start-up floor 17%. Biggest origins: Claude's words 33.3%, cache re-write 18.7%, result: tool search 17.3%. Leftover 0%
- 2026-12-19 8398688a (auto): carried history 35%, Claude's words 24.1%, new writes 21.2%, start-up floor 19.7%. Biggest origins: Claude's words 42.2%, result: tool search 19.8%, start-up floor 19.7%. Leftover 0%
- 2026-12-19 4cd22a45 (auto): carried history 38.5%, new writes 22.5%, Claude's words 21.2%, start-up floor 17.8%. Biggest origins: Claude's words 38.4%, start-up floor 17.8%, result: tool search 16.3%. Leftover 0%
- 2026-12-19 72966a35 (auto): new writes 41.5%, Claude's words 22.4%, start-up floor 21.7%, carried history 14.3%. Biggest origins: Claude's words 33.9%, start-up floor 21.7%, cache re-write 21.7%. Leftover 0%
- 2026-12-20 9f875a0e (auto): carried history 37.7%, new writes 31.3%, Claude's words 21.9%, start-up floor 9.1%. Biggest origins: messages and reminders 41.2%, Claude's words 34.3%, start-up floor 9.1%. Leftover 0%
- 2026-12-20 40aaf320 (auto): carried history 35.9%, Claude's words 28.1%, new writes 18%, start-up floor 18%. Biggest origins: Claude's words 53.3%, start-up floor 18%, result: tool search 10.6%. Leftover 0%
- 2026-12-20 1e5d6c1f (auto): carried history 39.3%, Claude's words 27.8%, new writes 17.7%, start-up floor 15.1%. Biggest origins: Claude's words 55%, result: tool search 16.4%, start-up floor 15.1%. Leftover 0%
- 2026-12-20 3cbc74d3 (auto): new writes 33%, carried history 28.9%, Claude's words 21.1%, start-up floor 17%. Biggest origins: Claude's words 39.5%, cache re-write 18.2%, start-up floor 17%. Leftover 0%
- 2026-12-20 33590c4a (auto): carried history 37.1%, Claude's words 25.1%, start-up floor 20.6%, new writes 17.3%. Biggest origins: Claude's words 49.2%, start-up floor 20.6%, result: tool search 8.8%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 19% of the film (5.58% of a week over 12 chats: start 5.31, re-learning 0.27; 0.46% a chat; step-1 context re-read is 15% of a chat on average).
- 2026-12-18 2a921805: step-1 context 44k; first real work at step 29 (0.45% of a week); read before it: source/commons_set.py 7k, /tmp/claude-0/s/727759601402/scratchpad/lu/g115400.jpg 1.8k, /tmp/claude-0/s/727759601402/scratchpad/lu/c1.jpg 1.8k, /tmp/claude-0/s/727759601402/scratchpad/lu/c9.jpg 1.8k, /home/user/Animation-/references/commons/stills-hd/115100.jpg 1.6k, guides/job-packs.md 0.5k
- 2026-12-18 861682c9: step-1 context 44k; first real work at step 64 (0.91% of a week); read before it: notes/commons/construction-plan.md 3.3k, source/sets.py 4k, notes/commons/camera-angles.jpg 1.6k, source/prepper_set.py 1.9k, /tmp/claude-0/s/606228183539/scratchpad/compare2.jpg 1.8k, /tmp/claude-0/s/606228183539/scratchpad/portraits_sheet.jpg 1.6k
- 2026-12-19 a0597b6c: step-1 context 59k; first real work at step 32 (0.62% of a week); read before it: source/hair3d.py 10.4k, notes/commons/construction-plan.md 5.2k, guides/pose-kits.md 2.2k, notes/commons/front-benchers.jpg 1.6k, guides/job-packs.md 0.9k, guides/methods.md 0.9k
- 2026-12-19 b15cc0d4: step-1 context 45k; first real work at step 25 (0.28% of a week); read before it: source/hair3d.py 8.6k, source/people.py 3.5k, notes/commons/long-hair-hairline-before-after.jpg 1.6k, source/hairpractice.py 1.4k, source/dumbsday_heads.py 0.9k, source/kittests_drawing.py 0.5k
- 2026-12-19 8398688a: step-1 context 45k; first real work at step 125 (1.72% of a week); read before it: notes/dumbsday-likeness-handover.md 3.7k, notes/commons/construction-plan.md 2.2k, source/hair3d.py 3.3k, source/likeness.py 2k, notes/commons/front-benchers.jpg 1.6k, /tmp/claude-0/s/909470390826/scratchpad/tvsheet.jpg 1.6k
- 2026-12-19 4cd22a45: step-1 context 45k; first real work at step 20 (0.2% of a week); read before it: source/facepick.py 2.1k, story/commons-people.txt 1.7k, notes/commons/front-bench-cast-v1.jpg 1.6k, notes/commons/construction-plan.md 1.4k, notes/commons.md 0.9k, notes/faces-work/commons/burghart.log 0.5k
- 2026-12-19 72966a35: step-1 context 45k; first real work at step 23 (0.23% of a week); read before it: source/facepick.py 3.7k, source/commons_cast.py 1.7k, notes/commons/construction-plan.md 0.9k, notes/commons.md 0.2k
- 2026-12-20 9f875a0e: step-1 context 45k; first real work at step 11 (0.11% of a week); read before it: notes/commons/construction-plan.md 1.4k
- 2026-12-20 40aaf320: step-1 context 45k; first real work at step 37 (0.3% of a week); read before it: source/gown.py 2.2k, notes/commons/speaker-gown-v1.jpg 1.6k, notes/commons/construction-plan.md 1.4k, notes/commons/critique/spec.json 1.1k, source/commons_set.py 0.7k
- 2026-12-20 1e5d6c1f: step-1 context 45k; first real work at step 5 (0.06% of a week); read before it: 
- 2026-12-20 3cbc74d3: step-1 context 58k; first real work at step 23 (0.34% of a week); read before it: notes/dumbsday-lessons.md 2.5k, source/handover.py 2.2k, notes/commons/construction-plan.md 1.7k, notes/commons.md 1.7k, source/kitfilm.py 1.6k, source/kittests_dumbsday_lessons.py 0.7k
- 2026-12-20 33590c4a: step-1 context 60k; first real work at step 6 (0.09% of a week); read before it: notes/commons/construction-plan.md 0.9k, guides/job-packs.md 0.7k, source/commons_crowd.py 0.7k
