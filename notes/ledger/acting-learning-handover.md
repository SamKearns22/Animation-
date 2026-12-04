# Ledger: acting-learning-handover

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 1.66%; 2 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-03 | 107c5e74 | est | opus | auto |  | 1.29 |  | 0 | 0 |
| 2026-12-04 | 083e0f9d | est | sonnet | auto |  | 0.37 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-03 107c5e74 (auto): 72 steps, history 190k at the end; Claude's words (thinking and writing) 31.8%, tool search 24.9%, start-up reading 14.6%, app tools (chats, files sent) 5.8%, pictures 5.4%, edit results 4.6%, messages and reminders 4.4%, page.py 2.8%, reading notes 2.2%, renders 1.2%, helper results 0.9%, reading files outside the project (scratch, logs) 0.5%, tool lookups 0.3%, reading chat records 0.3%, small shell commands (listing, moving, copying) 0.2%
- 2026-12-04 083e0f9d (auto): 44 steps, history 129k at the end; tool search 43.2%, Claude's words (thinking and writing) 32.7%, start-up reading 18.3%, renders 1.9%, running checks and tools 1.6%, pictures 1.4%, small shell commands (listing, moving, copying) 0.4%, messages and reminders 0.4%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-03 107c5e74 (auto): Claude's words 28.1%, new writes 26.8%, carried history 25.9%, start-up floor 19.2%. Biggest origins: Claude's words 41.9%, start-up floor 19.2%, result: tool search 18.4%. Leftover 0%
- 2026-12-04 083e0f9d (auto): Claude's words 31.9%, new writes 25.9%, start-up floor 25.1%, carried history 17.1%. Biggest origins: Claude's words 44.7%, result: tool search 27.2%, start-up floor 25.1%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 9% of the film (0.14% of a week over 2 chats: start 0.12, re-learning 0.02; 0.07% a chat; step-1 context re-read is 12% of a chat on average).
- 2026-12-03 107c5e74: step-1 context 41k; first real work at step None (None% of a week); read before it: .claude/projects/-home-user-Animation-/107c5e74-8df7-5511-8e01-d49aac292cb6/tool-results/webfetch-1796318397965-4mrggl.pdf 8.1k, .claude/projects/-home-user-Animation-/107c5e74-8df7-5511-8e01-d49aac292cb6/tool-results/webfetch-1796318356896-24ky2s.pdf 4.8k, notes/acting-review-3-dec.md 3.3k, guides/job-packs.md 3.3k, guides/film-quality-rules.md 2k, source/faces.py 2.4k
- 2026-12-04 083e0f9d: step-1 context 41k; first real work at step 11 (0.12% of a week); read before it: notes/learn/acting-library/gestures.py 4.2k, notes/learn/acting-library/feelings.py 4k, notes/learn/acting-library/README.md 3.7k, notes/acting-learning.md 3.4k, source/acting.py 2.1k, notes/learn/acting-library/facerange.py 1.4k
