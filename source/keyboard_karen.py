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

film_plan.film(globals(), 'keyboard_karen')

_F = FROM_PLAN                                   # noqa: F821


def _when(s, shot):
    q = next(q for q in _F.D['shots'] if q['name'] == shot)
    return _F.when(s, q['n'], q)


def extra(t):
    """What the plan has no words for: the dead cat and its flies (shot 5), the live cat (6), the BLAM (7 into 8)."""
    import karen_bits as KB
    return KB.extra(_F, _when, t)


def _effects():
    """Flies, the engine and one comic thud (Sam's Y, 29 Dec), made on the plan's own times and laid in as one file."""
    import audiokit
    import filmkit
    import karen_sound
    path = karen_sound.bed(_F)
    _F.D['sounds'].append(dict(file='source/data/keyboard-karen-fx.wav', at=f'{filmkit.onset(audiokit.load(path), _F.sr):.4f}', gain=1., n=0))      # its own second 0 on the film's


_effects()

BOARD_BEATS = {'1': [('"suffering"', _when('"suffering"', '1') + .3)],
               '3': [('the empty desert', _when('line 2 end +1.0', '3'))],
               '5': [('the cat', _when('"dead"', '5') + .45)],
               '6': [('its fright', _when('"Range" -0.35', '6')), ('the whip round', _when('"Range" -0.05', '6'))],
               '7': [('it does not slow', _when('"even"', '7'))],
               '8': [('BLAM', _when('"stop" +0.4', '8')), ('it drives off', _when('"mention"', '8'))],
               '10': [('her hands go up', _when('line 9 +0.6', '10'))],
               '11': [('the missile', _when('line 10 -1.55', '11')), ('it lands', _when('line 10 -1.1', '11')), ('black smoke', _when('"people"', '11'))],
               '13': [('her eyes roll', _when('line 12 +0.3', '13'))], '14': [('jerk', _when('line 13 +0.2', '14'))]}

if __name__ == '__main__':
    main()                       # noqa: F821  (film_plan gave it)
