#!/usr/bin/env python3
"""MAP  fireworks: rockets that climb and burst over any place (Auld Lang Syne, 31 Dec 2026; shared by the village, Red Square and Trafalgar Square). House look: flat hard-edged pieces, one colour each, no glow, no flash,
no fade. Everything is worked out from the time and a seed, so any moment can be drawn on its own and comes out the same each time.

IN A PLACE (story/NAME-places.txt, under `## plan`, written straight AFTER the sky and BEFORE the buildings: things stand in front of it in that order). Metres, like everything else there:

    fireworks: x -60 to 60, z 0 to 80, depth 150 to 151, seed 3 (the fireworks)

  x, z, depth   the upright sheet of sky they are drawn on; put it behind every building and in front of the sky. The rockets leave the ground at the bottom (z 0), climb .95 s, burst, and are gone 2.3 s later
  seed 3        another number, another show
  every 0.62    seconds from one rocket to the next (0.3 a grand display, 1.2 a few)
  low 58, high 98       the lowest and highest a burst's middle can be (left out: the upper part of the box, z)
  across 48     how far to each side of the box's middle they spread (left out: 0.8 of half its width)
  big 21        how far a burst's pieces fly (left out: 0.26 of the box's height). Rule of thumb: at depth 150 with lens 1290, 21 is a burst about a third of the page wide
  from 2        nothing leaves the ground before this second. Left out, the sky is already full at 0
  The camera looks at the sheet squarely (facing 0, or facing 180 with the sheet at a depth below 0); any height, any lens, moving or not.
  To check it: burst middles should sit well above the roofs: page y = horizon - lens x (z - up) / depth.

IN CODE (a film with no place, or a kind of your own):
    import fireworks
    fireworks.show(put, t, seed=3, every=.62, x=0, low=58, high=98, across=48, big=21)       put(points, colour): your own function, points in the same units as the numbers you give, y up
    fireworks.bangs(0, 11.5, seed=3, every=.62 ...)      [(second, x, z, size)] of every burst, for the sound: the same numbers give the same rockets
Map: the show 35 | the bangs 85 | the piece for a place 95
"""
import math
import random

import numpy as np

COLOURS = ((244, 200, 92), (226, 84, 72), (120, 176, 226), (238, 232, 214), (126, 196, 138), (214, 130, 190))
TRAIL = (250, 224, 164)
UP, LIFE = .95, 2.3              # seconds climbing, and seconds from the burst to nothing


def _mix(a, b, k):
    return tuple(int(round(p + (q - p) * k)) for p, q in zip(a, b))


def _rocket(i, seed, every, x, low, high, across):
    """Rocket number i: (its own dice, when it leaves the ground, where it bursts)."""
    r = random.Random(seed * 1009 + i * 37 + 5)
    t0 = i * every + r.uniform(0, every * .7)
    side = (-1, 1, 0)[i % 3]                                                                         # left, right and middle in turn, so that they never sit on one another
    return r, t0, x + across * (side * .62 + r.uniform(-.28, .28)), r.uniform(low, high)


def show(put, t, seed=0, every=.62, x=0., low=58., high=98., across=48., big=21., ground=0., since=-9., colours=COLOURS):
    """Everything in the sky at t: put(points, colour) for each flat piece. Each piece flies out fast, slows, droops and thins away; no two bursts alike."""
    m_ = big / 21.                                                                                   # everything small goes with the size of a burst
    for i in range(int(math.floor((t - LIFE - UP) / every)) - 1, int(math.ceil(t / every)) + 1):
        r, t0, bx, bz = _rocket(i, seed, every, x, low, high, across)
        if t0 < since or not t0 <= t < t0 + UP + LIFE:
            continue
        c = colours[(i * 5 + r.randrange(2)) % len(colours)]
        c2 = colours[(i * 5 + 3) % len(colours)] if i % 2 else _mix(c, (255, 250, 236), .45)
        u = (t - t0) / UP
        if u < 1:                                                                                    # climbing
            e = lambda q: 1 - (1 - max(0., q)) ** 2                                                  # noqa: E731
            bend = r.uniform(-4, 4) * m_
            at = lambda k: (bx + bend * (1 - k) ** 2, ground + (bz - ground) * k)                    # noqa: E731,B023
            (x1, z1), (x0, z0) = at(e(u)), at(e(u - .16))
            put([(x0, z0), (x1 - .42 * m_, z1), (x1, z1 + .8 * m_), (x1 + .42 * m_, z1)], TRAIL)
            continue
        s = t - t0 - UP
        n, R = r.randrange(20, 28), big * r.uniform(.72, 1.08)
        out = lambda q: 1 - math.exp(-3.4 * max(0., q))                                              # noqa: E731  how far a piece has flown
        for ring, (m, k, col) in enumerate(((n, 1., c), (n * 2 // 3, .58, c2))):
            off = r.uniform(0, 1)
            for j in range(m):
                g, far, die = 2 * math.pi * (j + off + r.uniform(-.22, .22)) / m, k * R * r.uniform(.86, 1.10), LIFE * r.uniform(.62, 1.)
                if s >= die:
                    continue
                pos = lambda q: np.array([bx + far * out(q) * math.cos(g), bz + far * out(q) * math.sin(g) - 2.6 * m_ * q * q])      # noqa: E731,B023
                h, tail = pos(s), pos(max(0., s - .24 - .30 * s))
                w = .62 * m_ * (1 if ring == 0 else .8) * (1 - (s / die) ** 2.2)                     # thinner until it is gone
                v = h - tail
                v = v / (float(np.hypot(*v)) + 1e-6)
                q = np.array([-v[1], v[0]]) * w
                put([tail, h - q, h - q * .7 + v * w * .8, h + v * w * 1.15, h + q * .7 + v * w * .8, h + q], col)


def bangs(t0, t1, seed=0, every=.62, x=0., low=58., high=98., across=48., big=21., since=-9.):
    """[(second, x, z, size)] of each burst between t0 and t1, in order: the same rockets show() draws."""
    q = []
    for i in range(int(math.floor((t0 - UP) / every)) - 2, int(math.ceil(t1 / every)) + 1):
        r, a, bx, bz = _rocket(i, seed, every, x, low, high, across)
        if a >= since and t0 <= a + UP < t1:
            r.randrange(2)
            r.randrange(20, 28)
            q.append((a + UP, bx, bz, big * r.uniform(.72, 1.08)))
    return sorted(q)


def numbers(it, x0, x1, z0, z1):
    """A piece's own numbers, whatever it leaves out worked out from its box."""
    g = lambda k, d: d if it.get(k) is None else float(it[k])                                        # noqa: E731
    h, w = z1 - z0, (x1 - x0) / 2
    return dict(every=g('every', .62), x=(x0 + x1) / 2, low=g('low', z0 + .68 * h), high=g('high', z0 + 1.1 * h), across=g('across', .8 * w), big=g('big', .26 * h), since=g('from', -9.), seed=int(it.get('seed') or 0))


from places_parts import kind    # noqa: E402  (last: places_parts reads this file on its own way in)


@kind('fireworks', params={'every': 'n', 'from': 'n', 'low': 'n', 'high': 'n', 'across': 'n', 'big': 'n'}, defaults={'every': .62, 'from': -9.}, plan=True, band=True, moves=True)
def fireworks(p, img, cam, a, t):
    pc = a['piece']

    def put(pts, col):
        q = pc.poly3([(x, z, pc.d0) for x, z in pts])
        if q:
            p.poly(q, col, None, 0)
    show(put, t, ground=pc.z0, **numbers(a, pc.x0, pc.x1, pc.z0, pc.z1))
