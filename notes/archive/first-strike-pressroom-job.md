# First Strike: the Pentagon press room and the reporters' backs (28 Dec; one of five side chats)

Read notes/first-strike-parts.md first (rules for every part), then notes/first-strike-beats.md shots 3 and 5; the words of a place: the top of source/places.py; how a set module is written: source/places_library.py is a tidy one to look at (its way of working, not its drawings).
**State:** DONE 28 Dec. Branch claude/first-strike-pressroom, and on the main line.

## What to draw, from references/first-strike/sam-6 and sam-7
1. **The room** (source/places_pressroom.py), one plan in metres, front on: grey-blue walls with a wood panel behind the speaker, dark curtains at the sides, the US flag and two blue and white eagle flags on poles with gold tops, hanging in real folds; ceiling and lights only if the view shows them.
2. **The oval sign** behind him: dark oval, pale rim, a pale five-sided building seen from above, THE PENTAGON, WASHINGTON. Our own simple drawing, never a trace of the real one. In sam-6 he stands in front of it and his head covers the middle: the words must still be guessable.
3. **The lectern,** dark blue with a light top edge, 1.15 m high, a thin microphone on a stalk, a round seal on its front lettered DEPARTMENT OF WAR with a simple eagle and shield of our own. Its front must hide everything of him below the top edge; his hands rest on it and fly above it.
4. **The reporters from behind** (source/blocks_reporters.py): five or six heads and shoulders along the very bottom of the picture (tops of heads below about y 1500, none over the seal), each their own hair, build and clothes, men and women, drawn as guides/satire.md "The look" says for a crowd from behind. **NO hands up, in either shot (Sam: "no hands up").** Alive but still: a small shift, a head that tilts, one who writes; in shot 5 they sit stiller, and one slowly turns to look at the neighbour. No two in step.
5. **The view `podium`** in the block `# place: press` of story/first_strike-places.txt: level, front on, him (letter H, 1.83 m) standing about 4 m from the camera, his eyes at about y 700, about 1.5 m of the room across the picture at him, so that a hand with a 25 cm toy can fly a loop beside his head inside x 60 to 1020. Until he is drawn, stand any plain kit man there. One camera for both shots.

## Prove it
A still at 1080 x 1920 beside sam-6 and sam-7 (`source/benchmark.py` or `compare.py`), every line of both checklists ticked, and a 3-second clip of the reporters.

## For the film
**Pictures** (notes/first-strike-pics/): pressroom-shot3.jpg, pressroom-shot5.jpg (1080 x 1920, paper look, a plain stand-in for him), pressroom-beside-photos.jpg, pressroom-reporters.mp4 (3 s).

**The room:** nothing to call. `# place: press` in story/first_strike-places.txt, view `podium` (at 0 0, up 1.6, horizon 772, lens 2880); the plan says `view: podium`, `camera: view`, both shots.
- **He stands** `at 0 4.0, faces us`: 720 dots to a metre, his eyes about y 720, his collar about y 870. The picture is 1.5 m wide at him: hands and toys reach x -0.66 to +0.66 m and stay in x 60 to 1020.
- **The lectern** (piece `the lectern`): top z 1.15 at depth 3.44 to 3.80, x -0.51 to 0.51; its top edge is at y 1113 to 1150 and hides him from there down. Hands on it: x -0.35 to 0.33 (his paper cup stands at x 0.38). Microphone at x -0.05, its head to y 880, in front of his lapel; `mic 0.12` in its line moves it.
- **The sign's words** are part hidden by his head (as in sam-6): THE P..AGON, WAS..TON read either side of a head 0.25 m wide.
- **Captions:** the seal is y 1120 to 1396. One line at y 1450 clears it; two lines cover its stars, never DEPARTMENT OF WAR.

**The reporters:** in source/first_strike.py, with `t0` the shot's first second:
```
def extra(t):
    import blocks_reporters as R
    shot 3: return R.extra(t - t0, 'watch')
    shot 5: return R.extra(t - t0, 'still', turn=1.2)      # the grey-haired man looks round at 1.2 s, side on from 1.95 s, and stays so
```
- Six, in two rows (2.75 and 3.25 m from the lens), all heads below y 1500. No hands up: no such drawing exists. 'watch': small shifts, the woman on the left takes notes low beside her. 'still': a third of the movement, nobody writes.
- Suggested `turn`: on "terrorists". None: he never turns.
- **Time:** the six take about 0.55 s a drawing; the room behind him is drawn once a shot by itself.

**What it cannot do:** only this one camera (the reporters are laid for `podium`; the lectern and flags are true from other near-front views, not tested). The reporters have no laps, chairs or faces but the one side view. The flags do not move.

**Choices made:** wood lectern body kept wide enough to hide him (the real one is narrow at the top). Sign drawn 1.44 m wide, larger than life, because our heads are: in sam-6 it is three heads wide. Added from photos of the empty room (references/first-strike/pressroom-*.jpg): ceiling, studio lamps, pale beam, dark blue curtains; from sam-7 his paper cup. Stars instead of UNITED STATES OF AMERICA round the seal's foot: ours, not a copy.

**Checked:** both photo checklists below. Two critiques (11 faults, then 9): mended the eagles, floor, lectern wood, hair, side-on eye, pad's hands and cuffs, microphone, windows. Left, on purpose: no chairs or laps (below the picture), his head over the sign (sam-6), captions over the seal's foot, eagles small on the flags (the picture is 1.5 m wide). The last four small mends were looked at by me, not by a third critique.

| photo | shows | ours |
|---|---|---|
| sam-6 | dark blue lectern, round eagle seal DEPARTMENT OF WAR rising over its top edge | yes |
| sam-6 | black oval, pale rim, pale five-sided building, THE PENTAGON | yes, and WASHINGTON |
| sam-6 | wood panel behind the sign, grey-blue walls | yes |
| sam-6 | thin microphone on a stalk, a little left of his tie | yes |
| sam-7 | US flag then blue eagle flag on the left, white and blue eagle flag on the right, gold fringe | yes |
| sam-7 | dark curtains at the sides | yes, dark blue |
| sam-7 | backs of heads along the bottom | yes, six |
| sam-7 | raised hands | NOT drawn: Sam, "no hands up" |
