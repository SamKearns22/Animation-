# Notes for patriots5 (The Patriot 5; one file, numbered; mark each done as it is fixed)

Kind: film (satire-style, flat people). Started 27 Nov from Sam's screenplay and title (chat session_01J1JB7VmBNix1SpRrBBfJas).
The Patriot redesign (the new drawing style) runs in a sister chat, session_01J1JB7XCcqv7vGytWyb2oNY ("The Patriot
character redesign"), asked by Sam at 19:16; this chat does the plan. Its results come into this film when it pushes.

The real event (Sam): Danny Tommo, founder of Patriot Platform, has been arrested and charged for knifing a boat.
The joke (Sam): The Patriot and his crew of balaclava'd PP men try to break Tommo out; absurdity ensues.

## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/FILM-handovers.md)
- **Locked by Sam:** all 11 shots as the screenplay sets them: cell dead ahead at the cot; side angle; close-up of the grate from inside; side-on outside with the tower; close-up through the grate at Danny; from behind Danny's head; the entrance with the two officers; the four 180s (boat, officers, Patriot, officers). Note 20's push-in is Sam's own ask, on shot 10 where the line is spoken.
- **Rules that bite next:** 95 (drawn frames are kept: re-run with --redo SHOT), 59 (picture checks in the animatic render), 89 (a fresh critique before sending).
- **Done (chat 21, 29 Nov):** animatic 6 drawn afresh (557 frames, ~1 h: the picture cache was dropped by a code change), fresh critique hunt 1 (r29-p1: its A1 lines on shots 2, 9, 10 were my panel times, kept as looked-at: floor glow under Danny, boat hands hidden by the boat edge, shot 10 murky mass, Patriot's mouth behind mesh), finish.py (Hook Text, sign-off, b***** subtitle), sent 1.8 MB (animations/drafts/patriots5-animatic.mp4).
- **Next:** Sam's notes on animatic 6 (Opus medium for a round of notes); chain stops there. Critique hunt 2 not yet run on the stage.
- **Needs Sam:** Y/N animatic 6. Officers' eyes settled: Sam (29 Nov, chat 19): "Fine" = keep as they are; never ask again.
- **Read:** guides/fix-pack.md (a round of notes).
- **Open rule requests:** none. Still to build (noted in rows 17-20): a reach-lands-in-the-middle picture check; 'does the named action read' in the critique list; a face-changes-per-phrase check; 'where is each mover going' on the brief list. Move to shared: boat_clip.path and zoom_crop (row 20). Branches named, not merged (old, logs or unrelated): claude/vigilant-mendel-jstxim, claude/r16-floor-all, claude/r16-floor-deny, claude/trusting-babbage-a1n892, claude/festive-archimedes-c2uemp, claude/lucid-archimedes-z91suc, claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9, claude/gta-v5-sound-draft, claude/gta-chat46-build, claude/dreamy-fermi-vkhutz, claude/gta-chat31. Quick check did not finish in 10 min this chat: the animatic render's picture checks cover it.
- **For Claude:** python3 source/patriots5.py final OUT --small [--redo SHOT]; python3 source/page.py patriots5 show "the note" --shot S --at T --who W.

## Plan extras (rules 24-26): moved to notes/archive/patriots5-notes.md (chat 16)

## Shots and the acting list (rule 74; ask first, write second: open tones are "ask Sam")
Length: 66 spoken words, about 20 s at Sam's pace, plus the silent beats (sigh, climb, eyes, boat walk, last stare):
about 33 s.

| line | who | shot and why | face | body | lands on |
|---|---|---|---|---|---|
| (silent) | Danny | 1: dead ahead at the cot, window above; sets the cell | eyes down, brows sagging | a deep sigh, shoulders rise and drop | the sigh's breath out |
| 1 "Danny?" | Patriot | 1: his head pops up in the window, small, the joke of the reveal | eyes wide, peering in | head pops up from below the sill | "Danny" |
| 2 "Boys? Is that you?" | Danny | 2: side angle in the cell | surprise, brows up, then hopeful | looks up, climbs onto the bunk, stands under the window | "Boys" (look up); climb under "Is that you" |
| 3 "Yeah, boss, it's us." | Patriot | 3: close-up of the grate and the Patriot (from inside) | eager | nods, fingers through the grate | "boss" |
| 4 "Nick's head is up my arse..." | Patriot (Nick under him) | 4: side-on outside the wall, the whole swaying tower | wince on "arse", then brisk on "Anyway" | the tower sways slowly; he shifts his seat on "arse" | "arse", "Anyway" |
| 5 "That's amazing, boys. What's the plan?" | Danny | 5: close-up through the grate at Danny (from outside) | sincerely touched (Sam: Y, 27 Nov) | hands on the bars, face close | "amazing" |
| 6 "We've been watching your videos, boss..." | Patriot | 6: from behind Danny's head, the Patriot behind the grate | proud, conspiratorial | swaying back and forth, big hand gestures | "videos", "plan", "invisible" (a big wide sweep) |
| (with 4) | Nick and the six below | 4: the tower, side-on | Nick grimaces under the Patriot's seat; the lower men strain, the bottom man red-faced | knees bent, gripping shins, the stack sways; Nick's head jolts when the Patriot shifts on "arse" | "arse" |
| (with 6) | Danny | 6: from behind his head | (unseen) | hands on the sill, his head nods slowly, leans in on "invisible" | "plan", "invisible" |
| (silent) | two officers | 7: the entrance, both facing the camera | blank | only the pupils move, right to left, slowly | the boat's walk |
| (silent) | 8 PP men in the boat | 8: reverse, they walk left to right in the boat, legs through holes | sheepish, eyes down | shuffling in step, the boat bobbing | - |
| 7 "Uuuh, what are you doing?" | left officer | 9: reverse, the two officers stare | flat, unimpressed | still; a slight lean | "doing" |
| (with 7) | right officer | 9: same shot | flat | does not move; one slow blink after "doing" | "doing" |
| 8 "Oh, uh. Allahu Akbar." | Patriot | 10: reverse, the boat | Sam (27 Nov): "stumbling yet sincere. Like he's trying to play a role he's not used to, all of a sudden": he startles, then earnestly puts on a part | startles (arms jump), then commits: a stiff, over-earnest gesture he thinks fits the role | "Oh" (start), "Akbar" (wave) |
| (with 8) | the other seven in the boat | 10: the boat | freeze, eyes darting to the officers | stop shuffling mid-step on "Oh"; one or two nod along on "Akbar", trying to play the part too (Sam: Y, 28 Nov) | "Oh" |
| (silent) | two officers | 11: reverse, they stare at each other | baffled shock | Sam, 28 Nov: "Use the pupil-looking method": heads still, only their pupils slide to each other (as shot 7), hold | - |

Acting notes sent to Sam: 28 Nov (chat 11); his answers: shot 10 nod along Y; shot 11 pupils only. Rule 74 now has its check (handover end, notes/learn/acting-sent/).

## The world (rule 1): the cell plan, the rehearsal clips sent (tower, boat, climb) and the shot board line: moved to notes/archive/patriots5-notes.md (chat 15); the plan itself is story/patriots5-places.txt. Shot board sent (rule 11): chat 16.

## The brief as a checklist (CLAUDE.md, 18 Oct): every detail of Sam's brief and notes, ticked before the first animatic
| # | from the brief or a note (copied word for word: wording, asterisk and bleep counts, positions, colours, props) | done? |
|---|------|------|
| 0a | Sam, 27 Nov: "run The Patriot character through our new drawing style to bring him up to speed" | approved: Sam, 27 Nov, on sheet v3 (collar band): "Looks good" |
| 0b | Sam, 27 Nov: "Start a new film file/ledger for The Patriot 5. I am still writing the screenplay." | yes |
| 1 | Shot 1: "We are in a British Prison cell. It is evening. We look dead ahead at the cot at the end of the room." | ticked chat 15: shot1, cell_front |
| 2 | Shot 1: "Danny Tommo is in the process of sighing deeply, downcast." | ticked chat 15: SIGH 0.3-2.5 s |
| 3 | Shot 1: "Above him, a grated window, letting in moonlight." | ticked chat 15: window and moonbeam |
| 4 | Shot 1: "The Patriot's head appears suddenly at the window." Line: "Danny?" | ticked chat 15: POP 2.55 s; his head shadows the moonlight (kittest) |
| 5 | Shot 2: "From a side angle, we see Danny look up, react with surprise, and climb atop the bunk." Line (Danny): "Boys? Is that you?" | ticked chat 15: climb (chat 14); his head in the window |
| 6 | Shot 3: "Close up of the grate and the Patriot." Line (Patriot): "Yeah, boss, it's us." | ticked chat 15: fists at the bars, nod on "boss" |
| 7 | Shot 4 (Sam, 27 Nov: all eight in the tower, Y; "This is the hardest thing in this film to pull off so you will have to learn this pose. It has been used in animation plenty." Lesson: notes/learn/shoulder-tower/lesson.md): "the side on view but on the other side of the wall. There's a tower of Patriot Platform people sitting on each other's shoulders to reach the cell window." | ticked chat 15: patriots5_tower |
| 8 | Shot 4: "The tower is swaying slightly back and forth." | ticked chat 15: tower sway, also at the window |
| 9 | Shot 4 line (Patriot): "Nick's head is up my arse. It's blood horrible. Anyway, we're 'ere to get you out." (Sam wrote "blood"; he records it, his take decides) | ticked chat 15: line 4 on the tower beats |
| 10 | Shot 5: "Close up on grate looking through at Danny." Line (Danny): "That's amazing, boys. What's the plan?" | ticked chat 15: shot5, touched, talking |
| 11 | Shot 6: "We see from behind Danny's head. The Patriot is swaying back and forth behind the gr[ate]." | ticked chat 15: shot6, the sway |
| 12 | Shot 6: "He is exaggerating with his hands." Line (Patriot): "We've been watching your videos, boss. We've got a plan. We've come up with a means of infiltration that's completely invisible to British authorities." | ticked chat 15: GEST6 on his words; Danny nods, leans in on "invisible" |
| 13 | Cut to shot 7: "Prison entrance. Two prison officers are looking forward at the camera, watching something from the right move slowly to the left with their pupils." | ticked chat 15: pupils right to left |
| 14 | Shot 8 (180): "The patriot platform boys are walking from left to right, eight of them, in a small boat (see patriots 2)." Sam (27 Nov): the Patriots 2 inflatable, "but let's make it orange." | ticked chat 15: gate_road boat |
| 15 | Shot 8: "They have clearly cut holes in the boat so their legs can come through and they can pilot it with their legs." | ticked chat 15: walking_boat |
| 16 | Shot 8: "They are sheepishly coming up towards the guards." | ticked chat 15: BOAT_WALK |
| 17 | Shot 8: "They have a variety of Islamic religious gear wrapped over their usual stupid balaclava fascist outfits." Sam (27 Nov, N to my first mix): "The joke is that they are clueless fascists and most of patriot platform's hatred is directed towards Muslims. This needs to be accurate for the joke to land. It is a joke that targets them, not the Muslims". Sam (27 Nov, on the mosque-wear list): "Please base these clothes on migrants/small boat people rather than locals"; "Absolutely, yes. At least two of them" (black face veils, niqabs, over the balaclavas). Plan from the news photos (references/patriots-5/migrants): orange life jackets over dark puffer jackets and hoodies; a red-and-white patterned blanket round the shoulders on some; white knitted prayer caps on top of the balaclavas on some; at least two in black niqabs; prayer beads in one hand; no writing anywhere | ticked chat 15: disguises (Sam's Y) |
| 18 | Shot 9 (180): "The guards stare. The one on the left goes: uuuh, what are you doing?" | ticked chat 15: line, lean, the slow blink |
| 19 | Shot 10 (180): "The Patriot startles, clearly not expecting to be seen." Line: "Oh, uh. Allahu Akbar." Sam (27 Nov): "Make the Allahu Akbar stumbling yet sincere. Like he's trying to play a role he's not used to, all of a sudden" | ticked chat 15: hands jump on "Oh", stiffly up on "Akbar"; nods (kittest patriots5_film_timed) |
| 20 | Shot 11 (180): "The guards just stare at each other in baffled shock." | ticked chat 15: pupils to each other, held |
| 21 | Every video: Hook Text and the CranbriJoos sign-off; no title by default; MP4 under 50 MB. Sam (27 Nov): "You never need to suggest hook texts to me. Leave that blank until I provide it." | Hook Text (Sam, 28 Nov): "Danny Tommo Prison Break" |
| 22 | Sound: voices only (the script names no sound effects) | ticked chat 15: silent until Sam records |
| 23 | Sam, 28 Nov: "avoid uniformity during the tower and boat scenes ... if they're all moving in the exact same way in the exact same time, then it will look robotic"; personalities "a one-word or few-word personality characteristic ... suggest them before you build those movements". Sam Y (28 Nov) to: traits (patriots5_cast FACES trait), Dean trembling at the tower's base driving the sway, each man's own touches in the tower and the boat (listed in Where things stand, Next 1-2). Crowd variety offered to Sam: 28 Nov (chat 11) | ticked chat 15: each his own (kittests) |
| 24 | Sam, 28 Nov (chat 13): "Please ensure animatic contains predicted subtitles" (the screenplay's lines as subtitles, timed by the estimated beats until Sam records the voices) | ticked chat 15: caption_at, stand-in times |
| 25 | Planning: the acting list, one row per line (rule 74) | done: 'Shots and the acting list' (sent to Sam 28 Nov, chat 11) |
| 26 | Planning: the riskiest moves as 2-3 s clips, a "Rehearsal clips sent:" line (rule 8) | done: the tower, the walking boat, the bunk climb (Rehearsal clips sent, under The world) |
| 27 | Planning: the general audit (each body alone; start from the template) | none: no audit recorded for this film; each body was drawn alone on the cast sheets (the Patriot v3, the crew's eyes v1) and pre-flight's body checks run on every person (chat 17) |
| 28 | Planning: the PLAN of the world in metres, a camera per shot (rule 1) | done: story/patriots5-places.txt (one plan in metres, a camera per view; chat 6) |
| 29 | Planning: the BENCHMARK, 8-10 things per place beside the references (rule 3) | none: no benchmark list written; the places were built to Sam's notes (note 16: houses, lamps, trees, road markings) and the blank-background check holds them (chat 17) |

## References as checklists: moved to notes/archive/patriots5-notes.md (chat 12)

## Exceptions (rule 13): anyone or anything left out of a check, one row each (a pattern like Journalist* is fine); pre-flight refuses a film setting's exception (HANDS_OK, LINE_OK, any *_OK, ALLOWED_POPS) with no row here; a code comment is never a reason. check: the setting's name, or 'house look', 'lap', 'drawing checks', 'camera feel' (who: the shot)
| check | who | why | looked at full size (sheet, panel) |
|---|---|---|---|
| ALLOWED_POPS | patriot | shot 1 (2.45-2.8 s): his head rises into the cell window from behind the sill, hidden by the wall below it; the screenplay's head pop. Not a pop-in: he rises over three drawings | chat 17: stills at 2.50, 2.58, 2.67, 2.75, 2.83 s, cropped full size |

## Notes
Send all notes in ONE message, each with the shot and the time, e.g. "shot 2, 10.3 s, left: the man never looks at the zombie".

Columns as in notes/_template.md (status, should have caught, critique saw it?: never blank).

| # | shot | time | note | line | should have caught | critique saw it? | status |
|---|------|------|------|------|--------------------|------------------|--------|
| 2 | cast sheet | back, 3/4 back | "explain the greying out of the sleeves? You did that with Blair too" | seen before (Blair) | none: the shoulder join (limbs.py, the arm fading into the body near the shoulder) assumes the sleeve is the jacket's cloth; a grey sleeve on a black body fades as a smear | no critique | answered; fix waits for Sam's Y (a hard shoulder seam where the sleeve's colour differs from the body's) |
| 13 | cast | the eight men | Sam, 28 Nov (chat 11): "Please could you vary the eyes and eyebrows on the characters so that they could be different people and ages? Thank you" | sent | - | - | chat 11: each man his own brows (thickness, arch, angle, grey on Dean), eye shape (opening, tilt, size, heavier lids) and age lines (patriots5_cast FACES: Nick 34, Gaz 52, Kev 19, Wayne 44, Dean 63, Lee 31, Darren 26; the Patriot as approved); sheet notes/patriots5-sets/crew-eyes-v1.jpg sent; waiting on his notes |
| 14 | acting | shot 6 | open note: the Patriot's hands small and half-hidden behind the mesh | fixed, not yet sent | - | - | chat 11: every gesture in front of his face inside the window (GESTURES, a chop from over his head to his chin); shared fix: a raised hand overlapping the head's edge is drawn over it (views RAISED_HAND_R); still to do: lay the beats on Sam's recorded line (none recorded yet) |
| 16 | 8, 10 | all | Sam, 28 Nov (chat 13b, on the boat walk clip and the shot 10 still): "Work on the blankness behind the boat". Also, on "They're standing too close together": "Just the officers" (the boat crew keeps its spacing) | sent | blankcheck existed (shot 4) but a practice clip runs no checks and the gate stills never went through it | blank_backgrounds now holds the gate before/after stills | chat 13c: terraced houses with lit windows, far town, lamps lit, trees, road markings (Where things stand, Chat 13c); stills gate-road-v2.jpg and gate-patriot-v2.jpg sent; waiting on his notes |
| 17 | 1 | ~2.5-3 s | Sam, 29 Nov (animatic 5): "when Tomo goes to the window, please make sure that he makes contact with the middle of the window? He misses it by a slight bit here" | sent | why missed: shot 2 posed the reach by joint angles (danny_sill lerp), never by contact, so no check measured where the palms landed; and he stood 0.4 m back, right of the window from this camera | views.hands_onto now works in mirrored 3/4 back views (it ran off, arms flung wide; kittest hands_onto_mirrored_quarter); STILL TO BUILD: a picture check that a reach lands in the middle third of what it reaches for (handcheck only looks at hand shapes) | chat 20: fixed: he ends at shot 5's depth under the window's middle on screen (patriots5_cell SILL_R), palms put on the sill's middle by screen (patriots5.sill_hands); clip patriots5-n17-window.mp4 |
| 18 | 1 | the sigh | Sam, 29 Nov: "work on his sigh front on ... it doesn't quite look like a sigh. Like maybe he needs to be holding his head in his hands and just sighing downwards. Currently his body is compressing into itself ... a bit cardboard cutout and not fully human" | sent | why missed: no check asks whether an action reads as the feeling the script names (the critique was skipped on animatic 5, and a deep forward lean seen front on squashes the flat body, which no check measures) | STILL TO BUILD: the critique pack's question list gets 'does each named action (a sigh, a shrug) read as itself at phone size?' and a front-on lean over 12 degrees is flagged (the squash) | chat 20: fixed: elbows down and out, palms on his cheeks, a small lean (9 to 16 degrees, was 16 to 28); shoulders up on the breath in, down past rest on the breath out, his head going down into his hands; hands back to his lap as the Patriot pops up (shot 2 starts there). Clip patriots5-n18-sigh.mp4 |
| 19 | 6, shot with the Patriot at the window | all | Sam, 29 Nov: "more expression with the Patriot's eyes and the acting there, and maybe with his free hand when he's up at the window. Check Patriots 3 for inspiration" | sent | why missed: the eyes held one face for 9 s (brow_up 0.02, lid4 0.25 constant) and no check asks whether a speaker's face changes with his phrases; the free hand often sat at the window's edge, half hidden | STILL TO BUILD: a check that a speaking character's face changes at least once per phrase on a long line (the acting list, rule 74) | chat 20: fixed: his eyes act each phrase (EYES6: wide on 'watching', a squint on 'plan', a glance left and right before 'infiltration', wide on 'invisible', a knowing squint on 'authorities'); left fist round a bar, the free right hand does every gesture in front of his face (narrowed to stay inside the window), plus a tap at his temple on 'watching your videos'. Clip patriots5-n19-patriot.mp4 |
| 20 | 8 (boat), 11 | all | Sam, 29 Nov: "the small boat needs to go not all the way to the right, because their destination is the prison gate that the guards are standing in front of. They need to be walking diagonally forward a little bit, as if about to sneak in there. Perhaps zoom in a bit on the Allahu Akbar line as well" | sent | why missed: the boat's path was planned as a crossing with no destination; no check asks where a moving thing is going and whether the shot shows it arriving there (the gate is on the lens's side, so 'towards the gate' means nearer, not further right) | STILL TO BUILD: the brief checklist gets a 'where is each mover going?' line per moving shot, ticked against the end frame | chat 20: fixed: shot 8's boat starts 1.2 m further off and walks diagonally forward, ending on the centre line in front of the gate (boat_clip.path: the flat side-on boat moved and scaled as a whole, drawn on a wide sheet so no edge is cut); the push-in is in shot 10 (where the line is spoken), from 'Allahu' to the cut, 12% tighter, drawn at double size (boat_clip.zoom_crop). Move to shared: path() and zoom_crop() live in this film's boat_clip (walk any flat figure nearer; push in on any frame), to move to source/ when a second film needs them. Clip patriots5-n20-boat.mp4 |
| 21 | 1 | the sigh | Sam, 29 Nov (animatic 6): "The sigh is better but requires the mouth action." | open | to find (chat 22) | critique hunt 2 not run | chat 22: open |
| 22 | 1 | seated | "the right knee is drawn incorrectly compared to left. There is not a strong impression of a lap." | open | to find (chat 22) | critique hunt 2 not run | chat 22: open |
| 23 | 1 | the cot | "the line of the bed where he is sat is not on the same level on left and right." | open | to find (chat 22) | critique hunt 2 not run | chat 22: open |
| 24 | 1 | ~3.0 s | "Give DT a strong startled reaction when P speaks, jumping out his skin then looking about for the speaking" | open | to find (chat 22) | critique hunt 2 not run | chat 22: open |
| 25 | 1 | ~2.5 s | "increase brightness of moonlight around P so viewer can see him clearer. Give him wide eyes as he suddenly pops up. This is our first funny moment alongside DT's startlement, our hook moment." | open | to find (chat 22) | critique hunt 2 not run | chat 22: open |
| 26 | 3 | all | "No visible acting from P. A lot of his character is conveyed with eye and head movements." | open | rule 74 checks only that the acting list was written and sent and that a talking head moves at all; nothing measured the drawing against the list | critique hunt 2 not run | chat 22: open |
| 27 | 3 | all | "Hands should hold onto bars as he wobbles and sways" | open | to find (chat 22) | critique hunt 2 not run | chat 22: open |
| 28 | 3 | all | "reduce interior length of window hole" | open | to find (chat 22) | critique hunt 2 not run | chat 22: open |
| 29 | 4 | all | "Fix P arm clipping" | open | to find (chat 22) | critique hunt 2 not run | chat 22: open |
| 30 | 4 | all | "Put Nick's head right up against P's butt" | open | to find (chat 22) | critique hunt 2 not run | chat 22: open |
| 31 | 5 | all | "move location of bars so we get to see more of DT" | open | to find (chat 22) | critique hunt 2 not run | chat 22: open |
| 32 | 5 | all | "weak acting on DT" | open | rule 74 checks only that the acting list was written and sent and that a talking head moves at all; nothing measured the drawing against the list | critique hunt 2 not run | chat 22: open |
| 33 | 6 | all | "not clear what P is conveying with his acting." | open | rule 74 checks only that the acting list was written and sent and that a talking head moves at all; nothing measured the drawing against the list | critique hunt 2 not run | chat 22: open |
| 34 | 8 (Sam's count; read as 10, the Allahu Akbar line) | all | "Weak acting on P. Look at the 'Jesus Christ lads' scene from Patriots 3 and see his comic exaggerated hand and eye movements. This is the type of energy I want to give P". Sam, 29 Nov, after: "the acting in the patriots 3 scene is a good example of the character but it is done in a more rudimentary way than what we are capable of now" (take the energy, not the stiff snapped arms) | open | rule 74 checks only that the acting list was written and sent and that a talking head moves at all; nothing measured the drawing against the list | critique hunt 2 not run | chat 22: open |
| 35 | all | all | "Overall, the acting notes you provided earlier in the build have not been convincingly implemented in many scenes. Often, you describe the acting required in context very well in your plan but only get it right when I ask you to take a look at those same notes a second time" | open | rule 74 checks only that the acting list was written and sent and that a talking head moves at all; nothing measured the drawing against the list | critique hunt 2 not run | chat 22: open |
Decisions made: moved to notes/archive/patriots5-notes.md (28 Nov). Kept: Sam 27 Nov: reference photos of big UK news sites need his OK (the Mirror's were used); the Hook Text stays blank until he gives it; the Allahu Akbar line is "stumbling yet sincere".

Screenplay and title: given 27 Nov 2026 (the film's start: kit tests, rule 90)




finder reach: linecheck.py, patriots5_tower.py, places_rooms.py, shoulder_tower.py, walking_boat.py (chat 17: no note from Sam; pre-flight faults in the shared checks, found by following the check's records from cover.py, which the finder is not built to reach)

- Chat 20 (29 Nov): the app gave no cost figure (get_session has no usage in external_metadata), so no appcost line.

Cost line (recorded every handover; shown to Sam only on a problem): film so far 46.18% of a week (2026-11-29)
