# Job: beards and facial hair (Sam, 24 Dec; its own chat, Opus, high)

**Sam's words:** "Tiny ear weird beard" (picture of Steve side on; the ear and the beard's notch are mended). "The beard still look strange as it's one thick coloured block -- maybe a whole separate job you should work on, beard and facial hair fidelity"

**Read:** CLAUDE.md; guides/satire.md "The look"; notes/flat-audit-24-dec.md; the MAP of source/blocks_side.py. Statement Three binds: flat 2D, flat colours, one thin even line. Nothing solid.
**Now:** a trace's `beard=dict(edge, foot, thick, down)` (references/faces/{hemsworth,evans,mackie,mamdani,invented-ferryman}/trace.py), `blocks_folk.BEARD` for invented people. Front: `blocks_face` (id BEARD). Side: `blocks_side._beard`. One flat colour inside one hard line.
**Work out first:** what makes a beard read as hair in flat cartoons of our kind (look at real ones and at our references of the bearded people): the edge against the cheek, a few strands, a second tone where it is thinner, stubble, the moustache as a piece of its own, the lip and chin showing, grey, how it moves with a talking mouth.
**Then:** one sheet to Sam: your best way beside today's (one version, as rule 97 has it for hair), on one real person and one invented, front and side, at phone size. **Nothing goes into the tool before his Y.** Then all kinds: stubble, moustache, goatee, short, full, long.
Same tool for front and side, for every person; no film's own code. Aim under 3% of a week.
**Do not touch** (another chat): source/commons_flat.py.

## Where it stands
- **24 Dec: Sam's Y ("Yy"): full beards are in the shared tool for everyone** (`source/blocks_beard.py`, called by blocks_face and blocks_side), and the neck line runs up to short hair from the side. Looked at on Steve, Thor, Mamdani, Mackie, grey, dark, blond, bald and clean heads: front, side, back, talking.
- How: every piece is worked out once as (angle round the face, height), placed by the front and the side view alike. One flat beard colour; no pen line on the cheek, it ends in short curved hairs; the moustache a darker piece of its own that follows the mouth's corners; a few long strands; a slightly uneven bottom edge with the usual outline; a sideburn runs into short hair of the same colour. Looked at: rest, talking, smiling, both ways round.
- **25 Dec, 2am: the other kinds are drawn** (`beard=dict(kind=...)`: stubble, tache, goatee, long; sheet `animations/drafts/beards-other-kinds.jpg`, made by `python3 source/blocks_beard.py OUT.jpg`), **Sam's Y, 25 Dec: "Add them to our kits for our citizens and crowds to use".** Looked at talking, tilting and nodding. Mackie and the ferryman have their kind in their traces (Mackie is wanted in the Dumbsday animatic Sam asked for).
- **25 Dec, 3am: the Dumbsday animatic with these beards is sent** (Sam Wilson's goatee is in it). Found there and mended here: a head turned past 14 degrees lost its new beard, and the far sideburn lay over the cheek (`front_shape`, `out`); looked at to 25 degrees both ways on five heads.
- **Done, 25 Dec:** the people file's words give each kind (stubble, short, moustache, droopy, pencil, goatee, long, santa), and crowds draw all of them (`blocks_folk._kinds`, its own dice: 0 of 800 people changed in anything but the beard; about six in ten men have some). A film in progress will see new beards on its invented men when it is next drawn. **The job is finished.**
- **From the Commons chat, 25 Dec:** a moustache side on was drawn as a chin beard; mended in `blocks_side._beard` (its own short round-ended shape, goes with the mouth's corner). A repair in today's plain look, not the new hair look: that comes with the Y above.

| Sam's words, 24 Dec (while it was being built) | cause | now |
|---|---|---|
| "What the hell is happening with those necks there" | a test picture of loose heads with no shoulders for the neck to join; on bodies they stand straight | tests are drawn on bodies |
| "These blank kidney bean shapes are surely errors" | bare skin drawn on purpose beside the tuft under the lip | gone; never draw it |
| "I don't like the blank greyness around the lips" | blocks_folk gives invented men a lip of the skin's own tan, darker | redder lips in the trial (`lips`), only for men with a full beard; the rest wait for his Y |
| "or the look of the lighter hair above the beard, looks rudimentary" | a lighter band with saw teeth for the thin part of the cheek | gone; fine hairs of the beard's own colour |
| "Blank triangle of skin at back of Roger's chin" | the kit leaves the jaw out under long hair, so the beard stopped short of it (today's drawing has it too) | the beard runs back under the hair |
| "Mamdami is not drawn in our house style, he was drawn from a style I did not approve, please redraw him in the current kits and house style" | his was one of the first trial heads (22 Dec); the finish Sam passed on 23 Dec is a switch (`house=True`) that eight traces never had, and nothing said so | `blocks_face.load` turns it on for every head; Mamdani traced again from his photos, sheet `animations/drafts/mamdani-house-style.jpg`; **Sam's Y, 24 Dec.** The other seven are in the finish by the switch alone, looked at (not the girl of 15), not redrawn |

- kittests' knee_one_shape fails on the main line from before this job (tried at c45e341): not from the beards.
- **Sam, 24 Dec, 22:48: "Please schedule a chat at 1:51am to redraw Dumbsday animatic with the new beard tools once they are finished":** done, opened 25 Dec 2:00am, session_01J1JB7VJXVLqSQyfCwmNFBM; it sends the animatic in its own chat.
