# disgraced: the page a notes round reads (python3 source/page.py disgraced; regenerate after any edit)

Read this, then only the lines a note points to (`page.py FILM find "note words"`).


## disgraced.py (492 lines)
- 17: HERE (data)
- 25: FILM (data)
- 27: SHOT_VIEWS (data)
- 29: _S (data)
- 35: LINES (data)
- 53: SHOTS (data)
- 55: DUR (data)
- 60: TAKES (data)
- 61: SAID (data)
- 63: OVERLAP_AFTER (data)
- 64: FINAL_EXTRA (data)
- 65: HEARD (data)
- 68: `take_path` 
- 77: SCRIPT_WORD (data)
- 80: `speech_span` (onset, offset) in seconds of the take's file where the voice is louder than `floor` of its peak (50 ms steps)
- 91: `take_len` 
- 97: `_retime` 
- 136: WHO (data)
- 138: TRACK (data)
- 139: BLINKS (data)
- 146: `_pose` 'shape': both open hands up in front at chest height, a small chop down on each word (the journalist
- 163: OVERLAP (data)
- 166: `caption_at` The subtitle on screen at t (rule 62: on every animatic and final; the kit's style, subtitles.draw). While
- 176: `view_of` 
- 180: `_trap` 0 -> 1 -> 0: up from a to b, held to c, down to d.
- 189: `_say` 
- 193: `_setup` 
- 202: `frame` 
- 224: `stills` 
- 231: `_line` 
- 240: SHOT_ID (data)
- 241: SPAN (data)
- 242: T (data)
- 245: MOODS (data)
- 282: `word_at` When line n reaches `words` (the k-th time) on the stand-in timing: the words spread over the line by their
- 307: `face_sp` The moves kit's seam: who's build with the face for a mood, lips on their own lines, blinks; eyes on the
- 323: `screen_s` views.person's scale for who in shot (the moves kit sizes head moves from it: R8 A3).
- 330: _MOVES (data)
- 333: `_acting_side` Disgraced's side of the kit (chat 5): stand-in timing until Sam records; both men in the sitting kit's armchai
- 351: `shot_at` 
- 355: `state` (sp, joints) for 'j' or 'h' at t, from the moves file (the acting list in notes/disgraced.md).
- 372: DRAWN (data)
- 376: ZOOM (data)
- 381: `_zoom_spans` 
- 386: `zoom_at` The camera's zoom at t (1.0 outside the zooming shots): eased from z0 to z1 over the span, held after it in it
- 395: `frame_at` 
- 425: AIM (data)
- 426: LOOK_AWAY (data)
- 430: `_eyeline` 
- 443: ROOM_SHIFT (data)
- 446: FACES (data)
- 448: KEEP_CLEAR (data)
- 451: SEAT_POSE (data)
- 463: `picture` the critique tool asks a film for its frame by this name
- 468: `voice_track` Sam's takes on the film's clock as one track DUR long, each cleaned by the SHARED cleaner takes.clean (hum and
- 492: HOOK (data)

## disgraced_render.py (55 lines)
- 13: HERE (data)
- 18: FPS (data)
- 21: `_draw` 
- 30: `main` 

## disgraced_story.py (123 lines)
- 17: HERE (data)
- 23: TEXT (data)
- 26: FPS (data)
- 27: SPEAK_AT (data)
- 30: SHIFT (data)
- 31: HEARD (data)
- 34: `_retime` Line 1 on Sam's take: its words, start, end, the lip track and the moves' word beats.
- 53: `_draw` 
- 61: `_sound` Sam's take cleaned as the film plays takes, placed so his first word starts at SPEAK_AT.
- 82: `main` 
- 109: `still` 

## disgraced-people.txt (2 people; a note on a person changes their lines)
- 3: huw (Huw Edwards at home (photos: swept grey hair, no beard, no glasses; navy cardigan over a white open-collar shirt, as in the BBC court photo)): head: house huw-edwards, hair swept, look detail; outfit: suit , shirt white, no tie, open collar, trousers , shoes ; body: , man
- 8: journalist (the Channel journalist (invented, s, short dark hair, light stubble; grey jacket, pale blue shirt open at the neck, no tie)): hair: side, ; skin: pink; outfit: suit , shirt , no tie, open collar, trousers , shoes ; body: , man

## disgraced-places.txt (59 pieces; a note on a place changes its line: open that line)
### two (shots 1 and 7
- 19: the opening two-shot, both turned to camera, the journalist left, Huw right): block (the wall)
- 20: the opening two-shot, both turned to camera, the journalist left, Huw right): block (the ceiling)
- 21: the opening two-shot, both turned to camera, the journalist left, Huw right): block (the cornice's upper step)
- 22: the opening two-shot, both turned to camera, the journalist left, Huw right): block (the cornice)
- 23: the opening two-shot, both turned to camera, the journalist left, Huw right): block (the picture rail under the cornice)
- 24: the opening two-shot, both turned to camera, the journalist left, Huw right): block (the floor)
- 25: the opening two-shot, both turned to camera, the journalist left, Huw right): lines (the floorboards)
- 26: the opening two-shot, both turned to camera, the journalist left, Huw right): block (the panelled dado)
- 27: the opening two-shot, both turned to camera, the journalist left, Huw right): block (the dado rail)
- 28: the opening two-shot, both turned to camera, the journalist left, Huw right): the big window behind the journalist; a garden outside, Sam N11
- 29: the opening two-shot, both turned to camera, the journalist left, Huw right): the left curtain
- 30: the opening two-shot, both turned to camera, the journalist left, Huw right): the right curtain
- 31: the opening two-shot, both turned to camera, the journalist left, Huw right): block (the pelmet over the window)
- 32: the opening two-shot, both turned to camera, the journalist left, Huw right): painting (ONE framed landscape between the curtain and the bookcase; Sam 30 Nov round 2 replaced the two empty frames)
- 33: the opening two-shot, both turned to camera, the journalist left, Huw right): the bookcase of books and awards behind Huw
- 34: the opening two-shot, both turned to camera, the journalist left, Huw right): oval (the ceiling rose)
- 35: the opening two-shot, both turned to camera, the journalist left, Huw right): the chandelier over the side table
- 39: the opening two-shot, both turned to camera, the journalist left, Huw right): table top (the rug's border)
- 40: the opening two-shot, both turned to camera, the journalist left, Huw right): table top (the rug's gold line)
- 41: the opening two-shot, both turned to camera, the journalist left, Huw right): table top (the rug)
- 42: the opening two-shot, both turned to camera, the journalist left, Huw right): block (the side table behind and between the chairs)
- 43: the opening two-shot, both turned to camera, the journalist left, Huw right): block (the lamp's foot)
- 44: the opening two-shot, both turned to camera, the journalist left, Huw right): block (the lamp's stem)
- 45: the opening two-shot, both turned to camera, the journalist left, Huw right): block (the lamp's shade)
- 46: the opening two-shot, both turned to camera, the journalist left, Huw right): tumbler (a water glass)
- 47: the opening two-shot, both turned to camera, the journalist left, Huw right): tumbler (a water glass)
### huw (shots 2, 4, 6, 8
- 52: Huw alone, medium, facing screen-left; the wall behind him: room x - 1.11): block (the wall)
- 53: Huw alone, medium, facing screen-left; the wall behind him: room x - 1.11): block (the ceiling)
- 54: Huw alone, medium, facing screen-left; the wall behind him: room x - 1.11): block (the cornice's upper step)
- 55: Huw alone, medium, facing screen-left; the wall behind him: room x - 1.11): block (the cornice)
- 56: Huw alone, medium, facing screen-left; the wall behind him: room x - 1.11): block (the picture rail under the cornice)
- 57: Huw alone, medium, facing screen-left; the wall behind him: room x - 1.11): block (the floor)
- 58: Huw alone, medium, facing screen-left; the wall behind him: room x - 1.11): lines (the floorboards)
- 59: Huw alone, medium, facing screen-left; the wall behind him: room x - 1.11): block (the panelled dado)
- 60: Huw alone, medium, facing screen-left; the wall behind him: room x - 1.11): block (the dado rail)
- 61: Huw alone, medium, facing screen-left; the wall behind him: room x - 1.11): the right curtain
- 62: Huw alone, medium, facing screen-left; the wall behind him: room x - 1.11): block (the pelmet over the window)
- 63: Huw alone, medium, facing screen-left; the wall behind him: room x - 1.11): painting (the same landscape, seen from Huw's camera)
- 64: Huw alone, medium, facing screen-left; the wall behind him: room x - 1.11): the bookcase of books and awards behind Huw
- 65: Huw alone, medium, facing screen-left; the wall behind him: room x - 1.11): table top (the rug's border)
- 66: Huw alone, medium, facing screen-left; the wall behind him: room x - 1.11): table top (the rug's gold line)
- 67: Huw alone, medium, facing screen-left; the wall behind him: room x - 1.11): table top (the rug)
### jour (shots 3 and 5
- 72: the journalist alone, medium, facing screen-right; the wall behind him: room x + 1.11): block (the wall)
- 73: the journalist alone, medium, facing screen-right; the wall behind him: room x + 1.11): block (the ceiling)
- 74: the journalist alone, medium, facing screen-right; the wall behind him: room x + 1.11): block (the cornice's upper step)
- 75: the journalist alone, medium, facing screen-right; the wall behind him: room x + 1.11): block (the cornice)
- 76: the journalist alone, medium, facing screen-right; the wall behind him: room x + 1.11): block (the picture rail under the cornice)
- 77: the journalist alone, medium, facing screen-right; the wall behind him: room x + 1.11): block (the floor)
- 78: the journalist alone, medium, facing screen-right; the wall behind him: room x + 1.11): lines (the floorboards)
- 79: the journalist alone, medium, facing screen-right; the wall behind him: room x + 1.11): block (the panelled dado)
- 80: the journalist alone, medium, facing screen-right; the wall behind him: room x + 1.11): block (the dado rail)
- 81: the journalist alone, medium, facing screen-right; the wall behind him: room x + 1.11): the big window behind the journalist; a garden outside, Sam N11
- 82: the journalist alone, medium, facing screen-right; the wall behind him: room x + 1.11): the left curtain
- 83: the journalist alone, medium, facing screen-right; the wall behind him: room x + 1.11): the right curtain
- 84: the journalist alone, medium, facing screen-right; the wall behind him: room x + 1.11): block (the pelmet over the window)
- 85: the journalist alone, medium, facing screen-right; the wall behind him: room x + 1.11): painting (the same landscape, seen from the journalist's camera)
- 86: the journalist alone, medium, facing screen-right; the wall behind him: room x + 1.11): table top (the rug's border)
- 87: the journalist alone, medium, facing screen-right; the wall behind him: room x + 1.11): table top (the rug's gold line)
- 88: the journalist alone, medium, facing screen-right; the wall behind him: room x + 1.11): table top (the rug)

## disgraced-moves.txt (93 lines; a note on a move changes its line: open that line)
### 1 (journalist)
- 24: row: 1 "Huw, do you describe yourself as a paedophile?" | alert, professional, eyes 
### journalist
- 25: stance: armchair head level on armchair
- 26: face: curious | sceptical end
- 27: body: tilt would paedophile
- 28: body: lean house start
- 29: body: nod house paedophile paedophile
- 30: idle: roll shifts
- 31: R: rest start | indicate you you | rest yourself
### 1 (huw)
- 34: row: 1 (Huw, silent) | pleasant, composed, a hint of a smile; listening | still, relaxed, c
### huw
- 35: stance: armchair head level on armchair
- 36: face: composed blink shut paedophile paedophile | smug end
- 37: body: chin up house paedophile
- 38: idle: roll shifts
### 2 (huw)
- 41: row: 2 "Yes. I would describe myself as a broadcaster." | smugly sincere, eyes straight at 
### huw
- 42: stance: armchair head level on armchair
- 43: face: smug
- 44: body: chin up house start
- 45: body: nod house broadcaster broadcaster
- 46: body: tilt Yes myself
- 47: idle: roll shifts
### 3 (journalist)
- 50: row: 3 "That's not what I asked you." | calm, patient, brows up (not tired) | small 
### journalist
- 51: stance: armchair head level on armchair
- 52: face: sceptical | irritated That's
- 53: body: head shake not
- 54: body: lean house start
- 55: idle: roll shifts
### 4 (huw)
- 58: row: 4 "Oh, I'm sorry, could you repeat that?" | stalling act, innocent eyes, a small blink
### huw
- 59: stance: armchair head level on armchair
- 60: face: apologetic blink shut sorry sorry | innocent could
- 61: R: rest start | offer could end | rest end
- 62: body: tilt Oh end
- 63: body: bow small sorry sorry
- 64: body: nod house repeat repeat
- 65: idle: roll shifts
### 5 (journalist)
- 68: row: 5 "I asked you whether you consider yourself a paedophile." | firm, slower, mor
### journalist
- 69: stance: armchair head level on armchair
- 70: face: patient | firm asked
- 71: R: rest start | indicate you you | rest yourself
- 72: body: lean house start
- 73: body: nod house asked asked
- 74: body: nod house paedophile paedophile
- 75: idle: roll shifts
### 6 (huw)
- 78: row: 6 "I would describe my legacy in the media as successful and accomplished." | eyes dri
### huw
- 79: stance: armchair head level on armchair
- 80: face: thinking | proud legacy | quietly proud accomplished
- 81: keys look: start | start | legacy | legacy
- 82: keys gaze: start | start | legacy | legacy
- 83: body: tilt start legacy
- 84: body: chin up house media
- 85: body: nod house successful successful
- 86: body: nod house accomplished accomplished
- 87: idle: roll shifts
### 7 (journalist)
- 90: row: 7 "Okay, Huw, say it with me. I," / "Am." / "A." / "Paedophile." | exasperated 
### journalist
- 91: stance: armchair head level on armchair
- 92: face: disbelief | exasperated Okay | coaxing say | pleading s | defeated s
- 93: L: rest start | shape near say I | chop near I | shape near I s | chop near s | shape near s s | 
- 94: R: rest start | shape far say I | chop far I | shape far I s | chop far s | shape far s s | chop 
- 95: body: head shake Okay
- 96: body: lean big say s
- 97: body: nod house I I
- 98: body: nod house s s
- 99: body: nod house s s
- 100: body: nod house s s
- 101: body: sink back s
- 102: idle: roll shifts
### 7 (huw)
- 105: row: 7 "I." / "Am." / "A." / "Broadcaster." | eager, obedient, then calm on "Broadcaster" |
### huw
- 106: stance: armchair head level on armchair
- 107: face: smug | eager s | calm s | quietly proud s
- 108: body: nod house s s
- 109: body: nod house s s
- 110: body: nod house s s
- 111: body: lean house s s
- 112: body: chin up house s
- 113: idle: roll shifts
### 8 (huw)
- 116: row: 8 "A really, really good broadcaster." | self-satisfied, even smugger (Sam, N10) | chi
### huw
- 117: stance: armchair head level on armchair
- 118: face: self-satisfied blink shut good good
- 119: body: chin up big start
- 120: body: nod small really really
- 121: body: nod small good good
- 122: body: nod small broadcaster broadcaster
- 123: body: tilt Really broadcaster
- 124: idle: roll shifts
### 9 (huw)
- 127: row: 8 (end, two-shot) | Huw quietly proud, the journalist beaten | still
### huw
- 128: stance: armchair head level on armchair
- 129: face: quietly proud
- 130: body: chin up house start
- 131: idle: roll shifts
### 9 (journalist)
- 134: row: 8 (end, two-shot) | defeated, then one eyebrow cocked at Huw (Sam, round 3; the
### journalist
- 135: stance: armchair head level on armchair
- 136: face: defeated | cocked brow start
- 137: body: sink back start
- 138: idle: roll shifts

(The shared code this film uses, 364 files, is mapped in story/disgraced-page-shared.md: show and find search it too; do not read it whole.)
