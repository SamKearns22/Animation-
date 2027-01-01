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

film_plan.film(globals(), 'auld_trump')
import blocks_epstein as _E          # noqa: E402
extra = _E.hold_both(FROM_PLAN)      # noqa: F821  the ghost's arms round both men: `epstein hand L: on B` goes behind B to the far shoulder

_was, FOND, FOR = FROM_PLAN.frame, 4.6, .45      # noqa: F821
LOOK = dict(trump=(1., 0.), epstein=(-1., -14.))         # which way each turns (+ is to the right of the picture) and tips. Trump does not tip: tipped, his turned head shows a bigger bump at the jaw
# Sam, 31 Dec, 16:48: "Their side turn faces look really horrible and out of proportion." The turn had been a head shake pushed to 24, twice its limit, which stretched the near cheek: a turn is `head_turn`, never a big `shake`.
EYES = dict(trump=(.16, -.14), epstein=(-.16, .14))       # the HEADS have turned, so the eyes look nearly straight ahead: at .56 they slid into the corners, and a stranger called both men sly (1 Jan)


def _fond(s, w, mk, t, plain_=False):
    """The one loving look (Sam, 31 Dec, 16:03: "Trump and Epstein to lovingly look at each other at the same moment"): both faces come round to each other together and stay.
    The plan's own `turns` hardly shows on a head drawn from the front, and it has no word for a tip."""
    f, *q = _was(s, w, mk, t, plain_)
    if w in LOOK and not plain_ and t > FOND:
        u = min(1., (t - FOND) / FOR)
        u = u * u * (3 - 2 * u)
        turn, tip = LOOK[w]
        f = dict(f, tilt=float(f.get('tilt') or 0.) + tip * u)
        if f.get('head_part'):                                  # blocks_hold.turns has the head (1 Jan): eyes, then head, then shoulders
            f['shake'] = 0.
        elif u < .5:                                            # into the turn: the front head slides a little (never past 9: a head shake's own limit is 12)
            f['shake'] = 18. * turn * u
        else:                                                   # then the kit's measured three-quarter head, easing round to its full turn
            f.update(head_turn=turn, shake=-10. * turn * (1 - u))
        x, y = f['ex']['look']
        f['ex'] = dict(f['ex'], look=(x + (EYES[w][0] - x) * u, y + (EYES[w][1] - y) * u))
    return (f, *q)


FROM_PLAN.frame = _fond              # noqa: F821
import blocks_hold                   # noqa: E402
blocks_hold.turns(FROM_PLAN, dict(trump=[(4.6, .8)], epstein=[(4.6, -.8, -.3)]))      # noqa: F821  the body comes round after the head: a look with only the eyes in it reads as sly

if __name__ == '__main__':
    main()                       # noqa: F821  (film_plan gave it)
