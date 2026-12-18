# Dumbsday: handover to another account (animatic chat 1, 18 Dec 2026)

Paste this whole file as the first message of the new chat.

**Repository:** SamKearns22/Animation-, main line branch `claude/create-claude-md-oe8z4g` (everything is pushed
there). Read `CLAUDE.md` first (how to talk to Sam: plain words, about 10 lines, numbered questions with your pick
first, send finished files in the chat; he has only an iPhone). Then `python3 source/handover.py start SESSION --film
dumbsday` and read `notes/dumbsday.md` "Where things stand" only.

**Stage:** the animatic (movement built, not yet sent to Sam). Sam approved the shot board on 18 Dec; shots, framings
and beats are locked: fix the drawing, never the shot. No final without Sam's clear yes. The film is over its
15%-of-a-week budget: be lean.

## Done this chat (all pushed)
- Movement from the acting list: `story/dumbsday-moves.txt` (the moves kit, `source/acting.py`; `python3
  source/acting.py check dumbsday` is clean), wired into `source/dumbsday.py` (acted, pose_of, word_at on stand-in
  timing; Doom's pose goes through `dumbsday_doom.put`).
- Six new gestures planned by numbers and recorded (rule 102): `source/dumbsday_moves.py` ->
  `notes/moves/dumbsday.json`, every drawing gated, all pass.
- Thor's lightning (`dumbsday.lightning`), Steve's hammer follows his forearm, Sentinels sag eased in on "terrible".
- Rollercoaster: three cars, all 11 riders, each at its true distance (`source/dumbsday_coaster.py`).
- Tool fixes: cloth strain cap (`cloth._limit`, Doom's hood no longer stretches); tilted cameras in the solid room
  (`placed.level` / `level_screen`, `world._screen`; `python3 source/placed.py test` passes); the pointing finger
  aimed at the camera (`satire_style.install_circle_hands`); Thor's wrist guard stops at his fist
  (`people_heroes.bracers`); paper-look stills (`source/dumbsday_stills.py`); film checks rewritten for 3D
  (title_check passes).
- The coaster came out black in the renderer: its cloth simulation started helper processes inside the renderer's
  own workers. FIXED in `dumbsday_coaster._simulate` (one job after another inside a worker); tested in a worker.

## Open, in this order
1. **Thor's cape is drawn IN FRONT of him for the whole of shot 3 (9.8-17.5 s) in the rendered animatic**, but
   correct in every single-frame test (fresh process, run as the main program, through `preflight.probe`, inside a
   worker, after the coaster, the cape built from any first pose). Not yet found. Next step: redraw only that shot
   through the engine (`python3 source/dumbsday.py final animations/dumbsday-animatic1.mp4 --small --reuse --redo
   thor,coaster --span 0 52.6`, about 15 min; the last try was stopped before it ended) and look at frames 10, 13 and
   16.6 s. If it is still wrong, compare what the engine's worker does differently (frame order within a chunk;
   `_CAPE` in `dumbsday._hero_item` is built once per process from the first pose; `cloth.person`'s behind/front
   split by `V.drawn_snap(yaw)`).
2. Re-render the animatic with the redo above (the coaster also needs it), look at a sheet of frames, then send it
   to Sam with the "Lost" line below and offer the next step. The current `animations/dumbsday-animatic1.mp4` has
   both faults (black coaster, cape in front): do NOT send it.
3. Hammer and shield comparison sheets: `python3 source/propsheet.py sheet dumbsday "Mjolnir (Steve)"` and the same
   for "The shield (Sam Wilson)", each alone (together they passed 25 minutes and were stopped); then `propsheet.py
   looked`.
4. The solid-room check still says "no pose or no places camera" for everyone in some frames: it finds people by
   their feet, which are out of frame in the close-ups (and Doom floats). Tool fix: let a 3D film hand over its marks
   (`sp['_plan_at']` from `dumbsday_plan`).
5. Kit tests for the changed tools before any final: `python3 source/kittests.py --changed` (about 49 min).
6. End of chat: `python3 source/handover.py end --film dumbsday`, push to the main line.

## For Sam's message (when the animatic is sent)
- Lost: Gambit's glowing staff and Nightcrawler's tail flick (neither is drawn on them yet; they shift their weight
  instead); Shang-Chi's rings do not glow.
- The voices are stand-in timing until Sam records his lines (`audio/dumbsday-N.m4a`).
- Branch `freeze/vetoed` is a freeze tag of a finished film, not this film's: leave it.
