#!/usr/bin/env python3
"""MAP  places_auld_ending1: the South Bank on New Year's Eve (Auld Lang Syne, 31 Dec 2026). Flat shapes at their real size, metres; the camera looks at the Eye squarely (facing 0). Under `## plan`:

  bank sky ........ the night, a lighter band low down, stars
  bank skyline .... over the river: the clock tower (96 m), the Palace of Westminster, lit offices
  london eye ...... 135 m: rim, cables, 32 capsules, the two legs, the boarding deck. It stands at the piece's depth
  bank ground ..... paving, the river wall with its lamps, two bare trees wound with lights; `dark`: how much of the night falls on the people
wheel(Y, d, x) is the Eye by itself, for anybody.
"""
import math
import random

import numpy as np

from body import INK
from places_auld_binface import Pen, box, tree
from places_estate import night
from places_furniture import DT
from places_parts import kind
from setparts import dk, mix

SKY, LOW, FAR = (28, 34, 72), (50, 54, 104), (40, 46, 86)
GOLD, PALE, RIM, RIM2, CABLE, STEEL = (244, 204, 112), (214, 226, 250), (104, 138, 246), (70, 92, 206), (74, 82, 150), (190, 198, 226)
R, HUB = 60., 71.


def disc(x, z, r, n=40, sx=1.):
    return [(x + sx * r * math.cos(a), z + r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def ring(Y, d, x, z, r0, r1, c, n=96, line=INK, lw=.9):
    a = np.linspace(0, 2 * math.pi, n + 1)
    for i in range(n):
        q = [(x + r * math.cos(b), z + r * math.sin(b)) for r, b in ((r0, a[i]), (r1, a[i]), (r1, a[i + 1] + .004), (r0, a[i + 1] + .004))]
        Y.flat(d, q, c, None, day=False)
    for r in (r0, r1):
        Y.line([(x + r * math.cos(b), z + r * math.sin(b), d) for b in a], line, lw)


def wheel(Y, d, x=0.):
    for i in range(64):                                                      # the cables, in pairs from the hub
        a = 2 * math.pi * (i + .5) / 64
        Y.line([(x, HUB, d), (x + (R - 2) * math.cos(a), HUB + (R - 2) * math.sin(a), d)], CABLE, .7)
    for i in range(64):                                                      # the truss between the two hoops
        a, b = 2 * math.pi * i / 64, 2 * math.pi * (i + 1) / 64
        r0, r1 = (R - 4.4, R) if i % 2 else (R, R - 4.4)
        Y.line([(x + r0 * math.cos(a), HUB + r0 * math.sin(a), d), (x + r1 * math.cos(b), HUB + r1 * math.sin(b), d)], RIM2, 1.6)
    ring(Y, d, x, HUB, R - 5.2, R - 4.2, RIM2)
    ring(Y, d, x, HUB, R - .7, R + .7, RIM)
    for i in range(128):                                                     # its lights, all the way round
        a = 2 * math.pi * i / 128
        Y.flat(d, disc(x + (R - 2.4) * math.cos(a), HUB + (R - 2.4) * math.sin(a), .72, 8), PALE, None, day=False)
    for i in range(32):                                                      # the capsules, always level
        a = 2 * math.pi * (i + .5) / 32
        cx, cz = x + (R + 3.1) * math.cos(a), HUB + (R + 3.1) * math.sin(a)
        Y.flat(d, disc(cx, cz, 2.0, 22, 1.7), PALE, INK, .9, day=False)
        Y.flat(d, [(cx - 3.0, cz - .8), (cx + 3.0, cz - .8), (cx + 1.9, cz - 1.75), (cx - 1.9, cz - 1.75)], (150, 164, 204), None, day=False)
    for s in (-1, 1):                                                        # the two legs, on our side of the wheel, thick in the middle
        foot, top = np.array([x + s * 24., 0.]), np.array([x + s * .9, HUB])
        n = np.array([-(top - foot)[1], (top - foot)[0]]) / np.linalg.norm(top - foot)
        P = [(foot + (top - foot) * u, w) for u, w in ((0, .8), (.35, 1.9), (.65, 1.9), (1, .9))]
        Y.flat(d - 1, [tuple(p + n * w) for p, w in P] + [tuple(p - n * w) for p, w in P[::-1]], STEEL, INK, DT, day=False)
    Y.flat(d - 1.2, disc(x, HUB, 3.4), STEEL, INK, DT, day=False)
    Y.flat(d - 1.3, disc(x, HUB, 1.6), RIM, INK, .9, day=False)
    Y.flat(d - 1.4, box(x - 30, x + 30, 0, 3.4), (86, 92, 134), INK, DT, day=False)                      # the boarding deck
    Y.flat(d - 1.4, box(x - 30, x + 30, 3.4, 4.3), GOLD, INK, .8, day=False)


@kind('bank sky', plan=True, band=True)
def bank_sky(p, img, cam, a, t):
    Y, d = Pen(p, a), 800
    Y.flat(d, box(-1500, 1500, -300, 1500), SKY, None, day=False)
    Y.flat(d, [(-1500, -300), (1500, -300)] + [(x, 150 + 16 * math.sin(x / 101.) + 7 * math.sin(x / 41. + 1)) for x in np.linspace(1500, -1500, 120)], LOW, None, day=False)
    r = random.Random(5)
    for i in range(110):
        x, z, q = r.uniform(-420, 420), 190 + 700 * r.random(), r.uniform(.8, 1.7)
        Y.flat(d, disc(x, z, q, 7), (226, 226, 214) if i % 3 else (176, 190, 222), None, day=False)


@kind('bank skyline', plan=True, band=True)
def bank_skyline(p, img, cam, a, t):
    Y, d, r = Pen(p, a), 440, random.Random(9)
    x = -330.
    while x < 330:                                                           # offices and roofs
        w, h = r.uniform(18, 40), r.uniform(20, 44)
        Y.flat(d, box(x, x + w, -4, h), FAR, INK, .8, day=False)
        for i in range(int(w / 6)):
            for j in range(int(h / 7)):
                if r.random() < .5:
                    Y.flat(d, box(x + 2 + 6 * i, x + 5 + 6 * i, 4 + 7 * j, 7.4 + 7 * j), GOLD if r.random() < .8 else (190, 176, 150), None, day=False)
        x += w
    d, c = 420, (208, 168, 96)                                               # Westminster, floodlit
    Y.flat(d, box(-178, -96, -4, 30), c, INK, DT, day=False)
    for i in range(14):
        Y.flat(d, box(-175 + 5.7 * i, -172.4 + 5.7 * i, 5, 23), dk(c, .66), None, day=False)
        Y.flat(d, [(-177 + 5.7 * i, 30), (-174.6 + 5.7 * i, 30), (-175.8 + 5.7 * i, 36)], c, INK, .7, day=False)
    X = -104.                                                                # the clock tower
    Y.flat(d, box(X - 7, X + 7, -4, 62), c, INK, DT, day=False)
    for q in (-3.4, 0, 3.4):
        Y.flat(d, box(X + q - .7, X + q + .7, 6, 50), dk(c, .7), None, day=False)
    Y.flat(d, box(X - 8.4, X + 8.4, 52, 70), mix(c, (255, 240, 200), .3), INK, DT, day=False)
    Y.flat(d, disc(X, 61, 6.2), (250, 240, 206), INK, DT, day=False)
    for dx, dz in ((.4, 5.2), (.5, 3.4)):                                    # midnight
        Y.flat(d, [(X - dx, 61), (X + dx, 61), (X, 61 + dz)], INK, None, day=False)
    Y.flat(d, [(X - 8.4, 70), (X + 8.4, 70), (X + 4.6, 80), (X - 4.6, 80)], (98, 116, 122), INK, DT, day=False)
    Y.flat(d, box(X - 4.4, X + 4.4, 80, 84), GOLD, INK, .8, day=False)
    Y.flat(d, [(X - 4.8, 84), (X + 4.8, 84), (X, 99)], (98, 116, 122), INK, DT, day=False)


@kind('london eye', plan=True, band=True)
def london_eye(p, img, cam, a, t):
    Y = Pen(p, a)
    Y.poly([(-400, 0, 152), (400, 0, 152), (400, 0, 420), (-400, 0, 420)], (52, 66, 116), None, day=False)      # the river
    r = random.Random(3)
    for i in range(46):
        x, q, w = r.uniform(-170, 170), r.uniform(165, 400), r.uniform(3, 11)
        Y.poly([(x - w, 0, q), (x + w, 0, q), (x + w * .8, 0, q + 5), (x - w * .8, 0, q + 5)], r.choice(((186, 150, 96), (150, 84, 134), (92, 108, 160))), None, day=False)
    wheel(Y, 150.)


def lamp(Y, x, d):
    """One of the bank's old lamp posts: a black iron post, a white globe."""
    Y.flat(d, box(x - .30, x + .30, 0, 1.1), (44, 46, 66), INK, .9, day=False)
    Y.flat(d, box(x - .09, x + .09, 1.1, 4.3), (44, 46, 66), INK, .9, day=False)
    Y.flat(d, disc(x, 4.75, .46), (250, 236, 190), INK, DT, day=False)


@kind('bank ground', params={'dark': 'n'}, defaults={'dark': .36}, plan=True, band=True)
def bank_ground(p, img, cam, a, t):
    Y = Pen(p, a)
    Y.poly([(-260, 0, -14.2), (260, 0, -14.2), (260, 0, 147), (-260, 0, 147)], (92, 92, 122), None, day=False)
    r = random.Random(2)
    for i in range(24):                                                      # paving joints
        q = -13.8 + i * 2.6
        Y.line([(-60, 0, q), (60, 0, q)], (76, 76, 106), .7)
    Y.flat(143, box(-260, 260, 0, 1.3), (112, 112, 142), INK, .9, day=False)
    for x in (-66, -40, 40, 66):
        lamp(Y, x, 120)
    for x, d, h in ((-19.5, 52, 13), (20.5, 54, 14)):
        tree(Y, x, d, h, int(abs(x)) + 3)
        for i in range(46):                                                  # wound with little lights
            u, v = r.random(), r.uniform(-1, 1)
            Y.flat(d - .1, disc(x + v * h * .30 * math.sin(math.pi * (.2 + .7 * u)), h * (.34 + .62 * u), .13, 8), GOLD, None, day=False)
    for x, d in ((-7.2, 30), (7.6, 30)):
        lamp(Y, x, d)
