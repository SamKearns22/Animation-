# This Again…: Tehran in the morning (shot 2) and the desert with the MOAB (shot 3) (2 Jan 2027)

Done. Both are drawn from Sam's own photos ("References as checklists" in notes/this-again.md): two for Tehran, and "Explosion over desert", which Sam sent into this chat on 2 Jan.

## For the film
- **How to call them:** places `tehran` (view `tehran`) and `desert` (view `desert`) in story/this_again-places.txt; each is one line that paints the whole picture. `start` is the second on the film's clock when the shot begins (now 5.5 and 13): move it with the cut and everything in the shot moves with it. Cameras are still.
- **Shot 2's times** (the shot's own seconds, source/places_tehran.py): bombs land at 1.5, 3, 4.5, 5.25, 6, 6.75; drivers begin to brake at 2.5. To shift them, before the first drawing: `places_tehran.plan([1.5, 3, ...], brake=2.5)`. It is made for up to 9 s (`SECS`).
- **The missiles** (asked for by the main chat, 2 Jan): each of the six is seen falling for .8 s before it lands, 52 to 66 dots long, bigger than life, with a thin trail that goes within .9 s (`FALL`, `STAY`). The third comes from the right, clear of the smoke; the fifth goes behind the far smoke just before it lands.
- **Shot 3's times** (source/places_desert.py): the bomb lands at 1.5 (`places_desert.plan(1.5)`); the light is at our feet 1 s later; the dust sets off .7 s after the hit and is still short of us at 7.5.
- **The bushes** (a stranger saw nests, 2 Jan): lit, each has a bright top edge only, a dark side down to the sand, twigs that start in the sand, and its shadow falling towards us.
- **Sounds to lay, if wanted:** each bomb's landing, tyres at 2.5; the desert is silent until the flash.
- **Cost of a drawing:** about 0.3 s for Tehran, 0.5 s for the desert, before the paper.
- **Traffic for any film:** source/traffic.py (its first lines say how).
- **Pictures and clips:** notes/this-again-pics/tehran.jpg, desert.jpg (full size); tehran-small.mp4, desert-small.mp4 (7.5 s each, small, silent).

## Sam's notes on the animatic (2 Jan), both done
- **"Shot 3: please add a shadowy installation in the distance that is consumed by the explosion."** `installation()` in source/places_desert.py: a big dome and a small one, halls, a stack with a red lamp, a watchtower, a radar mast, a fence, a few lit windows, all near-black on the first light, about 500 dots wide. Black against the flash, then the fire runs out through it from the middle and it is gone by .95 s after the hit. Our own design, bigger than life. I found no usable ground photo of a real site (only views from space), so it is drawn from what such sites are described as having, not from one photo.
- **"The buildings in Tehran have a lot of rudimentary cuboids on top of them: they should become something more tangible."** `class Roof` in source/places_tehran.py, from eight photos of real Tehran roofs: louvred coolers on legs with a curved duct, standing and lying water tanks, stair huts with a door and a tin roof, dishes, flue pipes, T-shaped cowls, fan units, washing lines, aerials, railings. Any film can use it.

## Round 2, Sam in this chat (2 Jan, 11:25): "Can you make the desert explosion scene more of a showstopper scene?"
Done inside the locked camera, length and hit time (1.5). All times below are after the hit, so they move with it:
- the cloud is about half as big again and nearly fills the width; its crowns and foot stay white (his brief), its folds go gold, orange, dark red
- .12 s: a pale shock ring crosses the sky and shoves the thin clouds; from .24 s three flat steps of firelight stand behind the cloud
- .3 to .7 s: the site's own stores burst as it goes; 1.1 and 2.2 s: two white rings open round the cap and the neck
- .1 to 3.1 s: seven burning pieces fly out on arcs with black smoke; the nearest lands on the right at 3.0 s (a good place for a thud) and burns on
- .95 to 2.7 s: the blast's front races over the sand and passes under us (a good place for a boom); bushes are flattened as it passes; grit and twigs fly by until the end
- the dust wall is higher, its top edge lit by the fire

## Round 3, Sam in this chat (2 Jan): "The black buildings need to disappear behind the explosion graphic rather than vanishing when it touches them, or alternatively visibly break apart and disintegrate"
Both are done. Why the first version failed: each building was taken away on a clock (`gone`), not by the fire, and its broken halves shrank to nothing. Now `edge_of_fire` is the one front everything asks: `surge` draws it, lumpy like the cap, IN FRONT of the site, and `installation` breaks a building up (`rubble`, 15-dot pieces) only where that front has reached. The last building goes about .9 s after the hit; the last pieces are down by 2.1 s. The burning wreckage now comes out from behind the cloud (`OUT`). Camera, length and times unchanged.

**Passed by Sam, 2 Jan: "Y, send it for animatic 3"** (the version at f4b9a7a; the main chat has been told). Change nothing in shot 3 without a new note from him.

## Choices made
- The towers fall away from the avenue, so nothing comes down on the cars. No people anywhere, and nobody seen in the cars.
- The Milad Tower stands far off on the left, so it reads as Tehran. The mountains are fainter than the beat sheet's words, as in Sam's first photo, but still snowy.
- The glass tower's sign band is blank (a real bank's name in the photo). The photo's small tower in front of the desert fire is left out.
- The flash is hard-edged shapes with the whole sky paler for four drawings, not a white page.

## What they cannot do
- The cameras cannot move or turn: each picture is made for its one view. A zoom only enlarges the page.
- Cars drive straight and brake; they do not turn, swerve or crash.
- Shop boards have no words.

## Checks
Shadows: none jumps in either clip. Line 1.4 to 1.7 dots, our films 1.1 to 1.7. Looked at the whole of both clips at two pictures a second, and at full size.

## For Claude
No open questions. Charts of Sam's photos: references/this-again/tehran-positions.png, desert-positions.png.

## My mistake (2 Jan)
My first save (4bc2419, 09:08) put five press photos on GitHub from source/data/this-again-refs: git did not ignore that folder, though the shared page said it did, and I added everything without looking. The main chat took them out at 09:12 (a0046cd) and the folder is ignored now (fcbb02c). They can still be reached in the project's history. Taking them out of that means rewriting the main line, which would break the other chats while they work: Sam said no, 2 Jan (main chat): the history stays as it is. Closed; do not ask again.
