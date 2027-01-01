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

film_plan.film(globals(), 'auld_blessed')
import blocks_auld_blessed      # noqa: E402

SLAPS = (4.0, 4.5, 5.08, 5.67, 6.25, 6.83)                                  # Brand's knee, as in the plan's `slapdown` times
import blocks_bend               # noqa: E402
blocks_bend.doubled(FROM_PLAN, 'brand', 3.42, SLAPS)                        # noqa: F821  (film_plan gave it)  facing us, as in the posted film: Sam's choice, 1 Jan

PUMPS = (3.0, 3.5, 4.0, 4.5, 5.08, 5.58, 6.08, 6.58)                        # Jesus's elbow, as in the plan's `wingdown` times
_puff = blocks_auld_blessed.puff(FROM_PLAN, 'jesus', PUMPS)                 # noqa: F821


def extra(t):
    """The air at Jesus's armpit on each pump."""
    return _puff(t)


if __name__ == '__main__':
    main()                       # noqa: F821  (film_plan gave it)
