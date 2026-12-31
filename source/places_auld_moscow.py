#!/usr/bin/env python3
"""MAP  places_auld_moscow: a stone balcony high over Red Square on a winter night (Auld Lang Syne, 31 Dec 2026). Flat shapes, one line, one plan in metres, true from both cameras: from behind the two men, out over the
square; and turned round to their faces, the lit stone building behind them. z 0 is the balcony's floor; the square lies 24 m below it.

  moscow night ........ the dark sky in flat layers, the far city's roofs with a few lit windows, the square's cobbles with trodden snow, tiny people, lamps
  red square .......... everything that stands on it, far to near: St Basil's, the clock tower with its star, the Kremlin wall and its firs, the stepped mausoleum, the long arcade with its strings of lights, a lit New Year
                        tree; and, behind the building, a second Kremlin tower with its star (so that the camera on their faces still has one beside them)
  red square parade ... the parade, crossing the square from left to right on the song's beat, near to far: blocks of marching troops, tanks, mobile missile launchers; beyond them blocks that mark time, flags, a crowd
                        that waves. `song from` S: the second of the track the film starts at, so that every boot falls on a beat
  moscow terrace ...... the balcony's floor and the stone front of the building behind them: door, windows, a lamp
  moscow parapet ...... the stone balustrade, snow on its rail; the square shows between its balusters
  falling snow ........ flakes, near 0 (behind everybody) | 1 (a few in front); n how many. The same flakes at the same second, always
St Basil's stands about 60 m nearer and a fifth larger than it is, the tower likewise: at its true size it was a thumbnail between their heads.
Photos: references/red-square (07 to 11 the parade).
"""
import json
import math
import os
import random

import numpy as np

from body import INK
from places_furniture import DT, Fr, piece
from setparts import dk, mix

G0 = -24.                                                        # the square, metres below the balcony
SKY, CLOUD = (40, 48, 74), ((47, 56, 84), (35, 42, 66), (54, 62, 90))
SNOW, SHADE = (226, 231, 240), (176, 186, 206)
BRICK, TRIM = (158, 72, 58), (228, 214, 194)
KREMLIN, STAR = (146, 62, 54), (208, 46, 48)
STONE = (168, 157, 142)
LIT, BULB, DARK = (240, 196, 112), (252, 226, 158), (44, 44, 60)
GOLD = (214, 168, 74)
GREEN = (62, 116, 96)
NIGHT = (52, 58, 84)


def far(c, D):
    """A colour D metres off, gone a little towards the night."""
    return mix(c, NIGHT, min(.55, max(0., (D - 60) / 620)))


class City:
    """Drawing on the plan: x across, d away, z up, from whichever camera."""

    def __init__(self, p, a):
        self.p, self.pc = p, a['piece']

    def D(self, x, d):
        return self.pc.cam_d(x, d)

    def quad(self, P, c, line=INK, w=DT):
        q = self.pc.poly3([(x, z, d) for x, d, z in P])
        if q:
            self.p.poly(q, c, line, w)

    def pt(self, x, d, z):
        return self.pc.P(x, z, d)

    def seg(self, A, B, c=INK, w=DT):
        if min(self.D(A[0], A[1]), self.D(B[0], B[1])) > 1:
            self.p.line([self.pt(*A), self.pt(*B)], c, w)


class Tower:
    """A thing drawn square to the lens at its place on the plan: u across the picture, z up from the ground, k its size."""

    def __init__(self, C, x, d, k=1.):
        self.C, self.k, self.dist = C, k, C.D(x, d)
        self.on = self.dist > 6
        if self.on:
            self.x0, _ = C.pt(x, d, 0.)
            self.y0 = C.pt(x, d, G0)[1]
            self.f = (self.y0 - C.pt(x, d, G0 + 1.)[1]) * k

    def at(self, u, z):
        return self.x0 + u * self.f, self.y0 - z * self.f

    def poly(self, P, c, line=INK, w=DT):
        self.C.p.poly([self.at(*q) for q in P], c and far(c, self.dist), line, w)

    def rect(self, u0, u1, z0, z1, c, line=INK, w=DT):
        self.poly([(u0, z0), (u1, z0), (u1, z1), (u0, z1)], c, line, w)

    def line(self, P, c=INK, w=DT):
        self.C.p.line([self.at(*q) for q in P], c, w)

    def arch(self, u, z, w, h, c, line=INK, lw=DT):
        """A round-headed opening, its foot at z."""
        r = w / 2
        P = [(u - r, z), (u - r, z + h - r)] + [(u - r * math.cos(q), z + h - r + r * math.sin(q)) for q in [math.pi * i / 8 for i in range(1, 8)]] + [(u + r, z + h - r), (u + r, z)]
        self.poly(P, c, line, lw)

    def disc(self, u, z, r, c, line=INK, lw=DT, n=20):
        self.poly([(u + r * math.cos(2 * math.pi * i / n), z + r * math.sin(2 * math.pi * i / n)) for i in range(n)], c, line, lw)

    def star(self, u, z, r, c=STAR):
        self.poly([(u + (r if i % 2 == 0 else r * .42) * math.sin(math.pi * i / 5), z + (r if i % 2 == 0 else r * .42) * math.cos(math.pi * i / 5)) for i in range(10)], c)

    def dots(self, P, r, c=BULB):
        for u, z in P:
            x, y = self.at(u, z)
            self.C.p.poly([(x + r * math.cos(q), y + r * math.sin(q)) for q in (0, 1.05, 2.09, 3.14, 4.19, 5.24)], c, None)


ONION = ((0, .60), (.05, .74), (.13, .92), (.24, 1.), (.36, .96), (.48, .80), (.60, .56), (.71, .34), (.82, .17), (.92, .07), (1., .015))      # height, half width


def _wide(s):
    for (a, p), (b, q) in zip(ONION, ONION[1:]):
        if s <= b:
            u = (s - a) / (b - a)
            return p + (q - p) * u * u * (3 - 2 * u) if .3 < a < .4 else p + (q - p) * u
    return ONION[-1][1]


def onion(T, u, z, r, h, cols, gores=8, twist=.55, cross=1, chevron=0):
    """A dome: its stripes run round it, so they crowd together at its edges."""
    S = [i / 16 for i in range(17)]
    edge = [(u - r * _wide(s), z + h * s) for s in S] + [(u + r * _wide(s), z + h * s) for s in reversed(S)]
    T.poly(edge, cols[0], None)
    for k in range(-gores, gores + 1):
        if k % 2:
            continue
        L, R = [], []
        for i, s in enumerate(S):
            sh = twist * s * 2 + (chevron * (.18 if i % 2 else -.18))
            a, b = [max(-math.pi / 2, min(math.pi / 2, (k + o) * math.pi / gores - math.pi / 2 + sh)) for o in (0, 1)]
            L.append((u + r * _wide(s) * math.sin(a), z + h * s)); R.append((u + r * _wide(s) * math.sin(b), z + h * s))
        if max(q[0] - p_[0] for p_, q in zip(L, R)) > .05 * r:
            T.poly(L + R[::-1], cols[1], None)
    T.poly(edge, None, INK)
    if cross:
        T.line([(u, z + h), (u, z + h + .42 * r + 1.2)], GOLD, 1.6)
        T.line([(u - .28 * r, z + h + .3 * r + .7), (u + .28 * r, z + h + .3 * r + .7)], GOLD, 1.4)


def chapel(T, u, w, h, r, dome, cols, seed=0, foot=0., **k):
    """One of St Basil's painted chapels: a brick drum with white bands, arched windows, rows of little gables, its dome."""
    T.rect(u - w / 2, u + w / 2, foot, h, BRICK)
    n = 3 if w > 6 else 2
    for z, ww in ((h * .34, 1.), (h * .66, 1.)):
        T.rect(u - w / 2 - .15, u + w / 2 + .15, z, z + .55, TRIM, INK, DT)
    for i in range(n):
        x = u + (i - (n - 1) / 2) * w / n
        T.arch(x, h * .40, w / n * .46, h * .20, LIT if (i + seed) % 2 == 0 else DARK)
        T.arch(x, h * .72, w / n * .50, h * .15, TRIM)
    for i in range(n):                                            # the little gables under the drum
        x = u + (i - (n - 1) / 2) * w / n
        T.arch(x, h - .2, w / n * .96, w / n * .75, TRIM); T.arch(x, h - .2, w / n * .56, w / n * .48, cols[0])
    z = h + w / n * .42
    T.rect(u - r * .56, u + r * .56, z, z + r * .62, TRIM)
    T.line([(u - r * .56, z + r * .30), (u + r * .56, z + r * .30)], dk(BRICK, .9), 1.2)
    onion(T, u, z + r * .62, r, dome, cols, **k)


def basil(C, x=-7., d=236., k=1.24):
    T = Tower(C, x, d, k)
    if not T.on:
        return
    W, R, G, Y, B, P = (232, 226, 212), (186, 62, 60), (58, 126, 92), (222, 178, 80), (66, 112, 172), (206, 112, 104)
    chapel(T, -20.5, 5.4, 15, 3.4, 6.2, (G, Y), 1, gores=10, twist=0.)
    chapel(T, 20.5, 5.4, 16, 3.5, 6.4, (G, W), 0, gores=8, twist=.0, chevron=1)
    chapel(T, -12.8, 7.6, 21.5, 5.0, 9.4, (G, W), 1, gores=8, twist=.75)
    chapel(T, 13.0, 7.6, 21.5, 5.1, 9.6, (R, W), 0, gores=9, twist=-.6)
    # the middle tower and its tent
    T.rect(-5.4, 5.4, 0, 25, BRICK)
    for z in (17.5, 21.5):
        T.rect(-5.6, 5.6, z, z + .6, TRIM)
    for i in range(3):
        T.arch(-3.4 + 3.4 * i, 18.4, 1.7, 2.7, LIT if i == 1 else DARK)
        T.arch(-3.6 + 3.6 * i, 24.6, 3.4, 2.8, TRIM); T.arch(-3.6 + 3.6 * i, 24.6, 2., 1.8, G)
    T.poly([(-5.0, 27), (5.0, 27), (1.35, 45), (-1.35, 45)], (190, 96, 66))
    for z in (30.5, 34, 37.5, 41):
        q = 5.0 - (z - 27) / 18 * 3.65
        T.poly([(-q, z), (0, z - 1.3), (q, z), (q - .12, z + .7), (0, z - .6), (-q + .12, z + .7)], TRIM, None)
    for s in (-.36, .36):
        T.line([(5.0 * s, 27), (1.35 * s, 45)], dk(BRICK, .8), DT)
    T.poly([(-5.0, 27), (5.0, 27), (1.35, 45), (-1.35, 45)], None, INK)
    T.rect(-1.5, 1.5, 45, 47.4, TRIM)
    onion(T, 0, 47.4, 2.3, 4.8, (GOLD, dk(GOLD, .84)), gores=6, twist=0.)
    # the nearer chapels, the gallery round the foot
    chapel(T, -6.4, 6.6, 15.5, 4.3, 8.0, (B, W), 0, gores=9, twist=.9)
    chapel(T, 6.2, 5.8, 13, 3.6, 6.4, (Y, G), 1, gores=8, twist=.2, chevron=1)
    T.rect(-25, 25, 0, 6.4, BRICK)
    for i in range(11):
        T.arch(-22.5 + 4.5 * i, .8, 2.7, 4.3, LIT if i not in (2, 7, 9) else DARK)
    T.rect(-25.4, 25.4, 6.2, 7.4, TRIM)
    T.poly([(-25.8, 7.3), (25.8, 7.3), (24.4, 9.0), (-24.4, 9.0)], SNOW)
    for u in (-17, 15.5):                                         # the two covered stairs with their pointed roofs
        T.rect(u - 3.2, u + 3.2, 0, 6.6, TRIM); T.arch(u, 0, 3.4, 5.2, LIT)
        T.poly([(u - 3.7, 6.6), (u + 3.7, 6.6), (u, 13.2)], GREEN)
        T.poly([(u - 3.7, 6.6), (u - 1.9, 9.8), (u - .6, 9.0), (u, 13.2), (u - 3.7, 6.6)], SNOW, None)


def clock_tower(C, x=47., d=196., k=1.22, clock=1, seed=0):
    """The Saviour Tower: brick, white stone trim, the black and gold clock at five to twelve, the green spire and the red star."""
    T = Tower(C, x, d, k)
    if not T.on:
        return
    T.rect(-7.6, 7.6, 0, 27, KREMLIN)
    for u in (-7.6, 6.4):
        T.rect(u, u + 1.2, 0, 27, dk(KREMLIN, .9))
    T.arch(0, 0, 5.6, 8.6, TRIM); T.arch(0, 0, 4.2, 7.4, LIT if clock else DARK)
    for z in (12.5, 18.5):
        for u in (-3.6, 0, 3.6):
            T.arch(u, z, 1.5, 3.2, LIT if (u == 0) == (z > 15) else DARK)
    T.rect(-8.1, 8.1, 24.6, 27.6, TRIM)
    for i in range(6):
        T.arch(-6.6 + 2.64 * i, 24.8, 1.5, 2.2, KREMLIN)
    for u in (-7.5, -4.5, -1.5, 1.5, 4.5, 7.5):                   # the row of stone points
        T.poly([(u - .75, 27.6), (u + .75, 27.6), (u + .5, 30.2), (u, 32.0), (u - .5, 30.2)], TRIM)
    T.rect(-5.8, 5.8, 27.6, 39, KREMLIN)
    T.rect(-6.1, 6.1, 38.2, 39.4, TRIM)
    if clock:
        T.disc(0, 33.4, 4.5, GOLD); T.disc(0, 33.4, 3.9, (30, 30, 36))
        for i in range(12):
            q = math.pi * i / 6
            T.line([(3.1 * math.sin(q), 33.4 + 3.1 * math.cos(q)), (3.7 * math.sin(q), 33.4 + 3.7 * math.cos(q))], GOLD, 1.7)
        for q, r in ((-math.pi / 6, 3.0), (-math.pi / 72, 2.1)):
            T.line([(0, 33.4), (r * math.sin(q), 33.4 + r * math.cos(q))], GOLD, 2.2)
    else:
        for u in (-3.2, 0, 3.2):
            T.arch(u, 30, 1.8, 6, LIT if u == 0 else DARK)
    for u in (-5.4, -1.8, 1.8, 5.4):
        T.poly([(u - .6, 39.4), (u + .6, 39.4), (u, 42.4)], TRIM)
    T.rect(-4.1, 4.1, 39.4, 46.6, KREMLIN)
    for u in (-2.6, 0, 2.6):
        T.arch(u, 40.4, 1.7, 5., LIT)
    T.rect(-4.5, 4.5, 46.2, 47.4, TRIM)
    T.poly([(-4.3, 47.4), (4.3, 47.4), (1.1, 60), (.35, 67.6), (-.35, 67.6), (-1.1, 60)], GREEN if clock else (196, 196, 190))
    for z in (50.6, 54.4, 57.8):
        q = 4.3 - (z - 47.4) / 12.6 * 3.2
        T.line([(-q, z), (q, z)], dk(GREEN, .66), DT)
    T.poly([(-4.3, 47.4), (-3.4, 47.4), (-.7, 60), (-1.1, 60)], SNOW, None)
    T.star(0, 70, 2.5)


def wall(C, A, B, h=11., merlons=1):
    """The Kremlin wall from A to B on the plan, its swallow-tailed teeth along the top."""
    L = math.hypot(B[0] - A[0], B[1] - A[1]); e = ((B[0] - A[0]) / L, (B[1] - A[1]) / L)
    at = lambda s, z: (A[0] + e[0] * s, A[1] + e[1] * s, G0 + z)                                # noqa: E731
    n = max(1, int(L / 12))
    for i in sorted(range(n), key=lambda i: -C.D(*at((i + .5) * L / n, 0)[:2])):
        a, b = i * L / n, (i + 1) * L / n
        D = C.D(*at((a + b) / 2, 0)[:2])
        if min(C.D(*at(a, 0)[:2]), C.D(*at(b, 0)[:2])) < 4:
            continue
        c = far(KREMLIN, D)
        m = int((b - a) / 3)
        for j in range(m):
            s = a + (j + .15) * (b - a) / m; w = (b - a) / m * .62
            C.quad([at(s, h - .1), at(s + w, h - .1), at(s + w, h + 2.6), at(s + w / 2, h + 1.7), at(s, h + 2.6)], c)
        C.quad([at(a, 0), at(b, 0), at(b, h), at(a, h)], c, None)
        C.seg(at(a, h), at(b, h)); C.seg(at(a, 0), at(b, 0))
        C.quad([at(a, h - 1.5), at(b, h - 1.5), at(b, h - 1.0), at(a, h - 1.0)], far(TRIM, D), None)


def fir(C, x, d, h, seed=0, lights=0):
    T = Tower(C, x, d)
    if not T.on:
        return
    r = random.Random(seed)
    c = (44, 78, 66) if lights else (38, 62, 58)
    T.rect(-.35, .35, 0, h * .12, (74, 54, 46))
    n = 5 if lights else 4
    for i in range(n):
        z0, z1 = h * (.07 + .80 * i / n), h * min(1., (.07 + .80 * i / n) + .40)
        w = h * .27 * (1 - i / n * .80) * r.uniform(.95, 1.05)
        T.poly([(-w, z0), (-w * .5, z0 + h * .03), (0, z0 - h * .015), (w * .5, z0 + h * .03), (w, z0), (0, z1)], c)
        T.poly([(-w * .92, z0 + h * .010), (-w * .52, z0 + h * .11), (-w * .40, z0 + h * .075), (-w * .55, z0 + h * .045)], SNOW, None)
    if lights:
        P = [(h * .27 * (1 - z) * u * .9, h * (.12 + z * .82)) for z, u in ((r.random() ** 1.3, r.uniform(-1, 1)) for _ in range(46))]
        T.dots(P[::2], 2.1); T.dots(P[1::2], 2.1, (226, 92, 84))
        T.star(0, h * 1.02, h * .055, GOLD)


def arcade(C, x=-43., d0=52., d1=222., h=20.):
    """The long shopping arcade down the left side: two rows of lit arches, every edge strung with light bulbs."""
    n = 17
    st = (d1 - d0) / n
    base = (196, 164, 116)
    at = lambda d, z: (x, d, G0 + z)                              # noqa: E731
    for i in reversed(range(n)):
        a, b = d0 + i * st, d0 + (i + 1) * st
        D = C.D(x, (a + b) / 2)
        if D < 8:
            continue
        big = i in (4, 8, 12)
        H = h + (5 if big else 0)
        C.quad([(x, a, G0 + H), (x, b, G0 + H), (x - 16, b, G0 + H + 2.6), (x - 16, a, G0 + H + 2.6)], far(SNOW, D * 1.5), INK)
        C.quad([at(a, 0), at(b, 0), at(b, H), at(a, H)], far(base, D), INK)
        for z in (9.6, h - 1.2):
            C.quad([at(a, z), at(b, z), at(b, z + .7), at(a, z + .7)], far(TRIM, D), None)
        m = (a + b) / 2
        for z, ht in ((1., 7.4), (11., 6.2)):
            w = st * .31
            P = [at(m - w, z), at(m - w, z + ht - w)] + [at(m - w * math.cos(q), z + ht - w + w * math.sin(q)) for q in [math.pi * j / 6 for j in range(1, 6)]] + [at(m + w, z + ht - w), at(m + w, z)]
            C.quad(P, far(LIT if (i * 7 + int(z)) % 5 else (150, 116, 84), D), INK)
            C.seg(at(m, z), at(m, z + ht), far((150, 104, 64), D), DT)
        for z in (9.95, h + .1) + ((H,) if big else ()):          # the strings of bulbs
            for j in range(5):
                q = C.pt(x, a + (j + .5) * st / 5, G0 + z)
                rr = max(1.1, 1250 * .20 / D)
                C.p.poly([(q[0] + rr * math.cos(v), q[1] + rr * math.sin(v)) for v in (0, 1.05, 2.09, 3.14, 4.19, 5.24)], BULB, None)


def tomb(C, x=38., d=128.):
    """The low stepped mausoleum in front of the wall: plain dark red stone."""
    for i, (w, z0, z1) in enumerate(((13, 0, 4.5), (10.5, 4.5, 7), (8, 7, 9.2), (4.5, 9.2, 11.4))):
        c = far((112, 46, 46), C.D(x, d))
        a = (x - w * .55, x + w * .4)
        C.quad([(a[0], d - w, G0 + z0), (a[1], d - w, G0 + z0), (a[1], d - w, G0 + z1), (a[0], d - w, G0 + z1)], c)
        C.quad([(a[0], d - w, G0 + z0), (a[0], d + w, G0 + z0), (a[0], d + w, G0 + z1), (a[0], d - w, G0 + z1)], dk(c, .86))
        C.quad([(a[0], d - w, G0 + z1), (a[1], d - w, G0 + z1), (a[1], d + w, G0 + z1), (a[0], d + w, G0 + z1)], far(SHADE, C.D(x, d)))


def senate(C, d0=70., d1=186., x=66., h=21.):
    """The long yellow palace inside the wall: white pilasters, lit windows, a snowy roof, the green dome."""
    if C.pc.cam_at[1] > 5:
        return
    T = Tower(C, x + 20, 150)
    T.rect(-9, 9, 20, 27, (214, 184, 118)); T.poly([(9 * math.cos(q), 27 + 9.5 * math.sin(q)) for q in [math.pi * i / 14 for i in range(15)]], GREEN); T.line([(0, 36.5), (0, 47)], (90, 90, 96), 1.4)
    n = 14
    for i in reversed(range(n)):
        a, b = d0 + (d1 - d0) * i / n, d0 + (d1 - d0) * (i + 1) / n
        D = C.D(x, (a + b) / 2)
        q = lambda s0, s1, z0, z1, c, line=INK: C.quad([(x, s0, G0 + z0), (x, s1, G0 + z0), (x, s1, G0 + z1), (x, s0, G0 + z1)], far(c, D), line)      # noqa: E731,B023
        q(a, b, 0, h, (206, 176, 112)); q(a, a + 1.2, 0, h, TRIM, None)
        for z in (11.8, 16.4):
            q(a + 3.2, b - 1.9, z, z + 3., LIT if (i * 3 + int(z)) % 4 else DARK)
        q(a, b, h - .9, h, TRIM, None)
        C.quad([(x, a, G0 + h), (x, b, G0 + h), (x + 22, b, G0 + h + 4), (x + 22, a, G0 + h + 4)], far(SNOW, D * 1.5))


# ================================================================================================ the words for places.py
@piece('moscow night', (400, 1, 90), {'swept': 'n'}, {'swept': 0}, band=True, ground=True)
def night(p, img, cam, a, t):
    C = City(p, a)
    pc = a['piece']
    p.poly([(-900, -1400), (1980, -1400), (1980, 3300), (-900, 3300)], SKY, None)
    r = random.Random(int(a.get('seed', 0)) + 5)
    for i, (y, h) in enumerate(((60, 90), (230, 60), (400, 80), (560, 46), (690, 40), (-160, 120))):      # long torn layers of cloud
        x0, n = r.uniform(-500, -100), 15
        w = r.uniform(900, 1500)
        x0 += (i % 2) * 500
        top = [(x0 + w * j / n, y - h * math.sin(math.pi * j / n) ** .7 * r.uniform(.25, .55)) for j in range(n + 1)]
        bot = [(x0 + w * j / n, y + h * math.sin(math.pi * j / n) ** .7 * r.uniform(.10, .30)) for j in range(n, -1, -1)]
        p.poly(top + bot, CLOUD[i % 3], None)
    cx, cd, _ = pc.cam_at
    B = []                                                        # the far city, a ring of plain roofs
    for i in range(64):
        q = 2 * math.pi * (i + r.uniform(-.3, .3)) / 64
        D = r.uniform(420, 620)
        B.append((cx + D * math.sin(q), cd + D * math.cos(q), r.uniform(26, 58), r.choice((34, 40, 46, 52, 60, 78)), i))
    for x, d, w, h, i in sorted(B, key=lambda v: -C.D(v[0], v[1])):
        T = Tower(C, x, d)
        if not T.on:
            continue
        rr = random.Random(i)
        c = mix((58, 64, 92), SKY, .25 if h > 50 else .1)
        T.poly([(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)], c, (32, 36, 56))
        if h > 70:                                                # one of the tall stepped ones, with its needle
            T.poly([(-w * .28, h), (w * .28, h), (w * .22, h + 22), (w * .06, h + 26), (0, h + 52), (-w * .06, h + 26), (-w * .22, h + 22)], c, (32, 36, 56))
        for _ in range(int(w / 7)):
            u, z = rr.uniform(-.42, .42) * w, rr.uniform(.45, .92) * h
            T.rect(u, u + 2.4, z, z + 2.6, (206, 170, 110), None)
    # the square
    q = pc.poly3([(-700, G0, 6), (700, G0, 6), (700, G0, 900), (-700, G0, 900)]) or pc.poly3([(-700, G0, -900), (700, G0, -900), (700, G0, 2), (-700, G0, 2)])
    if q:
        p.poly(q, (84, 90, 112), None)
    for i in range(70):
        x, d = r.uniform(-42, 44), 60 + 190 * r.random() ** 1.2
        w, l = r.uniform(3, 11), r.uniform(4, 13)
        if C.D(x, d) < 20 or a['swept'] and d < 176:              # a parade has its square swept
            continue
        P = [(x + w * math.cos(v) * r.uniform(.7, 1.1), G0, d + l * math.sin(v) * r.uniform(.7, 1.1)) for v in [2 * math.pi * j / 9 for j in range(9)]]
        s = pc.poly3(P)
        if s:
            p.poly(s, (150, 160, 184) if i % 3 else (120, 130, 156), None)
    if a['swept']:                                                # the paviours' courses, and the painted lines the lanes keep to
        for d in range(54, 176, 4):
            C.quad([(-46, d, G0), (46, d, G0), (46, d + .16, G0), (-46, d + .16, G0)], (76, 82, 103), None)
        rr = random.Random(9)
        for d, n in ((405, 17), (350, 15), (300, 13)):            # the streets beyond, row on row of snowy roofs
            for i in range(n):
                x, w, h = -190 + 400 * (i + rr.uniform(-.25, .25)) / n, rr.uniform(20, 34), rr.uniform(9, 19)
                T = Tower(C, x, d)
                if T.on and abs(T.x0 - 540) < 900:
                    T.rect(-w / 2, w / 2, 0, h, (70, 74, 100), (44, 48, 70)); T.poly([(-w / 2 - .6, h), (w / 2 + .6, h), (w / 2 - 3, h + 3.4), (-w / 2 + 3, h + 3.4)], (142, 152, 178), (44, 48, 70))
                    for u in range(int(-w / 2) + 3, int(w / 2) - 2, 4):
                        for z in (h * .28, h * .66):
                            T.rect(u, u + 1.7, z, z + 2.2, (214, 176, 112) if rr.random() < .45 else (52, 56, 80), None)
        for d in (70.5, 85.5, 104.5):
            for x in range(-46, 46, 8):
                C.quad([(x, d, G0), (x + 4.5, d, G0), (x + 4.5, d + .5, G0), (x, d + .5, G0)], (150, 158, 178), None)
        return
    for i in range(34):                                           # people far below: a coat, a head, a hat or none
        x, d = r.uniform(-34, 30), 86 + 130 * r.random()
        T = Tower(C, x, d)
        if T.on:
            c = r.choice(((38, 42, 60), (70, 48, 52), (52, 62, 60), (92, 84, 80), (44, 52, 84)))
            T.poly([(-.42, 0), (.42, 0), (.34, 1.4), (-.34, 1.4)], c, None); T.disc(0, 1.66, .27, (206, 170, 146), None, n=8)


@piece('red square', (130, 200, 80), band=True)
def square(p, img, cam, a, t):
    C = City(p, a)
    J = [(C.D(76, 168), lambda: senate(C)), (C.D(-7, 236), lambda: basil(C)), (C.D(47, 196), lambda: clock_tower(C)), (C.D(47, 125), lambda: wall(C, (48, 190), (47, 44))), (C.D(38, 126), lambda: tomb(C)),
         (C.D(-43, 130), lambda: arcade(C)), (C.D(15, 172), lambda: fir(C, 15, 172, 21, 4, 1)), (C.D(34, -200), lambda: clock_tower(C, 34., -200., 1.1, 0))]
    J += [(C.D(42.5, 66 + 9.4 * i) - 1.5, lambda i=i: fir(C, 42.5, 66 + 9.4 * i, 9.5 + (i * 37 % 5) * .5, i)) for i in range(13) if not 5 <= i <= 7]
    for D, draw in sorted(J, key=lambda q: -q[0]):
        if D > 6:
            draw()


# ================================================================================================ the parade
OLIVE, OLIVE2, TUBE, RUBBER, STEEL = (82, 98, 78), (114, 130, 104), (104, 122, 98), (34, 35, 40), (120, 124, 126)
FLESH = (208, 168, 142)
UNITS = (dict(coat=(98, 108, 126), hat=(150, 154, 162), leg=(40, 42, 52)), dict(coat=(38, 44, 66), hat=(224, 226, 230), leg=(28, 30, 42)), dict(coat=(96, 102, 76), hat=(74, 80, 60), leg=(40, 42, 40)),
         dict(coat=(108, 116, 132), hat=(74, 128, 178), leg=(48, 54, 70)))      # grey greatcoats and fur hats; sailors; olive; blue berets
STRIDE = .95                                                     # metres to a step, one step to a beat


def prism(C, prof, d0, d1, side, top, end=None, line=INK, w=DT):
    """A thing with one outline all through, standing across the picture: prof [(x, z above the square)] round its near face, from d0 (near) to d1. Its top and ends first, then the face."""
    n = len(prof)
    area = sum(prof[i][0] * prof[(i + 1) % n][1] - prof[(i + 1) % n][0] * prof[i][1] for i in range(n))
    for i in range(n):
        (xa, za), (xb, zb) = prof[i], prof[(i + 1) % n]
        nx, nz = ((zb - za), -(xb - xa)) if area > 0 else (-(zb - za), (xb - xa))
        L = math.hypot(nx, nz) or 1
        if nz / L > .3:
            c = top
        elif nz / L > -.3:
            c = end or dk(side, .84)
            if nx * (C.pc.cam_at[0] - xa) <= 0:                   # turned from us
                continue
        else:
            continue
        C.quad([(xa, d0, G0 + za), (xb, d0, G0 + zb), (xb, d1, G0 + zb), (xa, d1, G0 + za)], c, line, w)
    C.quad([(x, d0, G0 + z) for x, z in prof], side, line, w)


def ring(x, z, r, n=14, a0=0.):
    return [(x + r * math.cos(a0 + 2 * math.pi * i / n), z + r * math.sin(a0 + 2 * math.pi * i / n)) for i in range(n)]


def face(C, P, d, c, line=INK, w=DT):
    C.quad([(x, d, G0 + z) for x, z in P], c, line, w)


def wheel(C, x, d, r, gone, hub, bolts=5):
    """A wheel that rolls: gone, metres driven."""
    face(C, ring(x, r, r, 16), d, RUBBER)
    face(C, ring(x, r, r * .58, 12), d, hub, None)
    q = -gone / r
    for i in range(bolts):
        a = q + 2 * math.pi * i / bolts
        face(C, ring(x + r * .36 * math.cos(a), r + r * .36 * math.sin(a), r * .13, 5), d, RUBBER, None)


def shadow(C, x0, x1, d0, d1):
    C.quad([(x0, d0 - .7, G0), (x1, d0 - .7, G0), (x1 + .4, d1, G0), (x0 + .4, d1, G0)], (58, 62, 82), None)


def tank(C, x, d, gone, seed=0):
    """A main battle tank side on, driving to the right, its commander up in the hatch saluting."""
    D = C.D(x, d)
    if abs(x) > 540 / 1250 * D + 12:
        return
    o, o2 = far(OLIVE, D * .8), far(OLIVE2, D * .8)
    X = lambda P: [(x + u, z) for u, z in P]                      # noqa: E731
    W = 3.4
    shadow(C, x - 3.6, x + 3.6, d, d + W)
    prism(C, X([(-3.0, .08), (2.7, .08), (3.45, .62), (3.3, .98), (-3.4, .98), (-3.5, .55)]), d, d + W, RUBBER, RUBBER)      # the track
    for i in range(16):                                           # its links go round
        u = -3.0 + ((i * .37 - gone) % 5.9)
        face(C, X([(u, .02), (u + .16, .02), (u + .16, .16), (u, .16)]), d, (92, 94, 98), None)
    for i in range(6):
        wheel(C, x - 2.35 + i * .93, d, .36, gone, mix(o, STEEL, .3), 4)
    prism(C, X([(-3.55, .84), (3.0, .84), (3.62, 1.02), (2.55, 1.46), (-3.55, 1.46)]), d - .04, d + W, o, o2)
    for u in (-2.3, -1.05, .2, 1.45):                             # the skirt's plates
        C.seg((x + u, d - .04, G0 + .84), (x + u, d - .04, G0 + 1.30), dk(o, .7))
    m = d + W / 2
    y = 1.98
    C.quad([(x + 1.0, m, G0 + y - .11), (x + 5.9, m, G0 + y - .02), (x + 5.9, m, G0 + y + .15), (x + 1.0, m, G0 + y + .13)], o2)
    C.quad([(x + 3.2, m, G0 + y - .13), (x + 4.0, m, G0 + y - .13), (x + 4.0, m, G0 + y + .20), (x + 3.2, m, G0 + y + .20)], o)
    prism(C, X([(-2.0, 1.46), (1.1, 1.46), (1.75, 1.72), (1.1, 2.24), (-1.6, 2.30), (-2.3, 1.95)]), d + .55, d + W - .5, o, o2)
    star(C, x - .45, d + .54, 1.86, .24)
    man(C, x - .35, m, 2.34, UNITS[2], salute=1)


def star(C, x, d, z, r, c=STAR):
    face(C, [(x + (r if i % 2 == 0 else r * .42) * math.sin(math.pi * i / 5), z + (r if i % 2 == 0 else r * .42) * math.cos(math.pi * i / 5)) for i in range(10)], d, c, None)


def man(C, x, d, z, U, salute=0):
    """Somebody from the waist up in a hatch."""
    f = lambda P, c: face(C, [(x + u, z + v) for u, v in P], d, c, None)                          # noqa: E731
    f([(-.27, 0), (.27, 0), (.24, .52), (.10, .62), (-.10, .62), (-.24, .52)], U['coat'])
    f([(u, v + .78) for u, v in ring(0, 0, .15, 8)], FLESH)
    f([(-.19, .82), (.19, .82), (.17, 1.0), (-.17, 1.0)], (52, 56, 48))
    if salute:
        f([(.20, .50), (.46, .56), (.18, .88), (.12, .80), (.32, .60), (.18, .40)], U['coat'])


def launcher(C, x, d, gone):
    """A mobile missile launcher side on, driving to the right: eight axles, the low cab, the great tube along its back and out over the cab."""
    D = C.D(x, d)
    if abs(x) > 540 / 1250 * D + 14:
        return
    o, o2, tb = far(OLIVE, D * .8), far(OLIVE2, D * .8), far(TUBE, D * .8)
    X = lambda P: [(x + u, z) for u, z in P]                      # noqa: E731
    W = 3.3
    shadow(C, x - 10.4, x + 10.6, d, d + W)
    prism(C, X([(-10.4, 1.0), (10.0, 1.0), (10.0, 1.95), (-10.4, 1.95)]), d, d + W, o, o2)
    for i in range(8):                                            # eight axles, nearly shoulder to shoulder, the last a little ahead under the cab
        wheel(C, x - 9.3 + i * 2.13 + (1.2 if i == 7 else .4 if i > 4 else 0), d - .05, .82, gone, mix(o, STEEL, .25))
    for u in range(-9, 8, 2):                                     # the lockers along its side
        C.seg((x + u + .6, d, G0 + 1.55), (x + u + .6, d, G0 + 1.95), dk(o, .66))
    prism(C, X([(8.5, .75), (10.9, .75), (11.1, 1.6), (10.75, 2.62), (8.5, 2.62)]), d, d + W, o, o2)                      # the cab, low under the nose
    face(C, X([(9.75, 1.72), (10.82, 1.72), (10.58, 2.42), (9.75, 2.42)]), d, (186, 204, 214)); face(C, X([(8.75, 1.72), (9.5, 1.72), (9.5, 2.42), (8.75, 2.42)]), d, (186, 204, 214))
    face(C, X([(10.7, .95), (11.05, .95), (11.05, 1.25), (10.7, 1.25)]), d, BULB, None)
    m, z, r = d + W / 2, 3.12, 1.0
    for u in (-8.0, -3.0, 2.2, 6.6):                              # the cradles
        prism(C, X([(u - .35, 1.95), (u + .35, 1.95), (u + .35, 2.6), (u - .35, 2.6)]), d + .3, d + W - .3, dk(o, .9), o)
    R = 1.24                                                      # the fat collar and the domed nose, standing out over the cab
    nose = [(9.6 + 2.6 * math.sin(q), z + .1 + R * math.cos(q)) for q in [math.pi * i / 10 for i in range(11)]]
    face(C, X([(-10.9, z - r), (-10.9, z + r), (5.6, z + r), (5.6, z - r)]), m, tb)
    face(C, X([(-10.9, z + r * .40), (-10.9, z + r), (5.6, z + r), (5.6, z + r * .40)]), m, mix(tb, (232, 236, 226), .24), None)         # its top, lighter
    face(C, X([(5.4, z + .1 - R), (5.4, z + .1 + R)] + nose), m, tb)
    face(C, X([(5.4, z + .1 + R * .40), (5.4, z + .1 + R), (9.6, z + .1 + R), (11.9, z + .1 + R * .40)]), m, mix(tb, (232, 236, 226), .24), None)
    face(C, X([(5.4, z + .1 - R), (5.4, z + .1 + R)] + nose), m, None)
    C.seg((x + 9.6, m, G0 + z + .1 - R), (x + 9.6, m, G0 + z + .1 + R), dk(tb, .6))
    for u in (-9.6, -6.4, -3.2, 0., 3.2):                         # the bands round it
        face(C, X([(u - .22, z - r - .05), (u + .22, z - r - .05), (u + .22, z + r + .05), (u - .22, z + r + .05)]), m, dk(tb, .82))
    star(C, x + 1.9, m, z - .05, .50)


def trooper(C, x, d, U, ph, legs=1, rifle=1, k=1.):
    """One soldier side on, marching to the right. ph: steps taken; the leading leg goes straight up in front."""
    f = lambda P, c: face(C, [(x + u * k, z * k) for u, z in P], d, c, None)                      # noqa: E731
    s = math.sin(math.pi * ph)
    bob = .035 * abs(s)
    if legs:
        for sg in (-1, 1):
            th = math.radians(14 + 36 * s * sg) if s * sg > 0 else math.radians(20 * s * sg)
            hx, hz, L = 0., .84 + bob, .82
            ax, az = hx + L * math.sin(th), hz - L * math.cos(th)
            nx, nz = math.cos(th) * .085, math.sin(th) * .085
            f([(hx - nx, hz - nz), (hx + nx, hz + nz), (ax + nx, az + nz), (ax + nx + .16 * math.cos(th), az + nz + .16 * math.sin(th) - .02), (ax - nx, az - nz - .03)], U['leg'] if sg > 0 else dk(U['leg'], .8))
    f([(-.24, .74 + bob), (.24, .74 + bob), (.19, 1.44 + bob), (.08, 1.54 + bob), (-.10, 1.54 + bob), (-.20, 1.42 + bob)], U['coat'])
    if legs:                                                      # the belt, and the arm that swings across
        f([(-.225, .98 + bob), (.225, .98 + bob), (.22, 1.05 + bob), (-.22, 1.05 + bob)], (222, 222, 218))
        q = math.radians(-34 * s + 8)
        ex, ez = .30 * math.sin(q), 1.40 + bob - .30 * math.cos(q)
        q2 = q + math.radians(50 if s < 0 else 12)
        gx, gz = ex + .28 * math.sin(q2), ez - .28 * math.cos(q2)
        f([(-.07, 1.42 + bob), (.07, 1.42 + bob), (ex + .06, ez), (gx + .05, gz), (gx - .05, gz), (ex - .06, ez)], dk(U['coat'], .78))
        f(ring(gx, gz, .06, 6), (236, 236, 232))
    f(ring(.02, 1.66 + bob, .125, 8), FLESH)
    f([(-.17, 1.68 + bob), (.13, 1.70 + bob), (.17, 1.86 + bob), (-.15, 1.88 + bob)], U['hat'])
    if rifle:
        f([(-.13, 1.30 + bob), (-.09, 1.28 + bob), (-.24, 2.10 + bob), (-.28, 2.10 + bob)], (60, 48, 44))


FLAGS = (((236, 236, 240), (66, 96, 168), (196, 52, 56)), ((186, 40, 46),) * 3)


def flag(C, x, d, z0, h, w, kind, t, seed=0, lean=0.):
    """A flag on its pole, blowing to the left behind whoever carries it."""
    top = z0 + h
    C.seg((x, d, G0 + z0), (x + lean, d, G0 + top + .15), (214, 190, 130), 1.4)
    n, hh = 7, w * .64
    def e(i, v):                                                  # noqa: E306
        u = i / n
        return x + lean * (1 - .3 * v) - w * u, top - hh * v - .10 * w * u * math.sin(6.3 * (u * 1.1 - t * 1.25) + seed) - .05 * w * u
    for j, c in enumerate(FLAGS[kind]):
        a, b = j / 3, (j + 1) / 3
        face(C, [e(i, a) for i in range(n + 1)] + [e(i, b) for i in reversed(range(n + 1))], d, c, None)
    face(C, [e(i, 0) for i in range(n + 1)] + [e(i, 1) for i in reversed(range(n + 1))], d, None, INK, .8)


def block(C, x, d, U, ph, t, cols=9, rows=6, bearer=1, seed=0):
    """A block of marching troops, x its middle, d its nearest file: `cols` ranks along the way it goes, `rows` files deep, and three flags in front."""
    D = C.D(x, d)
    if abs(x) > 540 / 1250 * D + 13:
        return
    gx, gd = 1.28, 1.35
    C.quad([(x - cols * gx / 2 - .3, d - .5, G0), (x + cols * gx / 2, d - .5, G0), (x + cols * gx / 2, d + rows * gd - .4, G0), (x - cols * gx / 2 - .3, d + rows * gd - .4, G0)], (64, 69, 89), None)
    r = random.Random(seed)
    for j in reversed(range(rows)):
        V = dict(U, coat=mix(U['coat'], (30, 34, 50), .05 * j + (.05 if j % 2 else 0)))
        for i in range(cols):
            trooper(C, x + (i - (cols - 1) / 2) * gx + r.uniform(-.03, .03), d + j * gd, V, ph, legs=1, rifle=1, k=r.uniform(.98, 1.03))
        if bearer and j == rows // 2:
            for q in (-1, 0, 1):
                fx, fd = x + cols * gx / 2 + 1.9 + (q + 1) * 2.4, d + rows * gd / 2 + q * .5
                trooper(C, fx, fd, U, ph, rifle=0)
                flag(C, fx + .25, fd, 1.0, 2.9, 1.95, 0 if q else 1, t, 2.1 * q + seed)


def lane(t, speed, gap, off, lo=-60., hi=60.):
    """Where the things of one endless column are now."""
    x0 = (off + speed * t) % gap
    n = int((hi - lo) / gap) + 2
    return [(int(math.floor((off + speed * t) / gap)) - i, lo + x0 + i * gap) for i in range(n)]


@piece('red square parade', (90, 130, 6), {'song from': 'n'}, {'song from': 36.1733}, band=True, moves=True)
def parade(p, img, cam, a, t):
    C = City(p, a)
    if C.pc.cam_at[1] > 5:                                        # the lens is turned the other way
        return
    t = t or 0.
    b = BEAT(a['song from'], t)
    r = random.Random(21)
    for i in range(150):                                          # the crowd: along the arcade, along the wall, at the far end, arms up in time
        if i < 60:
            x, d = r.uniform(-41.5, -36), 106 + 96 * r.random()
        elif i < 90:
            x, d = r.uniform(24, 33), 150 + 44 * r.random()
        else:
            x, d = r.uniform(-30, 22), r.uniform(188, 200)
        c = r.choice(((128, 60, 62), (70, 48, 52), (62, 96, 100), (150, 132, 96), (74, 88, 134), (186, 182, 176)))
        up = .10 * abs(math.sin(math.pi * (b / 2 + (i % 3) * .06)))
        q = r.random()
        T = lambda P, c, x=x: face(C, [(x + u, z + up) for u, z in P], d, c, None)                # noqa: E731,B023
        T([(-.36, 0), (.36, 0), (.28, 1.42), (-.28, 1.42)], c); T(ring(0, 1.64, .24, 6), FLESH)
        if q < .4:
            sw = .5 * math.sin(math.pi * b + i)
            T([(.2, 1.3), (.34, 1.3), (.50 + sw * .3, 2.5), (.42 + sw * .3, 2.5)], c)
            T([(.46 + sw * .3, 2.4), (1.4 + sw * .5, 2.5), (1.4 + sw * .5, 3.1), (.46 + sw * .3, 3.0)], STAR if q < .2 else (236, 236, 240))
    for d, X in ((148, (-22, -7, 8)), (120, (-29, -13, 3, 19))):  # the blocks that stand and mark time, their flags over them
        for n, x in enumerate(X):
            U = UNITS[(n + d) % 4]
            C.quad([(x - 6, d - .8, G0), (x + 6, d - .8, G0), (x + 6, d + 11, G0), (x - 6, d + 11, G0)], (66, 71, 92), None)
            for j in reversed(range(6)):
                for i in range(10):
                    k = .10 * abs(math.sin(math.pi * b / 1.)) * (1 if (i + j) % 2 else .6)
                    xx, dd = x - 5.4 + i * 1.2, d + j * 1.9
                    f = lambda P, c: face(C, [(xx + u, z + k) for u, z in P], dd, c, None)        # noqa: E731,B023
                    f([(-.33, 0), (.33, 0), (.27, 1.48), (-.27, 1.48)], mix(far(U['coat'], d), (30, 34, 50), .06 * j)); f(ring(0, 1.64, .18, 6), FLESH); f([(-.22, 1.68), (.22, 1.68), (.2, 1.92), (-.2, 1.92)], U['hat'])
            for q in (-1, 1):
                flag(C, x + q * 4.6, d - 1.2, .9, 4.2, 3.4, (n + (q > 0)) % 2, t, n + q)
    for n, x in lane(t, 3.6, 29., 20.):
        launcher(C, x, 93., 3.6 * t)
    for n, x in lane(t, 5.2, 14.5, 6.):
        tank(C, x, 76.5, 5.2 * t, n)
    for n, x in lane(b, STRIDE, 23., 15.):
        block(C, x, 60.5, UNITS[n % 4], b, t, seed=n)


_BEATS = []


def BEAT(frm, t):
    """Beats of the song gone by at a film time (the same count as songs.Song.beat, without loading the track)."""
    if not _BEATS:
        _BEATS.append(np.array(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audio', 'auld-lang-syne.beats.json'), encoding='utf-8'))['beats'], float))
    return float(np.interp(t + frm, _BEATS[0], np.arange(len(_BEATS[0]))))


@piece('moscow terrace', (16, 6, 9), {'wall': 'n', 'corner': 'n', 'shift': 'n'}, {'wall': 1, 'corner': 1.30, 'shift': 0.}, band=True)
def terrace(p, img, cam, a, t):
    """The balcony's floor (d -1.2 to 4.9 on the plan) and the front of the building at d -1.2, its corner at x `corner` + `shift` (its door, windows and lanterns move with it)."""
    C = City(p, a); pc = a['piece']
    r = random.Random(11)
    d0, d1 = -1.2, 5.0
    if pc.cam_at[1] > d1:                                         # looking back: the end of the balcony beside the building
        _balusters(C, (a['corner'] + a['shift'], d0), (3.7, d0), 5)
        _balusters(C, (3.7, d0), (3.7, d1 - .3), 9)
    C.quad([(-8, d0, 0), (8, d0, 0), (8, d1, 0), (-8, d1, 0)], (146, 142, 140), None)
    for i in range(-6, 7):                                        # flagstones
        C.quad([(i * 1.2 - .006, d0, 0), (i * 1.2 + .006, d0, 0), (i * 1.2 + .006, d1, 0), (i * 1.2 - .006, d1, 0)], (104, 100, 104), None)
    for d in (0., 1.2, 2.4, 3.6):
        C.quad([(-8, d - .007, 0), (8, d - .007, 0), (8, d + .007, 0), (-8, d + .007, 0)], (104, 100, 104), None)
    P = [(-8, 5.0, 0)] + [(-8 + i * .4, 4.42 - .10 * r.random() - .06 * math.sin(i * .9), 0) for i in range(41)] + [(8, 5.0, 0)]      # snow lying against the parapet
    C.quad(P, SNOW, None)
    if not a['wall'] or pc.cam_at[1] < d0 + .3:
        return
    front(C, a['corner'], d0, a['shift'])


def front(C, x1, d, o=0.):
    """The building's stone front, seen from the square's side."""
    x0 = -8.
    R = lambda a, b, z0, z1, c, line=INK, w=DT, dd=0.: C.quad([(a + o, d + dd, z0), (b + o, d + dd, z0), (b + o, d + dd, z1), (a + o, d + dd, z1)], c, line, w)      # noqa: E731
    R(x0, x1, 0, 12, STONE)
    for z in [.62 + .56 * i for i in range(20)]:                  # courses of stone
        R(x0, x1, z - .006, z + .006, dk(STONE, .84), None)
    r = random.Random(3)
    for i in range(20):
        for j in range(9):
            x = x1 - .5 - j * 1.1 - (i % 2) * .55 + r.uniform(-.08, .08)
            if x > x0:
                R(x - .006, x + .006, .62 + .56 * i, .62 + .56 * (i + 1), dk(STONE, .84), None)
    R(x0, x1 + .05, 0, .62, dk(STONE, .86))
    pale = mix(STONE, (236, 228, 210), .45)
    for x in (x1 - .20, -1.42, -3.6):
        if 1:
            R(x - .17, x + .17, .62, 4.5, pale); R(x - .23, x + .23, .62, .86, pale); R(x - .23, x + .23, 4.28, 4.5, pale)
    R(x0, x1 + .16, 4.5, 4.86, pale); R(x0, x1 + .26, 4.86, 5.06, pale)
    R(x0, x1 + .26, 5.06, 5.16, SNOW)

    def opening(x, w, z0, h, door=0):
        """A round-headed door or window, warm inside, with its stone surround."""
        def arch(w, z0, h, c, line=INK, lw=DT, x_=x):
            q, x = w / 2, x_ + o
            C.quad([(x - q, d, z0), (x - q, d, z0 + h - q)] + [(x - q * math.cos(v), d, z0 + h - q + q * math.sin(v)) for v in [math.pi * j / 12 for j in range(1, 12)]] + [(x + q, d, z0 + h - q), (x + q, d, z0)], c, line, lw)
        arch(w + .34, z0, h + .17, pale); arch(w, z0, h, (86, 58, 44)); arch(w - .16, z0 + (.0 if door else .08), h - (.08 if door else .16), LIT)
        wood = (86, 58, 44)
        top = z0 + h - w / 2
        R(x - .035, x + .035, z0, z0 + h - .06, wood); R(x - w / 2, x + w / 2, top - .04, top + .05, wood)
        for z in ((.95, 1.75) if door else (z0 + (top - z0) * .5,)):
            R(x - w / 2 + .06, x + w / 2 - .06, z - .02, z + .02, wood, None)
        if door:
            R(x - w / 2 + .06, x - .04, z0, .62, (112, 76, 56)); R(x + .04, x + w / 2 - .06, z0, .62, (112, 76, 56))
        else:
            R(x - w / 2 - .26, x + w / 2 + .26, z0 - .16, z0, pale); R(x - w / 2 - .24, x + w / 2 + .24, z0, z0 + .07, SNOW, INK)
    opening(0., 1.46, 0., 3.55, 1)
    opening(-2.38, 1.06, 1.0, 2.55); opening(-4.8, 1.06, 1.0, 2.55)
    for x in (0., -2.38, -4.8):
        opening(x, 1.0, 6.3, 2.3)
    for x in (.92, -.92):                                       # a lantern on each side of the door
        R(x - .03, x + .03, 2.62, 2.84, (52, 48, 50)); R(x - .11, x + .11, 2.20, 2.56, BULB); R(x - .14, x + .14, 2.55, 2.64, (52, 48, 50)); R(x - .13, x + .13, 2.13, 2.21, (52, 48, 50))
        R(x - .012, x + .012, 2.2, 2.56, (52, 48, 50), None)


def _balusters(C, A, B, n, top=1.0):
    """A stretch of balustrade from A to B on the plan: a base, n turned balusters, the broad rail with snow along it."""
    L = math.hypot(B[0] - A[0], B[1] - A[1]); e = ((B[0] - A[0]) / L, (B[1] - A[1]) / L)
    at = lambda s, z, o=0.: (A[0] + e[0] * s - e[1] * o, A[1] + e[1] * s + e[0] * o, z)           # noqa: E731
    pale = mix(STONE, (236, 228, 210), .30)
    strip = lambda s0, s1, z0, z1, c, line=INK: C.quad([at(s0, z0), at(s1, z0), at(s1, z1), at(s0, z1)], c, line, DT)      # noqa: E731
    strip(0, L, 0, .16, pale)
    for i in range(n):
        s = (i + .5) * L / n
        P = [(.055, .16), (.055, .20), (.035, .23), (.078, .36), (.084, .43), (.060, .56), (.034, .70), (.052, .74), (.052, .80)]
        C.quad([at(s - w, z) for w, z in P] + [at(s + w, z) for w, z in reversed(P)], pale)
    strip(0, L, .80, top, pale)
    return at


@piece('moscow parapet', (8, .3, 1.05), {'post': 'n'}, {'post': 1.95}, band=True)
def parapet(p, img, cam, a, t):
    """The balustrade along the front of the balcony, its posts every `post` * 2 metres, snow along the rail."""
    C = City(p, a); pc = a['piece']
    d = pc.mid[1]
    w = a['post']
    pale = mix(STONE, (236, 228, 210), .30)
    for k in (-2, -1, 0, 1, 2):
        x0, x1 = (2 * k - 1) * w + .19, (2 * k + 1) * w - .19
        _balusters(C, (x0, d), (x1, d), 13)
    for k in (-5, -3, -1, 1, 3, 5):
        x = k * w
        C.quad([(x - .20, d, 0), (x + .20, d, 0), (x + .20, d, 1.0), (x - .20, d, 1.0)], pale)
        C.quad([(x - .12, d, .24), (x + .12, d, .24), (x + .12, d, .74), (x - .12, d, .74)], dk(pale, .94))
    C.quad([(-11, d, .98), (11, d, .98), (11, d, 1.06), (-11, d, 1.06)], pale)
    r = random.Random(8)
    n = 90
    P = [(-11 + 22 * i / n, d, 1.075 + .045 * r.random() + .018 * math.sin(i * 1.3)) for i in range(n + 1)]
    Q = [(-11 + 22 * i / n, d, 1.045 - .022 * r.random()) for i in range(n, -1, -1)]
    C.quad(P + Q, SNOW)


@piece('falling snow', (1, 1, 1), {'near': 'n', 'n': 'n'}, {'near': 0, 'n': 150}, band=True, moves=True)
def snow(p, img, cam, a, t):
    """Thin dry snow, slowly down and a little to one side. Twelve drawings a second."""
    T = math.floor((t or 0) * 12) / 12
    r = random.Random(int(a.get('seed', 0)) * 13 + (7 if a['near'] else 1))
    for i in range(int(a['n'])):
        D = r.uniform(2.2, 4.) if a['near'] else r.uniform(7, 40)
        x0, y0, sway, k = r.uniform(0, 1300), r.uniform(0, 2100), r.random() * 6.3, 1250 / D
        size = min(5.2, .0068 * k * r.uniform(.8, 1.2)) if a['near'] else max(1.5, min(3.4, .016 * k * r.uniform(.8, 1.3)))
        v = max(26., min(150., .62 * k * r.uniform(.8, 1.2)))
        x = (x0 + .22 * v * T + 9 * math.sin(T * 1.1 + sway)) % 1300 - 110
        y = (y0 + v * T) % 2100 - 90
        q = r.random() * 6.3
        p.poly([(x + size * math.cos(q + j * 1.257) * (1 if j % 2 else .84), y + size * math.sin(q + j * 1.257)) for j in range(5)], SNOW, None)
