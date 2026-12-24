# commons: the page a notes round reads (python3 source/page.py commons; regenerate after any edit)

Read this, then only the lines a note points to (`page.py FILM find "note words"`).


## commons_box.py (231 lines)
- 28: HERE (data)
- 33: CAM (data)
- 34: STAND (data)
- 36: FACING (data)
- 38: PAN (data)
- 40: FPS (data)
- 41: SECS (data)
- 42: _C (data)
- 45: `_pm` 
- 55: `cam` 
- 62: `place` (foot x, neck y, scale, yaw) for him standing at STAND through camera cm.
- 76: `box_top` The government box's top (m): (x west edge, x east edge, y, z south, z north).
- 84: `box_px` Where the camera draws each hand's resting place on the box's top: `along` m in from its west (his) edge,
- 93: `table_layer` 
- 101: `room` 
- 109: `_sm` 
- 114: `_lerp` 
- 118: READ_NOD (data)
- 123: `beats` The shares of each move at time t (each 0..1, eased): read (head down), over (looking over his glasses),
- 133: `moves` (pose, sp drawn at t, (x, y, s, yaw)). Both palms are landed on the drawn box first (views.hands_onto, so they
- 165: `FLAT_CAM` 
- 170: `frame` 
- 183: `_render` 
- 190: `clip` The clip, drawn by `workers` processes side by side (each drawing stands alone).
- 206: `_clip_one_process` 

## commons_cast.py (126 lines)
- 20: HERE (data)
- 21: ROOT (data)
- 23: SRC (data)
- 24: PEOPLE (data)
- 25: ORDER (data)
- 26: FACE (data)
- 27: SHOWN (data)
- 30: FINISHED (data)
- 31: PICKS (data)
- 34: `face` 
- 38: `cast` The people file's front bench with facepick's head `variant` (the finished two from their picks).
- 53: `tile` Head and shoulders as the film draws them, with the paper look (rule S7).
- 66: `photos` 
- 73: `sheet` 
- 107: `file_pick` The face tool's chosen head into references/faces/NAME/pick, 'picked' set.

## commons_crowd.py (86 lines)
- 18: HERE (data)
- 23: PITCH (data)
- 26: `seats` 
- 40: `put_on_bench` 
- 56: `full` 

## commons_set.py (992 lines)
- 35: HERE (data)
- 38: B (data)
- 43: SPEC (data)
- 64: RED_LINE (data)
- 68: TABLE_TOP (data)
- 72: WHITE (data)
- 73: SHADOW (data)
- 76: `_q` An axis box's corners helper: returns obox args for a box between the given planes.
- 81: `box` 
- 86: `quad` 
- 91: `_segments` 
- 97: `bench_rows` Five stepped rows each side (only: a set of (side, row) to build just those). Each row: a platform (its riser 
- 144: `_buttons_side` 
- 148: `_tufts` The buttoned leather: a row of vertical seams down the back's front, every 0.5 m.
- 158: `table_parts` 
- 228: `rod` A round rod lying west-east (the Mace's staff and knops): the outline of its two end rings, filled, with a
- 246: `mace_parts` The Mace on its brackets at the table's door end, its crown to the WEST (towards the government benches, the
- 277: `_bands` 
- 284: `_arches_z` Gothic arched panels carved on a face standing across the room (constant z).
- 300: `_arches_x` Tall gothic arched panels carved along a side wall (constant x), each `w` wide.
- 320: `_P3` A point on a flat face: axis 'x' is a face standing at x = c (u runs along z); 'z' at z = c (u along x).
- 325: `_tracery` Gothic tracery carved on a flat face: n bays, each a dark recess under an equilateral pointed arch, split by
- 358: `_slats` An open balustrade: thin upright slats every `gap` (the gallery fronts' top band).
- 367: `_both` 
- 374: `finial` A carved oak crown on a post top (the bench ends in camera 1): a collar, a bulb and four points.
- 387: `bench_end_posts` At each end of every bench segment, the oak end post rises above the back rail and carries a carved crown.
- 408: `table_dressing` 
- 432: `bench_papers` Order papers left on the benches: a few white sheets on the seats and on the back rails (fixed, not random).
- 448: `canopy_parts` The Speaker's canopy: two carved posts with pinnacles, a deep hood with tracery on the face the room sees, a
- 479: `gallery_dressing` The gallery fronts' clock and the small screens Parliament TV shows hanging from them (camera 2's top).
- 502: `_hands` 
- 509: `_screen_text` 
- 517: `_frieze` A carved band under the gallery: a row of small blocks.
- 527: `speaker_parts` 
- 550: `_royal_arms` 
- 566: `shell_parts` 
- 628: _PARTS (data)
- 631: `parts` 
- 639: `class TVCam` The same lens maths as the film's camera, on a 1920 x 1080 picture (for lining up with the TV stills).
- 651: `cam_from` v = (x, y, z, yaw deg, pitch deg, focal): yaw 0 looks north, 90 east; pitch negative looks down.
- 660: CAMS (data)
- 677: `tv_cam` 
- 682: `film_cam` The camera as the vertical film (1080 x 1920) sees it: the same place, aim and picture height as the still (th
- 692: `draw` 
- 701: `_P` 
- 725: `_line` A line in the room (two points) for points picked anywhere along it.
- 744: `W_` 
- 748: LANDMARKS (data)
- 751: `_load_landmarks` 
- 758: `_residuals` 
- 776: `solve` 
- 795: `outline` The room's edges drawn as thin lines over a picture (for lining up).
- 810: `lineup` 
- 837: `sheet` 
- 853: ROOM_KEYS (data)
- 855: RANGE (data)
- 857: CAM_Z (data)
- 858: CAM_LO (data)
- 859: CAM_HI (data)
- 864: `solve_room` Solve the room's free sizes (ROOM_KEYS) and the given cameras together, so the stills agree.
- 890: HEAD (data)
- 893: `solve_close` A close shot: the camera stands where Parliament's camera for it stands (on the gallery front or the floor);
- 913: HAND_CAMS (data)
- 916: `solve_all` 
- 929: `sam_sheet` For Sam: each camera's TV still (top) over the empty chamber through the same camera in the film's vertical
- 953: PIECES (data)
- 963: `piece_sheet` Each new piece alone through a near camera, at phone size (the film frame scaled to 270 wide) and full size.

## commons-people.txt (11 people; a note on a person changes their lines)
- 6: mps (Member of Parliament (a crowd: member i fills a bench seat; dress from the Dec stills: dark suits, white or): crowd: mps; mix: london; hats: ; body: , head x ; outfit ( i+s): suit, shirt white, tie , shoes ; suit, shirt white, tie , shoes ; suit, shirt , tie , shoes ; suit, shirt white, tie , shoes ; suit, shirt white, tie , shoes ; suit, shirt , tie , shoes ; eyes: brows: darker hair ; + i; hair (i s): short; side; bob; crop; bald; receding; long; short; side; pony; face (i s): face_wide , jaw_wide ; face_wide , chin_long ; ; jaw_wide ; face_wide ; face_wide ; face_wide , jaw_wide ; jaw_wide ; hair (i s): ; ; ; ; ; ; ; ; hair colour (i+s): ; ; ; ; ; ; ; skin (i): pale; pink; pale; olive; brown; pale; pink; jacket ( i+s): navy; charcoal; ; ; ; navy; ; trousers (i): darker jacket ; body (i): shoulders ; shoulders ; shoulders ; taller ( i+s): ; ; ; when hair bob; pony; long: body: , shoulders , head x outfit: suit, shirt , no tie jacket (i): ; navy; ; ; ; ; ; when hair bald: hair colour:
- 28: burnham (Andy Burnham, the Prime Minister, at the government despatch box: black suit, light blue shirt, dark red): head: house burnham, hair swept, look detail; outfit: suit , shirt , tie ; body: , man
- 34: healey (John Healey, Chancellor, beside the PM on his door-end side: navy suit, white shirt, bright red tie; bald on): head: house healey, hair bald, look detail; house: cut cm_healey; hair colour: ; outfit: suit , shirt white, tie ; body: , man
- 42: haigh (Louise Haigh, First Secretary of State, the PM's Speaker-end side: red jacket, black top; auburn hair to the): head: house haigh, hair long, look detail; house: cut cm_haigh, lashes , brow_taper ; hair colour: ; outfit: suit , shirt , no tie; body: , woman, shoulders
- 50: rayner (Angela Rayner, Housing Secretary, next along: white suit, cream blouse; long copper-red hair with a straight): head: house rayner, hair long, look detail; house: cut cm_rayner, lashes , brow_taper ; hair colour: ; skin: ; lips: ; outfit: suit , shirt , no tie; body: , woman, shoulders
- 61: mahmood (Shabana Mahmood, Home Secretary, next along: black jacket, purple top; long black hair parted near the): head: house mahmood, hair long, look detail; house: cut cm_mahmood, lashes , brow_taper ; hair colour: ; outfit: suit , shirt , no tie; body: , woman, shoulders
- 69: powell (Lucy Powell, Education Secretary, fourth along (likely: chat ): brown jacket; dark brown bob to the jaw,): head: house powell, hair long, look detail; house: cut cm_powell, lashes , brow_thick , brow_taper ; brows: ; hair colour: ; outfit: suit , shirt , no tie; skin: ; body: , woman, shoulders
- 79: badenoch (Kemi Badenoch, Leader of the Opposition, at the opposition despatch box: rust-red suit, cream blouse;): head: house badenoch, hair braids, look detail; house: cut braid_bun; hair colour: ; outfit: suit , shirt , no tie; body: , woman, build straight, shoulders
- 87: burghart (Alex Burghart, deputy leader of the Opposition, on Badenoch's Speaker-end side: navy suit, white shirt,): head: house burghart, hair back, look detail; house: cut side_part; hair colour: ; outfit: suit , shirt white, tie ; body: , man
- 95: trott (Laura Trott, Shadow Education Secretary, on Badenoch's door-end side: a purple dress with a pale pink swirl;): head: house trott, hair long, look detail; house: cut cm_trott, lashes , brow_thick , brow_taper ; hair colour: ; outfit: dress ; body: , woman, shoulders
- 103: speaker (Sir Lindsay Hoyle, the Speaker, in the big green chair: grey hair parted to the side, glasses low on the): head: house hoyle, hair back, look detail; house: cut side_part; hair colour: ; outfit: suit , shirt white, tie ; body: , man

(The shared code this film uses, 449 files, is mapped in story/commons-page-shared.md: show and find search it too; do not read it whole.)
