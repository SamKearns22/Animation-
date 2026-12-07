# coplifting: the page a notes round reads (python3 source/page.py coplifting; regenerate after any edit)

Read this, then only the lines a note points to (`page.py FILM find "note words"`).


## coplifting.py (344 lines)
- 25: HERE (data)
- 29: FILM (data)
- 30: NAME (data)
- 31: HAS (data)
- 32: TITLE (data)
- 38: STAND (data)
- 46: IN_VIEW (data)
- 50: BENCHMARK (data)
- 63: _S (data)
- 66: `_setup` 
- 81: `cam_xd` A plan point as the view's camera sees it: (across, depth from the lens), as places.Piece.cam_xd.
- 90: `turn_in` A plan facing as views.person's turn in this view (0 = facing the lens).
- 97: `frame` 
- 129: _SCRIPT (data)
- 151: DUR (data)
- 154: SHOT_VIEW (data)
- 155: SHOTS (data)
- 167: T (data)
- 169: SHOT_CAST (data)
- 172: DOOR (data)
- 178: EMP_AT (data)
- 181: EMP_ROUND (data)
- 183: EMP_PACE (data)
- 186: `employee_at` (x, depth, facing) of the employee at t: at each step of EMP_ROUND she sets off from where she was to the
- 202: `shot_of` 
- 206: `stand_at` Where everyone stands at t (the board's positions; the moves stage replaces the robber's slide with his walk):
- 223: `picture` The frame at t without captions: the shot's view with whoever is in it, acting (story/coplifting-moves.txt).
- 237: WHO (data)
- 238: ROW0 (data)
- 239: ACT_ID (data)
- 240: ACT_SPAN (data)
- 250: `act_of` 
- 254: `word_at` When line n (1-32) reaches `words` (the k-th time) on the stand-in timing: the words spread over the line by
- 269: TRACK (data)
- 272: BLINKS (data)
- 276: `face_sp` The moves kit's seam: who's build, lips on their own lines, blinks; the face's feeling is laid over it by the
- 287: `screen_s` views.person's scale for who in the row's shot (the moves kit sizes head moves from it).
- 295: DRAWN (data)
- 296: _MOVES (data)
- 299: `_acting_side` Coplifting's side of the kit: stand-in timing; everyone standing where stand_at puts them (the film places
- 315: `state` (sp, joints, head yaw) for who at t from the moves file, or None when the row has no block for them (the
- 329: `stills` 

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

## coplifting-people.txt (5 people; a note on a person changes their lines)
- 6: manager (The Greggs assistant manager (Sam's brief: white, , straw-coloured straight hair, willowy, professional,): body: , shoulders , head x , neck , hem , build woman, arms , legs , woman; skin: hair: pony, , cut pony_low_ ; face: jaw_wide --, chin_long +, face_wide -, eye_size , eye_open , lip_low +, mouth_wide -; eyes: lips: brows: , width , thick ; lashes; rest smile: ; outfit: jumper , shirt , no tie, trousers , shoes ; extras: polo, badge
- 18: employee (The Greggs employee (Sam's brief: , black, female, stressed in the background making coffees, taking): body: , shoulders , head x , neck , hem , build woman, arms , legs , woman; skin: hair: bun, , cut braid_bun_ ; face: jaw_wide -, chin_long -, eye_size , eye_open , lip_low ++, lip_top +, nose_wide +; eyes: lips: brows: , width , thick ; lashes; soft; rest smile: ; outfit: jumper , shirt , no tie, trousers , shoes ; extras: polo
- 30: officer (Officer (Sam's brief: male, thirties, white, a bit rotund and thick set; evasive). A response officer:): body: , shoulders , head x , neck , hem , build stout, arms , legs , man; skin: hair: crop, ; beard: stubble , colour ; face: jaw_wide ++, face_wide ++, chin_long -, eye_size , nose_wide +, lip_low +; eyes: lips: brows: , width , thick ; rest smile: ; outfit: jumper , shirt , no tie, trousers , shoes ; extras: police
- 42: officer (Officer (Sam's brief: male, thirties, Middle Eastern, bearded; also evasive). The same uniform.): body: , shoulders , head x , neck , hem , build man, arms , legs , man; skin: hair: short, ; beard: boxed ; face: chin_long +, nose_long ++, jaw_wide +, eye_size ; eyes: lips: brows: , width , thick ; rest smile: ; outfit: jumper , shirt , no tie, trousers , shoes ; extras: police
- 52: robber (The robber (Sam's brief: male, fifties, pale skin, creased lines on his face (years on the street,): body: , shoulders , head x , neck , hem , build man, arms , legs , man; skin: hair: crop, ; beard: stubble , colour ; creased: ; face: jaw_wide -, chin_long +, face_wide -, eye_size , nose_long +, lip_low -; eyes: lips: brows: , width , thick ; rest smile: ; outfit: jumper , shirt , no tie, trousers , shoes ; extras: hoodie

## coplifting-places.txt (44 pieces; a note on a place changes its line: open that line)
### plan
- 16: plan room (the shop)
- 17: the floor tiles
- 18: the ceiling tiles
- 19: the shop front
- 20: logo (the Greggs sign over the window, inside)
- 21: the wood slats on the seating wall
- 22: chiller (the product fridge)
- 23: table by the window
- 24: its chair, window side
- 25: its chair, room side
- 26: table by the wall
- 27: its chair, front side
- 28: its chair, back side
- 29: the middle table
- 30: its chair, front side
- 31: its chair, back side
- 32: display counter (the left display case)
- 33: display counter (the low middle case)
- 34: display counter (the right display case)
- 35: the till
- 36: the back counter
- 37: the holding oven
- 38: coffee machine one
- 39: coffee machine two
- 40: slats (the wood back wall over the back counter)
- 41: solid (a stack of paper cups)
- 42: solid (a second stack of cups)
- 43: solid (the milk jug)
- 44: the coffee shelf and slogan
- 45: logo (the Greggs sign on the back wall)
- 46: menu screen one
- 47: menu screen two
- 48: menu screen three
- 49: ceiling dome (CCTV over the oven)
- 50: ceiling dome (CCTV over the coffee)
- 51: ceiling dome (downlight over the back counter)
- 52: ceiling dome (downlight, back left)
- 53: ceiling dome (CCTV over the till)
- 54: ceiling dome (CCTV over the fridge)
- 55: ceiling dome (CCTV by the door)
- 56: ceiling dome (downlight over the tables)
- 57: ceiling dome (downlight, middle)
- 58: ceiling dome (downlight, front)
- 59: ceiling dome (downlight over the queue)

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

(The shared code this film uses, 370 files, is mapped in story/coplifting-page-shared.md: show and find search it too; do not read it whole.)
