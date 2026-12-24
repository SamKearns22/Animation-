#!/usr/bin/env python3
"""MAP  patriot_christmas_lines: every line's timing in ONE place (The Patriot Christmas Special). Every line is a take
(24 Dec: sounds/patriot-christmas; Santa is Sam, The Patriot his friend), played exactly as it was said. To retime a line, change its row here (`at`, `pace`, `words`: one start a word on its shot's own clock, or a take: `take` and
`heard`, each word's (start, end) in the take, laid from `at`); the mouths, the words on screen and the moves on a word all follow.

  LENGTH ................ each shot's length, seconds; SHOTS: (shot, start, end) on the film's clock, from it
  LINES ................. one row a line: shot, who, text, at (its first word, on the shot's clock), pace (seconds a syllable),
                          stress (the words his head and brows land on), words (given: each word's start)
  word(n, 'boats') ...... when a word of line n starts, on its shot's clock (k: which one, if it comes twice)
  ends(n) ............... when line n is over; on(n, t): it is being said
  mouth(n, t) ........... the mouth shape at t (None: shut); mouth_of(shot, who, t): whichever of their lines is running
  beat(n, t) ............ (tilt in degrees, nod) of a talking head: a new small tilt each phrase, a dip on each stressed word
  film_lines() .......... the rows on the film's clock, for the words on screen (subtitles.caption_at)
"""
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import mouths as MO                    # noqa: E402

COMMA, STOP = .17, .34                  # the breath after a comma, after a full stop
LENGTH = [('1', 5 + 2 / 3), ('2', 6.75), ('3', 10.75), ('4', 5.75), ('5', 5.25), ('6', 11 + 5 / 12), ('7', 14 + 5 / 12), ('8', 7.25), ('9', 5.25),
          ('10', 4.75), ('11', 3 + 11 / 12), ('12', 8.5 + 1 / 12)]          # all but 1 and 10 follow the takes
SHOTS = []
for _n, _l in LENGTH:
    _t = SHOTS[-1][2] if SHOTS else 0.0
    SHOTS.append((_n, round(_t, 4), round(_t + _l, 4)))
DUR = SHOTS[-1][2]
LATE = {'2': .3207}                     # shot 2 carries shot 1 straight on (no cut): its own clock is already here when it begins

LINES = [
    dict(shot='1', who='patriot', text='Out of the way. Move, traitor. This is important.', at=1.55, take='Patriot_Way',
         heard=[(0.55, 0.68), (0.69, 0.77), (0.78, 0.87), (0.88, 1.38), (1.46, 1.75), (1.8, 2.45), (2.57, 2.71), (2.72, 2.85), (2.86, 3.34)],
         stress=()),
    dict(shot='2', who='santa', text='And what would you like for Christmas, young man?', at=3.55, take='Santa_1',
         heard=[(1.53, 1.69), (1.7, 1.93), (1.94, 2.16), (2.17, 2.54), (2.56, 2.92), (2.95, 3.18), (3.2, 3.74), (3.79, 3.98), (4.0, 4.43)],
         stress=('Christmas,', 'man?')),
    dict(shot='3', who='patriot', text='I want you to stop the boats.', at=0.4, take='Patriot_Boats',
         heard=[(0.32, 0.45), (0.46, 0.7), (0.74, 1.2), (1.6, 1.68), (1.69, 1.97), (1.98, 2.08), (2.1, 2.66)],
         stress=('want', 'boats.')),
    dict(shot='3', who='santa', text='Erm, well, Christmas is about the spirit of giving and generosity.', at=3.34, take='Santa_2',
         heard=[(1.44, 1.98), (2.28, 2.84), (3.41, 4.29), (4.33, 4.48), (4.5, 4.85), (4.87, 5.0), (5.02, 5.55), (5.57, 5.82), (6.08, 6.48), (6.5, 6.76), (7.15, 8.4)],
         stress=('Erm,', 'giving', 'generosity.')),
    dict(shot='4', who='patriot', text='Christmas is about Christ being King and everything being white, look it up.', at=0.3, take='Patriot_Christ',
         heard=[(0.55, 1.13), (1.32, 1.42), (1.44, 1.72), (1.75, 2.12), (2.15, 2.42), (2.44, 2.66), (3.06, 3.16), (3.17, 3.44), (3.45, 3.66), (3.68, 4.07), (4.25, 4.37), (4.38, 4.49), (4.5, 4.74)],
         stress=('Christ', 'King', 'white,', 'up.')),
    dict(shot='5', who='santa', text='And have you been naughty or nice this year?', at=.30, take='Santa_5',
         heard=[(0.96, 1.21), (1.22, 1.43), (1.44, 1.6), (1.61, 1.78), (1.8, 2.62), (2.99, 3.13), (3.15, 3.79), (3.81, 4.05), (4.07, 4.52)],
         stress=('naughty', 'nice')),
    dict(shot='6', who='patriot', text="Well, I sparked out a few police officers in Portsmouth and I threw an empty bottle of Baileys at the missus before I came here so all in all I've been bloody excellent.", at=0.35, take='Patriot_Portsmouth',
         heard=[(0.95, 1.25), (1.3, 1.58), (1.6, 2.0), (2.02, 2.22), (2.24, 2.36), (2.38, 2.55), (2.56, 2.83), (2.84, 3.15), (3.16, 3.4), (3.42, 4.05), (4.6, 5.0), (5.02, 5.36), (5.44, 5.63), (5.64, 5.74), (5.75, 6.02), (6.05, 6.38), (6.39, 6.52), (6.54, 7.02), (7.03, 7.13), (7.14, 7.22), (7.23, 7.5), (7.52, 7.76), (7.77, 7.91), (7.93, 8.11), (8.13, 8.4), (8.87, 9.08), (9.09, 9.22), (9.23, 9.37), (9.38, 9.66), (9.97, 10.13), (10.14, 10.27), (10.28, 10.49), (10.5, 10.99)],
         stress=('Well,', 'officers', 'bottle', 'Baileys', 'missus', 'bloody', 'excellent.')),
    dict(shot='7', who='santa', text='Well, my boy. I am not sure it is within my power to smash the gangs.', at=.30, take='Santa_4',
         heard=[(1.05, 1.55), (1.62, 1.78), (1.8, 2.22), (2.74, 2.87), (2.88, 3.0), (3.02, 3.19), (3.21, 3.48), (3.5, 3.67), (3.69, 3.83), (3.85, 4.11), (4.12, 4.38), (4.42, 4.72), (4.74, 4.9), (4.95, 5.45), (5.47, 5.57), (5.59, 6.28)],
         stress=('boy.', 'sure', 'smash', 'gangs.')),
    dict(shot='7', who='patriot', text='Aww.', at=6.15, take='Patriot_Aww',
         heard=[(0.27, 1.12)],
         stress=()),
    dict(shot='7', who='santa', text='But perhaps this could bring a smile to your face.', at=7.45, take='Santa_3',
         heard=[(1.02, 1.28), (1.3, 2.05), (2.08, 2.66), (2.95, 3.1), (3.12, 3.28), (3.29, 3.36), (3.38, 3.98), (4.34, 4.48), (4.5, 4.7), (4.72, 5.42)],
         stress=('this', 'smile')),
    # shots 8 and 9 share the fabric's own clock (patriot_christmas_fabric), which starts at 0 with shot 8 and takes its moments from these rows
    dict(shot='8', who='patriot', text='Oh my god, traitor. Is this a brand new militant fascist balaclava?!', at=1.5, take='Patriot_Balaclava',
         heard=[(0.29, 0.41), (0.42, 0.6), (0.62, 0.9), (1.29, 1.72), (2.28, 2.35), (2.36, 2.49), (2.5, 2.6), (2.62, 2.88), (2.9, 3.3), (3.36, 3.86), (4.1, 4.53), (4.8, 5.68)],
         stress=()),
    dict(shot='9', who='patriot', text='It says dickhead on it.', at=3.08, take='Patriot_Dickhead',
         heard=[(0.2, 0.28), (0.29, 0.54), (0.58, 0.97), (0.99, 1.15), (1.17, 1.4)],
         stress=()),
    dict(shot='11', who='patriot', text='I love it. This is the best Christmas ever.', at=0.55, take='Patriot_Love',
         heard=[(0.19, 0.32), (0.33, 0.53), (0.54, 0.75), (1.04, 1.18), (1.19, 1.29), (1.3, 1.39), (1.41, 1.66), (1.68, 2.06), (2.08, 2.48)],
         stress=('love', 'best', 'ever.')),
    dict(shot='12', who='santa', text="Ho ho ho! I'm glad you like it, little boy.", at=.45, take='Santa_6',
         heard=[(0.72, 1.12), (1.17, 1.52), (1.55, 2.05), (2.59, 2.9), (2.93, 3.26), (3.28, 3.53), (3.55, 3.87), (3.89, 4.13), (4.15, 4.46), (4.5, 4.98)],
         stress=('glad', 'boy.')),
    dict(shot='12', who='santa', text='Now, get the fuck off of my lap.', sub='Now, get the f*** off of my lap.', at=5.69, take='Santa_6',
         heard=[(5.96, 6.24), (6.26, 6.42), (6.44, 6.53), (6.55, 7.02), (7.04, 7.26), (7.28, 7.39), (7.4, 7.57), (7.58, 8.03)],
         stress=('Now,', 'fuck', 'lap.')),      # a cut in to him first (note 21); his new words (note 31)
]


def _lay(ln):
    """Each word's (start, end) on the shot's clock."""
    ws = ln['text'].split()
    if ln.get('take'):                                       # his own recording: every word where he said it, as long as he held it
        assert len(ws) == len(ln['heard']), ln['text']
        off = ln['at'] - ln['heard'][0][0]
        return [(a + off, b + off) for a, b in ln['heard']]
    if ln.get('words'):
        st = ln['words']
        return [(a, min(b, a + .22 * MO._syllables(w) + .10)) for w, a, b in zip(ws, st, st[1:] + [ln['end']])]
    t, out = ln['at'], []
    for w in ws:
        d = ln.get('slow', {}).get(w) or ln['pace'] * MO._syllables(w)
        out.append((t, t + d))
        t += d + ln.get('wait', {}).get(w, STOP if w[-1] in '.!?' else COMMA if w[-1] == ',' else 0.0)
    return out


for _i, _ln in enumerate(LINES):
    _ln['n'], _ln['laid'] = _i, _lay(_ln)
    _ln['start0'], _ln['end0'] = _ln['laid'][0][0], _ln['laid'][-1][1]
    _ln['shapes'] = [s for w, (a, b) in zip(_ln['text'].split(), _ln['laid']) for s in MO.track(w, [(a, b)])]


def line(shot, who=None, k=0):
    """The number of the k-th line of a shot (by who)."""
    return [ln['n'] for ln in LINES if ln['shot'] == shot and who in (None, ln['who'])][k]


def word(n, w, k=0):
    ws = [re.sub(r'\W', '', v).lower() for v in LINES[n]['text'].split()]
    return LINES[n]['laid'][[i for i, v in enumerate(ws) if v == w.lower()][k]][0]


def ends(n):
    return LINES[n]['end0']


def on(n, t):
    return LINES[n]['start0'] <= t < LINES[n]['end0']


def mouth(n, t):
    s = next((s for a, b, s in LINES[n]['shapes'] if a <= t < b), None)
    return None if s in (None, 'rest') else 'v:' + s


def mouth_of(shot, who, t):
    for ln in LINES:
        if ln['shot'] == shot and ln['who'] == who:
            m = mouth(ln['n'], t)
            if m:
                return m
    return None


def beat(n, t, size=1.0):
    ln = LINES[n]
    ws = ln['text'].split()
    heads = [0] + [i + 1 for i, w in enumerate(ws[:-1]) if w[-1] in ',.!?']
    if len(ws) > 12:                                        # a long run of words turns once more in its middle
        heads = sorted(set(heads + [i for i in range(6, len(ws) - 2, 6) if all(abs(i - h) > 3 for h in heads)]))
    tilt, was = 0.0, 0.0
    for q, i in enumerate(heads):
        to = (2.6, -2.0, 1.4, -2.8)[(q + n) % 4]
        u = max(0.0, min(1.0, (t - ln['laid'][i][0]) / .28))
        tilt, was = was + (to - was) * u * u * (3 - 2 * u), to if u >= 1 else was
        if u < 1:
            break
    u = max(0.0, min(1.0, (t - ln['end0'] - .15) / .4))
    tilt *= 1 - u * u * (3 - 2 * u)
    nod = 0.0
    for w, (a, _) in zip(ws, ln['laid']):
        if w in ln.get('stress', ()):
            q = (t - a + .06) / .48                         # down on the word, back up over the next
            if 0 < q < 1:
                nod = max(nod, math.sin(math.pi * q ** .7))
    return tilt * size, 1.5 * nod * size


def film_lines():
    at = {s: a for s, a, _ in SHOTS}
    out = []
    for ln in LINES:
        o = at[ln['shot']] - LATE.get(ln['shot'], 0.0)
        out.append(dict(n=ln['n'], who=ln['who'], text=ln['text'], start=o + ln['start0'], end=o + ln['end0'], _dur=ln['end0'] - ln['start0'],
                        take=ln.get('take'), heard=ln.get('heard'),
                        words=[(o + a, o + b) for a, b in ln['laid']], **({'sub': ln['sub']} if 'sub' in ln else {})))
    return out


if __name__ == '__main__':
    for ln in LINES:
        print(f"{ln['shot']:>3} {ln['who']:8} {ln['start0']:5.2f}-{ln['end0']:5.2f}  {ln['text'][:70]}")
    print('length', DUR)
