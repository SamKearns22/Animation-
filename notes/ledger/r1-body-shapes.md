# Ledger: r1-body-shapes

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 1.79%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-17 | NqmiFtWR | app | opus | process |  | 1.79 | 6.55 | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-17 NqmiFtWR (process): 67 steps, history 144k at the end; Claude's words (thinking and writing) 31.9%, tool search 29.5%, start-up reading 18.4%, messages and reminders 4.6%, renders 3.6%, film-file search 2.8%, pictures 2.8%, page.py 1.8%, reading notes 1.8%, edit results 1.7%, helper results 1.2%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-17 NqmiFtWR (process): Claude's words 29.9%, start-up floor 26.4%, new writes 23.8%, carried history 19.9%. Biggest origins: Claude's words 45.7%, start-up floor 26.4%, result: tool search 12.4%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 26% of the film (0.46% of a week over 1 chats: start 0.46, re-learning 0.00; 0.46% a chat; step-1 context re-read is 16% of a chat on average); checked against the app on 1 chats: measured 0.92% vs app 1.79% (-49%).
- 2026-12-17 NqmiFtWR: step-1 context 44k; first real work at step 32 (0.46% of a week); read before it: source/people.py 3.4k, source/castsheet.py 2.7k, notes/proposals/body-shapes.md 2.5k, source/body.py 1.6k, /tmp/claude-0/s/376077105991/scratchpad/r1/out/t2_m_heavy.png 1.6k, notes/proposals/body-shapes/state.json 0.8k
