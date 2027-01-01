#!/usr/bin/env python3
"""MAP  blocks_fond: two people who look at each other with love (Sam's Y, 1 Jan, to practising it on a grey head from photos of real people).

  This is the FOREHEAD TO FOREHEAD pose (Sam, 1 Jan: "a nice 'forehead to forehead' loving pose but it isn't quite looking eye to eye"). Two people looking INTO each other's eyes is not built yet: notes/fond-look.md.
  fond(F, a, b, t0, t1=None, both=True, turn=..., bow=..., tip=...) ... `a` stands left of `b` in the picture. From t0 the eyes go, then the heads come right round to each other, then the chests; the heads bow and tip together;
                         the lids come down over smiling eyes. To t1 (None: the end), then back. own={who: dict(smile=1.2)}: more of something for a face that shows little of it (Trump's thin mouth looked flat at .55).
                         both=False: only `a` looks (say swap=True for only `b`).

What the photos showed (parents with their newborns; source/photofind.py "baby|newborn mother|father ..."), and what a stranger who was not told the feeling said of it:
  - the whole FACE goes to the other, 50 to 60 degrees round, the eyes straight ahead in it. A face towards us with the eyes sliding sideways is how "sly" is drawn: called smug or sly three times out of three
  - the lids come DOWN, nearly shut, the lower lid up. Wide eyes are fear: the film's own version was called "nervous, wide-eyed"
  - the head bows and tips to the other. A level head with half-shut eyes was still "sizing him up"
  - the inner brows a little up, and a SMALL closed smile
  With all four: "shy, tender, about to nuzzle or kiss", sure of it. Leave one out and it slips back towards sly.
On full figures in the test space a second stranger said: "lean heads together, eyes closing ... tender, nearly romantic".
They must stand near: heads a hand's breadth apart. That is the plan's job (`at`)."""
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
