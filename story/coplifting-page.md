# coplifting: the page a notes round reads (python3 source/page.py coplifting; regenerate after any edit)

Read this, then only the lines a note points to (`page.py FILM find "note words"`).


## coplifting.py (772 lines)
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
- 185: COUNTER_HANDS (data)
- 188: `manager_hands` (joints, (placed, [(side, picture point)])): her hands laid flat on the counter top.
- 201: `_hands_over` An actor (distance, draw, box) laying her hands and the forearm below the counter's back edge over the case
- 246: FRONT_CASE_D (data)
- 247: `face_box` The picture box (x0, y0, x1, y1) of who's head at t in the shot's camera, or None when they are not in it
- 266: KEEP_CLEAR (data)
- 268: WORK_TOUCH (data)
- 269: GRAB_TOUCH (data)
- 272: `robber_pose` The robber at t (coplifting_grab, its MAP): (sp with his scowl, joints, touch) where touch is (placed, the
- 323: LOOK_LEAD (data)
- 324: HEAD_TURN (data)
- 325: NOD_RANGE (data)
- 328: `_look_at_product` Chat 14 (Sam, 8 Dec: he "does not change where he is looking to adapt to that item's position"): from just
- 381: OUTSIDE (data)
- 382: STREET_END (data)
- 383: _WALK (data)
- 386: `walk_route` 
- 393: `door_x` Where his route crosses the shop front's plane (x).
- 401: WALK_V (data)
- 402: LOWER (data)
- 403: TURN (data)
- 404: FRONT_D (data)
- 406: PALM_LEAD (data)
- 410: `_ang` 
- 415: `robber_walk` Where the robber is as he leaves: dict(x, d, facing, walk = s into the gait, lower = 0..1 the bag coming down)
- 443: `door_open` The shop door (its 'open': 0 shut, -1 swung out flat): pushed by his right palm, the leaf kept at his palm as 
- 468: `_ease_c` 
- 473: `_push` 0..1: his right hand up on the door from 0.7 m before it till his body is through.
- 481: `robber_leaving` His pose from "That's crazy" on: the bag lowered to his side, then the walk (moves.gait), the bag arm hanging
- 526: _SCRIPT (data)
- 548: DUR (data)
- 551: SHOT_VIEW (data)
- 552: SHOTS (data)
- 564: T (data)
- 569: SHOT_CAST (data)
- 575: SHOT_MARKS (data)
- 576: DOOR (data)
- 581: `employee_at` (x, depth, facing) of the employee at t (coplifting_work.at: walking side-on between her places).
- 587: `shot_of` 
- 591: `stand_at` Where everyone stands at t (the board's positions; the moves stage replaces the robber's slide with his walk):
- 607: `picture` The frame at t without captions: the shot's view with whoever is in it, acting (story/coplifting-moves.txt).
- 621: WHO (data)
- 622: ROW0 (data)
- 623: ACT_ID (data)
- 624: ACT_SPAN (data)
- 634: `act_of` 
- 638: `word_at` When line n (1-32) reaches `words` (the k-th time) on the stand-in timing: the words spread over the line by
- 653: TRACK (data)
- 659: HEAD_LIFE (data)
- 662: `head_life` 
- 676: _CODE (data)
- 677: BLINKS (data)
- 681: `face_sp` The moves kit's seam: who's build, lips on their own lines, blinks; the face's feeling is laid over it by the
- 694: `screen_s` views.person's scale for who in the row's shot (the moves kit sizes head moves from it).
- 702: DRAWN (data)
- 703: _MOVES (data)
- 706: `_acting_side` Coplifting's side of the kit: stand-in timing; everyone standing where stand_at puts them (the film places
- 722: `state` (sp, joints, head yaw) for who at t from the moves file, or None when the row has no block for them (the
- 736: `stills` 
- 748: PIECE_FIX (data)
- 751: `caption_at` The subtitle at t (rule 62): the script's words on the stand-in times, until Sam's takes arrive.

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

## coplifting_grab.py (376 lines)
- 22: HERE (data)
- 29: GRABS (data)
- 32: WANT (data)
- 35: LEAN (data)
- 38: APPROACH (data)
- 39: SPLIT (data)
- 40: GRIP_HIGH (data)
- 41: POLE (data)
- 46: DIP (data)
- 47: BACK_LUNGE (data)
- 48: MAX_BEND (data)
- 49: LUNGE (data)
- 54: CYCLE (data)
- 57: BAG_HAND (data)
- 58: ABOVE (data)
- 59: INTO (data)
- 60: BAG_SIDE (data)
- 61: JOLT (data)
- 64: `_ease` 
- 69: `_snap` Fast out, hard stop (a grab, not a reach for a cup).
- 75: `kind_of` 
- 83: `times` The start of each grab between t0 (he starts) and t1 (he stops).
- 89: `taken` What one grab takes off the shelf: ONE product (chat 14, Sam 8 Dec: "The drink he picks up is two drinks
- 97: `at` What is happening at t: dict(gone=[...], held=grab or None, pushed (held under his flat hand), i=the grab unde
- 127: `chiller_gone` 
- 131: `hand` The reaching hand: ('item', amount from INTO to the product, shape) or ('at', point, shape).
- 150: `bag_hand` His left fist: up in front (the bag open) standing; down at his side as he bends for the low shelf; a dip as
- 160: `class _Flat` Draws a basket loaf in a person's own units: the shop kit's _baguette, lying across his hand.
- 179: `card_prop` The product he carries, drawn exactly as it stood on the shelf (the chiller's own picture of it, the same
- 207: `plan_grabs` Build GRABS from WANT, keeping only products he can reach (the touching tool, at the moment his hand closes)
- 271: `_all_items` Every product in the fridge: each slot (one deep) and each basket loaf, nearest his reach first.
- 283: `_solid_faults` Why grab g (starting at ts) is refused by the solid room, or '': through the frames of the reach, the grip
- 305: OFF (data)
- 306: EMPTY_AT_LEAST (data)
- 309: `plan_offscreen` cuts: [(start, end)] of camera-A shots while he grabs. Spreads enough products over them that at least
- 329: SHARE (data)
- 332: `rehearse` Rule 8's rehearsal clip: five grabs in shot 17 (round 2, Sam 7 Dec: pacey, shoved in), the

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

## coplifting-moves.txt (293 lines; a note on a move changes its line: open that line)
### r17 (officer1)
- 11: row: 17 "Hey, we heard there was, uh, a robbery." | curious slight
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
- 32: row: 19 "That's nuts." | sincere slight
### r officer
- 33: face: sincere slight
- 34: gesture: head shake nuts
- 35: keys focus: start
- 36: both: rest start
- 37: idle: roll shifts
### r19 (officer1)
- 40: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 41: face: sincere slight
- 42: keys focus: start
- 43: both: rest start
- 44: idle: roll shifts
### r20 (officer1)
- 47: row: 20 "Tell us about it." | sincere slight
### r officer
- 48: face: sincere slight
- 49: keys focus: start | about | about
- 50: gesture: nod about
- 51: both: rest start
- 52: idle: roll shifts
### r20 (officer2)
- 55: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 56: face: sincere slight
- 57: keys focus: start
- 58: both: rest start
- 59: idle: roll shifts
### r21 (manager)
- 62: row: 21 "It's the usual guy." | bored slight | blink shut from "usual" to "usual" +0.
### r manager
- 63: face: bored slight | blink shut usual usual
- 64: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 65: idle: roll shifts
### r22 (officer1)
- 68: row: 22 "What guy?" | curious slight
### r officer
- 69: face: curious slight
- 70: body: tilt guy guy
- 71: keys focus: start
- 72: both: rest start
- 73: idle: roll shifts
### r22 (officer2)
- 76: row: every B shot (listening): officer2 | curious slight, eyes on her | still, small
### r officer
- 77: face: curious slight
- 78: keys focus: start
- 79: both: rest start
- 80: idle: roll shifts
### r23 (officer2)
- 83: row: 23 "Yeah, what guy?" | curious slight
### r officer
- 84: face: curious slight
- 85: body: tilt what what
- 86: keys focus: start
- 87: both: rest start
- 88: idle: roll shifts
### r23 (officer1)
- 91: row: every B shot (listening): officer1 | curious slight, eyes on her | still, small
### r officer
- 92: face: curious slight
- 93: keys focus: start
- 94: both: rest start
- 95: idle: roll shifts
### r24 (manager)
- 98: row: 24 "The one who does this every day." | bored slight | blink shut from "every" t
### r manager
- 99: face: bored slight | blink shut every every
- 100: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 101: idle: roll shifts
### r25 (officer1)
- 104: row: 25 "Every day?" | startled slight | curious slight from end +0.4
### r officer
- 105: face: startled slight | curious slight end
- 106: keys focus: start
- 107: both: rest start
- 108: idle: roll shifts
### r25 (officer2)
- 111: row: every B shot (listening): officer2 | curious slight, eyes on her | still, small
### r officer
- 112: face: curious slight
- 113: keys focus: start
- 114: both: rest start
- 115: idle: roll shifts
### r26 (officer2)
- 118: row: 26 "Wow, that must... suck!" | curious slight | proud slight from "suck" -0.1
### r officer
- 119: face: curious slight | proud slight suck
- 120: gesture: nod suck
- 121: keys focus: start
- 122: both: rest start
- 123: idle: roll shifts
### r26 (officer1)
- 126: row: every B shot (listening): officer1 | curious slight, eyes on her | still, small
### r officer
- 127: face: curious slight
- 128: keys focus: start
- 129: both: rest start
- 130: idle: roll shifts
### r27 (manager)
- 133: row: 27 "Yeah. It does." | bored slight
### r manager
- 134: face: bored slight
- 135: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 136: idle: roll shifts
### r28 (officer1)
- 139: row: 28 "Huge bummer." | sincere slight
### r officer
- 140: face: sincere slight
- 141: gesture: head shake bummer
- 142: keys focus: start
- 143: both: rest start
- 144: idle: roll shifts
### r28 (officer2)
- 147: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 148: face: sincere slight
- 149: keys focus: start
- 150: both: rest start
- 151: idle: roll shifts
### r29 (officer2)
- 154: row: 29 "So what's he look like." | bored slight
### r officer
- 155: face: bored slight
- 156: keys focus: start
- 157: both: rest start
- 158: idle: roll shifts
### r29 (officer1)
- 161: row: every B shot (listening): officer1 | bored slight, eyes on her | still, small b
### r officer
- 162: face: bored slight
- 163: keys focus: start
- 164: both: rest start
- 165: idle: roll shifts
### r30 (manager)
- 168: row: 30 "Same as last time I called you. Which was yesterday." | bored slight | exasp
### r manager
- 169: face: bored slight | exasperated slight yesterday | blink shut yesterday yesterday
- 170: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 171: idle: roll shifts
### r31 (officer1)
- 174: row: 31 "Yesterday..." | sheepish slight
### r officer
- 175: face: sheepish slight
- 176: keys focus: start | yesterday | yesterday
- 177: body: roll yesterday
- 178: both: rest start
- 179: idle: roll shifts
### r31 (officer2)
- 182: row: every B shot (listening): officer2 | sheepish slight, eyes on her | still, smal
### r officer
- 183: face: sheepish slight
- 184: keys focus: start
- 185: both: rest start
- 186: idle: roll shifts
### r32 (officer2)
- 189: row: 32 "No... I would recall that..." | sheepish slight
### r officer
- 190: face: sheepish slight
- 191: keys focus: start
- 192: gesture: head shake recall
- 193: both: rest start
- 194: idle: roll shifts
### r32 (officer1)
- 197: row: every B shot (listening): officer1 | sheepish slight, eyes on her | still, smal
### r officer
- 198: face: sheepish slight
- 199: keys focus: start
- 200: both: rest start
- 201: idle: roll shifts
### r33 (manager)
- 204: row: 33 "And the day before." | bored slight
### r manager
- 205: face: bored slight
- 206: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 207: idle: roll shifts
### r34 (officer1)
- 210: row: 34 "No way." | startled slight | curious slight from end +0.4
### r officer
- 211: face: startled slight | curious slight end
- 212: keys focus: start
- 213: both: rest start
- 214: idle: roll shifts
### r34 (officer2)
- 217: row: every B shot (listening): officer2 | curious slight, eyes on her | still, small
### r officer
- 218: face: curious slight
- 219: keys focus: start
- 220: both: rest start
- 221: idle: roll shifts
### r35 (manager)
- 224: row: 35 "Every day for months. Oh look, he's back." | bored slight
### r manager
- 225: face: bored slight
- 226: keys focus: start | oh | oh
- 227: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 228: idle: roll shifts
### r36 (officer2)
- 231: row: 36 "You got any CCTV of this guy." | proud slight
### r officer
- 232: face: proud slight
- 233: gesture: lean in cctv
- 234: keys focus: start
- 235: both: rest start
- 236: idle: roll shifts
### r36 (officer1)
- 239: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 240: face: sincere slight
- 241: keys focus: start
- 242: both: rest start
- 243: idle: roll shifts
### r37 (manager)
- 246: row: 37 "So much." | defeated slight
### r manager
- 247: face: defeated slight
- 248: gesture: sigh start
- 249: keys lid: so | so
- 250: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 251: idle: roll shifts
### r38 (officer1)
- 254: row: 38 "Damn, you should show that to someone." | sincere slight
### r officer
- 255: face: sincere slight
- 256: gesture: palms up someone
- 257: keys focus: start
- 258: both: rest start
- 259: idle: roll shifts
### r38 (officer2)
- 262: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 263: face: sincere slight
- 264: keys focus: start
- 265: both: rest start
- 266: idle: roll shifts
### r39 (officer2)
- 269: row: 39 "Could help." | sincere slight
### r officer
- 270: face: sincere slight
- 271: gesture: nod help
- 272: keys focus: start
- 273: both: rest start
- 274: idle: roll shifts
### r39 (officer1)
- 277: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 278: face: sincere slight
- 279: keys focus: start
- 280: both: rest start
- 281: idle: roll shifts
### r40 (officer1)
- 284: row: 40 "Help someone find him." | sincere slight
### r officer
- 285: face: sincere slight
- 286: gesture: nod find
- 287: keys focus: start
- 288: both: rest start
- 289: idle: roll shifts
### r40 (officer2)
- 292: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 293: face: sincere slight
- 294: keys focus: start
- 295: both: rest start
- 296: idle: roll shifts
### r41 (officer2)
- 299: row: 41 "Someone should definitely stop this guy." | sincere clear
### r officer
- 300: face: sincere clear
- 301: gesture: nod definitely
- 302: keys focus: start
- 303: both: rest start
- 304: idle: roll shifts
### r41 (officer1)
- 307: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 308: face: sincere slight
- 309: keys focus: start
- 310: both: rest start
- 311: idle: roll shifts
### r42 (manager)
- 314: row: 42 "He's right there." | bored slight
### r manager
- 315: face: bored slight
- 316: keys focus: start
- 317: gesture: nod there
- 318: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 319: idle: roll shifts
### r43 (officer1)
- 322: row: 43 "Like, right behind us?" | curious slight
### r officer
- 323: face: curious slight
- 324: body: tilt behind behind
- 325: keys focus: start
- 326: both: rest start
- 327: idle: roll shifts
### r43 (officer2)
- 330: row: every B shot (listening): officer2 | curious slight, eyes on her | still, small
### r officer
- 331: face: curious slight
- 332: keys focus: start
- 333: both: rest start
- 334: idle: roll shifts
### r44 (officer2)
- 337: row: 44 "That's crazy." | curious slight
### r officer
- 338: face: curious slight
- 339: gesture: head shake crazy
- 340: keys focus: start
- 341: both: rest start
- 342: idle: roll shifts
### r44 (officer1)
- 345: row: every B shot (listening): officer1 | curious slight, eyes on her | still, small
### r officer
- 346: face: curious slight
- 347: keys focus: start
- 348: both: rest start
- 349: idle: roll shifts
### r45 (officer1)
- 352: row: 45 "So crazy." | sincere slight
### r officer
- 353: face: sincere slight
- 354: gesture: nod crazy
- 355: keys focus: start
- 356: both: rest start
- 357: idle: roll shifts
### r45 (officer2)
- 360: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 361: face: sincere slight
- 362: keys focus: start
- 363: both: rest start
- 364: idle: roll shifts
### r46 (officer2)
- 367: row: 46 "God, it is a scourge, you know. An absolute scourge." | sincere clear
### r officer
- 368: face: sincere clear
- 369: gesture: head shake scourge
- 370: gesture: head shake absolute
- 371: keys focus: start
- 372: both: rest start
- 373: idle: roll shifts
### r46 (officer1)
- 376: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 377: face: sincere slight
- 378: keys focus: start
- 379: both: rest start
- 380: idle: roll shifts
### r47 (officer1)
- 383: row: 47 "I hate that this is happening to you and I just want you to know that we th
### r officer
- 384: face: sincere clear
- 385: gesture: hand chest know
- 386: gesture: nod super
- 387: keys focus: start
- 388: both: rest start
- 389: idle: roll shifts
### r47 (officer2)
- 392: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 393: face: sincere slight
- 394: keys focus: start
- 395: both: rest start
- 396: idle: roll shifts
### r48 (officer2)
- 399: row: 48 "Big sucks." | sincere clear
### r officer
- 400: face: sincere clear
- 401: gesture: nod big
- 402: keys focus: start
- 403: both: rest start
- 404: idle: roll shifts
### r48 (officer1)
- 407: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 408: face: sincere slight
- 409: keys focus: start
- 410: both: rest start
- 411: idle: roll shifts

(The shared code this film uses, 373 files, is mapped in story/coplifting-page-shared.md: show and find search it too; do not read it whole.)
