# dumbsday: the page a notes round reads (python3 source/page.py dumbsday; regenerate after any edit)

Read this, then only the lines a note points to (`page.py FILM find "note words"`).


## dumbsday.py (723 lines)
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
- 109: SHOTS (data)
- 116: BENCHMARK (data)
- 130: SHOT_CAST (data)
- 134: DUR (data)
- 135: THUMP (data)
- 136: HOOK (data)
- 137: SUBS_IN_PICTURE (data)
- 138: PIECE_FIX (data)
- 139: KEEP_CLEAR (data)
- 140: PROP_SIZES (data)
- 141: OUTFIT (data)
- 142: HEIGHTS (data)
- 144: ALLOWED_CONTACTS (data)
- 145: ALLOWED_POPS (data)
- 146: SET_EXCLUDE (data)
- 147: TOUCHES (data)
- 148: FREE_MOVES (data)
- 149: RESTS (data)
- 150: SOUND_SOURCES (data)
- 156: EFFECTS (data)
- 157: JOKE_PROPS (data)
- 158: ORDER_SWAPS (data)
- 165: NECK_Y (data)
- 166: PX_M (data)
- 167: XS (data)
- 168: BLACK_AT (data)
- 176: TRACK (data)
- 178: BLINKS (data)
- 181: `shot_of` 
- 185: `cam_for` The shot's camera from the plan (dumbsday_plan.CAMS, through dumbsday_set.cam); the coaster shot's is the ride
- 200: ACT_ID (data)
- 201: ACT_SPAN (data)
- 202: T (data)
- 207: `act_of` 
- 211: `word_at` When line n reaches `words` (the k-th time) on the stand-in timing (each word's share of the line by its
- 233: `face_sp` The moves kit's seam: who's build, lips on their own lines, blinks (the feeling is laid over it by the kit).
- 246: `screen_s` views.person's scale for who in the shot's camera (the moves kit sizes head moves from it).
- 260: `_acting_side` 
- 273: _MOVES (data)
- 276: `acted` (sp, joints, head yaw) for who at t from the moves file, or None when the shot has no block for them.
- 288: `state` One hero at time t: their people-file look, mouth (lip sync), blink, and the moves file's face (the feeling
- 295: `pose_of` (joints, head yaw) for who at t: the moves file's, else standing (Doom: his grand pose).
- 306: `_at` 
- 313: ACTION (data)
- 318: GUARD (data)
- 327: HEADK (data)
- 328: _ARMS_KEPT (data)
- 331: `action_pose` The line-up's joints in the action stance (the moves file's arm gesture, if any, is kept).
- 368: `in_shot` Who the shot shows (SHOT_CAST by shot number; the line-up and Doom shots by camera).
- 380: `_hero_item` A hero standing at their plan mark facing Doom (north), drawn through the 3D camera at their true distance;
- 435: _CAPE (data)
- 438: `lightning_level` How strong Thor's crackle is at t (0-1): a small crackle while he stands (Sam's Q4: his habit), the flare on
- 449: `lightning` Thor's lightning round his free hand (picture px at the hand, s the person's scale): jagged white-blue bolts,
- 483: `_doom_item` 
- 490: `people_at` 
- 500: `mouths_seen` Every face on screen at t with its mouth as drawn (voices.py, rule 7). Doom wears a mask: no mouth.
- 505: `picture` The frame WITHOUT captions or title: the battlefield in 3D (dumbsday_set.render) with the people in depth orde
- 525: _T (data)
- 528: `draw_order` Rule 57: back to front, as dumbsday_set.render sorts by distance from the camera.
- 540: `caption_at` 
- 544: `overlay` 
- 554: `frame_image` 
- 558: `soundtrack` 
- 578: `checks` Plan checks: seconds. Raises on the first batch of faults; prints the subtitles to proofread.
- 609: `alone` who drawn alone at t through the shot's camera (the battlefield shots; the coaster's riders are its own).
- 622: `title_check` The title must not cover a face: the title and each person in shot 1 alone, on a frame where it shows.
- 630: `audits` The general audit: each person alone over every frame (every `step`th drawing) they are on screen, the
- 654: `cast_sheet` Dumbsday's cast sheet is the costume sheet (front and turned, every hero): source/dumbsday_costume_sheet.py
- 662: `LINE_SUBJECTS` Each of the cast alone, large, for the line-work check (linecheck.py).
- 673: `main` 

## dumbsday_coaster.py (336 lines)
- 13: HERE (data)
- 18: SECS (data)
- 34: CAR_OF (data)
- 35: CARS (data)
- 36: GAP (data)
- 39: `riders` 
- 50: _MAKE (data)
- 53: `make_cloths` Doom's hood opens wider and higher than the practice's, so its rim clears the whole mask (Sam, 18 Dec: his fac
- 70: `_park` 
- 94: _THINGS (data)
- 97: `_draw_thing` 
- 150: `background` The park: sky and clouds, far hills, a flat green ground with paths, then everything standing on it, far first
- 196: _SIM (data)
- 199: `car_at` Car c's state at clip time tc: the same track GAP * c metres further back (it meets each bump and the drop
- 210: `_frame_of` coaster_practice.frame_of, in the rider's own car.
- 225: `_simulate` coaster_practice.simulate, but one job after another inside a render worker (animatic chat 1: the engine's
- 242: _SIM_POOL (data)
- 246: `_ready` 
- 254: `draw` The train at drawing i: the back car first, each car's tub, its row 2, row 1's seat back, row 1, then its
- 314: `camera` 
- 318: `frame` The shot's frame at shot time tc (s), RGBA 1080 x 1920.

## dumbsday_costume_sheet.py (64 lines)
- 24: HEADLESS (data)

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

## dumbsday_plan.py (83 lines)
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
- 73: PLAN (data)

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

## dumbsday_stills.py (34 lines)
- 14: `still` 
- 20: `sheet` 

## dumbsday-people.txt (10 people; a note on a person changes their lines)
- 13: steve (Steve Rogers (Chris Evans). Film look (trailer stills , ): wavy hair to about the shoulders, full beard.): head: house evans, hair back, look detail; house: cut dd_steve_b, lip_k , crown , mouth_max ; hair colour: ; lips: ; beard: short ; body: , man; outfit: jumper , sleeves short, trousers , shoes extras: tee_belt
- 26: thor (Thor (Chris Hemsworth): short swept hair, short full beard (trailer still ).): head: house hemsworth, hair swept, look detail; house: cut dd_thor_b, face_k , jaw_k , lip_k , mouth_max , brow_c ; hair colour: ; skin: ; lips: ; beard: short ; body: , man, neck ; outfit: jumper , sleeves , trousers , shoes extras: thor, bracers
- 38: cyclops (Cyclops (James Marsden): short swept hair; the ruby visor over the eyes (build chat).): head: house marsden, hair swept, look detail; house: cut side_part, visor; hair colour: ; body: , man; outfit: jumper , trousers , shoes extras: cyclops, stripes
- 47: reed (Reed Richards (Pedro Pascal): swept-back greying hair, moustache (trailer still ).): head: house pascal, hair back, look detail; house: cut dd_reed_b, age_boost , mouth_max , lip_k , brow_c , set_brow_slope , lid , tash_droop , tash_thick , jaw_k , eye_scale ; hair colour: ; skin: ; lips: ; beard: moustache ; body: , man; outfit: jumper , trousers , shoes extras: reed
- 63: samwilson (Sam Wilson (Anthony Mackie): close-cropped hair, thin moustache and goatee (trailer still ).): head: house mackie, hair swept, look detail; house: cut crop; hair colour: ; beard: goatee ; body: , man; outfit: jumper , trousers , shoes extras: cap
- 73: gambit (Gambit (Channing Tatum): line-up only, front on, silent.): head: house tatum, hair swept, look detail; house: cut dd_gambit_b, headband , band_over; hair colour: ; skin: ; body: , man; outfit: jumper , trousers , shoes extras: gambit
- 83: shangchi (Shang-Chi (Simu Liu): clean-shaven in the film; line-up only, silent.): head: house simu-liu, hair swept, look detail; house: cut dd_shangchi_b, age_boost , rest_frown ; hair colour: ; body: , man; outfit: jumper , sleeves , trousers , shoes extras: shangchi, rings
- 92: mystique (Mystique (Rebecca Romijn): blue skin, red hair slicked straight back; line-up only, silent.): head: house romijn, hair back, look detail; house: cut dd_mystique_b, iris_c , brow_c , brow_thick , scales , tiara ; skin: hair colour: ; lips: ; body: , woman; outfit: jumper , trousers , shoes extras: mystique
- 103: nightcrawler (Nightcrawler (Alan Cumming): deep blue skin, near-black blue hair; crouched in the line-up, silent.): head: house cumming, hair swept, look detail; house: cut dd_nightcrawler_b, iris_c , iris_r , pupil_r , brow_c , beard , markings , ear_point ; skin: hair colour: ; lips: ; body: , man; outfit: jumper , trousers , shoes
- 114: yelena (Yelena Belova (Florence Pugh), in Beast's place (Sam, Dec: "I also feel like Florence Pugh's character): head: house pugh, hair swept, look detail; house: cut dd_yelena_a, mouth_max , brow_c , brow_thick , brow_taper , lashes , iris_c ; hair colour: ; skin: ; lips: ; body: , woman; outfit: jumper , trousers , shoes extras: tactical

## dumbsday-moves.txt (111 lines; a note on a move changes its line: open that line)
### s1 (steve)
- 23: row: 1 "Hey, Doomsday. We're here to stop you..." | proud (clear), grin as in the still 
### s steve
- 24: face: proud clear
- 25: R: rest start | rest here | hammer point stop | hammer point everything | rest everything
- 26: L: rest start | rest some | palm open reason | palm open cut | rest cut # held through the cut rule
- 27: body: lean stop everything
- 28: keys shoulders: some | reason | reason | reason
- 29: idle: roll shifts
### s1 (thor)
- 32: row: 1 (listening): the other 10 | proud (clear) | poster poses, habits; heads turn to St
### s thor
- 33: face: proud clear
- 34: keys head_yaw: start | Hey | here | stop
- 35: idle: roll shifts
### s1 (cyclops)
- 38: row: 1 (listening) | proud (clear) | still; glance at Steve
### s cyclops
- 39: face: proud clear
- 40: keys head_yaw: start | Hey | here | stop
### s1 (reed)
- 43: row: 1 (listening) | proud (clear) | folds and unfolds his arms (habit: lean shifts); gla
### s reed
- 44: face: proud clear
- 45: keys head_yaw: start | Hey | here | stop
- 46: idle: lean shifts
### s1 (samw)
- 49: row: 1 (listening) | proud (clear) | shield arm settles; glance at Steve
### s samw
- 50: face: proud clear
- 51: L: shield up start | shield up Hey | rest here
- 52: keys head_yaw: start | Hey | here | stop
### s1 (gambit)
- 55: row: 1 (listening) | proud (clear) | weight shifts (habit); glance at Steve
### s gambit
- 56: face: proud clear
- 57: keys head_yaw: start | Hey | here | stop
- 58: idle: roll shifts
### s1 (nightcrawler)
- 61: row: 1 (listening) | proud (clear) | weight shifts (habit); glance at Steve
### s nightcrawler
- 62: face: proud clear
- 63: keys head_yaw: start | Hey | here | stop
- 64: idle: roll shifts
### s1 (mystique)
- 67: row: 1 (listening) | proud (clear) | shifts her weight (habit); glance at Steve
### s mystique
- 68: face: proud clear
- 69: keys head_yaw: start | Hey | here | stop
- 70: idle: roll shifts
### s1 (yelena)
- 73: row: 1 (listening) | proud (clear) | weight shifts; glance at Steve
### s yelena
- 74: face: proud clear
- 75: keys head_yaw: start | Hey | here | stop
- 76: idle: roll shifts
### s1 (shangchi)
- 79: row: 1 (listening) | proud (clear) | wrist rings glow (habit); glance at Steve
### s shangchi
- 80: face: proud clear
- 81: keys head_yaw: start | Hey | here | stop
- 82: idle: roll shifts
### s2 (doom)
- 85: row: 2 "Um. That wasn't me. I didn't do that." | mask (none) | starts arms out as the sti
### s doom
- 86: both: grand start | grand Um | hang fwd Um | rest Um
- 87: body: slump Um
- 88: gesture: palms up do # its settle falls after the cut rule
### s3 (thor)
- 91: row: 3 "Don't lie to us. We know..." | furious slight -> irritated, eyes on Doom | point 
### s thor
- 92: face: furious slight | irritated slight know
- 93: R: rest start | rest lie | jab fist lie | jab lie | jab us | jab fist us | rest know | rest turd | ja
- 95: body: lean lie us
- 96: idle: roll shifts
### s4 (cyclops)
- 99: row: 4 "Everything looks flat and cheap and muddy." | irritated slight (mouth sour) | 
### s cyclops
- 100: face: irritated slight
- 101: R: rest start | visor everything | visor cheap | rest muddy # back down well before the cut rule
- 102: gesture: head shake slight muddy
### s5 (reed)
- 105: row: 5 "Only a villain would turn millions..." | smug slight | palms up (one hand opening
### s reed
- 106: face: smug slight
- 107: R: rest start | palm up chest millions | palm wide millions millions | jab fist cutscene | jab cutsce
- 108: L: rest start | palm up chest millions | rest playstation # chest height: the low palm read as a reac
- 109: idle: roll shifts
### s6 (doom)
- 112: row: 6 "I literally don't know what to tell you..." | mask (none) | palms up (both, elbow
### s doom
- 113: both: rest start | rest don't | palms out near know | palms out near disney | rest films
- 114: R: rest nothing | g chest nothing | g chest it | rest it
### s7 (samw)
- 117: row: 7 "Then... then why are you here? Why are we here?" | hopeful slight -> sad slight |
### s samw
- 118: face: hopeful slight | sad slight why are we
- 119: L: shield up start | shield up why are you | rest why are you
- 120: keys head_yaw: start | why are we | why are we | we here | we here
### s8 (doom)
- 123: row: 8 "The script is terrible! I honestly couldn't tell you!" | mask (none) | shrug big 
### s doom
- 124: both: rest start | arms up terrible | arms up couldn't | slap tell | slap cut | rest cut # held on hi
- 125: body: dip tell tell
- 126: keys shoulders: start | terrible | couldn't | tell | tell
### s9 (thor)
- 129: row: 9 "The script is really bad, guys." | defeated (clear) | slump (slight); lightning d
### s thor
- 130: face: defeated clear
- 131: body: slump really
- 132: keys shoulders: start | really | bad | cut
### s9 (reed)
- 135: row: 10 "Literally so bad." | sheepish (clear) | nod
### s reed
- 136: face: sheepish clear
- 137: gesture: nod so
### s9 (steve)
- 140: row: 9 (listening): the other 10 | defeated / sheepish (clear) | nod (slow), poster pose
### s steve
- 141: face: defeated clear
- 142: gesture: nod bad
- 143: body: slump really
### s9 (cyclops)
- 146: row: 9 (listening) | defeated (clear) | nod (slow)
### s cyclops
- 147: face: defeated clear
- 148: gesture: nod bad
### s9 (samw)
- 151: row: 9 (listening) | sheepish (clear) | nod, the shield arm hangs
### s samw
- 152: face: sheepish clear
- 153: gesture: nod bad
### s9 (gambit)
- 156: row: 9 (listening) | defeated (clear) | poster pose loosening
### s gambit
- 157: face: defeated clear
- 158: body: slump bad
- 159: idle: roll shifts
### s9 (nightcrawler)
- 162: row: 9 (listening) | sheepish (clear) | nod
### s nightcrawler
- 163: face: sheepish clear
- 164: gesture: nod bad
### s9 (mystique)
- 167: row: 9 (listening) | defeated (clear) | poster pose loosening
### s mystique
- 168: face: defeated clear
- 169: body: slump really
- 170: idle: roll shifts # her habit carries on frozen s without it
### s9 (yelena)
- 173: row: 9 (listening) | sheepish (clear) | nod
### s yelena
- 174: face: sheepish clear
- 175: gesture: nod bad
### s9 (shangchi)
- 178: row: 9 (listening) | defeated (clear) | poster pose loosening; rings dim
### s shangchi
- 179: face: defeated clear
- 180: body: slump bad
### s10 (doom)
- 183: row: 11 "Fuck this. Let's go on a rollercoaster." | mask (none) | NEW gesture: a wave-of
### s doom
- 184: R: rest start | wave in fuck | wave out this | rest let's | arms open rollercoaster | arms open rolle
- 185: L: rest start | rest let's | arms open rollercoaster | arms open rollercoaster
- 186: body: lean rollercoaster
### s11 (doom)
- 189: row: 12 (screams) | all: proud big / startled big, mouths open, screaming with joy | arm
### s doom
- 190: code: the riders dumbsday_coaster: the passed ride's arms up bumps wind; every hero seated in the car

(The shared code this film uses, 442 files, is mapped in story/dumbsday-page-shared.md: show and find search it too; do not read it whole.)
