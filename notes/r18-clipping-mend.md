# R18: mend the solid-room clipping check (Sam's Y, 8 Dec; named and started 9 Dec; tool job, Opus medium)

## Plan

- Plan (R18, the one Sam said Y to on 8 Dec): (1) rerun the solid room (source/world.py) on Coplifting 4.8-19.5 s, the
  stretch whose ~145 lines Sam called false, with a picture per line; look at every picture and sort each line real or
  false. (2) Find the rule that tells the false ones (a hand or arm resting on or pressed against a surface it works
  at) from the real ones, measured from the numbers, not guessed. (3) MEND world.through() with that rule; never delete
  the check. (4) Prove it both ways: the stretch's count falls to the real ones; the robber's known-bad grabs of
  8 Dec (the old film at commit 01616fd, 44.4-51 s and 57.8-64.4 s, whose faults Sam saw: "He clips through the fridge
  right hand door") are all still caught. (5) Send Sam before/after counts and example pictures; the mend goes in for
  good only on his yes; a kittest holds both ways. The film is not touched.

Gate (Statement One and Right first time):
- S1 quality and cost: the check stays as strict on real faults (proved on the robber's known-bad grabs); cost kept low by reusing the old film copy and the check's own pictures, process work, under 3% of a week.
- 1 proven methods: the solid room's own measurements (world.py, proven on the robber clips 8 Dec); the mend is plain geometry in the tool, tested on known real and known false cases before use.
- 2 tools hold the limits: the rule goes into the tool itself (world.through), so a touch is never listed and a real pass-through always is; no after-the-event filter.
- 3 look as a viewer while building: every listed picture looked at full size where hand meets surface, and at phone size, before sorting it.
- 4 views the drawing can carry: no new views; the film and its shots are not touched.
- 5 physical: built into the tool: a hand or forearm may rest ON a surface (pressing into its face from the open side, the bone never crossing it) but may not pass through it, round its edge, or into it from behind.
- 6 note given twice: Sam has not given this note before; it is the first mend of this check's touch allowance (TOL 1.5 cm, which was too tight for a resting hand).
- 7 choices not mistakes: a mistake in a tool (it lists touches as faults), so the tool changes; no artistic choice involved.
