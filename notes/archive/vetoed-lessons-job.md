# Job: Vetoed's lessons, repair (process job, costed apart from any film; Sam's answers 18 Dec)

Lessons: notes/archive/vetoed-lessons.md. End-of-film kit reds: notes/archive/vetoed-end-reds.md. Sam answered each point (18 Dec):

| # | fix | Sam |
|---|---|---|
| 1 | popcheck.py runs over every finished video (finish.py) before it is sent; its pops go on the Checks: line (rule 93: advises, never locks). Proven: on animations/vetoed-vertical.mp4 28.3-29.5 s it flags the vanishing bottle as its biggest pop | Y |
| 2 | films that draw their own pictures (Vetoed's own clip/final with a Pool, no film_engine) go through the shared engine's route and its render lock (pre-flight before any animatic) | Y (Sam, 18 Dec, after the explanation) |
| 3 | find why the final's parallel render drew 4 frames (17.08-17.5 s on the film clock, Sam's 15-16 s) as a wide room view, and fix the cause in the kit (fc1eaa2 only redrew them) | Y |
| 4 | every chat on a film writes Sam's notes into that film's ONE notes table; handover.py end refuses while a note of Sam's in this chat has no row (side chats included: practice, final, tie) | Y |
| 5 | backfill Vetoed's notes table (walk-in, fish eyes, chair jump, pour gurgle, axe through body x2 chats, pour through arm, bottle look, pistol size, too far away x3, 15-16 s glitch, bottle vanishing, Trump small) with "should have caught" and "given before" for each; feed repeats into rule 30 | Y |
| 6 | waivers.py: an answer of kind "chosen" must quote Sam's own words choosing it; otherwise it is "real" | Y (Sam, 18 Dec, after the explanation) |
| 7 | lead's face size on a phone beside their last film, on the shot board | N (Sam) |
| 8 | catalogue the approved axe swing (vetoed_axe), pour and match (pourmatch), moves.front_walk, floor fire (vetoed.floor_fire_item); retire the FAILED rows' pointers to them | Y |
| 9 | catalogue line 239 (Vetoed's hand props "sized up for a phone (PROP_K)"): correct to life size (Sam: never bigger than life) | Y |
| 10 | practice work calls the shared parts (held3d holds, moveplan, the engine); a part that does not exist yet is built into the shared kit, not a one-off file (pourmatch set its own grip and lost held3d's 'wrap') | Y |
| 11 | measure what chats look for when they search by hand (stepcost 'tool search': 26% of Vetoed, 16-19% before; the once-a-chat finder line since 29 Nov has not lowered it); remove the commonest (handover carries it, or one step); measure the next film against 26% | Y |
| 12 | fix the 27 real kit reds in notes/archive/vetoed-end-reds.md before the next film starts (the 9 container ones: install soundfile / full history, then rerun) | Y |

Order: 12 first? No: Sam's order is the list's (1, 3, 4, 5, 8, 9, 10, 11, 12, then 2 and 6: both Y, 18 Dec), but 12 must be done before the next film's start.
Not touched: any approved film's drawing (Vetoed is posted; its source fix for the bottle is already in).

## Handover, chat 1 to chat 2 (18 Dec; chat 1 = session_01GznaAT94kJJm1Y4BcKNfaG, about 2.5% of a week, process)
Branch: claude/vetoed-lessons-repair-1 (merged into the main line at the end). Every fix's kittest is in
`source/kittests_vetoed_lessons.py` (run: `python3 source/kittests.py --names NAME`); each fails the old way.
- **1 done:** finish.py runs `popcheck.stamp` over the clean render of every video it makes; record and sheet beside
  the video (`.pops.json`, `.pops.jpg`); its Checks: line printed; the send gate carries it (advice). True pops only
  (still a quarter second either side, changed for good; cuts left out). Honest limit: over the whole Vetoed it finds
  about 65 places (mostly poses snapping between two drawings); the bottle is one, not the biggest, so the line points
  the chat at the sheet. In 28.0-29.8 s it finds the bottle alone. Test `pop_finder_on_every_finished_video`.
- **3 done:** cause proven by reproduction: run as `python3 source/vetoed.py final` the film is __main__; the axe code's
  `import vetoed` loaded a SECOND copy, whose top line `B.SS = body.SS = 1` set half size mid-frame, the first axe
  frame of each of 4 workers, seen only at final size. Kit: `film_engine.one_copy` (the running film registered by
  name) and `_frame` draws a frame again if any drawing size changed while it drew. Test `film_run_directly_draws_steady`.
  Vetoed's own clip() still has the old route: fix 2 moves films to the engine.
- **4 done:** `handover.py end` stops (STOP lines) while a note of Sam's (is_note: a time or a fault word) has no row
  in notes/FILM.md "## Notes", or a row lacks "should have caught" / new kind / seen before / choice. Seed prompts and
  Sam's own answer numbers are skipped. Template says so. Test `every_note_gets_a_table_row`.
- **5 done:** 14 rows (3-16) in notes/archive/vetoed.md; checklist counts P10 +3, P1 +1, M1 +3, S1 +3, O4 +2, O3 +1, M2 +1,
  P15 new (side-on eyes). Test `vetoed_notes_all_in_its_table`.
- **8, 9 done:** catalogue rows + tiles 41-45 (approved axe, pour and match, front walk, desk and rug fire); FAILED
  rows point at them, FAILED tiles retired; props row says life size. Test `approved_vetoed_parts_catalogued`.
- **Next (chat 2, Opus high), in order:** 10 (practice calls shared parts: e.g. a check that a notes/learn/ file does
  not define its own grip/hold/plan where held3d/moveplan/film_engine has one; pourmatch's lost 'wrap' is the case),
  11 (measure hand searches: stepcost 'tool search', what was searched; remove the commonest), 12 (the 27 kit reds in
  notes/archive/vetoed-end-reds.md; 9 container ones: soundfile / full history), then 2 (films through the engine's route and
  render lock; Vetoed's own clip/final bypassed it) and 6 (waivers.py: "chosen" needs Sam's quoted words). 7 is N.
- Start noise seen (not this job's): watcher BROKEN lines for propose.py/plangate.py hooks; 3 FREEZE lines for
  acting-*.mp4 and coplifting.mp4 not in films.json (that is red 'finished_films_keep_their_bookmark', in fix 12).
