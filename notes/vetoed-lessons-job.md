# Job: Vetoed's lessons, repair (process job, costed apart from any film; Sam's answers 18 Dec)

Lessons: notes/vetoed-lessons.md. End-of-film kit reds: notes/vetoed-end-reds.md. Sam answered each point (18 Dec):

| # | fix | Sam |
|---|---|---|
| 1 | popcheck.py runs over every finished video (finish.py) before it is sent; its pops go on the Checks: line (rule 93: advises, never locks). Proven: on animations/vetoed-vertical.mp4 28.3-29.5 s it flags the vanishing bottle as its biggest pop | Y |
| 2 | films that draw their own pictures (Vetoed's own clip/final with a Pool, no film_engine) go through the shared engine's route and its render lock (pre-flight before any animatic) | asked "Why?": explained 18 Dec; answer pending |
| 3 | find why the final's parallel render drew 4 frames (17.08-17.5 s on the film clock, Sam's 15-16 s) as a wide room view, and fix the cause in the kit (fc1eaa2 only redrew them) | Y |
| 4 | every chat on a film writes Sam's notes into that film's ONE notes table; handover.py end refuses while a note of Sam's in this chat has no row (side chats included: practice, final, tie) | Y |
| 5 | backfill Vetoed's notes table (walk-in, fish eyes, chair jump, pour gurgle, axe through body x2 chats, pour through arm, bottle look, pistol size, too far away x3, 15-16 s glitch, bottle vanishing, Trump small) with "should have caught" and "given before" for each; feed repeats into rule 30 | Y |
| 6 | waivers.py: an answer of kind "chosen" must quote Sam's own words choosing it; otherwise it is "real" | asked "What does that mean": explained 18 Dec; answer pending |
| 7 | lead's face size on a phone beside their last film, on the shot board | N (Sam) |
| 8 | catalogue the approved axe swing (vetoed_axe), pour and match (pourmatch), moves.front_walk, floor fire (vetoed.floor_fire_item); retire the FAILED rows' pointers to them | Y |
| 9 | catalogue line 239 (Vetoed's hand props "sized up for a phone (PROP_K)"): correct to life size (Sam: never bigger than life) | Y |
| 10 | practice work calls the shared parts (held3d holds, moveplan, the engine); a part that does not exist yet is built into the shared kit, not a one-off file (pourmatch set its own grip and lost held3d's 'wrap') | Y |
| 11 | measure what chats look for when they search by hand (stepcost 'tool search': 26% of Vetoed, 16-19% before; the once-a-chat finder line since 29 Nov has not lowered it); remove the commonest (handover carries it, or one step); measure the next film against 26% | Y |
| 12 | fix the 27 real kit reds in notes/vetoed-end-reds.md before the next film starts (the 9 container ones: install soundfile / full history, then rerun) | Y |

Order: 12 first? No: Sam's order is the list's (1, 3, 4, 5, 8, 9, 10, 11, 12; 2 and 6 when he answers), but 12 must be done before the next film's start.
Not touched: any approved film's drawing (Vetoed is posted; its source fix for the bottle is already in).
