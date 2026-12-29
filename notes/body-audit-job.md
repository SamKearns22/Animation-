# How true our bodies are: the audit (Sam, 29 Dec)

**Sam, word for word:** "Research and then execute an audit on how accurate the proportions and connectivity of our human body kits are in our main standing poses, front, back, 3/4, side. Whilst we have our house style, we want our human bodies to have high fidelity. We don't want to compromise the house style, just analyse that we are getting the main components right (arms, legs, torso, neck etc)"

## Where things stand
- **Done:** all 23 builds (7 men, 8 women, 8 children) in four views, 92 drawings, and six film people (Hegseth, Karen, the journalist, May, Badenoch, Blair), measured beside real people (references/anatomy/README.md) and good cartoons. Nothing in the kit was changed. Picture sent: animations/body-audit.jpg.
- **Needs Sam:** Y or N to mending 1 to 6; to 7; to 8 (asked in this chat, 29 Dec).
- **Next, on his Y (Opus high, a tool job):** the mends below, in `blocks_flat.py`, `blocks_shapes.py`, `blocks_side.py`, for every build; one sheet before and after beside First Strike; not on the main line until Keyboard Karen is finished, so nobody in it changes part-way.
- **Measure again:** `python3 notes/learn/body-kit/bodyaudit.py` (its first lines say how; half a minute).
- Branches with other films' work, not merged here: claude/dumbsday-v2-beards, freeze/dumbsday-v2, claude/dumbsday-v2-final (never to be merged: notes/body-kit.md), claude/patriots-2-new-chat5 (a log).

## Right already
Arm, forearm, thigh and shin lengths; heights of elbow, wrist, hip and knee (adults nearly all within 5 in 100 of real, forearms 6 to 12 long); feet; shoulders inside the good cartoons' range on ordinary builds; the same joints at the same heights in all four views; every drawing is one piece, no loose limbs; children's heads are bigger beside their bodies by the right amount at every age (real 6.0 heads tall at five, 7.6 grown: ours 4.0 and 5.1, the same step). Big heads, circle hands and sloping shoulders are the house style, not faults.

## Off, clearest first (the numbers on the picture), and where it comes from
| no | what | how much | cause |
|---|---|---|---|
| 1 | Turned in, the far arm is torn where it meets the body | 18 of 29 people, 0.5 to 3.4 cm of edge with no line; worst on bare arms; hardly seen on suits | `blocks_flat._person`: the far arm is laid over the body only inside a circle of .24 round the shoulder, so the circle cuts the arm. Use the arm's own edge |
| 2 | Side on, the trunk is too deep and overhangs the legs | men's hips 13 to 41 in 100 too deep (heavy 67), women's 9 to 44; on ordinary builds the shirt stands about 8 cm out past the legs, front and back together, where a real body is about 4 deeper than its thigh. Suits too | the 25 Dec trim (`_trim`, CHEST) made the front fit between the arms; the side was never trimmed (`_w`'s front and back, `deep`) |
| 3 | Men's forearms and wrists too thick | wrists 40 in 100 on the average man, 80 on the jacked; forearms 18 and 41. Women's were mended 29 Dec (x .84): right now, but for the jacked, full and heavy | one number (`limb` x `arms`) thickens muscle and bone alike; a wrist hardly grows |
| 4 | Women's legs too thin for their hips | thighs 13 to 27 in 100 thin on six of the eight builds; .41 of the hips' width, real .55. Slim and older men too | `limb` again; only pear and heavy have `thighs` enough |
| 5 | Karen's shirt is 10 cm longer side on than from the front or behind | .73 m from the floor, front .83 | `_high` is nought side on (known: notes/keyboard-karen.md); needs a side-on seat for the trousers |
| 6 | Grown-ups show almost no throat, small children a lot | chin to collar 2.2 cm on men, 2.9 women, 4.4 to 5.0 on children of 5 to 11 (real: about 8.5 on men, head height taken as 23 cm). Good cartoons about 5, read by eye | `neck` is 74 for adults and 66 for children in head units, and a child's unit is bigger; the T-shirt's collar also sits high |
| 7 | Side on, the neck is too upright | collar to ear 74 degrees from the level on men, 78 women; real 49 | `blocks_side`: "the neck straight down under the ear", a pattern Sam passed 24 Dec. HIS CHOICE: ask first |
| 8 | The biggest builds go furthest from real | jacked: shoulders 43, chest 58 in 100 over real muscular men; heavy man: waist 20 too wide from the front but 42 too deep side on, hips 37 and 67, so the two views look like two different men | `blocks_shapes` numbers. Taste for the jacked; the heavy man's side is a mistake |

Smaller, not on the picture: side on we see one leg and one foot (good cartoons show the far one a little ahead); turned in, the hips turn 52 degrees and the shoulders 35, so the legs cross further than they would; the two add up to legs that look like one.
Looked wrong, is not: the black band at Hegseth's cuff is his watch.
