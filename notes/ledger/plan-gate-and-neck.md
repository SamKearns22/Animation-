# Ledger: plan-gate-and-neck

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 1.69%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-06 | vA4B5Gqu | app | opus | process |  | 1.69 | 6.17 | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-06 vA4B5Gqu (process): 125 steps, history 208k at the end; Claude's words (thinking and writing) 33.6%, tool search 30.3%, start-up reading 19.1%, pictures 5.4%, messages and reminders 4.3%, edit results 2.7%, running checks and tools 1.7%, page.py 1.5%, small shell commands (listing, moving, copying) 0.8%, reading notes 0.4%, app tools (chats, files sent) 0.2%, renders 0.1%, reading chat records 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-06 vA4B5Gqu (process): carried history 29%, Claude's words 26.2%, start-up floor 25.7%, new writes 19%. Biggest origins: Claude's words 45.1%, start-up floor 25.7%, result: tool search 14.1%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 16% of the film (0.27% of a week over 1 chats: start 0.27, re-learning 0.00; 0.27% a chat; step-1 context re-read is 19% of a chat on average); checked against the app on 1 chats: measured 1.77% vs app 1.69% (+5%).
- 2026-12-06 vA4B5Gqu: step-1 context 54k; first real work at step 14 (0.27% of a week); read before it: .claude/settings.json 1.7k, source/kittests.py 1k, guides/job-packs.md 0.7k, notes/next-jobs.md 0.7k, source/humancheck.py 0.7k, .claude/hooks/triggerguard.py 0.7k
