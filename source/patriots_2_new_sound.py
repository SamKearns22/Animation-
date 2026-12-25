#!/usr/bin/env python3
"""MAP  The Patriots 2, built again: every sound but the voices, made in code (chat 3, 25 Dec 2026). Only what the brief's line 26 names.

    python3 source/patriots_2_new_sound.py            makes source/audio/p2n-*.wav from the plan's own times (the keys come down when his fingers do); run again whenever the plan's times move

The plan places each one with a `sound:` line. keys_*: a jab a click | clink, thud, canroll, candrop | choke, gurgle: Sam's own takes, cleaned | engine, idle, slap, spray, gull | beep (one, at its pace), rattle | doors, wheels, steps | chatter
"""
import os
import sys

import numpy as np
from scipy.signal import butter, sosfilt, sosfiltfilt

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import audiokit as MA            # noqa: E402

SR = MA.SR
T = lambda s: np.arange(int(s * SR)) / SR                                                      # noqa: E731


def band(x, lo, hi, n=2):
    return sosfilt(butter(n, [lo, hi], 'band', fs=SR, output='sos'), x)


def low(x, f, n=2):
    return sosfilt(butter(n, f, 'low', fs=SR, output='sos'), x)


def ring(s, parts, r=None):
    """Something struck: (Hz, how loud, how fast it dies in seconds) for each of its own notes."""
    t = T(s)
    return sum(a * np.sin(2 * np.pi * f * t + (r.uniform(0, 6.28) if r else 0)) * np.exp(-t / d) for f, a, d in parts) * np.minimum(1, t / .0008)


def put(out, x, at, g=1.):
    i = int(at * SR)
    n = min(len(x), len(out) - i)
    if n > 0 and i >= 0:
        out[i:i + n] += g * x[:n]
    return out


def click(r):
    """One key of a cheap keyboard, jabbed: the finger's tap, the key's bottom, a smaller one as it comes up."""
    n = r.normal(0, 1, int(.05 * SR))
    t = T(.05)
    down = band(n, 1400, 5200) * np.exp(-t / .0045) + .9 * ring(.05, [(r.uniform(260, 330), .5, .010), (r.uniform(900, 1100), .22, .006)], r)
    up = band(r.normal(0, 1, len(t)), 2200, 6500) * np.exp(-t / .003)
    return put(put(np.zeros(int(.16 * SR)), down, 0), up, r.uniform(.065, .085), .28)


def tin(r, s=.35, f=1.):
    return ring(s, [(1180 * f, .5, .045), (2140 * f, .5, .05), (3320 * f, .35, .035), (4870 * f, .2, .02), (430 * f, .3, .02)], r) + .25 * band(r.normal(0, 1, int(s * SR)), 2500, 8000) * np.exp(-T(s) / .006)


def thud(r, f=62, s=.5):
    t = T(s)
    body = np.sin(2 * np.pi * (f * t + 14 * .03 * (1 - np.exp(-t / .03)))) * np.exp(-t / .10)
    return body + .5 * low(r.normal(0, 1, len(t)), 420) * np.exp(-t / .035)


def wood(r, s=.3, f=1.):
    return ring(s, [(210 * f, .7, .05), (365 * f, .5, .04), (610 * f, .35, .025), (980 * f, .2, .015)], r) + .3 * band(r.normal(0, 1, int(s * SR)), 500, 3000) * np.exp(-T(s) / .008)


def crash():
    r, o = np.random.default_rng(5), np.zeros(int(1.5 * SR))
    put(o, wood(r, .3, 1.1), 0, .7)
    put(o, thud(r, 58, .6), .05, 1.5)
    put(o, wood(r, .3, .85), .09, 1.)
    put(o, wood(r, .3, 1.25), .24, .55)
    put(o, wood(r, .3, 1.05), .36, .3)
    return put(o, wood(r, .3, 1.4), .43, .16)


def canroll(s=1.05):
    r, t = np.random.default_rng(8), T(s)
    v = np.linspace(1, .33, len(t))
    turn = 2 * np.pi * np.cumsum(v * 1.9) / SR
    n = r.normal(0, 1, len(t))
    x = (band(n, 700, 1500) + .8 * band(n, 2600, 4300)) * (.35 + .65 * (.5 + .5 * np.sin(turn * 2)) ** 2) * v
    for i in range(7):
        put(x, tin(r, .12, .8), .02 + i * .13 + r.uniform(0, .03), .10 * (1 - i / 9))
    return x * np.minimum(1, t / .03) * np.minimum(1, (s - t) / .02) * .5


def candrop():
    r, o = np.random.default_rng(9), np.zeros(int(1.1 * SR))
    for at, g, f in ((0, 1., .92), (.17, .5, 1.02), (.27, .3, .97), (.335, .18, 1.05), (.38, .1, 1.)):
        put(o, tin(r, .3, f), at, g)
    return o


def engine(s, f=27., bright=1., seed=1):
    """Two big diesels a little out of step, heard on deck: each firing a soft thump, never a hiss."""
    r, t = np.random.default_rng(seed), T(s)
    o = np.zeros(len(t))
    for k, g in ((1., 1.), (1.031, .8)):
        w = f * k * (1 + .012 * np.interp(t, np.arange(0, s + 1, .5), r.normal(0, 1, len(np.arange(0, s + 1, .5)))))
        ph = 2 * np.pi * np.cumsum(w) / SR
        o += g * sum(a * np.sin(h * ph + p) for h, a, p in ((1, .2, 0), (2, .5, .7), (3, .6, 2.), (4, .7, .3), (6, .5, 1.), (8, .2, 2.4), (11, .10 * bright, .9), (14, .07 * bright, 4.)))
    return low(o, 700) * .3 * np.minimum(1, t / .05) * np.minimum(1, (s - t) / .25)


def slap(seed=3, big=1.):
    """One wave against a hull: a dull knock, then water falling back."""
    r, t = np.random.default_rng(seed), T(1.1)
    n = r.normal(0, 1, len(t))
    return big * (.9 * thud(r, 70, 1.1) + 1.6 * band(n, 250, 1300) * np.exp(-((t - .06) / .05) ** 2) + .6 * band(r.normal(0, 1, len(t)), 700, 3200) * np.clip((t - .05) / .1, 0, 1) * np.exp(-t / .22))


def spray(seed=4):
    r, t = np.random.default_rng(seed), T(1.2)
    drops = np.zeros(len(t))
    for _ in range(140):
        at = .1 + r.exponential(.25)
        put(drops, ring(.02, [(r.uniform(1500, 4500), 1, .003)], r), min(at, 1.15), r.uniform(.05, .3))
    return .9 * band(r.normal(0, 1, len(t)), 900, 5200) * np.clip(t / .06, 0, 1) * np.exp(-t / .24) + drops


def gull():
    o = np.zeros(int(1.5 * SR))
    for at, s, f, g in ((0., .34, 1., 1.), (.42, .26, .97, .8), (.74, .22, .93, .6), (1.02, .2, .9, .4)):
        t = T(s)
        u = t / s
        w = 980 * f * (1 + .62 * np.sin(np.pi * u ** .6) - .12 * u)
        ph = 2 * np.pi * np.cumsum(w) / SR
        x = sum(a * np.sin(h * ph) for h, a in ((1, 1.), (2, .7), (3, .5), (4, .22))) * np.sin(np.pi * u) ** .6 * (1 + .25 * np.sin(2 * np.pi * 38 * t))
        put(o, x, at, g)
    return low(o, 5200) * .4


def beep():
    t = T(.11)
    x = np.sin(2 * np.pi * 960 * t) + .18 * np.sin(2 * np.pi * 1920 * t)
    return x * np.minimum(1, t / .006) * np.minimum(1, (.11 - t) / .02)


def beeps(s, rate):
    o = np.zeros(int(s * SR))
    for i in range(int(s * rate / 60) + 1):
        at = .12 + i * 60. / rate
        if at < s - .11:
            put(o, beep(), at)
    return o


def rattle(s, seed=6, per=5.):
    """Loose metal on a trolley: small uneven taps, no two alike."""
    r, o, t = np.random.default_rng(seed), np.zeros(int(s * SR)), 0.
    while t < s - .2:
        put(o, ring(.12, [(r.uniform(700, 1000), .5, .02), (r.uniform(1700, 2600), .5, .018), (r.uniform(3200, 4400), .25, .01)], r), t, r.uniform(.15, 1) ** 1.6)
        t += r.exponential(1 / per) + .03
    return o


def wheels(s):
    r, t = np.random.default_rng(11), T(s)
    n = low(r.normal(0, 1, len(t)), 260) * 1.6 + .25 * band(r.normal(0, 1, len(t)), 500, 1400)
    v = np.clip(t / .3, 0, 1)
    return n * v * (.8 + .2 * np.sin(2 * np.pi * 7.3 * t)) * np.minimum(1, (s - t) / .1) + .30 * rattle(s, 12, 8.)


def step(r, soft=False):
    t = T(.16)
    return .8 * thud(r, 88, .16) + .5 * band(r.normal(0, 1, len(t)), 700, 2800) * np.exp(-t / .008) * (.5 if soft else 1)


def steps(s, people, pace, fade=0., seed=13):
    r, o = np.random.default_rng(seed), np.zeros(int(s * SR))
    for i in range(people):
        t, p, g = r.uniform(0, .4), pace * r.uniform(.93, 1.08), r.uniform(.6, 1.)
        while t < s - .17:
            put(o, step(r, True), t, g * r.uniform(.75, 1.) * (1 - fade * t / s))
            t += p * r.uniform(.96, 1.04)
    return o


def doors():
    r, o = np.random.default_rng(15), np.zeros(int(1.6 * SR))
    put(o, thud(r, 74, .4), 0, 1.1)
    put(o, wood(r, .3, .7), .01, .9)
    put(o, wood(r, .3, .75), .55, .5)
    return put(o, thud(r, 90, .3), .56, .45)


def chatter(s):
    """The five of them walking off talking: their own takes, cut small, turned round and dulled, so that not one word can be made out; going away all the time."""
    r, o = np.random.default_rng(17), np.zeros(int(s * SR))
    for i, (name, k) in enumerate((('patriots2-doctor-1', 1.), ('patriots2-paramedic-1', 1.04), ('patriots2-paramedic-2', .95), ('patriots2-doctor-1', .90))):
        v = MA.line(name)
        v = np.concatenate([v[int(a * SR):int(b * SR)] for a, b in MA.pauses(v)])[::-1]
        v = np.interp(np.arange(0, len(v) - 1, k), np.arange(len(v)), v)
        t = .25 * i
        while t < s - .3:
            d = r.uniform(.5, 1.1)
            j = int(r.uniform(0, max(1, len(v) - d * SR)))
            q = v[j:j + int(d * SR)].copy()
            q *= np.sin(np.linspace(0, np.pi, len(q))) ** .35
            put(o, q, t, r.uniform(.6, 1.))
            t += d + r.uniform(.15, .7)
    t = T(s)
    return low(band(o, 160, 1500), 1300) * np.clip(t / .3, 0, 1) * np.clip(1 - t / s, 0, 1) ** 1.3


def main():
    import film_plan as FP
    F = FP.Film('patriots-2-new')
    S = {s['name']: s for s in F.D['shots']}
    long = lambda *n: sum(S[q]['t1'] - S[q]['t0'] for q in n)                                  # noqa: E731
    r = np.random.default_rng(2)
    K = [click(r) for _ in range(9)]
    out = {}
    for k in F.K['patriot']['types']:
        o = np.zeros(int((k['t1'] - k['t0'] + .3) * SR))
        for i, (t, sd) in enumerate(k['jabs']):
            put(o, K[(i * 5 + (sd == 'L')) % 9], t - k['t0'], .75 + .25 * r.uniform())
        out[f'keys-{k["shot"]}'] = (o, .20)
    out.update(clink=(put(put(np.zeros(int(.6 * SR)), tin(r, .4), 0), tin(r, .3, 1.03), .21, .35), .30), crash=(crash(), .75), canroll=(canroll(), .22), candrop=(candrop(), .34))
    for n in ('choke', 'gurgle'):
        v = FP.closed(MA.line(f'patriots2-protester-{n}'), .4, os.path.join(HERE, 'audio', f'patriots2-protester-{n}.m4a'))[0]
        out[n] = (v, float(np.abs(v).max()))
    out.update({'engine': (engine(long('boat', 'crew'), 29.), .10), 'idle': (engine(long('dinghy'), 17., .5, 2), .08), 'slap-1': (slap(3, 1.), .28), 'slap-2': (slap(21, .8), .22), 'slap-3': (slap(33, .7), .22), 'spray': (spray(), .13),
                'gull': (gull(), .12), 'beep-ambulance': (beeps(long('ambulance'), 104), .07), 'beep-bay': (beeps(long('bay', 'doctor'), 88), .055), 'beep-alone': (beeps(long('alone'), 88), .13), 'rattle': (rattle(long('ambulance')), .09),
                'doors': (doors(), .55), 'wheels': (wheels(long('doors')), .20), 'steps-in': (steps(long('doors'), 4, .36), .26), 'steps-out': (steps(3.2, 4, .52, .8, 19), .17), 'chatter': (chatter(3.4), .16)})
    for n, (x, peak) in out.items():
        x = sosfiltfilt(butter(2, 75, 'high', fs=SR, output='sos'), x) if n not in ('choke', 'gurgle') else x             # nothing under what a phone can play
        x = x / max(1e-9, np.abs(x).max()) * peak
        MA.write_wav(os.path.join(HERE, 'audio', f'p2n-{n}.wav'), x)
        print(f'p2n-{n}.wav {len(x) / SR:.2f} s, peak {peak:.2f}')


if __name__ == '__main__':
    main()
