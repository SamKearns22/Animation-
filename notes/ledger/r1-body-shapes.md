# Ledger: r1-body-shapes

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 2.81%; 2 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-17 | NqmiFtWR | app | opus | process |  | 2.81 | 10.28 | 0 | 0 |
| 2026-12-17 | CytrVCiE | app | opus | process |  | 0.0 | 0.0 | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-17 NqmiFtWR (process): 103 steps, history 180k at the end; Claude's words (thinking and writing) 33.9%, tool search 26.1%, start-up reading 16.7%, messages and reminders 5.7%, pictures 3.8%, reading notes 2.6%, renders 2.5%, film-file search 2%, page.py 1.8%, app tools (chats, files sent) 1.3%, whole-file .py read 1.2%, edit results 1.1%, helper results 0.9%, reading kit code 0.2%, reading chat records 0.2%
- 2026-12-17 CytrVCiE (process): 29 steps, history 104k at the end; start-up reading 30.1%, Claude's words (thinking and writing) 25.9%, tool search 22.9%, reading notes 7.3%, pictures 6.8%, messages and reminders 3.3%, whole-file .py read 2.6%, git and saving 0.8%, page.py 0.4%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-17 NqmiFtWR (process): Claude's words 28%, carried history 27.9%, start-up floor 23%, new writes 21.1%. Biggest origins: Claude's words 46.8%, start-up floor 23%, result: tool search 12.8%. Leftover 0%
- 2026-12-17 CytrVCiE (process): start-up floor 36.6%, new writes 29.8%, Claude's words 22.6%, carried history 11%. Biggest origins: start-up floor 36.6%, Claude's words 31.5%, result: tool search 18.6%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 16% of the film (0.46% of a week over 2 chats: start 0.46, re-learning 0.00; 0.23% a chat; step-1 context re-read is 20% of a chat on average); checked against the app on 2 chats: measured 1.74% vs app 2.81% (-38%).
- 2026-12-17 NqmiFtWR: step-1 context 44k; first real work at step 32 (0.46% of a week); read before it: source/people.py 3.4k, source/castsheet.py 2.7k, notes/proposals/body-shapes.md 2.5k, source/body.py 1.6k, /tmp/claude-0/s/376077105991/scratchpad/r1/out/t2_m_heavy.png 1.6k, notes/proposals/body-shapes/state.json 0.8k
- 2026-12-17 CytrVCiE: step-1 context 57k; first real work at step None (None% of a week); read before it: notes/plans/r1-body-shapes.md 3.4k, /tmp/claude-limits/sheet.jpg 3.2k, /tmp/claude-0/s/737438300890/scratchpad/r1/p1-men.jpg 1.6k, /tmp/claude-0/s/737438300890/scratchpad/full.jpg 1.6k, notes/proposals/body-shapes/trial/sheet.py 1.2k, /tmp/claude-0/s/737438300890/scratchpad/ath.jpg 1.6k
