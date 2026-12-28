# One fine line, a little ripple, straight buildings, for every new film (a tool job, 28 Dec; Opus, high)

**State:** NOT started. Until this says DONE no new film or clip is started.

**Sam's words, 28 Dec.** Asked "Edges in new films: A straight and clean, like Christmas Preach, or B keep the ripple?" and "One fine outline for everything, as thin as Hegseth's press room? Y/N": "A", "Y". And: "What most concerns me is why the project began drawing in a house style we don't use. It was quickly fixed but I absolutely do not want to see that original style again."

**See:** notes/first-strike-pics/line-work-compare.jpg (top row right, bottom row wrong) and wrong-style-first-morning.jpg (left two: never again; right two: ours). Guide: guides/satire.md "The look".

**HIS LAST WORD ON THE EDGE (28 Dec, 16:50; it replaces "A"):** "Okay, I don't actually mind a bit of ripple! I think it's distinctive. But the ripple made the buildings in shot one curvy whereas the ones in shot two were alright." The "Y" (one fine outline) stands.

**The film to copy (Sam, 28 Dec, later the same day):** "I'd list this finished film as the one to copy for now as it is our latest": finished First Strike, for proportions, sizes, colours, paper, quietness and acting. Its press room's outline is the width for everything.

## Why it happened (found in the code and the notes)
1. The guide said the rippled look was the house style, "never made smoother", and that Christmas Preach "is NOT the reference". Every chat reads that first, so First Strike's five side chats drew what it said. (Guide mended 28 Dec.)
2. "Build all assets from scratch" (his words, about the drawings) also threw away the finished sizes and line widths. Five chats each chose their own.
3. They checked against photos of the real thing, never beside a finished film.
4. Only this film was calmed when he objected (rustic.PRESS .2; the press room's own LW); the tools' defaults stayed.

## To build
1. **A gentle ripple by default, never on buildings:** source/rustic.py: every new film and practice clip gets the ripple at the strength of finished First Strike's podium shots, and an even pen (PRESS: First Strike ran at .2; no swelling line). Buildings, and walls or towers built straight and tall, are kept out of the set's wobble by the tool itself, not by each film: places_miami.own_line does it for Miami only; their slightly hand-cut edge (places_miami.rough, as in First Strike's shot 2) is all they get. Decide by the kind of set piece, so a new building has it with nothing to write. Films already posted must still come out as they were.
2. **One outline, one place:** LW 1.1 and DT .75 (places_pressroom.py line 21) become the only numbers, read by everything. Today: places_furniture 1.6/1.1, places_miami 2/1, blocks_reporters PEN 2.3, blast LINE 2.4, drone and places_havana their own, blocks_flat PEN .5 (people: measure in finished dots, make it the same line). A module cannot choose its own. First Strike's own modules are left as posted, but anything reused from them takes the house line.
3. **Beside our own films, at the front:** the first cast sheet, stills and practice clip of a film come out with a strip of finished First Strike (first, the film to copy) at the same scale, so whoever draws sees any drift before Sam does.
4. **Patriots 2 (`look: smooth`) and commons are open films:** what Sam has passed there must not change; say in the notes how each is kept.

## Prove it
One still of Hegseth at the podium, one of a room and one of a street in the new line, beside finished First Strike at the same size; then two seconds of movement (does an edge crawl or shimmer?). Send Sam ONE picture: "this is every new film from now on: Y or N?". Then set State to DONE.
