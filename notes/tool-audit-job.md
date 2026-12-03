# Tool audit job (Sam, 2 Dec 2026)

Sam's words: "run an audit of all of our in-use tools and to find all of our files and tools and processes that are
no longer in use. That job then needs to make a plan on how to systematize that data so that we only use our most
up-to-date tools and the rest can't be accidentally searched for."
Sam, 2 Dec (18:30): "It needs to cover the entirely of our project from its inception without breaking anything."
Sam, 2 Dec (18:34), on the last 5 films: "Anything past that previously, I don't care." (so the 37 older films need
not redraw from live code; they keep their saved copies and videos; things are still moved, never deleted).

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

## Where things stand (chat 3 ends, 3 Dec; branch claude/tool-audit-chat3, also on the main line)
- Done (chat 3): stage 2's lifts that new films and the posted films' own files touched: the places kit (setparts.py),
  limbs, subtitles (audiokit.syllable_beats), sound and ink for Milburn, Patriots 5 and GTA, the lying and horse test
  people (testpeople.py), GTA's sea and fire (seascape.py, fxsprites.py), Milburn's gunfire (flashes.py); 11 old-film
  files + 2 tryout cuts + 4 kit rows -> store. 9 kittests added in kittests_store.py. Proof: every picture the same
  (58 sets, 20 lying panels, horse frames, 13 GTA, 8 Milburn, 4 each of 5 posted films live, DWP'd 3 sheets); last 5
  ok; freeze count fell (20 -> 8). Detail: findings, "Chat 3".
- Next (chat 4, Opus high): the Blessed bench together with the switches' old sides (store the old sides; bench tests
  -> saved pictures of the kit's own 'blessed' drawing; tell Sam the Lost line); patriots5_cast's jacket (lift with
  its own pen); the catalogue tiles and the kit tests' old-film subjects (old_film() from the store, or a kit subject);
  then the rest of B -> store; then stage 3, then the guards. Why each is held: findings, "Chat 3", last bullet.
- Needs Sam: nothing new. The already-failing kit tests: see the full run (findings, "Chat 3").
- Named, not this job: DWP'd's arm_faults in dwp_screen.py (the DWP'd chat's own "move to shared" stop, 3 Dec: that chat
  settles it; this chat's start stopped on it and went on by Sam's job order, "DWP'd's arm_faults stop belongs to the
  DWP'd chat: do not move it"); branches claude/kit-test-marks claude/nice-goodall-jm95e6 claude/wizardly-fermi-27yl91
  claude/optimistic-hopper-u0w6tg claude/r16-floor-all claude/r16-floor-deny claude/trusting-babbage-a1n892
  claude/festive-archimedes-c2uemp claude/lucid-archimedes-z91suc claude/jolly-ramanujan-2lcl2o claude/upbeat-dirac-w16tn9
  (logs, rule marks and settings from other chats: theirs to merge).
- Sam, 2 Dec 23:25: "Please set reminder to restart this work at 3:30am on whatever chat it is on" (set then; the
  reminder was lost when the chat's computer restarted; Sam restarted the work at 05:30: closed) and "Continue for the
  time being" (chat 2 continued: closed).
- Open rule requests: Sam's last-5 change, into the rulebook with its check when the guards are built.
- For Claude: bite 86, 13, 19; the import map: findings "Method" + list A/B; scratch tools (closure, lift by name)
  are re-made in a few lines with ast.

## The first plan (sent 2 Dec, REPLACED by the store plan above)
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

Cost line (recorded every handover; shown to Sam only on a problem): film so far 4.1% of a week (2026-12-03)
