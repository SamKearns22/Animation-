# dumbsday: the page a notes round reads (python3 source/page.py dumbsday; regenerate after any edit)

Read this, then only the lines a note points to (`page.py FILM find "note words"`).


## dumbsday.py (1099 lines)
- 57: HERE (data)
- 76: NAME (data)
- 77: HAS (data)
- 78: TITLE (data)
- 79: TITLE_AT (data)
- 81: CAST (data)
- 82: HEROES_ALL (data)
- 83: LOOKS_AT (data)
- 84: FAMOUS (data)
- 86: CUT_RESTS_OK (data)
- 89: LINES (data)
- 115: SHOT_CAMS (data)
- 119: `_take_len` 
- 131: `shot_layout` Each line's start and end and each shot's span, from the takes' lengths (frame-rounded cuts).
- 147: SHOTS (data)
- 152: BENCHMARK (data)
- 166: SHOT_CAST (data)
- 171: DUR (data)
- 172: THUMP (data)
- 173: HOOK (data)
- 174: SUBS_IN_PICTURE (data)
- 175: PIECE_FIX (data)
- 176: KEEP_CLEAR (data)
- 177: PROP_SIZES (data)
- 178: OUTFIT (data)
- 179: HEIGHTS (data)
- 181: ALLOWED_CONTACTS (data)
- 184: HANDS_OK (data)
- 185: ALLOWED_POPS (data)
- 186: SET_EXCLUDE (data)
- 187: TOUCHES (data)
- 188: FREE_MOVES (data)
- 189: RESTS (data)
- 190: SOUND_SOURCES (data)
- 196: EFFECTS (data)
- 197: JOKE_PROPS (data)
- 198: ORDER_SWAPS (data)
- 205: NECK_Y (data)
- 206: PX_M (data)
- 207: XS (data)
- 208: BLACK_AT (data)
- 214: `heard` The words of line ln as heard in its take, [(start, end, word)] in film seconds, or None (no take).
- 224: `SPOKEN` The words as said, for the lips (Sam's 'PlayStation 2' is said 'two'; the subtitle keeps his figure).
- 229: `_hidden` (first, last) letter index (last exclusive) of the middle of swear w that the bleep covers: the first letter a
- 237: `_starred` Each swear with its middle starred, as the bleep covers it: w**k, s**t, f***ing, f**k (turd is never starred: 
- 252: `_set_bleeps` 
- 258: `_lips` 
- 265: TRACK (data)
- 266: BLINKS (data)
- 269: `shot_of` 
- 273: `cam_for` The shot's camera from the plan (dumbsday_plan.CAMS, through dumbsday_set.cam); the coaster shot's is the ride
- 288: SWEEP (data)
- 293: `sweep_cam` Shot 1's camera: plan cam L moved in along its own line of sight, eased over the shot (a slow push, never a
- 316: ACT_ID (data)
- 317: ACT_SPAN (data)
- 318: T (data)
- 323: `act_of` 
- 327: `word_at` When line n reaches `words` (the k-th time) on the stand-in timing (each word's share of the line by its
- 355: `face_sp` The moves kit's seam: who's build, lips on their own lines, blinks (the feeling is laid over it by the kit).
- 368: `screen_s` views.person's scale for who in the shot's camera (the moves kit sizes head moves from it).
- 382: `look_at` The moves kit's listening seam (Dumbsday lessons 4): the head yaw, in the units the moves file's
- 403: `_acting_side` 
- 416: _MOVES (data)
- 419: `acted` (sp, joints, head yaw) for who at t from the moves file, or None when the shot has no block for them.
- 431: `state` One hero at time t: their people-file look, mouth (lip sync), blink, and the moves file's face (the feeling
- 438: `pose_of` (joints, head yaw) for who at t: the moves file's, else standing (Doom: his grand pose).
- 453: `_at` 
- 461: ACTION (data)
- 472: KNEEL (data)
- 473: NO_AIM (data)
- 474: WIDE_OF (data)
- 475: WIDE (data)
- 484: GUARD (data)
- 494: ON_HEAD (data)
- 496: HEADK (data)
- 497: _ARMS_KEPT (data)
- 500: `_aim` A body-frame offset turned rel degrees about the vertical, towards where a head turned rel from the body looks
- 508: `_aim_world` A world direction turned deg degrees about the vertical.
- 514: `action_pose` The line-up's joints in the action stance (the moves file's arm gesture, if any, is kept). lens: the view yaw 
- 563: `in_shot` Who the shot shows (SHOT_CAST by shot number; the line-up and Doom shots by camera).
- 575: `_hero_item` A hero standing at their plan mark facing Doom (north), drawn through the 3D camera at their true distance;
- 665: `_shield_up` Sam Wilson's close-up (Sam's note on animatic 5, the critique: "shield up", it sat at his hip): his shield arm
- 675: `ring_level` Shang-Chi's ten rings (0-1): glowing as his habit (moves s1: "wrist rings glow"), a slow breath of light,
- 684: `ring_glow` Shang-Chi's rings glowing on both forearms (Sam, 19 Dec: "Shang-Chi's ring glow"): a soft gold-orange haze
- 715: NC_BLUE (data)
- 718: `nc_tail` Nightcrawler's tail (Sam, 19 Dec: "Nightcrawler's tail"): long and thin, dark blue, from his lower back down
- 764: _CAPE (data)
- 767: `lightning_level` How strong Thor's crackle is at t (0-1): a small crackle while he stands (Sam's Q4: his habit), the flare on
- 778: `lightning` Thor's lightning round his free hand (picture px at the hand, s the person's scale): jagged white-blue bolts,
- 821: `_doom_item` 
- 828: `people_at` 
- 838: `mouths_seen` Every face on screen at t with its mouth as drawn (voices.py, rule 7). Doom wears a mask: no mouth.
- 846: `picture` The frame WITHOUT captions or title: the battlefield in 3D (dumbsday_set.render) with the people in depth orde
- 866: _T (data)
- 869: `draw_order` Rule 57: back to front, as dumbsday_set.render sorts by distance from the camera.
- 881: `caption_at` 
- 885: `overlay` 
- 895: `frame_image` 
- 899: `bleep_spans_of` Where the bleep sits for each swear heard in line ln's take, [(start, end)] seconds into the take: the middle 
- 914: `bleeped` The line's sound with a 1 kHz tone over every swear (rule 26; as milburn_voice.bleeped).
- 928: `soundtrack` 
- 948: `checks` Plan checks: seconds. Raises on the first batch of faults; prints the subtitles to proofread.
- 983: `alone` who drawn alone at t through the shot's camera (the battlefield shots; the coaster's riders are its own).
- 996: `title_check` The title must not cover a face: the title and each person in shot 1 alone, on a frame where it shows.
- 1006: `audits` The general audit: each person alone over every frame (every `step`th drawing) they are on screen, the
- 1030: `cast_sheet` Dumbsday's cast sheet is the costume sheet (front and turned, every hero): source/dumbsday_costume_sheet.py
- 1038: `LINE_SUBJECTS` Each of the cast alone, large, for the line-work check (linecheck.py).
- 1049: `main` 

## dumbsday_coaster.py (516 lines)
- 33: HERE (data)
- 38: SECS (data)
- 54: CAR_OF (data)
- 55: CARS (data)
- 56: GAP (data)
- 59: `riders` 
- 74: TAKES (data)
- 76: _LIPS (data)
- 79: `mouth_for` The rider's mouth at shot time tc: his own take's lips where he has one, else the practice's scream.
- 101: STYLE (data)
- 110: `_pose` coaster_practice.pose with each rider's own arms (STYLE); the springs still drive every raised hand.
- 138: _MAKE (data)
- 141: `make_cloths` Doom's hood opens wider and higher than the practice's, so its rim clears the whole mask (Sam, 18 Dec: his fac
- 158: `_park` 
- 182: _THINGS (data)
- 185: `_crowd` Visitors milling round the park (Sam, 19 Dec: "Add some people milling around the park"): on the paths beside
- 210: _CROWD (data)
- 211: _NOW (data)
- 214: `_draw_crowd` The visitors far first, each a little flat person (legs, body, arms swinging as they walk, a round head).
- 244: `_draw_thing` 
- 297: `background` The park: sky and clouds, far hills, a flat green ground with paths, then everything standing on it, far first
- 344: _SIM (data)
- 347: `car_at` Car c's state at clip time tc: the same track GAP * c metres further back (it meets each bump and the drop
- 358: `_frame_of` coaster_practice.frame_of, in the rider's own car.
- 370: `walls` The car's two side walls as solids in a rider's own frame (kit units: x across, y down, z forward), so the
- 389: `_simulate` coaster_practice.simulate, but one job after another inside a render worker (animatic chat 1: the engine's
- 406: _SIM_POOL (data)
- 410: `_ready` 
- 418: `draw` The train at drawing i: the back car first, each car's tub, its row 2, row 1's seat back, row 1, then its
- 490: `camera` The shot's camera at shot time tc: at the drawing's own time (frame() draws drawing round(tc * FPS)), so the
- 498: `frame` The shot's frame at shot time tc (s), RGBA 1080 x 1920.

## dumbsday_costume_sheet.py (64 lines)
- 24: HEADLESS (data)

## dumbsday_doom.py (329 lines)
- 34: HERE (data)
- 46: SLOT (data)
- 48: DOOM (data)
- 53: `_ell` 
- 58: `hood_back` The hood's outside: a soft point above the head, wide at the temples, falling onto the shoulders.
- 74: `mask` The steel mask (02, 03): brow band, eye slots, nose ridge, cheek seams, mouth slot with grille, rivets.
- 124: `doom_head` 
- 132: `doom_torso` The panelled chest plate (a 4 x 5 grid of square panels, each with an engraved square), its raised border, and
- 165: `cloak_back` The cloak hanging behind him from the shoulders to below his feet, plain (its swing: the practice chat). Seen
- 178: `mantle` The cloak over his shoulders: a dark green mantle from the hood down over the shoulder caps.
- 189: `brooches` Two big round engraved silver brooches at the chest plate's top corners (02: about a third of the plate's
- 216: `gauntlets` Steel forearm guards from just below the elbow to the wrist, flaring into a cuff at the elbow end.
- 237: `arms_out` The grand pose (02, 03): both arms out wide and a little down, palms open; k 0..1 from hanging.
- 250: `bob` The float: a slow bob of 3 cm, once every 2.4 s.
- 255: SHADOW_SIZE (data)
- 258: `shadow` His shadow on the mud straight below him (the float reads by the gap between his hem and it): a flat dark
- 272: `put` Doom floating at plan point (x, z), `lift` metres up (dumbsday_plan.LIFT), through the camera: the cloak behin
- 299: `sheet` Doom alone at full size (no set: plain grey), hanging and in the grand pose, beside the trailer stills at the

## dumbsday_hairfit.py (59 lines)
- 19: R (data)
- 21: P (data)
- 22: B (data)
- 23: `make` 
- 33: `build` 
- 42: `ev` 

## dumbsday_heads.py (119 lines)
- 15: HERE (data)
- 16: ROOT (data)
- 18: SRC (data)
- 19: REF (data)
- 20: ORDER (data)
- 21: SHOWN (data)
- 26: NOT_YET (data)
- 29: REDO (data)
- 30: REFS (data)
- 41: `cast` The people file's heroes with facepick's head `variant` (before Sam picks).
- 58: `tile` Head and shoulders as the film draws them.
- 71: `sheet` 

## dumbsday_moves.py (126 lines)
- 26: HERE (data)
- 31: MOVES (data)
- 43: `_film` 
- 49: `pose_at` 
- 56: `contact_fault` The contact by numbers, in the body's own frame (person units: x out, y down, z forward).
- 72: `plan_one` 
- 115: `main` 

## dumbsday_plan.py (84 lines)
- 18: LIFT (data)
- 19: DOOM_AT (data)
- 20: HEROES (data)
- 32: SPEAKERS (data)
- 33: SENTINELS (data)
- 39: SENTINEL_H (data)
- 40: FOUNTAIN (data)
- 43: TALL (data)
- 44: SEEN (data)
- 48: `_single` A close single of a hero seen from Doom's side and a little above (Sam's option 1): on the line from the hero
- 59: CAMS (data)
- 74: PLAN (data)

## dumbsday_props.py (383 lines)
- 30: HERE (data)
- 39: SHIELD_R (data)
- 40: HEAD (data)
- 41: HANDLE (data)
- 44: `_ss` 
- 48: `_poly` 
- 59: `_unit` 
- 64: `_basis` 
- 71: `class Cutout` The camera a held prop is drawn through so it matches the flat person holding it (19 Dec, the line-up shield
- 94: `cutout_k` A flat person's drawn size against a true 3D thing at `at`: (s / m_per_unit) / (camera pixels per metre).
- 101: `shield` The shield at `centre` (m) facing `normal` (its front), star point towards `up`. Returns its outline points
- 149: `staff` Gambit's charged staff on the picture: the rod runs through his two fists a and b (picture points) and on to
- 176: `_box_faces` The six faces of a box (centre c, axes ax = (x, y, z) unit vectors, sizes sz), each (corners, normal).
- 188: `_cyl` 
- 202: `mjolnir` Mjolnir held at `grip` (the handle's middle, m), the handle running along `shaft` towards the head, the head's
- 276: PISTOL_W (data)
- 280: _GUN (data)
- 287: _GUN_SLIDE (data)
- 288: _GUN_HOLE (data)
- 289: _GUN_TRIGGER (data)
- 292: `pistol` The pistol held at `grip` (the grip's middle, m), the muzzle along `barrel`, its flat side facing `side` (by
- 325: `sheet` Each prop alone, close, at three angles, beside its photo (rule 100).
- 356: `pistol_sheet` The pistol alone, close, from three angles (side, turned, from above at the line-up's angle), beside its photo

## dumbsday_sentinel.py (380 lines)
- 31: HERE (data)
- 36: HEIGHT (data)
- 37: BUILT (data)
- 38: METAL (data)
- 39: METAL_D (data)
- 40: SLOT (data)
- 48: `_n` 
- 54: `rot` Rotation matrix about a unit axis (Rodrigues).
- 61: `yaw_m` Local (x right, y up, z forward) to world for a body facing `deg` (0 = north, 90 = east).
- 69: `ik` 
- 82: STAND (data)
- 87: `pose` 
- 93: `sway` The slow sway: a giant's weight shifting, one cycle in about 6 s (small: 1.2 degrees side to side).
- 99: `sag` Shot 8 (the acting list: "shoulders sag, heads tip down"), k 0..1: the shoulders drop, the head tips forward,
- 107: `skeleton` Joints at the built size, about the origin (the giant's own frame turned to its facing).
- 129: `_ell` Points and normals on a (super)ellipsoid: centre c, frame R (columns x, y, z), semi-axes ax.
- 145: `_seg` A tapered limb from a to b with rounded ends (radius r0 at a, r1 at b).
- 164: `class Part` 
- 171: `parts` Every part at the built size (2.1 m) about the origin.
- 212: `head_parts` A rounded helmet over a humanlike metal face: heavy brow, two deep-set green eyes, cheek plates, a grille.
- 231: `hand_parts` A big open hand (trailer-59, `size` times a person's): a broad palm facing forward with a glowing core, four
- 258: `project` Many world points at once: screen x, y (1080 x 1920) and depth.
- 267: `_hull` 
- 285: FLAT (data)
- 288: `_mix` 
- 292: `light` The light: the hazy sun, high and behind the giants' left shoulder as the camera sees them (soft: the murk).
- 297: `draw_part` 
- 318: `draw` One Sentinel standing at plan point `at` (x, z) facing `facing` degrees, swaying (phase: each its own), saggin
- 346: `haze_k` How far into the haze a thing at `dist` metres sits: 0 near, about 0.55 at 40 m, 0.8 at 90 m (the murk).
- 351: `solids` One upright column for the audits (name, centre, radius): a giant is never touched.
- 356: `sheet` One Sentinel alone, front, three-quarter and side, then sagging (shot 8), no haze, against plain grey: for the

## dumbsday_set.py (533 lines)
- 30: HERE (data)
- 38: HAZE (data)
- 41: GRAVEL (data)
- 42: STONE (data)
- 43: GRASS (data)
- 44: SUN_DIR (data)
- 47: `cam` 
- 52: `_mix` 
- 56: `_ss` 
- 60: `_poly` A flat polygon in frame pixels (1080 x 1920; drawn at B.SS).
- 77: `_hz` 
- 81: `_rng` 
- 85: `_lumpy` A lumpy outline (smoke, a bush, a rock's face): never a clean ellipse, never a star.
- 97: `horizon_y` The horizon's screen height: a point 3 km straight ahead on the ground.
- 106: `sky` Smoky sky: dark grey overhead, paler and warmer towards the horizon, in flat bands with ragged edges; drifting
- 128: `_unit` 
- 133: `sun` The hazy sun behind Doom: a pale disc in rings of warm glare (flat rings, no blur), smoke across it.
- 145: `_flat_dirs` 
- 153: `_ground_frame` Where the ground's scatter (mud bands, puddles, gravel, grass tufts) is laid from: a FIXED place in the world,
- 164: `ground` The muddy plain in flat bands, each fading further into the haze (aerial perspective in flat colour), with
- 194: `gravel` Gravel and small stones over the mud near the heroes (01, 55): flat chips, each in one of four stone tones,
- 216: `tufts` Dead grass in tufts over the mud (01): a few blades each, straw-grey, standing up from the ground.
- 244: `_blob` Points on a rough boulder (an ellipsoid pushed in and out), and the hull of what the lens sees.
- 257: `_hull` 
- 261: `rock` A boulder: lit face, a shadow side away from the hazy sun, one outline.
- 279: `rocks` Rocks and boulders scattered across the plain, none where anyone stands or Doom floats (kept 2 m clear).
- 293: `slab` A broken slab or a piece of wreckage lying at a tilt, half sunk in the mud (46, 47): a tilted box.
- 321: `_rot` 
- 329: `slabs` 
- 343: `_cyl_draw` An upright cylinder, or a frustum (r at the bottom, r1 at the top: a bowl), lit side, shadow side, top.
- 363: `fountain` The dead fountain behind the heroes (01, 55): a wide low basin, a pedestal, an upper bowl, a smaller top bowl
- 395: `tree` A bare dead tree (03): a crooked trunk and a few forked branches, dark, drawn as an upright card facing the
- 425: `trees` 
- 431: `scrub` Low dark scrub and hedges at the edges of the field (01's dark hedges behind the group): lumpy, no detail.
- 446: `smoke` Low smoke and dust drifting across the plain (46, 47): long lumpy banks lying on the ground, translucent,
- 466: `sentinels` Every Sentinel (dumbsday_sentinel), each its own sway; the two behind Doom (sentinel_dL, _dR) sag in shot 8.
- 477: `items` 
- 481: `TUFTS_ITEMS` 
- 485: `render` The battlefield through camera c on img (1080 x 1920 times B.SS); `people`: [(world point, draw(img, c))]
- 498: `frame` 
- 503: `standins` Grey upright stand-ins (1.8 m capsules) where the plan puts each person: for my own framing look only.
- 517: `sheet` The empty battlefield from each camera, side by side (full frames at half size).

## dumbsday_stills.py (34 lines)
- 14: `still` 
- 20: `sheet` 

## dumbsday_story.py (14 lines)
- 6: START (data)
- 7: DUR (data)
- 8: FPS (data)
- 9: HOOK (data)
- 10: SUBS_IN_PICTURE (data)
- 13: `caption_at` 

## dumbsday_v2.py (1099 lines)
- 57: HERE (data)
- 76: NAME (data)
- 77: HAS (data)
- 78: TITLE (data)
- 79: TITLE_AT (data)
- 81: CAST (data)
- 82: HEROES_ALL (data)
- 83: LOOKS_AT (data)
- 84: FAMOUS (data)
- 86: CUT_RESTS_OK (data)
- 89: LINES (data)
- 115: SHOT_CAMS (data)
- 119: `_take_len` 
- 131: `shot_layout` Each line's start and end and each shot's span, from the takes' lengths (frame-rounded cuts).
- 147: SHOTS (data)
- 152: BENCHMARK (data)
- 166: SHOT_CAST (data)
- 171: DUR (data)
- 172: THUMP (data)
- 173: HOOK (data)
- 174: SUBS_IN_PICTURE (data)
- 175: PIECE_FIX (data)
- 176: KEEP_CLEAR (data)
- 177: PROP_SIZES (data)
- 178: OUTFIT (data)
- 179: HEIGHTS (data)
- 181: ALLOWED_CONTACTS (data)
- 184: HANDS_OK (data)
- 185: ALLOWED_POPS (data)
- 186: SET_EXCLUDE (data)
- 187: TOUCHES (data)
- 188: FREE_MOVES (data)
- 189: RESTS (data)
- 190: SOUND_SOURCES (data)
- 196: EFFECTS (data)
- 197: JOKE_PROPS (data)
- 198: ORDER_SWAPS (data)
- 205: NECK_Y (data)
- 206: PX_M (data)
- 207: XS (data)
- 208: BLACK_AT (data)
- 214: `heard` The words of line ln as heard in its take, [(start, end, word)] in film seconds, or None (no take).
- 224: `SPOKEN` The words as said, for the lips (Sam's 'PlayStation 2' is said 'two'; the subtitle keeps his figure).
- 229: `_hidden` (first, last) letter index (last exclusive) of the middle of swear w that the bleep covers: the first letter a
- 237: `_starred` Each swear with its middle starred, as the bleep covers it: w**k, s**t, f***ing, f**k (turd is never starred: 
- 252: `_set_bleeps` 
- 258: `_lips` 
- 265: TRACK (data)
- 266: BLINKS (data)
- 269: `shot_of` 
- 273: `cam_for` The shot's camera from the plan (dumbsday_v2_plan.CAMS, through dumbsday_v2_set.cam); the coaster shot's is th
- 288: SWEEP (data)
- 293: `sweep_cam` Shot 1's camera: plan cam L moved in along its own line of sight, eased over the shot (a slow push, never a
- 316: ACT_ID (data)
- 317: ACT_SPAN (data)
- 318: T (data)
- 323: `act_of` 
- 327: `word_at` When line n reaches `words` (the k-th time) on the stand-in timing (each word's share of the line by its
- 355: `face_sp` The moves kit's seam: who's build, lips on their own lines, blinks (the feeling is laid over it by the kit).
- 368: `screen_s` views.person's scale for who in the shot's camera (the moves kit sizes head moves from it).
- 382: `look_at` The moves kit's listening seam (Dumbsday lessons 4): the head yaw, in the units the moves file's
- 403: `_acting_side` 
- 416: _MOVES (data)
- 419: `acted` (sp, joints, head yaw) for who at t from the moves file, or None when the shot has no block for them.
- 431: `state` One hero at time t: their people-file look, mouth (lip sync), blink, and the moves file's face (the feeling
- 438: `pose_of` (joints, head yaw) for who at t: the moves file's, else standing (Doom: his grand pose).
- 453: `_at` 
- 461: ACTION (data)
- 472: KNEEL (data)
- 473: NO_AIM (data)
- 474: WIDE_OF (data)
- 475: WIDE (data)
- 484: GUARD (data)
- 494: ON_HEAD (data)
- 496: HEADK (data)
- 497: _ARMS_KEPT (data)
- 500: `_aim` A body-frame offset turned rel degrees about the vertical, towards where a head turned rel from the body looks
- 508: `_aim_world` A world direction turned deg degrees about the vertical.
- 514: `action_pose` The line-up's joints in the action stance (the moves file's arm gesture, if any, is kept). lens: the view yaw 
- 563: `in_shot` Who the shot shows (SHOT_CAST by shot number; the line-up and Doom shots by camera).
- 575: `_hero_item` A hero standing at their plan mark facing Doom (north), drawn through the 3D camera at their true distance;
- 665: `_shield_up` Sam Wilson's close-up (Sam's note on animatic 5, the critique: "shield up", it sat at his hip): his shield arm
- 675: `ring_level` Shang-Chi's ten rings (0-1): glowing as his habit (moves s1: "wrist rings glow"), a slow breath of light,
- 684: `ring_glow` Shang-Chi's rings glowing on both forearms (Sam, 19 Dec: "Shang-Chi's ring glow"): a soft gold-orange haze
- 715: NC_BLUE (data)
- 718: `nc_tail` Nightcrawler's tail (Sam, 19 Dec: "Nightcrawler's tail"): long and thin, dark blue, from his lower back down
- 764: _CAPE (data)
- 767: `lightning_level` How strong Thor's crackle is at t (0-1): a small crackle while he stands (Sam's Q4: his habit), the flare on
- 778: `lightning` Thor's lightning round his free hand (picture px at the hand, s the person's scale): jagged white-blue bolts,
- 821: `_doom_item` 
- 828: `people_at` 
- 838: `mouths_seen` Every face on screen at t with its mouth as drawn (voices.py, rule 7). Doom wears a mask: no mouth.
- 846: `picture` The frame WITHOUT captions or title: the battlefield in 3D (dumbsday_v2_set.render) with the people in depth o
- 866: _T (data)
- 869: `draw_order` Rule 57: back to front, as dumbsday_v2_set.render sorts by distance from the camera.
- 881: `caption_at` 
- 885: `overlay` 
- 895: `frame_image` 
- 899: `bleep_spans_of` Where the bleep sits for each swear heard in line ln's take, [(start, end)] seconds into the take: the middle 
- 914: `bleeped` The line's sound with a 1 kHz tone over every swear (rule 26; as milburn_voice.bleeped).
- 928: `soundtrack` 
- 948: `checks` Plan checks: seconds. Raises on the first batch of faults; prints the subtitles to proofread.
- 983: `alone` who drawn alone at t through the shot's camera (the battlefield shots; the coaster's riders are its own).
- 996: `title_check` The title must not cover a face: the title and each person in shot 1 alone, on a frame where it shows.
- 1006: `audits` The general audit: each person alone over every frame (every `step`th drawing) they are on screen, the
- 1030: `cast_sheet` Dumbsday's cast sheet is the costume sheet (front and turned, every hero): source/dumbsday_v2_costume_sheet.py
- 1038: `LINE_SUBJECTS` Each of the cast alone, large, for the line-work check (linecheck.py).
- 1049: `main` 

## dumbsday_v2_coaster.py (516 lines)
- 33: HERE (data)
- 38: SECS (data)
- 54: CAR_OF (data)
- 55: CARS (data)
- 56: GAP (data)
- 59: `riders` 
- 74: TAKES (data)
- 76: _LIPS (data)
- 79: `mouth_for` The rider's mouth at shot time tc: his own take's lips where he has one, else the practice's scream.
- 101: STYLE (data)
- 110: `_pose` coaster_practice.pose with each rider's own arms (STYLE); the springs still drive every raised hand.
- 138: _MAKE (data)
- 141: `make_cloths` Doom's hood opens wider and higher than the practice's, so its rim clears the whole mask (Sam, 18 Dec: his fac
- 158: `_park` 
- 182: _THINGS (data)
- 185: `_crowd` Visitors milling round the park (Sam, 19 Dec: "Add some people milling around the park"): on the paths beside
- 210: _CROWD (data)
- 211: _NOW (data)
- 214: `_draw_crowd` The visitors far first, each a little flat person (legs, body, arms swinging as they walk, a round head).
- 244: `_draw_thing` 
- 297: `background` The park: sky and clouds, far hills, a flat green ground with paths, then everything standing on it, far first
- 344: _SIM (data)
- 347: `car_at` Car c's state at clip time tc: the same track GAP * c metres further back (it meets each bump and the drop
- 358: `_frame_of` coaster_practice.frame_of, in the rider's own car.
- 370: `walls` The car's two side walls as solids in a rider's own frame (kit units: x across, y down, z forward), so the
- 389: `_simulate` coaster_practice.simulate, but one job after another inside a render worker (animatic chat 1: the engine's
- 406: _SIM_POOL (data)
- 410: `_ready` 
- 418: `draw` The train at drawing i: the back car first, each car's tub, its row 2, row 1's seat back, row 1, then its
- 490: `camera` The shot's camera at shot time tc: at the drawing's own time (frame() draws drawing round(tc * FPS)), so the
- 498: `frame` The shot's frame at shot time tc (s), RGBA 1080 x 1920.

## dumbsday_v2_costume_sheet.py (64 lines)
- 24: HEADLESS (data)

## dumbsday_v2_doom.py (329 lines)
- 34: HERE (data)
- 46: SLOT (data)
- 48: DOOM (data)
- 53: `_ell` 
- 58: `hood_back` The hood's outside: a soft point above the head, wide at the temples, falling onto the shoulders.
- 74: `mask` The steel mask (02, 03): brow band, eye slots, nose ridge, cheek seams, mouth slot with grille, rivets.
- 124: `doom_head` 
- 132: `doom_torso` The panelled chest plate (a 4 x 5 grid of square panels, each with an engraved square), its raised border, and
- 165: `cloak_back` The cloak hanging behind him from the shoulders to below his feet, plain (its swing: the practice chat). Seen
- 178: `mantle` The cloak over his shoulders: a dark green mantle from the hood down over the shoulder caps.
- 189: `brooches` Two big round engraved silver brooches at the chest plate's top corners (02: about a third of the plate's
- 216: `gauntlets` Steel forearm guards from just below the elbow to the wrist, flaring into a cuff at the elbow end.
- 237: `arms_out` The grand pose (02, 03): both arms out wide and a little down, palms open; k 0..1 from hanging.
- 250: `bob` The float: a slow bob of 3 cm, once every 2.4 s.
- 255: SHADOW_SIZE (data)
- 258: `shadow` His shadow on the mud straight below him (the float reads by the gap between his hem and it): a flat dark
- 272: `put` Doom floating at plan point (x, z), `lift` metres up (dumbsday_v2_plan.LIFT), through the camera: the cloak be
- 299: `sheet` Doom alone at full size (no set: plain grey), hanging and in the grand pose, beside the trailer stills at the

## dumbsday_v2_moves.py (126 lines)
- 26: HERE (data)
- 31: MOVES (data)
- 43: `_film` 
- 49: `pose_at` 
- 56: `contact_fault` The contact by numbers, in the body's own frame (person units: x out, y down, z forward).
- 72: `plan_one` 
- 115: `main` 

## dumbsday_v2_plan.py (84 lines)
- 18: LIFT (data)
- 19: DOOM_AT (data)
- 20: HEROES (data)
- 32: SPEAKERS (data)
- 33: SENTINELS (data)
- 39: SENTINEL_H (data)
- 40: FOUNTAIN (data)
- 43: TALL (data)
- 44: SEEN (data)
- 48: `_single` A close single of a hero seen from Doom's side and a little above (Sam's option 1): on the line from the hero
- 59: CAMS (data)
- 74: PLAN (data)

## dumbsday_v2_props.py (383 lines)
- 30: HERE (data)
- 39: SHIELD_R (data)
- 40: HEAD (data)
- 41: HANDLE (data)
- 44: `_ss` 
- 48: `_poly` 
- 59: `_unit` 
- 64: `_basis` 
- 71: `class Cutout` The camera a held prop is drawn through so it matches the flat person holding it (19 Dec, the line-up shield
- 94: `cutout_k` A flat person's drawn size against a true 3D thing at `at`: (s / m_per_unit) / (camera pixels per metre).
- 101: `shield` The shield at `centre` (m) facing `normal` (its front), star point towards `up`. Returns its outline points
- 149: `staff` Gambit's charged staff on the picture: the rod runs through his two fists a and b (picture points) and on to
- 176: `_box_faces` The six faces of a box (centre c, axes ax = (x, y, z) unit vectors, sizes sz), each (corners, normal).
- 188: `_cyl` 
- 202: `mjolnir` Mjolnir held at `grip` (the handle's middle, m), the handle running along `shaft` towards the head, the head's
- 276: PISTOL_W (data)
- 280: _GUN (data)
- 287: _GUN_SLIDE (data)
- 288: _GUN_HOLE (data)
- 289: _GUN_TRIGGER (data)
- 292: `pistol` The pistol held at `grip` (the grip's middle, m), the muzzle along `barrel`, its flat side facing `side` (by
- 325: `sheet` Each prop alone, close, at three angles, beside its photo (rule 100).
- 356: `pistol_sheet` The pistol alone, close, from three angles (side, turned, from above at the line-up's angle), beside its photo

## dumbsday_v2_sentinel.py (380 lines)
- 31: HERE (data)
- 36: HEIGHT (data)
- 37: BUILT (data)
- 38: METAL (data)
- 39: METAL_D (data)
- 40: SLOT (data)
- 48: `_n` 
- 54: `rot` Rotation matrix about a unit axis (Rodrigues).
- 61: `yaw_m` Local (x right, y up, z forward) to world for a body facing `deg` (0 = north, 90 = east).
- 69: `ik` 
- 82: STAND (data)
- 87: `pose` 
- 93: `sway` The slow sway: a giant's weight shifting, one cycle in about 6 s (small: 1.2 degrees side to side).
- 99: `sag` Shot 8 (the acting list: "shoulders sag, heads tip down"), k 0..1: the shoulders drop, the head tips forward,
- 107: `skeleton` Joints at the built size, about the origin (the giant's own frame turned to its facing).
- 129: `_ell` Points and normals on a (super)ellipsoid: centre c, frame R (columns x, y, z), semi-axes ax.
- 145: `_seg` A tapered limb from a to b with rounded ends (radius r0 at a, r1 at b).
- 164: `class Part` 
- 171: `parts` Every part at the built size (2.1 m) about the origin.
- 212: `head_parts` A rounded helmet over a humanlike metal face: heavy brow, two deep-set green eyes, cheek plates, a grille.
- 231: `hand_parts` A big open hand (trailer-59, `size` times a person's): a broad palm facing forward with a glowing core, four
- 258: `project` Many world points at once: screen x, y (1080 x 1920) and depth.
- 267: `_hull` 
- 285: FLAT (data)
- 288: `_mix` 
- 292: `light` The light: the hazy sun, high and behind the giants' left shoulder as the camera sees them (soft: the murk).
- 297: `draw_part` 
- 318: `draw` One Sentinel standing at plan point `at` (x, z) facing `facing` degrees, swaying (phase: each its own), saggin
- 346: `haze_k` How far into the haze a thing at `dist` metres sits: 0 near, about 0.55 at 40 m, 0.8 at 90 m (the murk).
- 351: `solids` One upright column for the audits (name, centre, radius): a giant is never touched.
- 356: `sheet` One Sentinel alone, front, three-quarter and side, then sagging (shot 8), no haze, against plain grey: for the

## dumbsday_v2_set.py (533 lines)
- 30: HERE (data)
- 38: HAZE (data)
- 41: GRAVEL (data)
- 42: STONE (data)
- 43: GRASS (data)
- 44: SUN_DIR (data)
- 47: `cam` 
- 52: `_mix` 
- 56: `_ss` 
- 60: `_poly` A flat polygon in frame pixels (1080 x 1920; drawn at B.SS).
- 77: `_hz` 
- 81: `_rng` 
- 85: `_lumpy` A lumpy outline (smoke, a bush, a rock's face): never a clean ellipse, never a star.
- 97: `horizon_y` The horizon's screen height: a point 3 km straight ahead on the ground.
- 106: `sky` Smoky sky: dark grey overhead, paler and warmer towards the horizon, in flat bands with ragged edges; drifting
- 128: `_unit` 
- 133: `sun` The hazy sun behind Doom: a pale disc in rings of warm glare (flat rings, no blur), smoke across it.
- 145: `_flat_dirs` 
- 153: `_ground_frame` Where the ground's scatter (mud bands, puddles, gravel, grass tufts) is laid from: a FIXED place in the world,
- 164: `ground` The muddy plain in flat bands, each fading further into the haze (aerial perspective in flat colour), with
- 194: `gravel` Gravel and small stones over the mud near the heroes (01, 55): flat chips, each in one of four stone tones,
- 216: `tufts` Dead grass in tufts over the mud (01): a few blades each, straw-grey, standing up from the ground.
- 244: `_blob` Points on a rough boulder (an ellipsoid pushed in and out), and the hull of what the lens sees.
- 257: `_hull` 
- 261: `rock` A boulder: lit face, a shadow side away from the hazy sun, one outline.
- 279: `rocks` Rocks and boulders scattered across the plain, none where anyone stands or Doom floats (kept 2 m clear).
- 293: `slab` A broken slab or a piece of wreckage lying at a tilt, half sunk in the mud (46, 47): a tilted box.
- 321: `_rot` 
- 329: `slabs` 
- 343: `_cyl_draw` An upright cylinder, or a frustum (r at the bottom, r1 at the top: a bowl), lit side, shadow side, top.
- 363: `fountain` The dead fountain behind the heroes (01, 55): a wide low basin, a pedestal, an upper bowl, a smaller top bowl
- 395: `tree` A bare dead tree (03): a crooked trunk and a few forked branches, dark, drawn as an upright card facing the
- 425: `trees` 
- 431: `scrub` Low dark scrub and hedges at the edges of the field (01's dark hedges behind the group): lumpy, no detail.
- 446: `smoke` Low smoke and dust drifting across the plain (46, 47): long lumpy banks lying on the ground, translucent,
- 466: `sentinels` Every Sentinel (dumbsday_v2_sentinel), each its own sway; the two behind Doom (sentinel_dL, _dR) sag in shot 8
- 477: `items` 
- 481: `TUFTS_ITEMS` 
- 485: `render` The battlefield through camera c on img (1080 x 1920 times B.SS); `people`: [(world point, draw(img, c))]
- 498: `frame` 
- 503: `standins` Grey upright stand-ins (1.8 m capsules) where the plan puts each person: for my own framing look only.
- 517: `sheet` The empty battlefield from each camera, side by side (full frames at half size).

## dumbsday-people.txt (10 people; a note on a person changes their lines)
- 13: steve (Steve Rogers (Chris Evans). Film look (trailer stills , ): wavy hair to about the shoulders, full beard.): head: house evans, hair back, look detail; house: cut dd_steve_b, lip_k , crown , mouth_max ; hair colour: ; lips: ; beard: short ; body: , man, build athletic, arms muscle; outfit: jumper , sleeves short, trousers , shoes extras: tee_belt
- 26: thor (Thor (Chris Hemsworth): short swept hair, short full beard (trailer still ).): head: house hemsworth, hair swept, look detail; house: cut dd_thor_d, crown , face_k , jaw_k , lip_k , mouth_max , brow_c ; hair colour: ; skin: ; lips: ; beard: short ; body: , man, neck , build jacked; outfit: jumper , sleeves , trousers , shoes extras: thor, guards, bracers
- 38: cyclops (Cyclops (James Marsden): short swept hair; the ruby visor over the eyes (build chat).): head: house marsden, hair swept, look detail; house: cut side_part, visor; hair colour: ; body: , man, build athletic, arms muscle; outfit: jumper , trousers , shoes extras: cyclops, stripes
- 47: reed (Reed Richards (Pedro Pascal): swept-back greying hair, moustache (trailer still ).): head: house pascal, hair back, look detail; house: cut dd_reed_b, age_boost , mouth_max , lip_k , brow_c , set_brow_slope , lid , tash_droop , tash_thick , jaw_k , eye_scale ; hair colour: ; skin: ; lips: ; beard: moustache ; body: , man, build athletic, arms muscle; outfit: jumper , trousers , shoes extras: reed
- 63: samwilson (Sam Wilson (Anthony Mackie): close-cropped hair, thin moustache and goatee (trailer still ).): head: house mackie, hair swept, look detail; house: cut crop; hair colour: ; beard: goatee ; body: , man, build athletic, arms muscle; outfit: jumper , trousers , shoes extras: cap
- 73: gambit (Gambit (Channing Tatum): line-up only, front on, silent.): head: house tatum, hair swept, look detail; house: cut dd_gambit_b, headband , band_over; hair colour: ; skin: ; body: , man, build athletic, arms muscle; outfit: jumper , trousers , shoes extras: gambit
- 83: shangchi (Shang-Chi (Simu Liu): clean-shaven in the film; line-up only, silent.): head: house simu-liu, hair swept, look detail; house: cut dd_shangchi_b, age_boost , rest_frown ; hair colour: ; body: , man, build athletic, arms muscle; outfit: jumper , sleeves , trousers , shoes extras: shangchi, rings
- 92: mystique (Mystique (Rebecca Romijn): blue skin, red hair slicked straight back; line-up only, silent.): head: house romijn, hair back, look detail; house: cut dd_mystique_b, iris_c , brow_c , brow_thick , scales , tiara ; skin: hair colour: ; lips: ; body: , woman, build athletic; outfit: jumper , trousers , shoes extras: mystique
- 103: nightcrawler (Nightcrawler (Alan Cumming): deep blue skin, near-black blue hair; crouched in the line-up, silent.): head: house cumming, hair swept, look detail; house: cut dd_nightcrawler_b, iris_c , iris_r , pupil_r , brow_c , beard , markings , ear_point ; skin: hair colour: ; lips: ; body: , man, build athletic, arms muscle; outfit: jumper , trousers , shoes
- 114: yelena (Yelena Belova (Florence Pugh), in Beast's place (Sam, Dec: "I also feel like Florence Pugh's character): head: house pugh, hair swept, look detail; house: cut dd_yelena_d, mouth_max , brow_c , brow_thick , brow_taper , lashes , iris_c ; face: size ; hair colour: ; skin: ; lips: ; body: , woman, build athletic; outfit: jumper , trousers , shoes extras: tactical

## dumbsday-moves.txt (178 lines; a note on a move changes its line: open that line)
### s1 (steve)
- 24: row: 1 "Hey, Doomsday. We're here to stop you..." | proud (clear), grin as in the still;
### s steve
- 25: face: proud clear | smug clear shit
- 26: R: rest start | rest Hey | hammer point Doom | hammer point Doom | rest here | hammer point stop | h
- 27: L: rest start | rest we're | g chest we're | g chest here | rest stop | rest some | palm open reason
- 28: body: lean stop everything
- 29: gesture: nod Hey
- 30: gesture: lean in shit
- 31: keys lid: start | cut # Sam Dec: Rogers's eyes are a bit closed when he talks: the grin smirk stay t
- 32: keys squint: start | cut
- 33: keys shoulders: some | reason | reason | reason
- 34: idle: roll shifts
### s1 (thor)
- 37: row: 1 (listening): the other 10 | proud (clear) | poster poses, habits; each glances at 
### s thor
- 38: face: proud clear
- 39: keys head_yaw: start | here | stop | everything | shit
- 40: idle: roll shifts
### s1 (cyclops)
- 43: row: 1 (listening) | proud (clear) | still; a quick glance at Steve on "Doom", back be
### s cyclops
- 44: face: proud clear
- 45: keys head_yaw: start | Hey | Doom | we're | here
### s1 (reed)
- 48: row: 1 (listening) | proud (clear) | folds and unfolds his arms (habit: lean shifts); tur
### s reed
- 49: face: proud clear
- 50: keys head_yaw: start | Doom | we're | you | making
- 51: idle: lean shifts
### s1 (samw)
- 54: row: 1 (listening) | proud (clear) | shield arm ready; the first to glance, a flick and s
### s samw
- 55: face: proud clear
- 56: keys head_yaw: start | Hey | Hey | Doom | Doom
### s1 (gambit)
- 59: row: 1 (listening) | proud (clear) | weight shifts (habit); no glance until the swear, 
### s gambit
- 60: face: proud clear
- 61: keys head_yaw: start | look | shit | some | reason
- 62: idle: roll shifts
### s1 (nightcrawler)
- 65: row: 1 (listening) | proud (clear) | weight shifts (habit); a big nervous turn to
### s nightcrawler
- 66: face: proud clear
- 67: keys head_yaw: start | Doom | Doom | stop | stop | everything | look
- 68: idle: roll shifts
### s1 (mystique)
- 71: row: 1 (listening) | proud (clear) | shifts her weight (habit); unbothered: only a sm
### s mystique
- 72: face: proud clear
- 73: keys head_yaw: start | for | reason | cut
- 74: idle: roll shifts
### s1 (yelena)
- 77: row: 1 (listening) | proud (clear) | weight shifts; a slow turn to Steve from "we're", 
### s yelena
- 78: face: proud clear
- 79: keys head_yaw: start | Doom | here | stop | everything
- 80: idle: roll shifts
### s1 (shangchi)
- 83: row: 1 (listening) | proud (clear) | wrist rings glow (habit); a small glance, slow o
### s shangchi
- 84: face: proud clear
- 85: keys head_yaw: start | Hey | Doom | here | you
- 86: idle: roll shifts
### s2 (doom)
- 89: row: 2 "Um. That wasn't me. I didn't do that." | mask (none) | starts arms out as the sti
### s doom
- 90: both: grand start | grand Um | hang fwd Um | rest Um
- 91: R: rest that | heart wasn't | heart me | rest didn't # hand on his heart on that wasn't me Sam Dec
- 92: body: slump Um
- 93: gesture: palms up do # its settle falls after the cut rule ; Sam's new take is shorter: moved later D
### s3 (thor)
- 96: row: 3 "Don't lie to us. We know..." | furious slight -> irritated, eyes on Doom | point 
### s thor
- 97: face: furious slight | irritated slight know
- 98: R: rest start | rest lie | jab fist lie | jab lie | jab us | jab fist us | rest know | rest turd | ja
- 100: body: lean lie us
- 101: idle: roll shifts
### s4 (cyclops)
- 104: row: 4 "Everything looks flat and cheap and muddy." | irritated slight (mouth sour) | 
### s cyclops
- 105: face: irritated slight
- 106: R: rest start | visor everything | visor cheap | visor cut | rest cut # held through the cut rule 
- 107: gesture: head shake slight muddy
### s5 (reed)
- 110: row: 5 "Only a villain would turn millions..." | smug slight | palms up (one hand opening
### s reed
- 111: face: smug slight
- 112: R: rest start | palms chest millions | palm wide millions millions | jab fist cutscene | jab cutscene
- 113: L: rest start | palms chest millions | rest playstation # chest height: the low palm read as a reach 
- 114: idle: roll shifts
### s5 (yelena)
- 117: row: 5 (listening): behind Reed, in shot | sceptical (slight) | turns to Reed as he sta
### s yelena
- 118: face: proud slight
- 119: keys head_yaw: start | villain | dollars | playstation | cutscene | cut
- 120: gesture: nod cutscene
- 121: idle: roll shifts
### s6 (doom)
- 124: row: 6 "I literally don't know what to tell you... I mean, did you see the trailers for '
### s doom
- 125: both: rest start | rest don't | palms out near know | palms out near disney | rest movies
- 126: R: rest mean | jab fist trailer | jab trailer | jab for | rest it
- 127: both: rest looked | palms out near vomit | palms out near brown | rest carpet
- 128: body: lean did for
### s7 (steve)
- 131: row: 7 "That Mandalorian movie looked like it had been rendered through a warthog corpse
### s steve
- 132: face: curious clear | smug slight rendered
- 133: keys head_yaw: start | mandalorian | looked | had | warthog | corpse
- 134: L: rest start | rest rendered | palm open warthog | palm open cut | rest cut
- 135: keys shoulders: warthog | corpse | corpse | cut
- 136: idle: roll shifts
### s7 (thor)
- 139: row: 7 (listening) | proud (clear) | turns his head to Steve on "movie", a slow nod on "c
### s thor
- 140: face: proud clear
- 141: keys head_yaw: start | that | movie | cut
- 142: gesture: nod corpse
- 143: idle: roll shifts
### s7 (cyclops)
- 146: row: 7 (listening) | irritated (slight) | glances at Steve when Steve looks his way
### s cyclops
- 147: face: irritated slight
- 148: keys head_yaw: start | mandalorian | looked | rendered | warthog
### s7 (reed)
- 151: row: 7 (listening) | smug (slight) | a knowing nod
### s reed
- 152: face: smug slight
- 153: gesture: nod rendered
- 154: idle: lean shifts
### s7 (samw)
- 157: row: 7 (listening) | proud (clear) | a glance at Steve
### s samw
- 158: face: proud clear
- 159: keys head_yaw: start | looked | had | warthog | cut
### s7 (gambit)
- 162: row: 7 (listening) | smug (slight) | weight shifts (habit)
### s gambit
- 163: face: smug slight
- 164: idle: roll shifts
### s7 (nightcrawler)
- 167: row: 7 (listening) | sheepish (clear) | weight shifts; a glance at Steve
### s nightcrawler
- 168: face: sheepish clear
- 169: keys head_yaw: start | it | been | corpse | cut
- 170: idle: roll shifts
### s7 (mystique)
- 173: row: 7 (listening) | bored (slight) | unbothered
### s mystique
- 174: face: bored slight
- 175: idle: roll shifts
### s7 (yelena)
- 178: row: 7 (listening) | proud (clear) | a glance at Steve on "warthog"
### s yelena
- 179: face: proud clear
- 180: keys head_yaw: start | movie | rendered | through | warthog | cut
- 181: idle: roll shifts
### s7 (shangchi)
- 184: row: 7 (listening) | proud (clear) | a small nod
### s shangchi
- 185: face: proud clear
- 186: gesture: nod corpse
- 187: idle: roll shifts
### s8 (samw)
- 190: row: 8 "Then... then why are you here? Why are any of us here?" | hopeful slight -> sad s
### s samw
- 191: face: hopeful slight | sad slight why are any
- 192: L: shield up start | shield up why are you | rest why are you
- 193: keys head_yaw: start | why are any | why are any | of us here | of us here
### s8 (yelena)
- 196: row: 8 (listening): behind Sam Wilson, in shot | sad (slight) | looks down at Sam Wilso
### s yelena
- 197: face: sad slight
- 198: keys head_yaw: start | then | why are any | of us here | cut
- 199: keys gaze: start | then | why are any | of us here
- 200: idle: roll shifts
### s9 (doom)
- 203: row: 9 "I could not tell you. The script is fucking terrible." | mask (none) | shrug big 
### s doom
- 204: both: rest start | arms up could | arms up script | slap terrible | slap cut | rest cut # held on his
- 205: body: dip terrible terrible
- 206: keys shoulders: start | could | script | terrible | terrible
### s10 (thor)
- 209: row: 10 "The script is really terrible, you guys." | defeated (clear) | Sam, 19 Dec: "it
### s thor
- 210: face: defeated clear
- 211: R: rest start | rest script | g shrug script | g shrug terrible | rest guys # an open hand out his si
- 212: gesture: head shake really
- 213: keys head_yaw: start | terrible | you | guys | guys
- 214: body: slump terrible
- 215: keys shoulders: start | really | terrible | cut
### s10 (reed)
- 218: row: 11 "Literally so bad." | sheepish (clear) | turns to Thor as he speaks, then back t
### s reed
- 219: face: sheepish clear
- 220: L: rest start | rest literally | palm wide literally | palm wide bad | palm wide cut | rest cut # hel
- 221: keys head_yaw: start | literally | literally | literally | so | cut
- 222: gesture: nod so
### s10 (steve)
- 225: row: 10 (listening): the others look at whoever speaks, Thor and then Reed, each in the
### s steve
- 226: face: defeated clear
- 227: keys head_yaw: start | script | really | guys | guys | cut
- 228: gesture: nod terrible
- 229: body: slump really
### s10 (cyclops)
- 232: row: 10 (listening) | defeated (clear) | looks to Thor, then Reed; nod (slow)
### s cyclops
- 233: face: defeated clear
- 234: keys head_yaw: start | the | is | guys | guys | cut
- 235: gesture: nod terrible
### s10 (samw)
- 238: row: 10 (listening) | sheepish (clear) | looks to Thor, then across to Reed; nod, the sh
### s samw
- 239: face: sheepish clear
- 240: keys head_yaw: start | script | really | guys | guys | cut
- 241: gesture: nod terrible
### s10 (gambit)
- 244: row: 10 (listening) | defeated (clear) | looks to Thor; poster pose loosening
### s gambit
- 245: face: defeated clear
- 246: keys head_yaw: start | script | really | cut
- 247: body: slump terrible
- 248: idle: roll shifts
### s10 (nightcrawler)
- 251: row: 10 (listening) | sheepish (clear) | looks to Thor, then Reed; nod
### s nightcrawler
- 252: face: sheepish clear
- 253: keys head_yaw: start | the | script | guys | guys | cut
- 254: gesture: nod terrible
### s10 (mystique)
- 257: row: 10 (listening) | defeated (clear) | poster pose loosening; unbothered, no glanc
### s mystique
- 258: face: defeated clear
- 259: body: slump really
- 260: idle: roll shifts # her habit carries on frozen s without it
### s10 (yelena)
- 263: row: 10 (listening) | sheepish (clear) | looks to Thor, then Reed; nod
### s yelena
- 264: face: sheepish clear
- 265: keys head_yaw: start | really | terrible | guys | guys | cut
- 266: gesture: nod terrible
### s10 (shangchi)
- 269: row: 10 (listening) | defeated (clear) | looks to Thor, then Reed; poster pose loose
### s shangchi
- 270: face: defeated clear
- 271: keys head_yaw: start | is | terrible | guys | guys | cut
- 272: body: slump terrible
### s11 (doom)
- 275: row: 12 "Fuck this. Let's go on a rollercoaster." | mask (none) | NEW gesture: a wave-of
### s doom
- 276: R: rest start | wave in fuck | wave out this | rest let's | arms open rollercoaster | arms open rolle
- 277: L: rest start | rest let's | arms open rollercoaster | arms open rollercoaster
- 278: body: lean rollercoaster
### s12 (doom)
- 281: row: 13 (screams) | all: proud big / startled big, mouths open, screaming with joy | arm
### s doom
- 282: code: the riders dumbsday_coaster: the passed ride's arms up bumps wind; every hero seated in the car

(The shared code this film uses, 484 files, is mapped in story/dumbsday-page-shared.md: show and find search it too; do not read it whole.)
