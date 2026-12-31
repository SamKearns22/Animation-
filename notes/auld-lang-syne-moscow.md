# Auld Lang Syne: Putin and Kim Jong Un on the Kremlin balcony over Red Square (31 Dec)

**State:** pictures done (31 Dec): `notes/auld-lang-syne-pics/moscow-group.jpg` (the clink), `notes/auld-lang-syne-pics/moscow-parade.jpg` (from behind, the parade). **The clip is done:** `animations/parts/auld-moscow.mp4` (small, 127 drawings, 10.5833 s, no subtitles).

**Sam's words:** "Putin and Kim Jong-un clicking champagne glasses over the Red Square from the Kremlin on a balcony"; "showstopper scene of celebrations over red square, troops tanks and mobile missile launchers parading through the square below and fireworks above" (31 Dec).

## For the film
- **Two shots, 127 drawings** (`story/auld_moscow-plan.txt`, `source/auld_moscow.py`). 1 (0 to 4.93): over the parade, drawing back to the two backs at the parapet, a glass each. 2 (4.93 to 10.5833): round on their faces, singing; the clink lands on "cup" at 7.75 s (15.58 s of the joined film).
- **What moves in shot 1:** blocks of troops marching to the right, a step to a beat; tanks and missile launchers, wheels turning; more blocks marking time; flags; a crowd waving; fireworks (`source/fireworks.py`); snow.
- **For the sound, if wanted (none is laid):** the clink at 7.75 s; the fireworks' bangs: `fireworks.bangs(0, 4.93, seed=4, every=.3, x=0, low=62, high=118, across=92, big=30)`.
- **The singers:** both sing in shot 2; in shot 1 we see only their backs, so the song runs on over it (`voice: over`).
- **They change sides at the cut** (Putin on the left from behind, on the right from the front): that is where they really are when the camera goes round to the other side. The plan's checker flags it; left so on purpose.
- **Can do:** `red square parade` works in any view of place `moscow` that looks out over the square; `holds: R champagne` for anybody (a hand held out past the shoulder tips the glass to meet another). `FROM_PLAN.elbows` in `source/auld_moscow.py` keeps the elbow hanging under a raised glass.
- **Can't do:** no side views of either man; the parade goes to the right only.
- **Time:** the small clip takes about 2 minutes in all.
- **Put right in shared tools on the way (31 Dec):** `source/places.py`: the fireworks froze as soon as the camera held still (Python 3.13 hid that they read the time). `source/film_plan.py`: a drawing was used twice when nobody stirred, so moving scenery hitched; a set piece that moves by itself now says `moves=True` (fireworks, falling snow, the parade).
- **Left for whoever renders full size:** the clipping check says "not sendable" with 6 lines, all read as false alarms (31 Dec): the men stand ON the balcony's floor, the parade ON the square, snow falls in front. No critique was run; no sound effects are laid.
- Photos: references/red-square (07 to 11 are the parade). The champagne glass is drawn without its own photo (both free photo libraries were limiting requests); its size is a real flute's, .065 x .25 m.

## Plan extras (rules 24, 26, 28, 100): one row per person, set, prop, pose and move in the brief
| thing, build or risky move | KNOWN (where) or NEW | real size; drawn at (props) | why (3D? parts the camera sees) | stage |
|---|---|---|---|---|
| champagne held | NEW prop, drawn in blocks_auld_moscow.champagne | champagne; 1x | flat; front and back | built |
