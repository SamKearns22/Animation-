# Ledger: r18-clipping-mend

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 5.69%; 3 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-09 | sNN8wons | app | opus | process |  | 2.32 | 8.5 | 0 | 0 |
| 2026-12-09 | c6686db8 | est | opus | auto |  | 3.27 |  | 0 | 0 |
| 2026-12-09 | 669c07d8 | est | opus | auto |  | 0.1 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-09 sNN8wons (process): 218 steps, history 283k at the end; Claude's words (thinking and writing) 37.9%, tool search 23%, start-up reading 13.8%, messages and reminders 9.2%, pictures 4.1%, small shell commands (listing, moving, copying) 3.2%, renders 2.9%, app tools (chats, files sent) 2.2%, running checks and tools 1.7%, edit results 1%, whole-file .py read 0.3%, page.py 0.2%, reading kit code 0.2%, reading chat records 0.2%
- 2026-12-09 c6686db8 (auto): 224 steps, history 282k at the end; Claude's words (thinking and writing) 40.4%, tool search 27.1%, start-up reading 12.5%, messages and reminders 7.8%, pictures 2.8%, small shell commands (listing, moving, copying) 2.6%, app tools (chats, files sent) 2.2%, running checks and tools 1.1%, whole-file .py read 1%, reading notes 0.8%, edit results 0.8%, renders 0.4%, page.py 0.2%, tool lookups 0.1%, reading kit code 0.1%
- 2026-12-09 669c07d8 (auto): 9 steps, history 54k at the end; start-up reading 41.4%, Claude's words (thinking and writing) 23.4%, tool search 21.5%, running checks and tools 9.6%, messages and reminders 4.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-09 sNN8wons (process): carried history 44%, Claude's words 22.6%, start-up floor 16.9%, new writes 16.5%. Biggest origins: Claude's words 46.5%, result: tool search 17.4%, start-up floor 16.9%. Leftover 0%
- 2026-12-09 c6686db8 (auto): carried history 45.8%, Claude's words 23%, new writes 16.1%, start-up floor 15.1%. Biggest origins: Claude's words 49%, result: tool search 17.9%, start-up floor 15.1%. Leftover 0%
- 2026-12-09 669c07d8 (auto): start-up floor 48.7%, new writes 27.3%, Claude's words 21.4%, carried history 2.6%. Biggest origins: start-up floor 48.7%, Claude's words 27.6%, result: tool search 18.9%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 23% of the film (1.28% of a week over 3 chats: start 1.18, re-learning 0.10; 0.43% a chat; step-1 context re-read is 15% of a chat on average); checked against the app on 1 chats: measured 3.18% vs app 2.32% (+37%).
- 2026-12-09 sNN8wons: step-1 context 41k; first real work at step 75 (0.86% of a week); read before it: source/world.py 6.6k, source/coplifting_grab.py 1.5k, /tmp/claude-0/s/689258986436/scratchpad/sheet-0.jpg 1.6k, /tmp/claude-0/s/689258986436/scratchpad/look1.jpg 1.6k, /tmp/claude-0/s/689258986436/scratchpad/look2.jpg 1.6k, source/data/world/coplifting/4.80-19.50/report.txt 1.1k
- 2026-12-09 c6686db8: step-1 context 41k; first real work at step 30 (0.32% of a week); read before it: source/world.py 5.3k, source/views.py 2.4k, source/clipcheck.py 2.1k, source/views_b.py 2.1k, notes/r18-clipping-mend.md 1.9k, notes/r19-true-sizes.md 1k
- 2026-12-09 669c07d8: step-1 context 42k; first real work at step None (None% of a week); read before it: notes/r19-true-sizes.md 0.3k, guides/job-packs.md 0.2k
