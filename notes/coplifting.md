# Notes for Coplifting (one file, numbered; mark each done as it is fixed)

## Where things stand (the ONE handover, 15 lines at most)
- **Rules that bite next:** 41, 89, 24 (cost: film about 9% so far of the 22% plan), 3 (benchmark goes into the film code), Right first time 1.
- **Done:** plan chat 1 (beat sheet, 19 shots locked, 22% Y); chat 2: acting list, hairstyles, builds; chat 3: cast picture (Sam: "These are good", stubble added). Chats 4-5 (the shop, the film's frame and board) and the shop's notes rounds: notes/archive/coplifting-notes.md.
- **Sam: "Override the board and continue building the film" (07 Dec, chat 5):** board passed by his Override. His check: the employee never moves on the board (a gap, not a choice): give her a round in the 9 counter-side shots (coffee machine, holding oven tray, back) in stand_at(t), then her work moves. Her round: done in chat 6; her work moves still to come.
- **Done (chats 6-7):** rule 100 and the prop sheets; the employee's round; the acting file; the robber's grabbing, round 2 (Piece.fresh, plan_grabs, palm shove). Full lines: notes/archive/coplifting-notes.md "Handover lines moved out in chat 8".
- **Done (chat 8, 07 Dec):** the employee's work moves, source/coplifting_work.py (ROUND: coffee x4: screen tap, a glance back, cup out and set down (CUP_SPOTS), a fresh cup from the new stack "the cups to hand by the milk jug" in the places file; the oven: two checks (door down, top tray half out and back, door shut) and one fetch (tray out, carried side-on on the brisk gait, set on the worktop, back to shut the door); tidying the worktop tray's rolls (JIGGLE straightened); oven stand x -0.45, depth 7.25 (centred on the oven she was half out of the picture; the door swings 0.41 m towards her); her door hand is her left (the oven is on her left); upright while the door handle swings past her chest (_door_lean: leaning in folded her elbow, the arm guard caught it)). Shop kit: places_shop.At (a loose thing's frame), tray(), paper_cup() (the machine's own cup, shared), oven_spots(), machine_spots(). KIT FIX: touching.Placed.body mirrored every hand for a person seen straight from behind (6-7 hand widths off; the check stopped the frame); fixed, kittest touching_lands_from_behind (fails on the old code, passes now).
- **Rehearsal clips sent:** chat 8: coplifting-rehearsal-work.mp4 (her coffee, tray); chat 9 (07 Dec): animations/coplifting-rehearsal-grab.mp4 (grab on the new wall, 44.4-48.6 s) and animations/coplifting-rehearsal-glance.mp4 (her slower look, 3.6-6.4 s). Sam's view on both still to come. Critique hunt 1 (source/data/critique/coplifting/r1-p3): my crops were poor (they cut the second officer and caught the manager as 'the front woman'), so most lines are crop artefacts; real ones to check next chat: the robber is small and his black hoodie merges with officer 1's black sleeve beside him; no clear hood or scowl at phone size. A stray helper file /home/user/Algorithm-/placeholder is outside the project and was not removed (deletion blocked). Seen and left: her walk in shot 14 passes behind the manager; at the oven her left elbow touches the picture's left edge.
- **Sam, chat 8 (07 Dec), word for word:** "We need to keep the positioning of TikTok's buttons in mind when we stage things. Look at the opening of DWP'd -- see how the rightward character is almost hidden by the buttons? I don't want that to happen with our robber and it might mean we have to 180 the positioning of the fridge and robber" **DONE chat 9:** the side wall's fittings (fridge, door, cafe seating, wall slats, domes) mirrored about camera B's own axis (right wall now x 2.4, as the left; A cannot see past x 1.5); robber (1.45, 2.95, facing +x: mirror gave the other side of his body to the shelf order, so he stands 0.2 m nearer the camera to reach 37 products); officers moved to x 0.25 and -0.25 (they were 0.62 and -0.12: officer 1 hid the robber; officer 2 further right put his hands under the buttons) = a staging change SAM HAS NOT YET SEEN: his Y/N asked with the clip. appsafe now reads heads, hands and what they hold (HELD 30 dots), run at the end of plan_grabs (all clear). plan_grabs: 20 products pass; CYCLE 0.8 -> 0.85 so 20 grabs fill 40.6-58 s. KIT FIX: touching.Placed read every left-facing person's hand points unmirrored (hand checked 10 hand widths off; kittest touching_lands_turned_left).
- **Review of the employee clip (hunt 1, source/data/critique/coplifting/r8-p1):** at phone size the cup and the door being pulled down barely show, the carried tray a little (her back to us, behind the manager); her body merges into the manager's shoulder at the coffee and the worktop. Wrong readings left as they are: the oven's orange (its lit inside), the manager's mouth (stand-in timing). Hunt 2 after Sam's view.
- **Sam on the employee clip (07 Dec, word for word):** "All good except for the weird quick side head turn she does, feels robotic." **DONE chat 9:** the look is now 1 s (coplifting_work GLANCE: in 0.5-0.85, held, back 1.1-1.5 s into a coffee), 45 degrees at most, so her head stays in the three-quarter-back drawing (70 reached the side drawing: a pop). Left: her head still swaps from the back drawing to the three-quarter-back one at 22 degrees (one drawing swap; an in-between head drawing is the thing to learn if it still shows); shoulders leading is not possible on the flat body without a swap.
- **Sam, chat 8 (07 Dec), on the end-of-chat check (handover.py end), word for word:** "Honestly you can probably get rid of that entire check function except for the films notes bit" **DONE chat 9:** `end` runs the film's-notes check only (every ask of Sam's carried in the notes); the other checks and their 12 kit tests are gone; it runs in 0.06 s.
- **Sam, chat 9 (07 Dec), on the grab clip, word for word:** "he's leaning far too forward with his head and he's not actually taking the items that are there and removing them -- he reaches his hands in but the items don't change. You could move the police officers a little over to the right safely without interfering with the buttons. I think you should make a genuine effort to look at what you have made -- you have the tools to do so. It's no good to anyone to provide something that 'you haven't seen'. Open a chat for seeing, analysing and improving the robber part and a seperate one for producing an animatic of what we have so far." **Chat 10 (07 Dec) DONE, looked at (contact sheets, shelf crops): head lean (LUNGE 18 -> 4, MAX_BEND 42: upright now, a tip as he reaches); a take empties a whole slot (coplifting_grab.taken: the front one AND its twin behind, which hid every take); plan_grabs' seen test now looks after the yank, with him drawn; GRABS re-planned (20); the hoodie a faded black 50 48 52 (apart from the sleeve: seen); POLICE letters spaced by their own widths (people_work.word). Sam's chat 10 notes, word for word, all DONE: "The glass display area is too deep, too, let's bring the camera forward but also reduce the size of that top display surface area by 50%" (cases 0.8 -> 0.4 m, till moved on); "Camera up a little bit, eye level with police, closer to police, we shouldn't see the service-side of the counter" (B up 1.68 at 6.65); "Have cop 2 stand back two steps, so he's slightly behind his colleague" + "move cop 2 a tiny bit to the right" (officer2 -0.38, 4.9; officer1 0.05); "'Police' text has sloppy pagination"; "I will decide if it is too small for a phone" (no phone-size judging); "You don't need to run a check for the buttons as we moved him already. Please adapt to Right First Time and not implement useless checks" (appsafe out of plan_grabs). **Chat 11 (07 Dec) DONE, looked at:** seeing.py whereis + touching.glow on shot 17 (camera B's new place: his drawn box x 54-194, y 844-1358 at full size): at the end of a yank most slots show whole; the bag hides the low salads 21-22, his head and shoulder 36, 37, 51. plan_grabs now keeps a take only when SHARE (60%) of the product's OWN picture (its change in the empty room) shows with everyone drawn; GRABS re-planned (20; 21 dropped at 50%). Found while looking: frame(view, {}) drew everyone (now {} = the empty room). Seen and fixed: at the low salad shelf he folded 38 degrees and half his head left the picture's left edge; now he bends his KNEES (coplifting_grab DIP 190 units, views' bob; hips tip 14). Clip re-made, crop box on his new place: animations/coplifting-rehearsal-grab.mp4 (44.4-51.0 s, sent). Critique hunt 1 (source/data/critique/coplifting/r11-p1): phone-size lines are Sam's call; false alarms marked (officers face the lens: they talk to the manager; the crop's dark shape is officer 1); real ones for Sam's view: officer 1's arm hides the robber's legs, so the knee dip may read only as his head ducking; the bag hangs at hip height in the close-up. **Sam, chat 11 (07 Dec), word for word:** "'Contact sheet' a useless tool for me Personally as I need to see it in motion to make any judgement, delete from standard filmmaking practice" Then: "Not what I said. Sometimes images are useful. The contact sheet you sent was not and I don't need to see that particular thing." DONE: rulebook, Messages to me (no contact sheet sent to Sam or named as a step; other pictures as before). **Grab clip NOT sent (chat 11):** the clipping check (cover.py faults/_over, rule 99) says officer2's body is drawn over officer1's right arm (44.4 s, 23 of 27 frames, up to 182 px); seeing.py's layers show officer1's arm on top in 12,258 of 12,284 dots: both sleeves are black, so a colour match blames the wrong officer (a false alarm in the TOOL: fix it to read the recorded drawing order, then re-stamp: clipstamp.py check). Sent only if Sam types Override. Also seen at full size: at 46.75 s his hand on drink 44 cannot be seen (behind his head or the fridge post): find which, fix the drawing.
- **Sam, chat 12 (08 Dec), word for word:** "Finish all essential elements that would get us to the stage of passing over to a rendering chat for Animatic 1" then "Let's get this wrapped up." **DONE chat 12, looked at:** (1) clipping check TOOL fix: cover.painted_first (two people, the far one painted wholly before the near one: not a fault; records carry `seq`, the paint order), kittest painted_first_not_over; cover._excused now also excuses a person seen THROUGH an opening against the room (was one way only). Grab clip re-stamped clean and SENT. (2) The 'hand on drink 44' fault was really: a carried product was painted over his fist (46.0, 46.85 s: the fist vanished, the product floated); now j['grip']/['wrap'] R while held (not while shoving into the bag), looked: fist over bottle and sandwich. (3) The walk out (coplifting.robber_walk/robber_leaving/door_open): bag lowered 0.6 s after "That's crazy", then moves.gait 'walk' at 0.9 m/s (its own speed: no sliding), bag heavy at his LEFT side (kit's 'back' drawing swaps sides: looked, fixed), turns through three-quarter, pushes the shop door OUT (places_shop shop front `open` < 0 now swings out), seen through the glass outside (shop front draws paint_with's `beyond` on its street layer, clipped), turns left along the pavement and out of sight past the front's end (64.4 s); the door shuts on its closer. Clip animations/coplifting-rehearsal-walkout.mp4 (57.8-64.4 s), clean, SENT. Critique hunt 1 (source/data/critique/coplifting/r12-p1): size lines are Sam's call; officers' mouths move because they speak in shot 19 (helper's brief said no words: false); arm shapes and stubble are the passed cast; real ones to look at if Sam agrees: at 61.0 s the open door's push bar crosses his hips (the leaf drawn over him as he passes), and outside (62.8 s) he may read as still inside, far down the shop. Movement monitor on the grab clip: 4 takes (45.08, 45.93, 47.63, 50.18 s) whose empty slot is mostly behind his body at that moment: Sam's call (phone size is his).
- **Done (chat 13, 08 Dec), looked at:** (a) the manager's hand on the counter (acting list row 18): from 7.0 the counter top (1.0 m, back edge 6.3) was out of her reach, so she stands one step in (STAND 0.42, 6.6; a little bigger in camera A); her right palm laid on the glass top by the PICTURE (coplifting.manager_hands: touching.reach + check_thing; a place in her own units hovered 60 px above, the counter being 0.4 m nearer the lens) and painted again over the case (_hands_over: the hand and the forearm below the back rail, the till and card reader kept in front). Her left hangs relaxed: on her left the counter is the till (a hand on its base showed only as a pale sliver, read as a thing; looked). Further left she hid the employee's worktop, so her x is kept. Elbows down (out read as hands on hips). Moves file: `code: manager_hands` in her 9 blocks. Sam HAS NOT SEEN the step in. (b) Pre-flight (--text): the 48 brief rows ticked (all 32 lines word for word against the film); SHOT_MARKS (manager in A, both officers in B; robber and employee turned by the staging); KEEP_CLEAR (coplifting.face_box: each face in its shot's camera); HEAD_LIFE stand-in from the stand-in syllables (coplifting.head_life, on views' sp['head_life'] via face_sp) until Sam's takes. Pre-flight now refuses ONLY for the Hook Text (Sam's). Rule 11 warning left: the rough sheet is a contact sheet (Sam: never send one).
- **Sam, 08 Dec 08:24 (to the robber chat, 'Robber movement sequences testing', branch claude/beautiful-albattani-36zice), word for word:** "The robber stealing sequence and walk-out sequence have both come back riddled with error. It's time to test our new movement tool. Please look carefully at the robber's clips and report back on what the problems are." That chat is on it (running when chat 13 ended).
- **Next (Checks and animatic, Sonnet):** FIRST merge claude/beautiful-albattani-36zice (`source/branches.py scan`) and read its lines here; if its robber fixes are not done, ask Sam one Y/N (animatic 1 now with the robber as he saw it, or wait for the fixes; pick: wait) and stop. Then: silent animatic 1 on stand-in timing, subtitles, sign-off. Hook Text: Sam's (asked chat 13); if he has not given it, the first animatic needs his typed Override for the Hook Text refusal only (never suggest one). Pre-flight in full, render, finish.py, look at it at phone size, send in the chat; offer the movement monitor and the every-frame watch in one line. Sam's views on the grab, walk-out and glance clips still to come. Tool fault seen chat 13: handover.py start printed STOP (model) for an Opus build chat while its own MODEL line said Opus builds first (the guard reads 'Sonnet' in the Next line); not fixed.
- **Chat 13 (8 Dec), Sam: robber clips "riddled with error"; the movement monitor missed all 5 of his notes (doubled drink, drink a different shape, drink not leaving the shelf, hand through the fridge's post and no look at it, walk-out through the fridge and the door). Why: monitor read flat pictures; clipcheck's solids never fed to this film (22 Nov 'cover by default' fed only the flat half). Sam: "Build and implement" the solid room, for every film. BUILT source/world.py (the solid room): records every places panel (Piece.poly3; drawn/filled = opaque, _tint = glass), the plan room's walls, each person's solids from the views tap (new `j` in views_d's tap; depth from where the soles meet the floor), every product (_card: shelf slot or in a hand); checks THROUGH, SEEN, ITEMS, LOOK, each RAN / DID NOT RUN. Test on today's clips (source/data/world/coplifting/): caught 4 of 5 (drinks 5 cm into the canopy = the shape change; two drinks per hand; drink still on shelf; hand and forearm through the fridge's post/shelves 44.98-46.07, 49.23; walk-out body 11 cm into the fridge's post 59.72, legs into its base 58.63, arm through the door frame 61.55-61.72, seen through the fridge and front 63.2-63.5). MISSED: LOOK (ran on only 6 frames: reach test too strict; and the head drawing's own turn needs checking). Also BLIND: officers (no pose passed: j None for a still person: use V.standing). NEXT (fresh chat): fix LOOK + officers; join world.py to clipstamp (no clip sent with a fault), monitor and pre-flight; add 'ran / did not run' to every clip's Checks line; Sam's answer (8 Dec): "1." = delete the movement monitor, keep only its 'is each take/put big enough to see at phone size' test, moved into world.py (any film, any object picked up, put down, appearing or vanishing; its beats from world's item record, not a hand list); then plan the walk-out route round the fridge's solids, and fix the drawings (one product per hand, drinks shelf below the canopy, reach clear of the post, head turns to the target). Kit tests not run (Sam: end of film).
- **The movement monitor (Sam's Y and Y, 7 Dec, chat modest-faraday; runs by itself after every clip and animatic):** for the robber chat: `python3 source/monitor.py coplifting 44.4 48.6` (about 2 min) gives the takes that do not show at phone size (today 3 of 5: 45.08 sandwich, 45.93 baguette, 48.48 baguette: each slot mostly behind his body) with before/after/glow/colour crops; on the version Sam saw it also caught the head lean (23 degrees, now 3-4). Beats: source/coplifting_monitor.py (reads the grab plan; change nothing there). Fix until the report says nothing, then send. Also (chat modest-faraday, 7 Dec): the monitor now runs by itself on rehearsal clips too (humancheck.Writer.finish), and knows the employee's work (cups at 1.4/2.5 s into each coffee, tray out 0.95 s into fetch, down 0.45 s into set): her tray put down at 16.26 s lands almost wholly behind her own body (a sliver under her elbow): looked at full size, real.
- **Sam, chat 8 (07 Dec), on the full kit check:** "Look at kit tests at end of film unless it effects current film": so no `kittests.py --stale` now; run it when Coplifting is finished, or sooner only if a red test touches this film.
- **Open rule requests:** none (the prop sheet request is now rule 100).
- **Branches named:** claude/wizardly-fermi-27yl91 and claude/epic-mayer-s9x95g (old plainwords logs only); freeze/huangderful, freeze/dwpd, freeze/patriots5, freeze/patriots5+patriots5-story, freeze/disgraced (finished films kept frozen): not merged, on purpose.
- **Cost:** chat 4 about 1.9% of a week; chat 5 not recorded; chat 6 about 2.2% (the cost watch's figure; the automatic ledger line said 2.02% mid-chat; the session record gives no dollar figure, so no appcost line). The prop sheet tool is process work, the rest film work. Chat 7 not recorded; chat 8 about 2.7% (the cost watch).

## The brief as a checklist (CLAUDE.md, 18 Oct): every detail of Sam's brief and notes, ticked before the first animatic
| # | from the brief or a note (copied word for word) | done? |
|---|------|------|
| 1 | Title: Coplifting | Y (chat 13): the film's TITLE, COPLIFTING |
| 2 | Real event: an epidemic of unchecked shoplifting on British high streets that the police struggle to control | Y: the story (police can't stop a daily shoplifter); no caption claims a statistic |
| 3 | Joke: police attend reports of shoplifting at a Greggs and show a total inability to help | Y: the script word for word; officers answer the report while the robber fills his bag behind them |
| 4 | Joke style: deadpan | Y: every face from the 'slight' moods (bored, sincere, curious); no mugging |
| 5 | Greggs Assistant Manager: white, 45, straw-coloured straight hair, willowy, professional, exasperated but totally used to being robbed | Y: the cast picture Sam passed (chat 3, "These are good"); her navy polo, badge; still at the counter, her right palm on it (chat 13) |
| 6 | Greggs employee: 19, black, female, stressed in the background making coffees, taking trays out the holding oven, attending to her tasks | Y: her round behind the manager: coffee x4, the oven checks, tray out and set down (chat 8; Sam: "All good", head turn fixed chat 9) |
| 7 | Officer 1: male, thirties, white, a bit rotund and thick set. Evasive | Y: the passed cast picture (chat 3) |
| 8 | Officer 2: male, thirties, Middle Eastern, bearded. Also evasive | Y: the passed cast picture (chat 3) |
| 9 | Robber: male, fifties, pale skin, creased lines on his face (years on the street, alcohol), black hoodie, large bag for life, constantly scowling and mean looking | Y: the passed cast picture (stubble added chat 3); faded black hoodie (chat 10), bag for life |
| 10 | Shot style: straight on from different sides of the Greggs counter | Y: two locked cameras straight on, one each side of the counter (Sam locked 07 Dec) |
| 11 | Side A faces the manager and the background employee | Y: camera A: the manager, the employee behind her |
| 12 | Side B faces the seating area, the cops, and the product fridge | Y: camera B: the officers, the seating, the fridge (on the right wall, Sam 7 Dec) |
| 13 | 180 automatically every time the relevant side speaks | Y: a cut every time the other side speaks (19 shots, built from the script) |
| 14 | From 'Oh look, he's back': as we jump back to the cops, the robber grabs sandwiches, drink bottles, baguettes, salad boxes out of the product fridge and dumps them into a bag for life | Y: from "he's back" (shot 15 on) he takes sandwiches, bottles, baguettes and salad boxes into the bag (20 takes; grab clip sent) |
| 15 | The police pay no notice | Y: the officers' eyes stay on the manager all through (focus keys); no look round |
| 16 | The robber finally stops and walks away during the final lines | Y: he lowers the bag after "That's crazy" and walks out of the door during the last lines (walk-out clip sent) |
| 17 | Cop 1: Hey, we heard there was, uh, a robbery. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 18 | M: Four hours ago. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 19 | Cop 2: That’s nuts. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 20 | Cop 1: Tell us about it. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 21 | M: It’s the usual guy. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 22 | Cop 1: What guy? | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 23 | Cop 2: Yeah, what guy? | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 24 | M: The one who does this every day. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 25 | Cop 1: *quietly astounded* Every day? | Y: word for word; 'quietly astounded': a small startle on "day", then curious (moves r25) |
| 26 | Cop 2: wow, that must…suck! | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 27 | M: Yeah. It does. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 28 | Cop 1: Huge bummer. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 29 | Cop 2: So what’s he look like. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 30 | M: Same as last time I called you. Which was yesterday. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 31 | Cop 1: Yesterday… | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 32 | Cop 2: No…I would recall that… | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 33 | M: and the day before. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 34 | Cop 1: No way. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 35 | M: Every day for months. *eyes drifting* Oh look, he’s back. | Y: word for word; 'eyes drifting': her eyes slide off to the robber on "Oh" (moves r35) |
| 36 | Cop 2: You got any CCTV of this guy. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 37 | M: So much. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 38 | Cop 1: Damn, you should show that to someone. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 39 | Cop 2: Could help. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 40 | Cop 1: Help someone find him. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 41 | Cop 2: Someone should definitely stop this guy. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 42 | M: He’s right there. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 43 | Cop 1: Like, right behind us? | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 44 | Cop 2: That’s crazy. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 45 | Cop 1: So crazy. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 46 | Cop 2: God, it is a scourge, you know. An absolute scourge. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 47 | Cop 1: I hate that this is happening to you and I just want you to know that we think it…super sucks. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 48 | Cop 2: Big sucks. | Y: in the film word for word (checked chat 13); stand-in timing until Sam records |
| 49 | Planning: the riskiest moves as 2-3 s clips, a "Rehearsal clips sent:" line (rule 8) | Y: rehearsal clips sent: the employee's work, grab, glance, walk-out (chats 8-12) |

## Kit found at the start (the full rows: notes/archive/coplifting-notes.md; the methods below carry what to use)

## Methods for this film (read before planning)
(methods.py at the film's start: the proven way for each kind of thing this film has; plan every person, place and move with these; a NO PROVEN WAY line is practised first or said to Sam plainly)
- Hair, short (swept, back, side parting): any real or invented person (brief: "hair"): one solid 3D haircut round the head, every view (front too) cut from it; name the signature traits from the photos first; show Sam three versions pushed by different amounts. Tool: hair3d.py (CUTS, draw); hairfit.cut_points, hairfit.bare_patches; the guard hair3d.flat_hair. Not: flat hair pieces per view nudged by eye (Jensen Huang v1: "clearly the wrong tool"; Open Wounds 2, 3, 4). Proof: rule 97; kittest tipped_hair_kept.
- Sitting (chair, bench, bed, car), standing up, sitting down (brief: "seat"): the sitting kit's measured seats and moves; R7's lower body (lap, knee, bum); every straight edge he sits on named in LEVEL_PIECES so it reads level both sides. Tool: sitting.py (Seat, Desk, pose, stand_up, sit_down); moves.seated; levelcheck.py. Not: hand-built legs per shot (DWP'd 3, twice); the bed's edge stepping down beside him (The Patriot 5, 23). Proof: kittest straight_edges_read_level.
- Anyone seen from behind (or three-quarter behind) (brief: "back to"): the turned head's back view (the neck flares into the shoulders, views.BACK_NECK); the hair's back cut from the same solid haircut; only poses that read from behind (rule 64). Tool: turnhead.py (back view); views.back_neck; hair3d / bob3d; moves.READS_FROM_BEHIND. Not: a long thin stalk of neck (The Patriot 5 shot 6, close behind Danny); a pose that reads only from the front. Proof: kittest back_neck_flares.
- One person touching another, or a hand on a thing (brief: "grab"): the touching tool on the other person's own drawing (or the thing's), never pasted by a film's own code; a touch it can't do yet is said to Sam plainly. Tool: touching.py (Placed, spot, reach, check); figure.HAND grip. Not: a hand floating on Barlow's chest (Huang-derful 27). Proof: rule 98; kittests touching_lands_on_things, touching_lands_or_refuses.

## Shots (from Sam's shot style: a cut every time the other side of the counter speaks; 19 shots)
Camera A (shop floor side, straight on at the counter): the manager behind the counter, the employee working behind her (coffee machine, holding oven), the back wall and menu boards.
Camera B (behind the counter, straight on out): the two cops side by side at the counter, the seating area behind them, the street window and door, the product fridge.
| shot | side | brief lines | robber |
|---|---|---|---|
| 1 | B | 17 | - |
| 2 | A | 18 | - |
| 3 | B | 19-20 | - |
| 4 | A | 21 | - |
| 5 | B | 22-23 | - |
| 6 | A | 24 | - |
| 7 | B | 25-26 | - |
| 8 | A | 27 | - |
| 9 | B | 28-29 | - |
| 10 | A | 30 | - |
| 11 | B | 31-32 | - |
| 12 | A | 33 | - |
| 13 | B | 34 | - |
| 14 | A | 35 (eyes drift past the cops: "Oh look, he's back") | - |
| 15 | B | 36 | grabbing at the fridge, filling the bag |
| 16 | A | 37 | - |
| 17 | B | 38-41 | still grabbing |
| 18 | A | 42 ("He's right there") | - |
| 19 | B | 43-48 | stops after "That's crazy", walks out the door during the last lines |

## Plan extras (rules 24-26, 54, 55)
Unmeasured: none; every row is priced from the nearest past film (Disgraced 20.7%, DWP'd 24.7%, both five-ish invented or real people in one place).

| thing, build or risky move | KNOWN (where) or NEW | why | stage | estimate (% of a week) | measured from | spent |
|---|---|---|---|---|---|---|
| Manager, employee, two cops, robber (invented faces) | KNOWN: people kit (people.py), woman's build, boxed beard | no likeness work | cast | 1.5 | Disgraced cast | |
| Police uniform | KNOWN-ish: Met officers in source/power_crime_cast.py, moved into the people kit | hi-vis over black | cast | 0.5 | Disgraced cast | chat 3 (cast, all rows): 2.0 |
| Black hoodie with hood up | NEW | hood is a new garment, front and side | cast | 1 | Disgraced cast | |
| Greggs uniform, bag for life | NEW | flat parts on the people kit; bag fills up | cast | 1 | Disgraced cast | |
| The Greggs shop: two flat paintings (counter side, seating side) with fridge, coffee machine, holding oven | NEW | one plan in metres, one painting per camera | sets | 4 | DWP'd sets | |
| Shot board | KNOWN: rough.py board | | board | 1 | DWP'd board | |
| Robber grabbing from the fridge into the bag, on a loop; walking out | NEW move (touching tool, hand on a thing); walk KNOWN | rehearsal clip first (rule 8) | moves | 2.5 | DWP'd moves | |
| Employee's work loop (coffee, trays from the oven) | NEW move (touching tool) | rehearsal clip first | moves | 1.5 | DWP'd moves | |
| Talking, the 180 cuts, eyelines | KNOWN: acting kit | | moves | 1 | DWP'd moves | |
| First animatic | | | animatic1 | 1.5 | DWP'd | |
| Notes rounds (two) | | | round | 3.5 | Disgraced | |
| Final | | | final | 1 | Disgraced | |

Total about 20% of a week: over the 15% aim (the shop, the robber's grabbing and the employee's work are all new). Told to Sam.

## Staging picks (made for Sam, said in the plan message)
- Camera A is a clean single on the manager (no cops' shoulders in frame); camera B holds both cops.
- The fridge stands against the side wall behind the cops, so the robber is side-on and his scowl shows.
- The cops never turn round, even on "right behind us?" (deadpan).
- The seating area is empty: no other customers.
- No sound effects or music (voices only), unless Sam asks.

## The acting list (rule 74; written from the agreed beat sheet, 07 Dec; every feeling and gesture from the passed set)
Camera A: a single on the manager (her flat face is the joke). Camera B: both officers side by side (their faces and
the robber behind them together are the joke). Slight faces only where the face is over about 100 dots tall on the
phone (checked on the shot board; otherwise "clear", acting-set rule).

| line | who | shot and why | face | body | lands on |
|---|---|---|---|---|---|
| 17 "Hey, we heard there was, uh, a robbery." | Officer 1 | B (shot 1): setup, both officers | curious slight; eyes on her | hands on his belt, still; a small head tilt | "uh" (tilt) |
| 17 (listening) | Officer 2 | B (shot 1) | bored slight; eyes on her | still | - |
| 18 "Four hours ago." | Manager | A (shot 2): the flatness is the joke | bored slight (lids a third down, flat brows); eyes on them | still, hands on the counter | none: no move at all |
| 18 (behind her) | Employee | A (shot 2), background | irritated slight (lips pressed: stressed) | the work loop: coffee machine, trays from the oven; never looks up | - |
| 19 "That's nuts." | Officer 2 | B (shot 3) | sincere slight | a small head shake | "nuts" |
| 20 "Tell us about it." | Officer 1 | B (shot 3) | sincere slight, eyes on Officer 2 then her | a slow nod, agreeing | "about" |
| 21 "It's the usual guy." | Manager | A (shot 4) | bored slight | still; one slow blink | "usual" (blink) |
| 22 "What guy?" | Officer 1 | B (shot 5) | curious slight | head tilt | "guy" |
| 23 "Yeah, what guy?" | Officer 2 | B (shot 5) | curious slight | the same head tilt, a beat after Officer 1's | "what" |
| 24 "The one who does this every day." | Manager | A (shot 6) | bored slight, eyes steady on them | still | "every day" (slow blink) |
| 25 "Every day?" | Officer 1 | B (shot 7) | startled slight (brows up, a blink, small widening of the eyes), settles | head pulls back a touch | "day" |
| 26 "Wow, that must... suck!" | Officer 2 | B (shot 7) | curious slight while searching, then proud slight | a nod, pleased | "suck" |
| 27 "Yeah. It does." | Manager | A (shot 8) | bored slight | no movement at all | - |
| 28 "Huge bummer." | Officer 1 | B (shot 9) | sincere slight | a small head shake | "bummer" |
| 29 "So what's he look like." | Officer 2 | B (shot 9) | bored slight (lazy), no notebook | thumbs in his vest | - |
| 30 "Same as last time I called you. Which was yesterday." | Manager | A (shot 10) | bored slight; exasperated slight (eyes close for a beat) | still | "yesterday" (eyes close) |
| 31 "Yesterday..." | Officer 1 | B (shot 11) | sheepish slight: eyes slide away from her | a small shift of weight | "Yesterday" |
| 32 "No... I would recall that..." | Officer 2 | B (shot 11) | sheepish slight, eyes away | a small head shake | "recall" |
| 33 "And the day before." | Manager | A (shot 12) | bored slight | still | - |
| 34 "No way." | Officer 1 | B (shot 13) | startled slight (the same as line 25) | head pulls back a touch | "way" |
| 35 "Every day for months. Oh look, he's back." | Manager | A (shot 14) | bored slight; eyes drift past the officers' shoulders to the door and fridge | head stays still: only the eyes move | "Oh" (eyes go) |
| 36 "You got any CCTV of this guy." | Officer 2 | B (shot 15): the robber in plain sight behind them | proud slight | lean in | "CCTV" |
| 36 (behind them) | Robber | B (shot 15) | irritated clear (narrowed lids, brows down: the scowl), never looks at the police | grabbing from the fridge into the bag, unhurried | - |
| 37 "So much." | Manager | A (shot 16) | defeated slight | a sigh first (the breath out), then the line | "So" |
| 38 "Damn, you should show that to someone." | Officer 1 | B (shot 17), robber still grabbing | sincere slight | palms up | "someone" |
| 39 "Could help." | Officer 2 | B (shot 17) | sincere slight | a nod | "help" |
| 40 "Help someone find him." | Officer 1 | B (shot 17) | sincere slight | a nod | "find" |
| 41 "Someone should definitely stop this guy." | Officer 2 | B (shot 17) | sincere clear | a firm nod | "definitely" |
| 42 "He's right there." | Manager | A (shot 18) | bored slight; eyes on the robber, not on them | a small nod towards him | "there" |
| 43 "Like, right behind us?" | Officer 1 | B (shot 19) | curious slight; eyes stay on her | no head turn (deadpan, staging pick) | "behind" |
| 44 "That's crazy." | Officer 2 | B (shot 19) | curious slight | a small head shake | "crazy" |
| 44-48 (behind them) | Robber | B (shot 19) | irritated clear | stops grabbing after "That's crazy", lifts the full bag, walks out of the door behind them | "That's crazy" (stops) |
| 45 "So crazy." | Officer 1 | B (shot 19) | sincere slight | a nod | "crazy" |
| 46 "God, it is a scourge, you know. An absolute scourge." | Officer 2 | B (shot 19) | sincere clear | a slow head shake | "scourge" (both) |
| 47 "I hate that this is happening to you, and I just want you to know that we think it... super sucks." | Officer 1 | B (shot 19) | sincere clear | hand to chest | "know" (hand), "super" |
| 48 "Big sucks." | Officer 2 | B (shot 19) | sincere clear | a nod | "Big" |
| every B shot (listening) | the other officer | B (shots 1, 3, 5, 7, 9, 11, 13, 15, 17, 19) | the speaker's feeling, one strength lower | still, small breathing only | - |

Questions before writing it: none needed; the agreed beat sheet settled every line's tone (resigned manager; kind, useless officers).
Acting notes sent to Sam: 07 Dec


(Sam's answers to the plan, 07 Dec: moved to notes/archive/coplifting-notes.md in chat 5.)

Cost line (recorded every handover; shown to Sam only on a problem): film so far 19.5% of a week (2026-12-07)
