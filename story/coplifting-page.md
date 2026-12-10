# coplifting: the page a notes round reads (python3 source/page.py coplifting; regenerate after any edit)

Read this, then only the lines a note points to (`page.py FILM find "note words"`).


## coplifting.py (1032 lines)
- 26: HERE (data)
- 33: FILM (data)
- 34: NAME (data)
- 35: HAS (data)
- 36: TITLE (data)
- 42: STAND (data)
- 55: IN_VIEW (data)
- 59: BENCHMARK (data)
- 72: _S (data)
- 75: `_setup` 
- 90: `cam_xd` A plan point as the view's camera sees it: (across, depth from the lens), as places.Piece.cam_xd.
- 99: `turn_in` A plan facing as views.person's turn in this view (0 = facing the lens).
- 106: `frame` 
- 189: COUNTER_HANDS (data)
- 192: `manager_hands` (joints, (placed, [(side, picture point)])): her hands laid flat on the counter top.
- 205: `_hands_over` An actor (distance, draw, box) laying her hands and the forearm below the counter's back edge over the case
- 250: FRONT_CASE_D (data)
- 251: `face_box` The picture box (x0, y0, x1, y1) of who's head at t in the shot's camera, or None when they are not in it
- 270: KEEP_CLEAR (data)
- 272: WORK_TOUCH (data)
- 273: GRAB_TOUCH (data)
- 276: `robber_pose` The robber at t (coplifting_grab, its MAP): (sp with his scowl, joints, touch) where touch is (placed, the
- 373: YANK_POLE (data)
- 377: `_mix` 
- 381: STEP_LIFT (data)
- 384: `_rest_feet` The room points of his two soles as the ordinary drawing puts them, standing at depth dd (so a sidestep starts
- 421: `robber_step` Chat 15: his sidestep along the fridge between grab spots (coplifting_grab.spot), drawn with stepup: each sole
- 457: STEP_ANKLES (data)
- 460: LOOK_LEAD (data)
- 461: HEAD_TURN (data)
- 462: NOD_RANGE (data)
- 465: `_look_at_product` Chat 14 (Sam, 8 Dec: he "does not change where he is looking to adapt to that item's position"): from just
- 518: OUTSIDE (data)
- 519: STREET_END (data)
- 520: _WALK (data)
- 523: `walk_route` 
- 530: `door_x` Where his route crosses the shop front's plane (x).
- 538: WALK_V (data)
- 539: LOWER (data)
- 540: TURN (data)
- 541: FRONT_D (data)
- 543: DOOR_MAX (data)
- 546: PALM_LEAD (data)
- 550: `_ang` 
- 555: `robber_walk` Where the robber is as he leaves: dict(x, d, facing, walk = s into the gait, lower = 0..1 the bag coming down)
- 590: STREET_START (data)
- 591: _IN (data)
- 594: `arrive_route` 
- 601: `_route_len` Metres along pts; with upto_d, only till the walk first crosses that depth.
- 612: FRONT_END (data)
- 618: `_arrive_times` (t0 he sets off, t1 his last step lands, phase, v): v the walking speed that puts him at the front's end at
- 630: `robber_arrive` Where the robber is as he comes in: dict(x, d, facing, walk, lower=1.0, arriving=True); walk None before he se
- 655: `_door_in` 0..1 the door swung IN as he comes through (as door_open's push out, mirrored).
- 681: `door_open` The shop door (its 'open': 0 shut, -1 swung out flat): pushed by his right palm, the leaf kept at his palm as 
- 706: `_ease_c` 
- 711: `_push` 0..1: his right hand up on the door from 0.7 m before it till his body is through.
- 719: `robber_leaving` His pose from "That's crazy" on: the bag lowered to his side, then the walk (moves.gait), the bag arm hanging
- 764: _SCRIPT (data)
- 779: ROWS (data)
- 785: DUR (data)
- 788: SHOT_VIEW (data)
- 789: SHOTS (data)
- 801: _L (data)
- 802: T (data)
- 812: SHOT_CAST (data)
- 819: SHOT_MARKS (data)
- 820: DOOR (data)
- 825: `employee_at` (x, depth, facing) of the employee at t (coplifting_work.at: walking side-on between her places).
- 831: `shot_of` 
- 835: `stand_at` Where everyone stands at t (the board's positions; the moves stage replaces the robber's slide with his walk):
- 855: `picture` The frame at t without captions: the shot's view with whoever is in it, acting (story/coplifting-moves.txt).
- 868: LOOKS_AT (data)
- 869: LOOK_AWAY (data)
- 881: WHO (data)
- 882: ACT_ID (data)
- 883: ACT_SPAN (data)
- 893: `act_of` 
- 897: `word_at` When line n (1-32) reaches `words` (the k-th time) on the stand-in timing: the words spread over the line by
- 912: TRACK (data)
- 918: HEAD_LIFE (data)
- 921: `head_life` 
- 935: _CODE (data)
- 936: BLINKS (data)
- 940: `face_sp` The moves kit's seam: who's build, lips on their own lines, blinks; the face's feeling is laid over it by the
- 953: `screen_s` views.person's scale for who in the row's shot (the moves kit sizes head moves from it).
- 961: DRAWN (data)
- 962: _MOVES (data)
- 965: `_acting_side` Coplifting's side of the kit: stand-in timing; everyone standing where stand_at puts them (the film places
- 982: `state` (sp, joints, head yaw) for who at t from the moves file, or None when the row has no block for them (the
- 996: `stills` 
- 1008: PIECE_FIX (data)
- 1011: `caption_at` The subtitle at t (rule 62): the script's words on the stand-in times, until Sam's takes arrive.

## coplifting_cast.py (95 lines)
- 19: HERE (data)
- 28: ORDER (data)
- 29: LABEL (data)
- 31: PAPER (data)
- 34: FACE (data)
- 37: `cast` 
- 45: `pose` 
- 54: `draw` 
- 59: `lineup` 

## coplifting_grab.py (583 lines)
- 22: HERE (data)
- 29: GRABS (data)
- 36: WANT (data)
- 39: LEAN (data)
- 42: RISE (data)
- 44: LOAF_LIFT (data)
- 45: LOAF_OUT (data)
- 46: LOAF_TOP (data)
- 47: APPROACH (data)
- 48: LIFT_SHARE (data)
- 49: LIFT_FWD (data)
- 50: SPLIT (data)
- 51: GRIP_HIGH (data)
- 52: POLE (data)
- 57: DIP (data)
- 58: BACK_LUNGE (data)
- 59: MAX_BEND (data)
- 60: LUNGE (data)
- 65: CYCLE (data)
- 68: BAG_HAND (data)
- 69: ABOVE (data)
- 70: INTO (data)
- 71: BAG_SIDE (data)
- 72: JOLT (data)
- 75: `level_pole` Chat 15 (the solid room: his forearm went 2-4 cm into the shelf the product stood on, whichever preset elbow
- 111: `_ease` 
- 116: `_snap` Fast out, hard stop (a grab, not a reach for a cup).
- 122: `kind_of` 
- 134: HOME_D (data)
- 135: X_AT (data)
- 136: STEP (data)
- 137: STEP_MAX (data)
- 140: `_d` 
- 144: `plan_time` [('step', start, d_from, d_to) or ('grab', start, i)] between t0 and t1: grabs one after another, a sidestep
- 164: `times` The start of each grab between t0 (he starts) and t1 (he stops).
- 169: `spot` Where he stands at t: (d, None) on a spot, or (d, (d_from, d_to, u)) part way through a sidestep (u 0-1).
- 187: `taken` What one grab takes off the shelf: ONE product (chat 14, Sam 8 Dec: "The drink he picks up is two drinks
- 195: `at` What is happening at t: dict(gone=[...], held=grab or None, pushed (held under his flat hand), i=the grab unde
- 225: `chiller_gone` 
- 229: `hand` The reaching hand: ('item', amount from INTO to the product, shape) or ('at', point, shape).
- 248: `bag_hand` His left fist: up in front (the bag open) standing; down at his side as he bends for the low shelf; a dip as
- 258: `class _Flat` Draws a basket loaf in a person's own units: the shop kit's _baguette, lying across his hand.
- 277: `card_prop` The product he carries, drawn exactly as it stood on the shelf (the chiller's own picture of it, the same
- 305: `plan_grabs` Build GRABS from WANT, keeping only products he can reach (the touching tool, at the moment his hand closes)
- 369: `judge` Chat 15: can he take product g standing at depth d, by every check plan_grabs uses (the touching tool's reach,
- 413: `_judge_job` 
- 418: `sweep` judge() for every product within `reach` m (along the fridge) of each spot, `procs` at a time.
- 430: `plan_spots` Chat 15: GRABS from sweep()'s verdicts {(g, d): (verdict, share)}. `order`: the spots he works, in turn (the
- 464: `_all_items` Every product in the fridge: each slot (one deep) and each basket loaf, nearest his reach first.
- 476: `_solid_faults` Why grab g (starting at ts) is refused by the solid room, or '': through the frames of the reach, the grip
- 500: OFF (data)
- 501: EMPTY_AT_LEAST (data)
- 504: OFF_REACH (data)
- 507: `plan_offscreen` cuts: [(start, end)] of camera-A shots while he grabs. Spreads enough products over them that at least
- 536: SHARE (data)
- 539: `rehearse` Rule 8's rehearsal clip: five grabs in shot 17 (round 2, Sam 7 Dec: pacey, shoved in), the

## coplifting_work.py (605 lines)
- 28: HERE (data)
- 31: PACE (data)
- 32: STAND_AT (data)
- 37: ROUND (data)
- 48: LONG (data)
- 49: TIDY (data)
- 50: CUP_SPOTS (data)
- 51: STACK (data)
- 53: WORK_TRAY (data)
- 54: CARRY (data)
- 56: JIGGLE (data)
- 60: `_ease` 
- 65: GLANCE (data)
- 66: GLANCE_DEG (data)
- 69: `_span` 
- 73: `_dist` 
- 77: _TL (data)
- 80: `timeline` ROUND as timed pieces (t0, t1, kind, what): 'stay' at a place, 'walk' (what: (from, to, carrying)), 'do' a tas
- 116: `_done` How many of `task` have reached time at_u into them by t.
- 125: `at` Everything about the employee's work at t: x, d, facing; seg (t0, t1, kind, what) and u (s into it); the
- 169: `_nudges` How far her straightening has gone by t: nudge g (one roll, g % 9) is pushed straight from 0.25 to 0.45 s
- 185: `_rolls` The worktop tray's rolls at t: each starts askew (JIGGLE) and lies straight once she has pushed it.
- 197: `pieces` Set the shop pieces' settings for t (every view: the same oven, machine and stack).
- 212: `_oven_trays` The trays the oven draws itself: all those in it, less one while a check has the top one out on its runner.
- 220: `_machine_cup` 1 when a cup stands under the spout: lifted out at 1.4 s into a coffee, a fresh one put there at 2.5 s.
- 229: `class _Ctx` The employee as placed in a view this frame: plan points to picture points and to her body's frame.
- 245: `_pc` 
- 252: `_rest` A hand hanging relaxed, a little in front of the hip (torso frame).
- 257: `_tray_pts` Hand spots on a tray (its middle at plan (cx, cd), floor z, turned facing): 'corners' (the near edge, a
- 268: `_oven_tray` The top tray drawn out of the oven by `slide` m: (x, z, d, facing) of its middle and floor.
- 278: `_carried` A carried tray's (x, z, d, facing): in front of her, at CARRY.
- 284: `plan_hands` What each hand does at this moment: {side: (a, b, w, contact)}: a and b are 'rest' or plan points (x, z, d),
- 440: `_door_lean` Her lean while her hand is on the oven door's handle, `shut` 0 (flat) to 1 (closed): upright while the
- 447: `_holding` Standing still with the tray in her hands: after a fetch, before she sets off.
- 454: `pose` (sp, joints, touches, draw_first) for the employee at t: her body (standing, or the brisk gait walking), her
- 504: `_pen` 
- 511: `_tray_draw` 
- 528: `_cup_draw` 
- 539: `things` The loose things standing in the room at t, as painter actors (depth from the lens, draw(img), plan box):
- 567: `rehearse` Rule 8's rehearsal clip: her coffee (shot 2) and the tray out of the oven, carried and set down (shot 6), the

## coplifting-people.txt (5 people; a note on a person changes their lines)
- 6: manager (The Greggs assistant manager (Sam's brief: white, , straw-coloured straight hair, willowy, professional,): body: , shoulders , head x , neck , hem , build woman, arms , legs , woman; skin: hair: pony, , cut pony_low_ ; face: jaw_wide --, chin_long +, face_wide -, eye_size , eye_open , lip_low +, mouth_wide -; eyes: lips: brows: , width , thick ; lashes; rest smile: ; outfit: jumper , shirt , no tie, trousers , shoes ; extras: polo, badge
- 18: employee (The Greggs employee (Sam's brief: , black, female, stressed in the background making coffees, taking): body: , shoulders , head x , neck , hem , build woman, arms , legs , woman; skin: hair: bun, , cut braid_bun_ ; face: jaw_wide -, chin_long -, eye_size , eye_open , lip_low ++, lip_top +, nose_wide +; eyes: lips: brows: , width , thick ; lashes; soft; rest smile: ; outfit: jumper , shirt , no tie, trousers , shoes ; extras: polo
- 30: officer (Officer (Sam's brief: male, thirties, white, a bit rotund and thick set; evasive). A response officer:): body: , shoulders , head x , neck , hem , build stout, arms , legs , man; skin: hair: crop, ; beard: stubble , colour ; face: jaw_wide ++, face_wide ++, chin_long -, eye_size , nose_wide +, lip_low +; eyes: lips: brows: , width , thick ; rest smile: ; outfit: jumper , shirt , no tie, trousers , shoes ; extras: police
- 42: officer (Officer (Sam's brief: male, thirties, Middle Eastern, bearded; also evasive). The same uniform.): body: , shoulders , head x , neck , hem , build man, arms , legs , man; skin: hair: short, ; beard: boxed ; face: chin_long +, nose_long ++, jaw_wide +, eye_size ; eyes: lips: brows: , width , thick ; rest smile: ; outfit: jumper , shirt , no tie, trousers , shoes ; extras: police
- 52: robber (The robber (Sam's brief: male, fifties, pale skin, creased lines on his face (years on the street,): body: , shoulders , head x , neck , hem , build man, arms , legs , man; skin: hair: crop, ; beard: stubble , colour ; creased: ; face: jaw_wide -, chin_long +, face_wide -, eye_size , nose_long +, lip_low -; eyes: lips: brows: , width , thick ; rest smile: ; outfit: jumper , shirt , no tie, trousers , shoes ; extras: hoodie

## coplifting-places.txt (45 pieces; a note on a place changes its line: open that line)
### plan
- 24: plan room (the shop)
- 25: the floor tiles
- 26: the ceiling tiles
- 27: the shop front
- 28: logo (the Greggs sign over the window, inside)
- 29: the wood slats on the seating wall
- 30: chiller (the product fridge)
- 31: table by the window
- 32: its chair, window side
- 33: its chair, room side
- 34: table by the wall
- 35: its chair, front side
- 36: its chair, back side
- 37: the middle table
- 38: its chair, front side
- 39: its chair, back side
- 40: display counter (the left display case)
- 41: display counter (the low middle case)
- 42: display counter (the right display case)
- 43: the till
- 44: the back counter
- 45: the holding oven
- 46: coffee machine one
- 47: coffee machine two
- 48: slats (the wood back wall over the back counter)
- 49: solid (a stack of paper cups)
- 50: solid (a second stack of cups)
- 51: solid (the milk jug)
- 52: solid (the cups to hand by the milk jug)
- 53: the coffee shelf and slogan
- 54: logo (the Greggs sign on the back wall)
- 55: menu screen one
- 56: menu screen two
- 57: menu screen three
- 58: ceiling dome (CCTV over the oven)
- 59: ceiling dome (CCTV over the coffee)
- 60: ceiling dome (downlight over the back counter)
- 61: ceiling dome (downlight, back left)
- 62: ceiling dome (CCTV over the till)
- 63: ceiling dome (CCTV over the fridge)
- 64: ceiling dome (CCTV by the door)
- 65: ceiling dome (downlight over the tables)
- 66: ceiling dome (downlight, middle)
- 67: ceiling dome (downlight, front)
- 68: ceiling dome (downlight over the queue)

## coplifting-moves.txt (197 lines; a note on a move changes its line: open that line)
### r17 (officer1)
- 11: row: 17 "Hey, we heard there was, uh, shoplifting." | curious slight
### r officer
- 12: face: curious slight
- 13: body: tilt uh uh
- 14: keys focus: start
- 15: both: rest start
- 16: idle: roll shifts
### r17 (officer2)
- 19: row: every B shot (listening): officer2 | curious slight, eyes on her | still, small
### r officer
- 20: face: curious slight
- 21: keys focus: start
- 22: both: rest start
- 23: idle: roll shifts
### r18 (manager)
- 26: row: 18 "Four hours ago." | bored slight
### r manager
- 27: face: bored slight
- 28: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 29: idle: roll shifts
### r19 (officer2)
- 32: row: 19 "That's…nuts." | sincere slight
### r officer
- 33: face: sincere slight
- 34: keys focus: start
- 35: both: rest start
- 36: idle: roll shifts
### r19 (officer1)
- 39: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 40: face: sincere slight
- 41: keys focus: start
- 42: both: rest start
- 43: idle: roll shifts
### r20 (officer1)
- 46: row: 20 "Tell us about it." | sincere slight
### r officer
- 47: face: sincere slight
- 48: keys focus: start | about | about
- 49: both: rest start
- 50: idle: roll shifts
### r20 (officer2)
- 53: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 54: face: sincere slight
- 55: keys focus: start
- 56: both: rest start
- 57: idle: roll shifts
### r21 (manager)
- 60: row: 21 "It's the usual guy." | bored slight | blink shut from "usual" to "usual" +0.
### r manager
- 61: face: bored slight | blink shut usual usual
- 62: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 63: idle: roll shifts
### r22 (officer1)
- 66: row: 22 "What guy?" | curious slight
### r officer
- 67: face: curious slight
- 68: body: tilt guy guy
- 69: keys focus: start
- 70: both: rest start
- 71: idle: roll shifts
### r22 (officer2)
- 74: row: every B shot (listening): officer2 | curious slight, eyes on her | still, small
### r officer
- 75: face: curious slight
- 76: keys focus: start
- 77: both: rest start
- 78: idle: roll shifts
### r23 (officer2)
- 81: row: 23 "Yeah, what guy?" | curious slight
### r officer
- 82: face: curious slight
- 83: body: tilt what what
- 84: keys focus: start
- 85: both: rest start
- 86: idle: roll shifts
### r23 (officer1)
- 89: row: every B shot (listening): officer1 | curious slight, eyes on her | still, small
### r officer
- 90: face: curious slight
- 91: keys focus: start
- 92: both: rest start
- 93: idle: roll shifts
### r24 (manager)
- 96: row: 24 "The one I call you about every day." | bored slight | blink shut from "every
### r manager
- 97: face: bored slight | blink shut every every
- 98: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 99: idle: roll shifts
### r35 (manager)
- 102: row: 35 "Oh look, he's back." (Sam, 8 Dec: "Every day for months." cut, kept in reser
### r manager
- 103: face: bored slight
- 104: keys focus: start | oh | oh
- 105: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 106: idle: roll shifts
### r36 (officer2)
- 109: row: 36 "You got any, like, CCTV of this guy?" | proud slight
### r officer
- 110: face: proud slight
- 111: gesture: lean in cctv
- 112: keys focus: start
- 113: both: rest start
- 114: idle: roll shifts
### r36 (officer1)
- 117: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 118: face: sincere slight
- 119: keys focus: start
- 120: both: rest start
- 121: idle: roll shifts
### r37 (manager)
- 124: row: 37 "Yeah. Send it to you daily." | bored slight
### r manager
- 125: face: bored slight
- 126: keys lid: daily | daily
- 127: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 128: idle: roll shifts
### r38 (officer1)
- 131: row: 38 "Damn, you should, like, show that to someone." | sincere slight
### r officer
- 132: face: sincere slight
- 133: gesture: palms up someone
- 134: keys focus: start
- 135: both: rest start
- 136: idle: roll shifts
### r38 (officer2)
- 139: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 140: face: sincere slight
- 141: keys focus: start
- 142: both: rest start
- 143: idle: roll shifts
### r39 (officer2)
- 146: row: 39 "Could help." | sincere slight
### r officer
- 147: face: sincere slight
- 148: keys focus: start
- 149: both: rest start
- 150: idle: roll shifts
### r39 (officer1)
- 153: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 154: face: sincere slight
- 155: keys focus: start
- 156: both: rest start
- 157: idle: roll shifts
### r40 (officer1)
- 160: row: 40 "Help someone find him." | sincere slight
### r officer
- 161: face: sincere slight
- 162: keys focus: start
- 163: both: rest start
- 164: idle: roll shifts
### r40 (officer2)
- 167: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 168: face: sincere slight
- 169: keys focus: start
- 170: both: rest start
- 171: idle: roll shifts
### r41 (officer2)
- 174: row: 41 "Someone should definitely stop this guy." | sincere clear
### r officer
- 175: face: sincere clear
- 176: gesture: nod definitely
- 177: keys focus: start
- 178: both: rest start
- 179: idle: roll shifts
### r41 (officer1)
- 182: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 183: face: sincere slight
- 184: keys focus: start
- 185: both: rest start
- 186: idle: roll shifts
### r42 (manager)
- 189: row: 42 "He's literally right there." | bored slight
### r manager
- 190: face: bored slight
- 191: keys focus: start
- 192: gesture: nod there
- 193: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 194: idle: roll shifts
### r43 (officer1)
- 197: row: 43 "Like, right behind us?" | curious slight
### r officer
- 198: face: curious slight
- 199: body: tilt behind behind
- 200: keys focus: start
- 201: both: rest start
- 202: idle: roll shifts
### r43 (officer2)
- 205: row: every B shot (listening): officer2 | curious slight, eyes on her | still, small
### r officer
- 206: face: curious slight
- 207: keys focus: start
- 208: both: rest start
- 209: idle: roll shifts
### r44 (officer2)
- 212: row: 44 "That's crazy." | curious slight
### r officer
- 213: face: curious slight
- 214: keys focus: start
- 215: both: rest start
- 216: idle: roll shifts
### r44 (officer1)
- 219: row: every B shot (listening): officer1 | curious slight, eyes on her | still, small
### r officer
- 220: face: curious slight
- 221: keys focus: start
- 222: both: rest start
- 223: idle: roll shifts
### r45 (officer1)
- 226: row: 45 "So crazy." | sincere slight
### r officer
- 227: face: sincere slight
- 228: keys focus: start
- 229: both: rest start
- 230: idle: roll shifts
### r45 (officer2)
- 233: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 234: face: sincere slight
- 235: keys focus: start
- 236: both: rest start
- 237: idle: roll shifts
### r46 (officer2)
- 240: row: 46 "God, it is a scourge, you know. An absolute scourge." | sincere clear
### r officer
- 241: face: sincere clear
- 242: gesture: head shake scourge
- 243: keys focus: start
- 244: both: rest start
- 245: idle: roll shifts
### r46 (officer1)
- 248: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 249: face: sincere slight
- 250: keys focus: start
- 251: both: rest start
- 252: idle: roll shifts
### r47 (officer1)
- 255: row: 47 "We hate that this is happening to you and we think it…totally sucks." | sin
### r officer
- 256: face: sincere clear
- 257: gesture: hand chest hate
- 258: keys focus: start
- 259: both: rest start
- 260: idle: roll shifts
### r47 (officer2)
- 263: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 264: face: sincere slight
- 265: keys focus: start
- 266: both: rest start
- 267: idle: roll shifts
### r48 (officer2)
- 270: row: 48 "Big sucks." | sincere clear
### r officer
- 271: face: sincere clear
- 272: keys focus: start
- 273: both: rest start
- 274: idle: roll shifts
### r48 (officer1)
- 277: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 278: face: sincere slight
- 279: keys focus: start
- 280: both: rest start
- 281: idle: roll shifts

(The shared code this film uses, 376 files, is mapped in story/coplifting-page-shared.md: show and find search it too; do not read it whole.)
