# FINISHED 25 Dec ("Done" below). Tool job: a prop drawn with no row in the film's list (its own chat, Opus, high; Sam's go, 25 Dec: "Do the two")

**Where it comes from:** 18 Dec, Vetoed's pistol was drawn 1.8 times too big and nobody had asked him. Since then every prop that has a row in the film's list (notes/FILM.md, "Plan extras") has its real size and drawn size checked. **A prop with no row at all is still not found.** Sam gave a Y to the price only (18 Dec: 1.5 to 2% of a week); on 25 Dec he said to build it.
Written up: notes/archive/next-jobs-to-24-dec.md (about lines 45 to 60, "Limits (said to Sam)"); notes/archive/rule-history.md line 235.

## What to do
- **Sam's rule (24 Dec, CLAUDE.md "Right first time", 2): it works at the front, inside the tool, not as a check at the rear.** A new film is made from its words (source/film_plan.py, places files), so the tool already knows everything it draws: the pieces of each place, what people hold, what `extra()` lays in. First look at whether it can put the missing row in by itself, with the real size (source/sizes.py), and say so ("DONE FOR YOU"), and only say "CANNOT" when it does not know a thing's size. Never a new STOP.
- What exists: `propsheet.plan_sizes / size_faults`, `physical.sized(F)` (PROP_SIZES), `kitlist.py`, `kitfilm.py`. Join them; do not add a second list.
- `extra()` (a film's own drawing, as Christmas Preach's drive: Arceus, ropes, hole) is the hard part: say plainly what can and cannot be seen there.
- Prove it on Christmas Preach's plan READ ONLY (its shop, hall and drive) and on one finished film's plan: name what was missing, and show that nothing true is called missing.
- Known now: `python3 source/christmas_preach.py check` stops on furniture sizes (picture panels 1.00 m, back shelves 1.30 m, the shrubs). Those are that film's own choices for its main chat; note them here under "For the film", change nothing.

## Limits
- Christmas Preach, chat 4 (session_01J1JB7ZqqXbwooGdJnxASnY) has the film: do not edit its plan, places or notes. Small edits in shared files; merge the main line often.
- Ask Sam only what this tool needs, in one message, numbered. Tell him the result in about 5 plain lines: what it does for his films.

## Done, 25 Dec (its own chat, session_01J1JB7WuKYLkH12TBLYyN2X)
- **Built:** `source/proprows.py`, called by film_plan for `stills`, `check`, `final` and `film_plan.py faults`. Every thing drawn gets its row in the film's one list ("Plan extras") with its real size, by itself: `DONE FOR YOU`. `CANNOT TELL` only when nobody has said what a thing is, or when it is far off its real size. Not a fault, stops nothing. Rows somebody wrote or answered are never touched; its own rows follow the film.
- **How it sees `extra()`:** each different thing is drawn on a blank page at two to four moments and watched: which function drew it, and its size in metres at its distance. Shared kit drawings are known by name (`KIT` in the file: add a line for a new one); one of the film's own is known only if it is named after a thing in sizes.SIZES (`def pistol`); any other gets a `?` row.
- **Joined:** `propsheet.parse_size` reads "0.34 x 0.25 m"; `physical.size_faults` leaves a thing alone when its row has Sam's own words (his saved messages), so a chosen size no longer stops a film; a pen or bag in the hand no longer stops one either (they were measured the wrong way round).
- **Proof (scratch copies, no film's notes touched):**
  - a pistol drawn 1.8 times too big by a film's own code: named, 1.8 times, at once; at its real size, nothing said
  - Christmas Preach: 21 things had no row, 20 named and sized right (18 of the set, the rope, Arceus 3.3 m with his ropes on, real 3.2 m); 1 it could not tell: the shadow (below)
  - The Patriots 2 (finished): 28 things had no row (26 of the set, the cut bottle, the chair), all named, none called wrong
  - the plan answers of the five films made from words (Christmas Preach, The Patriots 2, Commons, head shake, engine proof), before and after: word for word the same
  - run the everyday way (`stills`) in a separate copy: 21 and 28 rows written into the two films' lists, a second run adds none
- **What it cannot see:** a thing that shows for a moment (a puff of dust); one function that draws two things at once; whether it LOOKS like the real thing; clothes; a wrong distance given by the film's own drawing. Old films, not made from their words (Vetoed, Dumbsday), are as before.
- **Cost:** under a second when the film has no drawing of its own; Christmas Preach about 30 s, once after each change to that code.
- **Found on the way:** ten of the twelve things a hand can hold in the kit (mug, phone, paper, pen, pint, bag, clipboard, microphone, book, cut bottle) have no real photo on file; their rows say so. Sam, 26 Dec: "N, wait for screenplay that needs them": not a job of its own; the tool says `NO PHOTO` when a film has somebody hold one, and that film's chat finds it then.

### For the film (Christmas Preach's main chat; nothing of it changed here)
- **Arceus has no shadow on the gravel in shot 5; the three men have.** `christmas_preach_drive.layers`: the shadow's `lambda S` uses `r`, which is given the black hole's size further down before the shadow is drawn, so it comes out 2 cm wide. Hold it: `lambda S, c=c, r=r, e=e, air=air:`. Then answer its `?` row with `-`.
- Its check stops on furniture sizes: picture panels 1.00 m, back shelves 1.30 m wide, the three shrub beds. Take the size out, or put Sam's own words in that thing's row (Sam: "...").
- The first time its stills or check run on the new main line, its list fills itself: 21 rows.
