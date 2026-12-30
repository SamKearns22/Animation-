#!/usr/bin/env python3
"""MAP  Keyboard Karen's three sounds (Sam's Y, 29 Dec), made here and timed from the plan: flies round the dead cat, the big car's engine, one big comic thud on the BLAM.
  flies(s, seed) ..... three flies: wings at 180 to 240 beats a second, each coming near, going off, stopping and starting
  car(s, away) ....... a big engine and its tyres; away(t) is how many metres off it is, so it swells and sinks and its note bends as it goes by
  thud() ............. a cartoon thud: a slap, a deep falling boom with enough middle to be heard on a phone, a short rattle
  burning(s) ......... a fire a long way off: a low uneven roar and a few crackles
  bed(F) ............. all of them on the film's own times, one track; with the missile coming down (first_strike_sound.whoosh). Its blast is Sam's own recording, `sound: explosion` in the plan
    python3 source/karen_sound.py test OUT.wav       flies 3 s, the car going by 4 s, the thud
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from first_strike_sound import SR, T, band, edges, fit, lay, low, wander, whoosh, write          # noqa: E402


def flies(s, seed=5):
    n = int(s * SR)
    out = np.zeros(n)
    for i in range(3):
        r = np.random.default_rng(seed + i)
        f = r.uniform(178, 236) * wander(n, r, 7, .05) * wander(n, r, 2.2, .07)
        ph = np.cumsum(f) / SR
        x = 2 * (ph % 1) - 1 + .5 * np.sin(4 * np.pi * ph) + .10 * r.standard_normal(n)
        near = np.clip(wander(n, r, 2.6, 1.) - .55, 0, None) ** 1.3                       # near and far, now and then not at all
        out += band(x, 170, 4200) * near * r.uniform(.6, 1.)
    return edges(fit(out, .5), .08, .15)


def car(s, away, seed=2):
    r = np.random.default_rng(seed)
    t = T(s)
    n = len(t)
    d = np.maximum(np.array([away(q) for q in t[::480]]), 1.2)
    d = np.interp(t, t[::480], d)
    d = np.convolve(np.pad(d, 2400, mode='edge'), np.ones(4801) / 4801, 'valid')[:n]
    bend = 1 - np.clip(np.gradient(d, 1 / SR), -30, 30) / 340
    f = 74 * bend * wander(n, r, 3, .02)
    ph = np.cumsum(f) / SR
    x = sum(a * np.sin(2 * np.pi * k * ph + r.uniform(0, 6)) for k, a in ((1, .9), (1.5, .35), (2, .8), (3, .55), (4, .42), (5, .22), (6, .25), (8, .14)))
    x = np.tanh(1.5 * x * (1 + .25 * np.sin(np.pi * ph)))
    tyres = band(r.standard_normal(n), 380, 1900) * .55
    k = np.clip((d - 4) / 40, 0, 1)
    y = x + tyres * bend
    y = y * (1 - k) + low(y, 700) * k
    return edges(fit(y * (3.2 / (d + 2.)) ** 1.15, .8), .10, .5)


def thud(seed=1):
    r = np.random.default_rng(seed)
    t = T(.9)
    f = 46 + 150 * np.exp(-t / .045)
    boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .16)
    mid = sum(g * np.sin(2 * np.pi * np.cumsum(q + 1.2 * q * np.exp(-t / .03)) / SR) * np.exp(-t / e) for q, g, e in ((215, 1., .13), (330, .6, .09), (520, .35, .06)))      # what a phone's speaker can play of it
    slap = band(r.standard_normal(len(t)), 700, 5200) * np.exp(-t / .018)
    rattle = band(r.standard_normal(len(t)), 260, 1500) * np.exp(-((t - .13) / .035) ** 2) * .30
    return edges(fit(np.tanh(1.1 * boom + 1.7 * mid + 1.1 * slap + 1.6 * rattle), .95), .0005, .2)


def burning(s, seed=8):
    r = np.random.default_rng(seed)
    n = int(s * SR)
    roar = low(r.standard_normal(n), 300) * wander(n, r, 3.5, .5) * 1.6
    snaps = np.zeros(n)
    for at in np.sort(r.uniform(0, s, int(s * 7))):
        lay(snaps, band(r.standard_normal(900), 900, 4200) * np.exp(-np.arange(900) / 130.) * r.uniform(.15, .8), at)
    return edges(fit(roar + .5 * snaps, .5), .8, .4)


def bed(F):
    out = np.zeros(int((F.dur + .3) * SR))
    S = {s['name']: s for s in F.D['shots']}
    five, six, eight = S['5'], S['6'], S['8']
    up = F.when('"this"', five['n'], five)
    lay(out, flies(five['t1'] - up + .02), up, .30)
    a, b = six['t0'] + .9, F.when('"stop"', S['7']['n'], S['7'])

    def away(name, sg):
        def at(q):
            s = F.shot(q)
            m = F.rolled(s, 'the car', q)
            return 30. if m is None else abs(m[1]) - 2.5 * sg
        return at
    lay(out, car(b - a + .05, lambda q: away('in', 1)(a + q)), a, .32)
    lay(out, thud(), b, .85)
    c = b + .55                                                                               # it goes off as the burst clears
    lay(out, car(eight['t1'] - c, lambda q: away('out', 1)(min(c + q, eight['t1'] - .01))), c, .26)
    for n in ('9', '10', '11', '13', '14'):                                                      # part two: the flies are still with the cat, under the words
        lay(out, flies(S[n]['t1'] - S[n]['t0'], 5 + int(n)), S[n]['t0'], .13)
    strike = next(r for r in S['11']['changes'] if r['thing'] == 'the strike')
    from places_gaza import LANDS
    hit = strike['t0'] + LANDS
    lay(out, whoosh(.95, np.random.default_rng(3)), hit - .95, .34)
    lay(out, burning(F.dur - hit - .6), hit + .6, .11)
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'keyboard-karen-fx.wav')
    write(p, np.clip(out, -.98, .98))
    return p


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'test':
        gap = np.zeros(int(.4 * SR))
        write(sys.argv[2], np.concatenate([flies(3.) * .5, gap, car(4., lambda q: abs(30 - 18 * q) + 1.5) * .7, gap, thud()]))
    else:
        print(__doc__)
