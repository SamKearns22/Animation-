# Ledger: r13-limits

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 0.41%; 1 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-09 | ubNFowSo | app | opus | process |  | 0.41 | 1.5 | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-09 ubNFowSo (process): 28 steps, history 81k at the end; tool search 30.9%, Claude's words (thinking and writing) 29.8%, start-up reading 20.1%, renders 9%, messages and reminders 3.4%, whole-file .py read 2.5%, edit results 2.1%, pictures 1.2%, small shell commands (listing, moving, copying) 1.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-09 ubNFowSo (process): Claude's words 31%, start-up floor 29.1%, new writes 28.8%, carried history 11.1%. Biggest origins: Claude's words 43.2%, start-up floor 29.1%, result: tool search 18.3%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 37% of the film (0.15% of a week over 1 chats: start 0.15, re-learning 0.00; 0.15% a chat; step-1 context re-read is 19% of a chat on average); checked against the app on 1 chats: measured 0.30% vs app 0.41% (-27%).
- 2026-12-09 ubNFowSo: step-1 context 41k; first real work at step 11 (0.15% of a week); read before it: .claude/hooks/limits.py 3.9k, .claude/settings.json 3.7k, /tmp/claude-0/s/727784915653/scratchpad/b.png 1.6k, source/toolhealth.py 1.3k, source/plangate.py 0.9k, /tmp/claude-0/s/727784915653/scratchpad/a.png 0.1k
