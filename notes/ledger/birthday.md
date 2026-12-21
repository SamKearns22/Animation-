# Ledger: birthday

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 6.52%; 3 chats, 0 rounds, 9 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-21 | a1c0ae41 | est | opus | auto |  | 3.52 |  | 2 | 0 |
| 2026-12-21 | 89a89bae | est | opus | auto |  | 2.95 |  | 7 | 0 |
| 2026-12-21 | 2685e282 | est | sonnet | auto |  | 0.05 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-21 a1c0ae41 (auto): 151 steps, history 322k at the end; Claude's words (thinking and writing) 30.5%, tool search 18.9%, memory lapses (re-paying for the whole chat after a gap) 16.2%, start-up reading 12.6%, renders 6.2%, messages and reminders 4.3%, pictures 3.3%, app tools (chats, files sent) 2.6%, small shell commands (listing, moving, copying) 2.2%, film-file search 1.6%, edit results 1%, reading kit code 0.4%, page.py 0.1%, routine 0.1%
- 2026-12-21 89a89bae (auto): 256 steps, history 308k at the end; Claude's words (thinking and writing) 28.3%, memory lapses (re-paying for the whole chat after a gap) 16.9%, start-up reading 16.2%, messages and reminders 11.5%, film-file search 8.1%, tool search 6.7%, pictures 6.1%, running checks and tools 2.8%, app tools (chats, files sent) 1.2%, renders 0.9%, small shell commands (listing, moving, copying) 0.8%, routine 0.5%, reading notes 0.1%
- 2026-12-21 2685e282 (auto): 8 steps, history 70k at the end; start-up reading 67.9%, Claude's words (thinking and writing) 12.6%, tool search 12.1%, messages and reminders 3.7%, app tools (chats, files sent) 1.8%, routine 1.2%, tool lookups 0.7%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-21 a1c0ae41 (auto): new writes 36.3%, carried history 26.7%, Claude's words 21.5%, start-up floor 15.5%. Biggest origins: Claude's words 37.4%, cache re-write 19.9%, start-up floor 15.5%. Leftover 0%
- 2026-12-21 89a89bae (auto): carried history 35.5%, new writes 30.1%, start-up floor 18.4%, Claude's words 16%. Biggest origins: Claude's words 32.2%, cache re-write 19.2%, start-up floor 18.4%. Leftover 0%
- 2026-12-21 2685e282 (auto): start-up floor 68.8%, new writes 19.6%, Claude's words 10.2%, carried history 1.4%. Biggest origins: start-up floor 68.8%, Claude's words 12.8%, result: tool search 7.6%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 11% of the film (0.70% of a week over 3 chats: start 0.70, re-learning 0.00; 0.23% a chat; step-1 context re-read is 16% of a chat on average).
- 2026-12-21 a1c0ae41: step-1 context 57k; first real work at step 46 (0.6% of a week); read before it: source/shocking.py 8.2k, guides/job-packs.md 3.2k, source/people.py 2.5k, source/shocking_cast.py 1.9k, /tmp/upl/f1.png 1.6k, /tmp/upl/shock_sheet.jpg 1.6k
- 2026-12-21 89a89bae: step-1 context 60k; first real work at step 3 (0.07% of a week); read before it: 
- 2026-12-21 2685e282: step-1 context 60k; first real work at step 3 (0.03% of a week); read before it: 
