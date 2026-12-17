# Handover: Vetoed practice, axe chat 4 to axe chat 5 (17 Dec, ~13:35). READ THIS FIRST.

Rules that bite: 102 (moves by numbers), 30, Statement Two, Right First Time. Chat 3's handover is in
notes/archive/vetoed-handovers.md (the method, the split, the film's spot 3.45 and BILL = PAPER (0.1, 2.68)).
**Sam's words this chat:** (1) asked whether the swings failed by hitting his head or only by going near it: NONE hit his
head (checked every fault: the only real contacts were the haft on his own forearm/upper arm); they failed the picture
test "axe over his head or hair on screen". (2) His Y, word for word: "Yes, absolutely. It's not a problem if an item
goes across the face or the hair while he's swinging an axe. And I've never implied that that's a problem. In fact, it
makes sense when somebody is making that particular movement." (Right First Time point 7: that limit was chat 2's
invention, not Sam's; never put it back.) (3) "When you say you're running the full plan, what does that mean?" (answered
in the chat's last message.) (4) "Stop and write handover in this chat."
**Done (chat 4), all in axe.py unless named; pushed:**
- Tally (what chat 3 lost): middle-of-swing poses alone: 1712 of 1944 failed REACH (R fist off the haft) at via x -0.5/
  -0.4; whole chains failed FACE because VIA_GRID alpha (0-30) twisted the swing plane 75 (top) -> 0 -> 55 (bite) half
  way down, sweeping the axe across his head.
- Fixes in the tool: axe FACE test replaced by a draw-order test (screen_faults: where the held axe covers his head or
  hair on screen it must be nearer the lens than the head's front; arms keep the FACE test); VIA_GRID moved towards his
  middle, the via's alpha from via_alphas(top, bite) (one swing plane); each via judged alone before its chain
  (judge_via_alone: 1 judge, not 25); S_THROW 0.5 (he lifts it half way back up the swing before the throw: from 0.8 no
  throw passed, R fist 4-5 cm off); carry 0.32 (the only walking carry with no visible fault); scan skips moments he is
  off screen (R18, as the plan already did).
- The passing swing is saved in axe-swing.json; `python3 notes/learn/vetoed-props/axe.py plan reuse` replans only the
  carry, throw, scan and record (~5 min). Plan without `reuse` re-sweeps everything (~10 min).
- Result: plan + scan 0 fault times; axe-plan.json written; record in notes/moves/vetoed.json.
- HOOKED into source/vetoed.py: `_axe()` loader; in trump_pose `if T['in1'] <= t < T['out2']: return
  _axe().trump_axe(...)` before the pistol branch; people_at adds `_axe().axe_items(t, T)` from drop_axe-0.2 to out2+1.
  The board's old axe branch is left in place but never reached (left so the pour chat's patch merged cleanly):
  delete it. Merged with the pour chat's hook (both kept); stills at 18.88, 22.75, 27.0 render.
- Looked (one sheet, phone size, 17.7-22.75): carry and raise over his left shoulder (screen left) read right; the axe
  crosses his face on the way down (Sam: fine); thrown out to screen left. NOT yet looked at full size.
**Blocker (must fix before any clip): the bite lands at (0.36, 2.76), 26 cm right of the bill.** Measured: all 38
passing bites land at x 0.36-0.71, because HAND_GRID x is (-0.2 .. 0.1): the nearest ones sit at the grid's left
edge, so the search never tried hands far enough to his left; lower alpha also moves the landing left (alpha 45 with
butt x -0.17 landed 0.38). Paper_item cuts the bill at chop times, so the cut and the blade now disagree in the film.
**Next (Opus, high):** HAND_GRID x to (-0.5, -0.4, -0.3, -0.2), ALPHAS add 15; in plan() keep only bites that land ON
the bill (|lx - 0.1| < 0.08, |lz - 2.68| < 0.1) instead of the nearest; delete axe-swing.json (the bite changes the
swing) and run `axe.py plan` (if no bite lands on the bill, tally its faults first, as chat 4 did); look full size where
the axe meets his arms and the desk at the bite; delete the board's dead axe branch; render `python3 source/vetoed.py
clip OUT 17.0 24.3`; clipstamp, seeing.py watch, humancheck, critique pack; send Sam the clip (CLAUDE.md "Speaking to
Sam"). Nothing sent to Sam this chat.
**Pour-and-match:** chat 2 (below) finished, clip sent to Sam, pushed to the main line. Don't touch its files.
**Needs Sam:** nothing open.

## Pour-and-match chat 2 (session_01J1JB7WGWUyTZqWzEqJsXb9, 17-18 Dec): BUILT, clip sent to Sam as the animatic. READ THIS FIRST if you take the pour.
**State:** hook APPLIED in source/vetoed.py (pourmatch's pose/items/wet/fire; the board's old fire deleted); plan in
`pourmatch-plan.json` (pour 0.50 -> 0.04 at hand height 1.18, tilt 130, lean 16; box (-0.08, 1.2, 3.12); match let go
at (0.11, 1.12, 2.80)); scan 0 faults, physics ok; body check clean; clip `animations/vetoed/pour-and-match.mp4`
(25.0-32.5, `python3 source/vetoed.py clip OUT 25.0 32.5`). Waiting on Sam's notes / Y; no final without his clear yes.
**Fixed in the tool (pourmatch.py), each from a scan or a look:** (1) the judge read the film's pose, so with the hook
unapplied it judged board 2's stills (apply the hook BEFORE planning); (2) the match's let-go speed came from a 0.02 s
step off the ease's tail (0.3 m/s, threw it 8 cm): 0.002 s, head a whole match above the fist, aim_drop aims the head;
(3) lean leads the hand onto the desk and lags it off (only then); (4) elbows worked out where the hand IS (two blended
elbows swung inside his belly); a new elbow-in-body test; a hanging arm may be straight (REACH false faults); (5) box
sweep (judge_box, let..rel every 24th s); (6) kerosene: drops take the HAND's speed, none while tipping back (were
flung 0.6 m up), FLOW_AT 115 (95 made a curl), stream 1.6x thicker, wet patch darker with a shine; pour tries score
height, width and no hook (both tip directions tried; -tilt fails ON); up key lowered (high pour swung the bottle over
his face; the pour judge now checks the tip-back); (7) falling bottle drawn as the bottle, hidden below the desk's far
edge; landed match lies flat in the room; match flame 1.5x, flare 1.35x; hold point before his chest (was arm straight
out); matchbox label and wide strip; P() merge bug (dict(**a, **b) crashed with a plan file present).
**Also:** source/vetoed.py clip now runs humancheck (Writer, OUT.bodycheck.json) - it never did for this film.
**Left open (said to Sam):** the fire covers the soaked middle (~0.5 m), not the whole desk: a wider pour overstretches
his arm from his mark (REACH 1.06-1.36); the aide shows no growing alarm in this span (aide_pose: the film/moves chat's);
the clipping check's 6 desk lines are the known false faults (process job).
**Don't touch:** axe.py, vetoed_axe.py, the axe branch.

## Pour-and-match chat 1 (session_01GznaAV53Tcsv3LA438v7Je, 17 Dec): STOPPED by Sam mid-plan ("Stop and write a full handover"). (superseded by chat 2 above)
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
