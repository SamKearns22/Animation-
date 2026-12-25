# From the brief to the final: what each stage needs

## Stage 1: the brief (one message of questions, each with a recommended answer)
- **Length:** Sam speaks 3.0-3.6 words a second; estimate it from the script and say plainly if it will run long; judge it on the first animatic with his real voice.
- **The feeling:** what the film must make people feel, and what would ruin it; the moments to linger on (they need more time than first planned).
- **Places:** the everyday things each would have and where they sit; which shots are reverse angles; anything seen in more than one shot (a vehicle, a chair) and its size beside its people.
- **Cast:** each person's age, build, skin, hair, clothes and what they are doing in every shot, background people too; anyone lying, seated or walking.
- **Real groups and places:** check sources before drawing, and say what was checked.
- **Sound:** which lines are recorded; every sound effect wanted, the ones we have already first (`source/sounds.py find`).
- **Anything to avoid.**

## Stage 2: cast sheet and shot board
- The cast sheet shows each new person front, side and back (seated or lying if the script needs it). Sam approves it before anything moves.
- The board (rule 11) shows every shot from its own camera on the one plan of its place, the busiest actions spread across the frame. Each figure's action is one sentence; anything Sam can't picture is redrawn before it is animated.

## Stage 3: the checks we have (Sam, 24 Dec)
"Take out every single check that ... has not caught anything for the last 10 films ... only keep what creates quality, economical films."
- **By themselves, inside the render:** clipping (who is in front, what passes through what, a person's own arms). **In `finish.py`:** swears, note fixes, Hook Text, one loudness. **At the send:** the paper look, flat 2D, the render's own lines.
- **When wanted:** `python3 source/film_plan.py faults FILM` (before any drawing); `python3 source/FILM.py check`; `python3 source/preflight.py FILM` (captions, real sizes, Hook Text, head moves). `python3 source/kittests.py` (3 tests) after a change to the old seated body, the crowd on its bench or the cost listing.
- **The stranger, at every animatic of a film made from its plan** (Sam, 24 Dec): the animatic prints one line when it is done; start that helper in the background, look at the animatic yourself meanwhile, then `python3 source/stranger.py read FILM`: only where what is seen differs from what was meant. Nobody waits for it, and later rounds send only the shots that changed.
- **By eye:** one fresh critique (rule 89) of new people, places and props, and every shot in motion before sending: a frozen figure or an empty corner shows only there.
- Any other check, kit test, stamp or lock named anywhere is gone: do not look for it or rebuild it. **A new one goes in only on Sam's Y, and out again if ten films pass without a real catch.**

## Stage 4: recordings
- Sam names each file with its line number first (`03 people.m4a`, second takes `03b`, sounds `S1 choke.m4a`). Remind him: about a second of silence before stopping, and the iPhone's Voice Isolation off.
- `python3 source/voices.py FILES --script script.txt` the moment they arrive: duplicates, lengths, each line's expected length. Ask about any that don't fit before building.
- Played as recorded; captions follow what was said. Silences may be shortened, never the words.

## Stage 5: the final and the film's end
- One final render; the busiest frame, the widest caption and the Hook Text looked at with the safe area drawn on. Sent in the chat, saved in `animations/`, the film's notes saying what is next (`story/status.md` follows them by itself).
- Then the notes pass (rule 30): every note of the film sorted FAULT / CHOICE / ASK, each fault with the tool, step or guide that let it happen and the change to it drafted, as one numbered Y/N message with any other lessons.
