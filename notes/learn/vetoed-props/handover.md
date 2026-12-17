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

## Pour-and-match chat 1 (session_01GznaAV53Tcsv3LA438v7Je, 17 Dec): STOPPED by Sam mid-plan ("Stop and write a full handover"). READ THIS FIRST if you take the pour.
**State: no clip made, nothing sent to Sam. The film is untouched** (the hook into source/vetoed.py is saved as a
patch, not applied, so board 2's key poses still hold those beats). Branch: `claude/vetoed-pour-match`.
**Files (here):** `pourmatch.py` (the whole move, moveplan order: room, tries, judge, plan, body, scan, record; header
explains it), `pourmatch-hook.patch` (the vetoed.py hook: `git apply notes/learn/vetoed-props/pourmatch-hook.patch`).
The patch: `_pm()` loader; trump_pose's kerosene branch and match branch (extended to `T['fire'] + pourmatch.AFTER`)
return `_pm().pose(...)` (so the shared grip line is skipped: pose sets j['grip'] itself); the old `stream` append
in trump_items removed; paper_item's timed wet patch replaced by `draw_wet` (desk, then the soak on the bill) and
`wet_on_bill`; fire_item calls `pourmatch.fire_item` (the board's flames kept as `_old_fire_item`: delete it);
people_at adds `pourmatch.items(t)` (stream, falling bottle, falling match) from T['pour'] to T['fire'] + 2.
**Found (said plainly, check before trusting the notes):**
1. MEASURED: through midterminal_set.put the kit draws his kit x+ (his R hand) on screen RIGHT (unmirrored), though
   views.snap calls his -2.7 degree yaw mirrored; held3d.body_point then aims every hand the wrong way (a fist meant
   for world x -0.42 drew at +0.33). `kit()` passes abs(yaw); solids are NOT mirrored. After this, predicted fist and
   bottle-mouth screen points match the drawn ones within 4 px (REC['mouth'], REC['fist']). The film notes' "his x+
   is screen LEFT" looks wrong for this drawing path: the film chat / axe chat should check their own aims.
2. A capped bottle cannot pour: `bottle_prop` draws vetoed_props' bottle with the cap off (open rim).
3. Tipping back in 0.15 s flung drops 1.5 m off the desk (mouth at 4 m/s): tip-back now 0.35 s (sweep ends tb-0.75).
4. Running `pourmatch.py plan` as __main__ made the film import a SECOND copy whose OVERRIDE was empty (every try
   judged on the defaults): fixed by `sys.modules['pourmatch'] = __main__` in the main block.
5. Held props vs the holding forearm (THROUGH) and prop points inside the fist (LAYER) are excused, as axe.py does.
**Tries so far:** POUR: 63 of 648 pass (hand height x lean x tip x start x end); best: hand from (0.42, 1.02, 2.78)
to (-0.06, 1.02, 2.83), lean 28, tip 130 (score: share on the bill + width of the wet - lean). 28 degrees of lean may
read as ducking face-on (the film damps the stand-up lean to 0.35 for that reason): LOOK at it; if it reads wrong,
restrict POUR_TRIES lean to <= 20 and accept fewer passes. DROP: 0 of 108 pass. Why: (a) the match lands 5-8 cm from
the nearest kerosene: `match_fall` puts the head only straight above the fist (0.5 x MATCH_L x 2.2) and the drawn
match may lean; the hand's own key `drop` is the try's point but the head is offset from it: aim the HEAD (not the
fist) over a landed drop, i.e. drop = landed point minus the head offset; (b) many tries REACH 1.0-1.18 and the
forearm into his body: try hand heights 1.02-1.12 and leans 14-24 only, drop points with x 0.0-0.3 (his R side).
**Not yet built or judged at all:** the matchbox from the pocket (POCKET kit point), take, strike, hold-up keys
exist with guessed world points (DEFAULT box/hold/brace) but have not passed a scan; the L palm braced on the desk
during the lean (moveplan.rest_on way via truesize.on_surface) passed in the pour tries; the falling bottle item is a
plain rectangle (look at it); fire_item (cells over the wet, MV.flames, SPREAD 0.7 m/s) never rendered.
**Next, in order:** fix the drop aim (a, b above) -> `python3 notes/learn/vetoed-props/pourmatch.py plan` (~2 min;
writes pourmatch-plan.json, scans in2..fire+0.8, records in notes/moves/vetoed.json) -> fix scan faults in the box /
strike / hold keys -> apply the patch -> `pourmatch.py near T OUT` at the tip, mid-sweep, let-go, strike, hold,
release, fire+0.5 (look full size where bottle, box, match meet his head, hair, arms; one sheet: limits.py sheet) ->
`python3 source/vetoed.py clip OUT.mp4 25.0 32.5` -> clipstamp, seeing.py watch, humancheck, critique pack -> send
Sam ONE plain-words message (CLAUDE.md "Speaking to Sam"). Times: in2 25.08, mark2 26.28, pour 26.68, matchbox
28.68, strike 29.28, fire 30.08. Don't touch axe.py or the axe branch.
