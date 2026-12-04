# Ledger: tool-audit-job

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 12.28%; 5 chats, 0 rounds, 3 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-02 | 50bdc5a7 | est | opus | plan |  | 2.3 |  | 3 | 0 |
| 2026-12-02 | pDqe89wL | app | opus | process |  | 1.8 | 6.57 | 0 | 0 |
| 2026-12-03 | a5f57368 | est | opus | auto |  | 2.36 |  | 0 | 0 |
| 2026-12-03 | 7b73010b | app | opus | process |  | 2.91 | 10.64 | 0 | 0 |
| 2026-12-03 | c232f0a5 | est | opus | auto |  | 2.91 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-02 pDqe89wL (process): 195 steps, history 269k at the end; messages and reminders 42.9%, Claude's words (thinking and writing) 25.1%, tool search 17.1%, start-up reading 5.3%, renders 1.8%, running checks and tools 1.5%, whole-file .py read 1.3%, small shell commands (listing, moving, copying) 1.1%, reading chat records 0.7%, edit results 0.7%, app tools (chats, files sent) 0.7%, reading notes 0.5%, reading guides 0.4%, pictures 0.2%, page.py 0.1%, tool lookups 0.1%, reading kit code 0.1%
- 2026-12-03 a5f57368 (auto): 107 steps, history 210k at the end; messages and reminders 29.7%, Claude's words (thinking and writing) 25.1%, tool search 23%, memory lapses (re-paying for the whole chat after a gap) 13.2%, start-up reading 4.4%, running checks and tools 1.8%, renders 0.7%, reading notes 0.6%, app tools (chats, files sent) 0.4%, whole-file .py read 0.3%, small shell commands (listing, moving, copying) 0.3%, reading chat records 0.2%, tool lookups 0.1%, reading kit code 0.1%
- 2026-12-03 7b73010b (process): 206 steps, history 297k at the end; Claude's words (thinking and writing) 41.3%, tool search 33.3%, start-up reading 14.2%, renders 3.1%, messages and reminders 2.4%, whole-file .py read 1.6%, reading notes 1.2%, small shell commands (listing, moving, copying) 1.1%, app tools (chats, files sent) 0.6%, pictures 0.4%, running checks and tools 0.3%, reading kit code 0.3%, tool lookups 0.1%, reading chat records 0.1%
- 2026-12-03 c232f0a5 (auto): 163 steps, history 292k at the end; Claude's words (thinking and writing) 31.5%, messages and reminders 28.8%, tool search 24.8%, start-up reading 4.6%, edit results 2.8%, running checks and tools 1.5%, small shell commands (listing, moving, copying) 1.5%, whole-file .py read 0.9%, pictures 0.9%, renders 0.7%, reading kit code 0.5%, page.py 0.4%, start-up and handover tools 0.3%, tool lookups 0.2%, app tools (chats, files sent) 0.2%, reading notes 0.2%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-02 pDqe89wL (process): carried history 38.1%, new writes 36.9%, Claude's words 18.8%, start-up floor 6.1%. Biggest origins: messages and reminders 49.8%, Claude's words 29.1%, result: tool search 10.2%. Leftover 0%
- 2026-12-03 a5f57368 (auto): new writes 46.1%, carried history 27.8%, Claude's words 20.9%, start-up floor 5.3%. Biggest origins: messages and reminders 35.7%, Claude's words 30.2%, cache re-write 15.9%. Leftover 0%
- 2026-12-03 7b73010b (process): carried history 43.8%, Claude's words 22.9%, new writes 17.3%, start-up floor 16%. Biggest origins: Claude's words 46.5%, result: tool search 29.4%, start-up floor 16%. Leftover 0%
- 2026-12-03 c232f0a5 (auto): carried history 43.1%, new writes 28%, Claude's words 23.5%, start-up floor 5.4%. Biggest origins: Claude's words 37.9%, messages and reminders 34.6%, result: tool search 18.4%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 10% of the film (1.18% of a week over 4 chats: start 1.15, re-learning 0.03; 0.30% a chat; step-1 context re-read is 11% of a chat on average); checked against the app on 2 chats: measured 6.71% vs app 4.71% (+42%).
- 2026-12-02 pDqe89wL: step-1 context 41k; first real work at step 20 (0.19% of a week); read before it: notes/tool-audit-findings.md 2.2k, notes/tool-audit-job.md 2.1k, guides/job-packs.md 0.4k
- 2026-12-03 a5f57368: step-1 context 41k; first real work at step 9 (0.12% of a week); read before it: guides/kit-catalogue.md 4.5k, source/catalogue.py 2.4k, notes/archive/patriots5-kit-found.md 2.1k, source/kitfilm.py 1.7k, notes/tool-audit-job.md 1.3k
- 2026-12-03 7b73010b: step-1 context 42k; first real work at step 29 (0.34% of a week); read before it: notes/tool-audit-list.md 4.2k, notes/tool-audit-findings.md 2.6k, source/handover.py 2.2k, source/limbs.py 1.6k, source/kittests.py 1.1k, source/kittests_store.py 0.9k
- 2026-12-03 c232f0a5: step-1 context 42k; first real work at step 42 (0.5% of a week); read before it: source/kittests_handovers.py 5k, source/people.py 3.7k, notes/tool-audit-findings.md 3.1k, source/places.py 2.8k, source/acting.py 2.7k, source/kittests.py 2k
