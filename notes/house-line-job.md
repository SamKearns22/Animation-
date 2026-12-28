# One straight, fine line for every new film (a tool job, 28 Dec; Opus, high)

**State:** BUILT and proved 28 Dec, on the main line; waits for Sam's Y on `animations/house-line-proof.jpg` ("This is every new film from now on: Y or N?"). Only his Y makes this DONE; until then no new film or clip is started. On a Y: set DONE here, take the line out of notes/next-jobs.md.

## What was built (28 Dec)
- **Straight edges:** `source/rustic.py` EDGE is 'straight' for everything. The ripple, the snips and the swelling pen run only for films in its list KEPT. No plan word turns them on (`look: rough` or `smooth` in a new plan is answered DONE FOR YOU and ignored). Miami's, Havana's and the drones' own hand-cut edges are straight too when anything new reuses them.
- **One outline:** `source/houseline.py`: LW 1.1, DT .75, in dots of the FINISHED page. A module's own number (1.6, 2, 2.3, 2.4 ...) now only says which line is meant; the pens ask houseline how thick: body.Pen (all sets), blocks_flat.Sheet (people, cards, held things), blocks_haul, blocks_crowd, christmas_preach_drive, places_miami.Pen, places_havana.Cut, drone, blast, towers, blocks_reporters, practice. A cable or a clock hand (1.5 times an outline or more, drawn as a line) keeps its own thickness. People were up to 2.55 dots in a close-up; now never over 1.1, finer when small.
- **Beside our own films:** `source/linetest.py`, run by itself from the cast sheet, stills, small renders and every practice still, strip and clip: `...-beside-our-films.jpg`, each line measured, `LOOK:` when over 2.1 dots. It measures thickness, not ripple: ripple is for the eye, on that picture.
- **Not covered:** the old solid kits (whale, wolf, horse, robot) and the old solid people keep houseline's older rule; a new film uses them only if Sam agrees to 3D for a shot.

## How each older film is kept (rustic.KEPT)
| film | keeps | proof, 28 Dec: drawn before and after the change |
|---|---|---|
| First Strike | the edge it was finished with (its own PRESS .2) | 3, 10, 17, 44 s: every dot the same; its practice clip too |
| House of Commons (v10 sent 27 Dec) | the edge of v10 | 12 s: every dot the same (1.5 and 25 s not drawn again) |
| The Patriots 2, built again | `smooth`, as he saw it | 4, 20 s: every dot the same |
| Christmas Preach | posted in the clean line; its live code as it was on 28 Dec | not drawn again |
| the 26 Dec look clip; the profile pictures | as picked | not drawn again |
| every other film | its own frozen copy (`source/freeze.py`) | - |

## Measured (middle line, dots, `linetest.py measure`)
Finished films: Press Secretary 1.7, Milburn 1.1, Christmas Preach 1.0 to 1.7. Before: First Strike's city 3.0 to 3.3, Commons 2.6 to 3.2. New: Hegseth 1.5, a room 1.3, a street 1.2, the same city 1.5.
Two seconds of a slow push along the street, 24 drawings: the line stays 1.38 to 1.42 dots; edges move with the picture, nearly all of what is left is the paper's own grain.
The proof film: `story/house-line-proof-*.txt`; Hegseth from `source/hegseth_proof.py`.
Branches the start listed, not merged by this job (they belong to other films): dumbsday-v2-beards, freeze/dumbsday-v2, patriots-2-new-chat5, dumbsday-v2-final.

**Sam's words, 28 Dec.** Asked "Edges in new films: A straight and clean, like Christmas Preach, or B keep the ripple?" and "One fine outline for everything, as thin as Hegseth's press room? Y/N": "A", "Y". And: "What most concerns me is why the project began drawing in a house style we don't use. It was quickly fixed but I absolutely do not want to see that original style again."

**See:** notes/first-strike-pics/line-work-compare.jpg (top row right, bottom row wrong) and wrong-style-first-morning.jpg (left two: never again; right two: ours). Guide: guides/satire.md "The look".

## Why it happened (found in the code and the notes)
1. The guide said the rippled look was the house style, "never made smoother", and that Christmas Preach "is NOT the reference". Every chat reads that first, so First Strike's five side chats drew what it said. (Guide mended 28 Dec.)
2. "Build all assets from scratch" (his words, about the drawings) also threw away the finished sizes and line widths. Five chats each chose their own.
3. They checked against photos of the real thing, never beside a finished film.
4. Only this film was calmed when he objected (rustic.PRESS .2; the press room's own LW); the tools' defaults stayed.

## To build
1. **Straight edges by default:** source/rustic.py: the wobble (field: SET, cut), the scissor snips (snip, cut; keep snip's neck-sliver mend) and the swelling pen (PRESS) off for every new film and practice clip. Keep LOOK, colour, calm, pencil, WHITE. Drawings already posted must still come out as they were: First Strike (source/first_strike.py) asks for the old edge by name; films before it by their freeze.
2. **One outline, one place:** LW 1.1 and DT .75 (places_pressroom.py line 21) become the only numbers, read by everything. Today: places_furniture 1.6/1.1, places_miami 2/1, blocks_reporters PEN 2.3, blast LINE 2.4, drone and places_havana their own, blocks_flat PEN .5 (people: measure in finished dots, make it the same line). A module cannot choose its own. First Strike's own modules are left as posted, but anything reused from them takes the house line.
3. **Beside our own films, at the front:** the first cast sheet, stills and practice clip of a film come out with a strip of Press Secretary, Milburn and Christmas Preach at the same scale, so whoever draws sees any drift before Sam does.
4. **Patriots 2 (`look: smooth`) and commons are open films:** what Sam has passed there must not change; say in the notes how each is kept.

## Prove it
One still of Hegseth at the podium, one of a room and one of a street in the new line, beside the three reference films at the same size; then two seconds of movement (does a straight edge shimmer?). Send Sam ONE picture: "this is every new film from now on: Y or N?". Then set State to DONE.
