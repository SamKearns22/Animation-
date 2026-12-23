# The human body kit (tool job; Sam, 23 Dec 2026)
(Process cost: `ledger.py appcost body-kit COST_USD --stage process`. Follows the building-blocks trial: notes/building-blocks.md, blocks-faces.md, blocks-body.md.)

## Where things stand (overwrite at every handover; 15 lines at most)
- **Rules that bite next:** 38 (flat 2D, front on; built front, side, back), 41 (hands: plain circles), 30 (a note given twice), 105 (a fix is checked by its own detector)
- **Done (chats 1 and 2):** stages 1 to 4 as a solid body. Sam's Y (23 Dec) with a condition: "Y however the kits need to be built according to the 2D nature of the house style"; "please make sure all new kits follow the house style as its prime directive".
- **Done (chat 3, session_01J1JB7ZGX45JxKuY4jxVXzp): stage 4b on Burnham.** He is flat drawings (`source/blocks_flat.py`): front, side, back; the solid body only a hidden guide. Stands, walks (side, front, back), sits (side, front), points (side, front), turns by going from drawing to drawing. Clip and sheet sent to Sam beside the solid one.
- **Rule 38's check now reads this kit** (`blocks_body.told` -> `posecheck.kit_person`): a solid person is a fault unless Sam's yes to that shot is in `notes/solid-allowed.tsv` (Statement Three's one list, with `flat2d`); a flat one is read for facing like anyone. Kittest `body_kit_read_by_rule_38`, passing with `drawn_angle_every_film`.
- **Needs Sam:** which size, 1, 2 or 3 (sheet notes/learn/body-kit/burnham-sizes.jpg, `flatprop.py`; 1 is set in `CAST['burnham']`: torso longer, wider and deeper, legs shorter, head 9% smaller). His pick gives every flat person's proportions; nothing past it (the other six, body shapes) before it.
- **Seen, not mended:** the paper look nibbles the thin line of some pocket flaps on dark cloth into a squiggle.
- **Next on his Y:** the other six flat: Badenoch (open collar, plaits), Farage, Thor (cape, armour), Harry and Ron (robes), The Patriot (stand collar, badges). `_side_clothes`, `_collar`, `_arm` draw only the suit so far; each garment needs its side drawing. Then stage 5.
- **Not yet flat (learn first, stage 6):** a fast spin, a stagger and a stumble (arms jump between drawings: `track` measured in chat 3), rising from a chair facing us, arms folded or to the face, props in a hand.
- **Read:** guides/job-packs.md "A tool job"; this page; the MAP of blocks_flat.py; blocks_wear.py's DESIGN.
- **Open rule requests:** none
- **For Claude:** `blocks_flat.track(who, F, cam, view)` then `person(Sheet, G)`; view= holds one drawing; draw with notes/learn/body-kit: `flat.py still|at OUT ...`, `flatclip.py OUT.jpg shot:picture ...` (single pictures) or `OUT.mp4`, `flatsheet.py OUT.jpg`; they write to /tmp/bk (make it first). People `blocks_body.SEVEN`.

## Sam's words (the brief)
- **23 Dec, on the flat Burnham's clip and sheet: "Torso may be a tad too small now? There's a puppet-like feel to the proportions"**
- 23 Dec: "Farage's lines look strange when his head is turned, but otherwise this is a big improvement. What I suggest you do is work your way down the body after this. Necks, shoulders,
  torso, arms legs feet etc. Keep the hands circles. Then through our kits, body shapes, sitting, running etc. The aim is to produce a comprehensive human body kit that reflects these
  5.6 changes. Genuinely very good work on the faces."
- **23 Dec, answering "are you happy with these seven, so the body shapes can start?": "Y however the kits need to be built according to the 2D nature of the house style"**
- 23 Dec: "I would like this work to end with a prompt I can give to Dumbsday V2 that will redo the drawing designs in that film to reflect your new suite of face, body and animation improvements"
- 23 Dec: "Please also open another chat once you're done with this suite of improvements to run your new capabilities over our House of Commons build. Apply it to all aspects of the build,
  setting, characters, animation."
- 23 Dec: "I forgot to add The Patriot to our list of characters you need to test on as he's a recurring character"
- Also 23 Dec, all done and answered in that chat: "See if you can blend your improvements to facial recognition into the existing art style some more" (the house finish); "Tell me how you achieved the better
  movement/animation" (answered); "please use the new HBO Ron and Harry as that's the one we will likely parody in the future" (both are the HBO pair).
- 23 Dec, answered at the start of the same chat: "Please give me a plain words update on the work accomplished overnight and what differences I should see in our future films as a result".
- Sam, 23 Dec (typed in chat 1, during stages 1 to 4): **"Please remember that there are at least six body types per sex that need adapting, plus the distinction between children and adults"**
- Sam, 23 Dec: "1. 1 / Y to all expect stretching when falling, falling might have to be its own build chat, keep a note of this as a reserve job to research it and analyse how we can do it to best quality. Don't worry about the birthday as well, that was just a test so I could see your capabilities."
- The look (23 Dec): "However, we have started to slip away from our house art style as a result" (settled by the house finish); the "Filmcow" style: "more deadpan, a little flatter, but still detailed enough to identify individuals"; never "AI generated" detailing.

- Sam, 23 Dec (to The Patriot Christmas Special's chat 1, on three practice clips that used this kit's people): **"The clips are good! But remember we use 2D over 3D unless when a shot absolutely demands it, and the characters you've shown are 3D. And also we use circle hands at this time"**. Asked by that chat whether to pause this kit until it shows him a flat 2D version, 23 Dec: **"Y, please make sure all new kits follow the house style as its prime directive"**. Stage 4b is that flat 2D version: nothing past it is built until his Y to it.

## Fixed for the whole job
- **The house finish everywhere:** thin even line, one flat colour a shape, few folds and only where they say something, paper look; no shine, blush or modelling. No realistic 3D body (Sam, 25 Nov).
- **Hands are plain circles**, with props laid over them. This replaces the trial's fingers (Sam's Y of 22 Dec): a point, a fist or a grip is told by the arm, the pose and the prop.
- **Practise on:** Andy Burnham, Kemi Badenoch, Nigel Farage, Thor, the HBO series' Harry Potter and Ron (two children: their own proportions, not small men), **and The Patriot** (Sam, 23 Dec: a recurring character).
  The Patriot is ours, designed by hand, with no photos: his design is kept, not reinvented. Trace his approved head (references/faces/patriot/pick), balaclava, jacket, badges and poppy from the Patriots films
  (catalogue, "The Patriot in the house look"), bare-faced and masked, then test him at every stage with the six. His head is the FIRST thing chat 1 draws: he has no new-style head yet.
- New films only. Finished films draw from their bookmarks and must not change.

- **Falling is NOT in this job** (Sam, 23 Dec): reserve job R24. No stretched or squashed bodies anywhere.

## The stages (rough cost, % of a week)
| # | stage | done when | cost | status |
|---|---|---|---|---|
| 1 | Neck and shoulders: the new heads on the new body as one drawing; collars; the neck following a turn, nod and tilt | The Patriot's head drawn the new way beside his approved one; then all seven turn right round and nod with no step at the nape or jaw corner (seen side on at 60 to 90 degrees), no gap at the collar | 1 | done, waits for Sam's Y |
| 2 | Torso: chest, waist and hips that turn against each other and bend; suit, shirt and tie, Thor's armour, school uniform | beside real photos; the approved suit, shirt and tie (kit catalogue, 17 Dec) no worse | 1 | done, waits for Sam's Y |
| 3 | Arms and circle hands: shoulder, elbow, sleeve, cuff; holding, pointing, resting, folded, touching the face | props held through held3d's grips; the trial's moves still read with circles (laugh, stagger and point above all) | 1 | done, waits for Sam's Y |
| 4 | Legs and feet: trousers, skirt, shoes, planted feet, knees that bend the right way | stand, walk and turn with no sliding foot. **Then the sheet and clip to Sam** | 1 | done, waits for Sam's Y |
| 4b | **The switch to 2D** (Sam, 23 Dec). A person is flat drawings, front, side and back, with the passed faces, collars, clothes and circle hands; limbs are flat shapes jointed in the picture; a turn goes from one drawing to the next. The recorded movements give timing, weight and planted feet only. Reuse today's flat people (guides/figure-rig.md) wherever they already do it. Burnham first | Burnham flat, standing, walking, sitting and pointing, beside the solid one and beside a passed film's flat person, reads as 2D at phone size; Sam's Y; then the other six | 1.5 | Burnham drawn, waits for Sam's Y; then the other six |
| 5 | (Drawn flat, front, side and back: 4b.) Body shapes, by the words people files use now (`source/bodyshape.py` ORDER; Sam, 23 Dec: at least six a sex). **Men 7:** slim, average, athletic, jacked, stocky, heavy, older. **Women 8:** slim, hourglass, straight, athletic, jacked, pear, full, heavy. **Children apart from adults:** about 5, 8, 11 and 15, boy and girl, each with a child's own proportions (bigger head, shorter legs, narrow shoulders, no waist), never a small adult. Every garment in blocks_wear must fit every shape | each shape, dressed in each garment, front, three-quarter, side and back, beside a real reference and recognisable by outline alone | 1.5 | |
| 6 | (All in 2D: 4b.) Through our kits, one row each: standing and gestures, walk, run, sit (chair, bench, desk, car), lie, lean, kneel, crouch, stumble and recover, get up, climb, carry, fight, dance, crowds; gowns, capes, coats, hats, glasses | the new drawing beside the approved old one, no worse in any view; every old kit in guides/kit-catalogue.md "People" listed as replaced, kept or not yet | 3 to 4 | |
| 7 | One front door: people files and the film template draw the new people for new films with nothing extra to set; kit tests; catalogue and guides | a new film made from the template uses it; finished films' test frames unchanged | 1 | |
| 8 | The two endings below | the prompt sent to Sam in the chat; the Commons chat open | .2 | |
Total about 10 to 12%. The full kit check runs once, at the end of stage 7 (`--work-done "body-kit"`).
Known faults to clear on the way: tiny nibs at the sideburns front on (1);
an arm flips in one drawing of the spin, his arms stay out too long in the shove (3 and 6).

## Ending 1: the prompt for Dumbsday V2 (finish it with the kit's real commands, then send it to Sam as text to paste)
Must say, in this order: what is locked (V2's script, takes, shots, lengths, cameras, framings, what happens; the original film's files never touched); merge the main line first; redraw all ten
heroes' faces in the house finish from their traced photos (Thor's trace exists: references/faces/hemsworth; heroes, so no caricature push; Mystique, Nightcrawler, Beast and Cyclops need their skin, fur and visor
as shapes over the traced face), their bodies, builds and costumes on the new body, circle hands, Doom's body and cloak, and every move and reaction with the new weight and timing; the seven points and
their detectors must still pass; one sheet of all ten beside today's for Sam's Y BEFORE the animatic; then the animatic, reporting at 25, 50 and 75%; no final without his Y; finish with --no-signoff.

## Ending 2: the House of Commons chat (open it with create_session, Opus, high, once stages 1 to 7 are done)
All aspects: **setting** (commons_set: the house finish on the room: one flat colour a shape, even lines, nothing over-detailed, the twelve cameras and Sam's passed sizes kept), **characters** (the eight front benchers, the PM, the Leader
of the Opposition, the Speaker and gown, the backbench crowd: new faces and bodies), **animation** (rising, leaning on the box, jeering, order papers, sitting down, the Speaker). Reads notes/commons.md and
notes/commons/construction-plan.md. Sam's 25 notes there still hold: glasses never stretch or slip, the gown stays behind the chair's arm, the PM leans on a real box. Ends with the test scene through all twelve cameras, before beside after.

## Notes
| # | Sam's note (his words) | Fixed how | Should have caught | Given before |
|---|---|---|---|---|
| 1 | "Farage's lines look strange when his head is turned" (23 Dec) | in the tool, for everyone (blocks_face): `lay` (a wrinkle keeps its drawn length on the near side and rides a smooth curve; they had stretched back towards the ear), `nose_line` (the far edge of the nose is one pen line; it had broken into dashes), `crosses` (front and side hair lines no longer cross in Xs). Looked at on all six at 18 and 38 degrees, Farage also at 60, 90 and to the left, and Farage and Kemi through a whole turn | I looked at the turned heads small, on the six-person sheet; the crossing hair lines I had seen and only listed | no |
| 2 | (chat 1's own list, no note of Sam's) five faults in close-up | in the tools, for everyone. Kemi's neck line: dark dots of the neck were taken for hair and pulled forward (`layer` hairy, `footless`). Collar and knot: real pieces, not paint (`blocks_wear._collars` leaf, knot). Thor's red sliver: one neckline height back and front (`armour`). Balaclava nape: the head's wool runs into the neck (`_neck`). Side-on eye: opens to half its width as the head turns (`side_eye`) | close-ups at every angle, `look.py` | no |
| 3 | (found by chat 2, looking enlarged) | bumpy far cheek smoothed (`_surface`); jaw, nape and behind the ear one curve each (`solids`); plaits never run over one another (`crosses`); a cape lies on the drawn back, not a rod in the chest (`Loose._back`); the slide ruler `blocks_moves.check` now takes the ball or heel that stays put, along the floor only (it had called a foot rocking on its heel a slide; a planted drift of 1 cm a picture still reads .24) ; an elbow or knee bent square no longer pinches (`tube` limb=True); no scalp shows through hair from above (`solids`); `at.py` shows single pictures of a move enlarged | the same: first seen only in the finished clip, so look at `at.py` pictures of every move BEFORE rendering a clip | no |
| 4 | "the kits need to be built according to the 2D nature of the house style" (23 Dec) | in the tool: `blocks_flat` draws every person as flat drawings, always square on; rule 38's check now reads this kit and refuses a solid body without a named reason. Burnham sent, the other six wait for Sam's Y | rule 38 was not named in this job's notes, and its checks read only the old kit's people, so a solid body passed unseen; I sent the sheet and clip without telling Sam that the bodies are solid underneath. Stage 4b must make rule 38's check read this kit too | yes: Patriot Christmas the same day, and Huang-derful |
| 5 | "Torso may be a tad too small now? There's a puppet-like feel to the proportions" (23 Dec) | in the tool: a person's `long` (trunk), `deep` (side on), `wide`, legs, arms and head size; collar to hips was 28% of his height against 39% in the finished films (guides/figure-rig.md 2), shoulders 1.16 heads against 1.64. Three sizes sent; his pick waits | the sheet put him beside finished films but I compared line and colour, not measures: every new person is now measured against the figure guide (`flatprop.py` meas) before Sam sees them | no |
