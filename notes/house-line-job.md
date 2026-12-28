# One fine line, a gentle ripple on people, straight settings and props, for every new film (a tool job, 28 Dec; Opus, high)

**State:** BUILT and proved, 28 Dec; waits for Sam's Y on `animations/house-line-proof.jpg` (asked in chat session_01GznaAU5D6UaoXE13vjWCGh). On his Y: set this to DONE and take the line out of notes/next-jobs.md.

**HIS LAST WORD, typed in this job's chat, 28 Dec (it replaces everything below about the edge):** "Maybe it's more accurate to say props/settings get straight lines but humans and other characters get the ripple?"

## What was built
- **One width, one place:** `source/houseline.py` (LW 1.1, DT .75, in dots of the finished 1080 page). Every flat drawing module asks it: a module's own number only says which line is meant (outline, inside line, or a thing with a thickness of its own).
- **The edge:** `source/rustic.py`. People, creatures and a crowd's people ripple gently, with an even pen. The set's ripple is off, and the hand-cut nicks of the Miami, Havana and drone drawings with it. What a hand holds is straight (`blocks_flat.hold`); the ripple dies away towards it, so hand and thing meet in one clean line.
- **Beside our films, at the front:** `source/linetest.py`. A film's cast sheet, stills and small renders and every practice still, strip and clip come out with a picture of them beside First Strike, Press Secretary, Milburn and Christmas Preach at one size, and say `LOOK:` when the line is thicker than ours.
- **Older films keep their look** by name (`KEPT` in rustic.py): First Strike, Commons and Christmas Preach the rough line, Patriots 2 the clean one. Nothing is added to that list.

## What was measured
- The middle line, in dots: our finished films 1.1 to 1.7; First Strike's rejected first morning 3.0 to 3.3; the new pictures 1.4 (press room, office, street), 1.6 (Miami, Havana).
- Older films re-drawn and compared dot for dot, all the same: First Strike 3, 10, 17, 44 s and its practice strip; Commons 1.5, 12, 25 s; Patriots 2 4, 20 s; Christmas Preach 36 s.
- Movement: two seconds of a slow push down the street (line 1.38 to 1.43 dots all through, no crawl beyond the paper's own grain); eight drawings of Hegseth's hand and toy (first try cut the hand's line beside the toy; mended).
- `kittests.py knee_one_shape` (old solid people) fails on kemi's right knee; it fails word for word the same on the code from before this job (1172dff). Not touched.
- **Not covered:** the old solid (3D) kits, which keep houseline's older rule and are not used in new films.
- Branches the start list named, not merged (old Dumbsday v2 and Patriots 2 work, not this job's): claude/dumbsday-v2-beards, freeze/dumbsday-v2, claude/patriots-2-new-chat5, claude/dumbsday-v2-final.

**Sam's words, 28 Dec.** Asked "Edges in new films: A straight and clean, like Christmas Preach, or B keep the ripple?" and "One fine outline for everything, as thin as Hegseth's press room? Y/N": "A", "Y". And: "What most concerns me is why the project began drawing in a house style we don't use. It was quickly fixed but I absolutely do not want to see that original style again."

**See:** notes/first-strike-pics/line-work-compare.jpg (top row right, bottom row wrong) and wrong-style-first-morning.jpg (left two: never again; right two: ours). Guide: guides/satire.md "The look".

**An hour later (28 Dec, 16:50; it replaced "A", and was itself replaced, above):** "Okay, I don't actually mind a bit of ripple! I think it's distinctive. But the ripple made the buildings in shot one curvy whereas the ones in shot two were alright." The "Y" (one fine outline) stands.

**The film to copy (Sam, 28 Dec, later the same day):** "I'd list this finished film as the one to copy for now as it is our latest": finished First Strike, for proportions, sizes, colours, paper, quietness and acting. Its press room's outline is the width for everything.

## Why it happened (found in the code and the notes)
1. The guide said the rippled look was the house style, "never made smoother", and that Christmas Preach "is NOT the reference". Every chat reads that first, so First Strike's five side chats drew what it said. (Guide mended 28 Dec.)
2. "Build all assets from scratch" (his words, about the drawings) also threw away the finished sizes and line widths. Five chats each chose their own.
3. They checked against photos of the real thing, never beside a finished film.
4. Only this film was calmed when he objected (rustic.PRESS .2; the press room's own LW); the tools' defaults stayed.

## To build (as first asked; where it differs, the top of this page wins)
1. **A gentle ripple by default, never on buildings:** source/rustic.py: every new film and practice clip gets the ripple at the strength of finished First Strike's podium shots, and an even pen (PRESS: First Strike ran at .2; no swelling line). Buildings, and walls or towers built straight and tall, are kept out of the set's wobble by the tool itself, not by each film: places_miami.own_line does it for Miami only; their slightly hand-cut edge (places_miami.rough, as in First Strike's shot 2) is all they get. Decide by the kind of set piece, so a new building has it with nothing to write. Films already posted must still come out as they were.
2. **One outline, one place:** LW 1.1 and DT .75 (places_pressroom.py line 21) become the only numbers, read by everything. Today: places_furniture 1.6/1.1, places_miami 2/1, blocks_reporters PEN 2.3, blast LINE 2.4, drone and places_havana their own, blocks_flat PEN .5 (people: measure in finished dots, make it the same line). A module cannot choose its own. First Strike's own modules are left as posted, but anything reused from them takes the house line.
3. **Beside our own films, at the front:** the first cast sheet, stills and practice clip of a film come out with a strip of finished First Strike (first, the film to copy) at the same scale, so whoever draws sees any drift before Sam does.
4. **Patriots 2 (`look: smooth`) and commons are open films:** what Sam has passed there must not change; say in the notes how each is kept.

## Prove it
One still of Hegseth at the podium, one of a room and one of a street in the new line, beside finished First Strike at the same size; then two seconds of movement (does an edge crawl or shimmer?). Send Sam ONE picture: "this is every new film from now on: Y or N?". Then set State to DONE.
