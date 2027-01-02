# This Again…: Tehran in the morning (shot 2) and the desert with the MOAB (shot 3) (2 Jan 2027)

Done. Both are drawn from Sam's own photos ("References as checklists" in notes/this-again.md): two for Tehran, and "Explosion over desert", which Sam sent into this chat on 2 Jan.

## For the film
- **How to call them:** places `tehran` (view `tehran`) and `desert` (view `desert`) in story/this_again-places.txt; each is one line that paints the whole picture. `start` is the second on the film's clock when the shot begins (now 5.5 and 13): move it with the cut and everything in the shot moves with it. Cameras are still.
- **Shot 2's times** (the shot's own seconds, source/places_tehran.py): bombs land at 1.5, 3, 4.5, 5.25, 6, 6.75; drivers begin to brake at 2.5. To shift them, before the first drawing: `places_tehran.plan([1.5, 3, ...], brake=2.5)`. It is made for up to 9 s (`SECS`).
- **The missiles** (asked for by the main chat, 2 Jan): each of the six is seen falling for .8 s before it lands, 52 to 66 dots long, bigger than life, with a thin trail that goes within .9 s (`FALL`, `STAY`). The third comes from the right, clear of the smoke; the fifth goes behind the far smoke just before it lands.
- **Shot 3's times** (source/places_desert.py): the bomb lands at 1.5 (`places_desert.plan(1.5)`); the light is at our feet 1 s later; the dust sets off .7 s after the hit and is still short of us at 7.5.
- **The bushes** (a stranger saw nests, 2 Jan): lit, each has a bright top edge only, a dark side down to the sand, twigs that start in the sand, and its shadow falling towards us.
- **Sounds to lay, if wanted:** each bomb's landing, tyres at 2.5; the desert is silent until the flash.
- **Cost of a drawing:** about 0.3 s for Tehran, 0.2 s for the desert, before the paper.
- **Traffic for any film:** source/traffic.py (its first lines say how).
- **Pictures and clips:** notes/this-again-pics/tehran.jpg, desert.jpg (full size); tehran-small.mp4, desert-small.mp4 (7.5 s each, small, silent).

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
