# Fix pack: the one page a fixing chat reads (Sam's Y, 27 Nov)

For a round of Sam's notes: this page and the printout of `python3 source/handover.py start PARENT --film FILM`, nothing else unless a note names a rule. Aim: 12-20 steps a note.
**Approved shots stay as they are:** script, order, lengths, cameras, framings, what happens. Fix the drawing, never the shot.

## Each note, in this order
**First, every note is a row in the film's notes table with its shot and his seconds exactly as he gave them** (his phone's clock runs faster than the corner's, 1.2 times, 1.1 in films before 27 Dec, or the film's own `pace:`: never convert). No time: the shots, by name.
0. **Choice or mistake?** A choice (taste, or Sam seeing what he wants once it is built) is made as asked: status "choice: ...", no steps 3 on, never a lesson. A mistake (what was described did not come out right) takes every step. Unsure: ask him in the one message, your pick first.
1. **Restate it** in one line with its fix (rule 87). A fix that fails twice stops: 2-3 options as stills. "Seen before" means the first fix went into a picture: find why, tell him, mend the tool (rule 30).
2. **Find the code** (1 step): `python3 source/page.py FILM show "note words" --shot SHOT --at SECONDS --who WHO`. A function you know by name: `python3 source/fn.py MODULE.NAME`. On a film made from its plan, first look whether the plan's words can say it: `film_plan.py faults FILM`.
3. **What let it happen?** Name the tool, step or guide, and put the limit there, so it can't make this mistake again, for every film (Sam, 24 Dec; never a new check by reflex). Say so in the close line. A fix that can only live in one film's code gets a "move to shared" line.
4. **Who else uses it?** `python3 source/touch.py NAME`: where it is, what calls it. "name-only maybe" lines are checked by eye.
5. **Edit.**
6. **Look** (2 steps): `python3 source/look.py FILM T [T ...] [--before] [--box X0,Y0,X1,Y1]` gives the frame at phone size, then every meeting point at full size; or a short clip (`final OUT --small --span T0 T1`). **Before and now is made for you** (`beside.py`, Sam's Y, 25 Dec): a clip or a finished animatic pairs every row of the notes table with the version he watched and prints one line a note. Open its picture; "NOTHING CHANGED" is never called fixed; "ALSO CHANGED" shots are looked at too. Its video goes to him with the fix.
7. **Close it** in the notes table: "8: fixed - the whale now knocks the helideck away. Tool: X can no longer draw it. Clip sent.", plus "Lost:" / "Added:" lines.

- **Framing or staging** (where people are, the camera, what is in frame): `staging.py restage FILM SHOTS --note N "words"`, 2-3 numbered framings (`staging.py options`, one the script's own camera line), his number (`staging.py pick`), the shot on the board (`rough.py board FILM OUT.jpg --shots S`), then the clip.
- **Stuck** after a good look: write what is stuck and what would unstick it, go on to the next note.
- **The drawing cannot do it:** say in plain words what must be learned first, never a workaround that only looks like it worked.

At the end: `python3 source/handover.py end --film FILM`, then `python3 source/ledger.py appcost FILM COST --stage notes` with the app's own figure (get_session, this chat).
