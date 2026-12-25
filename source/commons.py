#!/usr/bin/env python3
"""The House of Commons test scene: a film from its words, like any other (story/commons-people.txt, commons-places.txt, commons-plan.txt; the words: tops of source/film_plan.py, places.py and places_chamber.py).

    python3 source/film_plan.py faults commons       what cannot be drawn as written, before anything is drawn
    python3 source/commons.py stills OUT_DIR T [T ...] | check | final OUT.mp4 --small
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film_plan                 # noqa: E402

film_plan.film(globals(), 'commons')

if __name__ == '__main__':
    main()                       # noqa: F821  (film_plan gave it)
