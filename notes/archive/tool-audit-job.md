# Tool audit job (Sam, 2 Dec 2026)

Sam's words: "run an audit of all of our in-use tools and to find all of our files and tools and processes that are
no longer in use. That job then needs to make a plan on how to systematize that data so that we only use our most
up-to-date tools and the rest can't be accidentally searched for."
Sam, 2 Dec (18:30): "It needs to cover the entirely of our project from its inception without breaking anything."
Sam, 2 Dec (18:34), on the last 5 films: "Anything past that previously, I don't care." (so the 37 older films need
not redraw from live code; they keep their saved copies and videos; things are still moved, never deleted).

Kind: a tool job (process work: costed on its own line, not against any film's 15%). Opus, high effort (design).
Read: CLAUDE.md; guides/job-packs.md "A tool job"; this file. Earlier audits to build on, not redo:
notes/system-audit-12-nov.md, notes/archive/check-audit-29-nov.md, notes/archive/check-audit-26-nov.md.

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

## Where things stand (chat 4 ends, 4 Dec; NEWEST WORK ON BRANCH claude/tool-audit-chat4, NOT yet on the main line)
- FIRST: merge claude/tool-audit-chat4 into the main line only once the red below is fixed.
- Rules that bite next: 86, 13, 19.
- Done (chat 4): the people kit has ONE way: the six old-or-new lists (and the load/crowds they steered) moved word
  for word to source/people_before.py, loaded only by finished films' own files (Open Wounds, GTA, Milburn, Patriots 5,
  Protest Tiers, Huwbris); the blessed and facetool casts now say woman/man; handover/toolhealth skip finished films by
  people.old_cast. The Blessed bench (people/places/acting replicate, acting's Blessed side, _moves_same_as_blessed,
  the catalogue's 'fx' recipes) -> store/source/kit_replicate.py; acting.BEFORE_MOVES_KIT -> store/source/acting_before.py.
  places.picture and acting.picture draw with the kit alone; 33 finished-film catalogue tiles saved as pictures
  (source/data/catalogue-tiles/). Bench tests hold the kit's own drawing (source/kitsaved.py, source/data/kit-saved/).
  Kittest old_sides_only_for_finished_films. Freeze counts: kit files loading a film 8 -> 5; old films the people kit
  reaches 35 -> 0 (baseline NOT lowered yet: freeze.py count --lower once merged).
- Proof so far: finished films' casts load identically through people_before (all six); DWP'd sheet, seated test and
  people sheet 0 pixels differ; the 122 tests reaching the change run before and after (48 min each): before 9 red,
  after 11. Red on both sides: turned_heads_for_anyone, acting_at_milburn_standard, huw_closed_mouth_level,
  disgraced_animatic3_beats, shoulder_cap_seen, + 3 known. New after: kit_people_never_generic (FIXED, not re-run),
  people_from_a_description (Walliams' test-only head has no back: FIXED, not re-run), moves_from_the_acting_list
  (push and tvroom differ from the held moves in the long run: check it alone and in a fresh process
  (kittests_store.fresh); if the held copy is wrong, remake it with kitsaved.py make moves). Red before only:
  places_from_a_description (the old bench test, replaced). Last-5 freeze check NOT run this chat (one-route-kit chat 6:
  saved copies cannot move with this change); run it once before merging.
- Next (chat 5, Opus high): fix the moves red; re-run the 3 tests; merge to the main line; lower the freeze baseline;
  send Sam the Lost line below; then patriots5_cast's jacket, the kit tests' old-film subjects
  (kittests_store.old_film()), acting.FILMS' hosts for Milburn/Open Wounds/Huwbris into their films' own files, the
  rest of list B -> store; stage 3; the guards. Other old-or-new lists seen, not this job's: hair3d.BEFORE_SOLID_HAIR
  (Huang chat, 3 Dec), kitchecks.SAME_BEFORE.
- Lost line for Sam (not sent yet): "Lost: the check that the shared drawing tools redraw the old film Blessed's frames
  exactly; they are now held to their own saved drawing of the same people, places and moves."
- Named, not this job: DWP'd's arm_faults stop; the start list's log-only branches; claude/right-first-time-limit2-chat6
  (another chat's).
- Needs Sam: nothing.
- Read: CLAUDE.md; job-packs "A tool job"; this file; findings "Method", "Chat 3".
- For Claude: the moves test uses rough.draft_side; kitsaved.moves_apart worst 99 = a non-number differs.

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

Cost line (recorded every handover; shown to Sam only on a problem): film so far 8.69% of a week (2026-12-03)
