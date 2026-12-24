# Job: audit every check in the project (Sam, 24 Dec; its own chat)

**Counted 24 Dec: the evidence, what went and what waits for Sam's Y are in notes/archive/check-audit-24-dec.md.**

## Sam's words
- 24 Dec: "I think we need to ask whether those checks are pulling their weight and catching anything, otherwise they should just go."
- 24 Dec: "The project went through a phase of adding too many checks, whether useful or not, which we fixed by implementing Right First Time rule, but I'm sure these redundant checks are still all over the project and I think an audit of all of them would be a useful thing to do in a separate chat."

## The question for each check
Has it caught something real (a fault that was then mended, or one Sam noted) since 20 Nov? How many lines did it print for each real one? What does it cost: minutes of
machine time, and lines a chat must read? Is the fault now prevented inside a tool (Right first time, point 2), so the check has nothing left to catch?
- Real catches, cheap: stays. Real catches, slow or noisy: made faster or quieter. No catch on record and the tool prevents it: goes, with its kit test and its rulebook line.
- No record either way is not proof: say so, and ask Sam in one numbered list (my pick first), never one at a time.

## Where the evidence is
- `notes/checks/audit.tsv` (every check, made by `source/checkaudit.py`), `notes/archive/check-audit-29-nov.md` (about 620 checks; its five proposals were never built), `notes/archive/preflight-audit.md` (13 Nov: real, noise, missed, film by film),
  `notes/archive/audit-22-dec.md`, the saved `*.clip.json` beside the videos, each film's notes ("Checks:", "Exceptions"), `notes/logs/kittest-reds.log`, `notes/logs/overrides.log`.
- Counted 24 Dec from 67 saved clip results: solid room THROUGH 565 lines, LAYER 96, LOOK 53, SEEN 46, SIZE 1; clipping 37; could not test 185. How many were real is not recorded: the audit's first job.

## Already gone (24 Dec)
- The picture checks (hands, looks, props, each body's outline alone) no longer run by themselves in a render (`--picture-checks` by hand). Record: Coplifting 57 lines, none acted on; Birthday 33 lines,
  about 1 near any of its 10 real faults; Vetoed 16, all false or meant; the outline check no catch found and longer than the animatic. `filmkit.silhouette_audit` is out of the new-film template.
- Staying for now, with a real catch on record: the body check (Brexit's arms through the body), the clipping check and the solid room (Coplifting's grabs; joined to the flat people 24 Dec).

## Look at first (slow, or loud)
1. Pre-flight before an animatic: still runs its own picture checks when run in full (13 to 25 minutes in past films' notes).
2. The solid room's five parts, one by one: keep what earns it. 3. The kit tests (534, about 121 machine minutes on 22 Dec). 4. The hand-over checks and the background watchers (mostly upkeep, little time).
5. Kit test shoulder_join_one_line passes alone and fails after render_leaves_no_old_file and its neighbours (on the code before 24 Dec too): a test that leaves the drawing size changed behind it.
6. Rulebook lines that name a check now gone (rules 6, 59 and what cites them).

## Bounds
Finished films are never redrawn. Cost aim: under 3% of a week. Nothing that has caught a real fault goes without Sam's Y.
