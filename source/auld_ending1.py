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

film_plan.film(globals(), 'auld_ending1')
import blocks_auld_ending1 as crowd          # noqa: E402

FROM_PLAN.elbows = {'andy': {'L': 0.}, 'kemi': {'R': 0.}}      # noqa: F821  a raised glass: the elbow hangs under it
crowd.lean_glasses()


SHRUG = dict(andy=(4.95, 5.95), kemi=(5.05, 6.05))        # shoulders up, held a moment, down
JOLT = (.72, 1.45)                             # both startle as they see each other (Sam, 31 Dec: "The startled look didn't read ... Try the startled again")
_frame = FROM_PLAN.frame                      # noqa: F821


def _shrugging(s, w, mk, t, plain_=False):
    """Their frame, with the shoulders lifted while they shrug (the plan's `arms: R shrug` opens the free hand)."""
    f, *rest = _frame(s, w, mk, t, plain_)
    if f.get('ex', {}).get('look'):                                  # eyes on each other, the pupils still well inside the lids
        x, y = f['ex']['look']
        far = .34 if .6 < t < 1.4 else .58                              # startled: the white shows all round
        f['ex']['look'] = (max(-far, min(far, x)), y)
    if JOLT[0] < t < JOLT[1]:                                         # they start: a little hop, shoulders up round the ears, then down
        u = (t - JOLT[0]) / (JOLT[1] - JOLT[0])
        up = min(1., u / .18) * min(1., (1 - u) / .55)
        f['shrug'] = {sd: .06 * up for sd in 'LR'}
        r = [float(v) for v in f['root']]
        r[1] += .045 * max(0., 1 - abs(u - .2) / .2)
        f['root'] = r
    a, b = SHRUG[w]
    if a < t < b:
        u = min(1., (t - a) / .25, (b - t) / .3)
        f['shrug'] = {sd: .07 * u * u * (3 - 2 * u) for sd in 'LR'}
    return (f, *rest)


FROM_PLAN.frame = _shrugging                  # noqa: F821


def extra(t):
    """The New Year crowd round the two of them."""
    return crowd.crowd(FROM_PLAN, t)          # noqa: F821


if __name__ == '__main__':
    main()                       # noqa: F821  (film_plan gave it)
