# The movement monitor (design; Sam's ask, 7 Dec, Coplifting robber chat)

Sam, word for word: "I want a tool that allows you to understand the movements of people and objects so that you
can 'see' the problems in your movement shots before I have to tell you about them. The glow tool seemed to fix the
arm problem and the other colour tool helped with the complicated Jason shot. Design a permanent tool that can use
the outline of ambitious and complicated shots (such as the robber shot we are working on) and render them into
something you can 'see', understand and monitor. It can be based on either prior seeing experiment, or something
new, it just needs to work from this film and all films onwards so you aren't building complex and expensive
animation in the dark."

## What went before (why this shape)
- Glow view: `touching.glow` (note 61, Huang-derful). Hidden part of one toucher tinted; only on the touch sheet.
- Colour view: `seeing.whereis_image` (seeing test, 26-27 Nov). One flat colour per recorded layer; helped settle
  GTA's Jason-in-the-door (c06 real, c10 false alarm).
- Seeing test lesson (notes/seeing-test/scores.md): judges looking at pictures alone, any view, caught 1-2 of 14 past
  notes. Pictures need the engine's own facts beside them. Gaps: things drawn outside the layer recorder (wolves,
  GTA's 3D Jason) were invisible to the colour view.
- Robber grab (Coplifting note, 7 Dec): `coplifting_grab` SEEN counted changed dots, yet Sam saw products not leave.
  A check that measures something other than what the eye sees is the failure this tool must not repeat.

## Any conceivable situation (Sam, 7 Dec, word for word: "This tool must be applicable to any conceivable situation")
- Nothing in it is about grabs or shops. It knows only general kinds: **things** (people, animals, vehicles, props,
  liquids, smoke and sparks, scenery, text, the camera itself) and **facts** about them (where, which way, who holds
  or carries what, what rests on what, who is in front, what is hidden inside what, how fast, what appears or
  vanishes).
- **General physical checks, on every shot of every film, no setup:** nothing passes through anything solid unless
  listed; anything held has a holder and moves with it; anything not held rests on something or falls; nothing pops
  in or out; no limb or body reaches a speed or lean past its kind's limit (person, animal, vehicle each have their
  own); a camera move keeps its feel; whatever the plan says changes (taken, opened, broken, filled) visibly changes
  at phone size.
- **The film's own plan** adds its beats in the same words: "X takes Y", "X opens Y", "X sits on Y", "X hits Y",
  "X looks at Y", "Y falls", "Y fills" and so on. A beat in words the tool cannot check yet is named to Sam at once.
- **Every drawn dot is owned:** a film fails at its start if anything on screen was drawn outside the record (the
  seeing test's blind spot: wolves, GTA's 3D Jason). New kinds of drawing (3D, own-drawn creatures, effects) get
  wrapped, so the record never has holes.
- **When a situation is new** (a kind of thing or beat the tool has never handled), the film's start says so in
  plain words, like the "no proven way yet" list, and it is practised first. It never quietly passes something it
  cannot see.

## The tool (one module, every film through film_engine)
1. **Truth record**, every frame, written by the engine as it draws (not guessed from pictures): per person head,
   hands, hips, lean angle, which drawing (front/three/side/back); per prop its spot, holder (shelf/hand/bag/none),
   drawn or not; who is in front of whom. Anything drawn outside the recorder is wrapped (`cover.thing`), and a kit
   test fails a film whose drawn pixels are not all owned by a recorded thing.
2. **Three pictures from one run** (cheap blocking render, then the real render):
   a. Colour map: each person and prop its own flat colour (generalised whereis).
   b. Glow: every hidden part of every person and prop, not just touches (generalised touching.glow).
   c. Movement strip per beat: ghosted in-betweens plus the paths of head, hands and each prop, the prop's path
      coloured by holder (on shelf / in hand / in bag).
3. **Beat checks from the acting list**: each line ("takes the salad box") becomes facts the record must show: hand
   meets box, box's holder changes to hand within 0.2 s, rides in hand, ends in bag, and the shelf at PHONE SIZE
   visibly loses it (judged on the finished frame against the frame before, at the box's own spot). Also: lean and
   head-forward limits from the pose gallery, speed and hold limits, pops, drawing swaps. Each fault prints the
   time and the three pictures cropped there.
4. **When**: automatically on blocking and on every clip or animatic of a shot marked complicated (two or more
   moving people, held or moved props, contact). Claude opens the pictures at phone size and full size where things
   meet, and tells Sam only real faults.

## Proof before it is switched on
Across different kinds, not one film: Replay saved notes from the code as Sam saw it: robber products not leaving and head lean (Coplifting), Huang's arms
through shoulders (note 61), Jason's legs through the door (GTA c06), Open Wounds' seated sway (23.1). Pass: all
caught, at most one false alarm across the passed moves (seeing test c03, c05, c07, c10, c15). Kit test per case.

## Honest limits
- Claude sees still pictures, not moving video. Feel faults (robotic, too quick) are caught by numbers only
  (speed, holds), the weakest part; Sam's eye stays the judge there.
- Cost unmeasured. Guess: build about 3-4% of a week (one Opus chat; the seeing test took about 5%); each run a
  small blocking render plus Claude's look.

## Order
1. Build on the robber shot first (live, notes known). 2. Replay the proof cases. 3. Switch on for all films via
`kitfilm.py begin` and film_engine. Needs Sam's Y, and his Y that it runs by itself (an exception to "checks are
advised, not automatic", 26 Nov).

## Built (7 Dec, chat modest-faraday; Sam's Y and Y)
- `source/monitor.py` (record, colour/glow/paths pictures, general checks, beats), `source/coplifting_monitor.py`
  (the robber's takes from his plan), `film_engine.render` calls `monitor.auto` after every clip and animatic;
  kittest `monitor_sees_movement_faults` (made-up shot: catches a hidden take, a lean, wrong order, a blind beat;
  passes a good take): PASS. About 2 minutes per 4 s of Coplifting; 3D street films about 6x slower.
- Proof on what Sam saw: Coplifting grab clip (commit d98ff43db): caught BOTH his notes (head 23 degrees at eye-level
  shelves; 3 of 5 takes not seen at phone size), nothing false. Today's code: lean fixed, 3 of 5 takes still unseen
  (handed to the robber chat). GTA c06 (Jason's legs outside the door, Sam's note 8): NOT caught; the monitor says
  why ("blind": 14% of the picture and Jason come from GTA's own 3D drawing list, no true distances). GTA c10 (passed):
  4 false alarms left, all the old record losing the cop and a hydrant for a frame while the camera swerves.
  Huang note 61: cannot replay (the version Sam saw was never saved on its own).
- Lessons built in: a plan's own numbers never excuse a fault (lean judged by where the hands work); a check judges
  what the eye sees (pops must show in the picture; covered is not vanished); a moving camera moves whole people
  (heads and hands judged against their own body); things with size allow their own depth (a cop in his car).
- Next (to make "any situation" true): record GTA-style 3D people and vehicles through the recorder
  (cover.person/thing around their drawing) so a person in a car is seen; first new film with a 3D vehicle does it.

## Narrowed (Sam, 8 Dec)
"I should manually ask for the tool to be used except in the case where you are building a new or ambitious movement
for the first time ... Ensure this applies to all future films." Built: monitor.auto watches by itself only beats
marked new=True not yet passed (notes/monitor/FILM-passed.tsv); MONITOR=1 or `monitor.py FILM T0 T1` on his ask;
kitfilm.begin writes every new film's source/FILM_monitor.py; job-packs Plan marks the moves; kittest
monitor_runs_by_itself_only_on_new_moves PASS. Picture sent: animations/movement-monitor-what-it-sees.jpg.
