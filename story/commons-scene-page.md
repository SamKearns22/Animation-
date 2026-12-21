# commons-scene: the page a notes round reads (python3 source/page.py commons-scene; regenerate after any edit)

Read this, then only the lines a note points to (`page.py FILM find "note words"`).


## commons_scene.py (879 lines)
- 26: HERE (data)
- 27: ROOT (data)
- 35: FPS (data)
- 36: DATA (data)
- 37: TOL (data)
- 40: BOX_STAND (data)
- 41: CHAIR (data)
- 44: SHOTS (data)
- 62: `start` 
- 66: `secs` 
- 70: `shot_at` 
- 77: T_KB_UP (data)
- 78: T_KB_DOWN (data)
- 82: `_front` 
- 86: `named_seats` {seat: cast name}: the leaders' own front-bench places nearest their boxes, their front benches beside them as
- 102: `seat_of` 
- 106: LEADER_SEAT (data)
- 107: BACKBENCHER_SEAT (data)
- 110: `_seat_near` 
- 115: `standing_mps` 
- 119: `focus` (x, z) of whoever speaks: heads turn there.
- 131: `empty_seats` Seats with nobody on them in shot i (their people are standing, or drawn moving).
- 148: _CAST (data)
- 151: `cast` Every seated person's spec: the named cast and the crowd (story/commons-people.txt), installed once.
- 175: P_ (data)
- 176: FRAMING (data)
- 189: STANDING_FRAME (data)
- 192: `shot_cam` Shot i's camera. The three framed as Sam's passed box test v4 (cameras 3, 9 and 4) size the box speaker as
- 200: `_shot_cam` 
- 229: `cam_of` 
- 233: `_zdraw` 
- 244: `_room_parts` 
- 249: `_over` src (RGBA) laid over rgb where mask m, by its own alpha.
- 255: `_knee` 
- 260: `build_plate` Shot i's still background: rgb, depth z (everything), znt (depth ignoring the Table: a box speaker's hands lie
- 317: _PLATE (data)
- 320: `plate` Shot i's plate, from memory (the last one used), the saved file, or drawn now.
- 328: `_plate` 
- 340: `_sm` 
- 345: `words` 
- 354: `fd_` 
- 358: `place_standing` (foot x, neck y, scale, yaw) standing at (x, z) on a floor yfloor m up (commons_box.place's way).
- 373: `class BoxSpeaker` A leader at their despatch box. side GOV or OPP. script: dict of timed beats on the scene clock:
- 487: T_SPK_UP (data)
- 488: T_SPK_STAND (data)
- 489: T_SPK_REWIND (data)
- 492: `class Speaker` The Speaker in his chair (gown.chair_moves: the gown test's passed moves, the cloth worked out once over the
- 636: `class SeatedTalker` Someone on their bench who talks (the PM heckling from his seat): the crowd's seated pose (commons_crowd),
- 669: `class StandingMP` A backbencher or party leader standing up at their own seat to speak: on their feet in front of the bench,
- 728: `_share_keys` 
- 740: `_pm` 
- 754: `_kb` 
- 766: _ACT (data)
- 767: _KIT (data)
- 770: `actors` 
- 784: `compose` The plate with everyone who moves at g laid in, each hidden by whatever the plate holds nearer.
- 818: `frame` 
- 832: `still` 
- 838: `_render` 
- 845: `animatic` Every shot (or only `shots`), 12 drawings a second, drawn by `workers` processes; PROGRESS lines (Sam, 20 Dec:

(The shared code this film uses, 462 files, is mapped in story/commons-scene-page-shared.md: show and find search it too; do not read it whole.)
