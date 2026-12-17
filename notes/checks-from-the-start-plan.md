# Plan: the checks fill themselves in from the screenplay and the plan (planning chat, 17 Dec)
Answers notes/checks-from-the-start-job.md. Planning only: no film drawing changed, no new rule. Rule 93 stands.

## 1. Inventory: what each check needs, who fills it today, why Vetoed's was empty
Read from the code (getattr/hasattr on the film), not from memory.

| check family | needs from the film | who fills it today | Vetoed |
|---|---|---|---|
| collisions and pop-ins (audit.py) | scene(t) | the film, by hand | none: Vetoed has people_at, not scene -> did not run |
| clipping, drawn order (cover.py) | a places view, or cover.person / cover.thing wrappers with depth | places kit automatically; any other set: the film by hand | ran, but people's depth guessed from drawn size at the places lens (1500) while the desk camera is 2750: Trump read 3.8 m, really 6.4 m -> 9 false faults; true depth added by hand only in axe chat 5 |
| clipcheck (solids, teleports, order flips) | solids(t) / layers(t) / IN_SHOT / draw_order, CONTACTS, ALLOWED, MOMENTUM, PUSHES | the film by hand | draw_order only |
| solid room (world.py) | a places-kit camera (cover.view) and views.person | places kit only | COULD NOT TEST: midterminal_set draws with sets.Cam, which world does not tap. Missed: Trump's belly 12 cm inside the desk |
| object permanence (permanence.py) | people_at(t), LEAVES by draw-function name | the film by hand | written after the bottle vanished; LEAVES is a hand list of function names |
| Hook Text / readable (hookcheck, cover.read_boxes, finish) | KEEP_CLEAR [(name, box_at)] | the film by hand | none -> nothing checked what the Hook Text covers |
| real sizes (sizes.py) | PROP_SIZES | kitinputs from places pieces; else the film | hand list; props drawn bigger on purpose had to be excused |
| plan, cameras, marks (plan.py, kitinputs) | PLAN, SHOT_MARKS, cam_for | kitinputs from places views; else the film | SHOT_MARKS, cam_for by hand; PLAN absent |
| setcheck, levelcheck, lightcheck | SET_BOXES/movers, LEVEL_PIECES, PLACE_VIEWS | the film by hand | absent |
| closed mouths on turned faces (seenchecks) | SHOTS as (view, t0, t1), frame_at | the film | COULD NOT TEST |
| effects (viewchecks, rule 57) | EFFECTS, draw_order | the film by hand | EFFECTS given |
| sounds, marks (kitchecks) | SOUND_SOURCES, sound_events, all_marks | the film by hand | absent |

Pattern: one family is already automatic (kitinputs + cover + world), but ONLY for films drawn with the places
kit. Every 3D set made the other way (sets.Cam + draw_parts: midterminal_set and about 150 source files) is
invisible to it, so the film must hand each check its inputs, and nothing asks for them until pre-flight, long after
the poses are built. The film KNOWS every true position (MARKS in metres, CAMS, put(x, z)); the checks re-guess it
from the picture.

## 2. The mechanism: one stage record, written by the shared drawing tools as they draw
- **The stage record**: per frame, everything placed, in world metres plus the camera: people (who, floor point,
  facing, joints, seated/standing), set pieces (name, 3D parts = solids, flat or not), props (name, in whose hand or
  where, true size and the deliberate scale k), effects (kind, place), the camera (which shot's camera, its numbers),
  faces' screen boxes. Written by taps inside the shared tools, so no film writes it:
  sets.Cam / sets.draw_parts (pieces and camera), midterminal_set.put / put_seated and views.person (people at their
  TRUE depth from the camera that drew them), the held-prop drawers (vetoed_props-style f / k), fxsprites (effects),
  places.Piece.poly3 and cover.view (already tapped). Recording never changes a pixel.
- **The story record**: read once from the beat sheet and plan at the screenplay stage: who is in each shot, every
  thing named (bill, pistol, axe, bottle, matchbox), what each beat does to it (arrives, thrown, burnt), effects,
  voices, the Hook Text's place.
- **Every check reads these two.** A film's own list (KEEP_CLEAR, LEAVES, PROP_SIZES, solids...) still wins where
  given, but none is needed. The "only if the film defines X" branches in pre-flight go: a check with no input says
  NOT READY and why (rule 93: advises, never locks, never silent).
- **Defaults instead of lists**: a thing on screen stays until the film ends unless it leaves by the frame edge
  (measured), burns (an effect covers it), or a beat's words say it goes. Keep-clear = every face, every held thing
  and the beat's action thing, per frame. Sizes = true size x the named scale k. Solids = the set's 3D parts and
  each person's body.
- **Proof at each stage**: `ready` (one command, run by the handover at each stage switch) prints each check:
  READY / NOT READY (why). Screenplay: story record complete. Plan of the world: every shot has a camera, every set
  piece solids, everyone a mark. Board/blocking: the board render writes the record; every check RAN on the board's
  frames. First animatic: the full record from the one drawing pass (rule 59); every check RAN.

## 3. Vetoed under it (no extra film work)
- Bottle: recorded as a named prop from the pour; no beat says it goes, it leaves no edge, no fire covers it ->
  "kerosene bottle gone at 32.08 s" at the animatic (the board if posed there).
- Solid room: sets.Cam + put give world a camera and each pose -> both placed; THROUGH would name Trump's belly in
  the desk at blocking, before any move was built.
- Clipping: true depths from put (6.4 m) and the desk's own 3D parts -> the 9 false lines never print, real ones do.
- Keep-clear: faces, the bill, pistol, axe, bottle and fire boxes from the record -> the Hook Text checked.
- Wide-room frames at 17.08 s (parallel render): the record names the camera and set piece positions per frame;
  a frame whose camera is not its shot's, or a piece that moves with no beat, is a fault (caught in the animatic).

## 4. Steps (each small, each proven pixel-identical on Vetoed, MidTerminal and one places-kit film before and after)
| step | what | cost (% of a week) |
|---|---|---|
| A | the record's shape and the taps in sets.Cam / draw_parts, put / put_seated (recording only) | 2 |
| B | world and cover read the record: true depth, sets.Cam camera -> solid room on any 3D set | 2 |
| C | props and effects write their name, true size and scale; permanence keyed on names from the record | 1.5 |
| D | the story record from the beat sheet and plan extras: cast per shot, things, arrivals and exits, effects | 1.5 |
| E | keep-clear, sizes, camera-per-frame and set-stays-put from the record | 1 |
| F | `ready` per stage, in the handover's stage switch; pre-flight's opt-in branches become NOT READY lines | 1 |
| G | proof: run on Vetoed and two finished films, report what each check now sees (advice only) | 1 |
Total about 10% of a week (one process chat, Opus). Risk: the beat sheet is prose; step D reads the Plan extras
table and names in the Move lines, and says NOT READY for any thing it cannot place, never guesses.
