# Ledger: tool-audit-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 13.6%; 6 chats, 0 rounds, 3 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-02 | 50bdc5a7 | est | opus | plan |  | 2.3 |  | 3 | 0 |
| 2026-12-02 | pDqe89wL | app | opus | process |  | 1.8 | 6.57 | 0 | 0 |
| 2026-12-03 | a5f57368 | est | opus | auto |  | 2.36 |  | 0 | 0 |
| 2026-12-03 | 7b73010b | app | opus | process |  | 2.91 | 10.64 | 0 | 0 |
| 2026-12-03 | c232f0a5 | est | opus | auto |  | 3.91 |  | 0 | 0 |
| 2026-12-04 | 800b1419 | est | sonnet | auto |  | 0.32 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-02 pDqe89wL (process): 195 steps, history 269k at the end; messages and reminders 42.9%, Claude's words (thinking and writing) 25.1%, tool search 17.1%, start-up reading 5.3%, renders 1.8%, running checks and tools 1.5%, whole-file .py read 1.3%, small shell commands (listing, moving, copying) 1.1%, reading chat records 0.7%, edit results 0.7%, app tools (chats, files sent) 0.7%, reading notes 0.5%, reading guides 0.4%, pictures 0.2%, page.py 0.1%, tool lookups 0.1%, reading kit code 0.1%
- 2026-12-03 a5f57368 (auto): 107 steps, history 210k at the end; messages and reminders 29.7%, Claude's words (thinking and writing) 25.1%, tool search 23%, memory lapses (re-paying for the whole chat after a gap) 13.2%, start-up reading 4.4%, running checks and tools 1.8%, renders 0.7%, reading notes 0.6%, app tools (chats, files sent) 0.4%, whole-file .py read 0.3%, small shell commands (listing, moving, copying) 0.3%, reading chat records 0.2%, tool lookups 0.1%, reading kit code 0.1%
- 2026-12-03 7b73010b (process): 206 steps, history 297k at the end; Claude's words (thinking and writing) 41.3%, tool search 33.3%, start-up reading 14.2%, renders 3.1%, messages and reminders 2.4%, whole-file .py read 1.6%, reading notes 1.2%, small shell commands (listing, moving, copying) 1.1%, app tools (chats, files sent) 0.6%, pictures 0.4%, running checks and tools 0.3%, reading kit code 0.3%, tool lookups 0.1%, reading chat records 0.1%
- 2026-12-03 c232f0a5 (auto): 186 steps, history 310k at the end; messages and reminders 40.7%, Claude's words (thinking and writing) 27.5%, tool search 19.6%, start-up reading 3.6%, edit results 2.1%, renders 1.3%, running checks and tools 1.2%, small shell commands (listing, moving, copying) 1.1%, whole-file .py read 0.7%, pictures 0.7%, reading kit code 0.4%, page.py 0.3%, start-up and handover tools 0.3%, tool lookups 0.2%, app tools (chats, files sent) 0.2%, reading notes 0.1%
- 2026-12-04 800b1419 (auto): 71 steps, history 103k at the end; tool search 35.8%, Claude's words (thinking and writing) 31.8%, start-up reading 26.8%, reading kit code 2.1%, page.py 1.3%, messages and reminders 1%, app tools (chats, files sent) 0.7%, small shell commands (listing, moving, copying) 0.5%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-02 pDqe89wL (process): carried history 38.1%, new writes 36.9%, Claude's words 18.8%, start-up floor 6.1%. Biggest origins: messages and reminders 49.8%, Claude's words 29.1%, result: tool search 10.2%. Leftover 0%
- 2026-12-03 a5f57368 (auto): new writes 46.1%, carried history 27.8%, Claude's words 20.9%, start-up floor 5.3%. Biggest origins: messages and reminders 35.7%, Claude's words 30.2%, cache re-write 15.9%. Leftover 0%
- 2026-12-03 7b73010b (process): carried history 43.8%, Claude's words 22.9%, new writes 17.3%, start-up floor 16%. Biggest origins: Claude's words 46.5%, result: tool search 29.4%, start-up floor 16%. Leftover 0%
- 2026-12-03 c232f0a5 (auto): carried history 39.7%, new writes 37%, Claude's words 19.2%, start-up floor 4%. Biggest origins: messages and reminders 46.7%, Claude's words 31.5%, result: tool search 14.6%. Leftover 0%
- 2026-12-04 800b1419 (auto): start-up floor 31.7%, Claude's words 25.4%, carried history 22%, new writes 20.9%. Biggest origins: Claude's words 37.6%, start-up floor 31.7%, result: tool search 27.8%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 10% of the film (1.32% of a week over 5 chats: start 1.28, re-learning 0.04; 0.26% a chat; step-1 context re-read is 14% of a chat on average); checked against the app on 2 chats: measured 6.71% vs app 4.71% (+42%).
- 2026-12-02 pDqe89wL: step-1 context 41k; first real work at step 20 (0.19% of a week); read before it: notes/tool-audit-findings.md 2.2k, notes/tool-audit-job.md 2.1k, guides/job-packs.md 0.4k
- 2026-12-03 a5f57368: step-1 context 41k; first real work at step 9 (0.12% of a week); read before it: guides/kit-catalogue.md 4.5k, source/catalogue.py 2.4k, notes/archive/patriots5-kit-found.md 2.1k, source/kitfilm.py 1.7k, notes/tool-audit-job.md 1.3k
- 2026-12-03 7b73010b: step-1 context 42k; first real work at step 29 (0.34% of a week); read before it: notes/tool-audit-list.md 4.2k, notes/tool-audit-findings.md 2.6k, source/handover.py 2.2k, source/limbs.py 1.6k, source/kittests.py 1.1k, source/kittests_store.py 0.9k
- 2026-12-03 c232f0a5: step-1 context 42k; first real work at step 42 (0.5% of a week); read before it: source/kittests_handovers.py 5k, source/people.py 3.7k, notes/tool-audit-findings.md 3.1k, source/places.py 2.8k, source/acting.py 2.7k, source/kittests.py 2k
- 2026-12-04 800b1419: step-1 context 42k; first real work at step 27 (0.13% of a week); read before it: notes/tool-audit-job.md 2.1k, source/kittests_handovers.py 0.9k, source/kittests_store.py 0.9k, source/kitsaved.py 0.6k, source/handover.py 0.6k, source/people.py 0.6k
