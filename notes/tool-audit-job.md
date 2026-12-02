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

## Where things stand (chat 1, 2 Dec, Opus high; branch claude/tool-audit-chat1, also pushed to the main line)
- Rules that bite next: 86 (every tool a kittest), 13 (checks in the shared kit), 19 (one command, short printout).
- Done: the audit (evidence: notes/tool-audit-findings.md); the plan below sent to Sam. Nothing moved or deleted.
  Also: rule_proofs.json W17 for CLAUDE.md's 2 Dec draft-check rule (its missing entry stopped every handover).
- Sam asked (2 Dec): is it complete, newest-best in use, all else archived, from the start, nothing broken? Answered NO
  (gaps: pairs old/new only where marked; source, guides, notes only; history from 23 Nov only (shallow copy); 2 of 149
  catalogue rows; no saved-copy check run). Offered: 1 Y full survey (unshallow history, every folder, every job's
  ways paired, newest Sam-approved picked, ties asked), 2 Y proof before/after every move; plan 1-8 waits on the list.
- Sam (2 Dec, standing change): "be able to redraw the last 5 films. Anything past that previously, I don't care ...
  ensure that all future films are not touching old ideas and old code." Survey part 2 done (findings file). New plan
  sent: every old thing to one closed store (kept, never deleted) that searches, the start-up and the code skip; proof
  at each step (films in work unchanged, kittests pass, last 5 match from saved copies). Questions: 1 last 5 = Huwbris,
  Open Wounds, GTA, Halo No-No (19 Nov), Milburn; 2 older films' ready-made pieces to the store; 3 Patriots 5 keeps
  BEFORE_BODY till posted; 4 searches skip the store (changes R16's reach to the working project); 5 go, ~7%, 3-4 chats.
  The old 1-8 plan is replaced by this one. His answer returns to this chat, which builds 1-3 first (Opus medium if a new chat).
- Next: on Y, 1 -> 2 -> 3 (with the DWP'd kittest) -> 4 -> 7, then 5 and 6 (each needs a long check run first).
- Named, not this job: branches claude/wizardly-fermi-27yl91, claude/optimistic-hopper-u0w6tg, claude/r16-floor-all, claude/r16-floor-deny, claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc, claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9
  (logs/settings only); handover faults for other jobs: freeze registry lacks huwbris-vertical,
  patriots5-story, patriots5 videos; kittests_faces MAP stale; Disgraced's savings estimate to check (cost-spike-fix).
- From the DWP'd chat (2 Dec): it built the refusal of the old seated legs in new films (views_b.seated_lower, seat_old;
  kittest old_seated_legs_refused) and people_famous.lanyard: plan 3 builds on these, does not redo them. Kittest
  turned_heads_for_anyone fails on main ("Vance side and behind unchanged"), before its changes too: on the survey list.
- Open rule requests: Sam's last-5 change (above) goes into the rulebook with its check when the guards are built.
- Cost: get_session gives no app cost figure for this chat (no usage field), so ledger.py appcost could not run; the Stop hook records the estimate.
- For Claude: scratch scripts were the import map + call-index sort; redo from notes/tool-audit-findings.md "Method".

## The plan (sent to Sam 2 Dec; my pick first; % of a week, process work)
  1 Y one "replaced by" register (old -> new, date, films allowed the old way), read by every finder (0.5%).
  2 Y finders (catalogue.py find, page.py find, touch.py) never give a registered old item or posted-film code as an
    answer: a last line "OLD: use X", posted films' code only with a word asking for it; R16 reach stays 100%
    (Sam's Y needed: changes how R16 answers). Kittest: "seated lower body" -> solid_seat first (1%).
  3 Y each registered old drawing way refuses a film not on its allowed list and names the new one, whoever calls
    it (covers hand-built characters: dwp_screen.Rig._seated_leg -> views.seated_lower). Kittest: a hand-built
    seated character in a new film must stop or use the solid body (would have caught DWP'd). Covers the DWP'd
    chat 2 open question's "refusal": there the answer becomes N (just the legs) (1.5%).
  4 Y old catalogue rows, finished job notes (~26, each confirmed finished), notes/next-chat-prompt.md -> archive
    the finders and the search tools skip (an ignore list) (0.5%).
  5 Y freeze.py check on all 42 posted films first; then the 79 posted-film-only files -> a shelf the finders skip;
    the 76 with reusable pieces stay, labelled (2%).
  6 Y a recorded run (functions that actually run: both films' full renders + all kittests) before any unused code
    moves to the shelf; never deleted (1%).
  7 Y a start-up / handover-end check: a film in work calling a registered old item is a fault (0.5%).
  8 N GitHub branches: leave (start-up lists only 7 days; deleting is hard to undo).
