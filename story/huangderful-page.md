# huangderful: the page a notes round reads (python3 source/page.py huangderful; regenerate after any edit)

Read this, then only the lines a note points to (`page.py FILM find "note words"`).


## huangderful.py (426 lines)
- 36: CAST (data)
- 37: CAM2 (data)
- 38: BEAT (data)
- 38: MOST (data)
- 39: FONT (data)
- 40: _FD (data)
- 41: TITLE_FONT (data)
- 41: SUB_FONT (data)
- 43: `mistletoe` A sprig of mistletoe for either end of the title: a short stem with pairs of rounded pale-green leaves in a fa
- 69: OPEN (data)
- 70: END (data)
- 74: `_edge` 
- 75: DANCERS (data)
- 79: PHASE (data)
- 80: AMP (data)
- 81: SWAY (data)
- 82: SMILE (data)
- 83: WATCH (data)
- 85: `reach` Hand at `deg` from straight down, outward (90 level, 180 straight up), `r` units from the shoulder.
- 90: `dancer_pose` A six-move Christmas routine, one move a bar (four beats), each dancer a touch off the beat and a touch bigger
- 135: FACE_HUANG (data)
- 136: CHEST (data)
- 137: T0 (data)
- 138: WALK (data)
- 140: `_wide` A hand spec at `deg` from straight down, out to the side (90 level, 180 straight up), palm open.
- 145: `_arm_track` (t, deg, r) keys for one arm: the whole first line, beat by beat.
- 161: ARMS (data)
- 163: `_deg_at` 
- 170: `huang_state` (x, z, pose joints, mouth, extras) for Jensen Huang; None before he steps out.
- 211: `santa_prop` The Santa hat as a HEAD PROP (Sam, 4 Dec, note 16; the section-2 chat found the old one slid over his eyes whe
- 241: `shadow` 
- 245: `person_item` 
- 274: `hook` 
- 290: LINES (data)
- 294: SHOW (data)
- 295: LF (data)
- 295: TF (data)
- 297: `lyric_layout` Words in centred rows (about 940 px wide); each entry is (word, time, x0, x1, baseline y).
- 311: `post` 
- 356: NAME (data)
- 357: HAS (data)
- 358: SHOTS (data)
- 359: SHOT_CAST (data)
- 360: DUR (data)
- 360: BLACK_AT (data)
- 361: HOOK (data)
- 362: SHOT_MARKS (data)
- 364: `_face_box` box_at(t) for a person's head on the frame (the Hook Text must never cover it).
- 380: KEEP_CLEAR (data)
- 382: `frame_image` One whole frame at t (the set, the people, the sing-along words), as the render draws it.
- 390: `picture` The frame without the title and sing-along words (the board and the checks read the clean picture).
- 399: `caption_at` The sing-along words on screen at t (one line).
- 405: `people_at` Where everyone stands at t (for the clip check): name, x, z.
- 412: `clip_check` 

## huangderful-people.txt (11 people; a note on a person changes their lines)
- 3: huang (Jensen Huang, NVIDIA's founder and boss: silver hair swept up and back, thin half-rim glasses, the broad): head: house huang, hair back, look detail; outfit: jumper , shirt , no tie; extras: leather; trousers: ; shoes: ; body: , man
- 12: mei (Dancer mei (invented; red floral dress, long hair family)): body: , woman, shoulders , build woman; skin: hair: long, ; face: face_wide , eye_size , nose_long , jaw_wide , chin_long ; eyes: lips: brows: , width lashes nose: small soft; outfit: dress , dress , sleeves short, trousers , shoes ; extras: skirt, flowers
- 20: lin (Dancer lin (invented; red floral dress, long hair family)): body: , woman, shoulders , build woman; skin: hair: long, ; face: face_wide , chin_long , eye_tilt , lip_top , nose_long ; eyes: lips: brows: , width lashes nose: straight soft; outfit: dress , dress , sleeves short, trousers , shoes ; extras: skirt, flowers
- 28: xia (Dancer xia (invented; red floral dress, long hair family)): body: , woman, shoulders , build woman; skin: hair: bob, ; face: face_wide , nose_long , eye_size , jaw_wide , lip_top ; eyes: lips: brows: , width lashes nose: button soft; outfit: dress , dress , sleeves short, trousers , shoes ; extras: skirt, flowers
- 36: yan (Dancer yan (invented; red floral dress, long hair family)): body: , woman, shoulders , build woman; skin: hair: pony, ; face: jaw_wide , chin_long , eye_tilt , eye_size , nose_long ; eyes: lips: brows: , width lashes nose: snub soft; outfit: dress , dress , sleeves short, trousers , shoes ; extras: skirt, flowers
- 44: jing (Dancer jing (invented; red floral dress, long hair family)): body: , woman, shoulders , build woman; skin: hair: long, ; face: face_wide , nose_long , eye_size , chin_long , lip_top ; eyes: lips: brows: , width lashes nose: small soft; outfit: dress , dress , sleeves short, trousers , shoes ; extras: skirt, flowers
- 52: hua (Dancer hua (invented; red floral dress, long hair family)): body: , woman, shoulders , build woman; skin: hair: bun, ; face: chin_long , jaw_wide , eye_tilt , eye_size , nose_long , face_wide ; eyes: lips: brows: , width lashes nose: straight soft; outfit: dress , dress , sleeves short, trousers , shoes ; extras: skirt, flowers
- 65: barlow (Senator Barlow (invented): tall, white hair combed to the side, navy suit, white shirt, red tie): body: , man; skin: hair: side, ; face: face_wide , jaw_wide , chin_long , nose_long ; eyes: brows: , width ; outfit: suit , shirt white, tie , trousers , shoes
- 72: dunmore (Senator Dunmore (invented): shorter and broad, grey hair thin on top, charcoal suit, pale blue shirt,): body: , man, shoulders , build stout, neck ; skin: hair: receding, ; face: face_wide , jaw_wide , chin_long ; eyes: brows: , width glasses: ; outfit: suit , shirt , tie , trousers , shoes
- 80: whitcombe (Senator Whitcombe (invented): older woman, silver-white bob, black jacket over a white top, black trousers): body: , woman, build woman; skin: hair: bob, ; face: face_wide , chin_long , nose_long ; eyes: lips: brows: , width lashes; outfit: suit , shirt , no tie, trousers , shoes ; tailoring: shell, v_deep , lapel_w
- 88: staff (NVIDIA's cheering employees (invented people, no real faces). From the news photos of his return): crowd: staff; count: ; mix: santaclara; hats: ; + i; body (i): , man; , woman; , man; , man; , woman; , man; , woman; , man; outfit (i): jumper , shirt , no tie; jumper , shirt , no tie; jumper , shirt , no tie; jumper , shirt , no tie; jumper , shirt , no tie; jumper , shirt , no tie; jumper , shirt , no tie; jumper , shirt , no tie; hair (i): short; long; receding; side; bob; crop; bun; curly; trousers (i): ; ; ; ; ; ; ; ; shoes (i): ; ; ; ; ; ; ;

(The shared code this film uses, 346 files, is mapped in story/huangderful-page-shared.md: show and find search it too; do not read it whole.)
