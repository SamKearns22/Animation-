# This Again…: shot 5 (Tel Aviv's interceptors) and shot 7 (the Middle East from very high up), 2 Jan 2027: DONE

## For the film
Both are places in story/this_again-places.txt, each one line, already drawing its whole shot. Cameras still.

| shot | view | its clock | files |
|---|---|---|---|
| 5 | `view: telaviv` | `start 29.5` in its line = the film second the shot begins: **move it with the cut** | source/places_telaviv.py |
| 7 | `view: mideast` | `start 47.5`, the same | source/places_mideast.py, source/mideast_map.json |

- Tested through places.py at the film's own size (2160 x 3840); not yet inside a film plan (the plan was still the template). Under 0.1 s a drawing, plus the paper.
- **Shot 5 runs 0 to about 7 s.** All is under way at the first drawing. Main hits, seconds: .75, 1.5, **2.25 (the big one)**, 3, 3.375 / 3.56 / 3.75 (three side by side), 4.125, 4.5, 4.875, 5.25, 5.625; after the cut, 6.19, 6.56, 7.125. Most sit on a beat (.375 s), 3.56 on a half beat.
  Four interceptors meet nothing and go off in a small burst of their own (1.24, 1.99, 3.49, 4.95), off the beat. To change a hit: its third number in `RAID`, in beats.
- **Shot 7 runs 0 to about 9.5 s.** In the air: 3 on the first drawing, 8 at 3 s, 37 at 6 s, 76 at 9 s; 176 launched in all. Launches and landings sit on beats; from about 3 s some spread up to .14 s round them. To change the build: `PER_BEAT`.
- Red arcs are Iran's, white ones Israel's and the US bases' (Kuwait, Bahrain, Qatar, UAE). No words, no flags.

## Pictures (notes/this-again-pics/)
shot5-tel-aviv.jpg (4.6 s in), shot7-middle-east.jpg (8.6 s in), and small silent practice clips shot5-tel-aviv-small.mp4 (6 s), shot7-middle-east-small.mp4 (9 s).

## What I chose
- Shot 5 is laid out point by point from the written list of Sam's photo (chart: references/this-again/telaviv-positions.png), plus sun panels and white tanks on the roofs, which are Tel Aviv's own. No sea: there is none in his photo.
- "Twirling": some lines lean in waves, some curl into little loops, one makes a wide loop, two hook over and run off right.
- Shot 7 shows the curve of the world at the top, so the arcs rise off the map. It stays flat shapes; the coasts and borders are true.
- The dawn on the map is the real one for 03:45 world time, 2 January: sun up in Dubai, rising in Tehran, Tel Aviv dark. It matches shots 2 to 6.

## What it cannot do
- No camera move was tried. The film's zoom works by enlarging the finished picture, so a push beyond about 1.3 would soften it.
- **"The whole map is arcs" is true of the belt from Israel to Iran and the Gulf, not of Arabia's south:** nobody fires there, so it stays clear.
- No sound made.
- The fires and bursts on the map are far bigger than life, so they read on a phone.

## Mended on the way
- source/practice.py: a second practice clip kept pictures from the one before (the map clip had six seconds of Tel Aviv in it), or died with `KeyError`. Every clip now starts with no kept pictures.
- Sam's photo and the news photo are not in the project (it is public); references/props.txt points at plain charts instead.
