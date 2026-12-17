# Handover: Vetoed practice moves, chat 2 to chat 3 (17 Dec). READ THIS FIRST.

Rules that bite: 102 (moves by numbers: plan, judge, scan, record), 30 (a note given twice), Statement Two.
**Done (chat 2):** the axe rebuilt by moveplan's order in `axe.py` (here): his body (clipcheck.person_solids), the desk and
the axe as solids through the film's locked desk camera; one judge for every pose: figure guard, THROUGH (axe vs every
part of him and the desk, his arms vs his own head and body, him vs the desk), REACH (each fist on its grip, measured
in the drawing's own frame), LAYER (where the axe covers him it is nearer the lens), FACE (no arm or axe over his drawn
head, HAIR INCLUDED: head_box), SEEN. Tries: 69 bites and 20 tops pass; the timeline (film beats 17.3/18.7/20.1,
let go 21.1) runs every raise, fall and pull along one judged swing; the throw is a level sweep out left.
**Found:** (1) the film's mark (0, 3.45) puts his belly 12 cm inside the desk: he must stand at z 3.62. (2) The solid
room (world.py) is BLIND on this set (no plates, no people: sets.py's camera, not the places kit): DID NOT RUN on every
Vetoed frame. (3) Two hands together overhead, seen straight on: an arm always crosses his face (13-60 px); the swing
goes over his LEFT shoulder (screen left), hands at chest/shoulder height. (4) truesize cannot measure Trump (no side
view): rough solids, so the 2 cm touch limit (clipcheck.TOUCH). (5) The walking carry fails at 7-15 visible moments.
**Not sent:** a clip rendered before the hair test had the haft crossing his quiff (in front of him, drawn under the
hair) on 3 drawings; deleted. With the hair counted, NO swing passes yet (18 top/bite pairs x 486 middle points).
**Next (Opus, high): finish the axe.** The blocker now is his crossing forearm (kit R) grazing his chest 2-3 cm at the
start of the swing (s 0.08-0.21), from tops with the hands only 15 cm in front of him: restrict tops to hands 25-35 cm
forward, blend the elbow to 'front' early, then `python3 notes/learn/vetoed-props/axe.py plan` (~10 min: it saves
axe-plan.json, scans, records); look at every drawing full size where axe meets head/arm; `clip OUT`; then clipstamp
(`clipstamp.stamp(path, axe, times)`) and `seeing.py watch` on it before sending. Then the walking carry, pour, match.
**Needs Sam:** nothing. Handover check: its one STOP is source/vetoed_props.py (the film chat's file) with no kit-catalogue row: the film chat's to add. Fixed here: handover.py crashed (a second `import glob` inside main). **Read:** CLAUDE.md, this file, axe.py's header. Don't touch notes/vetoed.md or source/vetoed.py.
**Sam, 17 Dec (after the moves chat built a pour, match, fire and axe stand-in itself), his words:** "2. I want these
movements to be done in alignment with our Right First Time rule. That means we use our best tools for the job and run
the full process." (Option 2: take them out now and wait for this job's versions, even if the animatic is late.) So
chat 3 builds the axe, pour, match and fire, all by the full process (moveplan order, seeing, clipstamp, humancheck,
critique pack), as functions keyed on vetoed.T for trump_pose's hook; the moves chat was asked to remove its versions.

## Split, 17 Dec ~12:00 (Sam's words: "do the wrists and the axe here, and open another chat for the pour and the match strike, as that should be easier")
- **Axe chat 3 (session_01GznaARrEwU9GGjchF1Q7T5):** the wrists (fists locked in line with the forearms, so a two-handed
  haft turning cuts through a forearm: the most common swing fault, 103 of ~250 in a tally), then the axe swing.
  Found here: top-of-swing hands 25-35 cm forward clear the chest graze; still no whole swing passes.
- **Pour-and-match chat (opened by chat 3):** the kerosene pour, the matchbox, the strike, the drop and the fire, by
  the full process above, in its own file here (vetoed_pour.py / vetoed_match.py), hooked at source/vetoed.py's
  trump_pose `elif T['in2'] <= t < T['matchbox']:` and `elif T['matchbox'] <= t < T['fire']:` (board 2's key poses
  hold those beats now), plus fire_item / people_at. Facts it needs: his mark stays at 3.45 (moves chat); the bill is
  vetoed.PAPER (x 0.1, z 2.68, desk top y ~0.766): the stream and the match land ON it (rule 5); the bottle and
  matchbox are drawn flat by source/vetoed_props.py relative to the fist (tilted in the screen plane only), so the
  hand itself must be over the bill in depth (z ~2.7: a long reach and a lean from 3.45); the film's stream() falls
  straight down on screen from REC['mouth']. The bottle must leave his hand somewhere physical before the matchbox
  (lowered behind the desk and let go is the cheapest honest way). Don't edit the axe branch or axe.py.
