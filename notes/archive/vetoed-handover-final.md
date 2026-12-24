# Vetoed: handover to the final-render chat (17 Dec)

Start: `python3 source/handover.py start <session id> --film vetoed`. Main line: `claude/create-claude-md-oe8z4g` (everything is on it).

## Sam's asks for this chat
1. **Hold the stare 2 s longer while the fire spreads even further** (Sam, 17 Dec). BUILT, NOT YET LOOKED AT:
   "Vetoed. I vetoed it." now starts 2 s later (`AT3 = T['fire'] + 4.2 - ...`; line 34.23 s, film ends 38.27 s).
   Once the desk top is fully alight (33.95 s), the fire spills onto the rug round the desk's base, along the front
   and past both ends (`floor_fire_item`, `_floor_fire_cells`: each cell 0.5 s after the nearest desk-top cell, then
   0.25 m/s; never within 0.45 m of the aide). The sound follows on its own (the fire runs to the end, ducked under
   the line). **First:** stills at 33.5, 35, 36.5 and 38 s (`python3 source/vetoed.py stills OUT 33.5 35 36.5 38`);
   check the floor flames sit in front of the desk's base, behind the aide, clear of both faces; fix anything off.
2. **Hook Text** (Sam's, 17 Dec): `President Vetoes Epstein Bill 🇺🇸`, already set in `HOOK`.
3. **Final render** (Sam's instruction):
   - pre-flight (the render lock, rule 59): `python3 source/preflight.py vetoed source/data/preflight-vetoed`
   - DONE (final chat 1, 17 Dec): stills checked (rug fire right); pre-flight passes except the solid room
     COULD NOT TEST (tool cannot read this set); **Sam typed "Override" (17 Dec)** for this final: render it.
   - render: `python3 source/vetoed.py final source/data/vetoed-clean.mp4` (the whole film, 12 a second, drawn
     at 2x and smoothed: the final's quality; ~10-15 min on 4 cores; run it in the background)
   - sound: `python3 source/vetoed_sound.py mix source/data/vetoed-clean.mp4`
   - finish (captions, Hook Text, sign-off): `python3 source/finish.py source/data/vetoed-clean.mp4 animations/vetoed-vertical.mp4 --film vetoed`
   - then look at a sheet of the finished film (`python3 .claude/hooks/limits.py sheet` on frames pulled with
     ffmpeg at 1, 5, 9, 20, 30, 35, 37 s): Hook Text and captions must not cover a face or the action (no
     KEEP_CLEAR check exists for this film: by eye).
   - send `animations/vetoed-vertical.mp4` to Sam in the chat; push to the main line.

## Open with Sam (ask in one message, numbered)
- Caption reads "Transparency Act two here" (speech-to-text hears "two" in his take); my pick: drop "two" (`LINES[0]['text']` and the word list at `WORD`).
- Sign-off follow lines: 2 left; ask for a new batch.
- finish.py's readable check "could not test" (the clip render writes no readable.json): say so on a Checks: line.

## Done in the last chat (17 Dec), for reference
Walk-ins (moves.front_walk; shot 1 near front-on, shot 2 in from the right, stops, lays the bill down); side-on eyes
look forward (faces.profile_eye); chair no longer jumps (vetoed._practice); pour gurgle on the real flow; desk shot
10% closer (focal 2750); the rug drawn as shapes (sharp). Notes: notes/archive/vetoed.md; lessons: notes/learn/front-walk.
