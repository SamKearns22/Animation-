# Ledger: r6-turned-heads

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 7.44%; 5 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-17 | 3NJaNLWR | app | opus | process |  | 1.01 | 3.7 | 0 | 0 |
| 2026-12-17 | 7mXvuLcM | app | opus | process |  | 3.83 | 14.0 | 0 | 0 |
| 2026-12-17 | 5a866660 | est | opus | auto |  | 1.7 |  | 0 | 0 |
| 2026-12-17 | 077778c3 | est | opus | auto |  | 0.11 |  | 0 | 0 |
| 2026-12-17 | fb7b6b95 | est | opus | auto |  | 0.79 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-17 3NJaNLWR (process): 60 steps, history 169k at the end; Claude's words (thinking and writing) 33.8%, tool search 27.8%, start-up reading 13.7%, pictures 9.2%, edit results 4.8%, messages and reminders 3.5%, renders 3.3%, page.py 2.1%, running checks and tools 1.6%, small shell commands (listing, moving, copying) 0.3%
- 2026-12-17 7mXvuLcM (process): 171 steps, history 319k at the end; Claude's words (thinking and writing) 30.9%, tool search 25%, messages and reminders 23.2%, start-up reading 8.5%, pictures 6.9%, edit results 1.3%, running checks and tools 1.2%, whole-file .py read 1%, page.py 0.8%, small shell commands (listing, moving, copying) 0.4%, reading kit code 0.3%, app tools (chats, files sent) 0.2%, reading notes 0.1%, reading chat records 0.1%
- 2026-12-17 5a866660 (auto): 129 steps, history 201k at the end; Claude's words (thinking and writing) 33.1%, tool search 28.8%, start-up reading 15%, pictures 8%, messages and reminders 6.7%, running checks and tools 2.8%, small shell commands (listing, moving, copying) 1.6%, reading notes 1.5%, app tools (chats, files sent) 0.7%, whole-file .py read 0.4%, page.py 0.4%, renders 0.3%, reading kit code 0.3%, helper results 0.2%, tool lookups 0.1%, reading chat records 0.1%
- 2026-12-17 077778c3 (auto): 8 steps, history 65k at the end; start-up reading 59.1%, tool search 19.3%, Claude's words (thinking and writing) 16%, messages and reminders 3.6%, app tools (chats, files sent) 2%
- 2026-12-17 fb7b6b95 (auto): 63 steps, history 134k at the end; tool search 30.8%, start-up reading 29.7%, Claude's words (thinking and writing) 27.9%, messages and reminders 4.6%, pictures 3.4%, reading notes 1.2%, whole-file .py read 1%, app tools (chats, files sent) 0.8%, reading chat records 0.4%, small shell commands (listing, moving, copying) 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-17 3NJaNLWR (process): Claude's words 31.2%, new writes 30.3%, carried history 20.5%, start-up floor 18%. Biggest origins: Claude's words 44.5%, start-up floor 18%, result: pictures 16.3%. Leftover 0%
- 2026-12-17 7mXvuLcM (process): carried history 35.5%, new writes 33.4%, Claude's words 20.9%, start-up floor 10.2%. Biggest origins: Claude's words 36.9%, messages and reminders 27.7%, result: tool search 14.7%. Leftover 0%
- 2026-12-17 5a866660 (auto): carried history 33.7%, Claude's words 24.8%, new writes 21.7%, start-up floor 19.8%. Biggest origins: Claude's words 43.8%, start-up floor 19.8%, result: tool search 19.5%. Leftover 0%
- 2026-12-17 077778c3 (auto): start-up floor 62.7%, new writes 21.9%, Claude's words 13.7%, carried history 1.7%. Biggest origins: start-up floor 62.7%, Claude's words 17%, result: tool search 16.3%. Leftover 0%
- 2026-12-17 fb7b6b95 (auto): start-up floor 38.3%, Claude's words 23.6%, new writes 21.1%, carried history 16.9%. Biggest origins: start-up floor 38.3%, Claude's words 36%, result: tool search 16%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 21% of the film (1.60% of a week over 5 chats: start 1.44, re-learning 0.16; 0.32% a chat; step-1 context re-read is 16% of a chat on average); checked against the app on 2 chats: measured 4.50% vs app 4.84% (-7%).
- 2026-12-17 3NJaNLWR: step-1 context 44k; first real work at step None (None% of a week); read before it: /tmp/claude-0/s/928761957186/scratchpad/r6/z.jpg 3.2k, source/turnhead.py 2.6k, source/coplifting_cast.py 1.6k, source/people_turned.py 1.6k, /tmp/claude-0/s/928761957186/scratchpad/r6/b.jpg 1.8k, /tmp/claude-0/s/928761957186/scratchpad/r6/c.jpg 1.8k
- 2026-12-17 7mXvuLcM: step-1 context 44k; first real work at step 64 (0.88% of a week); read before it: source/turnhead.py 8.2k, notes/r6-turned-heads.md 3.2k, source/views_c.py 3.4k, source/people_turned.py 3.1k, source/people.py 2.1k, /tmp/claude-0/s/411823999854/scratchpad/sheet0.jpg 1.6k
- 2026-12-17 5a866660: step-1 context 44k; first real work at step 18 (0.18% of a week); read before it: notes/r6-turned-heads.md 2.4k, source/views_c.py 1.8k, /tmp/claude-0/s/726272565247/scratchpad/cmp.jpg 1.7k, /tmp/claude-0/s/726272565247/scratchpad/hc.jpg 1.6k, notes/r6/heads.py 0.9k, notes/r6/phone.py 0.9k
- 2026-12-17 077778c3: step-1 context 54k; first real work at step None (None% of a week); read before it: notes/next-jobs.md 3.7k, notes/r6-turned-heads.md 0.8k, notes/ledger/sam/smrup8qz.md 0.3k
- 2026-12-17 fb7b6b95: step-1 context 57k; first real work at step 26 (0.38% of a week); read before it: source/turnhead.py 3.4k, source/people_turned.py 2.4k, /tmp/claude-0/s/696313608268/scratchpad/now_s.jpg 1.6k, source/people_parts.py 1.7k, notes/r6-turned-heads.md 1k, notes/r6/heads.py 0.9k
