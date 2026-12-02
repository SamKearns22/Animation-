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

## Where things stand (chat 1 ends, 2 Dec; branch claude/tool-audit-chat1, also on the main line)
- Sam: "Y all" (2 Dec) to the new plan below, and "Mark Patriots 5 as complete and posted": done (bookmarked, drafts
  cleared, notes in notes/archive/patriots5-notes.md; Huwbris's record fixed to list its full video and draw from
  disgraced.frame_at). Both redraw from their saved copies and match (freeze check). Patriots 5 cost 67% of a week.
- Sam's standing change (2 Dec): only the last 5 posted films must redraw (from their saved copies); everything older
  is rebuilt with new tools if ever needed; new films never touch old ideas or old code. Last 5 now (rolling):
  Patriots 5, Huwbris, Open Wounds, Grand Theft Autism, Halo No-No (19 Nov). Milburn dropped off when Patriots 5 posted
  (told Sam as Lost).
- Rules that bite next: 86 (every tool a kittest), 13 (checks in the shared kit), 19 (one command, short printout).
- Next (chat 2, Opus high): finish the survey (guides section by section: satire, best-practice, preflight,
  reference-pack, figure-rig, tiktok-design, pose-gallery, the rulebook's tool names; notes, 130 proposals settled or
  open; the 4 files to check: mounts, sizes, compare, housestyle; the 69 shared rows of the kit list) into ONE list,
  notes/tool-audit-list.md (each thing: use / store, what replaced it, why); send Sam the plain-words version as a file
  for his eye (he may stop it), then move stage 1 (older films' code + their kit-list rows) into the store with the
  proof: films in work none now (DWP'd only, not started on film code), kittests pass, last 5 freeze check ok.
  Then stage 2 (old sides of the switches; Patriots 5 is posted, so BEFORE_BODY's old side goes too), stage 3
  (unused shared files, guides, pictures, notes), then the guards (finders skip the store, refusal on load, start-up
  check, Sam's last-5 rule into the rulebook with its check).
- Needs Sam: nothing now.
- Named, not this job: branches claude/wizardly-fermi-27yl91, claude/optimistic-hopper-u0w6tg, claude/r16-floor-all,
  claude/r16-floor-deny, claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp,
  claude/lucid-archimedes-z91suc, claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9 (logs/settings only).
- Open rule requests: Sam's last-5 change (above), into the rulebook with its check when the guards are built.
- For Claude: recorder = sys.monitoring PY_START (fast; scripts in notes/tool-audit-findings.md "Method", part 2);
  kittest turned_heads_for_anyone fails on main (DWP'd chat's report).

## The first plan (sent 2 Dec, REPLACED by the store plan in Where things stand)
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
