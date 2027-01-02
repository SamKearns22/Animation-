#!/usr/bin/env python3
"""MAP  blocks_fond: two people who love each other, two poses for any film.

  fond(F, a, b, t0, t1=None, ...) ......... FOREHEAD TO FOREHEAD (Sam, 1 Jan: "a nice 'forehead to forehead' loving pose"): heads come round, bow and tip together, lids nearly shut. They do NOT look at each other: nobody could, with the eyes shut.
  eye_to_eye(F, a, b, t0, t1=None, ...) ... EYE TO EYE (passed by Sam, 2 Jan): both heads right round, drawn side on, eyes open, each looking exactly into the other's eye.
In both `a` stands left of `b` in the picture, and the plan puts them near each other (`at`).

EYE TO EYE
  From t0 the eyes slide to the other, then the head comes round and the shoulders after it; to t1 (None: the end), then back. Bodies facing us or side on, as the plan has them.
  The aim is not written by anybody: on every drawing the tool finds both irises where they are drawn (blocks_flat.side_eye) and tips each head, then each eye, along the line between them. So a tall one looks down and a short one up by themselves,
  and it follows them if they move. It says `CANNOT` when it can't be done: one stands nearer to us than the other (there is no such line in a flat picture), too steep, `a` not on the left; `CHECK` when they stand far apart or their faces touch.
  own={who: dict(smile=.6)}: a face of somebody's own. both=False: only `a` looks (swap=True: only `b`).
  Why (Sam, 1 Jan: "it isn't quite looking eye to eye"): heads stopped half way round with straight eyes look past each other, whatever they feel. Head turn and eye turn together must come to the whole way. Ask of a test BOTH "where is each one looking" and "what does he feel".
  From photos of couples (source/photofind.py "looking|facing|staring|gazing each other"): faces in profile, eyes open and level, a hand's breadth or two between the noses, heads hardly tipped, a small smile.

FOREHEAD TO FOREHEAD
  From t0 the eyes go, then the heads come right round to each other, then the chests; the heads bow and tip together; the lids come down over smiling eyes. To t1, then back. own={who: dict(smile=1.2)}: more of something for a face that shows little of it
  (Trump's thin mouth looked flat at .55). both=False: only `a` (swap=True: only `b`).
What the photos showed (parents with their newborns), and what a stranger who was not told the feeling said of it:
  - the whole FACE goes to the other, 50 to 60 degrees round, the eyes straight ahead in it. A face towards us with the eyes sliding sideways is how "sly" is drawn: called smug or sly three times out of three
  - the lids come DOWN, nearly shut, the lower lid up. Wide eyes are fear: the film's own version was called "nervous, wide-eyed"
  - the head bows and tips to the other. A level head with half-shut eyes was still "sizing him up"
  - the inner brows a little up, and a SMALL closed smile
  With all four: "shy, tender, about to nuzzle or kiss", sure of it. Leave one out and it slips back towards sly.
On full figures in the test space a second stranger said: "lean heads together, eyes closing ... tender, nearly romantic".
They must stand near: heads a hand's breadth apart. That is the plan's job (`at`)."""
import math

import numpy as np

import blocks_body as B
import blocks_hold as BH

LOOK = dict(smile=.55, lids=.5, squint=.8, brow=.45, worry=.3, wide=0., jaw=0., frown=0., browL=0., browR=0., pucker=0.)


def fond(F, a, b, t0, t1=None, both=True, swap=False, turn=1.9, body=1., bow=14., tip=18., take=.45, own=None):
    who = {a: 1., b: -1.} if both else ({b: -1.} if swap else {a: 1.})
    BH.turns(F, {w: [(t0, g * turn, g * body)] + ([(t1, 0., 0.)] if t1 else []) for w, g in who.items()}, head=take, body=take + .15)
    frame = F.frame

    def frame_(s, w, mk, t, plain_=False):
        f, *q = frame(s, w, mk, t, plain_)
        if w in who and q[0] == 'front':
            u = BH.ease(t, t0 + .1, t0 + .1 + take) * (1 - (BH.ease(t, t1, t1 + take) if t1 else 0))
            if u > .01:
                ex = dict(f['ex'])
                x, y = ex.get('look', (0., 0.))
                for k, v in {**LOOK, **(own or {}).get(w, {})}.items():
                    was = ex.get(k, 1. if k == 'lids' else 0.)
                    ex[k] = was + (v - was) * u
                ex['look'] = (x * (1 - u), y + (.3 - y) * u)
                f = dict(f, ex=ex, tilt=float(f.get('tilt') or 0.) + who[w] * tip * u, bow=bow * u, shake=float(f.get('shake') or 0.) * (1 - u))
        return (f, *q)
    F.frame = frame_


# ------------------------------------------------------------------------------------------------ eye to eye
GAZE = dict(smile=1., lids=.85, squint=.25, brow=.7, worry=1.6, wide=0., jaw=0., frown=0., browL=0., browR=0., pucker=0.)
ROUND = 80.              # how far the head goes: the kit then draws it from the side
EYE = 9.                 # an eye looking up or down as far as it is drawn (`look` 1) stands for this many degrees: really 21, but so small a move was not seen (a stranger: "about nose height, not clearly up into the eyes")
REACH = 34.              # the steepest look up or down a head and its eyes can really do, degrees
LID = .55                # the lids go with the eye: down with a look down, up with a look up. Left alone, the one looking down stared and the one looking up looked sly
HEAD = .6, 13.           # the head's share of a look up or down, and the most it tips; the eyes do the rest


def aim(pa, pb):
    """{who: (the head's tip, look)} for two people of one picture (film_plan's: f, view, X, Y, m), a on the left, so that each iris lies on the other's line of sight; and how far down a looks, degrees, and the metres between their eyes.
    Tipping a head moves its eye, so it is worked out again until nothing moves."""
    import blocks_flat as FL
    import blocks_people as P
    G = {n: P.laid(p['who'], p['f'], p['view']) for n, p in (('a', pa), ('b', pb))}
    face, tip, look, down = dict(a=1, b=-1), dict(a=0., b=0.), dict(a=0., b=0.), 0.
    for _ in range(40):
        E = {}
        for n, p in (('a', pa), ('b', pb)):
            e = FL.side_eye(G[n], face[n], tip[n] * face[n], (0., look[n]))
            E[n] = np.array([p['X'] + e[0] / p['m'], p['Y'] - e[1] / p['m']])
        v = E['b'] - E['a']
        new = math.degrees(math.atan2(v[1], v[0]))                    # the page's y goes down
        if abs(new - down) < .01:
            break
        down += .5 * (new - down)                                     # half the way each time: close together, tipping a head moves its eye nearly as much as it turns the line, and whole steps swung to and fro and never settled
        for n, d in (('a', down), ('b', -down)):
            tip[n] = float(np.clip(d * HEAD[0], -HEAD[1], HEAD[1]))
            look[n] = float(np.clip((d - tip[n]) / EYE, -1., 1.))
    return {n: (tip[n], look[n]) for n in 'ab'}, down, float(np.hypot(*v)) * (pa['m'] + pb['m']) / 2, E


def eye_to_eye(F, a, b, t0, t1=None, both=True, swap=False, body=1., take=.42, own=None):
    import blocks_flat as FL
    import blocks_people as P
    who = {a: 1., b: -1.} if both else ({b: -1.} if swap else {a: 1.})
    swing = 1.7                                                      # as far as the three-quarter drawing goes well (46 degrees); then the side drawing takes over, a straight swap as every turn
    BH.turns(F, {w: [(t0 + .08, g * swing, g * body)] + ([(t1 + .12, 0., 0.)] if t1 else []) for w, g in who.items()}, head=take, body=take + .2)
    frame, state, said = F.frame, F.state, set()
    on = lambda t: t >= t0 + .08 + take * .55 and (not t1 or t < t1 + .12 + take * .4)

    def tell(kind, text):
        if text not in said:
            said.add(text)
            print(f'{kind}: eye to eye, {a} and {b}: {text}')

    def frame_(s, w, mk, t, plain_=False):
        f, *q = frame(s, w, mk, t, plain_)
        if w in who and t >= t0 and (not t1 or t < t1 + .6):
            u = BH.ease(t, t0, t0 + take) * (1 - (BH.ease(t, t1, t1 + take) if t1 else 0))
            ex = dict(f['ex'])
            x, y = ex.get('look', (0., 0.))
            for k, v in {**GAZE, **(own or {}).get(w, {})}.items():
                was = ex.get(k, 1. if k == 'lids' else 0.)
                ex[k] = was + (v - was) * u
            slide = .8 * BH.ease(t, t0 - .01, t0 + .12) * (1 - (BH.ease(t, t1 + .1, t1 + .3) if t1 else 0))      # the eyes go first
            ex['look'] = (x * (1 - u) + who[w] * slide * (q[0] == 'front' and not on(t)), y * (1 - u))
            f = dict(f, ex=ex, shake=float(f.get('shake') or 0.) * (1 - u))
            if on(t) and q[0] == 'front':
                f['R'] = np.array(f['R'])
                R = f['R'][B.B['head']]
                f['R'][B.B['head']] = B.Ry(who[w] * ROUND - FL._yaw(R)) @ R
        return (f, *q)

    def state_(t):
        st = state(t)
        them = {p['who']: p for p in st['people'] if p['who'] in (a, b)}
        if not on(t) or len(them) < 2:
            return st
        pa, pb = them[a], them[b]
        if abs(pa['d'] - pb['d']) > .12:
            return tell('CANNOT', f'one stands {abs(pa["d"] - pb["d"]):.2f} m nearer to us than the other, so no line joins their eyes in a flat picture: put both at one depth in the plan') or st
        if pa['X'] >= pb['X']:
            return tell('CANNOT', f'{a} must stand to the left of {b}') or st
        q, down, gap, _ = aim(pa, pb)
        if abs(down) > REACH:
            tell('CANNOT', f'{abs(down):.0f} degrees up and down between their eyes is more than a head and eyes can do ({REACH:.0f}): bring them level or further apart')
        if gap > .75:
            tell('CHECK', f'their eyes are {gap * 100:.0f} cm apart: it reads as talking, not as love (20 to 45 reads)')
        if gap < .12:
            tell('CHECK', f'their eyes are {gap * 100:.0f} cm apart: the noses touch or cross')
        for n, w in (('a', a), ('b', b)):
            if w in who:
                p, (tip, look) = them[w], q[n]
                G = P.laid(w, p['f'], p['view'])
                short = tip * who[w] - FL.head_roll(G)                  # his own small sway leans his head already: without this it is added to the aim, and the look lands a centimetre off the eye
                p['f'] = dict(p['f'], tilt=float(p['f'].get('tilt') or 0.) + short * G['face'], bow=0., ex={**p['f']['ex'], 'look': (0., look), 'lids': p['f']['ex'].get('lids', 1.) - LID * look})
        return st
    F.frame, F.state = frame_, state_
