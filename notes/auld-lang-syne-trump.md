# Auld Lang Syne: Trump, Hegseth and the ghost in the Oval Office

**Where it stands (31 Dec, round two): Sam's 16:03 note is done; the new small clip, 102 drawings, 8.5 s, is `animations/parts/auld-trump.mp4`.**
- "I want Trump and Epstein to lovingly look at each other at the same moment.": at 4.6 s, on "cup of kindness", both heads turn to each other over .45 s, eyes meeting, mouths closed in soft smiles, held to the end. The two stop singing for it; Hegseth sings on, playing with his toys.
- Sam, 16:48: "Their side turn faces look really horrible and out of proportion." Why: the turn was a head shake (`shake`) pushed to 24, twice its limit of 12, which stretched the near cheek; it was only looked at small and passed as "good". Fixed 17:22: both now turn with the kit's measured three-quarter head over a body facing us (`head_turn` 1 or -1 in the frame, new in `source/blocks_flat.py`), checked beside photos; only 4.6 s to the end redrawn.
- **Trap: a turn is `head_turn`, never a big `shake`.** Trump does not tip his head: tipped, his jaw shows a bump. A nick of about 5 dots is left there at full size.
- How: `_fond` in `source/auld_trump.py` (LOOK: which way and how far each tips; EYES: where they look); the ghost's `loving` is in `references/faces/epstein/trace.py`.
- Full size, 1080 x 1920, no words on it: `animations/parts/auld-trump-full.mp4` (clipping check clean). Its Trump has bluer, wider eyes in the look than the small clip; the rest is the same.
- The older lines below that speak of 7.8333 s, 5.85 s and "my dear" are the first round.

**First round:** Where it stands (31 Dec, afternoon): Sam's notes of 14:32 and 14:55 are done; the picture and the clip are on the main line.**
- Picture: `notes/auld-lang-syne-pics/trump-group.jpg`. Our MidTerminal Trump beside this one at one size: `notes/auld-lang-syne-pics/trump-beside-midterminal.jpg`. Small clip: `animations/parts/auld-trump.mp4`, 94 drawings, 7.8333 s. No full-size render (not until Sam says yes to the joined film).
- The shot (`story/auld_trump-plan.txt`): one still camera, view `oval close`. The ghost in the middle, a little higher and further back, an arm round each man, his hand on each far shoulder; flames at his neck, on his shoulders and round everybody's legs. Trump sings to us, arms down, swaying; at 5.85 s he turns to the ghost and looks at him lovingly through "my dear" to the end; Hegseth's rocket chases his plane in front of his chest and hits it on "dear". All three sing.
- To draw it again: `python3 source/auld_trump.py final source/data/auld_trump-small.mp4 --small --nostamp` (about 4 minutes).

| Sam's note (31 Dec, 14:32) | what was done |
|---|---|
| "base its Trump more like our Trump from MidTerminal, just with the new kit" | Fixed: head traced again off MidTerminal's own drawing (12.0 s) on the kit's grid, same scale: long oval face, tall yellow dome, the pale lick of fringe, pale discs round narrow blue eyes, flat gold brows; his colours measured from that film; the suit buttoned with a narrow V, the tie hanging out over the button, no pockets, the pin on the left. His neck is shorter than there: the kit's shirt collar stands in front of it. Why the first one missed: it was traced from press photos only, though the brief said "the old films say WHO they are" |
| "Close up on the shot" | Fixed: faces 1.9 times as big (Trump's about 335 dots tall; 171 before). Three abreast in a tall picture cannot be nearer without cutting off the ghost's hands or the plane, so we see them down to their thighs, the words over their hips |
| "Epstein in the middle with his hands round them both" | Fixed: `epstein hand R: on trump`, `L: on hegseth` (`hold_both` in `source/blocks_epstein.py`). Added so that his fire shows close: flames behind his neck and shoulders |
| 14:55: "Remove the peace prize. Just have Trump look lovingly at Epstein once during the song." | Done. Lost: the medal, his catching it. Added: the look (`loving` in his trace; `_fond` in `source/auld_trump.py` brings his face round and tips his head, because the plan's `turns` hardly shows on a head seen from the front) |

- The toys fly in front of Hegseth's chest (`plays: toys near`).
- The medal is still in the kit (`plays: medal`, `source/blocks_trump.py`), used by nothing.
- **Trap:** the ghost's fire needs the film's time: one line in `source/blocks_people.py` (Actor.at) gives it to anybody whose entry says `clock`. Keep it in any merge, or the flames stand still.
- **Trap:** the ghost is see-through, so whatever stands behind his chest shows in it; both flags stand at 1.25 m either side.
- **Trap:** `joyful` lifts Trump's brows up under his fringe and he loses his MidTerminal look: use his own `glad` and `glad big`.
- **Trap:** the bunker's `round_shoulders` is for people in one line; here it put the ghost's hands on their chests, so he has `hold_both`.
- **The clip in the joined film is the one of 15:17, drawn before the last small move back** (Hegseth 3.15 m, the ghost 3.42): the clipping check flags Hegseth's sleeve 6 to 7 cm into Trump's there; nothing shows in the picture. The plan now has them further back (tested clean at 13 moments, never rendered whole): the full-size render will use it.
- **Trap:** the three stand at 2.95, 3.23 and 3.49 m on purpose: nearer than that to one another, Hegseth's sleeve sinks 6 to 8 cm into Trump's (the clipping check; it did not show in the picture).

## For the film
- People: the three blocks of `story/auld_trump-people.txt`. Place: `oval office` in `story/auld_trump-places.txt`; `sky day` on the `oval room` line gives daylight.
- Seen working: mouths moving with words, arms folded, on hips, clasped, a hand on the chest; flames moving; shadows steady; the clipping check clean on the two full-size moments (3 pictures each).
- `sways` and `joyful` work on Trump and the ghost. Not tried: arms linked with a neighbour. No blind name test was done on the two new heads.
- Seconds a picture, full size: about 10 (wide), 23 (waist).

## Choices made without asking
- Night outside the windows (New Year's Eve). The ghost is 87% solid: at 76% his face could not be read. His skeleton was left out (the brief: only if quick). The carpet's eagle is faded so that it stays quiet under the captions.
- Photos: whitehouse.gov, CNBC Africa, NPR, The Fulcrum, OPB, The New York Times and Sam's own Midterminal ones; each `who.txt` says which.
