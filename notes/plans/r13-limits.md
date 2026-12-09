## R13 finish: automatic limits on printouts and pictures (9 Dec)

Live check first (this chat, 9 Dec): all four limits ran for real. A 270-line printout came back as its first 70 and
last 30 lines with the "lines cut" line; a whole read of the 285-line limits.py came back as lines 1-120 with its
line; a search was capped at 80 lines; two pictures opened together: the second was refused once with "put these on
one sheet". So Claude Code does obey 'updatedInput' and a refusal from a step that runs before each tool.

Plan:
1. Commands that call exit or exec are cut too: they run in a sub-shell (exit only ends that), so the printout comes
   back and is cut; the exit status is kept. A folder change inside such a command does not carry (it ended anyway).
2. The real-use test proves cutting, not just running: each cut and each picture refusal is written to a small live
   log; the tool health line reads it ("seen cutting a printout and refusing a second picture this week").
3. Kit test on both, using this chat's own live examples (the 270-line settings print, the two pictures).
4. Notes: R13 bullet marked done with what it still can't do; stale wording in tool health ("first and last lines,
   not faults") put right (faults in the middle have been kept since 7 Dec).
Not done, honestly: commands run in the background (cutting them would hide their progress until the end); a picture
from a web browser tool (none in this project); the 120-line cut-off stays (Sam, 5 Dec).

Gate (Statement One and Right first time):
- S1 quality and cost: process work, reuses the hook already built; cheap because every chat after reads less.
- 1 proven methods: the hook route is now proven live in this chat (printout, read, search, picture).
- 2 tools hold the limits: the fix goes into the hook itself (limits.py), not a reminder.
- 3 look as a viewer: not a drawing job; the cut printout was looked at as Claude sees it, in this chat.
- 4 views the drawing can carry: not a drawing job; no views.
- 5 physical: not a drawing job; nothing physical.
- 6 note given twice: Sam's rules 19 and 48 were kept by hand before; this tool is the first fix, now proven live.
- 7 choices not mistakes: Sam's choice of 120 lines is kept as asked.
