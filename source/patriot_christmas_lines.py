#!/usr/bin/env python3
"""MAP  patriot_christmas_lines: every line's timing in ONE place (The Patriot Christmas Special). Stand-in times until Sam's
recordings: to retime a line, change its row here (`at`, `pace`, or `words`: one start a word, heard in the take, on its shot's
own clock); the mouths, the words on screen and the moves that land on a word all follow.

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
LENGTH = [('1', 5 + 2 / 3), ('2', 6.5 - 1 / 3), ('3', 7.75), ('4', 5.0), ('5', 3.75), ('6', 10.0), ('7', 12.0), ('8', 5.75), ('9', 5.25),
          ('10', 4.75), ('11', 4.75), ('12', 7.0)]
SHOTS = []
for _n, _l in LENGTH:
    _t = SHOTS[-1][2] if SHOTS else 0.0
    SHOTS.append((_n, round(_t, 4), round(_t + _l, 4)))
DUR = SHOTS[-1][2]
LATE = {'2': .3207}                     # shot 2 carries shot 1 straight on (no cut): its own clock is already here when it begins

LINES = [
    dict(shot='1', who='patriot', text='Out of the way. Move, traitors. This is important.', words=[.72, .84, .94, 1.08, 2.40, 2.80, 3.84, 3.98, 4.10], end=4.60),
    dict(shot='2', who='santa', text='And what would you like for Christmas, young man?', at=3.55, pace=.215, stress=('Christmas,', 'man?')),
    dict(shot='3', who='patriot', text='I want you to stop the boats.', at=.45, pace=.25, stress=('want', 'boats.')),
    dict(shot='3', who='santa', text='Erm, well, Christmas is about the spirit of giving and generosity.', at=2.95, pace=.19, stress=('Erm,', 'giving', 'generosity.')),
    dict(shot='4', who='patriot', text='Christmas is about Christ being King and everything being white, look it up.', at=.30, pace=.18, stress=('Christ', 'King', 'white,', 'up.')),
    dict(shot='5', who='santa', text='And have you been naughty or nice this year?', at=.30, pace=.20, stress=('naughty', 'nice')),
    dict(shot='6', who='patriot', text="Well, I sparked out a few police officers in Portsmouth and I threw an empty bottle of Baileys at the missus before I came here so all in all I've been bloody excellent.",
         at=.35, pace=.185, stress=('Well,', 'officers', 'bottle', 'Baileys', 'missus', 'bloody', 'excellent.')),
    dict(shot='7', who='santa', text='Well, my boy. I am not sure that it is within my power to smash the gangs.', at=.30, pace=.20, stress=('boy.', 'sure', 'smash', 'gangs.')),
    dict(shot='7', who='patriot', text='Aww.', at=5.55, pace=.75, stress=()),
    dict(shot='7', who='santa', text='But perhaps this would bring a smile to your face.', at=7.05, pace=.20, stress=('this', 'smile')),
    # shot 8 and 9: the fabric's own clock (patriot_christmas_fabric) starts at 0 with shot 8, so shot 9's words are its less 5.75
    dict(shot='8', who='patriot', text='Oh my god, traitor. Is this a brand new militant fascist balaclava?!',
         words=[1.50, 1.67, 1.83, 2.25, 2.92, 3.0, 3.1, 3.17, 3.42, 3.75, 4.08, 4.50], end=5.25),
    dict(shot='9', who='patriot', text='It says dickhead on it.', words=[3.08, 3.25, 3.58, 4.17, 4.29], end=4.50),
    dict(shot='11', who='patriot', text='I love it. This is the best Christmas ever.', at=.55, pace=.26, stress=('love', 'best', 'ever.')),
    dict(shot='12', who='santa', text='Ho ho ho! I am glad you like it, little boy.', at=.45, pace=.20, stress=('glad', 'boy.'), slow={'Ho': .30, 'ho': .30, 'ho!': .32}),
    dict(shot='12', who='santa', text='Now, get the fuck off of my lap.', sub='Now, get the f*** off of my lap.', at=4.40, pace=.20, stress=('Now,', 'fuck', 'lap.')),      # a cut in to him first (note 21); his new words (note 31)
]


def _lay(ln):
    """Each word's (start, end) on the shot's clock."""
    ws = ln['text'].split()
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
                        words=[(o + a, o + b) for a, b in ln['laid']], **({'sub': ln['sub']} if 'sub' in ln else {})))
    return out


if __name__ == '__main__':
    for ln in LINES:
        print(f"{ln['shot']:>3} {ln['who']:8} {ln['start0']:5.2f}-{ln['end0']:5.2f}  {ln['text'][:70]}")
    print('length', DUR)
