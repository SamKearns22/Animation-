# Ledger: r20-rules-sort

Written by `source/ledger.py` (do not edit by hand; the record is the .json beside it). Each round's check results and check sheet text are in the folder of the same name.

**Estimate ?% of a week; spent 13.74%; 12 chats, 0 rounds, 0 notes, 0 repeated.**

Source: **app** = the app’s own figure for that chat (real); **est** = the transcript estimate (chats the app cannot show, or not yet imported with `ledger.py app`).

| date | chat | source | model | stage | round | cost % | $ | notes | repeated |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-10 | 6b3d3b6e | est | sonnet | auto |  | 2.14 |  | 0 | 0 |
| 2026-12-10 | 6e761308 | est | opus | auto |  | 0.06 |  | 0 | 0 |
| 2026-12-10 | 2defe685 | est | opus | auto |  | 0.06 |  | 0 | 0 |
| 2026-12-10 | 93a91f8a | est | sonnet | auto |  | 0.1 |  | 0 | 0 |
| 2026-12-10 | 51747908 | est | opus | auto |  | 0.33 |  | 0 | 0 |
| 2026-12-10 | c4595860 | est | sonnet | auto |  | 0.54 |  | 0 | 0 |
| 2026-12-17 | 8bcec6d1 | est | opus | auto |  | 0.18 |  | 0 | 0 |
| 2026-12-17 | 30cb9e37 | est | opus | auto |  | 0.52 |  | 0 | 0 |
| 2026-12-17 | 0478d850 | est | opus | auto |  | 2.73 |  | 0 | 0 |
| 2026-12-17 | 4b4856e7 | est | opus | auto |  | 1.53 |  | 0 | 0 |
| 2026-12-17 | c6b99159 | est | opus | auto |  | 1.83 |  | 0 | 0 |
| 2026-12-17 | c49265ce | est | opus | auto |  | 3.72 |  | 0 | 0 |

## Cost by kind of step (share of each chat; measured from its transcript)
- 2026-12-10 6b3d3b6e (auto): 191 steps, history 307k at the end; Claude's words (thinking and writing) 38.2%, tool search 23.1%, start-up reading 11.4%, memory lapses (re-paying for the whole chat after a gap) 10%, messages and reminders 5.1%, renders 5%, running checks and tools 3.2%, reading guides 1.7%, small shell commands (listing, moving, copying) 1.3%, app tools (chats, files sent) 0.4%, start-up and handover tools 0.4%, reading chat records 0.4%
- 2026-12-10 6e761308 (auto): 5 steps, history 45k at the end; start-up reading 57.5%, Claude's words (thinking and writing) 18.8%, tool search 10.8%, app tools (chats, files sent) 9.6%, messages and reminders 3.2%
- 2026-12-10 2defe685 (auto): 6 steps, history 45k at the end; start-up reading 57%, Claude's words (thinking and writing) 18.9%, tool search 11.2%, app tools (chats, files sent) 7.1%, messages and reminders 3.2%, git and saving 2.5%
- 2026-12-10 93a91f8a (auto): 12 steps, history 64k at the end; start-up reading 48.8%, tool search 28.1%, Claude's words (thinking and writing) 18.8%, messages and reminders 4.3%
- 2026-12-10 51747908 (auto): 27 steps, history 86k at the end; tool search 43.5%, Claude's words (thinking and writing) 31.1%, start-up reading 16.7%, start-up and handover tools 4.2%, messages and reminders 2.8%, running checks and tools 1.5%, small shell commands (listing, moving, copying) 0.2%
- 2026-12-10 c4595860 (auto): 81 steps, history 162k at the end; tool search 34.9%, Claude's words (thinking and writing) 32.5%, start-up reading 13.6%, renders 9.6%, messages and reminders 6.3%, small shell commands (listing, moving, copying) 1%, whole-file .py read 0.8%, pictures 0.5%, app tools (chats, files sent) 0.4%, edit results 0.4%
- 2026-12-17 8bcec6d1 (auto): 12 steps, history 60k at the end; start-up reading 65.4%, tool search 19%, Claude's words (thinking and writing) 12.3%, messages and reminders 3.3%
- 2026-12-17 30cb9e37 (auto): 39 steps, history 110k at the end; start-up reading 27.5%, tool search 26.8%, Claude's words (thinking and writing) 24.9%, messages and reminders 8.3%, reading chat records 7.3%, page.py 2%, renders 2%, small shell commands (listing, moving, copying) 0.6%, app tools (chats, files sent) 0.5%
- 2026-12-17 0478d850 (auto): 110 steps, history 186k at the end; Claude's words (thinking and writing) 30.4%, tool search 22.4%, memory lapses (re-paying for the whole chat after a gap) 14.7%, start-up reading 14.6%, messages and reminders 5.2%, pictures 3.1%, reading notes 2%, renders 1.9%, app tools (chats, files sent) 1.6%, page.py 1.4%, whole-file .py read 0.9%, edit results 0.9%, helper results 0.7%, reading kit code 0.2%, reading chat records 0.2%
- 2026-12-17 4b4856e7 (auto): 82 steps, history 188k at the end; Claude's words (thinking and writing) 29.4%, tool search 19.5%, memory lapses (re-paying for the whole chat after a gap) 19.1%, start-up reading 11.8%, pictures 6.7%, messages and reminders 3.9%, edit results 2.8%, renders 2.4%, page.py 1.3%, app tools (chats, files sent) 1.3%, running checks and tools 1%, film-file search 0.3%, small shell commands (listing, moving, copying) 0.2%, reading notes 0.2%
- 2026-12-17 c6b99159 (auto): 121 steps, history 221k at the end; Claude's words (thinking and writing) 37.2%, tool search 29%, start-up reading 11.5%, pictures 7.8%, whole-file .py read 4.6%, messages and reminders 4.3%, renders 2.3%, reading notes 0.7%, small shell commands (listing, moving, copying) 0.6%, edit results 0.6%, reading kit code 0.4%, app tools (chats, files sent) 0.4%, page.py 0.3%, running checks and tools 0.2%, reading chat records 0.1%
- 2026-12-17 c49265ce (auto): 177 steps, history 322k at the end; Claude's words (thinking and writing) 30.5%, messages and reminders 24.6%, tool search 24.3%, start-up reading 8.3%, pictures 6.7%, edit results 1.3%, running checks and tools 1.1%, whole-file .py read 1%, page.py 0.7%, small shell commands (listing, moving, copying) 0.5%, app tools (chats, files sent) 0.5%, reading kit code 0.3%, reading notes 0.1%, reading chat records 0.1%

## Where the money went (blocks and origins; leftover = cost nothing explains, aim under 5%)
- 2026-12-10 6b3d3b6e (auto): carried history 31.4%, Claude's words 27.4%, new writes 25.9%, start-up floor 15.3%. Biggest origins: Claude's words 51.4%, start-up floor 15.3%, cache re-write 13.4%. Leftover 0%
- 2026-12-10 6e761308 (auto): start-up floor 67.7%, Claude's words 17.1%, new writes 14.7%, carried history 0.5%. Biggest origins: start-up floor 67.7%, Claude's words 22.2%, result: tool search 4.8%. Leftover 0%
- 2026-12-10 2defe685 (auto): start-up floor 67.6%, Claude's words 17.1%, new writes 14.3%, carried history 1%. Biggest origins: start-up floor 67.6%, Claude's words 22.4%, result: tool search 4.6%. Leftover 0%
- 2026-12-10 93a91f8a (auto): start-up floor 55.8%, new writes 23.5%, Claude's words 16.7%, carried history 3.9%. Biggest origins: start-up floor 55.8%, Claude's words 21.5%, result: tool search 17.9%. Leftover 0%
- 2026-12-10 51747908 (auto): Claude's words 33.9%, new writes 29.5%, start-up floor 25.4%, carried history 11.2%. Biggest origins: Claude's words 47.4%, start-up floor 25.4%, result: tool search 23%. Leftover 0%
- 2026-12-10 c4595860 (auto): Claude's words 32.2%, carried history 24.1%, new writes 23.9%, start-up floor 19.8%. Biggest origins: Claude's words 47.2%, result: tool search 22.4%, start-up floor 19.8%. Leftover 0%
- 2026-12-17 8bcec6d1 (auto): start-up floor 66.7%, new writes 21.5%, Claude's words 10.1%, carried history 1.8%. Biggest origins: start-up floor 66.7%, result: tool search 17.4%, Claude's words 12.5%. Leftover 0%
- 2026-12-17 30cb9e37 (auto): start-up floor 34.9%, new writes 27.9%, Claude's words 22.2%, carried history 15.1%. Biggest origins: start-up floor 34.9%, Claude's words 31.7%, result: tool search 15.9%. Leftover 0%
- 2026-12-17 0478d850 (auto): new writes 35.3%, carried history 23.6%, Claude's words 22.7%, start-up floor 18.4%. Biggest origins: Claude's words 38.3%, cache re-write 18.5%, start-up floor 18.4%. Leftover 0%
- 2026-12-17 4b4856e7 (auto): new writes 42.8%, Claude's words 22.4%, carried history 21.1%, start-up floor 13.7%. Biggest origins: Claude's words 34.3%, cache re-write 22.3%, start-up floor 13.7%. Leftover 0%
- 2026-12-17 c6b99159 (auto): carried history 32.8%, Claude's words 29.9%, new writes 21.2%, start-up floor 16.2%. Biggest origins: Claude's words 52.2%, start-up floor 16.2%, result: tool search 14.4%. Leftover 0%
- 2026-12-17 c49265ce (auto): carried history 36.9%, new writes 32.5%, Claude's words 20.8%, start-up floor 9.9%. Biggest origins: Claude's words 36.4%, messages and reminders 29.3%, result: tool search 14.3%. Leftover 0%

## Starting each chat
A new chat's start and re-learning cost 18% of the film (2.41% of a week over 12 chats: start 2.36, re-learning 0.05; 0.20% a chat; step-1 context re-read is 14% of a chat on average).
- 2026-12-10 6b3d3b6e: step-1 context 57k; first real work at step 39 (0.27% of a week); read before it: guides/film-quality-rules.md 2.8k, guides/rule-history.md 2.3k, notes/critic-bench.tsv 0.6k
- 2026-12-10 6e761308: step-1 context 41k; first real work at step None (None% of a week); read before it: 
- 2026-12-10 2defe685: step-1 context 41k; first real work at step None (None% of a week); read before it: 
- 2026-12-10 93a91f8a: step-1 context 41k; first real work at step 5 (0.07% of a week); read before it: source/filmkit.py 0.3k, source/rule_proofs.json 0.3k, source/terfwarts.py 0.3k, source/ad_vanced_notice.py 0.3k, guides/satire.md 0.3k, source/kittests_drawing.py 0.3k
- 2026-12-10 51747908: step-1 context 41k; first real work at step 13 (0.19% of a week); read before it: source/watcher.py 4.7k, notes/logs/broken.md 1.2k, source/kittests_body.py 0.5k, source/kittests_health.py 0.5k, source/handover.py 0.5k
- 2026-12-10 c4595860: step-1 context 41k; first real work at step 4 (0.03% of a week); read before it: source/builtin.py 2.1k, notes/r20-rules-sort.md 0.9k
- 2026-12-17 8bcec6d1: step-1 context 42k; first real work at step None (None% of a week); read before it: notes/next-jobs.md 2.9k, notes/ledger/sam/azbkjzh6.md 1.4k, notes/r20-rules-sort.md 0.8k, notes/r19-true-sizes.md 0.5k
- 2026-12-17 30cb9e37: step-1 context 44k; first real work at step 22 (0.35% of a week); read before it: .claude/hooks/chainguard.py 2.9k, source/handover.py 1.8k, .claude/hooks/modelguard.py 1.6k, source/toolhealth.py 1.6k, source/plangate.py 0.9k, notes/ledger/sam/hdf9bbpj.md 0.6k
- 2026-12-17 0478d850: step-1 context 44k; first real work at step None (None% of a week); read before it: /tmp/claude-limits/sheet.jpg 9.6k, source/people.py 3.4k, source/castsheet.py 2.7k, notes/proposals/body-shapes.md 2.5k, source/body.py 1.6k, /tmp/claude-0/s/376077105991/scratchpad/r1/pits.png 3.2k
- 2026-12-17 4b4856e7: step-1 context 44k; first real work at step None (None% of a week); read before it: /tmp/claude-0/s/928761957186/scratchpad/r6/z.jpg 3.2k, source/turnhead.py 2.6k, /tmp/claude-0/s/928761957186/scratchpad/r6/b.jpg 1.8k, source/coplifting_cast.py 1.6k, source/people_turned.py 1.6k, /tmp/claude-0/s/928761957186/scratchpad/r6/c.jpg 1.8k
- 2026-12-17 c6b99159: step-1 context 44k; first real work at step 42 (0.57% of a week); read before it: source/solid_seat.py 7.8k, /tmp/claude-0/s/131506605997/scratchpad/look2.png 1.8k, notes/learn/seated/r7-knees-5dec.jpg 1.6k, /tmp/claude-0/s/131506605997/scratchpad/look1.png 1.6k, /tmp/claude-0/s/131506605997/scratchpad/z_blair.png 1.8k, /tmp/claude-0/s/131506605997/scratchpad/look3.png 1.6k
- 2026-12-17 c49265ce: step-1 context 44k; first real work at step 64 (0.88% of a week); read before it: source/turnhead.py 8.2k, notes/r6-turned-heads.md 3.2k, source/views_c.py 3.4k, source/people_turned.py 3.1k, source/people.py 2.1k, /tmp/claude-0/s/411823999854/scratchpad/sheet0.jpg 1.6k
