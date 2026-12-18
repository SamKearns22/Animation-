# commons: the page a notes round reads (python3 source/page.py commons; regenerate after any edit)

Read this, then only the lines a note points to (`page.py FILM find "note words"`).


## commons_set.py (955 lines)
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
- 97: `bench_rows` Five stepped rows each side. Each row: a platform (its riser faces the floor), a green leather seat, a green
- 140: `_buttons_side` 
- 144: `_tufts` The buttoned leather: a row of vertical seams down the back's front, every 0.5 m.
- 154: `table_parts` 
- 218: `rod` A round rod lying west-east (the Mace's staff and knops): the outline of its two end rings, filled, with a
- 236: `mace_parts` The Mace on its brackets at the table's door end, its crown to the WEST (towards the government benches, the
- 257: `_bands` 
- 264: `_arches_z` Gothic arched panels carved on a face standing across the room (constant z).
- 280: `_arches_x` Tall gothic arched panels carved along a side wall (constant x), each `w` wide.
- 300: `_P3` A point on a flat face: axis 'x' is a face standing at x = c (u runs along z); 'z' at z = c (u along x).
- 305: `_tracery` Gothic tracery carved on a flat face: n bays, each a dark recess under an equilateral pointed arch, split by
- 333: `_slats` An open balustrade: thin upright slats every `gap` (the gallery fronts' top band).
- 342: `_both` 
- 349: `finial` A carved oak crown on a post top (the bench ends in camera 1): a collar, a bulb and four points.
- 362: `bench_end_posts` At each end of every bench segment, the oak end post rises above the back rail and carries a carved crown.
- 381: `table_dressing` 
- 405: `bench_papers` Order papers left on the benches: a few white sheets on the seats and on the back rails (fixed, not random).
- 419: `canopy_parts` The Speaker's canopy: two carved posts with pinnacles, a deep hood with tracery on the face the room sees, a
- 447: `gallery_dressing` The gallery fronts' clock and the small screens Parliament TV shows hanging from them (camera 2's top).
- 470: `_hands` 
- 477: `_screen_text` 
- 485: `_frieze` A carved band under the gallery: a row of small blocks.
- 495: `speaker_parts` 
- 517: `_royal_arms` 
- 533: `shell_parts` 
- 591: _PARTS (data)
- 594: `parts` 
- 602: `class TVCam` The same lens maths as the film's camera, on a 1920 x 1080 picture (for lining up with the TV stills).
- 614: `cam_from` v = (x, y, z, yaw deg, pitch deg, focal): yaw 0 looks north, 90 east; pitch negative looks down.
- 623: CAMS (data)
- 640: `tv_cam` 
- 645: `film_cam` The camera as the vertical film (1080 x 1920) sees it: the same place, aim and picture height as the still (th
- 655: `draw` 
- 664: `_P` 
- 688: `_line` A line in the room (two points) for points picked anywhere along it.
- 707: `W_` 
- 711: LANDMARKS (data)
- 714: `_load_landmarks` 
- 721: `_residuals` 
- 739: `solve` 
- 758: `outline` The room's edges drawn as thin lines over a picture (for lining up).
- 773: `lineup` 
- 800: `sheet` 
- 816: ROOM_KEYS (data)
- 818: RANGE (data)
- 820: CAM_Z (data)
- 821: CAM_LO (data)
- 822: CAM_HI (data)
- 827: `solve_room` Solve the room's free sizes (ROOM_KEYS) and the given cameras together, so the stills agree.
- 853: HEAD (data)
- 856: `solve_close` A close shot: the camera stands where Parliament's camera for it stands (on the gallery front or the floor);
- 876: HAND_CAMS (data)
- 879: `solve_all` 
- 892: `sam_sheet` For Sam: each camera's TV still (top) over the empty chamber through the same camera in the film's vertical
- 916: PIECES (data)
- 926: `piece_sheet` Each new piece alone through a near camera, at phone size (the film frame scaled to 270 wide) and full size.

(The shared code this film uses, 389 files, is mapped in story/commons-page-shared.md: show and find search it too; do not read it whole.)
