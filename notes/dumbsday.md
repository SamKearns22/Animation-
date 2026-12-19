# Notes for dumbsday (one file, numbered; mark each done as it is fixed)

Title: Dumbsday. Satire-style film (guides/satire.md), built from `source/satire_template.py`. Screenplay and title
given by Sam, 18 Dec 2026 (the release day of Avengers: Doomsday; the film is being called cheap, ugly and muddy).
The satire: the Avengers blame Doom for making everything look like shit; Doom insists that's not his plan.

## Where things stand (the ONE handover, 15 lines at most)
- **Rules that bite next:** 93 (advice, Checks line), 89 (critique: advice at the animatic), 59 (picture checks run only in a whole render, no --span)
- **Fix chat 19 Dec (Opus, session_01J1JB7WetPH1qGGEtpjtNyg): animatic 4's faults fixed; animatic 5 NOT rendered here (the model guard refused finish.py on Opus; the auto-mode check refused overriding it): the Sonnet render chat does it.**
- **Thor's cape (Sam's 4th note) FOUND:** the hand check redraws each person on a scratch layer to test the hands; cloth.person's "draw the cape behind first" step paints onto the real picture, so the redraw painted the cape OVER finished Thor. Checks run only in animatic renders, never in stills: that is why stills never showed it. Fixed in the tool (handcheck.install puts the picture back after its probe); verified: checks-on frame now pixel-identical to the plain frame (0.0% differ; before, 9%).
- **Line-up (camera L, focal 1190 cut Gambit out of frame entirely, Reed half out):** L now pos (-0.15, 3.365, 3.885), focal 1200 (closest centred framing with all ten whole; Thor 8% bigger than animatic 3); Gambit 25 cm in and back, Nightcrawler into the gap between Steve and Thor, Shang-Chi out from behind Thor (they were hidden).
- **Poses (dumbsday.ACTION, GUARD, ON_HEAD, action_pose):** heads now at the lens (the head turn was applied as if relative: heads went past the lens; Gambit's 96 deg flag gone, now 63 max); hands held out turn with the face (_aim); crouches open the knees out (WIDE, knee_pole: front-on, a straight-ahead knee bend only shortened the legs); Gambit low with his glowing staff (NEW prop, dumbsday_props.staff), Nightcrawler crouched right down, Cyclops two fingers at the visor, Reed's arm out, Shang-Chi and Yelena guards, Sam Wilson's shield up at his chest facing us, Mystique unbothered. Props drawn at the flat person's own scale (dumbsday_props.Cutout: under the steep camera they were a third too big).
- **Checks run by hand after the fixes:** handcheck 0-6 clean, 17.5-25.4 clean (Cyclops finger, Reed's palms: new moves place "palms chest"), 40.7-44.6 clean of the old lines; coaster 47.6-52.6: riders' arms each their own (dumbsday_coaster.STYLE: no more three in step), Mystique's yoke edge fixed (people_heroes.mystique), last run 3 lines on Nightcrawler's inner hand (fixed after: a close fist; not re-run). CUT: Cyclops holds the visor through the cut (moves); Doom's slap at 40.7 named as meant (CUT_RESTS_OK). Coaster camera note: real, fixed (camera() at the drawing's own time). Named false: Mystique's lap hands "over Shang-Chi" (depth, HANDS_OK). World LOOK: Reed's arm 83 deg (fixed: less wide), Gambit's thigh over Steve (fixed: narrower stance); not re-run after.
- **Render chat, in order:** (1) `python3 source/dumbsday.py final source/data/dumbsday-animatic5-clean.mp4 --small`; (2) `python3 source/finish.py source/data/dumbsday-animatic5-clean.mp4 animations/dumbsday-animatic5.mp4 --film dumbsday --no-signoff`; (3) fix any check line (each verified on a sheet: `python3 source/sheet.py dumbsday T ...`), judge the pop finder (animations/dumbsday-animatic5.mp4.pops.jpg: Doom's wave-off flick 45-46 s is a real fast move); (4) look at Thor's cape on the sheet at 1, 4, 10, 13, 16, 42 s (must be behind him); (5) rule 89: critique.py pack, the critic agent, humancheck.py critiqued; (6) send animatic 5 to Sam.
- **Lost / Added:** Added: Gambit's glowing staff (was Lost). Lost: Nightcrawler's tail flick, Shang-Chi's rings' glow (still not drawn); Mystique rides the coaster hands in lap (unbothered) instead of arms up.
- **Sam's note 19 Dec (mid-chat): Yelena and Shang-Chi looked like they were holding hands** (the fix chat had moved Shang-Chi to 60 cm from her): fixed, Yelena's mark 25 cm out to -1.85 (checked on a sheet at 0.2, 3, 43 s: clear gap). Tool: handcheck's 'hand over someone' now also counts their arms and hands (_part arms=True), but it did NOT flag this pair when run (0-6 s every 12th frame): the tool gap is open, find why (rule 6). Prop looks recorded: Mjolnir, Gambit's staff; the shield's sheet was NOT finished (stopped at the chat's end): the render chat draws it and records its look.
- **Can't yet:** the solid room cannot place the 11 riders inside the moving coaster cars (cars turned after drawing; the hand check's ringed pictures crop the wrong place there too): COULD NOT TEST lines on shot 11, advice only (rule 93); say it on the Checks line.
- **Solid room, coaster (advice only, rule 93):** it could not place the 11 riders (cyclops, doom, gambit, mystique, nightcrawler, reed, samw, shangchi, steve, thor, yelena) in the moving coaster cars (no pose or no places camera); said on Sam's Checks line.
- **Animatic 5 sent (19 Dec, Sonnet):** rendered, checks clean except 11 coaster riders COULD NOT TEST (advice only); Reed's reach-vs-face fault fixed (GUARD wrist, k=1.0); NO title card (Sam: none for twenty films; TITLE=() in dumbsday.py); Thor's cape behind him on the sheet at 1,4,10,13,16,42 s; pops judged (coaster bumps/drops and Doom's flick are real moves); critique r1 recorded (9 remarks, 6 false, 3 left: Sam's shield low, Thor's crackle small, coaster faces crowded). Shield sheet skipped on Sam's Override (19 Dec). Still not drawn: Nightcrawler's tail flick, Shang-Chi's ring glow. Next: Sam's notes on animatic 5.
- **SAM'S NOTES ON ANIMATIC 5 (19 Dec, word for word; script edits are Sam's own, so they change the locked script; everything else stays locked):**
  - Scene 1: this shot is still a bit too distant from the heroes, they look small on a phone. Let's sweep in a little closer. Let's add more dynamic acting to Steve Rogers' lines. At one second, all the characters turn and look inward in perfect synchronicity — robotic and confusing, why? (answer him: why)
  - Scene 2: Doomsday hand on heart when he says 'that wasn't me'.
  - Scene 3: thin lines of Thor's face at the bottom aren't covered by beard. Edit line: "We know you are responsible for our expensive movie looking like microwaved turd". And yes, his lightning effect is too small. Thor's hair is too big in comparison to the provided references. Zoom out a tiny bit.
  - Scene 5: change to 'PlayStation 2 cutscene'.
  - Scene 6: remove 'I had nothing to do with it' and replace with 'I mean, did you see the trailers for 'Moana'? It looked like vomit had been ironed into a brown carpet.'
  - Next: add a Steve Rogers line, wide shot on heroes again, him looking sceptically at the other heroes: "That Mandalorian movie looked like it had been rendered through a warthog corpse."
  - Scene 8: change 'why are we here' to 'Why are any of us here?'
  - Scene 9: change to 'I couldn't tell you! This script is fucking terrible!'
  - Last scene: ensure the front of the tracks can be seen, that there is a rail before the cart. Add some people milling around the park. Turn Doomsday's mask's face into a big happy smile. You can see the sides of the carriage separate from the main body as it goes down. Doom's cloak is clipping through the sides.
  - Add some dynamic effects to heroes that are missing them (Shang-Chi's ring glow, Nightcrawler's tail are the known two), Florence Pugh (Yelena) probably needs a pistol or something. She's also not recognisable as Florence Pugh.
  - Sam also asked: build the Shang-Chi and Nightcrawler bits (why not drawn: no drawing code exists, see the Next round line below). Sam wants animatic delivery faster (a plan to cut the roadblocks was sent in chat 19 Dec; he asked it after the animatic).
- **Sam's Y (19 Dec): send each animatic as soon as it is rendered, finished and its checks pass, with the Checks line; run the critique and pop review AFTER the send and report anything real in the next message.**
- **Next round, to join Sam's notes on animatic 5 (19 Dec; from the critique, the useful remarks only):** (a) Sam Wilson's shield sits low at his hip/belly in his close-up (35 s) and the line-up: raise it to his chest (his own note: shield up); (b) Thor's crackle is a tiny squiggle at phone size (10-16 s): make it read; (c) coaster (50 s): the ten faces crowd into a pile and the car looks to float above the track: spread the riders, ground the car on the rails; (d) BUILD Shang-Chi's ring glow (no drawing code exists: _hero_item in dumbsday.py draws only Thor, Gambit, Steve, Sam) and Nightcrawler's tail (he has no tail drawn at all: a new piece, sheet first); (e) animatic 5 as sent lacks the Yelena 25 cm fix (plan commit 6f2434ece, Sam's hand-holding note): re-render `--redo L`, sheet at 1, 3, 42, 44 s. Not useful, marked false: Doom 'arms hanging' (arms drop by design), mouths, Cyclops visor, line-up stances.
- **Hairline (Sam, 19 Dec: "Make it so the new hairstyles are automatically adopted by the next animatic and onwards"):** done in the tools, nothing to do by hand. Every hero has the grown hairline (people switch `hair_grown`); the picture cache knows the film's drawing switches changed, so the next render draws EVERY frame once, even with `--redo L` (kittest new_drawing_redraws_whole_film): budget a whole render for animatic 6. Sent clips are not redrawn.
- **Branches:** freeze/vetoed (a freeze tag of a finished film, not merged: not this film's).
- **Chat opened 18 Dec:** the Sonnet render chat, session_01J1JB7YHpAv9s4EHd6SUy73.
- **Read:** guides/job-packs.md "Checks and animatic"; this section only.

## Questions sent 18 Dec; Sam's answers 18 Dec: 1 Y, 2 Y (all), 3 "Some closer shots too, mix them up", 4 Y (1), 5 Y (1), 6 Y, 7 Y (1), 8 Y "I can find that" (Sam finds the coaster sound), 9 Y (Vetoed body check and side copy: separate job)
1. "Richard Reed" is Reed Richards (Pedro Pascal, the white jacket at the far right of Sam's still). Y/N
2. The silent heroes in the line-up: 1 all of them as in Sam's still (Gambit, Nightcrawler, Mystique, Beast, Shang-Chi) (my pick); 2 only the six who speak.
3. Cameras: 1 two cameras facing each other, the line-up for every hero line and Doom's for his (my pick); 2 a closer shot of each hero as they speak.
4. While others speak, the silent heroes (crowd variety, rule 94): 1 each keeps a small habit of their own (Gambit's staff glows, Nightcrawler's tail flicks, Thor's lightning crackles) and glances at whoever speaks (my pick); 2 frozen in poster poses; 3 big reactions to each line.
5. Look: 1 battlefield deliberately murky and grey like the real film, the coaster bright sunny theme park (my pick); 2 both in our usual bright style.
6. Coaster: front of the train coming at us, Doom and Steve in the front row, the rest behind, all screaming with joy, hair and capes blown back. Y/N
7. Practise first as grey clips: 1 capes and cloak hanging and swinging, and the coaster's bumps and drops (my pick); 2 capes only; 3 neither.
8. Sounds: a coaster rattle and rush under the last shot, nothing else added. Y/N

Crowd variety offered to Sam: 18 Dec 2026 (question 4).
Sound effects asked: question 8 (coaster rattle and rush; nothing else unnamed).
Bleeped words: shit (x2), turd, wank, fuck (Sam says them; I bleep over each).

## Kit found at the start
(kitfilm begin, 18 Dec: the catalogue's best rows per brief line; the face tool per real person filed under references/faces; a row is KNOWN only once a person checks it)
- no brief checklist in the notes yet: write it, then `python3 source/kitfilm.py lookups dumbsday`
## Plan extras (rules 24-26, 54, 55)

Unmeasured share of the total: about half (Doom, the robots, capes, the coaster and its ride have no past cost).
Length: 126 words at Sam's 3.3 a second is ~38 s, plus pauses ~7 s, plus the coaster ~5 s: about 50 s.

Shot list (Sam, 18 Dec: "Some closer shots too, mix them up"; proposed with the beat sheet, locked on his Y). All front on (rule 38).
| shot | camera | who | lines |
|---|---|---|---|
| 1 | line-up wide, as Sam's still; robots in the smoke behind | all 11 heroes | Steve: "Hey, Doomsday..." |
| 2 | Doom wide, floating ~1 m up, arms out, two robots behind (Sam's still 2) | Doom | "Um. That wasn't me..." |
| 3 | Thor close (chest up) | Thor | "Don't lie to us..." |
| 4 | Cyclops close | Cyclops | "Everything looks flat..." |
| 5 | Reed close | Reed | "Only a villain..." |
| 6 | Doom closer (waist up) | Doom | "I literally don't know..." |
| 7 | Sam Wilson close, shield | Sam Wilson | "Then...then why are you here?..." |
| 8 | Doom wide | Doom | "The script is terrible!..." |
| 9 | line-up wide | Thor, Reed, all | "The script is really bad, guys." / "Literally so bad." |
| 10 | Doom close | Doom | "Fuck this. Let's go on a rollercoaster." |
| 11 | coaster, front of the train coming at us down a drop, sunny park | Doom, Steve front row, the rest behind | screams |

| thing, build or risky move | KNOWN (where) or NEW | why (3D? parts the camera sees) | stage | estimate (% of a week) | measured from | spent |
|---|---|---|---|---|---|---|
| Steve Rogers (Chris Evans): long hair, beard, black T-shirt | NEW person (facepick; long hair piece) | front, side, back | cast | 1.0 | coplifting cast 2.5 / 4 people | |
| Thor (Chris Hemsworth): armour, red cape, short hair, beard | NEW person + NEW armour | front view mostly | cast | 1.3 | coplifting cast | |
| Cyclops (James Marsden): visor, blue and yellow suit | NEW person + NEW visor | | cast | 1.0 | coplifting cast | |
| Reed Richards (Pedro Pascal): moustache, white and blue jacket | NEW person + NEW jacket (rule 104 beside photo) | | cast | 1.0 | coplifting cast | |
| Sam Wilson (Anthony Mackie): Captain America suit | NEW person + NEW suit | | cast | 1.0 | coplifting cast | |
| Doctor Doom: mask, hood, cloak, armour, floating | NEW (no face: a metal mask) | front on only | cast | 1.5 | unmeasured | |
| Silent heroes x5 (Gambit, Nightcrawler, Mystique, Beast, Shang-Chi) | NEW people (Q2) | line-up only, front on | cast | 3.0 | coplifting cast | |
| Mjolnir (Steve) | NEW prop, drawn in dumbsday_props.mjolnir (held3d); real size 0.20 x 0.12 x 0.10 m head, 0.23 m handle; drawn at real size | glowing head | cast | 0.2 | vetoed props (unmeasured) | |
| The shield (Sam Wilson) | NEW prop, drawn in dumbsday_props.shield (held3d); real size 0.76 m across; drawn at real size | | cast | 0.2 | unmeasured | |
| Gambit's staff (Gambit) | NEW prop, drawn in dumbsday_props.staff (along his two fists, the line-up only); real size 1.5 m long, 2.5 cm thick; drawn at real size | charged magenta glow | cast | 0.2 | unmeasured | |
| Thor's lightning (Gambit's staff: its own row) | NEW effect (fxsprites style) | | cast | 0.3 | unmeasured | |
| Sentinels (giant robots), background | KNOWN start: prepper_robot (Chrome Centurion) restyled | silhouettes in smoke, glowing eyes and hands; slight sway | sets | 1.0 | unmeasured | |
| Battlefield (dark plain, smoke, ruined fountain) | NEW set | two cameras facing each other (rule 1 plan) | sets | 1.5 | coplifting sets | |
| Capes and cloak that hang and swing | NEW, no proven way (rule 86, Q7) | Thor, Doom | moves | 1.0 | unmeasured | |
| Theme-park coaster, track, sky | NEW set | front-on train, rushing track | sets | 1.5 | gta_cars (car riding, measured) | |
| Coaster ride: riders seated, jolted, hair blown | NEW move (sitting kit seated; rule 102 numbers) | | moves | 1.5 | unmeasured | |
| Talking acting, 6 speakers + listeners | KNOWN acting set | | moves | 3.0 | vetoed moves | |
| Board (rule 11) | | | board | 1.5 | vetoed board 0.85+4.1 | |
| Animatic 1 | | | animatic1 | 2.5 | vetoed animatic1 2.2 | |
| Notes rounds (2) | | | round | 6.0 | disgraced rounds 7.4 | |
| Final | | | final | 1.5 | vetoed final 1.5 | |
| Plan (chats 1-2) | | | plan | 2.0 | coplifting plan 2.4 | |

Eyelines and holds: line-up looks up and ahead at Doom (camera-left of the lens); Doom looks down at them; each
speaker holds ~0.3 s before speaking. Sound effects: Q8. Bleeped words: shit (2), turd, wank, fuck.

## The world (rule 1)
In source/dumbsday_plan.py (build chat 1): heroes staggered 3.7 m wide, 3.8 m deep round z -1 (the still's order);
Doom 14 m north, floating 1 m up; the fountain 9 m behind the heroes; eight 18 m Sentinels 38-82 m out, two flanking
Doom. Cameras (all west of the Doom-heroes line): L (line-up, 6 m from the front row), D (Doom whole, 3.7 m), Dmid,
Dclose, and chest-up singles for Thor, Cyclops, Reed, Sam Wilson from Doom's side. Coaster: the practice chat's.

Rehearsal clips sent: none yet (Q7).
Shot board sent: not yet.

## The brief as a checklist
| # | from the brief (word for word) | done? |
|---|------|------|
| 1 | Title: Dumbsday | |
| 2 | The Avengers blame Doomsday for making everything look like shit. Doomsday insists that's not his plan. | |
| 3 | See reference of Avengers standing together. Find references of this moment from the trailer, where the Avengers are surrounded by giant enemies on a dark plain. | refs found |
| 4 | Captain America: Hey, Doomsday. We're here to stop you from making everything look like shit for some reason. | |
| 5 | Doomsday floating there with giants in the background. See reference and find more for this trailer moment. | refs found |
| 6 | Doomsday: Um. That wasn't me. I didn't do that. | |
| 7 | Thor: Don't lie to us. We know that you are somehow responsible for our huge expensive movie looking like warmed-up turd. | |
| 8 | Cyclops: Everything looks flat and cheap and muddy. | |
| 9 | Richard Reed: Only a villain would turn millions and millions of dollars into a PlayStation One cutscene. | |
| 10 | Doomsday: I literally don't know what to tell you. Disney makes all of their films look like total wank now, I had nothing to do with it. | |
| 11 | Captain America (Anthony Mackie version): Then…then why are you here? Why are we here? | |
| 12 | Doomsday: The script is terrible! I honestly couldn't tell you! | |
| 13 | Thor: The script is really bad, guys. | |
| 14 | Richard Reed: Literally so bad. | |
| 15 | Doomsday: Fuck this. Let's go on a rollercoaster. | |
| 16 | Cut to: The Avengers and Doomsday screaming in excitement as they zoom down a rollercoaster. | |

## References as checklists (references/dumbsday/)
| reference | what it shows | ours matches? |
|---|------|------|
| 01-sam-heroes-together.jpg, trailer-55/56/57 | 11 heroes in a loose arc on gravel, front on; L-R: Gambit (brown coat, pink staff), Nightcrawler crouched (blue), Mystique (red hair, white dress), Cyclops (visor, blue suit, yellow straps), Beast (blue fur), Steve (black T-shirt, Mjolnir low in right hand, grinning), Thor (armour, red cape, blue lightning in hand), Shang-Chi (red-black, gold wrist rings), Sam Wilson (star suit, round shield), Reed (white jacket, blue panels); Sue Storm at far left in the wider frame; dead fountain and robots in the smoke behind | |
| 02-sam-doom-sentinels.jpg, 03-doom-sentinels-hd.jpg | Doom front on, arms out low, green-grey hood, steel mask, two round brooches and chain, panelled chest plate; two Sentinels either side behind, green eyes; sun burst upper right | |
| trailer-01, -46, -47, -59 | Sentinels: huge grey-purple robots, round heads, glowing palms, faint in smoke | |
| trailer-15, -53 | Reed: moustache, swept dark hair, white jacket with blue shoulders and collar | |
| trailer-02, -35, -42 | Thor, Sam Wilson, Cyclops faces | |

## Exceptions (rule 13)
| check | who | why | looked at full size (sheet, panel) |
|---|---|---|---|

## Notes
| # | shot | time | note | line | should have caught | critique saw it? | status |
|---|------|------|------|------|--------------------|------------------|--------|

Decisions made:
- Two Captain Americas: Steve Rogers (Evans, T-shirt, Mjolnir) says the first line; Sam Wilson (Mackie, shield) says "Then...why are you here?".
- Doom's face is a mask: no likeness tool; built from the trailer stills.

## Kit found at the start
(kitfilm begin, 18 Dec: the catalogue's best rows per brief line; the face tool per real person filed under references/faces; a row is KNOWN only once a person checks it)
- "The Avengers blame Doomsday for making everything look like shit. Doom": plan: Any plan's rooms (shared): floors, walls with real openings, the next  [`source/sets.py` (the camera and shapes every set ]; blame: nothing fits: build new, and say so; making everything: nothing fits: build new, and say so; shit: nothing fits: build new, and say so
- "See reference of Avengers standing together. Find references of this m": dark plain: Facial hair from a photo (beardkit, 7 Nov): reads one straight-on phot [`source/beardkit.py` (`analyse`, `load`, `draw(p, ]; where: Where 3D sets put people (checks from the start, Sam 17 Dec) [`source/placed.py`: while the clipping check or th]; reference: nothing fits: build new, and say so; standing together: nothing fits: build new, and say so
- "Captain America: Hey, Doomsday. We're here to stop you from making eve": stop: nothing fits: build new, and say so; making everything: nothing fits: build new, and say so; shit: nothing fits: build new, and say so; reason: nothing fits: build new, and say so
- "Doomsday floating there with giants in the background. See reference a": background: A worker busy in the background, seen from behind (Coplifting, 7 Dec;  [`source/coplifting_work.py` (ROUND, timeline, at, ]; floating: nothing fits: build new, and say so; giants: nothing fits: build new, and say so; reference: nothing fits: build new, and say so
- "Doomsday: Um. That wasn't me. I didn't do that.": wasn't: nothing fits: build new, and say so; didn't: nothing fits: build new, and say so
- "Thor: Don't lie to us. We know that you are somehow responsible for ou": lie: Cut-off body pieces that fall, settle and lie as a 3D pile [`source/lying.py`]; know: nothing fits: build new, and say so; somehow responsible: nothing fits: build new, and say so; huge expensive movie: nothing fits: build new, and say so
- "Cyclops: Everything looks flat and cheap and muddy.": flat: White House north front, flat painting for one locked camera (Islamoco [`source/islamocommunism_set.py` (`paint(t)`; `SHIF]; everything: nothing fits: build new, and say so; cheap: nothing fits: build new, and say so; muddy: nothing fits: build new, and say so
- "Richard Reed: Only a villain would turn millions and millions of dolla": villain would turn millions: A camera that only turns (a push-in) never changes how people are draw [`source/sets.py` (`Cam.yaw_of`)]; millions: nothing fits: build new, and say so; dollars: nothing fits: build new, and say so; cutscene: nothing fits: build new, and say so
- "Doomsday: I literally don't know what to tell you. Disney makes all of": nothing: Nothing flips from in front to behind in one frame within a shot (rule [`source/clipcheck.py` (`flip_faults`; the film's `]; literally don't know: nothing fits: build new, and say so; tell: nothing fits: build new, and say so; makes: nothing fits: build new, and say so
- "Captain America (Anthony Mackie version): Then…then why are you here? ": why: nothing fits: build new, and say so
- "Doomsday: The script is terrible! I honestly couldn't tell you!": script: nothing fits: build new, and say so; terrible: nothing fits: build new, and say so; honestly couldn't tell: nothing fits: build new, and say so
- "Thor: The script is really bad, guys.": script: nothing fits: build new, and say so; really bad: nothing fits: build new, and say so; guys: nothing fits: build new, and say so
- "Richard Reed: Literally so bad.": bad: nothing fits: build new, and say so
- "Doomsday: Fuck this. Let's go on a rollercoaster.": rollercoaster: nothing fits: build new, and say so
- "Cut to: The Avengers and Doomsday screaming in excitement as they zoom": screaming: nothing fits: build new, and say so; excitement: nothing fits: build new, and say so; zoom: nothing fits: build new, and say so; rollercoaster: nothing fits: build new, and say so

## Methods for this film (read before planning)
(methods.py at the film's start: the proven way for each kind of thing this film has; plan every person, place and move with these; a NO PROVEN WAY line is practised first or said to Sam plainly)
- One person touching another, or a hand on a thing (brief: "hug"): the touching tool on the other person's own drawing (or the thing's), never pasted by a film's own code; a touch it can't do yet is said to Sam plainly. Tool: touching.py (Placed, spot, reach, check); figure.HAND grip. Not: a hand floating on Barlow's chest (Huang-derful 27). Proof: rule 98; kittests touching_lands_on_things, touching_lands_or_refuses.
- Staging Sam gave a reference for (brief: "reference"): stage from Sam's reference first, then fit the shot (Fix the drawing, never the shot). Tool: the plan's staging notes. Not: two-shot staging that ignored his reference (DWP'd).

## The acting list (rule 74; written from the agreed beat sheet, 18 Dec; feelings and gestures from the passed set, NEW where not)
Cameras: L = the line-up (wide, all 11 heroes, robots behind); D = Doom (wide: floating, robots behind; or closer);
singles (close, chest up) for Thor, Cyclops, Reed, Sam Wilson. In the wide line-up the faces are small: "clear" faces
only (acting-set rule), the body carries it. Doom's face is a mask: no face acting; his body carries everything
(exception row to add: acting.face_faults, Doom). Heroes look at Doom (above the lens, camera left in L); Doom looks
down at the heroes. Silent heroes in L (Sam's Q4 Y): each keeps one small habit and glances at whoever speaks:
Gambit's staff glows and pulses; Nightcrawler's tail flicks; Mystique shifts her weight; Beast flexes his fingers;
Shang-Chi's wrist rings glow; Thor's lightning crackles in his hand; Sam Wilson's shield arm settles; Reed folds and
unfolds his arms; Cyclops still; Steve grips the hammer.

| line | who | shot and why | face | body | lands on |
|---|---|---|---|---|---|
| 1 "Hey, Doomsday. We're here to stop you..." | Steve | L (shot 1): the poster line-up is the setup | proud (clear), grin as in the still, eyes on Doom | point (with the hammer, toward Doom), then shrug slight | "stop you" (point); "for some reason" (shrug) |
| 1 (listening) | the other 10 | L (shot 1) | proud (clear) | poster poses, habits; heads turn to Steve on "Hey" then back to Doom | "Hey" (glance) |
| 2 "Um. That wasn't me. I didn't do that." | Doom | D wide (shot 2): the grand pose deflating is the joke | mask (none) | starts arms out as the still; NEW gesture: arms drop from the pose; then palms up; floats, slow bob | "Um" (arms drop); "didn't do that" (palms up) |
| 3 "Don't lie to us. We know..." | Thor | single (shot 3): his serious face is the joke | furious slight → irritated, eyes on Doom | point (jabbing finger); lightning flare in the other hand (effect) | "lie" (point); "turd" (flare) |
| 4 "Everything looks flat and cheap and muddy." | Cyclops | single (shot 4): the muddy background behind him | irritated slight (mouth sour), visor hides eyes: brows and mouth carry it | NEW gesture: touches his visor; head shake (small) | "everything" (visor); "muddy" (shake) |
| 5 "Only a villain would turn millions..." | Reed | single (shot 5) | smug slight, eyes on Doom | palms up (one hand opening wider), then point | "millions and millions" (open); "cutscene" (point) |
| 6 "I literally don't know what to tell you..." | Doom | D closer (shot 6): the mask saying something reasonable | mask (none) | palms up (both, elbows low); hand to chest | "don't know" (palms); "nothing to do with it" (chest) |
| 7 "Then... then why are you here? Why are we here?" | Sam Wilson | single (shot 7): it dawns on him | hopeful slight → sad slight, eyes on Doom then to his left and right | NEW gesture: the shield arm lowers a little; head turns left then right | "why are you here" (shield); "why are we here" (look round) |
| 8 "The script is terrible! I honestly couldn't tell you!" | Doom | D wide (shot 8) | mask (none) | shrug big (both arms up, palms open); NEW gesture: arms drop and slap his sides | "terrible" (arms up); "tell you" (slap) |
| 8 (behind) | two Sentinels | D wide (shot 8) | none | NEW: shoulders sag, heads tip down | "terrible" |
| 9 "The script is really bad, guys." | Thor | L (shot 9): the whole team melting | defeated (clear) | slump (slight); lightning dies down | "really bad" |
| 9 (listening) | the other 10 | L (shot 9) | defeated / sheepish (clear) | nod (slow), poster poses loosening | "bad" |
| 10 "Literally so bad." | Reed | L (shot 9) | sheepish (clear) | nod | "so bad" |
| 11 "Fuck this. Let's go on a rollercoaster." | Doom | D close (shot 10) | mask (none) | NEW gesture: a wave-off hand; then palms up big (arms open, inviting) | "Fuck this" (wave); "rollercoaster" (arms open) |
| 12 (screams) | Doom, Steve front row; the rest behind | coaster (shot 11): the bright cut is the joke | all: proud big / startled big mouths open, screaming with joy (Doom: mask) | arms up (Doom, Steve, others varied); jolted by bumps; hair and capes blown back (practice chat) | the drop |

Acting notes sent to Sam: 18 Dec 2026
NEW gestures (not in the passed set; built by numbers, rule 102, and shown in clips first): arms drop from a pose,
touching a visor, shield arm lowering, slapping the sides, a wave-off hand, Sentinels sagging.

Side chats (18 Dec): practice (a) capes done (source/cloth.py; notes/learn/capes/; clip sent, Sam's pass or fail asked in that chat); practice (b) the coaster ride moved to session_01GznaAVMaNBzj15oVVq9buL. Kit faults the practice chat found: FIXED in the tool job (18 Dec, Sam's Y): the walk's hips smooth, the knee smooth, the feet roll heel to toe (notes/learn/front-walk/README.md; kit tests kittests_walk.py). Runs still jump at each leap (offered to Sam). Branch claude/vetoed-lessons-repair-2 merged into the main line by the tool job. Branches not on the main line, named: claude/dumbsday-likeness (the likeness chat's work in progress; it merges its own); claude/vetoed-lessons-repair-2 (not this film's).

## Likeness chat (stopped 18 Dec by Sam, out of usage)
- Heads are NOT done. Carry on from `notes/dumbsday-likeness-handover.md` (Sam: build the characters from in-character references, not the actors).
- Likeness chat 2 (18 Dec): head sheet v2 sent (animations/dumbsday-heads-v2.jpg), nine heroes dressed as their characters from the film's posters; Beast's fur head NEW (not drawn). Sam passed A for Sam Wilson and Cyclops only (filed); the other seven failed. Sam: find a broader range of in-character references first (stills, promo, trailers), not blunt force. Next chat: notes/dumbsday-likeness-handover.md, 'Next chat, in order'. Branches not on the main line at the start: none of this film's (the scan's list is Vetoed and process jobs).
Open question to Sam (18 Dec): fix moves.front_walk's hip dip and knee flip as a separate job, then recheck Vetoed's walk-in? (my pick Y). Sam stopped all Dumbsday chats 18 Dec (out of usage): no new chats opened from here; next starts from notes/dumbsday-likeness-handover.md.

Sam's answers 18 Dec (likeness chat 2): Q2 "I'm not convinced that you need an entire practice chat in order to get Nightcrawler Mystique correct" (done inside likeness chat 3); Q3 Y (walk fix as a separate job); "If there's any other work that can be done while we're waiting for the pictures ... go ahead". Chats opened 18 Dec: likeness chat 3 (session_01J1JB7WWgktnGPByrPa3orv), coaster practice chat 3 (session_01J1JB7XWyQepNiQwjUub1gR), walk fix job (session_01J1JB7ZcNeMGdR4b5M5pprA). The shot board waits for the heads.

| not kit | dumbsday_hairfit.py | the heads chat's own film file (Dumbsday hair fitting); named here by coaster chat 3, the heads chat owns it |
