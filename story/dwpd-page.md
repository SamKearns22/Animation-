# dwpd: the page a notes round reads (python3 source/page.py dwpd; regenerate after any edit)

Read this, then only the lines a note points to (`page.py FILM find "note words"`).


## dwpd.py (504 lines)
- 19: HERE (data)
- 25: FILM (data)
- 26: PLAN (data)
- 27: THREE_QUARTER_OK (data)
- 28: U (data)
- 29: _S (data)
- 35: SOUNDS (data)
- 36: SR (data)
- 37: KEYS (data)
- 38: SCRIPT (data)
- 58: GAP (data)
- 60: DROP_AFTER (data)
- 63: `_merge` Speech-to-text hears "Alright" as two words ("All", "right"): joined, as the captions spell it.
- 74: `_voices` {key: (voice, [(start, end, word)] from the line's first sound)} for every line with a take.
- 93: `_clock` 
- 118: LINES (data)
- 120: _L (data)
- 121: DROP (data)
- 122: DUR (data)
- 125: `_cut` The cut between line a and the next line b: just before b's first sound (at most 0.2 s after a ends).
- 130: _C (data)
- 133: _ORDER (data)
- 134: SHOTS (data)
- 135: SHOT_CAM (data)
- 137: SHOT_CAST (data)
- 138: T (data)
- 142: `shot_at` 
- 150: `_setup` 
- 160: COACH_SEAT (data)
- 163: `_coach_frame` Her forward and right in the plan (unit vectors) from her facing.
- 170: `_body` A plan point (x, z) in metres to her body frame (units across to her right, units forward).
- 180: TYPE_FROM_WORD (data)
- 181: TO_KEYS (data)
- 182: BURST_12 (data)
- 185: `_typing_at` Is she typing at t (both hands on the keys, tapping)?
- 195: `coach_j` Seated on her chair, forearms on the desk top, hands on the keyboard (the sitting kit's arm_rest: hand and
- 232: FPS (data)
- 233: COACH_FACE (data)
- 234: GOV_LOOK (data)
- 237: `_coach_face` 
- 259: `coach_sp` Her build with the face for t: the bored face, lips, blinks, head life, the one look on "Mr .Gov".
- 281: `cam_of` 
- 288: `word_at` When a word of a line is said: the moment Sam says it on his take (line 1: the draft clock's even spread).
- 296: SCREEN_ROWS (data)
- 309: ROCK_HZ (data)
- 310: SAG (data)
- 311: ARM_MOVE (data)
- 314: VIA (data)
- 317: `_move` 
- 324: `_ease` 
- 329: `_keys` The lean's base keys (arrive time, degrees, seconds to get there) and the arm keys (arrive, left, right,
- 363: `_rock` 
- 371: `screen_state` What the screen does at t: lean (degrees, + towards her), left and right arm (a pose or a move between two).
- 398: `screen_rig` The screen's Rig and its picture camera for this shot camera at t (drawing and the check use this one).
- 410: `_screen` 
- 415: `_coach` 
- 428: `frame` 
- 446: `picture` the board and the critique ask a film for its frame by this name: the shot's own camera (SHOT_CAM)
- 455: TYPING (data)
- 456: TYPING_UNDER (data)
- 457: TYPING_LUFS (data)
- 458: TYPING_LAG (data)
- 459: VOICE_OVER_BED_DB (data)
- 462: `soundtrack` 

## dwpd_plan.py (110 lines)
- 16: CEIL (data)
- 17: ROOMS (data)
- 18: OPENINGS (data)
- 24: LOOKS (data)
- 27: DESK (data)
- 28: DESK_FACING (data)
- 34: `desk_pt` A point on the desk's plan: `along` its length towards the near (free) end, `across` towards her side.
- 43: `coach_pt` A point `forward` metres in front of the coach's hips and `right` to her right.
- 51: THINGS (data)
- 74: PEOPLE (data)
- 80: TWO (data)
- 85: `_single` A camera `dist` metres out from someone at `at`, on the bearing `bearing` (degrees), at height y.
- 98: COACH_ONE (data)
- 100: SCREEN_ONE (data)
- 102: SCREEN_CLOSE (data)
- 104: CAMS (data)
- 107: SHOT_MARKS (data)
- 108: THREE_QUARTER_OK (data)
- 110: GROUPS (data)

## dwpd_set.py (288 lines)
- 20: HERE (data)
- 26: GREY_TOP (data)
- 27: GREY_EDGE (data)
- 28: PANEL (data)
- 29: HOLE (data)
- 30: CHROME (data)
- 31: CARPET (data)
- 32: CARPET_B (data)
- 33: WALL (data)
- 34: CEIL (data)
- 35: LIGHT (data)
- 36: BLUE (data)
- 37: BLUE_TOP (data)
- 38: BLACK (data)
- 39: GREEN (data)
- 42: `_rot` 
- 47: `_at` A point in a thing's own frame (x across it, z the way it faces) to the plan.
- 55: `room` 
- 96: `_window` A window with vertical blinds half open: slats with the car park's trees in the gaps (rule 2).
- 117: `_notice` The Jobcentre Plus sign and a noticeboard on the north wall (Jobcentre detailing, Sam 2 Dec).
- 130: `_east_wall` Behind her in her single: a staff door, a Universal Credit poster and a water cooler (Jobcentre detailing).
- 147: `_text` 
- 163: `_back_desks` The next desk along, with its blue chair (photo 1: the row of desks going back).
- 171: `desk_parts` 
- 192: `draw_desk` The desk's parts under the top first (sorted among themselves), the top last: every camera here is above
- 201: `_holes` Rows of round holes over the panel's face (photo 2).
- 216: `chair_parts` A blue cantilever chair (photos 01-02): seat, back, chrome tube frame.
- 235: `on_desk` 
- 260: `_mon` 
- 265: `divider` The frosted glass divider in its aluminium frame: the room shows through, softened (drawn on a layer).
- 285: `bin_parts` 

## dwpd-people.txt (1 people; a note on a person changes their lines)
- 1: coach (The work coach (Sam, Nov: middle-aged white woman, jobsworth, bored and disengaged, going rote through the script, barely acknowledging the person in front of her). Invented. About (Sam, Dec: "make her sort of mid s"): a glossy brown bob, a plain office blouse under a navy jumper, a lanyard.): body: , shoulders , head x , neck , hem , build woman, arms , legs , woman; skin: hair: bob, ; face: jaw_wide -, chin_long -, eye_size , eye_open , lip_low +, brow_high -, mouth_wide -; eyes: lips: brows: , width , thick ; lashes; soft; rest smile: ; outfit: jumper , shirt , no tie, open collar, trousers , shoes ; extras: lanyard

(The shared code this film uses, 327 files, is mapped in story/dwpd-page-shared.md: show and find search it too; do not read it whole.)
