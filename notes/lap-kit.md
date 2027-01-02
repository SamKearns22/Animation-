# The lap kit (source/blocks_sat.py): what it was measured from, 2 Jan 2027

Somebody sat down has a lap by himself: nothing to write in a plan. The photos are in references/sitting (sources.txt says whose), the test rig is notes/lap-kit-pics/rig.py, the sheet notes/lap-kit-pics/sheet.py.

## Measured
| what | from the photos | in the kit |
|---|---|---|
| how long the thigh looks beside the shin, facing us | .31 a suited man on a stage (camera low), .38 a sofa, .56 an accordion player, .77 an office chair, .80 an armchair | .41 (`LAP` .40, seen from a little above) |
| how far apart the knees are, beside the shoulders | .92 the suited man, about 1 a desk's edge, .85 a boy, .6 an office chair, .5 the accordion player; a woman in trousers, and anybody in a skirt: together | a man .37 m, a woman in trousers .26, a child about .26, a skirt: touching (`KNEES`); a big thigh or belly pushes them out |
| where a coat's hem crosses the thigh | a third to a half of the way to the knee, nearly level, a small corner in front | `COVER` .42 |
| how a buttoned coat opens | an upside-down V, a point just under the button, wide at the hem | `APEX` .108, its front corners a third of a half-thigh inside the thigh's middle (`CORNER`) |
| a coat that has sat down | creased at the waist, its skirt spread over the thighs, the pockets and any pattern tilted with them, the lower button undone on its own edge | from `WAIST` .100 down: `coat_edge` (its outline), `drape` (all that is drawn on it), `coat_creases` |
| how much sock shows | 5 to 6 cm | `SOCK` 5 cm |
| a trouser leg's width at the knee | .19 to .28 m | .18, and wider with the build |
| the knee | a soft corner; a short fold in from each side, never a line across | `_knee`, `_creases` |
| a long open coat | falls beside the thighs, behind the legs; from behind it is spread on the seat | `panels`, `front_of` |
| a skirt | one cloth stretched over both knees, its hem nearly straight, both knees under it; never a line up its middle (it reads as shorts) | blocks_skirts.cloth |

## What it can be asked for
- `sits: 0.46` as before. New, if the joke needs it: `, legs crossed` `, ankles crossed` `, knees together` `, knees apart` (also with `on a chair` and `slumped`).
- `legs crossed` with `turned in`: the leg on top points the way he faces by itself.
- `faces left, turned in` works sat down too, and `blocks_hold.turns` turns somebody sat by any share.
- `stands from TIME` and sitting down: the feet come back under the knees, he leans out over them, and nothing slides; he stands in front of the seat afterwards, not in it. Walking up to a chair, he walks in front of it.
- `on a chair`: the kit's chair has a seat's top facing us, turns with him, and its back is between us and him from behind.

## The rest of sitting (2 Jan, the reserve job `notes/laps-left-over-job.md`; on branch claude/dreamy-turing-samdxf until Sam passes the sheet notes/lap-kit-pics/gaps-sheet.jpg)
Every word a plan can use is in the MAP of `source/seated.py`; the proof film with each of them is story/sitting-proof-plan.txt.
| what | the word | where it is drawn |
|---|---|---|
| a sofa (one or both ends), an armchair, an office chair, a bar stool, a throne, from every side | `sits: on a sofa, left end`, `in an armchair` ... | `blocks_seats.seat`, `SEATS` (measured from the seat-*.jpg photos) |
| hands on the seat's arms; the far arm of a sofa is out of reach, that hand stays in the lap | `arms: armrests`, `arms: R armrest L lap` | `blocks_seats.rest` |
| leaning back: the hips come forward until the shoulder blades meet the back | `, leaning back` | `blocks_poses.sit(back=)` |
| an ankle on the other knee (in a skirt: legs crossed) | `, ankle on knee` | `blocks_poses.four`, `blocks_sat.four_front`, `four_side` |
| on the floor | `sits: on the floor, cross-legged` or `legs out` | `blocks_poses._floor`; the soles are nearest us |
| a book, shut book, paper, papers, clipboard, phone, mug, cat on the lap | `lap: book from TIME` | `blocks_laps.py`; put there from the hand and picked up before he gets up, by itself |
| a child on a lap | `B sits: on A's lap` | `blocks_laps._person`; nobody over 1.32 m |
| a suit worn unbuttoned | `outfit: suit ..., unbuttoned` in the people file | `blocks_open.py` |

Still not drawn (a plan that asks is told so): sitting down on the floor or getting up from it in front of us; a cat jumping on or off; a child climbing on or off; an open suit on somebody whose suit is his own drawing (Hegseth, Trump).
What it taught: a hand, a leg or a fold that belongs to one way of sitting has to be let go of when he gets up (`PO.rise`: the ankle on the knee comes down first); got up from between two arms, he stands in front of them (`seated.out`), never in the seat.

## What Sam's close-ups taught (2 Jan)
- Look at each part at the size Sam crops to (a pocket, a button, the gap between the legs) before sending, never at the whole figure only: a rounded V, a loose seam and a broken outline were all there and all missed.
- A seam ends ON something (the gap between the legs: `top_of_gap`), never in the cloth. Where two legs join, the gap's outline is drawn again as one line.
- A pattern belongs to the cloth: a kit that draws a check gives it to the coat, lapels, sleeves, trousers and the side view (blocks_hegseth: `suit`, `arm`, `leg`, `cloth`).
- A pocket sits between the lapel and the sleeve. If there is no room, the lapel is too wide: measure it on the photo.
