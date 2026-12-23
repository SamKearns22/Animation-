# Full cost audit, 23 Dec 2026 (Sam: "a full cost audit of our project based on our last ten films and your new kits, processes and tools and 5.6 capabilities")

**A report only: nothing was built or changed.** Sam's copy: out/audit/cost-audit-23-dec.pdf. Nothing below is agreed until Sam answers its four questions.
Units: % of one account's week at WEEK_USD 366, about +-20%.

## Where things stand
- Sam answered 23 Dec: yes to the agreed list; the building is notes/cost-cutting-job.md. This page is the evidence.
- **Corrected 23 Dec on his doubt:** app-check.tsv, 75 chats with both figures: 26 within 10%, 33 out by more than a quarter, both ways; some app figures look wrong too (e.g. $2.00 against $34.97).
  WEEK_USD went 290, 171, 366 in a week in November. So every % here is rough; disgraced and dwpd are too close to 15% to call.

## Findings
- Last ten, ledger rows summed: brexit-is-done 71.8, patriots5 67.1, disgraced 20.7, dwpd 24.7, huangderful 35.0, coplifting 52.8, vetoed 36.9, commons 34.4,
  dumbsday 62.6, birthday 6.9. Total 412.9. Vetoed holds about 4.2 of lessons work (chats 85dEJR, rkdxv3); dumbsday 3.9 (vPgEmc) and 2.3 of V2 (xXGykv).
- **Spent when the first animatic was saved** (the ledger file as committed at that moment; rows can lag a chat): brexit 42.0, dwpd 16.4, huangderful 25.4, coplifting 33.0,
  vetoed 22.8, dumbsday 29.8, commons 31.4, birthday 2.8. The six full films: 169 of 284, about 60%. Disgraced and patriots5: not known.
- **The real-cost record stopped.** `ledger.appcost_faults` and `three_faults` are called only by their own tests: commit 75ff3df7b (7 Dec, on Sam's word) cut the end check
  to the notes check. App rows: 28 of 96 chats 2-7 Dec, 9 of 157 since. The rulebook still says handover.py end refuses. A running chat's get_session can lack `usage`; a finished
  chat's has it (`external_metadata.usage.cost_usd`). So the NEXT chat should read its parent's.
- **Chats with no row:** Commons chat 15 ($34.52), Huangderful chat 10 ($16.71), Coplifting chat 10 ($7.32, maybe a row with no id), Dumbsday lessons 2b ($5.60), and others
  of 5-18 Dec. 28 chats sit in two records, 36 points extra, nearly all process jobs.
- **The real weekly meter:** `list_events` kinds ["rate_limit_event"], `unifiedWindows.seven_day.utilization`. Nothing in the project reads it. This account, on the older model: four
  readings give $361 to $379 a week. On 5.6, 21 Dec 18:00 to 23 Dec 15:30: 52% to 64% for about $89, so about $680 to $800 a week. One account, two days: do not change WEEK_USD yet.
- 5.6 chats: 1.7 calls a step against 1.03, 68 steps a chat against 122, 2.38 a chat against 1.99 (mostly kit building).
- Effort: the rulebook says medium for notes rounds; chainguard checks the model, never the effort. Birthday's notes chat ran on high.
- `blocks_look.py pack --film` draws the film again; finish.py, film_engine.py and patriot_christmas.py do not call it.
- Old prices (costwatch PRICE): tested on 66 Opus chats, they move totals by about 2%.

## First suggested to Sam (superseded by notes/cost-cutting-job.md)
1. The next chat files the finished chat's app cost, stage and account, and the weekly meter; missing, double and misfiled rows put right. No new stop at a chat's end.
2. A price with each script: what is new, what like things cost, go ahead or build the reusable pieces first (Job N, 13 Nov, never started). Needs his Y: it shows him a cost again (26 Nov).
3. The animatic's own drawing saves the closer look's record, so the look always runs; kept only if it does well on Patriot Christmas.
4. Medium effort set by itself for the next four notes rounds, then compared; back to high if fixes fail.

Not checked: the 199-item list itself (its page does not open from this account); compared with its index in notes/audit-22-dec.md.

## Sam's words
- 23 Dec: "Be comprehensive in your analysis, double check that your suggestions are not already implemented, and double check your answers for full confidence." **Done:** each suggestion searched for in the tools, rules, job queue and the 22 Dec index; what is sure, fairly sure and unproven is said in his copy.
