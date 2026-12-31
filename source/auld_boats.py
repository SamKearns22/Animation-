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

film_plan.film(globals(), 'auld_boats')
import blocks_auld_boats as AB    # noqa: E402

JUMP = dict(patriot=(.75, -.14, 2.12, .50), gangbig=(1.2, -.28, 1.38, .50), gangfit=(1.5, .04, 1.38, .50))      # s he springs; how far across, away and up from his mark he stood: on the side of their own rib
AB.sat_sway(FROM_PLAN)            # noqa: F821  whoever is sat sways from the seat up, with everybody else
AB.jumps(FROM_PLAN, JUMP)         # noqa: F821  across from the rib
AB.starts(FROM_PLAN, dict(patriot=[(3.5, .07, .6), (4.75, .09, .7)], dina=[(3.54, .035, .8), (4.79, .045, .9)]))      # noqa: F821  he goes for him, stops short; the man flinches
AB.lunges(FROM_PLAN, {'patriot': (8.4167, 8.72, -.11)})      # noqa: F821  into the hug
AB.no_shadows(FROM_PLAN)          # noqa: F821
AB.rock(FROM_PLAN, {w: q[0] + .6 for w, q in JUMP.items()})      # noqa: F821  she dips under each of them
extra = AB.round_shoulders(FROM_PLAN)      # noqa: F821  `A hand L: on B`: his arm round B's shoulders
AB.held(FROM_PLAN, arms=[('dina', 'L', 'patriot', 'hug', 9.70)],      # noqa: F821  his arm comes round The Patriot's back
        hands=[('patriot', 'dina', .19, -.03, 'hug', 8.72, .2), ('dina', 'patriot', -.09, -.15, 'hug', 9.75, .3), ('dina', 'patriot', -.20, -.03, 'joy', 0, .01)])

if __name__ == '__main__':
    main()                       # noqa: F821  (film_plan gave it)
