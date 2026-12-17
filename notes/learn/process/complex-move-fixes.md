# Make the axe failures impossible next time (Sam, 17 Dec: "Much better. Please ensure that whatever errors
# contributed to this not working the first time around are permanently fixed and won't impact our next attempt at
# a complex move.") Process job: costed apart from the film (Sam, 2 Dec).

Each fault below was fixed only inside the axe's own files (notes/learn/vetoed-props/axe.py, vetoed_axe.py,
source/vetoed.py). Move each fix into the SHARED kit so any film's next complex move gets it without anyone
remembering, with a kittest that fails on the old behaviour. Details: notes/learn/vetoed-props/handover.md,
"Axe chat 5, round 2".

1. Held prop drawn under the head. views_d draws held props BEFORE the head, so a prop nearer the lens than his face
   (the axe blade 60 cm in front) was covered by head and neck. Fix in the kit: a held prop (or the part of it)
   nearer than the head is drawn over the head; hands stay over what they grip. (Axe workaround: vetoed_axe.
   held_axe_items redraws it as a scene item with the fists cut out.) Also flat things drawn after people (the bill's
   cut over the blade).
2. Picture check (source/cover.py) blind. (a) Props drawn by a film's own draw function are never recorded: make an
   unrecorded held prop a COULD NOT TEST that stops the send (or record held props automatically in the kit, at
   their depth per pixel). (b) People not in a places view get their depth GUESSED from drawn size: Trump read 4.2 m,
   true 6.4 m, so every "desk over trump" line was a real blind spot that chats called false alarms. Make a guessed
   depth on a film with 3D marks a fault, and give films a one-line way to pass the true distance (vetoed._lens_d).
3. Thin things pass THROUGH. clipcheck.overlap measures how far two solids must part, so a 2 cm blade wholly inside a
   desk or a body never exceeds TOUCH. Add a points-inside test for thin solids to the shared judge (moveplan /
   clipcheck), on the DRAWN shape (the axe's solid was 2 cm bigger than its drawing at the bite).
4. Judged pose != drawn pose. The film fitted the arms onto its own body (other clock, lean, standing vs walking):
   frames the plan passed were refused by the kit, and could equally have clipped. Shared rule + check: a film draws
   exactly the pose the plan judged (moveplan record), and a kittest compares them.
5. The plan's figure check was not the film's (the film's 3D arm test, views.check_arm3, refused a carry the plan
   passed). The shared judge must run the same checks as the film's drawing path, on and off screen.
6. Legs sampled too coarsely (16 steps missed a 2 cm fault) and a late-binding lambda aimed a leg at the wrong pose:
   the plan's scan and its leg judging disagreed. Shared: the final scan at every frame is the gate, legs sampled at
   frame rate, and a kittest that scan == leg judge on a sample plan.
7. A carry/hold tied to a pose of the action (the swing) instead of being searched as its own pose; a carry search
   existed (chat 3) and was never connected. moveplan: every held pose (carry, rest, ready) is its own judged key.
8. A note's limit stretched: Sam OK'd the axe crossing his FACE mid-swing; a chat turned that into "may cross any part
   of him". Notes' allowances stay as narrow as Sam's words (Right First Time point 7).
9. My eyes passed faulty frames twice (Statement Two): no clip of a complex move goes to Sam on a look alone; the
   checks above are the gate, and the message to Sam says frame by frame what happens.
10. Pour chat 2's finding, still unchecked: held3d.body_point / views.snap may mirror his x (a fist aimed at -0.42
   drew at +0.33). Check every film's aims and fix in the kit.

# DONE (process job, 17 Dec, session claude/complex-move-fixes-1797519199): each fault now held by the shared kit
Each has a kittest in source/kittests_complex.py that fails on the old kit; rule 102 reworded as (a)-(f).
1. views_d._props_over_head: a held prop marked over_head (held3d.prop_marks from its points) is drawn again after the
   head, fists over it. Test held_prop_over_head. LIMIT: all or nothing (a prop part in front of and part behind
   the head is not split per pixel; the picture check still judges it).
2. cover: held props recorded as their own thing (views_d taps; draw.depth, or a flat prop at the gripping wrists'
   real depth on a new film); cover.at(who, metres) gives the true distance in one line; a guessed distance on a new
   film with 3D marks is COULD NOT TEST. Tests held_prop_recorded, true_distance_not_guessed. FOUND on Vetoed:
   seated/rising Trump (9.6-10.2 s) had a guessed distance: fixed (cover.at in trump_items); the axe's haft showed
   unrecorded at 17.125 s: vetoed_axe now gives the whole axe's depth.
3. clipcheck.deep / points_inside; overlap counts a thin solid's depth inside (new films). Test thin_inside_caught.
4. moveplan.as_judged against record(poses=). Test drawn_pose_is_judged.
5. moveplan.judge_with runs drawing_checks (check_arm3 both arms + the film's own) on the pose draw() returns.
   Test judge_runs_drawing_checks.
6. moveplan.samples / gate (every drawing; judge == scan); late_lambdas (record refuses). Test judge_at_frame_rate.
7. moveplan.phase_faults (record refuses a held phase with no own key judged alone). Test held_poses_own_keys.
8. moveplan.Allowance / waive (wider than Sam's words: refused). Test allowance_as_narrow.
9. clipstamp.moves_gate (moveplan.send_faults): a recorded move with no clean every-frame gate is COULD NOT TEST,
   so not sendable. Test no_send_without_gate.
10. views.drawn_snap (front/back never mirrored) in held3d.body_point, views_d and touching. MEASURED: a fist aimed
   at yaw -2.7 lands 15 px from its aim (was 253 px). Test aim_not_mirrored_front_on. Pourmatch's abs(yaw) is now
   harmless; no finished film calls held3d directly.
Films finished before 17 Dec (source/data/finished-before-1217.json) keep their old check measures; no look changed.
