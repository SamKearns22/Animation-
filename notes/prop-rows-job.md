# Tool job: a prop drawn with no row in the film's list (its own chat, Opus, high; Sam's go, 25 Dec: "Do the two")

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
