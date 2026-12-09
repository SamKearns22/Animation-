# Ledger: r18-clipping-mend

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 4.16%; 2 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-09 | sNN8wons | app | opus | process |  | 2.32 | 8.5 | 0 | 0 |
| 2026-12-09 | c6686db8 | est | opus | auto |  | 1.84 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-09 sNN8wons (process): 195 steps, history 268k at the end; Claude's words (thinking and writing) 37.1%, tool search 24.2%, start-up reading 14%, messages and reminders 8.6%, pictures 4%, small shell commands (listing, moving, copying) 3.5%, renders 3.1%, app tools (chats, files sent) 1.8%, running checks and tools 1.6%, edit results 1.2%, whole-file .py read 0.4%, reading kit code 0.3%, page.py 0.2%, reading chat records 0.2%
- 2026-12-09 c6686db8 (auto): 140 steps, history 209k at the end; Claude's words (thinking and writing) 37%, tool search 31.1%, start-up reading 13.1%, messages and reminders 5.7%, small shell commands (listing, moving, copying) 3.3%, pictures 2.8%, app tools (chats, files sent) 2%, edit results 1.4%, running checks and tools 1.3%, whole-file .py read 1.2%, reading notes 0.7%, page.py 0.1%, tool lookups 0.1%, reading kit code 0.1%, git and saving 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-09 sNN8wons (process): carried history 40.7%, Claude's words 24%, new writes 17.7%, start-up floor 17.6%. Biggest origins: Claude's words 46.7%, result: tool search 17.7%, start-up floor 17.6%. Leftover 0%
- 2026-12-09 c6686db8 (auto): carried history 35.7%, Claude's words 27.2%, new writes 19.9%, start-up floor 17.3%. Biggest origins: Claude's words 48.9%, result: tool search 18.2%, start-up floor 17.3%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 30% of the film (1.25% of a week over 2 chats: start 1.18, re-learning 0.07; 0.62% a chat; step-1 context re-read is 15% of a chat on average); checked against the app on 1 chats: measured 2.79% vs app 2.32% (+20%). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-09 sNN8wons: step-1 context 41k; first real work at step 75 (0.86% of a week); read before it: source/world.py 6.6k, source/coplifting_grab.py 1.5k, /tmp/claude-0/s/689258986436/scratchpad/sheet-0.jpg 1.6k, /tmp/claude-0/s/689258986436/scratchpad/look1.jpg 1.6k, /tmp/claude-0/s/689258986436/scratchpad/look2.jpg 1.6k, source/data/world/coplifting/4.80-19.50/report.txt 1.1k
- 2026-12-09 c6686db8: step-1 context 41k; first real work at step 30 (0.32% of a week); read before it: source/world.py 5.3k, source/views.py 2.4k, source/clipcheck.py 2.1k, source/views_b.py 2.1k, notes/r18-clipping-mend.md 1.9k, notes/r19-true-sizes.md 1k
