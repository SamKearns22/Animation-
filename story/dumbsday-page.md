# dumbsday: the page a notes round reads (python3 source/page.py dumbsday; regenerate after any edit)

Read this, then only the lines a note points to (`page.py FILM find "note words"`).


## dumbsday.py (486 lines)
- 57: HERE (data)
- 76: NAME (data)
- 77: HAS (data)
- 78: TITLE (data)
- 79: TITLE_AT (data)
- 80: CAST (data)
- 81: LOOKS_AT (data)
- 82: FAMOUS (data)
- 84: CUT_RESTS_OK (data)
- 87: LINES (data)
- 107: SHOTS (data)
- 114: BENCHMARK (data)
- 128: SHOT_CAST (data)
- 132: DUR (data)
- 133: THUMP (data)
- 134: HOOK (data)
- 135: SUBS_IN_PICTURE (data)
- 136: PIECE_FIX (data)
- 137: KEEP_CLEAR (data)
- 138: PROP_SIZES (data)
- 139: OUTFIT (data)
- 140: HEIGHTS (data)
- 142: ALLOWED_CONTACTS (data)
- 143: ALLOWED_POPS (data)
- 144: SET_EXCLUDE (data)
- 145: TOUCHES (data)
- 146: FREE_MOVES (data)
- 147: RESTS (data)
- 148: SOUND_SOURCES (data)
- 154: EFFECTS (data)
- 155: JOKE_PROPS (data)
- 156: ORDER_SWAPS (data)
- 163: NECK_Y (data)
- 164: PX_M (data)
- 165: XS (data)
- 166: BLACK_AT (data)
- 174: TRACK (data)
- 176: BLINKS (data)
- 179: `shot_of` 
- 183: `cam_for` The shot's camera from the plan (dumbsday_plan.CAMS, through dumbsday_set.cam); the coaster's comes from the
- 191: `state` Everything about one person at time t: look, arms, mouth, blink. Logs their eyeline for the check.
- 210: `mouths_seen` Every face on screen at t with its mouth as drawn, for the script and mouth audit (voices.py, rule 7):
- 218: `visible` 
- 222: `background` The set, in Satire style: flat colour, one outline, hand-cut corners (never ruler-straight clip-art).
- 244: `picture` The frame WITHOUT captions or title (those go on last, so wording notes never re-render a picture).
- 259: _T (data)
- 262: `draw_order` Rule 57: the names picture(t) draws, back to front (keep it in step with picture: sort effects, smoke and peop
- 271: `caption_at` 
- 275: `overlay` 
- 285: `frame_image` 
- 289: `soundtrack` 
- 309: `checks` Plan checks: seconds. Raises on the first batch of faults; prints the subtitles to proofread.
- 343: `project` 
- 349: `scene` 
- 365: `title_check` The title must not cover anyone: the title and each person alone, on a frame where the title shows.
- 379: `audits` The general audit: each person alone over every frame they are on screen, the actions on every frame,
- 409: `cast_sheet` Everyone side by side, with the body landmarks (waist, hips, knee) drawn across to check the clothes against,
- 428: `LINE_SUBJECTS` Each of the cast alone, large, for the line-work check (linecheck.py).
- 439: `main` 

## dumbsday_doom.py (311 lines)
- 34: HERE (data)
- 46: SLOT (data)
- 48: DOOM (data)
- 53: `_ell` 
- 58: `hood_back` The hood's outside: a soft point above the head, wide at the temples, falling onto the shoulders.
- 74: `mask` The steel mask (02, 03): brow band, eye slots, nose ridge, cheek seams, mouth slot with grille, rivets.
- 110: `doom_head` 
- 118: `doom_torso` The panelled chest plate (a 4 x 5 grid of square panels, each with an engraved square), its raised border, and
- 151: `cloak_back` The cloak hanging behind him from the shoulders to below his feet, plain (its swing: the practice chat). Seen
- 164: `mantle` The cloak over his shoulders: a dark green mantle from the hood down over the shoulder caps.
- 175: `brooches` Two big round engraved silver brooches at the chest plate's top corners (02: about a third of the plate's
- 202: `gauntlets` Steel forearm guards from just below the elbow to the wrist, flaring into a cuff at the elbow end.
- 223: `arms_out` The grand pose (02, 03): both arms out wide and a little down, palms open; k 0..1 from hanging.
- 236: `bob` The float: a slow bob of 3 cm, once every 2.4 s.
- 241: `shadow` His shadow on the mud straight below him (the float reads by the gap between his hem and it): a flat dark
- 254: `put` Doom floating at plan point (x, z), `lift` metres up (dumbsday_plan.LIFT), through the camera: the cloak behin
- 281: `sheet` Doom alone at full size (no set: plain grey), hanging and in the grand pose, beside the trailer stills at the

## dumbsday_hairfit.py (59 lines)
- 19: R (data)
- 21: P (data)
- 22: B (data)
- 23: `make` 
- 33: `build` 
- 42: `ev` 

## dumbsday_heads.py (118 lines)
- 15: HERE (data)
- 16: ROOT (data)
- 18: SRC (data)
- 19: REF (data)
- 20: ORDER (data)
- 21: SHOWN (data)
- 26: NOT_YET (data)
- 29: REDO (data)
- 30: REFS (data)
- 40: `cast` The people file's heroes with facepick's head `variant` (before Sam picks).
- 57: `tile` Head and shoulders as the film draws them.
- 70: `sheet` 

## dumbsday_plan.py (70 lines)
- 18: LIFT (data)
- 19: DOOM_AT (data)
- 20: HEROES (data)
- 32: SPEAKERS (data)
- 33: SENTINELS (data)
- 39: SENTINEL_H (data)
- 40: FOUNTAIN (data)
- 43: `_single` A chest-up close single of a hero, from Doom's side of them, the same side of the line as the wide cameras.
- 49: CAMS (data)
- 60: PLAN (data)

## dumbsday_props.py (243 lines)
- 22: HERE (data)
- 31: SHIELD_R (data)
- 32: HEAD (data)
- 33: HANDLE (data)
- 36: `_ss` 
- 40: `_poly` 
- 51: `_unit` 
- 56: `_basis` 
- 64: `shield` The shield at `centre` (m) facing `normal` (its front), star point towards `up`. Returns its outline points
- 108: `_box_faces` The six faces of a box (centre c, axes ax = (x, y, z) unit vectors, sizes sz), each (corners, normal).
- 120: `_cyl` 
- 134: `mjolnir` Mjolnir held at `grip` (the handle's middle, m), the handle running along `shaft` towards the head, the head's
- 208: `sheet` Each prop alone, close, at three angles, beside its photo (rule 100).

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

## dumbsday_set.py (522 lines)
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
- 153: `ground` The muddy plain in flat bands, each fading further into the haze (aerial perspective in flat colour), with
- 183: `gravel` Gravel and small stones over the mud near the heroes (01, 55): flat chips, each in one of four stone tones,
- 204: `tufts` Dead grass in tufts over the mud (01): a few blades each, straw-grey, standing up from the ground.
- 233: `_blob` Points on a rough boulder (an ellipsoid pushed in and out), and the hull of what the lens sees.
- 246: `_hull` 
- 250: `rock` A boulder: lit face, a shadow side away from the hazy sun, one outline.
- 268: `rocks` Rocks and boulders scattered across the plain, none where anyone stands or Doom floats (kept 2 m clear).
- 282: `slab` A broken slab or a piece of wreckage lying at a tilt, half sunk in the mud (46, 47): a tilted box.
- 310: `_rot` 
- 318: `slabs` 
- 332: `_cyl_draw` An upright cylinder, or a frustum (r at the bottom, r1 at the top: a bowl), lit side, shadow side, top.
- 352: `fountain` The dead fountain behind the heroes (01, 55): a wide low basin, a pedestal, an upper bowl, a smaller top bowl
- 384: `tree` A bare dead tree (03): a crooked trunk and a few forked branches, dark, drawn as an upright card facing the
- 414: `trees` 
- 420: `scrub` Low dark scrub and hedges at the edges of the field (01's dark hedges behind the group): lumpy, no detail.
- 435: `smoke` Low smoke and dust drifting across the plain (46, 47): long lumpy banks lying on the ground, translucent,
- 455: `sentinels` Every Sentinel (dumbsday_sentinel), each its own sway; the two behind Doom (sentinel_dL, _dR) sag in shot 8.
- 466: `items` 
- 470: `TUFTS_ITEMS` 
- 474: `render` The battlefield through camera c on img (1080 x 1920 times B.SS); `people`: [(world point, draw(img, c))]
- 487: `frame` 
- 492: `standins` Grey upright stand-ins (1.8 m capsules) where the plan puts each person: for my own framing look only.
- 506: `sheet` The empty battlefield from each camera, side by side (full frames at half size).

## dumbsday-people.txt (10 people; a note on a person changes their lines)
- 13: steve (Steve Rogers (Chris Evans). Film look (trailer stills , ): wavy hair to about the shoulders, full beard.): head: house evans, hair back, look detail; house: cut dd_steve_b, lip_k , crown , mouth_max ; hair colour: ; lips: ; beard: short ; body: , man; outfit: jumper , shirt , no tie, trousers , shoes
- 25: thor (Thor (Chris Hemsworth): short swept hair, short full beard (trailer still ).): head: house hemsworth, hair swept, look detail; house: cut dd_thor_b, face_k , jaw_k , lip_k , mouth_max , brow_c ; hair colour: ; skin: ; lips: ; beard: short ; body: , man, neck ; outfit: jumper , shirt , no tie, trousers , shoes
- 37: cyclops (Cyclops (James Marsden): short swept hair; the ruby visor over the eyes (build chat).): head: house marsden, hair swept, look detail; house: cut side_part, visor; hair colour: ; body: , man; outfit: jumper , shirt , no tie, trousers , shoes
- 46: reed (Reed Richards (Pedro Pascal): swept-back greying hair, moustache (trailer still ).): head: house pascal, hair back, look detail; house: cut dd_reed_b, age_boost , mouth_max , lip_k , brow_c , set_brow_slope , lid , tash_droop , tash_thick , jaw_k , eye_scale ; hair colour: ; skin: ; lips: ; beard: moustache ; body: , man; outfit: suit , shirt , no tie, trousers , shoes
- 62: samwilson (Sam Wilson (Anthony Mackie): close-cropped hair, thin moustache and goatee (trailer still ).): head: house mackie, hair swept, look detail; house: cut crop; hair colour: ; beard: goatee ; body: , man; outfit: jumper , shirt , no tie, trousers , shoes
- 72: gambit (Gambit (Channing Tatum): line-up only, front on, silent.): head: house tatum, hair swept, look detail; house: cut dd_gambit_b, headband , band_over; hair colour: ; skin: ; body: , man; outfit: suit , shirt , no tie, trousers , shoes
- 82: shangchi (Shang-Chi (Simu Liu): clean-shaven in the film; line-up only, silent.): head: house simu-liu, hair swept, look detail; house: cut dd_shangchi_b, age_boost , rest_frown ; hair colour: ; body: , man; outfit: jumper , shirt , no tie, trousers , shoes
- 91: mystique (Mystique (Rebecca Romijn): blue skin, red hair slicked straight back; line-up only, silent.): head: house romijn, hair back, look detail; house: cut dd_mystique_b, iris_c , brow_c , brow_thick , scales , tiara ; skin: hair colour: ; lips: ; body: , woman; outfit: jumper , shirt , no tie, trousers , shoes
- 102: nightcrawler (Nightcrawler (Alan Cumming): deep blue skin, near-black blue hair; crouched in the line-up, silent.): head: house cumming, hair swept, look detail; house: cut dd_nightcrawler_b, iris_c , iris_r , pupil_r , brow_c , beard , markings , ear_point ; skin: hair colour: ; lips: ; body: , man; outfit: jumper , shirt , no tie, trousers , shoes
- 113: beast (Beast (Kelsey Grammer): blue fur all over (the fur head is NEW, see above); line-up only, silent.): head: house grammer, hair back, look detail; house: cut dd_beast_b, fur , ear_point , eye_scale , iris_c , brow_c , brow_thick ; skin: hair colour: ; body: , man; outfit: jumper , shirt , no tie, trousers , shoes

(The shared code this film uses, 437 files, is mapped in story/dumbsday-page-shared.md: show and find search it too; do not read it whole.)
