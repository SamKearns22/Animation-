# coplifting: the page a notes round reads (python3 source/page.py coplifting; regenerate after any edit)

Read this, then only the lines a note points to (`page.py FILM find "note words"`).


## coplifting.py (661 lines)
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
- 184: COUNTER_HANDS (data)
- 187: `manager_hands` (joints, (placed, [(side, picture point)])): her hands laid flat on the counter top.
- 200: `_hands_over` An actor (distance, draw, box) laying her hands and the forearm below the counter's back edge over the case
- 245: FRONT_CASE_D (data)
- 246: `face_box` The picture box (x0, y0, x1, y1) of who's head at t in the shot's camera, or None when they are not in it
- 265: KEEP_CLEAR (data)
- 267: WORK_TOUCH (data)
- 268: GRAB_TOUCH (data)
- 271: `robber_pose` The robber at t (coplifting_grab, its MAP): (sp with his scowl, joints, touch) where touch is (placed, the
- 322: WALK (data)
- 323: WALK_V (data)
- 324: LOWER (data)
- 325: TURN (data)
- 326: FRONT_D (data)
- 330: `_ang` 
- 335: `robber_walk` Where the robber is as he leaves: dict(x, d, facing, walk = s into the gait, lower = 0..1 the bag coming down)
- 356: `door_open` The shop door (its 'open': 0 shut, -1 swung out flat): pushed by his right palm, the leaf kept at his palm as 
- 381: `_ease_c` 
- 386: `_push` 0..1: his right hand up on the door from 0.7 m before it till his body is through.
- 394: `robber_leaving` His pose from "That's crazy" on: the bag lowered to his side, then the walk (moves.gait), the bag arm hanging
- 439: _SCRIPT (data)
- 461: DUR (data)
- 464: SHOT_VIEW (data)
- 465: SHOTS (data)
- 477: T (data)
- 479: SHOT_CAST (data)
- 485: SHOT_MARKS (data)
- 486: DOOR (data)
- 491: `employee_at` (x, depth, facing) of the employee at t (coplifting_work.at: walking side-on between her places).
- 497: `shot_of` 
- 501: `stand_at` Where everyone stands at t (the board's positions; the moves stage replaces the robber's slide with his walk):
- 517: `picture` The frame at t without captions: the shot's view with whoever is in it, acting (story/coplifting-moves.txt).
- 531: WHO (data)
- 532: ROW0 (data)
- 533: ACT_ID (data)
- 534: ACT_SPAN (data)
- 544: `act_of` 
- 548: `word_at` When line n (1-32) reaches `words` (the k-th time) on the stand-in timing: the words spread over the line by
- 563: TRACK (data)
- 569: HEAD_LIFE (data)
- 572: `head_life` 
- 586: _CODE (data)
- 587: BLINKS (data)
- 591: `face_sp` The moves kit's seam: who's build, lips on their own lines, blinks; the face's feeling is laid over it by the
- 604: `screen_s` views.person's scale for who in the row's shot (the moves kit sizes head moves from it).
- 612: DRAWN (data)
- 613: _MOVES (data)
- 616: `_acting_side` Coplifting's side of the kit: stand-in timing; everyone standing where stand_at puts them (the film places
- 632: `state` (sp, joints, head yaw) for who at t from the moves file, or None when the row has no block for them (the
- 646: `stills` 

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

## coplifting_grab.py (290 lines)
- 22: HERE (data)
- 29: GRABS (data)
- 32: WANT (data)
- 35: LEAN (data)
- 40: DIP (data)
- 41: BACK_LUNGE (data)
- 42: MAX_BEND (data)
- 43: LUNGE (data)
- 48: CYCLE (data)
- 51: BAG_HAND (data)
- 52: ABOVE (data)
- 53: INTO (data)
- 54: BAG_SIDE (data)
- 55: JOLT (data)
- 58: `_ease` 
- 63: `_snap` Fast out, hard stop (a grab, not a reach for a cup).
- 69: `kind_of` 
- 77: `times` The start of each grab between t0 (he starts) and t1 (he stops).
- 83: `taken` What one grab takes off the shelf (chat 10, Sam 7 Dec: "the items don't change"): a front bottle, sandwich or
- 93: `at` What is happening at t: dict(gone=[...], held=grab or None, pushed (held under his flat hand), i=the grab unde
- 120: `chiller_gone` 
- 124: `hand` The reaching hand: ('item', amount from INTO to the product, shape) or ('at', point, shape).
- 143: `bag_hand` His left fist: up in front (the bag open) standing; down at his side as he bends for the low shelf; a dip as
- 153: `class _Flat` Draws a basket loaf in a person's own units: the shop kit's _baguette, lying across his hand.
- 172: `card_prop` The product he carries, drawn exactly as it stood on the shelf (the chiller's own picture of it, the same
- 201: `plan_grabs` Build GRABS from WANT, keeping only products he can reach (the touching tool, at the moment his hand closes)
- 250: SHARE (data)
- 253: `rehearse` Rule 8's rehearsal clip: five grabs in shot 17 (round 2, Sam 7 Dec: pacey, shoved in), the

## coplifting_monitor.py (28 lines)
- 14: WORK (data)
- 18: `monitor_beats` 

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

## coplifting-moves.txt (295 lines; a note on a move changes its line: open that line)
### r17 (officer1)
- 12: row: 17 "Hey, we heard there was, uh, a robbery." | curious slight
### r officer
- 13: face: curious slight
- 14: body: tilt uh uh
- 15: keys focus: start
- 16: both: belt start
- 17: idle: roll shifts
### r17 (officer2)
- 20: row: every B shot (listening): officer2 | curious slight, eyes on her | still, small
### r officer
- 21: face: curious slight
- 22: keys focus: start
- 23: both: belt start
- 24: idle: roll shifts
### r18 (manager)
- 27: row: 18 "Four hours ago." | bored slight
### r manager
- 28: face: bored slight
- 29: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 30: idle: roll shifts
### r19 (officer2)
- 33: row: 19 "That's nuts." | sincere slight
### r officer
- 34: face: sincere slight
- 35: gesture: head shake nuts
- 36: keys focus: start
- 37: both: belt start
- 38: idle: roll shifts
### r19 (officer1)
- 41: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 42: face: sincere slight
- 43: keys focus: start
- 44: both: belt start
- 45: idle: roll shifts
### r20 (officer1)
- 48: row: 20 "Tell us about it." | sincere slight
### r officer
- 49: face: sincere slight
- 50: keys focus: start | about | about
- 51: gesture: nod about
- 52: both: belt start
- 53: idle: roll shifts
### r20 (officer2)
- 56: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 57: face: sincere slight
- 58: keys focus: start
- 59: both: belt start
- 60: idle: roll shifts
### r21 (manager)
- 63: row: 21 "It's the usual guy." | bored slight | blink shut from "usual" to "usual" +0.
### r manager
- 64: face: bored slight | blink shut usual usual
- 65: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 66: idle: roll shifts
### r22 (officer1)
- 69: row: 22 "What guy?" | curious slight
### r officer
- 70: face: curious slight
- 71: body: tilt guy guy
- 72: keys focus: start
- 73: both: belt start
- 74: idle: roll shifts
### r22 (officer2)
- 77: row: every B shot (listening): officer2 | curious slight, eyes on her | still, small
### r officer
- 78: face: curious slight
- 79: keys focus: start
- 80: both: belt start
- 81: idle: roll shifts
### r23 (officer2)
- 84: row: 23 "Yeah, what guy?" | curious slight
### r officer
- 85: face: curious slight
- 86: body: tilt what what
- 87: keys focus: start
- 88: both: belt start
- 89: idle: roll shifts
### r23 (officer1)
- 92: row: every B shot (listening): officer1 | curious slight, eyes on her | still, small
### r officer
- 93: face: curious slight
- 94: keys focus: start
- 95: both: belt start
- 96: idle: roll shifts
### r24 (manager)
- 99: row: 24 "The one who does this every day." | bored slight | blink shut from "every" t
### r manager
- 100: face: bored slight | blink shut every every
- 101: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 102: idle: roll shifts
### r25 (officer1)
- 105: row: 25 "Every day?" | startled slight | curious slight from end +0.4
### r officer
- 106: face: startled slight | curious slight end
- 107: gesture: startle day
- 108: keys focus: start
- 109: both: belt start
- 110: idle: roll shifts
### r25 (officer2)
- 113: row: every B shot (listening): officer2 | curious slight, eyes on her | still, small
### r officer
- 114: face: curious slight
- 115: keys focus: start
- 116: both: belt start
- 117: idle: roll shifts
### r26 (officer2)
- 120: row: 26 "Wow, that must... suck!" | curious slight | proud slight from "suck" -0.1
### r officer
- 121: face: curious slight | proud slight suck
- 122: gesture: nod suck
- 123: keys focus: start
- 124: both: belt start
- 125: idle: roll shifts
### r26 (officer1)
- 128: row: every B shot (listening): officer1 | curious slight, eyes on her | still, small
### r officer
- 129: face: curious slight
- 130: keys focus: start
- 131: both: belt start
- 132: idle: roll shifts
### r27 (manager)
- 135: row: 27 "Yeah. It does." | bored slight
### r manager
- 136: face: bored slight
- 137: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 138: idle: roll shifts
### r28 (officer1)
- 141: row: 28 "Huge bummer." | sincere slight
### r officer
- 142: face: sincere slight
- 143: gesture: head shake bummer
- 144: keys focus: start
- 145: both: belt start
- 146: idle: roll shifts
### r28 (officer2)
- 149: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 150: face: sincere slight
- 151: keys focus: start
- 152: both: belt start
- 153: idle: roll shifts
### r29 (officer2)
- 156: row: 29 "So what's he look like." | bored slight
### r officer
- 157: face: bored slight
- 158: keys focus: start
- 159: both: belt start
- 160: idle: roll shifts
### r29 (officer1)
- 163: row: every B shot (listening): officer1 | bored slight, eyes on her | still, small b
### r officer
- 164: face: bored slight
- 165: keys focus: start
- 166: both: belt start
- 167: idle: roll shifts
### r30 (manager)
- 170: row: 30 "Same as last time I called you. Which was yesterday." | bored slight | exasp
### r manager
- 171: face: bored slight | exasperated slight yesterday | blink shut yesterday yesterday
- 172: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 173: idle: roll shifts
### r31 (officer1)
- 176: row: 31 "Yesterday..." | sheepish slight
### r officer
- 177: face: sheepish slight
- 178: keys focus: start | yesterday | yesterday
- 179: body: roll yesterday
- 180: both: belt start
- 181: idle: roll shifts
### r31 (officer2)
- 184: row: every B shot (listening): officer2 | sheepish slight, eyes on her | still, smal
### r officer
- 185: face: sheepish slight
- 186: keys focus: start
- 187: both: belt start
- 188: idle: roll shifts
### r32 (officer2)
- 191: row: 32 "No... I would recall that..." | sheepish slight
### r officer
- 192: face: sheepish slight
- 193: keys focus: start
- 194: gesture: head shake recall
- 195: both: belt start
- 196: idle: roll shifts
### r32 (officer1)
- 199: row: every B shot (listening): officer1 | sheepish slight, eyes on her | still, smal
### r officer
- 200: face: sheepish slight
- 201: keys focus: start
- 202: both: belt start
- 203: idle: roll shifts
### r33 (manager)
- 206: row: 33 "And the day before." | bored slight
### r manager
- 207: face: bored slight
- 208: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 209: idle: roll shifts
### r34 (officer1)
- 212: row: 34 "No way." | startled slight | curious slight from end +0.4
### r officer
- 213: face: startled slight | curious slight end
- 214: gesture: startle way
- 215: keys focus: start
- 216: both: belt start
- 217: idle: roll shifts
### r34 (officer2)
- 220: row: every B shot (listening): officer2 | curious slight, eyes on her | still, small
### r officer
- 221: face: curious slight
- 222: keys focus: start
- 223: both: belt start
- 224: idle: roll shifts
### r35 (manager)
- 227: row: 35 "Every day for months. Oh look, he's back." | bored slight
### r manager
- 228: face: bored slight
- 229: keys focus: start | oh | oh
- 230: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 231: idle: roll shifts
### r36 (officer2)
- 234: row: 36 "You got any CCTV of this guy." | proud slight
### r officer
- 235: face: proud slight
- 236: gesture: lean in cctv
- 237: keys focus: start
- 238: both: belt start
- 239: idle: roll shifts
### r36 (officer1)
- 242: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 243: face: sincere slight
- 244: keys focus: start
- 245: both: belt start
- 246: idle: roll shifts
### r37 (manager)
- 249: row: 37 "So much." | defeated slight
### r manager
- 250: face: defeated slight
- 251: gesture: sigh start
- 252: keys lid: so | so
- 253: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 254: idle: roll shifts
### r38 (officer1)
- 257: row: 38 "Damn, you should show that to someone." | sincere slight
### r officer
- 258: face: sincere slight
- 259: gesture: palms up someone
- 260: keys focus: start
- 261: both: belt start
- 262: idle: roll shifts
### r38 (officer2)
- 265: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 266: face: sincere slight
- 267: keys focus: start
- 268: both: belt start
- 269: idle: roll shifts
### r39 (officer2)
- 272: row: 39 "Could help." | sincere slight
### r officer
- 273: face: sincere slight
- 274: gesture: nod help
- 275: keys focus: start
- 276: both: belt start
- 277: idle: roll shifts
### r39 (officer1)
- 280: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 281: face: sincere slight
- 282: keys focus: start
- 283: both: belt start
- 284: idle: roll shifts
### r40 (officer1)
- 287: row: 40 "Help someone find him." | sincere slight
### r officer
- 288: face: sincere slight
- 289: gesture: nod find
- 290: keys focus: start
- 291: both: belt start
- 292: idle: roll shifts
### r40 (officer2)
- 295: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 296: face: sincere slight
- 297: keys focus: start
- 298: both: belt start
- 299: idle: roll shifts
### r41 (officer2)
- 302: row: 41 "Someone should definitely stop this guy." | sincere clear
### r officer
- 303: face: sincere clear
- 304: gesture: nod definitely
- 305: keys focus: start
- 306: both: belt start
- 307: idle: roll shifts
### r41 (officer1)
- 310: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 311: face: sincere slight
- 312: keys focus: start
- 313: both: belt start
- 314: idle: roll shifts
### r42 (manager)
- 317: row: 42 "He's right there." | bored slight
### r manager
- 318: face: bored slight
- 319: keys focus: start
- 320: gesture: nod there
- 321: code: manager_hands her right palm on the counter top laid on the picture by touching.reach: the c
- 322: idle: roll shifts
### r43 (officer1)
- 325: row: 43 "Like, right behind us?" | curious slight
### r officer
- 326: face: curious slight
- 327: body: tilt behind behind
- 328: keys focus: start
- 329: both: belt start
- 330: idle: roll shifts
### r43 (officer2)
- 333: row: every B shot (listening): officer2 | curious slight, eyes on her | still, small
### r officer
- 334: face: curious slight
- 335: keys focus: start
- 336: both: belt start
- 337: idle: roll shifts
### r44 (officer2)
- 340: row: 44 "That's crazy." | curious slight
### r officer
- 341: face: curious slight
- 342: gesture: head shake crazy
- 343: keys focus: start
- 344: both: belt start
- 345: idle: roll shifts
### r44 (officer1)
- 348: row: every B shot (listening): officer1 | curious slight, eyes on her | still, small
### r officer
- 349: face: curious slight
- 350: keys focus: start
- 351: both: belt start
- 352: idle: roll shifts
### r45 (officer1)
- 355: row: 45 "So crazy." | sincere slight
### r officer
- 356: face: sincere slight
- 357: gesture: nod crazy
- 358: keys focus: start
- 359: both: belt start
- 360: idle: roll shifts
### r45 (officer2)
- 363: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 364: face: sincere slight
- 365: keys focus: start
- 366: both: belt start
- 367: idle: roll shifts
### r46 (officer2)
- 370: row: 46 "God, it is a scourge, you know. An absolute scourge." | sincere clear
### r officer
- 371: face: sincere clear
- 372: gesture: head shake scourge
- 373: gesture: head shake absolute
- 374: keys focus: start
- 375: both: belt start
- 376: idle: roll shifts
### r46 (officer1)
- 379: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 380: face: sincere slight
- 381: keys focus: start
- 382: both: belt start
- 383: idle: roll shifts
### r47 (officer1)
- 386: row: 47 "I hate that this is happening to you and I just want you to know that we th
### r officer
- 387: face: sincere clear
- 388: gesture: hand chest know
- 389: gesture: nod super
- 390: keys focus: start
- 391: both: belt start
- 392: idle: roll shifts
### r47 (officer2)
- 395: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 396: face: sincere slight
- 397: keys focus: start
- 398: both: belt start
- 399: idle: roll shifts
### r48 (officer2)
- 402: row: 48 "Big sucks." | sincere clear
### r officer
- 403: face: sincere clear
- 404: gesture: nod big
- 405: keys focus: start
- 406: both: belt start
- 407: idle: roll shifts
### r48 (officer1)
- 410: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 411: face: sincere slight
- 412: keys focus: start
- 413: both: belt start
- 414: idle: roll shifts

(The shared code this film uses, 375 files, is mapped in story/coplifting-page-shared.md: show and find search it too; do not read it whole.)
