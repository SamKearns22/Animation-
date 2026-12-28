#!/usr/bin/env python3
"""MAP  first_strike_sound: First Strike's made sounds (Sam's Y, 28 Dec: drone buzz, whooshes and blasts under his voice). Each is a function of a seed, 48000 a second, mono, -1 to 1.

  drone(s, r) .......... one small petrol drone: a rough moped buzz that wanders
  passing(s, r, near) .. the same going past us and away: louder then fading, its note falling as it goes
  drones(times, s) ..... shot 1: one `passing` at each time a drone enters the picture (hand it swarm.py's own times), and the far hum of all of them under it
  zap(r) ............... a tiny blue laser: thin and a little silly
  whoosh(s, r) ......... a missile coming in: the rush climbs, then stops dead where the blast starts
  pop(r) ............... a small blast, for the many
  rumble(s, r) ......... a tower coming down: low, lumpy, with rubble in it
  clack(r) ............. toy on toy, or toy on the lectern: light plastic
  salvo(hits, s) ....... shot 4: a whoosh and a pop for each (time, size 0 to 1), thinned by itself when they come faster than an ear can tell apart (12 a second), the low roar growing with them
  bed(F) ............... the whole film's effects as one file, source/data/first-strike-fx.wav, on the plan's times and the pictures' own (first_strike_air.NOW, places_havana's missiles); first_strike.py hands it to the plan
The big blasts are Sam's own recordings in the store: `big explosion` (48), `explosion` (49).

    python3 source/first_strike_sound.py test OUT_DIR      one file of each, and its loudness and main note
"""
import os
import sys
import wave

import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000


def T(s):
    return np.arange(int(s * SR)) / SR


def band(x, lo, hi, n=2):
    return sosfilt(butter(n, [lo, hi], 'band', fs=SR, output='sos'), x)


def low(x, f, n=2):
    return sosfilt(butter(n, f, 'low', fs=SR, output='sos'), x)


def fit(x, top=.9):
    return x * (top / (np.abs(x).max() + 1e-9))


def wander(n, r, rate, amt):
    """A slow uneven drift round 1: engines and fires never hold still."""
    k = max(4, int(n / SR * rate) + 3)
    return 1 + amt * np.interp(np.linspace(0, k - 1, n), np.arange(k), r.uniform(-1, 1, k))


def edges(x, a=.01, b=.04):
    n, m = int(a * SR), int(b * SR)
    x = x.copy()
    x[:n] *= np.linspace(0, 1, n)
    x[-m:] *= np.linspace(1, 0, m)
    return x


def drone(s, r, bend=None):
    n = int(s * SR)
    f = r.uniform(92, 128) * wander(n, r, 5, .035) * (1 if bend is None else bend)
    ph = np.cumsum(f) / SR
    saw = 2 * (ph % 1) - 1
    put = np.exp(-6 * (ph % 1)) * r.uniform(.8, 1.2)                 # each firing of the little engine
    x = .6 * saw + 1.1 * put + .16 * r.standard_normal(n)
    return fit(band(x, 110, 3400) * wander(n, r, 11, .22))


def passing(s, r, near=1.):
    t = T(s)
    at = .22 * s
    away = np.sqrt((t - at) ** 2 * 26 ** 2 + 5 ** 2)                 # metres: past us at 26 m/s, 5 m to the side
    bend = 1 - 26 * np.gradient(away, 1 / SR) / (340 * 26)
    x = drone(s, r, bend) * (5 / away) ** .85
    far = low(x, 900)
    k = np.clip((away - 10) / 60, 0, 1)
    return edges(near * (x * (1 - k) + far * k), .05, .3)


def drones(times, s, seed=3):
    r = np.random.default_rng(seed)
    out = np.zeros(int(s * SR))
    times = sorted(times)
    last = -9
    for i, t0 in enumerate(times):
        if t0 - last < .09:                                          # more than an ear can tell apart: the hum has them
            continue
        last = t0
        x = passing(2.6, r, r.uniform(.45, 1.) / (1 + .02 * i))
        a = int(max(0, t0 - .5) * SR)
        n = min(len(x), len(out) - a)
        if n > 0:
            out[a:a + n] += .5 * x[:n]
    hum = sum(low(drone(s, r), 700) for _ in range(6)) / 6
    many = np.interp(T(s), times or [0], np.linspace(0, 1, max(1, len(times)))) if times else 0
    return edges(np.tanh(out + .55 * hum * many), .02, .25)


def zap(r):
    s = r.uniform(.09, .15)
    t = T(s)
    f = r.uniform(2100, 2900) * np.exp(-t / (s * .55)) + 420
    return edges(.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / (s * .5)), .002, .02)


def whoosh(s, r):
    n = int(s * SR)
    k = np.linspace(0, 1, n)
    x = r.standard_normal(n)
    lo, hi = band(x, 240, 900), band(x, 1100, 4200)
    whistle = np.sin(2 * np.pi * np.cumsum(r.uniform(900, 1300) * (1 - .35 * k)) / SR)
    y = (lo * (1 - .4 * k) + hi * k * .8) * k ** 2.2 + .05 * whistle * k ** 3
    return edges(fit(y, .8), .02, .004)


def pop(r, big=.3):
    s = .5 + 1.1 * big
    t = T(s)
    thump = np.sin(2 * np.pi * np.cumsum(38 + (95 - 40 * big) * np.exp(-t / .05)) / SR) * np.exp(-t / (.12 + .3 * big))
    crack = band(r.standard_normal(len(t)), 300, 3600) * np.exp(-t / .035)
    roar = low(r.standard_normal(len(t)), 420) * 2.2 * np.exp(-t / (.16 + .45 * big))
    return edges(fit(thump + .55 * crack + roar * wander(len(t), r, 16, .5), .55 + .4 * big), .001, .1)


def rumble(s, r):
    n = int(s * SR)
    k = np.linspace(0, 1, n)
    shape = np.minimum(1, k / .25) * (1 - k) ** .7
    x = low(r.standard_normal(n), 150) * 5 * wander(n, r, 9, .6)
    for _ in range(int(s * 26)):                                     # rubble: many small knocks, thickest in the middle
        a = int(np.clip(r.normal(.5, .2), 0, .95) * n)
        q = band(r.standard_normal(int(.05 * SR)), 180, r.uniform(700, 2200)) * np.exp(-T(.05) / .012)
        m = min(len(q), n - a)
        x[a:a + m] += r.uniform(.3, 1.1) * q[:m]
    return edges(fit(x * shape), .05, .4)


def clack(r):
    t = T(.13)
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in ((1150, .7, .018), (1890, .5, .012), (3020, .3, .007)))
    return edges(fit(x + .3 * band(r.standard_normal(len(t)), 900, 5000) * np.exp(-t / .006), .7), .0005, .02)


def salvo(hits, s, seed=5):
    r = np.random.default_rng(seed)
    out = np.zeros(int(s * SR) + SR)
    last = -9
    for t0, big in sorted(hits):
        if t0 - last < 1 / 12 and big < .8:
            continue
        last = t0
        w, p = whoosh(r.uniform(.35, .8), r), pop(r, big)
        for x, a, g in ((w, t0 - len(w) / SR, .3), (p, t0, .6)):
            a = int(a * SR)
            x = x[-a:] if a < 0 else x
            a = max(0, a)
            n = min(len(x), len(out) - a)
            if n > 0:
                out[a:a + n] += g * x[:n]
    out = out[:int(s * SR)]
    n = np.histogram([h[0] for h in hits], bins=max(1, int(s * 2)), range=(0, s))[0]
    grow = np.minimum(1, np.cumsum(n) / 90)
    bed = low(r.standard_normal(len(out)), 210) * 3.2 * wander(len(out), r, 7, .35) * np.interp(T(s), np.linspace(0, s, len(grow)), grow)
    return edges(np.tanh(1.1 * out + .3 * bed), .01, .3)


def lay(out, x, at, g=1.):
    a = int(at * SR)
    x = x[-a:] if a < 0 else x
    a = max(0, a)
    n = min(len(x), len(out) - a)
    if n > 0:
        out[a:a + n] += g * x[:n]


def thin(times, gap):
    out, last = [], -9.
    for q in sorted(times, key=lambda q: q if np.isscalar(q) else q[0]):
        t = q if np.isscalar(q) else q[0]
        if t - last >= gap:
            out.append(q)
            last = t
    return out


def bed(F, missiles, clacks=()):
    import audiokit
    import first_strike_air as A
    import sounds
    r = np.random.default_rng(12)
    out = np.zeros(int((F.dur + .5) * SR))
    own = [fit(np.asarray(audiokit.load(sounds.path(n)), float)[:int(3.2 * SR)], .8) for n in ('big explosion', 'explosion')]
    (a0, a1), (b0, b1) = A.NOW['bay'], A.NOW['air']
    lay(out, edges(drones(A.NOW['came'].entries, a1 - a0), .01, .05), a0, .5)
    s = np.zeros(int((b1 - b0) * SR))                                                    # shot 2, cut clean at both ends: the sound goes with the picture
    lay(s, fit(sum(low(drone(b1 - b0, r), 1300) for _ in range(5))), 0, .1)
    for t, rocket in thin(A.NOW['fire'].times, .1):
        lay(s, whoosh(A.Fire.SHOT, r) if rocket else zap(r), t, .16 if rocket else .22)
    hits = A.NOW['raid'].targets
    for i, (t, _, name) in enumerate(thin([q for q in hits if q[1][2] < 1700], .13)):
        lay(s, pop(r, float(r.uniform(.2, .8))), t, .34)
    for i, t in enumerate(thin([q[0] for q in hits if q[1][1] > 40 and q[1][2] < 1700], .75)):
        lay(s, own[i % 2], t, .4)
        lay(s, rumble(3.2, r), t + .4, .3)
    lay(out, edges(np.tanh(1.2 * s) / 1.2, .01, .04), b0, .8)
    shot = F.D['shots'][3]
    q = np.zeros(int((shot['t1'] - shot['t0']) * SR))
    lands = [(float(t) - shot['t0'], float(r.uniform(.15, .8))) for t, _, _ in missiles.arrivals if shot['t0'] < t < shot['t1']]
    lay(q, salvo(lands, shot['t1'] - shot['t0']), 0, .8)
    for i, (t, _) in enumerate(thin(lands, 1.05)):
        lay(q, own[i % 2], t, .42)
    lay(out, edges(np.tanh(1.2 * q) / 1.2, .01, .04), shot['t0'], .8)
    under = np.ones(len(out))                                                             # his words come first: everything drops to under a quarter while he speaks, and swells back between his lines
    for ln in F.lines:
        a, b = int(max(0, ln['start'] - .15) * SR), int((ln['end'] + .25) * SR)
        under[a:b] = .22
    k = int(.18 * SR)
    ramp = np.cumsum(np.r_[np.full(k, under[0]), under, np.full(k, under[-1])])
    out *= ((ramp[k:] - ramp[:-k]) / k)[k // 2:][:len(out)]
    for t in clacks:
        lay(out, clack(r), t, .5)
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'first-strike-fx.wav')
    write(path, out)
    return path


def write(path, x):
    part = f'{path}.{os.getpid()}'                                                         # whole or not at all: several jobs of one render make it at the same moment
    with wave.open(part, 'wb') as f:
        f.setnchannels(1), f.setsampwidth(2), f.setframerate(SR)
        f.writeframes((np.clip(x, -1, 1) * 32000).astype('<i2').tobytes())
    os.replace(part, path)
    return path


def test(out):
    os.makedirs(out, exist_ok=True)
    r = np.random.default_rng(1)
    q = np.random.default_rng(2)
    came = sorted(1.2 + 4.2 * q.random(140) ** .6)
    hits = [(1., .5)] + [(2 + .25 * i, .4) for i in range(8)] + [(4 + 7 * v, float(q.uniform(.1, .9))) for v in q.random(320)]
    for name, x in dict(drone=drone(2, r), passing=passing(2.6, r), drones=drones(came, 6.5), zap=zap(r), whoosh=whoosh(.7, r), pop=pop(r, .4), rumble=rumble(3.5, r), clack=clack(r), salvo=salvo(hits, 12)).items():
        write(os.path.join(out, name + '.wav'), x)
        sp = np.abs(np.fft.rfft(x * np.hanning(len(x))))
        f = np.fft.rfftfreq(len(x), 1 / SR)
        print(f'{name:9s} {len(x) / SR:5.2f} s  top {np.abs(x).max():.2f}  loud {20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9):6.1f} dB  middle of its sound {np.sum(f * sp ** 2) / np.sum(sp ** 2):6.0f} Hz  ok {np.isfinite(x).all()}')


if __name__ == '__main__':
    test(sys.argv[2] if len(sys.argv) > 2 else '/tmp/first-strike-sound')
