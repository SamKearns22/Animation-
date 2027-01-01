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
import blocks_face as BF          # noqa: E402
import film_plan                 # noqa: E402

_load = BF.load


def load(name, *a, **k):
    """The Patriot's eyes (and so his gang's, made from his head) a good deal more open: at phone size his feelings are all in the slot of the balaclava (Sam, 31 Dec: "active and expressive in line with other films")."""
    P = _load(name, *a, **k)
    if name == 'patriot':
        P['eyes'] = {s: dict(e, up=[(x, y * 1.5) for x, y in e['up']], lo=[(x, y * 1.35) for x, y in e['lo']], iris=(*e['iris'][:2], e['iris'][2] * 1.2)) for s, e in P['eyes'].items()}
    return P


BF.load = load

film_plan.film(globals(), 'auld_boats')
import blocks_auld_boats as AB    # noqa: E402
import blocks_hold as BH          # noqa: E402
import blocks_leap as BL          # noqa: E402

JUMP = dict(patriot=dict(t=.42, dx=-.10, dd=2.27, up=.50, lead='R', turn=.8), gangbig=dict(t=.80, dx=-.58, dd=1.33, up=.50, lead='L', turn=.8),      # when he springs; how far across, away and up from his mark he stood: on the side of their own rib
            gangfit=dict(t=1.05, dx=-.04, dd=1.33, up=.50, lead='both', turn=-.8))
AB.sat_sway(FROM_PLAN)            # noqa: F821  whoever is sat sways from the seat up, with everybody else
BL.leaps(FROM_PLAN, 'leap', JUMP)         # noqa: F821  across from the rib
AB.starts(FROM_PLAN, dict(patriot=[(3.0, .06, .4, 0.), (3.45, -.03, .4, .03), (3.95, .10, .5, 0.), (4.70, .12, .7, -.03)],      # noqa: F821  his fight pose: in and out, two blows that stop short; the man ducks; hugged, he is lifted off his feet
                          dina=[(3.99, .04, .6, -.03), (4.73, .06, 1.0, -.09), (9.0, 0., 1.0, .10)], dinf=[(13.4, 0., 1.0, .14), (15.3, 0., 1.0, .14)]))
AB.shrugs(FROM_PLAN, 'patriot', 7.0, 7.75)      # noqa: F821  "oh, go on then"
AB.hops(FROM_PLAN, 'joy', dict(gangbig=.13, gangold=.13, gangfit=.13))      # noqa: F821  up and down on the beat
AB.rocks(FROM_PLAN, [(('patriot', 'dina'), 9.7, 11.33, .045), (('gangshort', 'dinf'), 11.34, 16.95, .06), (('gangtall', 'dini'), 11.34, 16.95, -.06)])      # noqa: F821  rocking in the hug
AB.lunges(FROM_PLAN, {'patriot': (8.4167, 8.72, -.06), 'dina': (8.4167, 8.72, .16)})      # noqa: F821  he pulls him in
AB.lunges(FROM_PLAN, {'patriot': (11.3333, 11.80, .10), 'dina': (11.3333, 11.80, -.05)})      # noqa: F821  and round to his side
AB.no_shadows(FROM_PLAN)          # noqa: F821
AB.rock(FROM_PLAN, {w: q['t'] + .6 for w, q in JUMP.items()}, .075)      # noqa: F821  she dips under each of them
extra = AB.round_shoulders(FROM_PLAN)      # noqa: F821  `A hand L: on B`: his arm round B's shoulders
BH.hug(FROM_PLAN, 'patriot', 'dina', 8.42, 11.2, pats=(10.1, 10.55), late=1.1, bow=26.)      # noqa: F821  chest to chest, every arm whole, both hands on the back they hold
BH.hug(FROM_PLAN, 'gangshort', 'dinf', 11.3333, 99.)                      # noqa: F821
BH.hug(FROM_PLAN, 'dini', 'gangtall', 11.3333, 99.)                       # noqa: F821
BH.turns(FROM_PLAN, dict(patriot=[(-9., 1.), (11.3333, 0.)], dina=[(-9., -1.), (11.3333, 0.)]), lag=0.)      # noqa: F821  out of the hug they come round to us, not all in one drawing
BH.behind(FROM_PLAN, dict(dina=[('R', ('patriot',), 11.3333, 99.)]), reach=[('patriot', 'L', 11.3333, 99.)])      # noqa: F821  his own arm round The Patriot
BH.far_hand(FROM_PLAN, [('dina', 'R', 'patriot', 11.6, 99.)])      # noqa: F821
BH.clear_of_heads(FROM_PLAN, ('gangbig', 'gangfit', 'gangold'), ('face', 'hug', 'joy'))      # noqa: F821  no third arm behind The Patriot's head

if __name__ == '__main__':
    main()                       # noqa: F821  (film_plan gave it)
