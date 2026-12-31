# Auld Lang Syne, part "ending1": Andy Burnham and Kemi Badenoch under the London Eye

## Where it stands (31 Dec)
- **Full size, with all of Sam's notes of 16:37 to 16:42:** `animations/parts/auld-ending1-full.mp4` (1080 x 1920); its small copy is `animations/parts/auld-ending1.mp4`.
- **Small clip:** `animations/parts/auld-ending1.mp4`, 123 drawings, 10.25 s, no subtitles. Again: `python3 source/auld_ending1.py final source/data/auld_ending1-small.mp4 --small --nostamp` (about 2.5 minutes; the crowd's cards about 1 minute more the first time, kept in out/).
- **What happens:** 0 to .75 they come in from both sides through the crowd; as they turn to us at .75 they are STARTLED (wide eyes, open mouth, a hop, a hand on the chest; the first startled look was too small and Sam forgot it was there: "The startled look didn't read ... Try the startled again"), scowling from 1.6 to 3.3; to 4.9 the scowls melt; 5.0 to 6.0 the shrug (shoulders, the free hand, brows); **the clink at 6.67 s** ("kindness"); from 7.9 the camera pulls back and up, still moving at the cut, the whole Eye in the picture.
- **Most of the crowd have their backs to us, watching the fireworks** (Sam, 31 Dec: "most of the crowd should face the other way to see the fireworks"); about one in seven has turned round.
- **Sam's words:** "Have them run into each other beneath the London eye amongst the crowds. They notice each other, scowl. Then they slowly break into a smile. They shrug and clink champagne glasses. We zoom out."

## For the film
- `source/auld_ending1.py`; `story/auld_ending1-plan.txt`, `-people.txt`, `-places.txt`; the Eye, Westminster and the bank `source/places_auld_ending1.py`; the crowd `source/blocks_auld_ending1.py`.
- **Heads:** the traced heads we had (references/faces/burnham, badenoch); new looks `scowl`, `thaw`, `ohwell`, `fond`, `beam`.
- **A crowd for any moving camera:** `blocks_auld_ending1.crowd(FROM_PLAN, t)`: each person a card at a place on the plan. Never run its first draw twice at once.
- **Traps:** `holds: champagne` needs blocks_auld_moscow loaded (`flat: greatcoat` does it). An open-mouthed look with no line becomes a speaking mouth: smile with the lips shut. Eyes at a neighbour roll out of the lids: held to .58 in auld_ending1.py.
- **Photos:** references/auld-ending1/eye-thames-night.jpg is the only one (the photo library was refusing requests): the Eye is from it; the clock tower and Westminster have no photo of their own, nor has the champagne glass.
- **Clipping check on the full size: ran on 41 frames, clean (31 Dec).**
- **Left:** `faults` calls the first 2.8 s "nobody speaks": that is the scene. No sound effects laid; the clink is at 6.67 s if one is wanted.

## Plan extras (rules 24, 26, 28, 100)
| thing, build or risky move | KNOWN (where) or NEW | real size; drawn at (props) | why (3D? parts the camera sees) | stage |
|---|---|---|---|---|
| champagne held | KNOWN, blocks_auld_moscow | .065 x .25 m; 1x | flat | drawn |
| London Eye, Westminster, the bank | NEW, places_auld_ending1 | Eye 135 m, tower 96 m; 1x | flat, square on | drawn |
| New Year crowd | NEW, blocks_auld_ending1 | - | flat cards, front and back | drawn |
