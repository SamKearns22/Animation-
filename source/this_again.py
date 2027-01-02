#!/usr/bin/env python3
"""Satire-style film TEMPLATE: a film is its words (Sam, 23 Dec: house style first; cost cutting step I, 24 Dec). Nothing in this file changes but the name:

    python3 source/film_plan.py new NAME       makes source/NAME.py and the film's three text files from the template's
    story/NAME-people.txt   who they are (words: source/people.py)
    story/NAME-places.txt   where, in metres, and the cameras (words: source/places.py)
    story/NAME-plan.txt     the lines, the shots, and what everybody does (words: the top of source/film_plan.py)

film_plan reads them and joins the kit: flat people (blocks_people), sets (places), feelings, walks, hands on things, Sam's takes, subtitles, the kept drawings and progress lines of film_engine, the checks and audits.
Guide: guides/satire.md.

    python3 source/film_plan.py faults NAME          what cannot be drawn as written, by line number, before anything is drawn; how big each face will be
    python3 source/NAME.py cast OUT.png              the cast on one sheet: approve it before any animation
    python3 source/NAME.py stills OUT_DIR T [T ...]  stills at these times (seconds)
    python3 source/NAME.py check                     every check and the audit (also run by preflight.py)
    python3 source/NAME.py final OUT.mp4 [--small] [--redo SHOT,SHOT] [--span T0 T1] [--nostamp]
        --span: a clip of one moment (it carries a review stamp, the time and shot in the corner); --nostamp: no stamp, for a stretch to splice into a finished film (rule 47)

What the plan has no words for yet (a fight, a crowd, a car) goes below the film_plan.film line: extra(t) -> [(metres from the camera, draw(img), what tells one drawing from the next)].
A list a check reads (FAMOUS, ALLOWED_CONTACTS, PROP_SIZES ...) is set there too, when the film has something to put in it.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film_plan                 # noqa: E402

film_plan.film(globals(), 'this_again')

import blocks_hold               # noqa: E402
blocks_hold.turns(FROM_PLAN, dict(hegseth=[(-1., -.7, -.5)], trump=[(-1., .6, .25)]))      # noqa: F821  both men turned a little in (notes/this-again-oval-job.md)

# Sam, 2 Jan: "Place names like they do in films": (from s, to s, name). finish.py puts them on with the subtitles; none on the
# White House or the view from space.
PLACE_NAMES = [(6.25, 10.75, 'TEHRAN'), (13.75, 18.25, 'NORTHERN IRAN'), (21.25, 25.75, 'KUWAIT'), (30.25, 34.75, 'TEL-AVIV'), (36.25, 40.75, 'DUBAI')]
PIECE_FIX[2] = {1: .80, 2: 1.46}      # noqa: F821  his last line is quick: held for reading, "and blow stuff up." came .4 s after he began it; now it lands with his voice

if __name__ == '__main__':
    main()                       # noqa: F821  (film_plan gave it)
