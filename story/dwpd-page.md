# dwpd: the page a notes round reads (python3 source/page.py dwpd; regenerate after any edit)

Read this, then only the lines a note points to (`page.py FILM find "note words"`).


## dwpd.py (195 lines)
- 19: HERE (data)
- 25: FILM (data)
- 26: PLAN (data)
- 27: THREE_QUARTER_OK (data)
- 28: U (data)
- 29: _S (data)
- 32: SCRIPT (data)
- 50: `_clock` 
- 60: LINES (data)
- 62: _L (data)
- 63: DROP (data)
- 64: DUR (data)
- 65: SHOTS (data)
- 70: SHOT_CAM (data)
- 72: SHOT_CAST (data)
- 73: T (data)
- 77: `shot_at` 
- 85: `_setup` 
- 95: COACH_SEAT (data)
- 98: `_coach_frame` Her forward and right in the plan (unit vectors) from her facing.
- 105: `_body` A plan point (x, z) in metres to her body frame (units across to her right, units forward).
- 112: `coach_j` Seated on her chair, forearms on the desk top, hands on the keyboard (the sitting kit's arm_rest: hand and
- 139: `cam_of` 
- 145: `_screen` 
- 155: `_coach` 
- 167: `frame` 
- 185: `picture` the board and the critique ask a film for its frame by this name: the shot's own camera (SHOT_CAM)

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

(The shared code this film uses, 329 files, is mapped in story/dwpd-page-shared.md: show and find search it too; do not read it whole.)
