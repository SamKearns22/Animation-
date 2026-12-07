# Ledger: tool-health-fix

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 2.73%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-07 | KpFETo2G | app | opus | process |  | 2.73 | 10.0 | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-07 KpFETo2G (process): 139 steps, history 276k at the end; Claude's words (thinking and writing) 33.5%, tool search 30.9%, start-up reading 16.3%, messages and reminders 8%, renders 3.6%, small shell commands (listing, moving, copying) 2.8%, reading kit code 1.5%, app tools (chats, files sent) 1.1%, start-up and handover tools 0.7%, edit results 0.6%, page.py 0.4%, running checks and tools 0.4%, reading chat records 0.3%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-07 KpFETo2G (process): carried history 34.1%, Claude's words 24.6%, start-up floor 20.8%, new writes 20.5%. Biggest origins: Claude's words 42.9%, start-up floor 20.8%, result: tool search 18.6%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 16% of the film (0.43% of a week over 1 chats: start 0.43, re-learning 0.00; 0.43% a chat; step-1 context re-read is 16% of a chat on average); checked against the app on 1 chats: measured 2.36% vs app 2.73% (-13%).
- 2026-12-07 KpFETo2G: step-1 context 54k; first real work at step 31 (0.43% of a week); read before it: source/toolhealth.py 4.3k, source/ledger.py 2.2k, source/handover.py 1.9k, .claude/hooks/costwatch.py 1.6k, source/plangate.py 1.4k, notes/catalogue-finder-job.md 1k
