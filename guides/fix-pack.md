# Fix pack: the one page a fixing chat reads (cost-spike fix 4, Sam's Y, 27 Nov)

For a round of Sam's notes (Opus, medium): read this page and the notes printout `handover.py start --film FILM`
gives, nothing else of the guides unless a note names a rule (then only that rule's row:
`grep -n '^| 41 ' guides/film-quality-rules.md`). Aim: **12-20 steps a note** (the check included) (was ~35; every step re-reads the
whole chat, so steps are the cost).

## Approved shots stay as they are
The script, shot order and lengths, every camera and framing, and what happens in each shot are Sam's and do not
change (no "Locked by Sam" line is written anywhere any more: Sam, 29 Nov). Fix the drawing, never the shot. If a view seems not to work, say what the project would
need to learn to draw it, before asking Sam.

## Rules that bite (by number; the row only if you need the detail)
- **30** a note seen before means the first fix failed and a check is missing: find why first, tell Sam, add the check.
- **87** restate each note in one line with how it will be fixed; a fix that fails twice stops: 2-3 options as stills.
- **89** critique before every send; **88** one check sheet per round, re-checks in words or cropped changed frames.
- **61** answer a note by reading the lines it touches, never a whole file (every big file opens with a MAP).
- **48** never look at an unchanged picture again; **19** every check ends PASS, FAULT or COULD NOT TEST.
- Every fix is for all films: a fix that can only live in one film's code gets a "move to shared" line.

## Each note, in this order (about 9-16 steps)
0. **Choice or mistake?** (Sam, 3 Dec) An artistic choice (taste and direction, or Sam seeing what he wants once
   it is built) is simply made: status "choice: ...", should-have-caught "choice", no steps 4 on, never a problem
   or a lesson. A mistake (what was described did not come out right) goes through every step. Unsure: ask Sam in
   the one message, numbered, your pick first; never guess "mistake".
1. **Mark it** (1 step, counted from here): `python3 source/notesteps.py note "8: the whale knocks the helideck"`.
   At 12 steps you are asked to say in one line what is stuck; at 20, stop the note: finish only an edit already
   made (its clip, the commit), write what is stuck in the film's notes and report it with the round.
2. **Find the code** (1 step): `python3 source/page.py FILM show "note words" --shot SHOT --at SECONDS --who WHO`
   (~40 numbered lines of the functions it touches). No grep or sed on film files first. A function you already
   know by name (kit or film): `python3 source/fn.py MODULE.NAME [MORE ...]` prints exactly that def, numbered, in one
   step (never grep for its line and then sed a range: two steps and ~2x the text; tool cost job, 29 Nov).
3. **Before changing a function, ask who else uses it** (1 step each, ~10 lines):
   `python3 source/touch.py NAME` (or `MODULE.NAME`): where it is, what calls it (film code and shared code apart),
   the checks it feeds and the kit tests that reach it, with the one command to rerun them. `touch.py "find WORD"`
   lists the functions whose name holds a word; `touch.py MODULE` shows a whole file's users. Never open the index.
4. **Why nobody saw it** (2-4 steps; Right first time 2 and 6, Sam's Y 3 Dec; was Seeing like Sam 3): name what should have PREVENTED the
   note: put the limit into the tool that drew it (or the right method into the method table), with one kit test
   proving the tool can no longer make it; an after-the-event check only when no tool can hold it. Every note, not only
   a repeat: the replay test (27 Nov) fixed five pictures as well as the originals but left no check, so the same
   fault could come back. Say it in the close line ("Tool: X can no longer draw it", or "Check: X now catches it" when no tool can).
5. **Edit** (1-3 steps). A RERUN line over about a minute runs in the background: start the next note and read the
   result once when it ends (savings 3; no step spent waiting or checking on it). Only failures print (savings 4). After an edit to code the chat is told one line: `After this edit: ... RERUN (N kit tests,
   about T): python3 source/kittests.py --names ...` (or `--changed`). Run that line, not the whole suite.
6. **Look** (2 steps: the command, then open its picture): `python3 source/look.py FILM T [T ...] [--before]
   [--box X0,Y0,X1,Y1]` draws each time once, runs the one-frame checks (cover, the drawing's own) on that drawing,
   prints only faults, and writes one small picture: the frame at phone size, then every meeting point at full size
   (`--before` adds Sam's frame from the last render; `--full` whole frames full size). Never draw stills and crop
   them by hand, nor write a probe of the cover check (tool cost job, 29 Nov: 3-4 steps a look before). Or a short clip (`final OUT --small --span T0 T1`); as a viewer at phone size first, then every point where two things meet at full size.
7. **Close it**: one line in the notes table ("8: fixed - the whale now knocks the helideck away. Check: X now catches it. Clip sent."), plus
   "Lost:" / "Added:" lines for anything taken away or added.

## When the code is the problem
- `touch.py NAME` says "name-only maybe": a use on a value it cannot name (`film.frame_image()`); check those few
  by eye before trusting "no other caller".
- "+N kit tests reach it only through a command's main()": a whole-tool run; the final's kit run covers them.
- A fix in a shared function used by other films: the RERUN line already includes their kit tests; never skip them.
- A note the code cannot carry yet (a view or move the drawing cannot do): say in plain words what must be learned
  first (Statement Two), never a workaround that only looks like it worked.

## At the end of the chat
`python3 source/handover.py end --film FILM` (it now also checks the who-uses-this index and the MAPs), then
`python3 source/notesteps.py report` (steps per note, for the before/after measure) goes in the handover's Done line,
and `python3 source/ledger.py appcost FILM COST --stage notes` with the app's own cost figure (get_session, this chat).
