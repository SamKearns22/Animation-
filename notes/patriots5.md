# Notes for patriots5 (The Patriot 5; one file, numbered; mark each done as it is fixed)

Kind: film (satire-style, flat people). Started 27 Nov from Sam's screenplay and title (chat session_01J1JB7VmBNix1SpRrBBfJas).
The Patriot redesign (the new drawing style) runs in a sister chat, session_01J1JB7XCcqv7vGytWyb2oNY ("The Patriot
character redesign"), asked by Sam at 19:16; this chat does the plan. Its results come into this film when it pushes.

The real event (Sam): Danny Tommo, founder of Patriot Platform, has been arrested and charged for knifing a boat.
The joke (Sam): The Patriot and his crew of balaclava'd PP men try to break Tommo out; absurdity ensues.

## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/FILM-handovers.md)
- **Locked by Sam:** all 11 shots as the screenplay sets them: cell dead ahead at the cot; side angle; close-up of the grate from inside; side-on outside with the tower; close-up through the grate at Danny; from behind Danny's head (camera as chat 8 drew it); the entrance with the two officers; the four 180s (boat, officers, Patriot, officers).
- **Rules that bite next:** 61 (a film file opens with a MAP; read only the lines a note touches), 74 (moves checked against the acting list before every animatic), 5 (the Patriot nears and leaves the bars with shot 4's sway, never through them).
- **Done (chat 13, 28 Nov):** Then Sam: "Why is the prison on stilts" (note 17): the drainpipes were painted under the wall (on this angled camera the pieces go by plan depth, not distance from the lens), only their feet showing; the cover check (source/cover.py) never ran on set stills and ranked an angled wall's whole depth span, so it could not order it. Fixed: cover follows the lens's line to each piece's box on angled cameras and runs on a set alone (python3 source/cover.py --set FILM VIEW; kittest cover_angled_order); every view of this film clean (it also found the watchtower legs outside the far wall and shot 2's mug behind the paperback: fixed); tower_side written far to near on the back layer; pipes moved between windows; still v3 sent. MOVE TO SHARED (open): places.paint_with should order an angled camera's pieces by distance from the lens itself, so no film needs the hand order. Sam: "The tower is very good." Note 16 ("the blankness of the yard, distant wall and sky") fixed: shared pieces source/places_yard.py (night sky graded with stars, moon glow and thin clouds; razor wire; flood lights whose glow is drawn over the night), the next wing with lit windows, a watchtower, walkway lines, drainpipes, the tower's shadow and a contact patch under Dean (patriots5_tower.shade); shot 5's close wall now the same pale brick; new check source/blankcheck.py (kittest blank_backgrounds, examples notes/sam-notes/patriots5-shot4/); still sent. Before that: shot 4 built and sent as a movement clip (shot4-v1, 6 s, no voice): source/patriots5_tower.py, view tower_side (yard 5.35 m below the cell floor, wall 0.91 m from Dean's feet, pale stock brick so the black outfits read; the Patriot leans in 38 degrees, face at the bars, both hands on the sill; Nick's head bowed 20 more). Each man's own moves as Sam's Y list; sway from Dean's knees in 3 steps with uneven lags; joins, clipping, wall and unison checks clean; kittest tower_not_in_unison (practice flagged, shot 4 clean). Shared: shoulder_tower act 'head_tip' (counted by the unison check). Shots 3, 5, 6 follow shot 4's sway (patriots5_cast.top_sway). Second chat 13b (session_01GznaAT3j216YmJi9FATgyD, Sam's ask, 28 Nov) is building the gatehouse views, each man's own boat stride with its unison kit test, and officer 2; it writes one 'Chat 13b:' line here.
- **Next:** chat 14 (Opus, high: building; Sam's Y, 28 Nov: "Proceed", toward the first animatic). 0. The move-to-shared painter order (Done, note 17) with its kit test. 1. The missing moves, rehearsal first: Danny's climb onto the bunk (shot 2) as a short practice clip to Sam before it goes in; Danny's deep sigh (1); the Patriot's head popping up (1) and his nod (3); the officers' pupils following the boat (7), the stare (9), the Patriot's startle and the nods on 'Akbar' (10), the pupils to each other (11), using chat 13b's gate views and boat (its 'Chat 13b' line). 2. source/patriots5.py (MAP first) joining all 11 shots, timings from the acting list (voices not recorded: estimates). 3. Check every brief row; then hand over to Sonnet for the first animatic (finish.py with the Hook Text "Danny Tommo Prison Break" and the CranbriJoos sign-off), sent to Sam. A scheduled restart fires into chat 14 at 2:01 am (Sam's ask) in case usage runs out first.
- **Needs Sam:** his word on shot 4 still v3 (notes 16, 17, sent 28 Nov) and on the men's eyes sheet; whether the night cell shots' large plain dark walls read as blank to him (the new blank check flags them, 9-19%; asked 28 Nov). Danny's eyes v2: Y; Hook Text given (row 21). He records the voices.
- **Read:** guides/job-packs.md, Build; brief rows 1-23 (ticks); 'Shots and the acting list'; story/patriots5-places.txt; source/patriots5_tower.py MAP.
- **Open rule requests:** none (rule 94, crowd variety offered to Sam, written by chat 11 with its check). Branches named, not merged (old, unrelated): claude/lucid-archimedes-z91suc, claude/jolly-ramanujan-2lcl2o, claude/upbeat-dirac-w16tn9, claude/gta-v5-sound-draft, claude/gta-chat46-build, claude/dreamy-fermi-vkhutz, claude/gta-chat31, claude/festive-archimedes-c2uemp (logs only); claude/p5-chat9-savetest (empty, delete when allowed).
- **For Claude:** shot 4: python3 source/patriots5_tower.py still OUT [T] | clip OUT | check | measure (GEOM, FACE_LOCAL from measure); acts in ACTS (PC.tower_men order Dean, Gaz, Darren, Lee, Kev, Wayne, Nick, Patriot); window stills: notes/patriots5-sets/grate_still.py VIEW OUT [patriot|danny|both] (T=, TALK=1); eyes: source/eyesread.py; kit tests use B.SS = 1.
- **Chat 13b (28 Nov, beside chat 13; Next 2 and 4 done):** the prison entrance, from Blessed's gates (story/patriots5-places.txt 'prison gate': the plan in metres in its header), moonlit as shot 5: gate_front (shots 7, 9, 11: the officers 1.8 m off, thigh up, the stone arch over them; Sam on v1: "They're standing too close together": now 0.9 m apart; still notes/patriots5-sets/gate-front-v1.jpg sent), gate_road (shot 8: the reverse, the boat's path 5.3 m off, the road, railings, trees, moon) and gate_patriot (shot 10: the same place, lens 2400, centre 340, on the stopped boat's front). Officer 2 (note 12) stands right in gate_front: reads as a second man, his eyes and pupils read at phone size. The boat: each man his own walk (patriots5_cast BOAT_WALK: own steps a second at one boat speed 0.42 m/s, lift, hunch, head tip, push; holes sized per stride) and own moves from his trait (boat_acts: Lee's glances, Gaz's swagger, Dean's sinking head, Nick's sigh, Kev's bob, Wayne's sneer, Darren's late gawp, the Patriot's "come on" nods); film_boat(s, ground_y, x0, oh, akbar): freezes mid-step on "Oh" (Boat.freeze), Kev and Lee nod on "Akbar", Darren late; Kev now beside the Patriot, Dean at the back (BOAT_ORDER). Shared check source/unison.py (any crowd, at every offset up to 1 s; walking_boat.unison_faults); kittest boat_not_in_unison (old boat 28/28 pairs flagged, film boat clean, joins clean). Move to shared: shoulder_tower.unison_faults can call unison.faults(sig, lim, 0) (chat 13's file). Renders: notes/patriots5-sets/gate_still.py (gate_front, LOOK -1..1 for the pupils), boat_clip.py VIEW OUT SECS [OH AKBAR] (the boat stops with its middle on plan x 0). Shot timings, the Patriot's startle arms (Boat acts 'arms') and patriots5.py: chat 13. Sent: boat-walk-v1.mp4, gate-patriot-v1.jpg (notes/patriots5-sets). Sam: officers only were too close (the boat stays); note 16 (blank background behind the boat) handed to chat 13c (cost amber).
- **Chat 13c (28 Nov, beside chat 13; note 16 on the gate):** the road side of gate_road and gate_patriot filled, the same pieces in both (story/patriots5-places.txt): a terrace of brick houses across the road 26 m off (party walls, coloured doors and dark downstairs windows behind the railings, a slate roof, chimney stacks, upstairs windows lifted to 4.2-5.4 m so none sits behind a head, 9 lit warm on the over layer), a far town (skyline, depth 70) above the roofs, two lamp posts moved into frame and lit (glow, a pool on the pavement), two more trees, three clouds, the road's centre line, double yellows, a dashed give-way line across the forecourt; the boat crew's spacing untouched. boat_clip.py now draws the night, then what shines through it. Why missed: blankcheck existed (chat 13, shot 4) but the boat clip was a practice clip and its stills never went through it; its kittest blank_backgrounds now also holds the gate befores (flagged) and afters (clean), notes/sam-notes/patriots5-gate/. Sent: notes/patriots5-sets/gate-road-v2.jpg, gate-patriot-v2.jpg. Locked by Sam: both cameras and the boat's path unchanged.

## Plan extras (rules 24-26, 54, 55): ambition estimate as a table, one row per new build and risky move, each with
its own share of a week and, for anything split into parts, how its ending looks and which parts the camera sees
break; eyelines and holds per shot; every sound effect (what, when, needed by); bleeped words (said, or a gap left?)

Rows: KNOWN or NEW, priced from notes/ledger (template: notes/_template.md).

First line: about 40% of this estimate is unmeasured (the tower of men, the boat walk with legs, the climb onto the
bunk, the religious clothes have no past cost); the rest is from Brexit Is Done's and Milburn's stage rows in
notes/ledger/. Honest risk: Brexit Is Done ran 1.4x and Grand Theft Autism 2x over their estimates, both on moves.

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

Rehearsal clips first (rule 8): the swaying tower, the boat walk, the climb onto the bunk: 2-3 s practice clips each,
before the rest is built.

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

## The world (rule 1): the film's `PLAN` in metres (`python3 source/plan.py FILM sketch OUT.jpg`); places
benchmarked against references in `BENCHMARK` (rule 3, `python3 source/benchmark.py FILM OUT.jpg`)

The cell plan (chat 6, rule 1): 2.4 m wide (x -1.2 to 1.2), the back wall 4.2 m from shot 1's lens, 2.9 m high; the cot x -0.95 to 0.95, depth 3.45-4.18, top 0.45 m; the window x -0.3 to 0.3, sill 2.05, head 2.55, wall 0.45 m thick (outer face 4.65): a first-floor cell (lesson shoulder-tower: the top man's head about 6 m up outside); the moon travels 0.02 across, -0.88 towards the lens per metre down (lands on the floor in front of the cot); Danny sits at x 0, depth 3.85. Every other view of the cell is this plan with another camera.

Rehearsal clips sent (rule 8): the shoulder tower, practice v1 and v2, 27 Nov (notes/learn/shoulder-tower/); the walking boat: chat 3 (session_01J1JB7Xctbsw7fYYqMC2yQM); the climb onto the bunk: not yet.

Shot board sent (rule 11; rough.py board, then rough.py sent --delivered --board): not yet.

## The brief as a checklist (CLAUDE.md, 18 Oct): every detail of Sam's brief and notes, ticked before the first animatic
| # | from the brief or a note (copied word for word: wording, asterisk and bleep counts, positions, colours, props) | done? |
|---|------|------|
| 0a | Sam, 27 Nov: "run The Patriot character through our new drawing style to bring him up to speed" | approved: Sam, 27 Nov, on sheet v3 (collar band): "Looks good" |
| 0b | Sam, 27 Nov: "Start a new film file/ledger for The Patriot 5. I am still writing the screenplay." | yes |
| 1 | Shot 1: "We are in a British Prison cell. It is evening. We look dead ahead at the cot at the end of the room." | |
| 2 | Shot 1: "Danny Tommo is in the process of sighing deeply, downcast." | |
| 3 | Shot 1: "Above him, a grated window, letting in moonlight." | |
| 4 | Shot 1: "The Patriot's head appears suddenly at the window." Line: "Danny?" | |
| 5 | Shot 2: "From a side angle, we see Danny look up, react with surprise, and climb atop the bunk." Line (Danny): "Boys? Is that you?" | |
| 6 | Shot 3: "Close up of the grate and the Patriot." Line (Patriot): "Yeah, boss, it's us." | |
| 7 | Shot 4 (Sam, 27 Nov: all eight in the tower, Y; "This is the hardest thing in this film to pull off so you will have to learn this pose. It has been used in animation plenty." Lesson: notes/learn/shoulder-tower/lesson.md): "the side on view but on the other side of the wall. There's a tower of Patriot Platform people sitting on each other's shoulders to reach the cell window." | |
| 8 | Shot 4: "The tower is swaying slightly back and forth." | |
| 9 | Shot 4 line (Patriot): "Nick's head is up my arse. It's blood horrible. Anyway, we're 'ere to get you out." (Sam wrote "blood"; he records it, his take decides) | |
| 10 | Shot 5: "Close up on grate looking through at Danny." Line (Danny): "That's amazing, boys. What's the plan?" | |
| 11 | Shot 6: "We see from behind Danny's head. The Patriot is swaying back and forth behind the gr[ate]." | |
| 12 | Shot 6: "He is exaggerating with his hands." Line (Patriot): "We've been watching your videos, boss. We've got a plan. We've come up with a means of infiltration that's completely invisible to British authorities." | |
| 13 | Cut to shot 7: "Prison entrance. Two prison officers are looking forward at the camera, watching something from the right move slowly to the left with their pupils." | |
| 14 | Shot 8 (180): "The patriot platform boys are walking from left to right, eight of them, in a small boat (see patriots 2)." Sam (27 Nov): the Patriots 2 inflatable, "but let's make it orange." | |
| 15 | Shot 8: "They have clearly cut holes in the boat so their legs can come through and they can pilot it with their legs." | |
| 16 | Shot 8: "They are sheepishly coming up towards the guards." | |
| 17 | Shot 8: "They have a variety of Islamic religious gear wrapped over their usual stupid balaclava fascist outfits." Sam (27 Nov, N to my first mix): "The joke is that they are clueless fascists and most of patriot platform's hatred is directed towards Muslims. This needs to be accurate for the joke to land. It is a joke that targets them, not the Muslims". Sam (27 Nov, on the mosque-wear list): "Please base these clothes on migrants/small boat people rather than locals"; "Absolutely, yes. At least two of them" (black face veils, niqabs, over the balaclavas). Plan from the news photos (references/patriots-5/migrants): orange life jackets over dark puffer jackets and hoodies; a red-and-white patterned blanket round the shoulders on some; white knitted prayer caps on top of the balaclavas on some; at least two in black niqabs; prayer beads in one hand; no writing anywhere | |
| 18 | Shot 9 (180): "The guards stare. The one on the left goes: uuuh, what are you doing?" | |
| 19 | Shot 10 (180): "The Patriot startles, clearly not expecting to be seen." Line: "Oh, uh. Allahu Akbar." Sam (27 Nov): "Make the Allahu Akbar stumbling yet sincere. Like he's trying to play a role he's not used to, all of a sudden" | |
| 20 | Shot 11 (180): "The guards just stare at each other in baffled shock." | |
| 21 | Every video: Hook Text and the CranbriJoos sign-off; no title by default; MP4 under 50 MB. Sam (27 Nov): "You never need to suggest hook texts to me. Leave that blank until I provide it." | Hook Text (Sam, 28 Nov): "Danny Tommo Prison Break" |
| 22 | Sound: voices only (the script names no sound effects) | |
| 23 | Sam, 28 Nov: "avoid uniformity during the tower and boat scenes ... if they're all moving in the exact same way in the exact same time, then it will look robotic"; personalities "a one-word or few-word personality characteristic ... suggest them before you build those movements". Sam Y (28 Nov) to: traits (patriots5_cast FACES trait), Dean trembling at the tower's base driving the sway, each man's own touches in the tower and the boat (listed in Where things stand, Next 1-2). Crowd variety offered to Sam: 28 Nov (chat 11) |  |
| 24 | Sam, 28 Nov (chat 13): "Please ensure animatic contains predicted subtitles" (the screenplay's lines as subtitles, timed by the estimated beats until Sam records the voices) |  |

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
| 15 | cast | Danny | Sam, 28 Nov: "DT's eyes straight-on seem like dark pits. That scene may need illumination of some kind coming from the back of the cell." Then: "Danny's eyes problem traces back to his character sheet, I just wasn't sure about it until now. Definitely not right ... So it's not to do with the scene but the model" | approved: Sam, 28 Nov, "Y" | - | - | chat 12: fixed in his model (see Where things stand); no check measured an eye's white, now eyesread (examples notes/sam-notes/patriots5-cast/n15-*) |
| 16 | 8, 10 | all | Sam, 28 Nov (chat 13b, on the boat walk clip and the shot 10 still): "Work on the blankness behind the boat". Also, on "They're standing too close together": "Just the officers" (the boat crew keeps its spacing) | sent | blankcheck existed (shot 4) but a practice clip runs no checks and the gate stills never went through it | blank_backgrounds now holds the gate before/after stills | chat 13c: terraced houses with lit windows, far town, lamps lit, trees, road markings (Where things stand, Chat 13c); stills gate-road-v2.jpg and gate-patriot-v2.jpg sent; waiting on his notes |

Decisions made: moved to notes/archive/patriots5-notes.md (28 Nov). Kept: Sam 27 Nov: reference photos of big UK news sites need his OK (the Mirror's were used); the Hook Text stays blank until he gives it; the Allahu Akbar line is "stumbling yet sincere".

Screenplay and title: given 27 Nov 2026 (the film's start: kit tests, rule 90)

Cost line (recorded every handover; shown to Sam only on a problem): film so far 33.63% of a week (2026-11-28)
