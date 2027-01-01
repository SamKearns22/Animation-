# Auld Lang Syne: the weakest poses, faces and moves, and what the kit lacks (1 Jan)

**Sam, word for word:** "Analyse Auld Lang Syne for the weakest poses, frames, expressions and motions. Explain what problems you find in detail and suggest improvements to our kit to compensate."

## Where it stands
- **Done:** the full-size film joined again (98 s, 1,176 drawings) and looked at scene by scene on sheets, the worst moments drawing by drawing. Nothing in the kit or the film was changed. Picture: notes/auld-lang-syne-pics/weakest-moments.jpg
- **Sam, word for word, same day:** "Move through them all. Once done, do a before/after video of the affected scenes to prove the improvements". Then: "Once finished, also show me each fixed pose as a test grey man and one with the character art overlaid, in a blank test space. Just so we can see them properly in a test environment. Might be easier to see errors that way."
- **All six kit pieces and the extras are BUILT** (below, "What was built") and in the six scenes' code. Only small renders were made; the finished film's clips in animations/parts are untouched until Sam says.
- **Sent to Sam:** animations/auld-before-after.mp4 (38 s, the song under it) and animations/auld-grey-man-test.mp4 (65 s, silent). To make them again: source/before_after.py, source/greyman.py.
- **Sam, 1 Jan, word for word:** "1. N 2.y" to (1) drawing the six mended scenes full size and joining the film again, (2) practising loving faces on a grey head first, from photos of real people. So: NO full-size drawing and the finished film stays as it is, until Sam asks.
- **SOLVED in the kit, 1 Jan, later: the loving faces** (`source/blocks_fond.py`; animations/fond-look-test.mp4). Two strangers not told the feeling: "tender, about to nuzzle or kiss" and "tender, nearly romantic". Two faults in shared tools were found on the way and mended: a face turning by degrees stayed at its first angle (blocks_face `_at_this_turn`), and a turned head that bowed had its crown cut flat (`_crown`).
- **Sam, 1 Jan, 15:44, word for word:** "You often struggle with Wikimedia, saying that it limits you. You need to think about your approach there. There is probably a better way." Done: `source/photofind.py` (our own list), and the reason found (notes/known-fixes.md, 0 to 1b). Closed the same day: "Don't worry about Wikimedia. If you can't use it, don't".
- **Sam, 1 Jan, 22:02:** "Well, this a nice 'forehead to forehead' loving pose but it isn't quite looking eye to eye." Carried on in notes/fond-look.md, in a new chat.
- **Sam, 1 Jan, of Brand bent double side on in the grey man video:** "That's not good." Then: "I actually think the 'front on' Brand looks better." Done: front-on is the kit's way (source/blocks_bend.py) and this scene's code is as posted again; picture notes/learn/brand-front-on.jpg. Why the side-on one was wrong: the jumper's line came out over the beard, and the beard stopped short of the far jaw with the mouth wide open. My miss: it was looked at on small sheets only, and the grey man has no beard to show it. NOT mended: the tool refuses a bearded face side on. animations/auld-before-after.mp4 and auld-grey-man-test.mp4 still show the side-on one.
- **Sam, 1 Jan: the film is posted; no more work on it.** Sam had no time to put these fixes in, and wants them kept for future films: all are on the main line.
- **How it stood before: the loving faces.** Three blind looks by somebody who was not told the feeling: "smug" and "sly" each time, also for the version now in the film's code (eyes open and meeting, the ghost's brows lifted, his head leaning in). Put side by side, the new ones were named friendlier than the old, "small" difference. What is missing: what a fond closed smile looks like in our flat line, learned from photos of real people looking at somebody they love; a wide closed smile on a turned head is a smirk whatever the eyes do.
- **Checks of the small clips:** Brand, the village, Trump: clean. The toast: 1 line (snow over the balcony, as before). The boat: the dinghy lines the finished film had too (people stand IN it), 1 new, the hug's crossed arms; its solid-room part ran out of memory and did NOT run on the whole clip. The bunker: 25 lines, all people holding each other (7 before): looked at, nothing passes through anything in the picture.
- **For the full size run:** the boat's hug start (8.4167 to 8.75) was mended after the small clip was drawn; the code has it. One scene at a time: four at once ran out of memory.
- **Not heard:** judged by eye only. "Reads as" is one look by the chat, not a stranger's.
- Branch `claude/children-kit` is not merged: its switch-on waits (notes/children-job.md).

## The moments, worst first (film seconds)
| # | when | what is wrong | why (where in the code) |
|---|---|---|---|
| 1 | 27.5-30.3 the hug | The Patriot is side on, the man faces us: no chests meet. A bare hand sits on the man's shoulder with no arm; another floats at The Patriot's back; two sleeves cross like planks. At 30.42 the hug becomes side by side in ONE drawing | `held` in source/blocks_auld_boats.py pastes a hand alone (`KY._hand`); `faces right` to `faces us` over the shot join |
| 2 | 30.4-32.6 | The big man's raised fist, patch and all, comes up right behind The Patriot's head: a third arm | gangbig `R raise L raise`, stood at -0.36 behind him at 0; nothing keeps a raised arm clear of a head in front |
| 3 | 26.2-26.7 the shrug | Hands behind his own sleeves, so the arms are stumps; shoulder seams stick up as points; the head does not sink | `hand R/L: to` with .2/.32 towards us; `shrugs` lifts 6.5 cm; the shrug Sam passed on 4 Dec (source/actingset.py) was not used |
| 4 | 66.0-67.7 the bunker | Zelensky's sleeves are cut off; from 67.33 loose black pieces of sleeve hang beside him; whole again at 67.75 (the thin black bar by his hip is the radio's aerial on the table, not sleeve: it is still there, rightly) | `armless` in `_by_degrees`, arms laid back by `extra` (source/blocks_auld_kyiv.py) |
| 5 | 62.6-66.0 Brand laughs | His trunk gets shorter and his head slides down over it; legs straight; the slap lands on his hip. Reads as shrinking | `hysterics`: `f['fold'] = .30`. The front drawing can only get shorter: no front drawing of a bent body |
| 6 | 68.8-70.3 the pats | From the front the back can't be seen: an arm goes up behind Zelensky's head and vanishes. Nobody sees contact | the brief's view; the jolt (`_jolt`) is too small to tell it |
| 7 | 15.2-19.0 Trump and the ghost | Heads turn, bodies stay square to us; Trump's eyes are wide, the ghost's slide sideways: sly, not loving | `loving`: lids 1.6, squint .05 (trump/trace.py); `head_turn` turns the head only |
| 8 | 19.9-20.8 the leap | Three men in one shape: arms up, knees out like frogs, no stretch, no lean towards us; the landing arm covers the bearded man's face | `jumps` only bends the front drawing's legs sideways |
| 9 | 49.9-51.5 the village laugh | Only the mouths move. Shoulders rise 3 cm and the body dips 1 cm: about 15 and 5 dots of 1920 here | `laugh` in source/blocks_people.py is one size for every shot |
| 10 | 7.4-8.7 the toast | Elbows meet before the glasses; both look out of the corners of their eyes, heads square to us | eyes move, heads don't, unless the plan says so |

Smaller: the words cover Putin's head 2.83-4.8; Charles's near hand is a bare disc at about 57.1; Andy and Kemi go from side on to facing us in one drawing at 78.2, then startle at us before each other; Jensen's hold on the dancer is one hand on her sleeve.
Good, leave alone: Andy and Kemi's scowl melting to a smile, Farage's close-up, the finger guns.

## Why it got through
- **Holding was solved once, for the wrong people.** Sam, 5 Dec, Huang-derful: Jensen's hand floated on Barlow's chest. source/touching.py was built for it, on the OLD solid people; no blocks_* file uses it. On this film four scenes each wrote their own: `round_shoulders` and `held` (boats), `round_shoulders` (kyiv), `hold_both` (epstein), `round_her` (musk).
- **The list of moves not yet learned (guides/pose-kits.md) never spoke up:** it has "wrestling, holding on | no", but not the words hug, embrace, arm round; "doubled over" and "leap" are not on it at all.
- **The clipping check asks only "does anything pass through anything?"** It passed the cell clean.

## What was built (1 Jan)
| piece | tool | where used |
|---|---|---|
| Holding each other | source/blocks_hold.py: `behind`, `over`, `far_hand`, `hug` | the boat's hug, arms round and the two hugs behind; the bunker's line, its letting go and the pats (now with his near hand, on the near shoulder, where we see it land) |
| Bent double | source/blocks_bend.py: `doubled` | Brand |
| Turning to each other | source/blocks_hold.py: `turns` | Trump and the ghost; the toast; out of the boat's hug |
| Laugh sized to the shot | `laugh` in source/blocks_people.py (EVERY film drawn from now on: only people seen whole laugh bigger) | the village |
| Shrug | `_slope_line` in source/blocks_flat.py (the coat goes up at the collar too, past 3 cm), `shrugs` in source/blocks_auld_boats.py, the plan's own `arms: shrug` | The Patriot |
| Warm faces (NOT solved, see above) | `loving` in the two faces' trace.py | Trump, the ghost |
| The first drawing after a cut | `now` in source/film_plan.py: a cut written 8.4167 is the drawing at 8.41666, which missed whatever began with the shot | every film |
| The leap | source/blocks_leap.py: `leaps` | the three men |
| Raised arms clear of heads | source/blocks_hold.py: `clear_of_heads` | the boat |
| Words off a head | `LOW` in source/auld_lang_syne.py (a table by line, not found by itself) | the film's first line |
- **Side-on hands overshot by 20 cm:** the rule that stretches an arm for a hand on a desk seen from the front (blocks_people.Actor.at, `hangs`) also acts on people seen side on. `hug` steps round it (`elbows`); the rule itself was left alone, as films passed with it.
- **People holding each other are laid by hand, not by distance** (`_by_hand`): cover.nearest sorts arm by arm and cut the sleeves out again.
- **Not replaced yet:** `hold_both` (ghost), `round_shoulders` (the boat's sitting crowd), `round_her` (musk): they work, and were not among the ten.

## The kit pieces proposed (each a practice clip first; flat, house style)
1. **Holding each other:** touching.py's idea for the flat people, one tool for all: shoulder, sleeve and hand always one piece (a hand can't be drawn alone); both turned in, chests overlapping, a chin over a shoulder; hug, arm round, arm in arm, pat; take hold and let go with the arms whole. Replaces the four above.
2. **A body bent forward, seen from the front:** a new drawing (crown of the head, shoulders above it, knees bent, hands on knees), not a shorter one.
3. **Turning to each other:** two people who look at one another for more than a glance turn head and shoulders (the 27 degree drawing exists); eyes, then head, then body, never all in one drawing.
4. **Laugh and shrug sized to the shot:** smaller in the picture, bigger the move; one shrug, with hands in front and head sinking.
5. **Warm faces:** lids soft, cheeks up, brows easy; named blind by the namer before use.
6. **The leap:** crouch, stretch, tuck, land, turned in or side on, no two alike.
And in the front of the tool: a raised arm keeps clear of the head in front; captions move off a head; the missing words go on the list.
