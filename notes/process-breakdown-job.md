# Process breakdown job (tool job, Sam's "Y to all", 2 Dec)

## Where things stand (handover, 2 Dec, chat 2)
- Rules that bite next: the cost row's three (Sam 2 Dec: real cost, stage, account letter), 85, 13.
- Done: the Claude Doc copied to `notes/process-breakdown.md` (the 3x3 picture is now a table); Sam's decision (process work costed apart, never in a film's 15%) in the rulebook's Making the films and its check row; `ledger.py appcost --stage` and the account letter on every cost row, `handover.py end` refuses a chat without all three; `source/costbook.py` rebuilds the numbers (films, stages, process jobs, accounts) at `kitfilm.py lessons` and weekly (`handover.py start` says when); kittests `chat_cost_three`, `process_numbers_rebuilt` pass. Ratings rechecked: Animatic usage Low to Medium (records: 1.1% a film); Cast kept High (most cast chats recorded without a stage).
- Next: none for this job (done). Sam named all three accounts by email (2 Dec): A, B and C (this one); kept as codes only, the emails never written, so no chat on any account needs to ask again.
- Needs Sam: nothing.
- Read: `guides/job-packs.md`, A tool job.
- Open rule requests: none.
- For Claude: memory is read-only in this chat, so the letter is kept in `notes/ledger/accounts.tsv` against a code from CLAUDE_CODE_ACCOUNT_UUID or its email (CLAUDE_CODE_USER_EMAIL; not a memory note; works on all three accounts). Branches named, not merged (other accounts' live work or old logs only): claude/bare-seated-body-kit, claude/tool-audit-chat2 (live, 0 h), claude/wizardly-fermi-27yl91, claude/optimistic-hopper-u0w6tg, claude/r16-floor-all, claude/r16-floor-deny, claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc, claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9. Merged: claude/nice-goodall-jm95e6 (its log). Records the first rebuild could not place go in `notes/ledger/kinds.tsv`.

Cost line (recorded every handover; shown to Sam only on a problem): film so far 1.08% of a week (2026-12-02)
