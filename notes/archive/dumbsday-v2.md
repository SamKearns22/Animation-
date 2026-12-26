# Notes for dumbsday-v2 (one file, numbered; mark each done as it is fixed)

Title: Dumbsday V2. Sam, 22 Dec 2026: "Y to all, consider this a different branch of the film, Dumbsday V2, so that the
original is protected." Same script, takes, shots and framings as the original (locked); only the seven points below.

**Posted 26 Dec 2026** (Sam: "post"): animations/dumbsday-v2-final3.mp4, saved in films.json as dumbsday-v2 (save 0108e8d70, bookmark film/dumbsday-v2). Nothing open.

## Where things stand (the ONE handover, 15 lines at most)
- **Needs Sam:** his notes on the final with the new beards (**animations/dumbsday-v2-final3.mp4**, sent 25 Dec, his "Y" to it that morning; now the one to post), or "posted".
- **Next:** once posted: films.json and its saved copy. Any change is redrawn from the branch **claude/dumbsday-v2-beards** (made from claude/dumbsday-v2-final; clean render there: animations/dumbsday-v2-flat-clean3.mp4), never the main line: there everyone's talking mouths and tipped heads are drawn differently (looked at, 25 Dec).
- **How final3 was looked at:** beside final2 at full quality at twelve moments: only the three men's beards differ (small patches elsewhere are video compression); same length, loudness, captions, Hook Text. The clipping check was stopped, not run to its end (bodies unchanged). finish.py stops at popcheck.stamp on that branch AFTER the video is saved: harmless. Drawing took 06:54 to 08:16 UTC.
- **Done (25 Dec):** only the beards were carried over: blocks_beard.py, its four calls in blocks_face.Draw.run, mackie's trace, and the main line's faster heads (same dots). Like for like at full size at 1.5, 55, 65 and 75 s nothing but the three men's beards (and lips inside them) differs from the last film. All three are only ever seen from the front. Mended in the tool, on both lines: past 14 degrees of turn the new beard flicked back to the old one (about 27 times in this film); the far sideburn folded over the cheek.
- **Rules that bite next:** 105 (each fix its own detector, proved on the original's video), 96 (everyone on screen acts), 41 (hands)
- **Done (chat 1, 22 Dec):** the original is protected (bookmark freeze/dumbsday at d5d5a4630); V2 has its own files: never
  edit source/dumbsday*.py (other than dumbsday_v2*) or story/dumbsday-*.txt (other than dumbsday-v2-*).
- **Done (chat 2, 22-23 Dec):** points 1-7 are in the shared tools, each with a kit test (kittests_dumbsday_v2.py) and a detector
  proved on the original's video (fixcheck notes: source/data/fixcheck/dumbsday-v2.json). All ten faces checked against
  their references (Sam, 22 Dec): beards, short cuts to the ear, Gambit's band, Reed's grey temples, Yelena's smudge.
- **Done (chat 3, 23 Dec):** animatic 1 sent (animations/dumbsday-v2-animatic1.mp4). All 7 fixcheck notes read FAIL at half
  size; by eye cheeks, shadows, glow look right, Thor/Steve eyes open but narrow. finish.py needs --film dumbsday_v2
  (underscore). Open: Thor's lightning crosses Nightcrawler's head in the wide shot (as in the original; needs a tool).
- **Looked at by chat 2 (23 Dec):** the 7 FAILs were measured on a 540-wide draft. Eyes: open in the draft at 3, 49, 63.1 and 65 s (Thor,
  Steve, Yelena); its blur takes the whites below the check's 1.6 dots; the full-size probes passed. thor-shadow: 0 faults left, failed only
  on one-light's. NOT settled: the beard notes (Thor 13 of 309 frames, Steve 28 of 211) and one-light (23 of 211, from 4.33 s):
  before the final, probe those times at full size (fixcheck.probe) and look. Draft 70.5 s = pauses closed, as on the original.
- **Sam answered (23 Dec, "1-3 y"): gentler Thor, gentler Steve, Nightcrawler and Sam Wilson out of Thor's close-up.** Q4
  (go to the final) not answered: no final before Sam's clear Y.
- **Next (chat 4): make those three, render animatic 2, send it.** story/dumbsday-v2-people.txt only: Thor `head: house
  hemsworth_gentle`, face_k 1.0, jaw_k 1.0; Steve `head: house evans_gentle`. STEPS_OUT in dumbsday_v2.py for Thor's shot.
  Settle the NOT settled checks above at full size. Render with --redo on the changed shots if the frame cache is there.
- **Done (chat 4, 23 Dec):** animatic 2 sent (animations/dumbsday-v2-animatic2.mp4). Waiting on Sam: Y/N for the final.
  Fix check still reads FAIL on all 7 (beards look right by eye at full size; Thor's lightning still crosses Nightcrawler).
- **Handover check, answered 23 Dec:** beat sheet copied (notes/dumbsday-v2-beats.md); "the solid room could not place" the heroes and
  Doom: they stand by dumbsday_v2_plan.py's own cameras, which that check cannot read; frames were looked at by eye instead. Kit
  tests: 0 new reds (the older reds are all in notes/kittest-marks.tsv from before this job).
- **Coming (Sam, 23 Dec):** once the human body kit is finished (notes/body-kit.md) Sam will paste a prompt here that redraws this film's people (faces, bodies, animation). **HOLD (Sam's Y, 23 Dec): the next animatic waits for the kit.** No new render, no more face or body work and no final here until his prompt comes; anything already rendering may finish and be filed, not worked on further. Settling checks on the old drawings is wasted: they are being redrawn.
- **Read:** guides/job-packs.md "A tool job"; "The seven points" below; notes/archive/dumbsday-lessons.md "Chat 5" (the measures).
- **For Claude:** trial code that worked: notes/learn/dumbsday-lessons/run3/proto.py (eyes, shadows, glow), nods.py (head
  range), bg.py (who is frozen). Sam's picture: animations/dumbsday-ideas-before-after.jpg.

## The seven points (Sam's Y to all, 22 Dec)
| # | point | build it in | proof it works | status |
|---|---|---|---|---|
| 1 | eyes never too shut to read on a phone, blinks excepted | the face kit: faces.eyes and turnhead's eyes (front and turned alike), by on-screen size; not a film key | Thor, Steve, Yelena at 62.8-68.3 s: iris or white seen in every drawing that is not a blink; fails on the original's video | done: faces.readable; detector eye_open |
| 2 | everyone the camera sees breathes, blinks and glances | acting and listening, from who is DRAWN in the shot (no film list); a film's own keys still win; never in step (unison) | Cyclops and Shang-Chi behind Thor, Shang-Chi behind Reed, Thor and Shang-Chi behind Sam Wilson: bg.py no longer finds them still; small enough not to pull the eye from the speaker | done: source/alive.py, hooked in views.person; still drawings behind the speakers 100% before, 0-7% now |
| 3 | a shadow under every standing, crouching or kneeling person | the shared person drawing, on the ground they stand on (kit.contact_shadow is the start); not under Doom, who floats and has his own | every hero, L and the close-ups; Nightcrawler's tail stays whole (nc_tail masks by what changed since `before`: take it after the shadow) | done: views_d.ground_shadow; detector grounded |
| 4 | one shared glow that lights what is near it | a new kit piece; the flat ellipse at the end of lightning() goes | Thor's lightning, Shang-Chi's rings, Gambit's staff, the hammer if it glows; no hard-edged disc | done: kit.glow; detector soft_light |
| 5 | Nightcrawler out of Cyclops's close-up (Sam's Y) | V2's own code, that shot only; the tool: after a framing change, name who has newly come into the shot | 20.4-24.3 s: nobody at the bottom edge; the tool names Nightcrawler on the original's zoom | done: STEPS_OUT in dumbsday_v2.py; tool source/inshot.py (pre-flight runs it) |
| 6 | heads tested moving before Sam picks | the head sheet: nod x turn x talk x blink, with fixcheck's detectors | fix what it found: Yelena's grey smudge in the hair and lashes gone when turned; run Thor and Steve (not yet run) | done: source/headtest.py; all ten pass |
| 7 | heroes not caricatured | facepick: hero or satire asked at the start (GAIN 1.6 is satire; 0.7 was Reed's) | the job-pack line and the tool agree | done: facepick needs --hero or --satire |
| Q4 | Sam's Y: gentler Thor and Steve beside today's | facepick at 0.7 for hemsworth and evans; today's heads kept (references/faces/*/pick untouched until he picks) | one sheet, today's against gentler, front, turned and nodding; his pick goes only into story/dumbsday-v2-people.txt | |

Shared picks: people files share references/faces/NAME/pick, so a new Thor or Steve needs its own name (not hemsworth/evans).
Changes to shared tools reach every new film; finished films draw from their bookmarks.

## The world (rule 1)
In source/dumbsday_v2_plan.py (build chat 1): heroes staggered 3.7 m wide, 3.8 m deep round z -1 (the still's order);
Doom 14 m north, floating 1 m up; the fountain 9 m behind the heroes; eight 18 m Sentinels 38-82 m out, two flanking
Doom. Cameras (all west of the Doom-heroes line): L (line-up, 6 m from the front row), D (Doom whole, 3.7 m), Dmid,
Dclose, and chest-up singles for Thor, Cyclops, Reed, Sam Wilson from Doom's side. Coaster: the practice chat's.

Rehearsal clips sent: none yet (Q7).
Shot board sent: not yet.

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

## Exceptions (rule 13)
| check | who | why | looked at full size (sheet, panel) |
|---|---|---|---|
| CUT_RESTS_OK | Doom | shot 9: his arms drop from the big shrug and slap his thighs on "tell" (the gesture's own end, a hit), held through the cut; as in the approved original | the original's final, 57.8-62.8 s |
| HANDS_OK | mystique | the coaster: her hands in her lap, in front of Shang-Chi seated behind her; as in the approved original | the original's final, 72.4-77.4 s |

## Notes
| # | shot | time | note | line | should have caught | critique saw it? | status |
|---|------|------|------|------|--------------------|------------------|--------|

Decisions made:
- Two Captain Americas: Steve Rogers (Evans, T-shirt, Mjolnir) says the first line; Sam Wilson (Mackie, shield) says "Then...why are you here?".
- Doom's face is a mask: no likeness tool; built from the trailer stills.

## Sam's ask, word for word (22 Dec), and the answer
"Check each of your answers before sending so that you deliver them with 100% confidence." "Consider where we needed the
most notes, such as facial design, effects, animation, acting and scene setting." Answered in chat 1: each point measured
on the film (notes/archive/dumbsday-lessons.md "Chat 5"). Then: "Y to all, consider this a different branch of the film, Dumbsday
V2, so that the original is protected."

| not kit | dumbsday-v2-people.txt | V2's own copy of the original's people file (already in the kit list as Dumbsday's heroes) |

## This film's own files, not shared kit
| | file | why |
|---|---|---|
| not kit | dumbsday_places.py | the square and funfair tidied for this film only |
| not kit | dumbsday_v2_coaster.py | this film's rollercoaster shot |
| not kit | dumbsday_v2_costume_sheet.py | this film's costume sheet |
| not kit | dumbsday_v2_doom.py | this film's Doom |
| not kit | dumbsday_v2_moves.py | this film's moves |
| not kit | dumbsday_v2_plan.py | this film's cameras and marks |
| not kit | dumbsday_v2_props.py | this film's props |
| not kit | dumbsday_v2_sentinel.py | this film's robots |
| not kit | dumbsday_v2_set.py | this film's battlefield |
