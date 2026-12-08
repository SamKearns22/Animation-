# coplifting: the page a notes round reads (python3 source/page.py coplifting; regenerate after any edit)

Read this, then only the lines a note points to (`page.py FILM find "note words"`).


## coplifting.py (399 lines)
- 25: HERE (data)
- 32: FILM (data)
- 33: NAME (data)
- 34: HAS (data)
- 35: TITLE (data)
- 41: STAND (data)
- 51: IN_VIEW (data)
- 55: BENCHMARK (data)
- 68: _S (data)
- 71: `_setup` 
- 86: `cam_xd` A plan point as the view's camera sees it: (across, depth from the lens), as places.Piece.cam_xd.
- 95: `turn_in` A plan facing as views.person's turn in this view (0 = facing the lens).
- 102: `frame` 
- 155: WORK_TOUCH (data)
- 156: GRAB_TOUCH (data)
- 159: `robber_pose` The robber at t (coplifting_grab, its MAP): (sp with his scowl, joints, touch) where touch is (placed, the
- 203: _SCRIPT (data)
- 225: DUR (data)
- 228: SHOT_VIEW (data)
- 229: SHOTS (data)
- 241: T (data)
- 243: SHOT_CAST (data)
- 246: DOOR (data)
- 251: `employee_at` (x, depth, facing) of the employee at t (coplifting_work.at: walking side-on between her places).
- 257: `shot_of` 
- 261: `stand_at` Where everyone stands at t (the board's positions; the moves stage replaces the robber's slide with his walk):
- 278: `picture` The frame at t without captions: the shot's view with whoever is in it, acting (story/coplifting-moves.txt).
- 292: WHO (data)
- 293: ROW0 (data)
- 294: ACT_ID (data)
- 295: ACT_SPAN (data)
- 305: `act_of` 
- 309: `word_at` When line n (1-32) reaches `words` (the k-th time) on the stand-in timing: the words spread over the line by
- 324: TRACK (data)
- 327: BLINKS (data)
- 331: `face_sp` The moves kit's seam: who's build, lips on their own lines, blinks; the face's feeling is laid over it by the
- 342: `screen_s` views.person's scale for who in the row's shot (the moves kit sizes head moves from it).
- 350: DRAWN (data)
- 351: _MOVES (data)
- 354: `_acting_side` Coplifting's side of the kit: stand-in timing; everyone standing where stand_at puts them (the film places
- 370: `state` (sp, joints, head yaw) for who at t from the moves file, or None when the row has no block for them (the
- 384: `stills` 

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

## coplifting_monitor.py (17 lines)
- 11: `monitor_beats` 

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

## coplifting-moves.txt (286 lines; a note on a move changes its line: open that line)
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
- 29: idle: roll shifts
### r19 (officer2)
- 32: row: 19 "That's nuts." | sincere slight
### r officer
- 33: face: sincere slight
- 34: gesture: head shake nuts
- 35: keys focus: start
- 36: both: belt start
- 37: idle: roll shifts
### r19 (officer1)
- 40: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 41: face: sincere slight
- 42: keys focus: start
- 43: both: belt start
- 44: idle: roll shifts
### r20 (officer1)
- 47: row: 20 "Tell us about it." | sincere slight
### r officer
- 48: face: sincere slight
- 49: keys focus: start | about | about
- 50: gesture: nod about
- 51: both: belt start
- 52: idle: roll shifts
### r20 (officer2)
- 55: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 56: face: sincere slight
- 57: keys focus: start
- 58: both: belt start
- 59: idle: roll shifts
### r21 (manager)
- 62: row: 21 "It's the usual guy." | bored slight | blink shut from "usual" to "usual" +0.
### r manager
- 63: face: bored slight | blink shut usual usual
- 64: idle: roll shifts
### r22 (officer1)
- 67: row: 22 "What guy?" | curious slight
### r officer
- 68: face: curious slight
- 69: body: tilt guy guy
- 70: keys focus: start
- 71: both: belt start
- 72: idle: roll shifts
### r22 (officer2)
- 75: row: every B shot (listening): officer2 | curious slight, eyes on her | still, small
### r officer
- 76: face: curious slight
- 77: keys focus: start
- 78: both: belt start
- 79: idle: roll shifts
### r23 (officer2)
- 82: row: 23 "Yeah, what guy?" | curious slight
### r officer
- 83: face: curious slight
- 84: body: tilt what what
- 85: keys focus: start
- 86: both: belt start
- 87: idle: roll shifts
### r23 (officer1)
- 90: row: every B shot (listening): officer1 | curious slight, eyes on her | still, small
### r officer
- 91: face: curious slight
- 92: keys focus: start
- 93: both: belt start
- 94: idle: roll shifts
### r24 (manager)
- 97: row: 24 "The one who does this every day." | bored slight | blink shut from "every" t
### r manager
- 98: face: bored slight | blink shut every every
- 99: idle: roll shifts
### r25 (officer1)
- 102: row: 25 "Every day?" | startled slight | curious slight from end +0.4
### r officer
- 103: face: startled slight | curious slight end
- 104: gesture: startle day
- 105: keys focus: start
- 106: both: belt start
- 107: idle: roll shifts
### r25 (officer2)
- 110: row: every B shot (listening): officer2 | curious slight, eyes on her | still, small
### r officer
- 111: face: curious slight
- 112: keys focus: start
- 113: both: belt start
- 114: idle: roll shifts
### r26 (officer2)
- 117: row: 26 "Wow, that must... suck!" | curious slight | proud slight from "suck" -0.1
### r officer
- 118: face: curious slight | proud slight suck
- 119: gesture: nod suck
- 120: keys focus: start
- 121: both: belt start
- 122: idle: roll shifts
### r26 (officer1)
- 125: row: every B shot (listening): officer1 | curious slight, eyes on her | still, small
### r officer
- 126: face: curious slight
- 127: keys focus: start
- 128: both: belt start
- 129: idle: roll shifts
### r27 (manager)
- 132: row: 27 "Yeah. It does." | bored slight
### r manager
- 133: face: bored slight
- 134: idle: roll shifts
### r28 (officer1)
- 137: row: 28 "Huge bummer." | sincere slight
### r officer
- 138: face: sincere slight
- 139: gesture: head shake bummer
- 140: keys focus: start
- 141: both: belt start
- 142: idle: roll shifts
### r28 (officer2)
- 145: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 146: face: sincere slight
- 147: keys focus: start
- 148: both: belt start
- 149: idle: roll shifts
### r29 (officer2)
- 152: row: 29 "So what's he look like." | bored slight
### r officer
- 153: face: bored slight
- 154: keys focus: start
- 155: both: belt start
- 156: idle: roll shifts
### r29 (officer1)
- 159: row: every B shot (listening): officer1 | bored slight, eyes on her | still, small b
### r officer
- 160: face: bored slight
- 161: keys focus: start
- 162: both: belt start
- 163: idle: roll shifts
### r30 (manager)
- 166: row: 30 "Same as last time I called you. Which was yesterday." | bored slight | exasp
### r manager
- 167: face: bored slight | exasperated slight yesterday | blink shut yesterday yesterday
- 168: idle: roll shifts
### r31 (officer1)
- 171: row: 31 "Yesterday..." | sheepish slight
### r officer
- 172: face: sheepish slight
- 173: keys focus: start | yesterday | yesterday
- 174: body: roll yesterday
- 175: both: belt start
- 176: idle: roll shifts
### r31 (officer2)
- 179: row: every B shot (listening): officer2 | sheepish slight, eyes on her | still, smal
### r officer
- 180: face: sheepish slight
- 181: keys focus: start
- 182: both: belt start
- 183: idle: roll shifts
### r32 (officer2)
- 186: row: 32 "No... I would recall that..." | sheepish slight
### r officer
- 187: face: sheepish slight
- 188: keys focus: start
- 189: gesture: head shake recall
- 190: both: belt start
- 191: idle: roll shifts
### r32 (officer1)
- 194: row: every B shot (listening): officer1 | sheepish slight, eyes on her | still, smal
### r officer
- 195: face: sheepish slight
- 196: keys focus: start
- 197: both: belt start
- 198: idle: roll shifts
### r33 (manager)
- 201: row: 33 "And the day before." | bored slight
### r manager
- 202: face: bored slight
- 203: idle: roll shifts
### r34 (officer1)
- 206: row: 34 "No way." | startled slight | curious slight from end +0.4
### r officer
- 207: face: startled slight | curious slight end
- 208: gesture: startle way
- 209: keys focus: start
- 210: both: belt start
- 211: idle: roll shifts
### r34 (officer2)
- 214: row: every B shot (listening): officer2 | curious slight, eyes on her | still, small
### r officer
- 215: face: curious slight
- 216: keys focus: start
- 217: both: belt start
- 218: idle: roll shifts
### r35 (manager)
- 221: row: 35 "Every day for months. Oh look, he's back." | bored slight
### r manager
- 222: face: bored slight
- 223: keys focus: start | oh | oh
- 224: idle: roll shifts
### r36 (officer2)
- 227: row: 36 "You got any CCTV of this guy." | proud slight
### r officer
- 228: face: proud slight
- 229: gesture: lean in cctv
- 230: keys focus: start
- 231: both: belt start
- 232: idle: roll shifts
### r36 (officer1)
- 235: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 236: face: sincere slight
- 237: keys focus: start
- 238: both: belt start
- 239: idle: roll shifts
### r37 (manager)
- 242: row: 37 "So much." | defeated slight
### r manager
- 243: face: defeated slight
- 244: gesture: sigh start
- 245: keys lid: so | so
- 246: idle: roll shifts
### r38 (officer1)
- 249: row: 38 "Damn, you should show that to someone." | sincere slight
### r officer
- 250: face: sincere slight
- 251: gesture: palms up someone
- 252: keys focus: start
- 253: both: belt start
- 254: idle: roll shifts
### r38 (officer2)
- 257: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 258: face: sincere slight
- 259: keys focus: start
- 260: both: belt start
- 261: idle: roll shifts
### r39 (officer2)
- 264: row: 39 "Could help." | sincere slight
### r officer
- 265: face: sincere slight
- 266: gesture: nod help
- 267: keys focus: start
- 268: both: belt start
- 269: idle: roll shifts
### r39 (officer1)
- 272: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 273: face: sincere slight
- 274: keys focus: start
- 275: both: belt start
- 276: idle: roll shifts
### r40 (officer1)
- 279: row: 40 "Help someone find him." | sincere slight
### r officer
- 280: face: sincere slight
- 281: gesture: nod find
- 282: keys focus: start
- 283: both: belt start
- 284: idle: roll shifts
### r40 (officer2)
- 287: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 288: face: sincere slight
- 289: keys focus: start
- 290: both: belt start
- 291: idle: roll shifts
### r41 (officer2)
- 294: row: 41 "Someone should definitely stop this guy." | sincere clear
### r officer
- 295: face: sincere clear
- 296: gesture: nod definitely
- 297: keys focus: start
- 298: both: belt start
- 299: idle: roll shifts
### r41 (officer1)
- 302: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 303: face: sincere slight
- 304: keys focus: start
- 305: both: belt start
- 306: idle: roll shifts
### r42 (manager)
- 309: row: 42 "He's right there." | bored slight
### r manager
- 310: face: bored slight
- 311: keys focus: start
- 312: gesture: nod there
- 313: idle: roll shifts
### r43 (officer1)
- 316: row: 43 "Like, right behind us?" | curious slight
### r officer
- 317: face: curious slight
- 318: body: tilt behind behind
- 319: keys focus: start
- 320: both: belt start
- 321: idle: roll shifts
### r43 (officer2)
- 324: row: every B shot (listening): officer2 | curious slight, eyes on her | still, small
### r officer
- 325: face: curious slight
- 326: keys focus: start
- 327: both: belt start
- 328: idle: roll shifts
### r44 (officer2)
- 331: row: 44 "That's crazy." | curious slight
### r officer
- 332: face: curious slight
- 333: gesture: head shake crazy
- 334: keys focus: start
- 335: both: belt start
- 336: idle: roll shifts
### r44 (officer1)
- 339: row: every B shot (listening): officer1 | curious slight, eyes on her | still, small
### r officer
- 340: face: curious slight
- 341: keys focus: start
- 342: both: belt start
- 343: idle: roll shifts
### r45 (officer1)
- 346: row: 45 "So crazy." | sincere slight
### r officer
- 347: face: sincere slight
- 348: gesture: nod crazy
- 349: keys focus: start
- 350: both: belt start
- 351: idle: roll shifts
### r45 (officer2)
- 354: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 355: face: sincere slight
- 356: keys focus: start
- 357: both: belt start
- 358: idle: roll shifts
### r46 (officer2)
- 361: row: 46 "God, it is a scourge, you know. An absolute scourge." | sincere clear
### r officer
- 362: face: sincere clear
- 363: gesture: head shake scourge
- 364: gesture: head shake absolute
- 365: keys focus: start
- 366: both: belt start
- 367: idle: roll shifts
### r46 (officer1)
- 370: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 371: face: sincere slight
- 372: keys focus: start
- 373: both: belt start
- 374: idle: roll shifts
### r47 (officer1)
- 377: row: 47 "I hate that this is happening to you and I just want you to know that we th
### r officer
- 378: face: sincere clear
- 379: gesture: hand chest know
- 380: gesture: nod super
- 381: keys focus: start
- 382: both: belt start
- 383: idle: roll shifts
### r47 (officer2)
- 386: row: every B shot (listening): officer2 | sincere slight, eyes on her | still, small
### r officer
- 387: face: sincere slight
- 388: keys focus: start
- 389: both: belt start
- 390: idle: roll shifts
### r48 (officer2)
- 393: row: 48 "Big sucks." | sincere clear
### r officer
- 394: face: sincere clear
- 395: gesture: nod big
- 396: keys focus: start
- 397: both: belt start
- 398: idle: roll shifts
### r48 (officer1)
- 401: row: every B shot (listening): officer1 | sincere slight, eyes on her | still, small
### r officer
- 402: face: sincere slight
- 403: keys focus: start
- 404: both: belt start
- 405: idle: roll shifts

(The shared code this film uses, 374 files, is mapped in story/coplifting-page-shared.md: show and find search it too; do not read it whole.)
