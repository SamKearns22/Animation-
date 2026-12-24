# Notes for vetoed (one file, numbered; mark each done as it is fixed)

Title: Vetoed. Satire-style film (guides/satire.md), built from `source/satire_template.py` and MidTerminal's Oval
Office kit. Screenplay and title given by Sam, 17 Dec 2026.

## Where things stand (the ONE handover, 15 lines at most: overwrite it at every stage switch; move the old one to notes/archive/FILM-handovers.md)
- **Rules that bite next:** 102 (moves by numbers), 89 (new props critiqued alone), 5 (cause and effect on the desk)
- **Done (moves chat 3, 17 Dec):** timeline on Sam's two takes (cleaned by takes.clean, lips by words.track, voice check 0 faults); moves by numbers (notes/moves/vetoed.json): walk-in, lay-down, step back, stand, cross-draw, 4 recoils, aide jolt/flinches/eyes, backhand toss; clips 1-2 sent. The axe, pour and match are the practice chat's (session_01GznaAUqd4Kkf8X4YZZuQJN), keyed on vetoed.T. Before: plan; build chat 2: source/vetoed.py; board 1 sent; Sam's answers (below); board 2 sent 17 Dec ~10:50 (animations/vetoed/shot-board.jpg): closer camera, every moment posed with its prop (source/vetoed_props.py: axe, bottle, matchbox, match, held bill; prepper_cast.glock), desk damage per act.
- **Spent against the estimate (rules 24 and 44):** see ledger (board stage).
- **Next (17 Dec 11:45):** Sam (in the practice chat, 11:36): the axe, kerosene pour, matchbox, strike, drop and fire are built by practice chat 3 (session_01GznaARrEwU9GGjchF1Q7T5) by moveplan's full order (Right First Time), even if the animatic is late. This chat's stand-in axe and pour/match/fire were TAKEN OUT (git history: commits 'kerosene pour...' and 'axe stand-in...'); those beats hold board 2's key poses (trump_pose branches `elif T['in1'] <= t < T['drop_axe']`, `elif T['in2'] <= t < T['matchbox']`, `elif T['matchbox'] <= t < T['fire']`; fire_item). Chat 3 hooks its functions there and in people_at. Built and sent here: stretches 1-2 (walk-in to the toss and walk-out). Then: the animatic on Sam's Y. Known, not yet fixed: trump_stand z 3.45 puts his belly ~12 cm inside the desk (hidden; solids want >= 3.62); the clipping check reads the desk as farther than Trump (false faults) and the solid room cannot place anyone on this set: a process job. WAS: on Sam's Y to board 2: moves chat (Opus, high): the poses in vetoed.trump_pose / aide_pose are the KEY POSES; build the moves between them by numbers (rule 102): walk-in with the bill, lay-down, stand, draw from the jacket, recoil x4, toss, front-on step out and in (moves.gait, facing us: Sam, 17 Dec 4), three heaves, throw, pour, strike, drop, fire growing (fxsprites). Sam needs the work by 12:50 (17 Dec).
- **Walk-in fixed (walk chat, 17 Dec):** Sam: the aide's walk-in 'looks ridiculous' (gliding, stiff, paper floating). Cause: brisk gait (1.35 m/s) on a 0.6 m/s path, so the feet skated and straddled. Now moves.front_walk (new kit step: steps from distance, 1.7 a second, rise and fall, weight shift, narrow track; notes/learn/front-walk) in vetoed._walk_in; the held bill turns with his body (vetoed_props.held_paper). Path, speed, camera and cut unchanged. Clip 0-4 s re-sent (animations/vetoed/moves-1-walk-in.mp4). Not merged: claude/vibrant-babbage-bhac3l (the axe chat's own work). Match still 2.2x in PROP_K: the pour-and-match chat's, Sam told.
- **Animatic 2 (walk chat, 17 Dec):** axe branch merged (vibrant-babbage, with Sam's sound effects: vetoed_sound mix); desk shot: the aide now walks in from off frame right (AIDE_START, WALK2 0.75 m/s), stops, then lays the bill down as 'into law' ends (T arrive/lay/back/stare moved; T['stand'] and all after unchanged; silence 3.0 -> 2.5 s). Side-on eyes: faces.profile_eye in turnhead.eyes (Sam: 'like a fish or a reptile'). animations/vetoed-animatic.mp4 sent. Open with Sam: caption 'Act two here' (speech-to-text) vs 'Act here'; follow lines down to 2; readable check could not test (the clip render writes no readable.json).
- **Animatic 2 notes (17 Dec):** (1) the desk chair jumped at 17.08 s (Trump back with the axe): practice.py sets MS.DESK_CHAIR = (0, 4.2) on import and the film first imported it there; now vetoed._practice loads practice modules and puts back every kit setting they change (only the chair did). (2) the pour gurgle sat on T['pour'] (bottle at 40 degrees); now vetoed_sound.pour_flow places it on pourmatch's real flow (26.91-28.03 s). Animatic re-sent.
- **Animatic 3 notes (17 Dec):** (1) desk camera 10% closer (focal 2500 -> 2750, Sam); axe overhead checked in frame (axe.py's own CAM copy still says 2500: its judging only). (2) floor: midterminal_set.carpet draws the rug as 3D shapes (was a 1 px/cm picture, soft near the lens). (3) shot 1: the aide faces within FACE_MAX 18 deg of the lens (the path bends 23-32 deg; past 22.5 the kit drew the full 45-deg three-quarter, its weakest view) and steps across (moves.front_walk heading; planted foot drift < 6 mm).
- **Final chat (17 Dec, rg6osfGp):** stills 33.5-38 s checked: rug fire in front of the desk, behind the aide, clear of both faces (kept as built: it starts as the last of the top catches, so it spreads during the stare). Added `final` (whole film at 12 a second, drawn 2x and smoothed, as MidTerminal's final). Pre-flight run for the first time on this film: aide's head nods/tilts on his voice (HEAD_LIFE; Trump's line stays still: Sam's deadpan), acting rows, SHOT_MARKS, EFFECTS, draw_order, frame_at, PROP_SIZES; 16 false or chosen items answered in Exceptions. STUCK: solid room COULD NOT TEST (it only knows the places kit; this set is midterminal_set: Sam's separate process job, 17 Dec 6). Unstick: Sam's "Override", or that job. Asked Sam (Override, caption "two", sign-off lines).
- **NEXT (17 Dec, Sam):** final render chat: read notes/archive/vetoed-handover-final.md (the 2 s longer stare and floor fire built, not yet looked at; Hook Text set; final steps).
- **Sam's Y (18 Dec, pour-and-match chat 3):** the pour and match (animations/vetoed/pour-and-match.mp4, the new bottle) goes into the animatic as it is.
- **Needs Sam:** Y to board 2. (Tie and collar, note 2: Sam, 17 Dec: "Phenomenal work. This was way more what I was hoping for originally." Done; pocket welt and button kept.)
- **Complex-move fixes (process job, 17 Dec):** the axe's 10 faults now held by the shared kit (rule 102 (a)-(f); notes/learn/process/complex-move-fixes.md). For Vetoed: seated/rising Trump now gets his true distance (cover.at), the whole axe is recorded at its depth; axe, pour and pistol clips rechecked: no new fault lines. Any NEW move here: moveplan.record needs span, judged poses, held keys and a clean every-frame gate, or the clip will not send.
- **Prop sheets (rule 100 wider, Sam's Y 18 Dec):** every send of Vetoed now advises on 5 props (axe, kerosene bottle, matchbox, match, bill): each needs a photo line in references/props.txt and a look at its sheet (notes/props/vetoed/; `propsheet.py status vetoed`). The sheets show the matchbox almost wholly hidden in the fist.
- **Read:** source/vetoed.py MAP; guides/satire.md Movement.
- **Lost / Added:** Lost: the two chairs before the desk (Sam: Y). Added: props drawn bigger than life (gun 1.8x, bottle 1.5x, match 2.2x) to read on a phone; a flag pin on the aide (not drawn yet).
- **Open rule requests:** none.
- **For Claude:** NEVER build a part Sam has given to another chat, however close the deadline (Sam, 17 Dec: "I told you NOT to build those quite explicitly ... Don't do that again"): wait, ask that chat, or tell Sam the part is late. CAMS['desk'] ((0.3,1.38,-3.0),(0.3,1.22,3.0),2500); his x+ is screen LEFT (facing us): R hand targets x>0 or the arms cross; VP props take f / k for k times life size; Trump's reaching arms and props are drawn again over the desk (trump_items, Huang-derful's way); BOARD_BEATS feeds rough.py board (new: a long shot's moments).

## Plan extras (rules 24-26, 54, 55)

Unmeasured share of the total: about a third (the axe, pour and match moves have no past cost).

| thing, build or risky move | KNOWN (where) or NEW | why (3D? parts the camera sees) | stage | estimate (% of a week) | measured from | spent |
|---|---|---|---|---|---|---|
| Oval Office, door shot (shot 1) | KNOWN: midterminal_set / midterminal_moves door + walk-in | same camera as MidTerminal shot 1, the aide replaces Trump in the doorway | sets | 0.3 | MidTerminal reuse | |
| Oval Office, desk camera (shot 2) | KNOWN set, NEW camera | straight on at the Resolute desk: Trump seated middle, aide standing right cheated front-on; Trump leaves frame left and returns | board | 1.0 | coplifting board 2.2 (half: one new camera) | |
| Trump, seated then standing | KNOWN: midterminal_cast.TRUMP; huangderful_s4 seated at the desk; sitting.py stand_up | front view at the desk | cast | 0.2 | reuse | |
| Trump walking out left and back (side / three-quarter view) | NEW: his face is front-on only (Sam, 5 Dec, Huang-derful note 44) | his own measured face turned | cast | 2.0 | pose-kits 'turned' about 2% | |
| Republican aide | NEW (people kit, no likeness) | young man, suit; front, side, back on the cast sheet | cast | 1.0 | coplifting cast 2.5 (four people) | |
| The bill | NEW prop, drawn in vetoed.paper_item, vetoed_props.held_paper (a sheet of paper; Sam, 18 Dec: it counts as a prop) | shows 4 bullet holes, then chopped into pieces, wet, burning | cast | 0.3 | unmeasured | |
| Pistol | KNOWN prop: prepper_cast.glock; prepper_fx muzzle flash | held one-handed, aimed down at the desk | cast | 0.2 | reuse | |
| Axe | NEW prop, drawn in vetoed_axe._draw_axe_on | wood handle, steel head; side view only | cast | 0.4 | unmeasured | |
| Kerosene bottle | NEW prop, drawn in pourmatch.bottle_prop, pourmatch.bottle_desk_item | side view, tips to pour; stream of liquid | cast | 0.4 | unmeasured | |
| Matchbox | NEW prop, drawn in pourmatch.box_prop | tiny (one prop per row: Sam, 18 Dec) | cast | 0.15 | unmeasured | |
| Match | NEW prop, drawn in pourmatch.match_prop, pourmatch.match_fall_item | tiny: strike, flame | cast | 0.15 | unmeasured | |
| Desk on fire, flames to the end | KNOWN: fxsprites fire_sprite | whole desk top burning, they stare across it | moves | 1.0 | MidTerminal flames (unmeasured) | |
| Move: aide walks in, lays paper down | KNOWN walk-in; NEW lay-down (moveplan) | hand to desk top | moves | 0.6 | coplifting moves 4.6 / 8 | |
| Move: Trump stands, draws pistol, 4 shots, eyes on aide | NEW (moveplan) | arm down to paper, head up; recoil x4 | moves | 1.0 | coplifting moves | |
| Move: aide reels back | NEW (acting set) | | moves | 0.3 | | |
| Move: throw pistol, step off, return with axe | NEW (moveplan) | throw out of frame; walk out/in | moves | 0.6 | | |
| Move: 3 heaving axe chops, eyes up between | NEW, risky (rule 8 rehearsal) | overhead two-hand swing to the desk; cuts in paper and desk | moves | 1.5 | unmeasured | |
| Move: pour kerosene, eyes on aide | NEW, risky | bottle tips, stream, wet patch | moves | 1.0 | unmeasured | |
| Move: strike match, drop, desk catches | NEW, risky | flame grows from the match | moves | 0.8 | unmeasured | |
| Sounds | Sam adds them himself | gaps left only | animatic1 | 0.0 | | |
| Animatic 1 | | | animatic1 | 2.0 | huangderful animatic 2.9 | |
| Notes rounds (2) | | | round | 5.0 | disgraced rounds+fixes 7.4 | |
| Final | | | final | 1.5 | huangderful final 1.7 | |
| Plan (this chat) | | | plan | 1.0 | coplifting plan 0.7 | |

Eyelines and holds: shot 1, aide looks ahead to the desk; shot 2, Trump looks at the aide's eyes throughout (never
at the paper, gun, axe or bottle); the aide looks at Trump, then at the gun, the axe, the fire, and back. Sound
effects: shots at each "blam" (named in the script). Bleeped words: none.

## The world (rule 1)
The Oval Office of MidTerminal, unchanged: door, Resolute desk, chair. Shot 1 uses MidTerminal's door camera.

Rehearsal clips sent: (not yet: the chops, the pour and the match, offered to Sam as practice, question 4)

Shot board sent: 17 Dec (animations/vetoed/shot-board.jpg, with beats-board.jpg: every beat of shot 2)

## The brief as a checklist (CLAUDE.md, 18 Oct)
| # | from the brief or a note (copied word for word) | done? |
|---|------|------|
| 1 | Title: Vetoed | |
| 2 | The satire: The bill arrives on his desk and he stares at his aide as he destroys it in increasingly absurd ways. | |
| 3 | Shot 1: Facing the Oval Office door (same opening shop from MidTerminal) | |
| 4 | Republican Aide: (walking in, door opening) Sir, I have the Epstein Files Transperency Act | |
| 5 | *change camera angle here to show Trump seated at desk, Aide approaching and putting the paper before him* | |
| 6 | Aide (continuing seamlessly): for you to sign into law. | |
| 7 | *a moment of silence as Trump stares into the aide's eyes* | |
| 8 | *Trump stands up and whips out a pistol and starts shooting the piece of paper before him. Blam, blam, blam, blam. Four measured shots.* | |
| 9 | *At no point does he break eye contact.* | |
| 10 | *The Aide has reeled back, eyes shocked* | |
| 11 | *Trump throws away the pistol, steps off screen, and returns with an axe.* | |
| 12 | *With heaving pathetic movements he begins to strike the paper and the Oval Office desk with the axe.* | |
| 13 | *He keeps looking up into the Aide's eyes between chops.* | |
| 14 | *After three mighty chops he throws the axe to the ground and steps off camera* | |
| 15 | *Trump returns into frame with a bottle of kerosene which he dumps over the paper and desk.* | |
| 16 | *He doesn't break eye contract with the aide, who is increasingly alarmed,* | |
| 17 | *as he whips out a match box, lights it, and sets the whole desk on fire.* | |
| 18 | *They stare at each other across the flames.* | |
| 19 | Trump: Vetoed. I vetoed it. | |
| 21 | Sam, 17 Dec, 1: Y (one camera after the cut, Trump walks out and back in on the left) | |
| 22 | Sam, 17 Dec, 2: Straight on at the desk, the aide standing before the desk to the right, Trump sat in the middle and exiting to left and back again. Framing it where the aide is still front-on towards the camera despite being positioned towards Trump and the events on the desk, South-park style, so that audience legibility is always prioritised. | |
| 23 | Sam, 17 Dec, 3: Make him in his thirties | |
| 24 | Sam, 17 Dec, 4: Yes though I will find the sound effects myself as always | |
| 25 | Sam, 17 Dec, 5: Y, run these on the side so the rest of the project isn't delayed | |
| 26 | Sam, 17 Dec, 6: Y (the four partly working tools fixed as a separate process job) | |
| 20 | Every video ends with the CranbriJoos sign-off; Hook Text is Sam's (not given yet) | |
| 27 | Planning: the acting list, one row per line (rule 74) | done: 'Acting rows' below, from the beat sheet Sam agreed 17 Dec |
| 28 | Planning: the general audit (each body alone; start from the template) |  |
| 29 | Planning: the PLAN of the world in metres, a camera per shot (rule 1) |  |
| 30 | Planning: the BENCHMARK, 8-10 things per place beside the references (rule 3) |  |

## Acting rows (rule 74; from notes/archive/vetoed-beats.md, agreed and sent to Sam 17 Dec)
| line | who | shot and why | face | body | lands on |
|---|---|---|---|---|---|
| 1 "Mr. President, I have the Epstein Files..." | aide | door: wide, single, MidTerminal's opening; the bill arrives | a little nervous, proud | pushes the door open, walks in holding the paper in front; head nods and tilts on his voice | "Mr. President" (door) |
| 1 "...for you to sign into law." | aide | desk: straight on, aide right turned to us (Sam, 17 Dec 2) | polite, hopeful | lays the paper down, steps back, hands together | "sign" |
| silent | trump | desk: seated middle, eyes on the aide, never the paper | cold, dead calm | none | the silence |
| stare, pistol, axe, kerosene (silent) | trump | desk: one camera after the cut (Sam, 17 Dec 1) | calm, measured; eyes never leave the aide | stands, draws from the jacket, 4 shots; tosses gun, out left, 3 feeble chops; pour, strike, drop | each shot, each chop, the flames |
| stare, pistol, axe, kerosene (silent) | aide | desk | unsure, then shock, alarm, real fear | blink and half-smile; jolts back, flinches; eyes follow Trump; leans away from the fire | first shot, each chop, the fire |
| 3 "Vetoed. I vetoed it." | trump | desk: across the flames | completely deadpan, no smile (Sam, 17 Dec 2) | none: still, only his mouth moves (so no head tilt or nod: HEAD_LIFE trump False) | "I vetoed it" |
| 3 (listening) | aide | desk | frozen, eyes wide | none | "Vetoed" |

## References as checklists (guides/satire.md)
| reference | what it shows | ours matches? |
|---|------|------|
| MidTerminal's Oval Office (approved) | gold drapes, blue carpet with seal, Resolute desk, door | reused as is |

## Exceptions (rule 13)
| check | who | why | looked at full size (sheet, panel) |
|---|---|---|---|
| `house style: the film has no PROP_SIZES: the real-size check for props and set pieces` | - | props are drawn bigger than life on purpose so they read on a phone (gun 1.8x, bottle 1.5x, match 2.2x: PROP_K; Sam told, Lost/Added); the set is MidTerminal's, sized there | animatics 2-3 and source/data/vetoed-sheet.jpg | chosen | none |
| `ACTING: vetoed has talking lines but no moves file (story/vetoed-moves.txt): its faces and head moves are never sized or set (Milburn is the minimum, Sam 30 Nov)` | - | the moves are set by numbers in notes/moves/vetoed.json (rule 102) and the agreed beat sheet, not a story moves file; faces from the acting set; the aide's head acting from his voice (HEAD_LIFE) | clips 1-2 and animatics 2-3, sent to Sam | chosen | none |
| `S7: the film lays the house look itself; the engine does it (it would go on twice)` | - | this film renders with its own clip/final (no engine), so the house look goes on once, in still() | source/data/vetoed-sheet.jpg (17 Dec final chat) | chosen | none |
| `4.00 s (shot desk): credenza part 1 (7.54 m away) is drawn over credenza part 2 (7.79 m, nearer): passes through it on screen (111 of 153 frames checked, up to N px)` | - | false: the check misreads the Resolute desk and credenza depths (handover: "reads the desk as farther than Trump"); drawn order is right | source/data/vetoed-sheet.jpg (17 Dec final chat), 4.00 s | real | process job (the check, not the drawing): the clipping check on this set |
| `4.00 s (shot desk): desk part 2 (5.52 m away) is drawn over desk part 3 (6.36 m, nearer): passes through it on screen (109 of 153 frames checked, up to N px) [2 like it: shot desk, 4.00 s]` | - | false: the check misreads the Resolute desk and credenza depths (handover: "reads the desk as farther than Trump"); drawn order is right | source/data/vetoed-sheet.jpg (17 Dec final chat), 4.00 s | real | process job (the check, not the drawing): the clipping check on this set |
| `4.00 s (shot desk): desk (5.59 m away) is drawn over trump armL (3.82 m, nearer): passes through it on screen (27 of 153 frames checked, up to N px)` | - | false: Trump sits BEHIND the desk; the check reads the desk as farther (known); the desk covering his lower body is correct | source/data/vetoed-sheet.jpg (17 Dec final chat), 4.00 s | real | process job (the check, not the drawing): the clipping check on this set |
| `4.00 s (shot desk): desk (5.59 m away) is drawn over trump armR (3.82 m, nearer): passes through it on screen (27 of 153 frames checked, up to N px)` | - | false: Trump sits BEHIND the desk; the check reads the desk as farther (known); the desk covering his lower body is correct | source/data/vetoed-sheet.jpg (17 Dec final chat), 4.00 s | real | process job (the check, not the drawing): the clipping check on this set |
| `4.00 s (shot desk): desk (5.59 m away) is drawn over trump body (3.94 m, nearer): passes through it on screen (27 of 153 frames checked, up to N px)` | - | false: Trump sits BEHIND the desk; the check reads the desk as farther (known); the desk covering his lower body is correct | source/data/vetoed-sheet.jpg (17 Dec final chat), 4.00 s | real | process job (the check, not the drawing): the clipping check on this set |
| `5.75 s (shot desk): aide armR (5.40 m away) is drawn over trump armR (3.82 m, nearer): passes through it on screen (1 of 153 frames checked, up to N px)` | - | false: the aide stands in front of the desk laying the bill down, nearer the lens than Trump; his arm over Trump's is correct (same depth misreading) | source/data/vetoed-sheet.jpg (17 Dec final chat), 5.75 s | real | process job (the check, not the drawing): the clipping check on this set |
| `5.75 s (shot desk): aide armL (5.10 m away) is drawn over trump armR (3.82 m, nearer): passes through it on screen (2 of 153 frames checked, up to N px)` | - | false: the aide stands in front of the desk laying the bill down, nearer the lens than Trump; his arm over Trump's is correct (same depth misreading) | source/data/vetoed-sheet.jpg (17 Dec final chat), 5.75 s | real | process job (the check, not the drawing): the clipping check on this set |
| `5.75 s (shot desk): aide armR (5.40 m away) is drawn over trump body (3.94 m, nearer): passes through it on screen (1 of 153 frames checked, up to N px)` | - | false: the aide stands in front of the desk laying the bill down, nearer the lens than Trump; his arm over Trump's is correct (same depth misreading) | source/data/vetoed-sheet.jpg (17 Dec final chat), 5.75 s | real | process job (the check, not the drawing): the clipping check on this set |
| `6.00 s (shot desk): aide armL (5.10 m away) is drawn over trump body (3.94 m, nearer): passes through it on screen (1 of 153 frames checked, up to N px)` | - | false: the aide stands in front of the desk laying the bill down, nearer the lens than Trump; his arm over Trump's is correct (same depth misreading) | source/data/vetoed-sheet.jpg (17 Dec final chat), 5.75 s | real | process job (the check, not the drawing): the clipping check on this set |
| `rule 38 (drawn angle): 0.57 s: shot door: aide is seen side (face 76 degrees off the lens): draw them front on and show where they look with focus (focus, not turn), or list it in THREE_QUARTER_OK with the reason (a walk, exit or back) (and 29 more sampled frame(s))` | - | false: the aide is drawn front-on (within 18 degrees, FACE_MAX); the check reads the walk path heading, not the drawing | source/data/vetoed-sheet.jpg (17 Dec final chat), 0.57 s | real | process job (the check, not the drawing): rule 38 reads the drawn view |
| `rule 38 (drawn angle): 9.00 s: shot desk: aide is seen side (face 76 degrees off the lens): draw them front on and show where they look with focus (focus, not turn), or list it in THREE_QUARTER_OK with the reason (a walk, exit or back) (and 9 more sampled frame(s))` | - | false: drawn front-on with his eyes on Trump (Sam, 17 Dec 2, South-park style); the check reads where he faces in the room, not the drawing | source/data/vetoed-sheet.jpg (17 Dec final chat), 9.00 s | chosen | none (Sam's framing, 17 Dec) |
| `rule 38 (drawn angle): 33.10 s: shot desk: trump is seen three-quarter (face 30 degrees off the lens): draw them front on and show where they look with focus (focus, not turn), or list it in THREE_QUARTER_OK with the reason (a walk, exit or back)` | - | Trump looks across at the aide while lighting the fire (beat sheet: eyes never leave the aide); drawn near front-on, reads clearly | source/data/vetoed-sheet.jpg (17 Dec final chat), 33.10 s | chosen | none (Sam's framing, 17 Dec) |
| `rule 75: the film has HOOK but no KEEP_CLEAR, so nothing checks what the Hook Text covers: list the faces, action and signs it must not cover [(name, box_at)]` | - | no KEEP_CLEAR yet; the Hook Text and captions over faces/action checked by eye on the finished film's frames instead (Sam told) | animations/vetoed-vertical.mp4 frames, this chat | real | next film: add KEEP_CLEAR to the film template |

Acting notes sent to Sam: 17 Dec (inside the beat sheet, every person, every beat)

## Notes
| # | shot | time | note | line | should have caught | critique saw it? | status |
|---|------|------|------|------|--------------------|------------------|--------|
| 1 | cast | - | The aide's tie: is it in proportion? (it was about half a real tie) | new kind (tie width) | none (no check measured garment widths against real sizes) | no critique | fixed: real tie and V via tailoring tie_w / v_wide; kittest tie_real_width |
| 2 | cast | - | Sam on the fixed tie (close-up): "If the tie isn't good, why did you deliver it?" Knot a flat block narrower than the blade under it, the tip stopping short over a white triangle, no shirt collar in the front view | new kind (garment detail) | none: I judged only the width he asked about, at phone size, and passed the rest as acceptable; no real photo beside it at full size | no critique | fixed 17 Dec (Sam's Y): body._real_tie_front, views_c._real_tie_three / _real_tie_side (tie_w people only): collar band and points, tapering knot with dimple, blade widening fast and running behind the button, jacket collar round the neck, breast pocket welt; checked beside real photos (Savile Row four-in-hand, two open-jacket suits) at full size; kittest tie_real_width passes |
| 3 | desk | 5-7 s (practice/walk chat) | The aide's walk-in "looks ridiculous": gliding, stiff, the paper floating (backfilled 18 Dec, fix 5) | seen before (M2: moves take a natural time; feet skating) | none: no check compared stride with path speed | not recorded | fixed 17 Dec: moves.front_walk (steps matched to speed, rise and fall, weight shift) |
| 4 | desk | side-on beats | Fish eyes: side-on, the eye sat on the side of the head (backfilled 18 Dec, fix 5) | new kind (P15 added) | none: the turned-head kit drew a front eye on a profile | not recorded | fixed 17 Dec: faces.profile_eye (side-on eyes look forward) |
| 5 | desk | 17.08 s (animatic 2) | The desk chair jumped as Trump came back with the axe (backfilled 18 Dec, fix 5) | seen before (M1: nothing jumps mid-shot) | pop finder (it did not run on animatics; fix 1 runs it on every finished video) | not recorded | fixed 17 Dec: vetoed._practice puts back the settings practice files change (chair) |
| 6 | desk | 26.9-28.0 s (animatic 2) | The pour gurgle sat on the bottle's tilt, not on the liquid (backfilled 18 Dec, fix 5) | new kind (sound timing; no picture line) | none: sounds were placed on the plan's beat time, not the drawn flow | not recorded | fixed 17 Dec: vetoed_sound.pour_flow on pourmatch's real flow |
| 7 | desk | 17-23 s (axe chats 2 and 4) | The axe goes through his own neck, arm and body as he swings, and through the desk line as it lands: "the tool was built from the ground up to avoid clipping"; "there's nothing wrong with it being drawn over the body" (the fault is passing through); given in two chats (backfilled 18 Dec, fix 5) | seen before (P10: no body through itself or a prop; given twice in Vetoed) | clipcheck: the axe was never recorded, so it could not see it | not recorded | fixed 17 Dec: the axe recorded at its true depth (cover.thing); the shared kit holds the ten complex-move causes (rule 102) |
| 8 | desk | 26.7-28 s (pour chat) | The bottle flips under his armpit and clips through his arm; he should lift it in front and pour; he puts the bottle into his body and it disappears; "the clipping errors seem ceaseless", frustrating to be passed a clip with a clipping error (backfilled 18 Dec, fix 5) | seen before (P10; P1: the hand holds the prop the right way; Patriot 3 had it) | held3d's wrap: pourmatch set its own grip and lost it (fix 10) | not recorded | fixed 17 Dec in pourmatch; fix 10: practice calls the shared parts |
| 9 | desk | pour (pour chat) | The bottle reads as a flat yellow block: no shape, plain label band; make it 1x life size (backfilled 18 Dec, fix 5) | seen before (O3: a prop named at phone size; O4: real size) | prop sheet (looked at, passed); real-size check | not recorded | fixed 17 Dec: shaped bottle, cap ring, label; 1x life size |
| 10 | desk | 10.8-15 s | The pistol "so absurd looking", a clown's pistol: props 1.5-1.8x life size (backfilled 18 Dec, fix 5) | seen before (O4: everything its real size) | real-size check: it flagged it; a chat answered "chosen" without Sam's words (fix 6) | not recorded | fixed 17 Dec: pistol 1.0x; catalogue line corrected (fix 9) |
| 11 | desk | board 1 (10:01) | "We should zoom into the Trump-Aide scene more, currently we feel a bit far away" (backfilled 18 Dec, fix 5) | seen before (S1: what the beat needs is big enough) | none: nothing measures a lead's size on a phone (Sam: N to that tool, fix 7) | not recorded | done: camera set back with a longer lens |
| 12 | desk | animatic | "The Trump action is too small" (too far away, 2nd time) (backfilled 18 Dec, fix 5) | seen before (S1; 2nd time in Vetoed) | none (as row 11) | not recorded | done: camera 10% closer (focal 2750) |
| 13 | desk | final (17:25) | Trump still looks a bit small, smaller than he did in MidTerminal; no time to fix; why? (too far away, 3rd time) (backfilled 18 Dec, fix 5) | seen before (S1; 3rd time in Vetoed: fixed by eye twice) | none (as row 11) | not recorded | open: not fixed (posted); answered in the lessons chat |
| 14 | desk | 15-16 s (Sam's clock; 17.08-17.5 s film) | "What happened to seconds 15-16? A bunch of new pictures that freak out?" (backfilled 18 Dec, fix 5) | new kind (render: 4 frames at half size) | pop finder on the finished video (fix 1) | no critique | fixed: frames redrawn (fc1eaa2); cause fixed in the kit (fix 3: film_engine.one_copy) |
| 15 | desk | 29.2 s (Sam's clock) | "THE BOTTLE JUST DISAPPEARS" as the fires start to spread (backfilled 18 Dec, fix 5) | seen before (M1: nothing vanishes mid-shot; bottle cut off once before in Vetoed) | permanence (rule 105, built after); pop finder (fix 1: finds it alone in 28-29.8 s) | no critique | fixed in the source; posted video kept as Sam posted it |
| 16 | desk | - | "I also believe Trump can walk in and out of shot in a 'front facing' style" (backfilled 18 Dec, fix 5) | choice | choice | not recorded | choice: he steps sideways out of frame left and back, facing us |

Decisions made (kept so a long session or a new session never has to rediscover them):
- 17 Dec (Sam on board 1): 1 zoom in on the Trump-aide scene, check proportions (true sizes: desk 1.83 x 0.76 m, Trump 1.90 m, aide 1.80 m; the aide nearer the lens), show the pistol, axe and kerosene moments; 2 no chairs (not in the screenplay); 3 the aide's tie is fixed in another chat; 4 no turned views: Trump walks out and back facing us (in line with the series' other films); the work is needed by 12:50.
- 17 Dec (Sam: "I don't believe we will need those poses in this film so N"): no turned views for Trump; he stays facing us and steps sideways out of frame to the left and back in. Choice, not a fault.
- 17 Dec: Sam asked if the aide's tie is in proportion. Answered: no, about a third of a real tie's width (a real blade is about a fifth of the shoulders; ours about a nineteenth) with no widening below the knot; fixed on his Y: a real-width tie that narrows into the knot and a wider shirt V, in every view (people kit tailoring 'tie_w 2.0, v_wide 1.6'; body.plain_torso, views_c; kittest tie_real_width). Other films unchanged.
- 17 Dec (the brief's event, Sam 08:50): Donald Trump vetoes the potentially incriminating Epstein Files Transparency Act.
- 17 Dec (Sam, note 1): Y, run the prop practice on the side so the rest of the project isn't delayed (side chat, notes/learn/vetoed-props/).
- 17 Dec (board): desk camera set back 5 m with a long lens; aide marks inside the app-safe area; aide's walk-in 0.7 m/s so he is still in shot at the cut; the two wooden chairs before the desk left out (asked).
- 17 Dec (Sam's answers): shot 2 is straight on at the desk: Trump seated in the middle, the aide standing before the
  desk on the right, his body cheated front-on to the camera while his eyes are on Trump (South Park style: the
  audience reads him first); Trump exits and re-enters on the left. Replaces the side-on proposal.
- 17 Dec: the aide is a man in his thirties, navy suit, red tie, side parting, flag pin.
- 17 Dec: Sam adds every sound effect himself; we add none. Leave clear gaps at each shot, chop, pour, strike, whoosh.
- 17 Dec: the axe, pour and match practice runs in its own side chat (Kind: practice, notes/learn/vetoed-props/);
  the four tool faults in their own process chat. Neither holds up the film.
- 17 Dec: the pistol comes from inside his jacket (Sam: 1). Trump's last line is completely deadpan, no smile (Sam: 2). Beat sheet agreed.
- 17 Dec: everything after the cut is one locked camera (the screenplay names only one change); Trump leaves and
  re-enters that frame. Shot 2's framing: see Sam's answer above.
- 17 Dec: the pistol is the kit's Glock, held in one hand pointed down at the paper while his head stays up.
- 17 Dec: shots fired are sound effects the script names ("Blam"); other effects asked (question 3).

## Kit found at the start
(kitfilm begin, 17 Dec: the catalogue's best rows per brief line; the face tool per real person filed under references/faces; a row is KNOWN only once a person checks it)
- "The satire: The bill arrives on his desk and he stares at his aide as ": satire: nothing fits: build new, and say so; bill arrives: nothing fits: build new, and say so; desk: nothing fits: build new, and say so; aide: nothing fits: build new, and say so
- "Shot 1: Facing the Oval Office door (same opening shop from MidTermina": oval office door: Oval Office (gold drapes, blue carpet; MidTerminal): an oval room in m [`source/midterminal_set.py` (`render(img, cam, peo]
- "Republican Aide: (walking in, door opening) Sir, I have the Epstein Fi": epstein: nothing fits: build new, and say so; act: nothing fits: build new, and say so
- "*change camera angle here to show Trump seated at desk, Aide approachi": show trump seated: Sitting kit (8 Nov): measured seats (office chair that reclines and sw [`source/sitting.py` (`Seat`, `Desk`, `pose`, `stan]; change: nothing fits: build new, and say so; desk: nothing fits: build new, and say so; approaching: nothing fits: build new, and say so
- "Aide (continuing seamlessly): for you to sign into law.": sign: nothing fits: build new, and say so; law: nothing fits: build new, and say so
- "*a moment of silence as Trump stares into the aide's eyes*": trump: Trump, Putin, Zelensky, Claudia [`source/traitors_cast.py`]; moment: nothing fits: build new, and say so; silence: nothing fits: build new, and say so; aide: nothing fits: build new, and say so
- "*Trump stands up and whips out a pistol and starts shooting the piece ": trump stands: Trump, Putin, Zelensky, Claudia [`source/traitors_cast.py`]; measured shots: Any measured-face person's head turned (three-quarter, side, three-qua [`source/turnhead.py`: `register(Person(...))` + `i]; piece: Building site and grand-room pieces for the places kit (Open Wounds, 2 [`source/places_site.py` (registered into places_pa]; whips: nothing fits: build new, and say so
- "*At no point does he break eye contact.*": break eye contact: One labelled contact sheet from any film in one command (was rule 48,  [`source/sheet.py FILM TIMES... [--crop] [--clean]`]; point: nothing fits: build new, and say so
- "*The Aide has reeled back, eyes shocked*": reeled: nothing fits: build new, and say so
- "*Trump throws away the pistol, steps off screen, and returns with an a": trump throws away: Trump, Putin, Zelensky, Claudia [`source/traitors_cast.py`]; pistol: nothing fits: build new, and say so; steps: nothing fits: build new, and say so; screen: nothing fits: build new, and say so
- "*With heaving pathetic movements he begins to strike the paper and the": oval office desk: Oval Office (gold drapes, blue carpet; MidTerminal): an oval room in m [`source/midterminal_set.py` (`render(img, cam, peo]; heaving pathetic movements: Are a group's movements their own? (The Patriot 5, 28 Nov; Sam: "if th [`source/unison.py` (`faults`)]; begins: nothing fits: build new, and say so; strike: nothing fits: build new, and say so
- "*He keeps looking up into the Aide's eyes between chops.*": keeps: Grin that keeps its look on a small figure (new films: lines shrink wi [`source/faces.py` house_mouth (grin_scaled)]; chops: nothing fits: build new, and say so
- "*After three mighty chops he throws the axe to the ground and steps of": mighty chops: nothing fits: build new, and say so; throws: nothing fits: build new, and say so; axe: nothing fits: build new, and say so; ground: nothing fits: build new, and say so
- "*Trump returns into frame with a bottle of kerosene which he dumps ove": bottle: Tins, 2 L bottles, Alexa (whole, smashed, on rod legs with a knife), c [`source/prepper_fx.py`]; trump returns: Trump, Putin, Zelensky, Claudia [`source/traitors_cast.py`]; frame: Nothing flips from in front to behind in one frame within a shot (rule [`source/clipcheck.py` (`flip_faults`; the film's `]; kerosene: nothing fits: build new, and say so
- "*He doesn't break eye contract with the aide, who is increasingly alar": doesn't break eye contract: Water burst when a big body breaks the surface, flat house style, in m [`source/flying_whales_fx.py` (`burst_parts`, `draw]; aide: nothing fits: build new, and say so; increasingly alarmed: nothing fits: build new, and say so
- "*as he whips out a match box, lights it, and sets the whole desk on fi": fire: Fire, smoke and water effects, flat house style, in metres through any [`source/fxsprites.py` (`fireball_sprite`, `Puff` +]; match box: The shot board and its gate (rule 11; craft chats 7-8, 17-18 Nov). Eve [`source/rough.py` (`board`, `board_frames`, `board]; whips: nothing fits: build new, and say so; lights: nothing fits: build new, and say so
- "*They stare at each other across the flames.*": flames: Fire, smoke and water effects, flat house style, in metres through any [`source/fxsprites.py` (`fireball_sprite`, `Puff` +]
- "Trump: Vetoed. I vetoed it.": trump: Trump, Putin, Zelensky, Claudia [`source/traitors_cast.py`]; vetoed: nothing fits: build new, and say so
- "Every video ends with the CranbriJoos sign-off; Hook Text is Sam's (no": hook text: Hook Text beside a person, three rows (`--w`); 😅 emoji [`source/hook_text.py`, `1f605.png`]; sam: Word times from Sam's takes (speech-to-text; Open Wounds chat 29, 26 N [`source/words.py` (`times`, `text`, `track`, `at_w]; video ends: nothing fits: build new, and say so; sign-off: nothing fits: build new, and say so

## Methods for this film (read before planning)
(methods.py at the film's start: the proven way for each kind of thing this film has; plan every person, place and move with these; a NO PROVEN WAY line is practised first or said to Sam plainly)
- Sitting (chair, bench, bed, car), standing up, sitting down (brief: "seat"): the sitting kit's measured seats and moves; R7's lower body (lap, knee, bum); every straight edge he sits on named in LEVEL_PIECES so it reads level both sides. Tool: sitting.py (Seat, Desk, pose, stand_up, sit_down); moves.seated; levelcheck.py. Not: hand-built legs per shot (DWP'd 3, twice); the bed's edge stepping down beside him (The Patriot 5, 23). Proof: kittest straight_edges_read_level.
- Light in a place seen in more than one shot (brief: "light"): light from a real source in the place (window, lamp, moon); the first view of a place is its main style; PLACE_VIEWS names each view so every other one keeps its light. Tool: places.py (places file); lightcheck.py (PLACE_VIEWS). Not: light set per shot (The Patriot 5 notes 39, 44, 47, 48). Proof: kittest places_keep_one_light.
- A new or complex move: reaching, taking, carrying, stepping, opening, moving through a set, people and things passing in front of each other (brief: "door"): moves by numbers: the room as solids in metres; every target tried from every sensible standing spot by the standard tests before drawing; only what passed is planned; arms and feet solved from where hands and feet must be, feet pinned to the floor; checked every 12th of a second, finer only round a fault; after any change every body part looked at. Tool: moveplan.py (sweep, judge_with, assign, timeline, arm_to, scan, record); world.py (THROUGH, SEEN, LAYER, LOOK); stepup.py (feet). Not: moves posed by eye then fixed note by note (Coplifting robber, chats 7-13: through the fridge and door, two drinks in one hand). Proof: rule 102; kittests moves_by_numbers_plans_like_the_robber, layer_check_sees_who_is_in_front.
- Eyes wide, a stare, shock (brief: "stare"): the house eye that opens wide (the lids open, the coloured part keeps its size so white shows round it). Tool: faces.eyes (wide); turnhead.eyes (st['wide']); the acting set. Not: eyes that could not open (The Patriot 5, 51).

## 17 Dec, final chat: the bottle vanished (Sam, after upload)
Cause: people_at drew the pour's items only until fire + 2.0 s, and those items included the bottle stood on the desk
("for the rest of the film"). The bottle went at 32.08 s, as the fire spread. No check read it: the pop-in test needs
scene(t), which this film lacks; probe_marks is opt-in and no film used it. Source fixed (items from the pour to the end);
the delivered film was NOT re-rendered (Sam: investigate and prevent, not re-render).
Prevention: source/permanence.py, run by preflight for every film with people_at: any drawn kind that disappears before
the film ends is a fault unless the film's LEAVES names it. Checked on the old code: it flags the bottle at 32.08 s.
Open: the thrown axe leaves the drawing at 23.42 s (it falls below the floor in the flight code); not in LEAVES, so the
next Vetoed pre-flight stops on it until someone checks where it lands.
Also found in the final: 4 frames (17.08-17.5 s) came out as a wide room view in the parallel render only; re-drawn singly.

Cost line (recorded every handover; shown to Sam only on a problem): film so far 28.73% of a week (2026-12-17)

## Lessons (18 Dec, kitfilm.py lessons vetoed)
Posted (Sam, 17 Dec). Lessons not yet acted on: notes/archive/vetoed-lessons.md (8, sent to Sam). End-of-film kit tests: 36 red, named in notes/archive/vetoed-end-reds.md (9 are this container's).

| not kit | vetoed_sound.py | this film's own sound mix: Sam's sound effects placed on Vetoed's beats (pour flow, shots, fire) |

- 18 Dec (tool-health job): `freeze/vetoed` is the film's saved-copy branch (tag film/vetoed, save 41a13c321). It holds no work of its own: it points at a save already on the main line (0 commits ahead), so nothing to merge; it stays apart on purpose (source/freeze.py). The body check on `animations/vetoed/moves-2-pistol.mp4` was run by redrawing the clip (BODYCHECK=1, 9.5-17.0 s): clean, no faults. But the redraw from today's code is framed tighter than the saved clip (same people and moves, different zoom), so its record does not belong to the saved file. The saved clip is untouched (sha1 65f9121d). Record NOT filed for it; the untracked redraw record was left out of the commit. Open: Sam to choose whether the clip is replaced by the tighter redraw.
- 18 Dec: Sam chose 1: the pistol clip stays as it is (not replaced by the tighter redraw); no body check record for it; the tool-health warning stays.
