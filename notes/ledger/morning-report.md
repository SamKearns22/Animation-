# Ledger: morning-report

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 55.9%; 23 chats, 0 rounds, 5 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-13 | 8a7d7318 | est | opus | auto |  | 2.59 |  | 0 | 0 |
| 2026-11-13 | 01fccb28 | est | opus | auto |  | 3.12 |  | 0 | 0 |
| 2026-11-13 | ea584b56 | est | opus | auto |  | 2.27 |  | 0 | 0 |
| 2026-11-14 | 03b0b104 | est | opus | auto |  | 2.81 |  | 0 | 0 |
| 2026-11-14 | 51e76e7b | est | opus | auto |  | 1.98 |  | 0 | 0 |
| 2026-11-14 | 3153afb9 | est | opus | auto |  | 1.03 |  | 0 | 0 |
| 2026-11-14 | 373677a3 | est | sonnet | auto |  | 3.4 |  | 0 | 0 |
| 2026-11-14 | 910d15e2 | est | opus | auto |  | 1.73 |  | 0 | 0 |
| 2026-11-14 | 37300ce2 | est | opus | auto |  | 1.69 |  | 0 | 0 |
| 2026-11-14 | 16b5a7e4 | est | sonnet | auto |  | 3.11 |  | 0 | 0 |
| 2026-11-14 | 88fd8879 | est | opus | auto |  | 2.82 |  | 0 | 0 |
| 2026-11-14 | cdb10d78 | est | sonnet | auto |  | 0.3 |  | 0 | 0 |
| 2026-11-14 | 0fb98d3f | est | opus | auto |  | 1.48 |  | 0 | 0 |
| 2026-11-14 | b4547dcd | est | sonnet | auto |  | 0.33 |  | 0 | 0 |
| 2026-11-14 | 0b1357fe | est | opus | auto |  | 3.0 |  | 0 | 0 |
| 2026-11-15 | 13a4cda5 | est | sonnet | auto |  | 1.57 |  | 0 | 0 |
| 2026-11-15 | d58e0dd9 | est | opus | auto |  | 2.33 |  | 0 | 0 |
| 2026-11-16 | 2cec4bf1 | est | sonnet | auto |  | 4.11 |  | 0 | 0 |
| 2026-11-17 | dbebd85f | est | opus | auto |  | 5.21 |  | 0 | 0 |
| 2026-11-17 | 20721d48 | est | opus | auto |  | 3.54 |  | 0 | 0 |
| 2026-11-22 | 3bda3f0b | est | opus | auto |  | 2.71 |  | 0 | 0 |
| 2026-12-02 | 71ba08d2 | est | opus | auto |  | 2.26 |  | 0 | 0 |
| 2026-12-23 | c738ef49 | est | opus | auto |  | 2.51 |  | 5 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-11-16 2cec4bf1 (auto): 72 steps, history 186k at the end; other 77.7%, tool search 19.5%, renders 2.8%
- 2026-11-17 dbebd85f (auto): 56 steps, history 145k at the end; other 71%, tool search 22.3%, page.py 4%, renders 2.7%
- 2026-11-17 20721d48 (auto): 105 steps, history 224k at the end; other 78.6%, tool search 15.3%, page.py 3.3%, renders 2.5%, routine 0.3%
- 2026-11-22 3bda3f0b (auto): 163 steps, history 266k at the end; other 75.4%, tool search 22.1%, pictures 1.3%, renders 1.2%
- 2026-12-02 71ba08d2 (auto): 93 steps, history 257k at the end; Claude's words (thinking and writing) 28.7%, memory lapses (re-paying for the whole chat after a gap) 18.6%, app tools (chats, files sent) 16.7%, tool search 15.9%, start-up reading 15.9%, running checks and tools 2.2%, messages and reminders 1.2%, pictures 0.4%, start-up and handover tools 0.2%, tool lookups 0.2%, renders 0.1%
- 2026-12-23 c738ef49 (auto): 68 steps, history 167k at the end; Claude's words (thinking and writing) 33%, tool search 23.1%, start-up reading 12.3%, pictures 7.6%, renders 7%, messages and reminders 5.2%, small shell commands (listing, moving, copying) 4%, reading chat records 3.4%, reading notes 2.4%, app tools (chats, files sent) 1.5%, reading kit code 0.6%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-11-22 3bda3f0b (auto): carried history 34.8%, new writes 26%, start-up floor 21.5%, Claude's words 17.8%. Biggest origins: messages and reminders 32.5%, Claude's words 29.2%, start-up floor 21.6%. Leftover 0%
- 2026-12-02 71ba08d2 (auto): new writes 38.9%, carried history 26.6%, Claude's words 17.9%, start-up floor 16.6%. Biggest origins: Claude's words 29.9%, result: tool search 21.6%, cache re-write 19.4%. Leftover 0%
- 2026-12-23 c738ef49 (auto): new writes 33.8%, Claude's words 31.6%, carried history 17.7%, start-up floor 16.9%. Biggest origins: Claude's words 45.3%, start-up floor 16.9%, result: tool search 13.8%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 3% of the film (1.51% of a week over 3 chats: start 1.50, re-learning 0.01; 0.50% a chat; step-1 context re-read is 15% of a chat on average). Over 0.5% a chat: a warm handover goes to Sam through the proposal route.
- 2026-11-22 3bda3f0b: step-1 context 95k; first real work at step 14 (0.18% of a week); read before it: notes/check-repairs.md 1.7k, /tmp/claude-0/-home-user-Animation-/3bda3f0b-5a98-5924-8e3d-d3307fd55bac/scratchpad/s3.png 1.6k, /tmp/claude-0/-home-user-Animation-/3bda3f0b-5a98-5924-8e3d-d3307fd55bac/scratchpad/s3c.png 1.6k, source/kittests.py 0.5k
- 2026-12-02 71ba08d2: step-1 context 56k; first real work at step 18 (0.44% of a week); read before it: guides/film-quality-rules.md 8k, guides/job-packs.md 2k, notes/steps-breakdown.md 2k, guides/preflight.md 1.7k, guides/fix-pack.md 1.7k, notes/r16-startup-trim.md 1.6k
- 2026-12-23 c738ef49: step-1 context 44k; first real work at step 27 (0.88% of a week); read before it: source/blocks_face.py 14.6k, notes/blocks-faces.md 3.5k, notes/job-k-ai-tells.md 2.8k, notes/morning-report.md 2.8k, notes/birthday2.md 2.1k, notes/dumbsday-v2.md 2.1k
