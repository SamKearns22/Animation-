# Is 3D getting into our kits? (Sam, 24 Dec)

**His words:** "I swear he's also a 3D model from the front and not flat 2D." / "The beck and collar and face shape don't seem to match our usual kits." / "Was this not already the case? All our kits are based on flat 2D style except when 3D is demanded by a complex scene." /
"Okay well go through our kits and make sure that 3D isn't infiltrating our style without express need for an approved shot or situation (such as the car chase scene in Grand Theft Autism)" / "Are you 100% happy with our head/neck proportions?"

## What new films use (source/film_plan.py, blocks_people.py, places.py)
| piece | found | now |
|---|---|---|
| bodies, clothes, hands, seats, crowds, fights, dances | flat drawings; an unseen skeleton gives bone lengths and timing (told Sam 23 Dec) | no change |
| **heads from the side** | **the traced face wrapped round a hidden solid and turned; Sam was never told** | flat drawing: `source/blocks_side.py`, for everybody, the Patriot's balaclava too |
| **nods, front and back** | **the same solid tipped up to 14 degrees** | the drawn face slides (`blocks_face.Draw(slide=)`) |
| side neck and shirt collar | a slab of a neck, the collar flat on the shoulder | the neck comes from the person's own front neck (`FLAT['neck']` .84); the collar stands round it (`blocks_flat._side_collar`) |
| places and furniture | flat shapes placed in measured rooms and seen through a camera | no change |
| House of Commons room | a measured 3D room, painted flat; Sam's Y, 24 Dec | no change |

## Why nothing noticed
`flat2d` heard only one solid tool (blocks_body.draw). Every solid tool now reports to it as it draws (`flat2d.solid`): blocks_face when a head is turned, hair3d, bob3d, turnhead, hands3d, solid_seat, santa_hat, gta_cars. `lying.py` paints through others and is not wired.
`source/methods.py` still sent new films to 3D haircuts, heads, lying bodies: its rows now name the flat kit. Rule 97 (3D haircuts for new films) contradicts Statement Three: passed to the trim chat.

## Older films (finished, not redrawn)
Up to Patriot Christmas their people have 3D haircuts and heads that turn in 3D, from before Statement Three (23 Dec). Dumbsday V2: robots, hammer and rollercoaster are solid; Cyclops, Reed and Gambit side on.
Approved 3D: notes/solid-allowed.tsv.
