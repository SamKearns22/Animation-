# Handover: Vetoed practice, axe chat 3 to axe chat 4 (17 Dec, ~12:40). READ THIS FIRST.

Rules that bite: 102 (moves by numbers), 30 (a note given twice), Statement Two, Right First Time. Chat 2's handover
(the method, what failed before, Sam's "laughably inadequate" rejection of chat 1) is in notes/archive/vetoed-handovers.md.
**Sam's words this chat:** (1) "I want these movements to be done in alignment with our Right First Time rule. That
means we use our best tools for the job and run the full process." (2) my estimate (1.5-2 h for the axe) was "far too
much time". (3) "do the wrists and the axe here, and open another chat for the pour and the match strike, as that
should be easier". (4) "we are using simple circles as our hands ... those movements are implied in the simplicity of
the circle hand ... you're just artificially locking the moves because you're seeing the circle wrists as static ...
we're not actually really changing the wrists". (5) "Stop and write a full handover."
**Split:** the pour, matchbox, strike, drop and fire belong to the pour-and-match chat (session_01GznaAV53Tcsv3LA438v7Je,
opened by chat 3, Opus high); this job is the axe only. The moves chat removed its stand-ins; board 2's key poses hold
the beats in source/vetoed.py (hook `elif T['in1'] <= t < T['drop_axe']:`, extend to T['out2']). His mark stays 3.45
(moves chat's call); the blade must land ON vetoed.PAPER (x 0.1, z 2.68): paper_item cuts it on T['chop1..3'] (rule 5).
**Done (chat 3), all in axe.py unless named:**
- Tops: hands 25-35 cm forward (15 cm grazed his chest). Pushed.
- The wrist, Sam's point (4): MEASURED first: all 61 haft-into-forearm faults were 2-3 cm grazes within 8 cm of the
  wrist, none deeper. `_forearm_overlap`: the forearm's last 8 cm (WRIST) may take the haft up to 3.5 cm (WRIST_DEEP);
  the rest of the arm, elbow, body and head keep the 2 cm TOUCH. No drawing change (circle hands). After it, a straight
  top-to-bite tally: arm faults nearly gone; left: FACE (axe over his head/hair on screen) and REACH (R fist off grip).
- Planned at the FILM's spot: SPOTS (3.41, 3.45, 3.49), BILL = PAPER (0.1, 2.68), facing_at/V_REST on SPOTS[1]; his
  torso-vs-desk test skipped below z 3.6 (the known mark fault: belly 12 cm in the desk, the moves chat's), arms, hands
  and head still tested against the desk. Checked: the film draws him (midterminal_set.put, facing to_cam) where axe.py
  judges him (lying.place): scale 0.3% apart, same yaw snap (0, no mirror), so judged numbers carry over.
- `vetoed_axe.py` (new, NOT hooked in, NOT run yet): trump_axe(t, j, f, walking, T) -> (j, fwd) and axe_items(t, T),
  keyed on T names (clip_time maps in1/mark1/chop1-3/drop_axe/out2 onto axe.py's WALK/BITES/RELEASE); the axe drawn by
  practice.draw_axe through the film camera; fwd only when every hidden-by-desk axe point is above the desk top.
  It restores body.SS after importing practice.py (which sets it to 1).
**Blocker:** `axe.py plan` at 3.45: bites passing 38, tops passing 26, but "no swing passes": no via point gives a
whole top -> via -> bite chain with no fault (6 tops x 3 bites tried). Chat 3 was about to tally the chain faults
(scratch script, lost with the container: per top/bite pair, sweep VIA_GRID, count each fault kind and keep the best
via's list). Do that first (~10 min, 4 processes), then fix the cause in the tool, not a picture. Likely: FACE on the
fall (the axe crossing his head on screen between top and via) and REACH at the bite from 3.45 (closer to the desk).
**Next (Opus, high):** tally -> fix -> `python3 notes/learn/vetoed-props/axe.py plan` (~20 min at 4 processes) ->
look at every drawing full size where the axe meets his head, hair or arms -> hook vetoed_axe into vetoed.py (the one
elif + people_at line, agreed with the moves chat) -> render the film's axe span (vetoed.clip) -> clipstamp, seeing.py
watch, humancheck, critique pack -> send Sam the clip. The walking carry: use what the plan gives; if none passes, say
so plainly (the moves chat offered an upright axe at his side, hands low).
**Time:** Sam finds the pace far too slow. Keep runs to what's needed; don't re-sweep what has passed.
**Needs Sam:** nothing open (he asked for this handover; ask before opening the next chat if he hasn't said).
**Don't touch:** notes/vetoed.md, the pour/match branches of vetoed.py, the pour-and-match chat's files.
