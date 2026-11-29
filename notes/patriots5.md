# Notes for patriots5 (The Patriot 5; one file, numbered; mark each done as it is fixed)

Kind: film (satire-style, flat people). Started 27 Nov from Sam's screenplay and title (chat session_01J1JB7VmBNix1SpRrBBfJas).
The Patriot redesign (the new drawing style) runs in a sister chat, session_01J1JB7XCcqv7vGytWyb2oNY ("The Patriot
character redesign"), asked by Sam at 19:16; this chat does the plan. Its results come into this film when it pushes.

The real event (Sam): Danny Tommo, founder of Patriot Platform, has been arrested and charged for knifing a boat.
The joke (Sam): The Patriot and his crew of balaclava'd PP men try to break Tommo out; absurdity ensues.

## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/FILM-handovers.md)
- **Locked by Sam:** all 11 shots as the screenplay sets them: cell dead ahead at the cot; side angle; close-up of the grate from inside; side-on outside with the tower; close-up through the grate at Danny; from behind Danny's head (camera as chat 8 drew it); the entrance with the two officers; the four 180s (boat, officers, Patriot, officers).
- **Rules that bite next:** 59 (pre-flight passes before the animatic renders), 62 (subtitles: the predicted ones, row 24), 74 (moves against the acting list).
- **Done (chat 15, 29 Nov):** Next 1: the missing moves: Danny's sigh (shot 1), the Patriot's head pop with an overshoot (1) and his nod on "boss" (3), the officers' pupils right to left (7), the stare with the line, a slight lean and the other's slow blink (9), the Patriot's startle (hands jump out of the boat on "Oh") and his stiff hands-up on "Akbar" (10, patriots5_cast.boat_acts), pupils to each other (11); shot 6's gestures now land on their words (gesture_at beats). Next 2: source/patriots5.py (MAP) joins all 11 shots, 46.4 s on stand-in times (about 3 words a second), silent, caption_at for the predicted subtitles, HOOK "Danny Tommo Prison Break" (0-3 s, above the window). Shared: places_rooms.night_room (people in and outside a moonlit window; the head outside shadows the moonlight on the floor, rule 5), patriots5_cell.seated. Kittests window_head_shadows_moonbeam, patriots5_film_timed (both pass). Next 3: brief rows 1-24 ticked. No Sam notes on the climb clip yet.
- **Next:** chat 17 (Opus, medium: fixing drawings, then hand to Sonnet for the animatic). Chat 16 ran pre-flight (log notes/logs/patriots5-preflight-chat16.txt, 15 min): 20 faults, no pass stamp. Fix or answer: (a) shot 4: the 7 boat men "never on screen" (check if the tower climb draws them; if it does, the check is wrong, fix the check); (b) the Patriot drawn through the wall/pipe in shot 4 (11-11.5 s) and through the cell in shot 1 (2.75 s) and his left arm over Tommo's head in shot 6 (20 s); (c) shot 10, a front door drawn over the Patriot (40 s); (d) the Patriot's left arm elbow folded back at 21.46 s (shot 6); (e) pop-in of the Patriot at 2.5-2.76 s in shot 1 (ALLOWED_POPS with why, or fix); (f) officers/guard2 outline gaps. Then re-run pre-flight to a pass; then chat 18 (Sonnet): python3 source/patriots5.py final animations/drafts/patriots5-animatic-clean.mp4 --small, finish.py with the Hook Text, the sign-off and the predicted subtitles, send with its size, plus the one numbered question on the officers' eyes (1 = make the two officers' eyes a little bigger (pick), 2 = keep). Shot board (rule 11) sent chat 16; note 16 marked not framing.
- **Needs Sam:** his notes on the climb clip and the animatic; his word on shot 4 still v3, the men's eyes sheet and the gate stills v2; whether the night cell shots' large plain dark walls read as blank to him (asked 28 Nov; wait, never ask again). He records the voices.
- **Read:** guides/job-packs.md, Checks and animatic; source/patriots5.py MAP only.
- **Open rule requests:** none. Branches named, not merged (old, unrelated): claude/lucid-archimedes-z91suc, claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9, claude/gta-v5-sound-draft, claude/gta-chat46-build, claude/dreamy-fermi-vkhutz, claude/gta-chat31, claude/festive-archimedes-c2uemp (logs only); claude/p5-chat9-savetest (empty, delete when allowed).
- **For Claude:** python3 source/patriots5.py stills DIR T [T ...] | final OUT.mp4 [--small] [--span T0 T1]; SHOTS and LINES at the top (stand-in times: Sam's takes replace them, word_at moves every beat with them); shot N is shotN(t); cell views via PR.night_room; boat shots via notes/patriots5-sets/boat_clip.py setup/frame. A still takes about 7 s.

## Plan extras (rules 24-26, 54, 55): ambition estimate as a table, one row per new build and risky move, each with
its own share of a week and, for anything split into parts, how its ending looks and which parts the camera sees
break; eyelines and holds per shot; every sound effect (what, when, needed by); bleeped words (said, or a gap left?)

Rows priced from notes/ledger; the estimate's notes and risks: notes/archive/patriots5-notes.md (chat 15).

| thing, build or risky move | KNOWN (where) or NEW | why (3D? parts the camera sees) | stage | estimate (% of a week) | measured from | spent |
|---|---|---|---|---|---|---|
| The Patriot, redesigned | KNOWN once the sister chat pushes (patriots3_cast PATRIOT, new style) | front, side, behind, three-quarter; balaclava, PP badges | cast | 0 here (sister chat's own cost) | - | |
| 7 more PP men (Nick and six) | NEW: crowd-pack or made-up house heads with balaclava=True (shared, facehouse_d) and neck_c; untested on a crowd | must read as 8 different men at phone size | cast | 1 | Milburn sets/props rows (people-file variants) | |
| Islamic religious clothes over the outfits (skull caps, checked headscarves, robes, beads) | NEW outfit extras | worn over balaclava and jacket; front and side; turn with the body | cast | 1 | unmeasured | |
| Danny Tommo (real person) | NEW likeness (face tool from Sam's photos) | front, side, from behind (shot 6), seated slumped, standing on the bunk | cast | 1.5 | Brexit Is Done cast row (3 likenesses, 9.5 planned): about a third | |
| Two prison officers | KNOWN (story/blessed-people.txt officer, guard2) | front and side, eyes that track | cast | 0.2 | known | |
| Cell, evening, moonlight: front, side, up at the grate, from behind Danny | KNOWN pieces (places kit prison cell: barred window, bed, brick) in new views | one plan, 4 cameras; window above the cot; night light | sets | 1 | Milburn sets 1.8 | |
| Outside the cell wall at night (brick wall, the grate, ground), close-up through the grate | NEW view from the same plan | the tower stands against it; the grate seen both sides | sets | 0.8 | unmeasured | |
| Prison entrance (gatehouse) | KNOWN (story/blessed-places.txt gates) | guards' side and the boat's side (reverse angles) | sets | 0.4 | known | |
| The small boat (the Patriots 2 inflatable, ORANGE: Sam 27 Nov) with 8 leg holes | KNOWN boat (patriots2 shot_dinghy), NEW holes and legs | side-on, walking; 16 legs in step | moves | 1.5 | unmeasured | |
| The tower of men on shoulders, swaying (risky) | NEW pose | each sits on the shoulders below, hands on heads; the whole stack bends as one | moves | 2 | unmeasured | |
| Danny climbs onto the bunk (risky) | NEW move | a knee up, weight onto the mattress, stands under the window | moves | 0.8 | unmeasured | |
| Patriot's big hand gestures, swaying at the grate | KNOWN (pose gallery: flapping, pointing) | seen through bars from behind Danny | moves | 0.3 | known | |
| Guards' eyes following right to left; the stare at each other | KNOWN (face kit gaze keys) | pupils only, then heads turn | moves | 0.2 | known | |
| The Patriot startles | KNOWN (acting kit 'start') | inside the boat, arms jump | moves | 0.2 | known | |
| Shot board | KNOWN (rough.py board) | 11 shots | board | 1 | Brexit Is Done board 2 | |
| First animatic | KNOWN | | animatic1 | 0.5 | Milburn 0.4 | |
| Notes rounds (two) | | | round | 2 | Milburn round 2.6 | |
| Final and posting | KNOWN | | final | 1 | Brexit Is Done final 1 + post 2, halved for a shorter film | |
| **Total** | | | | **15.4** | | |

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

## The world (rule 1): the cell plan, the rehearsal clips sent (tower, boat, climb) and the shot board line: moved to notes/archive/patriots5-notes.md (chat 15); the plan itself is story/patriots5-places.txt. Shot board sent (rule 11): not yet.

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
| 27 | Planning: the general audit (each body alone; start from the template) |  |
| 28 | Planning: the PLAN of the world in metres, a camera per shot (rule 1) |  |
| 29 | Planning: the BENCHMARK, 8-10 things per place beside the references (rule 3) |  |

## References as checklists: moved to notes/archive/patriots5-notes.md (chat 12)

## Exceptions (rule 13): anyone or anything left out of a check, one row each (a pattern like Journalist* is fine); pre-flight refuses a film setting's exception (HANDS_OK, LINE_OK, any *_OK, ALLOWED_POPS) with no row here; a code comment is never a reason. check: the setting's name, or 'house look', 'lap', 'drawing checks', 'camera feel' (who: the shot)
| check | who | why | looked at full size (sheet, panel) |
|---|---|---|---|

## Notes
Send all notes in ONE message, each with the shot and the time, e.g. "shot 2, 10.3 s, left: the man never looks at the zombie".

Columns as in notes/_template.md (status, should have caught, critique saw it?: never blank).

| # | shot | time | note | line | should have caught | critique saw it? | status |
|---|------|------|------|------|--------------------|------------------|--------|
| 2 | cast sheet | back, 3/4 back | "explain the greying out of the sleeves? You did that with Blair too" | seen before (Blair) | none: the shoulder join (limbs.py, the arm fading into the body near the shoulder) assumes the sleeve is the jacket's cloth; a grey sleeve on a black body fades as a smear | no critique | answered; fix waits for Sam's Y (a hard shoulder seam where the sleeve's colour differs from the body's) |
| 13 | cast | the eight men | Sam, 28 Nov (chat 11): "Please could you vary the eyes and eyebrows on the characters so that they could be different people and ages? Thank you" | sent | - | - | chat 11: each man his own brows (thickness, arch, angle, grey on Dean), eye shape (opening, tilt, size, heavier lids) and age lines (patriots5_cast FACES: Nick 34, Gaz 52, Kev 19, Wayne 44, Dean 63, Lee 31, Darren 26; the Patriot as approved); sheet notes/patriots5-sets/crew-eyes-v1.jpg sent; waiting on his notes |
| 14 | acting | shot 6 | open note: the Patriot's hands small and half-hidden behind the mesh | fixed, not yet sent | - | - | chat 11: every gesture in front of his face inside the window (GESTURES, a chop from over his head to his chin); shared fix: a raised hand overlapping the head's edge is drawn over it (views RAISED_HAND_R); still to do: lay the beats on Sam's recorded line (none recorded yet) |
| 16 | 8, 10 | all | Sam, 28 Nov (chat 13b, on the boat walk clip and the shot 10 still): "Work on the blankness behind the boat". Also, on "They're standing too close together": "Just the officers" (the boat crew keeps its spacing) | sent | blankcheck existed (shot 4) but a practice clip runs no checks and the gate stills never went through it | blank_backgrounds now holds the gate before/after stills | chat 13c: terraced houses with lit windows, far town, lamps lit, trees, road markings (Where things stand, Chat 13c); stills gate-road-v2.jpg and gate-patriot-v2.jpg sent; waiting on his notes |

Decisions made: moved to notes/archive/patriots5-notes.md (28 Nov). Kept: Sam 27 Nov: reference photos of big UK news sites need his OK (the Mirror's were used); the Hook Text stays blank until he gives it; the Allahu Akbar line is "stumbling yet sincere".

Screenplay and title: given 27 Nov 2026 (the film's start: kit tests, rule 90)

- Chat 15 (29 Nov): the app gave no cost figure (get_session has no usage in external_metadata), so no appcost line.

Cost line (recorded every handover; shown to Sam only on a problem): film so far 37.74% of a week (2026-11-29)
- Chat 15 handover answers: RECORD: pre-flight was not run in chat 15 (its record is empty for that reason); it is chat 16's first step. READ: chat 16 renders the animatic (no notes to fix), so its pack is "Checks and animatic", not the fix pack. Shot board (rule 11): not sent; Sam has seen every view as stills (chats 7-13c) and said "Proceed" to the animatic, so chat 16 makes the board (rough.py board) and marks it sent with the animatic only if pre-flight insists.
