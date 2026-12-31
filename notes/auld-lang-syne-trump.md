# Auld Lang Syne: Trump, Hegseth and the ghost in the Oval Office

**Where it stands (31 Dec, afternoon, Sam's other account): finished, both files on the main line.**
- Picture: `notes/auld-lang-syne-pics/trump-group.jpg`. Small clip: `animations/parts/auld-trump.mp4`, 94 frames at 12 a second (7.8333 s). No full-size render (Sam's rule: not until he says yes to the joined film).
- The shot (`story/auld_trump-plan.txt`): one still camera, view `oval party`. Trump on the left holds the medal out (to 1.3 s), swings it on its ribbon, furthest over on every beat, catches it at his chest at 6.35 s and holds it up to be read; the ghost between them looks from one to the other and puts a hand on his heart; Hegseth's rocket chases his plane and hits it on "dear". All three sing.
- To draw it again: `python3 source/auld_trump.py final source/data/auld_trump-small.mp4 --small --nostamp` (about 3 minutes).
- **Trap:** the ghost's fire needs the film's time: one line in `source/blocks_people.py` (Actor.at) gives it to anybody whose entry says `clock`. Keep it in any merge, or the flames stand still.
- **Trap:** the ghost is see-through, so whatever stands behind his chest shows in it. The US flag now stands at -1.80 m: at -0.62 its point stuck up out of Trump's hair in this view.
- **Trap:** the medal swings to the left edge of the picture and the plane comes near the right one: move nobody outwards or the camera nearer without looking at 2.83 s and 2.12 s.
- Beat: the swing goes by .7083 s from the shot's start, so the shot must start on a beat of the song (it does: 28.34 s).

## For the film
- People: the three blocks of `story/auld_trump-people.txt`. Place: `oval office` in `story/auld_trump-places.txt`; `sky day` on the `oval room` line gives daylight.
- Seen working: mouths moving with words, arms folded, on hips, clasped, a hand on the chest; flames moving; shadows steady; the clipping check clean on the two full-size moments (3 pictures each).
- `sways` and `joyful` work on Trump and the ghost. Not tried: arms linked with a neighbour. No blind name test was done on the two new heads.
- Seconds a picture, full size: about 10 (wide), 23 (waist).

## Choices made without asking
- Night outside the windows (New Year's Eve). The ghost is 87% solid: at 76% his face could not be read. His skeleton was left out (the brief: only if quick). The carpet's eagle is faded so that it stays quiet under the captions.
- Photos: whitehouse.gov, CNBC Africa, NPR, The Fulcrum, OPB, The New York Times and Sam's own Midterminal ones; each `who.txt` says which.
