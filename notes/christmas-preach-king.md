# Christmas Preach: the King and all the clothes (its own chat, Opus, high)

Sam's Y to the plan, 25 Dec. **Read:** `guides/satire.md` "The look", "Getting a likeness and a prop right"; `notes/blocks-faces.md` "How to draw a new face"; `guides/figure-rig.md`; the film's `notes/christmas-preach.md` (brief, photo checklists) and `notes/christmas-preach-beats.md` (agreed). Rules that bite: 97 (his hair from his own photos, one shape), 104 (clothes beside a real photo, full size), 38 (front, side and back; never three-quarter).
**Pictures:** `references/christmas-preach/sam-1`, `sam-2`, `sam-3`.

## What to make, all flat, written into `story/christmas_preach-people.txt` under these letters
1. **K, the King** (`references/faces/charles/`): front and side. More photos first: 4 or more front, from 6 or more sources, and a side one (news pages and press galleries first; Wikimedia refused us on 25 Dec for asking too fast: `source/wikifetch.py`, one at a time). Check each is him (`source/whophotos.py`). About 1.78 m, his real age (78). Write the four things a stranger knows him by before tracing. A deadpan likeness, never pushed all over.
2. **His looks,** each from the front, chest up and closer: sincere and warm (shot 1), grave (2), sour and really annoyed, mouth shut (3), betrayed through clenched teeth (4: Sam's pick, not a shout), unimpressed with only the eyes moving, up and down (5), the full shout (6). He talks in 1, 2, 4 and 6 to Sam's recordings.
3. **His clothes:** the charcoal suit of sam-1 and sam-3 in every shot: two buttons, white shirt, pale small-patterned tie, white pocket square, dark brown shoes. sam-2's navy suit is another year's: framing only.
4. **His poses:** right hand resting on a chair back (sam-1); hand in his trouser pocket (sam-3); standing in a queue; the arm coming up at us and staying up (up and across, never straight down the lens: no view of ours carries that).
5. **F, G, H, three servants:** Sam's 1: a royal footman's uniform with a white lab coat over it, and glasses. Three different men. Find what a royal footman really wears first. The clothes must hold up side on, leaning and lifted off the feet (the rope pull is made by the Arceus practice, `source/blocks_haul.py`).
6. **C, the cashier:** a toy shop's polo and name badge, no real shop's name. Points at the sign, shakes the head, talks without sound.
7. **M and W, the worn-out couple; P, Q, R, three fed-up parents:** invented, winter coats, all different; none may look like anyone we know.

## At its end
The cast sheet to Sam in this chat (one face per person, the paper look; the King first, large, his six looks); his notes come here. Catalogue rows. What the film needs to know under "For the film".

## Alongside other chats
Yours: `references/faces/charles/`, `references/garments/christmas-preach/`, `story/christmas_preach-people.txt`, `source/blocks_wear.py`, `source/blocks_uniforms.py`, `source/blocks_face.py`, this page, your own catalogue rows. Not yours: places, the plan, the film's notes, `source/film_plan.py`, `source/blocks_haul.py`, `source/cosmic.py`. Merge the main line before each push; push small and often; message no other chat (rule 106).
`claude/dumbsday-v2-beards` changes `source/blocks_face.py` and is not on the main line: look at what it does before changing that file.

## For the film
Everybody is in `story/christmas_preach-people.txt` under the plan's letters; clothes and all come by themselves. The sheet: `animations/christmas-preach-cast.jpg` (`python3 notes/learn/christmas-preach/cast_sheet.py all OUT`; `looks`, `poses`, `work` for parts).
- **The King's six looks** are his own, stronger than the plan's feeling words: `looks` in `references/faces/charles/trace.py` (warm, grave, sour, betrayed, unimpressed, shout), in the head's own words. The plan cannot name them yet: `film_plan.feel(words)` knows only the shared feelings. Give it the person (in `_read`: look first in `B.face_of(...).P['looks']`, then the shared list). Until then the nearest: sincere, sad, irritated big, furious, bored, furious big.
- **Shot 4 through his teeth:** `clench=1` with `lip_up` and `lip_down` draws the teeth shut. The voice opens the jaw on top of it: scale the jaw to about a third in that shot or the teeth part. Not tried with sound (no recording yet).
- **Shot 5, only his eyes:** `unimpressed`, then `look` (x, y) up and down; nothing else changes.
- **Arms** (blocks_poses): `arms: R pocket` (photo 3), `arms: R accuse` (shot 4: pointing at us: our circle hand with one simple finger, as Sam asked, 25 Dec; `f['accuse']` 0 to 1 jabs it; keep about .45 m either side of him in frame), hand on the chair `R put` at (-.335, .912) metres from between his feet: the chair's back must be about .91 m high there. The green chair on the sheet is a stand-in.
- **Cashier pointing:** `arms: R point` (straight arm, a pointing finger; `f['point'] = {'R': (x, y)}` aims it at the sign); a hand put on the counter wings the elbow up. The badge is on her left, our right.
- **Servants:** F the gentle one, G the frightened one, H the strongest (the one taken: Sam, 25 Dec; put right 25 Dec, the first sheet had F and H the other way round). Lab coats tried in `haul()` and in `cosmic.hanging()`: they swing and hold. White against the black hole reads; the trousers are charcoal, not the uniform's black, so that the legs show.
- P, Q and R walk side on and from the front in their coats: hems swing, nothing tears (stills looked at, 25 Dec). H lifted off the ground against near-black: coat, trousers and red waistcoat read; only his black shoes are faint.
- Not tried: the shuffle from foot to foot itself; the King's nod and shake; the King speaking.

## Choices made without asking
- The footman's uniform is the everyday one (black tailcoat, scarlet waistcoat edged in gold), from two press photos; the scarlet coat with gold braid is for state days. Hidden mostly by the lab coat, the waistcoat is what tells.
- Charcoal trousers instead of black (above).
- Blind name test, 25 Dec: a helper told nothing named him first ("King Charles III", 45 of 100; next Biden, 14). The line-up step was not run.

## Where it stands
- 25 Dec: opened by the film's chat.
- 25 Dec: all drawn; the cast sheet sent to Sam, then again with F and H put right. 
- 25 Dec: Sam: "Cast is fine, learn to point (produce a pointing finger), 3. No" (no practice clip of the uniforms). The pointing hand is in the kit (`blocks_poses.finger`); picture sent to him.
- 25 Dec: job finished: cast approved by Sam, pointing hand drawn and sent (animations/christmas-preach-pointing.jpg). Not seen moving: the arm coming up (the plain circle turns into the pointing hand half way).
- 25 Dec: Sam on the first pointing hand (a fist with thumb and fingers): "No. Our hands are circles but a point can produce one simple finger." Redrawn so in the kit and the rule put in `guides/figure-rig.md` 5. Why it went wrong: I copied the posters' hand and not our style (Statement Three).
- 25 Dec: the pointing hand is answered (Sam, in the film's chat: no) and has moved to notes/shoulders-job.md; this chat asks nothing more about it.
