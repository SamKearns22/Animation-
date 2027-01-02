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

## Not yet (the reserve job: notes/laps-left-over-job.md)
- A mug or a paper resting on the lap has not been tried since the lap was made again (hands have).
- Legs crossed in a dress or skirt, turned fully in: a strip of the upper leg shows bare beside the cloth (facing us or a little in: fine).
- An ankle laid on the other knee (the figure four). It needs its own drawing: the shin points across and a shoe's sole faces us.
- A suit worn undone. The kit's suit has no unbuttoned drawing, stood or sat; it needs that garment first. A long coat and a robe are worn open.

## What Sam's close-ups taught (2 Jan)
- Look at each part at the size Sam crops to (a pocket, a button, the gap between the legs) before sending, never at the whole figure only: a rounded V, a loose seam and a broken outline were all there and all missed.
- A seam ends ON something (the gap between the legs: `top_of_gap`), never in the cloth. Where two legs join, the gap's outline is drawn again as one line.
- A pattern belongs to the cloth: a kit that draws a check gives it to the coat, lapels, sleeves, trousers and the side view (blocks_hegseth: `suit`, `arm`, `leg`, `cloth`).
- A pocket sits between the lapel and the sleeve. If there is no room, the lapel is too wide: measure it on the photo.
