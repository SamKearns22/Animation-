# Job: beards and facial hair (Sam, 24 Dec; its own chat, Opus, high)

**Sam's words:** "Tiny ear weird beard" (picture of Steve side on; the ear and the beard's notch are mended). "The beard still look strange as it's one thick coloured block -- maybe a whole separate job you should work on, beard and facial hair fidelity"

**Read:** CLAUDE.md; guides/satire.md "The look"; notes/flat-audit-24-dec.md; the MAP of source/blocks_side.py. Statement Three binds: flat 2D, flat colours, one thin even line. Nothing solid.
**Now:** a trace's `beard=dict(edge, foot, thick, down)` (references/faces/{hemsworth,evans,mackie,mamdani,invented-ferryman}/trace.py), `blocks_folk.BEARD` for invented people. Front: `blocks_face` (id BEARD). Side: `blocks_side._beard`. One flat colour inside one hard line.
**Work out first:** what makes a beard read as hair in flat cartoons of our kind (look at real ones and at our references of the bearded people): the edge against the cheek, a few strands, a second tone where it is thinner, stubble, the moustache as a piece of its own, the lip and chin showing, grey, how it moves with a talking mouth.
**Then:** one sheet to Sam: your best way beside today's (one version, as rule 97 has it for hair), on one real person and one invented, front and side, at phone size. **Nothing goes into the tool before his Y.** Then all kinds: stubble, moustache, goatee, short, full, long.
Same tool for front and side, for every person; no film's own code. Aim under 3% of a week.
**Do not touch** (another chat): source/commons_flat.py.

## Where it stands
- **24 Dec: sheet sent, waiting for Sam's Y.** `animations/drafts/beards-today-and-new.jpg` (made by `python3 source/beard_trial.py OUT.jpg`). The way of drawing is `source/beard_trial.py`, a trial: nothing imports it, the shared tool is unchanged.
- How: every piece is worked out once as (angle round the face, height), placed by the front and the side view alike. One flat beard colour; no pen line on the cheek, it ends in short curved hairs; the moustache a darker piece of its own that follows the mouth's corners; a few long strands; a slightly uneven bottom edge with the usual outline; a sideburn runs into short hair of the same colour. Looked at: rest, talking, smiling, both ways round.
- **After his Y:** move `Front`, `Side` and `lips` into blocks_face / blocks_side (no subclass), then the other kinds: stubble, moustache (today the ferryman's is a square block side on), goatee (Mackie), short, long, grey. These still draw the old way in the trial. Look at Mamdani, Hemsworth and a dark skin first.

| Sam's words, 24 Dec (while it was being built) | cause | now |
|---|---|---|
| "What the hell is happening with those necks there" | a test picture of loose heads with no shoulders for the neck to join; on bodies they stand straight | tests are drawn on bodies |
| "These blank kidney bean shapes are surely errors" | bare skin drawn on purpose beside the tuft under the lip | gone; never draw it |
| "I don't like the blank greyness around the lips" | blocks_folk gives invented men a lip of the skin's own tan, darker | redder lips in the trial (`lips`), only for men with a full beard; the rest wait for his Y |
| "or the look of the lighter hair above the beard, looks rudimentary" | a lighter band with saw teeth for the thin part of the cheek | gone; fine hairs of the beard's own colour |
| "Blank triangle of skin at back of Roger's chin" | the kit leaves the jaw out under long hair, so the beard stopped short of it (today's drawing has it too) | the beard runs back under the hair |

- Seen in the shared tool, not touched: side on, the line down the back of the neck starts a little below short hair (`blocks_side.Draw._shapes`, the nape starts at 112). Asked Sam as question 2.
