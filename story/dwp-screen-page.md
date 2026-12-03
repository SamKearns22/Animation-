# dwp-screen: the page a notes round reads (python3 source/page.py dwp-screen; regenerate after any edit)

Read this, then only the lines a note points to (`page.py FILM find "note words"`).


## dwp_screen.py (560 lines)
- 24: HERE (data)
- 30: INK (data)
- 31: SKIN (data)
- 32: SHOE (data)
- 33: SHIRT (data)
- 34: TROUSERS (data)
- 35: BEZEL (data)
- 36: LID_BACK (data)
- 37: LID_EDGE (data)
- 38: GOV_BLUE (data)
- 39: FONT (data)
- 43: INSET (data)
- 44: PIVOT (data)
- 45: F (data)
- 49: `_font` 
- 53: `_wrap` 
- 65: `_crown` The GOV.UK crown, simplified: a band, five points with balls, a cross on top.
- 82: _PAGE (data)
- 85: `page` The page as Sam's photos show it: browser bar, the black GOV.UK header with 'Universal Credit', the blue line,
- 148: `_rot_lid` A point of the lid (or anything fixed to it: the arms) after the lean about the bottom edge.
- 156: `_view` (x, y, z) in the character's frame (z out of the screen) to picture (X, Y) and depth (+ = nearer us).
- 166: `_elev` 
- 171: `_flat` _view without perspective.
- 178: `_hull` 
- 194: `_perspective_coeffs` PIL's PERSPECTIVE data mapping the picture quad dst back onto the page quad src.
- 205: `_pose_down` 
- 209: `_pose_open` 
- 213: `_pose_up` 
- 217: `_pose_hips` 
- 222: LEAN (data)
- 224: `_pose_lap` 
- 228: `_pose_chest` 
- 232: `_pose_note` 
- 239: `_seat_sp` Sam, 2 Dec: "Just take the legs you've built already before for a male character. Spray them this colour. And
- 249: SEAT_SP (data)
- 251: _JOINTS (data)
- 254: `seated_joints` 
- 267: LAP (data)
- 268: SEAT_H (data)
- 269: FRONT_POSES (data)
- 271: POSES (data)
- 275: `class Cam` Character units to sheet pixels: (ox, oy) is where the character's (0, PIVOT) lands, k the scale.
- 287: `class Rig` 
- 478: `sheet` 
- 510: `_blend` 
- 516: `talk_test` A silent movement test (540 x 960, drawn on 12s like the films): it talks by rocking in on each burst of
- 546: `seated_test` The screen seated on a plain seat block, turned so the page reads (the two-shot's risk: side-on it is a stick)

(The shared code this film uses, 377 files, is mapped in story/dwp-screen-page-shared.md: show and find search it too; do not read it whole.)
