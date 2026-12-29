# Keyboard Karen practice: the cat (Sam's Y, 29 Dec; question 4 of notes/keyboard-karen-beats.md)

**What Sam said yes to:** "A short practice clip of the cat running, stopping and turning first, as we've never drawn a cat." His answer: "4y".
**State:** DRAWN 29 Dec, clip sent to Sam (animations/keyboard-karen-cat-practice.mp4); his Y or N on it is awaited, in the cat's own chat. Do not open it again. The film's main chat ("Keyboard Karen satire script") draws the people, the places, the car, the flies and the BLAM meanwhile: draw none of those here.
**The film:** Keyboard Karen, a satire of "what about" comments, come to life. A woman thrusts a dead cat at a reporter; then we see the same cat alive on an American suburban road, about to meet a Range Rover. We never see it struck.

## The cat
Black and white, short hair, an ordinary grown cat (about 0.46 m long without the tail, 0.25 m at the shoulder; look the size up and add it to source/sizes.py): black back, tail and cap of the head, white muzzle, chest, belly and feet. References: references/keyboard-karen/cat (01, 04 running side on; 02 trotting; 03 standing on a road, its head turned to us). Find one or two more straight-on faces if needed. Alive and dead it must be the same cat at a glance.

## The clip (one, about 6 seconds, 1080 x 1920, house look by source/practice.py, on a plain grey road and pavement)
1. **Alive, about 3.5 s (shot 6 of the film):** it runs in side on from the left, stops in the middle of the road (front feet planted, weight carrying forward, then settling), turns its head to us and is alarmed: ears back, eyes wide, tail up and thick. It holds that for half a second.
2. **Dead, about 2.5 s (shot 5):** the same cat hanging by the scruff from a plain circle hand and sleeve: comically large black Xs for eyes, the tip of the tongue out, legs and tail limp. It comes up fast from below the picture, swings and settles by its own weight. No blood, no wound: it is a cartoon.

## How it must be built (it goes straight into the film)
- Guides: guides/satire.md "The look" first. Flat 2D: one flat colour a shape, one thin even line; the gentle ripple is on it as on people (rustic.thing). No 3D, no whisker clutter, no shine in the eyes. Deadpan, not cute.
- Drawn new. Look at source/wolf.py (a paw on the ground stays where it landed) and source/arceus.py (traced from a picture, flat, side on) for the method; do not dress up the wolf as a cat.
- One shared file, **source/cat.py**, with a MAP at its top and a catalogue row: every drawing a function of time and of metres, so any one can be made alone. Side on (run, skid, stand), head turned to us, front on (standing, alarmed), and hung from a hand (`dead`, a swing by weight).
- The run covers the ground its feet cover: no sliding.
- Its rows in references/props.txt and guides/kit-catalogue.md.

## When done
- Look at it in motion at phone size, mend it (two goes), then send Sam the clip in that chat with one question at most ("Does this cat go into the film as drawn? Y/N"). Never ask him anything about the rest of the film: its main chat does.
- Push to that chat's branch and the main line. Write how to call it here, under "For the film". Do not message the main chat.
- It is process work, under this job's name (`ledger.py appcost keyboard-karen-cat-job COST --stage process`).

## For the film
Everything is in `source/cat.py` (its MAP is at the top). S is a `blocks_flat.Sheet` in metres, the ground at height 0; `practice_page` at the foot of the file is a worked example of both shots.
- **Shot 6, alive:** `cat.draw(S, cat.arrive(t, stop=X, come=1.0, t_look=1.75, t_alarm=2.45))`. It is `come` metres left of `stop` at t=0, so begin with it out of the picture: come = stop + half the picture's width + 0.27. `face=-1` runs in from the right. It has stopped about 0.9 s after t=0 and is settled by about 1.9 s; `t_look` and `t_alarm` move to fit the line. Its own ground shadow comes with it (`shadow=False` in the pose turns it off).
- **Shot 5, dead, in Karen's fist:** work out where her hand is at any time as `hand(t) -> (x, y)`, draw her, then `cat.dead(S, t, hand, arm=None)`, then lay her circle hand over it again at that point. t=0 is before it moves: the swing is worked out from how the hand has moved since. `cat.hoist(at, t0, rise, secs, side)` is a ready path (up fast from below, held). From hand to hind paws 0.46 m, to the tail's tip 0.56 m: allow for it under her fist.
- **Also there:** `cat.stand(x, look, alarm)`, `cat.run(t, x0, v)`, and `cat.front(S, x, alarm)`, the whole cat facing us (for the shot from the car, if wanted).
- **Time:** about 0.25 to 0.4 s a drawing on a 1080 x 1920 page.
- **It cannot (yet):** be seen from behind or from above, sit, lie, jump or miaow; run at more than about 1.7 m a second (its strides are short; say `stride=` longer and look at `cat.LATE`).
- **Chosen here:** the dead cat's Xs are on pale round eyes, as black Xs do not show on black fur; its body is long and stretched because it hangs.
- **Looked at:** `python3 source/cat.py sheet|runs|deads OUT.jpg`. In the run a planted paw moves 0 mm; in the stop the front paws slide 4 to 6 cm on purpose, as a skid.
