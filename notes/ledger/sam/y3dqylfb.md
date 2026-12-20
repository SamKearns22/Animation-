# Sam's messages, chat cse_01GznaASBaXjwCWWY3dqyLFB (handover.py log)

### 2026-12-20T11:40:23
Handover: House of Commons, build chat 13

You are continuing Sam's House of Commons build in the GitHub repo SamKearns22/Animation-.

Start:

1. Check out the main line, claude/create-claude-md-oe8z4g.
2. Run: python3 source/handover.py start session_01U3pKQybEdZZ8z2dM2nDPwV --notes notes/commons.md
3. Read CLAUDE.md.
4. In notes/commons/construction-plan.md, read only the last three sections: "Build chat 12, after Sam's notes 9-12", "Room against the references" and "Next chat (build chat 13)".
5. Sam's notes table is in notes/commons.md (rows 9 to 15 are from this chat).

Sam said Y to rebuilding the room's look from his photos (row 15). None of it is built yet. Do it in this order:

1. Walls, galleries and ceiling (source/commons_set.py, shell_parts):
• square raised oak panels in rows, not pointed arches;
• gallery fronts with upright wooden rails and a handrail;
• tall leaded windows above the side galleries;
• a higher ceiling with a dark timber grid, a pale skylight down the middle, and hanging glass lanterns on chains.
2. Benches: tall, deeply buttoned leather with rolled backs and carved oak end posts.
3. The Speaker's chair: a tall carved canopy with the royal coat of arms over the buttoned green chair.
4. The Table: panels of carved upright bars, not arches.
5. Cameras: line up the seven close-up TV cameras (3, 4, 5, 7, 10, 11, 12) on their stills, as was done for 1, 2, 8 and 9.

References: Sam's photos are in references/commons/sam-photos/ (four empty, four packed, plus a README). Parliament TV's nearly empty frames are in references/commons/empty/.

After each step:

• Run python3 source/commons_compare.py sam OUT.jpg (Sam's photos beside ours from the same spot) and python3 source/commons_compare.py sheet OUTDIR (all 12 TV cameras).
• Look at the result as a viewer against the photos before sending.
• Send Sam the sheet.

Lessons from this chat (Sam's notes 9 to 12):

• Never send anything you haven't judged as a viewer against the references.
• Build on the satire film kits: talking mouths, head movement, blinks, the passed gestures, the satire hands and the paper look (see source/commons_pmq.py).
• The PM is filmed front-on or front-diagonal.

Done this chat:

• PM despatch box test 3: animations/commons-pm-box-test-v3.mp4.
• The despatch box is now its real size.
• Burnham's hair and front head are fixed.
• Glasses no longer wrap the face like goggles.
• The room comparison sheets are in notes/commons/.

Still open:

• The crowd sits too sparse and in one stiff pose.
• The PM's hand gesture is small, and the benches behind him are still.
• There's no voice yet.
• Sam hasn't answered on the Speaker's chair test 3.

At the end: push to the main line and the chat's own branch, then run python3 source/handover.py end --notes notes/commons.md.

Please also continue Dumbsday lessons

### 2026-12-20T11:45:10
Can we make it so that kit tests are done once the work is complete? And I don't think the Domesday work is complete yet. It really slows everything down if we run a 90-minute kit test in the middle of work.
(handover log: not found in the chat record after 20 s; saved as Sam's)

### 2026-12-20T12:11:40
Is Dumbsday working in a separate chat?
(handover log: not found in the chat record after 20 s; saved as Sam's)

### 2026-12-20T16:14:59
Yyy

