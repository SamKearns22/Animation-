# Ledger: r18-clipping-mend

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 7.86%; 3 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-09 | sNN8wons | app | opus | process |  | 2.32 | 8.5 | 0 | 0 |
| 2026-12-09 | c6686db8 | est | opus | auto |  | 3.89 |  | 0 | 0 |
| 2026-12-09 | 669c07d8 | est | opus | auto |  | 1.65 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-09 sNN8wons (process): 218 steps, history 283k at the end; Claude's words (thinking and writing) 37.9%, tool search 23%, start-up reading 13.8%, messages and reminders 9.2%, pictures 4.1%, small shell commands (listing, moving, copying) 3.2%, renders 2.9%, app tools (chats, files sent) 2.2%, running checks and tools 1.7%, edit results 1%, whole-file .py read 0.3%, page.py 0.2%, reading kit code 0.2%, reading chat records 0.2%
- 2026-12-09 c6686db8 (auto): 228 steps, history 286k at the end; Claude's words (thinking and writing) 35.9%, tool search 23.1%, memory lapses (re-paying for the whole chat after a gap) 12.4%, start-up reading 11.1%, messages and reminders 7.1%, pictures 2.4%, small shell commands (listing, moving, copying) 2.2%, app tools (chats, files sent) 1.9%, running checks and tools 1%, whole-file .py read 0.9%, reading notes 0.7%, edit results 0.7%, renders 0.3%, page.py 0.2%, reading kit code 0.1%
- 2026-12-09 669c07d8 (auto): 106 steps, history 191k at the end; tool search 36.9%, Claude's words (thinking and writing) 35.4%, start-up reading 10%, memory lapses (re-paying for the whole chat after a gap) 5.1%, messages and reminders 4.8%, pictures 2.7%, reading notes 1.9%, renders 0.8%, running checks and tools 0.8%, page.py 0.6%, small shell commands (listing, moving, copying) 0.5%, film-file search 0.3%, reading chat records 0.2%, app tools (chats, files sent) 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-09 sNN8wons (process): carried history 44%, Claude's words 22.6%, start-up floor 16.9%, new writes 16.5%. Biggest origins: Claude's words 46.5%, result: tool search 17.4%, start-up floor 16.9%. Leftover 0%
- 2026-12-09 c6686db8 (auto): carried history 39.5%, new writes 28.1%, Claude's words 19.5%, start-up floor 12.9%. Biggest origins: Claude's words 41.8%, result: tool search 15.3%, cache re-write 14.4%. Leftover 0%
- 2026-12-09 669c07d8 (auto): Claude's words 31.9%, new writes 27.4%, carried history 25.6%, start-up floor 15.1%. Biggest origins: Claude's words 53.4%, start-up floor 15.1%, result: tool search 13.2%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 22% of the film (1.75% of a week over 3 chats: start 1.61, re-learning 0.14; 0.58% a chat; step-1 context re-read is 13% of a chat on average); checked against the app on 1 chats: measured 3.18% vs app 2.32% (+37%). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-09 sNN8wons: step-1 context 41k; first real work at step 75 (0.86% of a week); read before it: source/world.py 6.6k, source/coplifting_grab.py 1.5k, /tmp/claude-0/s/689258986436/scratchpad/sheet-0.jpg 1.6k, /tmp/claude-0/s/689258986436/scratchpad/look1.jpg 1.6k, /tmp/claude-0/s/689258986436/scratchpad/look2.jpg 1.6k, source/data/world/coplifting/4.80-19.50/report.txt 1.1k
- 2026-12-09 c6686db8: step-1 context 41k; first real work at step 30 (0.32% of a week); read before it: source/world.py 5.3k, source/views.py 2.4k, source/clipcheck.py 2.1k, source/views_b.py 2.1k, notes/r18-clipping-mend.md 1.9k, notes/r19-true-sizes.md 1k
- 2026-12-09 669c07d8: step-1 context 42k; first real work at step 29 (0.43% of a week); read before it: source/world.py 5.7k, source/cover.py 3k, notes/r19-true-sizes.md 0.3k, guides/job-packs.md 0.2k, source/views_b.py 0.2k
