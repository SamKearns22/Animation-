# How true our bodies are: the audit (Sam, 29 Dec)

**Sam, word for word:** "Research and then execute an audit on how accurate the proportions and connectivity of our human body kits are in our main standing poses, front, back, 3/4, side. Whilst we have our house style, we want our human bodies to have high fidelity. We don't want to compromise the house style, just analyse that we are getting the main components right (arms, legs, torso, neck etc)"

## Where things stand
- **Done:** all 23 builds (7 men, 8 women, 8 children) in four views, 92 drawings, and six film people (Hegseth, Karen, the journalist, May, Badenoch, Blair), measured beside real people (references/anatomy/README.md) and good cartoons. Nothing in the kit was changed. Picture sent: animations/body-audit.jpg.
- **Sam, 29 Dec: "Y to all."** (mend 1 to 6 for everyone, switched on after Keyboard Karen is finished; lean the side-on neck forward a little, before and after shown; the heavy man's side matches his front, the muscly man's breadth stays as a comic exaggeration).
- **Sam, 29 Dec, on seeing the neck: "The new neck looks bad. Keep the old one."** Put back exactly, length and lean, on every build, all views (6 and 7 undone; measured the same as before on all 23). A choice, not a fault: never raise it again.
- **BUILT 29 Dec, all but 6 and 7, on the branch `claude/magical-galileo-4lu9bl` only.** Before and after sent: animations/body-mended.jpg.
- **SWITCH-ON MOVED FORWARD (Sam, 29 Dec): "once the latest film's animatic is wrapped up I want all these body changes applied to it."** The film's main chat does it when he passes the animatic, before its final: `git fetch origin claude/magical-galileo-4lu9bl && git merge FETCH_HEAD`, one sheet of every shot, push. Written in notes/keyboard-karen.md. All 13 shots tried with it: nothing clashes.
- **Turned a little (Sam, 29 Dec): "tell me that those are the same faces and body dimensions, just turned" (they were not), then "It's also the shape of the skull that seems slightly off". MENDED, his word: "The fixes look very good."** Picture sent: animations/turned-same-person.jpg. How it works now, below.
- **The children: a chat of its own, notes/children-job.md.** Sam, 29 Dec: "Our children look...not good", "Our people look like people, our children look like Christmas elves".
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

## What was mended, and how it now works (29 Dec, by the same tool)
| no | before | after | where |
|---|---|---|---|
| 1 | torn edge on 18 of 29 | none (the muscly man's 1.5 cm is a misreading: his sleeve is closed, looked at close up) | `_far_edge`: a short sleeve lies over the body down to its own hem, a long one runs into the body in one curve |
| 2, 8 | men's hips 13 to 41 in 100 too deep, heavy man 67 | 4 to 17, heavy man 28 (his front is 37, so both views are one man) | `SIDE`, `_side_trim`: how deep the side is comes from how wide the front is drawn, one rule for every build; `LEG_SIDE` |
| 3 | average man's wrist 40 over, muscly 80 | 11 and 16; forearms 4 and 11 | `BARE`, `_bare_r`: muscle grows with the build, bone hardly |
| 4 | women's thighs 13 to 27 thin | 13 thin at most (straight build), most within 7 | `thighs`, `shins` in `blocks_shapes.py`; hems let out to match |
| 5 | Karen's shirt 10 cm longer side on | the same from every side, walking too | `_seat_side`: seat and near leg drawn as one piece |
| 6, 7 | the neck | NOT CHANGED: Sam's choice, the old one | - |

- **Children** under about 12 have their own depth (chest .74 of its width): 7,119 measured children (references/anatomy/README.md).
- **Sitting** went wrong on the way (trousers bulged behind the slimmer shirt): the seat now takes its depth from what is worn over it.
- **Looked at after:** all 23 builds and nine film people standing in four views; sitting, bench, desk, car; walking; arms folded, on hips, at the chin, pointing, raised; suits, robe, jumpers, skirts and dresses.
- **Seen, not mine, not touched:** a bare forearm folded up over its own short sleeve has a finger's width of sleeve edge with no line (there before too).
- Kit tests: 1 passed, 1 red (knee_one_shape, red since 20 Dec, the old solid body; word for word the same on the code before this job).

## Karen turned a little (shots 2, 3, 5): why her ear and sunglasses look wrong (looked into 29 Dec, at Sam's question; not mended here: the film's main chat has his note)
Our turned head is the FRONT drawing with its features slid across (27 degrees), not a drawing of its own.
- **Ear:** `blocks_face._near_ear` widens the ear but keeps its back edge on the head's own outline, and with the hair up nothing is drawn behind it. So it sits on the very edge like a flap: large, blank (one faint inner line), no hair or skull behind. Really it stands well in from the edge with hair behind it. Everybody turned with ears showing has it (the average man too): mend it there, not for her.
- **Sunglasses:** `blocks_uniforms._shades` has only a front and a side drawing. Turned in it draws the front one, in the middle of the head, both lenses alike, both arms showing: it never reads `turned`. The face has slid and the glasses have not. Mend: put its points through the head's own slide, far lens narrower, only the near arm, running back to the ear.
- **This audit missed both:** it measured from the neck down and never looked at what is on the head.


## Turned a little: one person, one turn (29 Dec)
Before, every part had its own turn, set by eye: head 27 degrees, feet 38, trunk as narrow as at 48, hips as at 52. So a turned person was 14 in 100 thinner under the same head, jaws were 10 to 14 wide, and the back of the skull was up to 26 units (of 255) short. The Christmas Day mend had measured only the features on the face.
| part | now | where |
|---|---|---|
| trunk | as wide as an oval of his own front width and side depth is at 27 degrees; every build within 3 in 100 | `blocks_flat._inward`, `G['oval']` |
| shoulders, hips, feet, limbs | the same 27 | `INWARD`, `SHOULDERS`, `HIPS` |
| face | slides as before; under the ear lobe the jaw runs straight to the chin | `blocks_face._measured` |
| hair, back of the skull, crown | stand where their own depth puts them, not slid; within 5 units of a true turn | `_slid`, `_crown`, `_backhead` |
| ear, sunglasses' near arm | out where the ear truly stands | `EAR_IN`, `_shades` |
| neck | round: as wide turned as from the front | `NECK_FAR`, `Draw.__init__` |
Looked at: 23 builds, J, K, H, May, Blair, Farage, Badenoch, Kemi, Burnham, Harry, Thor, Steve, a bald man, a balaclava; arms folded, on hips, raised, pointing; suit, robe, dress; and every shot of Keyboard Karen.

Sam's other words on it, 29 Dec: "I believe the other chat is fixing the ear and sunglasses for everyone." (it did: the ear drawn whole, the sunglasses turning; this job then moved both out to where the ear truly stands). "I still think something is off with our 3/4 builds." "I just feel like something is still off." (he was right: the table above.)
**FINISHED 30 Dec** but for the switch-on, which is Keyboard Karen's main chat's.
