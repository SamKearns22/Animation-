# dwpd: the page a notes round reads (python3 source/page.py dwpd; regenerate after any edit)

Read this, then only the lines a note points to (`page.py FILM find "note words"`).


## dwpd.py (540 lines)
- 19: HERE (data)
- 25: FILM (data)
- 26: PLAN (data)
- 27: THREE_QUARTER_OK (data)
- 28: U (data)
- 29: _S (data)
- 36: SOUNDS (data)
- 37: SR (data)
- 38: KEYS (data)
- 39: SCRIPT (data)
- 59: GAP (data)
- 61: DROP_AFTER (data)
- 64: `_clock` 
- 74: LINES (data)
- 76: _L (data)
- 77: DROP (data)
- 78: DUR (data)
- 81: `_cut` The cut between line a and the next line b: just before b's first sound (at most 0.2 s after a ends).
- 86: _C (data)
- 89: _ORDER (data)
- 90: SHOTS (data)
- 91: SHOT_CAM (data)
- 93: SHOT_CAST (data)
- 94: T (data)
- 98: `shot_at` 
- 106: `_setup` 
- 116: COACH_SEAT (data)
- 119: `_coach_frame` Her forward and right in the plan (unit vectors) from her facing.
- 126: `_body` A plan point (x, z) in metres to her body frame (units across to her right, units forward).
- 136: TYPE_FROM_WORD (data)
- 137: TO_KEYS (data)
- 138: BURST_12 (data)
- 141: `_typing_at` Is she typing at t (both hands on the keys, tapping)?
- 151: `coach_j` Seated on her chair, forearms on the desk top, hands on the keyboard (the sitting kit's arm_rest: hand and
- 192: FPS (data)
- 193: COACH_FACE (data)
- 194: GOV_LOOK (data)
- 197: `_coach_face` 
- 219: `coach_sp` Her build with the face for t: the bored face, lips, blinks, head life, the one look on "Mr .Gov".
- 241: `cam_of` 
- 250: `word_at` When a word of a line is said: the moment Sam says it on his take (line 1: the draft clock's even spread).
- 258: SCREEN_ROWS (data)
- 272: ROCK_HZ (data)
- 273: SAG (data)
- 274: ARM_MOVE (data)
- 277: VIA (data)
- 282: RISE_LEAN (data)
- 283: NOTE_ROCK (data)
- 284: TAKE_LEAN (data)
- 285: RISE_TWIST (data)
- 289: `_note_times` 
- 296: RELEASE (data)
- 297: SIT (data)
- 300: `_move` 
- 307: `_ease` 
- 312: `_keys` The lean's base keys (arrive time, degrees, seconds to get there) and the arm keys (arrive, left, right,
- 351: `_rock` 
- 359: `screen_state` What the screen does at t: lean (degrees, + towards her), left and right arm (a pose or a move between two).
- 387: SCREEN_SCALE (data)
- 392: SCALE_IN (data)
- 395: `screen_rig` The screen's Rig and its picture camera for this shot camera at t (drawing and the check use this one).
- 412: `_screen` 
- 417: `_coach` 
- 430: `frame` 
- 456: `picture` the board and the critique ask a film for its frame by this name: the shot's own camera (SHOT_CAM)
- 465: TYPING (data)
- 466: TYPING_UNDER (data)
- 467: TYPING_LUFS (data)
- 468: TYPING_LAG (data)
- 469: VOICE_OVER_BED_DB (data)
- 472: `soundtrack` 
- 502: `look_checks` Build-stage looks (chat 8, Sam's two notes of 3 Dec: the hand check's seam and the legs' painted gap were

## dwpd_note.py (213 lines)
- 38: DROOP (data)
- 39: PAPER (data)
- 40: WRITING (data)
- 41: LAP_AT (data)
- 44: `unit` 
- 50: `her_dir` Her direction in the screen's character frame (x across, z forward), level.
- 59: `lap_quad` The note lying on his lap (character frame): its long side forward along the thighs.
- 72: THIGH_HALF (data)
- 75: `held_quad` The note in his two hands (character frame): its near corners at the hands, out towards her and drooping.
- 91: `blend_quads` 
- 96: `draw_px` The sheet as a picture quad (near-left, near-right, far-right, far-left): paper, ink edge, and a few lines of
- 118: `rig_px` A character-frame quad to picture points by the screen's own projection.
- 125: DESK_AT (data)
- 126: FINGER (data)
- 129: `desk_quad_world` The note lying on the desk, its long side across the desk (towards her side), near edge towards him.
- 143: `_world_to_char` A world point to the screen's character frame, placed so the screen's own (flat) projection draws it where the
- 162: `_uses` 
- 166: `set_pick` The far hand's reach to the note on the desk (dwp_screen.PICK), solved so the drawn hand covers the note's
- 182: `_m_per_unit` 
- 187: `state` ('desk' | 'hook' | None, the note's picture quad) at t.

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
- 1: coach (The work coach (Sam, Nov: middle-aged white woman, jobsworth, bored and disengaged, going rote through the script, barely acknowledging the person in front of her). Invented. About (Sam, Dec: "make her sort of mid s"): a glossy brown bob, a plain office blouse under a navy jumper, a lanyard.): body: , shoulders , head x , neck , hem , build woman, arms , legs , woman; skin: hair: bob, ; face: jaw_wide -, chin_long -, eye_size , eye_open , lip_low +, brow_high -, mouth_wide -; eyes: lips: brows: , width , thick ; lashes: lid; soft; rest smile: ; outfit: jumper , shirt , no tie, open collar, trousers , shoes ; extras: lanyard

(The shared code this film uses, 328 files, is mapped in story/dwpd-page-shared.md: show and find search it too; do not read it whole.)
