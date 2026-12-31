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

film_plan.film(globals(), 'auld_hutt')


import math                      # noqa: E402

import numpy as np               # noqa: E402

import blocks_body as B          # noqa: E402
import blocks_speech as BS       # noqa: E402

JABS = (.10, .55, 1.00, 1.75, 2.20, 3.05, 3.50, 3.95, 4.75, 5.20, 5.65, 6.10)      # when Charles's finger lands
SHOUTS = 'A E A O A a E A O A E A rest A O E A a E A O E A rest A E O A E A a A O E A rest A E A O'.split()
NEAR, SH = 'LR', (.195, 1.32)           # the arm on Andrew's side of him, the other; where that shoulder is, metres from between his feet
for k_ in ('uarm', 'farm'):
    B.CAST['charles'][k_] *= .61
_frame = FROM_PLAN.frame         # noqa: F821


def tirade(t):
    """Charles telling his brother off: dict(mouth, reach of the jab 0 to 1, where the other hand is)."""
    hit = max([math.exp(-(t - j) / .16) for j in JABS if t >= j] + [max(0., 1 - (j - t) / .10) for j in JABS if t < j] or [0.])
    return SHOUTS[int(t / .25) % len(SHOUTS)], hit


def frame(s, w, mk, t, plain_=False):
    """film_plan's own frame, with what the plan has no words for: Charles's shouting mouth and flying arms, Irina's yawn."""
    f, view, back = _frame(s, w, mk, t, plain_)
    if w == 'charles' and not plain_:
        c, hit = tirade(t)
        ex = dict(f['ex'], say=BS.CUT.index(c) + 1, jaw=1.7 * BS.OPEN[c], wide=.7 * (c in 'AEa'), lip_up=.9 * (c in 'AEa'), brow=-.6, frown=2.4, lids=1.12, look=(.9, -.05))
        ex.pop('blink', None)
        # at Andrew's face, over the women's heads: the near arm out straight (it goes away from us, so it is drawn short), swung up and brought down on him at every jab
        g = math.radians(47 + 15 * (1 - hit))
        wave = .5 + .5 * math.sin(2 * math.pi * t / .9)
        near, far = NEAR
        f = dict(f, ex=ex, point={near: (SH[0] + math.cos(g), SH[1] + math.sin(g))}, glide='ahead',
                 arms={near: [('point', 1.)], far: [('hold', wave), ('open', 1 - wave)]})
    if w in ('magda', 'oksana', 'irina', 'petra', 'zoya') and not plain_:       # poised and bored, never cross: a smooth brow, heavy lids, the lips just closed
        ex = {q: v for q, v in f['ex'].items() if q not in ('frown', 'browL', 'browR', 'lip_up')}
        f = dict(f, ex=dict(ex, brow=.35, lids=.66, smile=-.12))
        if w in ('magda', 'petra'):                                          # eyes on the phone, scrolling: a small flick down now and then
            f['ex'].update(look=(-.35 if w == 'magda' else .35, .85 + .15 * math.sin(t * 7 + len(w))), lids=.60)
    if w == 'irina' and not plain_ and 3.15 <= t < 5.1:
        u = math.sin(math.pi * (t - 3.15) / 1.95)
        c = 'A' if u > .6 else 'a' if u > .25 else 'M'
        f = dict(f, ex=dict(f['ex'], say=BS.CUT.index(c) + 1, jaw=BS.OPEN[c] * (.6 + .6 * u), lids=1 - .95 * min(1., u * 1.5), brow=.8 * u))
    return f, view, back


FROM_PLAN.frame = frame          # noqa: F821


def sings(t):
    """Andrew's mouth, one shape held for each sound he sings: Should, auld, ac-quain-tance, be."""
    c = next((c for a, b, c in ((2.14, 2.82, 'U'), (2.86, 3.80, 'O'), (3.88, 4.28, 'a'), (4.28, 5.10, 'E'), (5.10, 5.55, 'a'), (5.64, 9., 'E')) if a <= t < b), None)
    return dict(say=BS.CUT.index(c) + 1, jaw=BS.OPEN[c]) if c else {}


def extra(t):
    """Andrew the Hutt on his platform, and the chains to the five women's cuffs."""
    import blocks_auld_hutt
    # Sam, 31 Dec: "Too many facial expressions too quickly on Andrew": one long wheeze into the blower before he sings, one gasp, then only his singing, one look held all through
    blocks_auld_hutt.ACTS[0] = dict(blows=[(.12, 1.62)])
    blocks_auld_hutt.LOOK[0] = lambda t: dict(look=(.1, .1), brow=.8, lids=.82, squint=.35, smile=.7)
    blocks_auld_hutt.SINGS[0] = sings
    return blocks_auld_hutt.extra(FROM_PLAN, t)          # noqa: F821


if __name__ == '__main__':
    main()                       # noqa: F821  (film_plan gave it)
