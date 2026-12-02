# Tool audit job (Sam, 2 Dec 2026)

Sam's words: "run an audit of all of our in-use tools and to find all of our files and tools and processes that are
no longer in use. That job then needs to make a plan on how to systematize that data so that we only use our most
up-to-date tools and the rest can't be accidentally searched for."

Kind: a tool job (process work: costed on its own line, not against any film's 15%). Opus, high effort (design).
Read: CLAUDE.md; guides/job-packs.md "A tool job"; this file. Earlier audits to build on, not redo:
notes/system-audit-12-nov.md, notes/check-audit-29-nov.md, notes/check-audit.md.

## Why (the case that started it: DWP'd, 2 Dec)
The DWP'd screen was drawn with the OLD flat seated legs (views.seated_lower, R7) although the solid body
(source/solid_seat.py) replaced it for new films on 26-29 Nov. Two causes:
1. The kit catalogue's top search answer for "seated lower body" was the old row, still saying "on for every new
   film"; the new way was one line in another section (now marked SUPERSEDED, 2 Dec, by hand).
2. The switch to the new way lives only in the cast-file loader (people.BODY_SPEC); a hand-built character never got
   it, and the old code ran silently with no warning.
So "out of date" hides in three places: catalogue/guide rows, the finders (catalogue.py find, page.py find, touch.py),
and code paths that still run quietly when a switch is missing.

## The job
1. AUDIT, in-use: every tool, kit piece, guide and process the current films and the chat routine actually use
   (start-up hook, handover, finders, checks, kit). Evidence from imports, recent chats' logs, the ledgers, git
   history of the last 2 weeks, kittests.
2. AUDIT, no longer in use: files, functions, guide sections, catalogue rows, notes, branches and processes that are
   replaced, dead or only kept for posted films. For each: what replaced it (if anything), who still reaches it
   (posted films that must still render; kittests), and how a search would find it today.
3. PLAN (send to Sam, plain words, numbered Y/N questions, your pick first) to systematize it so only the newest
   tools are used and the rest cannot be found by accident: e.g. one "replaced by" register the finders read and
   hide from their answers; old code moved behind a posted-films-only switch that refuses new films (with a kittest
   that would have caught the DWP'd legs); guide and catalogue rows retired to an archive the finders skip; a
   start-up check. Price each step.
Do not delete or move anything before Sam's Y on the plan. Posted films must still render the same.

## Open from the chat that opened this one (DWP'd chat 2)
Sam has an open question there: Y = build the refusal of the old seated legs now, then the torn top of the legs; N =
just the legs. If the plan covers the refusal, say so to Sam.
