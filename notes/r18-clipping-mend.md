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
- Plan (R18 part 2, Sam 9 Dec: "Keep the mended tool. The pictures above with the circles don't show faults, they
  just show a character moving in front of an object. That's not the same as a clipping issue, whereby those two
  things collide"): a part counts as clipping only where the PICTURE shows the collision: at the meeting place the
  thing it goes into is drawn over part of it (the limb vanishes into it). A limb drawn wholly in front of the thing
  it touches is not listed. The SEEN look ("shows through a solid thing between it and the lens") skips the thing a
  part rests on (drawn in front of what it touches is fine). Proof both ways again: the 13 left fall away; the
  robber's grabs stay caught. Then onto the main line (his Y).

Gate (Statement One and Right first time):
- S1 quality and cost: the check stays as strict on real faults (proved on the robber's known-bad grabs); cost kept low by reusing the old film copy and the check's own pictures, process work, under 3% of a week.
- 1 proven methods: the solid room's own measurements (world.py, proven on the robber clips 8 Dec); the mend is plain geometry in the tool, tested on known real and known false cases before use.
- 2 tools hold the limits: the rule goes into the tool itself (world.through), so a touch is never listed and a real pass-through always is; no after-the-event filter.
- 3 look as a viewer while building: every listed picture looked at full size where hand meets surface, and at phone size, before sorting it.
- 4 views the drawing can carry: no new views; the film and its shots are not touched.
- 5 physical: built into the tool: a hand or forearm may rest ON a surface (pressing into its face from the open side, the bone never crossing it) but may not pass through it, round its edge, or into it from behind.
- 6 note given twice: Sam has not given this note before; it is the first mend of this check's touch allowance (TOL 1.5 cm, which was too tight for a resting hand).
- 7 choices not mistakes: a mistake in a tool (it lists touches as faults), so the tool changes; no artistic choice involved.

## Result (9 Dec, session_01U3pKR2kDi4YjaMsNN8wons): Sam's Y 9 Dec ("Keep the mended tool"): on the main line

- Sorted by looking (Coplifting 4.8-19.5 s, the ~145 lines; rerun gave 137): every employee/manager line was FALSE to
  a viewer. 118 THROUGH lines: her hands, arms and body at the oven, coffee machine and back counter with her back to
  the lens (hidden by her own back, neck or bun); the manager's forearm into the cake cabinet's back glass, hidden by
  his own hand. 13 SEEN lines: her hand/arm "behind" tray lips 1-2 cm big and the counter top she rests on.
- What tells them apart (measured, not guessed): NOT depth. The robber's real faults were 2-5 cm deep, the same as the
  false ones (the hand is a 9 cm ball, a forearm 8 cm thick: a hand lying flat always reads 3-4 cm "in"). What differs
  is whether the place shows: Sam, chat 15, "if the viewer can't see it, it's fine".
- The mend (source/world.py, branch claude/r18-clipping-mend): THROUGH lists a part going into a thing only where the
  lens sees the meeting place (unseen(), _meet(), _far_side()): hidden behind any person's solid (a neck added for
  this), behind a solid panel, on the part's own far side (for a part right through a panel: the whole ring where it
  meets the panel faces away), or not drawn there. The thing being gone into never counts as hiding it. Hidden ones are
  counted on the THROUGH RAN line, never silently. SEEN: a panel smaller than half a part's width hides nothing.
  (Corrected: a trial SEEN rule, skip what the part rests on, was first thought to quiet 30 robber SEEN lines; in
  fact those 30 were already gone before this job, chat 15. It costs 1 robber SEEN frame; kept in part 2.)
- Proof both ways: 4.8-19.5 s 137 -> 19 lines (277 touch-frames counted as hidden). Old film (commit 01616fd, the
  robber's grabs of 8 Dec, 44.4-51 and 57.8-64.4 s, new rules on the old drawing): 22 of 31 robber THROUGH lines still
  listed, and every grab moment still caught (the fridge-door grab 58.6-59.8 s by 20+ lines) except one: his head 5 cm
  into a shelf at 50.07-50.23 s, which is drawn in front of the shelf (looked: reads fine). Kittest
  solid_room_lists_only_seen_touches (both ways). Robber SEEN 5 (was 35 at 01616fd): the same 5 without this mend
  (an earlier SEEN change, chat 15), so not this job.
- Left for Sam (not mended, real by the rule): 8 THROUGH lines, her arm on the oven's bottom edge where the lens sees
  it (2-4 cm), and 5 SEEN lines, her forearm "behind" the counter top while carrying the tray (a few cm of depth
  slack). They look fine in the pictures. 6 robber SEEN lines (shop-front post, fridge post 11.5 s) unchanged.
- Cost: process work, about $8 of the app's figure at the time of writing.

## Part 2 (Sam, 9 Dec: "a character moving in front of an object ... not the same as a clipping issue")
- _collides(): a part seen going into a thing is listed only when, round the meeting place, the thing's paint covers
  part of the limb in the finished picture (the limb vanishes into it). SEEN skips the thing a part rests on.
- 4.8-19.5 s: 19 -> 15 lines (5 THROUGH: her arm on the oven's open door, flat glass at 0.96 m; 5 SEEN: her forearm
  near the counter top with the tray; 5 robber SEEN unchanged). Old robber film: every grab moment still caught (the
  fridge-door grab 58.6-59.8 s, 44.98-46.07 s, 49.2-49.4 s, 61.6 s) except the head at 50.1 s as before.
- Tried and TAKEN BACK: judging only the limb's middle with 2 looks (COLLIDE_HITS 2) and a 25 cm SEEN margin: the
  robber's fridge-door grab 59.1-59.8 s and 46.07 s were no longer caught; the employee's 5 THROUGH stayed.
- What the project would need to learn to clear the last 10 (Statement Two): each body part painted as its own layer
  (the people kit paints a person as ONE layer, world.py MAP: LAYER), so the check can see exactly whether the oven
  door is drawn over her forearm or her forearm over the door. Not built here; a job for Sam to name.
