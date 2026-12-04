# huangderful: the page a notes round reads (python3 source/page.py huangderful; regenerate after any edit)

Read this, then only the lines a note points to (`page.py FILM find "note words"`).


## huangderful.py (378 lines)
- 36: CAST (data)
- 37: CAM2 (data)
- 38: BEAT (data)
- 38: MOST (data)
- 39: FONT (data)
- 40: OPEN (data)
- 41: END (data)
- 43: DANCERS (data)
- 47: PHASE (data)
- 48: AMP (data)
- 49: SWAY (data)
- 50: SMILE (data)
- 51: WATCH (data)
- 53: `reach` Hand at `deg` from straight down, outward (90 level, 180 straight up), `r` units from the shoulder.
- 58: `dancer_pose` A six-move Christmas routine, one move a bar (four beats), each dancer a touch off the beat and a touch bigger
- 103: FACE_HUANG (data)
- 104: CHEST (data)
- 105: T0 (data)
- 106: WALK (data)
- 108: `_wide` A hand spec at `deg` from straight down, out to the side (90 level, 180 straight up), palm open.
- 113: `_arm_track` (t, deg, r) keys for one arm: the whole first line, beat by beat.
- 129: ARMS (data)
- 131: `_deg_at` 
- 138: `huang_state` (x, z, pose joints, mouth, extras) for Jensen Huang; None before he steps out.
- 179: `santa_hat` 
- 188: `shadow` 
- 192: `person_item` 
- 231: `hook` 
- 247: LINES (data)
- 251: SHOW (data)
- 252: LF (data)
- 252: TF (data)
- 254: `lyric_layout` Words in centred rows (about 940 px wide); each entry is (word, time, x0, x1, baseline y).
- 268: `post` 
- 308: NAME (data)
- 309: HAS (data)
- 310: SHOTS (data)
- 311: SHOT_CAST (data)
- 312: DUR (data)
- 312: BLACK_AT (data)
- 313: HOOK (data)
- 314: SHOT_MARKS (data)
- 316: `_face_box` box_at(t) for a person's head on the frame (the Hook Text must never cover it).
- 332: KEEP_CLEAR (data)
- 334: `frame_image` One whole frame at t (the set, the people, the sing-along words), as the render draws it.
- 342: `picture` The frame without the title and sing-along words (the board and the checks read the clean picture).
- 351: `caption_at` The sing-along words on screen at t (one line).
- 357: `people_at` Where everyone stands at t (for the clip check): name, x, z.
- 364: `clip_check` 

## huangderful-people.txt (7 people; a note on a person changes their lines)
- 3: huang (Jensen Huang, NVIDIA's founder and boss: silver hair swept up and back, thin half-rim glasses, the broad): head: house huang, hair back, look detail; outfit: jumper , shirt , no tie; extras: leather; trousers: ; shoes: ; body: , man
- 12: mei (Dancer mei (invented; red floral dress, long hair family)): body: , woman, shoulders , build woman; skin: hair: long, ; face: face_wide , eye_size , nose_long , jaw_wide , chin_long ; eyes: lips: brows: , width lashes nose: small soft; outfit: dress , dress , sleeves short, trousers , shoes ; extras: skirt, flowers
- 20: lin (Dancer lin (invented; red floral dress, long hair family)): body: , woman, shoulders , build woman; skin: hair: long, ; face: face_wide , chin_long , eye_tilt , lip_top , nose_long ; eyes: lips: brows: , width lashes nose: straight soft; outfit: dress , dress , sleeves short, trousers , shoes ; extras: skirt, flowers
- 28: xia (Dancer xia (invented; red floral dress, long hair family)): body: , woman, shoulders , build woman; skin: hair: bob, ; face: face_wide , nose_long , eye_size , jaw_wide , lip_top ; eyes: lips: brows: , width lashes nose: button soft; outfit: dress , dress , sleeves short, trousers , shoes ; extras: skirt, flowers
- 36: yan (Dancer yan (invented; red floral dress, long hair family)): body: , woman, shoulders , build woman; skin: hair: pony, ; face: jaw_wide , chin_long , eye_tilt , eye_size , nose_long ; eyes: lips: brows: , width lashes nose: snub soft; outfit: dress , dress , sleeves short, trousers , shoes ; extras: skirt, flowers
- 44: jing (Dancer jing (invented; red floral dress, long hair family)): body: , woman, shoulders , build woman; skin: hair: long, ; face: face_wide , nose_long , eye_size , chin_long , lip_top ; eyes: lips: brows: , width lashes nose: small soft; outfit: dress , dress , sleeves short, trousers , shoes ; extras: skirt, flowers
- 52: hua (Dancer hua (invented; red floral dress, long hair family)): body: , woman, shoulders , build woman; skin: hair: bun, ; face: chin_long , jaw_wide , eye_tilt , eye_size , nose_long , face_wide ; eyes: lips: brows: , width lashes nose: straight soft; outfit: dress , dress , sleeves short, trousers , shoes ; extras: skirt, flowers

(The shared code this film uses, 344 files, is mapped in story/huangderful-page-shared.md: show and find search it too; do not read it whole.)
