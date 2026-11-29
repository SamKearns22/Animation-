# Check audit, 29 Nov (Sam's ask: combine, streamline, delete what serves no purpose)

## What exists (counted from the code itself, not typed by hand)
About 620 automatic checks: 284 small trials of the drawing tools ("kit tests": each proves a tool still catches the
fault that taught it), about 120 shared drawing checks, 60 checks that live inside one film, 28 hand-over checks,
18 background watchers on every message, and a handful of others. Full list: notes/checks/audit.tsv.

## What the records show
- Hand-over checks stopped a hand-over 102 times in the log: cast sheet 48, rulebook 21, kit tests that could not
  run 16, "move this fix to the shared tools" 7, the rest 10. Most of the other ~20 hand-over checks stopped nothing.
- A full run of all kit tests costs 44 minutes of machine time. 172 of 287 take under a second; ten tests take
  1.5 to 4 minutes each (about 17 minutes together).
- The reply checker for plain words stopped 77 replies and let 21 through after one rewrite (mostly unexplained words).
- Sam typed "Override" 25 times, skipping 34 checks: the send guard 6, the proposal route 7, pre-flight 3.
- The background watchers take about 0.05 seconds each; trimming them saves no time, only upkeep.
- Limit: only one film (Brexit) has a per-check record of what each check caught, so "never fired" is a hint,
  not proof that a check is useless.

## Done now
- Deleted two checks nothing ever called: a "man on the ground" contact check (Advance Notice street scene) and
  a "eyes on the horizon" check (stage). 
- Fixed the audit list tool, which crashed on a notes line (so it could not be re-run); it works again and its
  kit test passes.

## Proposed (nothing below done yet; my pick first)
1. One weekly "is the machinery working" report. Today four things report on the same records: the watcher
   (71 promises), the tool health report (14 tools), the rulebook proofs and the audit list.
2. Join the three model guards (model, chat chain, scheduled tasks) into one hook. Same behaviour, one place to maintain.
3. Delete about 15 watcher entries whose "proof" is "used by hand": they check nothing.
4. Join the two code-finder kit tests (150 s and 98 s) into one; stop the 222 s head-move test running until
   Open Wounds is revived (it has been red since 26 Nov).
5. Move the 60 film-only checks into the shared tools as films finish (the hand-over already demands it).
6. Name the cost line what it is, a recorder not a check, and fix the real gap: 43 of 185 cost rows lack a chat id.
Kept on purpose: the seated-leg checks (apart_faults, seated_example_faults) because that work is not closed.
