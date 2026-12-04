# Ledger: one-route-kit

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate 14.0% of a week; spent 9.04% (-4.96); 7 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-20 | 474881c3 | est | sonnet | auto |  | 0.25 |  | 0 | 0 |
| 2026-11-20 | e3a7708e | est | sonnet | auto |  | 0.98 |  | 0 | 0 |
| 2026-11-20 | 4487bc3c | est | opus | auto |  | 2.57 |  | 0 | 0 |
| 2026-11-20 | fba25ad9 | est | opus | auto |  | 2.51 |  | 0 | 0 |
| 2026-11-20 | a6a1cd8c | est | opus | auto |  | 1.81 |  | 0 | 0 |
| 2026-11-20 | d71e0d91 | est | haiku | auto |  | 0.02 |  | 0 | 0 |
| 2026-12-03 | 1d527334 | est | opus | auto |  | 0.9 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-11-20 474881c3 (auto): 33 steps, history 132k at the end; other 65.5%, tool search 27.5%, renders 3.2%, pictures 1.9%, whole-file .py read 1.8%
- 2026-11-20 e3a7708e (auto): 122 steps, history 229k at the end; other 69.8%, tool search 26%, renders 2.9%, pictures 1.2%
- 2026-11-20 4487bc3c (auto): 143 steps, history 287k at the end; other 64.8%, tool search 34.8%, whole-file .py read 0.4%
- 2026-11-20 fba25ad9 (auto): 161 steps, history 283k at the end; other 65.2%, tool search 21.9%, pictures 10.7%, renders 1.2%, whole-file .py read 0.6%, page.py 0.4%
- 2026-11-20 a6a1cd8c (auto): 88 steps, history 279k at the end; other 60.6%, tool search 28.4%, renders 5.6%, pictures 5.2%, page.py 0.2%
- 2026-11-20 d71e0d91 (auto): 6 steps, history 91k at the end; other 79.7%, tool search 20.3%
- 2026-12-03 1d527334 (auto): 68 steps, history 153k at the end; tool search 35.6%, Claude's words (thinking and writing) 35.2%, start-up reading 14.1%, renders 5%, reading chat records 3.4%, app tools (chats, files sent) 1.4%, reading kit code 1.4%, whole-file .py read 1.1%, messages and reminders 1%, small shell commands (listing, moving, copying) 0.7%, edit results 0.6%, pictures 0.4%, tool lookups 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-11-20 474881c3 (auto): start-up floor 39.5%, Claude's words 30.1%, new writes 22.1%, carried history 8.3%. Biggest origins: Claude's words 40.5%, start-up floor 39.5%, result: tool search 14.3%. Leftover 0%
- 2026-11-20 e3a7708e (auto): start-up floor 29.7%, carried history 27.2%, Claude's words 26.7%, new writes 16.4%. Biggest origins: Claude's words 43.1%, start-up floor 29.7%, result: tool search 14.7%. Leftover 0%
- 2026-11-20 4487bc3c (auto): carried history 33.4%, Claude's words 24.8%, start-up floor 24.4%, new writes 17.4%. Biggest origins: Claude's words 46.9%, start-up floor 24.4%, result: tool search 23.8%. Leftover 0%
- 2026-11-20 fba25ad9 (auto): carried history 33.3%, start-up floor 27.4%, Claude's words 21.8%, new writes 17.5%. Biggest origins: Claude's words 40%, start-up floor 27.4%, result: tool search 16%. Leftover 0%
- 2026-11-20 a6a1cd8c (auto): Claude's words 28%, carried history 26.5%, new writes 23.7%, start-up floor 21.8%. Biggest origins: Claude's words 44.7%, start-up floor 21.8%, result: tool search 21.7%. Leftover 0%
- 2026-11-20 d71e0d91 (auto): start-up floor 56.8%, Claude's words 23.5%, new writes 18.7%, carried history 1%. Biggest origins: start-up floor 56.8%, Claude's words 29%, result: tool search 7.2%. Leftover 0%
- 2026-12-03 1d527334 (auto): Claude's words 31.5%, new writes 27%, carried history 22.4%, start-up floor 19.1%. Biggest origins: Claude's words 47.8%, result: tool search 24.1%, start-up floor 19.1%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 47% of the film (4.26% of a week over 7 chats: start 4.14, re-learning 0.12; 0.61% a chat; step-1 context re-read is 22% of a chat on average). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-11-20 474881c3: step-1 context 82k; first real work at step None (None% of a week); read before it: notes/one-route-kit.md 1.8k, /tmp/claude-0/-home-user-Animation-/474881c3-cb04-55bc-ae36-05cf93ead27a/scratchpad/m.png 1.6k, notes/proposals/one-route-kit/measure/patches.py 1.2k, /tmp/claude-0/-home-user-Animation-/474881c3-cb04-55bc-ae36-05cf93ead27a/scratchpad/sheet.png 1.6k, notes/proposals/one-route-kit.md 0.4k, notes/proposals/one-route-kit/measure/reach.py 0.4k
- 2026-11-20 e3a7708e: step-1 context 82k; first real work at step 26 (0.18% of a week); read before it: notes/one-route-kit.md 1.1k, notes/proposals/one-route-kit/chat.md 1.1k, notes/proposals/one-route-kit/measure/reach.py 0.8k, source/film_engine.py 0.6k, story/status.md 0.5k, source/bayeux.py 0.4k
- 2026-11-20 4487bc3c: step-1 context 82k; first real work at step 133 (2.4% of a week); read before it: source/freeze.py 3.4k, notes/one-route-kit.md 1.7k, ../story/grand-theft-autism-people.txt 1.8k, notes/logs/broken.md 0.5k, story/status.md 0.2k
- 2026-11-20 fba25ad9: step-1 context 82k; first real work at step 46 (0.53% of a week); read before it: /tmp/claude-0/-home-user-Animation-/fba25ad9-bfda-51fa-b86f-d4c0e4c49a96/scratchpad/sh/before.png 4.8k, source/limbs.py 3.7k, source/views.py 3.5k, source/body.py 2.3k, /tmp/claude-0/-home-user-Animation-/fba25ad9-bfda-51fa-b86f-d4c0e4c49a96/scratchpad/jury/t8.5.jpg 1.6k, /tmp/claude-0/-home-user-Animation-/fba25ad9-bfda-51fa-b86f-d4c0e4c49a96/scratchpad/jury/crop1.png 1.6k
- 2026-11-20 a6a1cd8c: step-1 context 82k; first real work at step 39 (0.72% of a week); read before it: source/views.py 11k, source/people.py 4.5k, source/body.py 3.2k, source/limbs.py 3.7k, notes/grand-theft-autism.md 2.6k, guides/figure-rig.md 2.4k
- 2026-11-20 d71e0d91: step-1 context 81k; first real work at step None (None% of a week); read before it: story/status.md 1k, guides/job-packs.md 1k, story/archive.md 0.6k
- 2026-12-03 1d527334: step-1 context 42k; first real work at step 27 (0.31% of a week); read before it: notes/one-route-kit.md 3.4k, source/freeze.py 2.5k, notes/tool-audit-job.md 2.3k, notes/huang.md 0.7k, source/frozen.py 0.6k, source/people.py 0.4k
