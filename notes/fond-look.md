# The loving look: a kit for any film (not a film of its own)

## Where things stand (1 Jan, 22:10)
- **Sam, 1 Jan, 22:02, word for word:** "Well, this a nice 'forehead to forehead' loving pose but it isn't quite looking eye to eye." So: Sam likes animations/fond-look-test.mp4 as a FOREHEAD TO FOREHEAD pose; the eye to eye look is still to build.
- **Why it missed (rule 30):** I worked on the feeling only, and the blind testers were asked what the two feel, never where they look. The heads stop about 50 degrees round, the eyes sit straight ahead in them and the lids are nearly shut, so each man looks past the other's shoulder. Eye to eye needs head turn + eye turn = all the way to the other's eyes (90 degrees when they stand side by side).
- **What real photos show** (looked at 1 Jan: `python3 source/photofind.py "looking|facing|staring|gazing each other" OUT 24`, its 2, 8, 9, 11, 12; and "kiss|engagement|sweetheart|lovers man|couple|..." its 13, 34): both faces in profile or within about 15 degrees of it, eyes OPEN and level with each other, a hand's breadth or less between the noses, heads hardly tipped.
- **Done, on the main line:** `source/blocks_fond.py` (`fond`: the forehead to forehead pose), `source/photofind.py`, the turning mends in blocks_face, blocks_flat.
- **Next (Opus, high effort: a new pose tool):**
  1. Name today's pose "forehead to forehead" in blocks_fond, guides/pose-kits.md and guides/kit-catalogue.md; Sam has passed the pose itself.
  2. Build a second one, `eye_to_eye(F, a, b, t0, t1)`. Try two ways side by side on the grey head: (a) the kit's own SIDE drawing of both heads, as in `blocks_hold.hug`, which really faces the other; (b) the turned head pushed to 65 to 75 degrees (`turn` 2.4 to 2.8 of 27) with the eyes carried the rest of the way to the other (`look` x about .5 towards them). (a) is my pick: real people do it in profile, and the turned drawing was made for 27 degrees.
  3. The TOOL works out the aim from where the two sets of eyes are (so it cannot miss), sets their eyes level, and says aloud when they stand too near, too far apart or at different depths. Start soft: lids about .8, small smile, inner brows a little up; wide eyes read as fear, half-shut level eyes as "sizing him up".
  4. Test on people standing side by side at ONE depth, heads apart (the old test scene has the ghost half behind Trump: no eye line is possible there). Grey man above, characters below, as in the last video; draw the line from eye to eye on one test picture to prove it, never on Sam's.
  5. One blind look asking BOTH things: where is each one looking, and what does he feel.
  6. Send Sam the video, old pose beside new, in one message.
- **Needs Sam (asked 1 Jan, not answered yet; ask again with the video):** may Wikimedia be given a contact, and which public web page (notes/known-fixes.md, 1).
- **The film is posted: do not touch it.** Auld Lang Syne's people are only the test models.
- **Read:** the top of source/blocks_fond.py; guides/satire.md "The look".
- **For Claude:** notes/learn/fond/: `heads.py` (a grey or traced head at any angle), `pairs.py` (two heads nose to nose, a sheet of versions), `trump_fond.py` (the test scene: `PYTHONPATH=notes/learn/fond python3 source/greyman.py trump_fond trump,epstein 4.4 5.58 OUT [--grey]`; split it in two halves at once, it takes about a minute each). A head's angle is BF.TURNED, shared: see `by_degrees` in blocks_hold.
