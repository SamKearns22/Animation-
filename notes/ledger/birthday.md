# Ledger: birthday

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 4.29%; 2 chats, 0 rounds, 8 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-21 | a1c0ae41 | est | opus | auto |  | 2.8 |  | 2 | 0 |
| 2026-12-21 | 89a89bae | est | sonnet | auto |  | 1.49 |  | 6 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-21 a1c0ae41 (auto): 149 steps, history 319k at the end; Claude's words (thinking and writing) 35.2%, tool search 23.6%, start-up reading 14.6%, renders 7.8%, messages and reminders 4.9%, pictures 4.1%, app tools (chats, files sent) 3.2%, small shell commands (listing, moving, copying) 2.8%, film-file search 2%, edit results 1.3%, reading kit code 0.4%, page.py 0.1%, routine 0.1%
- 2026-12-21 89a89bae (auto): 214 steps, history 257k at the end; Claude's words (thinking and writing) 28.9%, start-up reading 23.8%, messages and reminders 14.2%, tool search 9.8%, pictures 8.2%, film-file search 5.9%, running checks and tools 5.1%, app tools (chats, files sent) 1.2%, renders 0.9%, small shell commands (listing, moving, copying) 0.9%, routine 0.8%, reading notes 0.2%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-21 a1c0ae41 (auto): carried history 33.1%, Claude's words 26.9%, new writes 20.5%, start-up floor 19.4%. Biggest origins: Claude's words 46.7%, start-up floor 19.4%, result: tool search 16.6%. Leftover 0%
- 2026-12-21 89a89bae (auto): carried history 39.7%, start-up floor 28.2%, Claude's words 17.9%, new writes 14.2%. Biggest origins: Claude's words 34.3%, start-up floor 28.2%, messages and reminders 16.8%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 16% of the film (0.67% of a week over 2 chats: start 0.67, re-learning 0.00; 0.33% a chat; step-1 context re-read is 19% of a chat on average).
- 2026-12-21 a1c0ae41: step-1 context 57k; first real work at step 46 (0.6% of a week); read before it: source/shocking.py 8.2k, guides/job-packs.md 3.2k, source/people.py 2.5k, source/shocking_cast.py 1.9k, /tmp/upl/f1.png 1.6k, /tmp/upl/shock_sheet.jpg 1.6k
- 2026-12-21 89a89bae: step-1 context 60k; first real work at step 3 (0.07% of a week); read before it: 
