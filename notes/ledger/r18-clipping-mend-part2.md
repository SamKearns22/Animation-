# Ledger: r18-clipping-mend-part2

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 0.74%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-09 | sNN8wons | app | opus | process |  | 0.74 | 2.7 | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-09 sNN8wons (process): 171 steps, history 250k at the end; Claude's words (thinking and writing) 35.7%, tool search 25.4%, start-up reading 14.3%, messages and reminders 7.9%, pictures 4%, small shell commands (listing, moving, copying) 4%, renders 3.6%, running checks and tools 1.6%, app tools (chats, files sent) 1.4%, edit results 1%, whole-file .py read 0.5%, reading kit code 0.3%, page.py 0.2%, reading chat records 0.2%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-09 sNN8wons (process): carried history 37%, Claude's words 25.2%, new writes 19.2%, start-up floor 18.6%. Biggest origins: Claude's words 46.4%, start-up floor 18.6%, result: tool search 18.1%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 116% of the film (0.86% of a week over 1 chats: start 0.86, re-learning 0.00; 0.86% a chat; step-1 context re-read is 15% of a chat on average); checked against the app on 1 chats: measured 2.37% vs app 0.74% (+220%). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-12-09 sNN8wons: step-1 context 41k; first real work at step 75 (0.86% of a week); read before it: source/world.py 6.6k, source/coplifting_grab.py 1.5k, /tmp/claude-0/s/689258986436/scratchpad/sheet-0.jpg 1.6k, /tmp/claude-0/s/689258986436/scratchpad/look1.jpg 1.6k, /tmp/claude-0/s/689258986436/scratchpad/look2.jpg 1.6k, source/data/world/coplifting/4.80-19.50/report.txt 1.1k
