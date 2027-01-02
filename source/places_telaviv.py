#!/usr/bin/env python3
"""MAP  places_telaviv: Tel Aviv from a distance before dawn, interceptors twirling up to meet falling missiles (This Again shot 5, 2 Jan 2027). Flat shapes, one line, a still camera.
Staged from Sam's own photo, written out in notes/this-again.md "References as checklists"; second view: telaviv-today in references/this-again/sources.tsv.

  paint(img, t) ........ the whole picture, t = seconds of the shot (0 to about 7)
  START ................ [seconds on the film's clock when the shot begins]; or the word `start` in the places file: `telaviv: x -200 to 200, z 0 to 200, depth 900, start 29.5`
  RAID ................. the falling ones: (where it enters, where it is hit, when, how big the burst is). Times sit on beats of .375 s: change them here
  BATTERY .............. the interceptors: (who it meets in RAID, or None and its own end time; seconds in the air; its way, as shares of the page; how wide it twirls; dots to a twirl)
  Flight ............... one thing's way, worked out once: at(t), trail(t); every trail thins for LIFE seconds and stays, so the sky fills
  city(far, near) ...... towers and low flats in metres, far to near; the launchers stand behind the roofs at 800 m, so the trails are laid between the two
    python3 source/places_telaviv.py OUT.jpg T [T ...]      stills in the house look, side by side
"""
import functools
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blast as B                # noqa: E402
import houseline                 # noqa: E402
import rustic                    # noqa: E402
from ink import INK              # noqa: E402

START = [0.]
BEAT = .375
W, H = 1080, 1920
EYE, HORIZON, LENS = 45., 1530., 2600.        # a camera on a roof 45 m up: metres at d metres away are LENS / d dots
LAUNCH, LAUNCH_D = (.81, .872), 800.          # where the battery stands on the page, and how far off it is
LIFE = 9.                                     # seconds before a trail is gone altogether

SKY = [(15, 17, 27), (20, 24, 36), (27, 33, 48), (36, 44, 61), (48, 58, 76), (63, 74, 93), (82, 91, 108)]
SKY_AT = [0, 250, 520, 790, 1030, 1230, 1400]
CLOUD = (72, 80, 97)
GROUND, LEAF = (38, 40, 48), [(36, 48, 44), (44, 58, 50)]
LIT = [(246, 200, 116), (236, 172, 88), (250, 226, 168), (246, 200, 116), (198, 214, 218)]
DARKWIN = (34, 38, 50)
WALLS = [(104, 98, 96), (88, 86, 92), (118, 110, 102), (76, 78, 90), (96, 88, 88), (128, 118, 106)]
TRAIL = [(.10, (255, 248, 228), 7), (.5, (252, 232, 184), 6), (1.3, (244, 214, 156), 5), (2.8, (218, 190, 144), 4), (5., (186, 168, 138), 3), (LIFE, (146, 138, 126), 2)]


def dk(c, f):
    return tuple(int(v * f) for v in c)


# ------------------------------------------------------------------------------------------------ the pen
class Pen:
    """Flat shapes on an array; points are dots of the 1080 page."""
    def __init__(self, a):
        self.a, self.k = a, a.shape[1] / W

    def q(self, pts):
        return np.round(np.asarray(pts, float) * self.k * 16).astype(np.int32)

    def wide(self, lw):
        return max(1, int(houseline.line(lw, 2, self.k, True) + .49))

    def poly(self, pts, col, lw=2):
        q = self.q(pts)
        cv2.fillPoly(self.a, [q], col, cv2.LINE_AA, 4)
        if lw:
            cv2.polylines(self.a, [q], True, INK, self.wide(lw), cv2.LINE_AA, 4)

    def fills(self, polys, col):
        for p in polys:
            cv2.fillPoly(self.a, [self.q(p)], col, cv2.LINE_AA, 4)

    def line(self, pts, col=INK, lw=1, dots=None):
        cv2.polylines(self.a, [self.q(pts)], False, col, max(1, round(dots * self.k)) if dots else self.wide(lw), cv2.LINE_AA, 4)

    def dot(self, x, y, r, col, lw=0):
        k = self.k
        if lw:
            cv2.circle(self.a, (round(x * k * 16), round(y * k * 16)), round((r + 1.6) * k * 16), INK, -1, cv2.LINE_AA, 4)
        cv2.circle(self.a, (round(x * k * 16), round(y * k * 16)), round(r * k * 16), col, -1, cv2.LINE_AA, 4)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


# ------------------------------------------------------------------------------------------------ the sky
def sky(p):
    p.a[:] = SKY[0]
    for i, (c, y) in enumerate(zip(SKY[1:], SKY_AT[1:])):
        r = np.random.default_rng([5, i])
        xs = np.arange(-20, W + 40, 20.)
        u = xs / W
        e = y + 26 * np.sin(u * 5 + r.uniform(0, 6)) + 13 * np.sin(u * 11 + r.uniform(0, 6)) + 5 * np.sin(u * 27 + r.uniform(0, 6))
        p.fills([np.r_[np.stack([xs, e], 1), [(W + 40, H), (-20, H)]]], c)
    for i, (x, y, w, h) in enumerate(((150, 1118, 210, 17), (300, 1140, 130, 11), (60, 1152, 120, 10))):           # the one faint low cloud, on the left
        r = np.random.default_rng([6, i])
        v = np.linspace(0, 1, 30)
        top = np.sin(np.pi * v) ** .6 * (1 + .35 * np.sin(v * 17 + r.uniform(0, 6)))
        p.fills([np.r_[np.stack([x - w + 2 * w * v, y - h * top], 1), np.stack([x + w - 2 * w * v, y + h * .45 * np.sin(np.pi * v) ** .6], 1)]], CLOUD)
    r = np.random.default_rng(8)
    for x, y in r.uniform((20, 20), (W - 20, 900), (26, 2)):
        p.dot(x, y, r.uniform(1., 1.7), (150, 156, 168))


# ------------------------------------------------------------------------------------------------ the city
def at(x, d, z):
    s = LENS / d
    return 540 + x * s, HORIZON - (z - EYE) * s


def px(share, d):
    """Metres across for a share of the page at d metres."""
    return (share - .5) * W * d / LENS


def tall(share, d):
    """How high a top has to be (metres) to stand at that share of the page down."""
    return EYE + (HORIZON - share * H) * d / LENS


def box(p, x, d, w, deep, h, col, seed, lit=.3, style='flat', floor=3.1, bay=3.4, roof=None):
    """One building: its front, the side we can see, its roof if we look down on it, its windows."""
    r = np.random.default_rng([11, seed])
    x0, x1 = x - w / 2, x + w / 2
    s = LENS / d
    f0, f1 = at(x0, d, h), at(x1, d, 0)
    side = x1 if x1 < 0 else x0 if x0 > 0 else None
    if h < EYE:
        a, b = at(x0, d + deep, h), at(x1, d + deep, h)
        p.poly([f0, (f1[0], f0[1]), b, a], roof or dk(col, 1.14))
    if side is not None:
        a, b, c, e = at(side, d, h), at(side, d + deep, h), at(side, d + deep, 0), at(side, d, 0)
        p.poly([a, b, c, e], dk(col, .72))
        if abs(b[0] - a[0]) > 9 and style != 'mast':
            fl = max(floor, 7 / s)
            n = max(1, int(abs(b[0] - a[0]) / max(8, bay * s)))
            for z in np.arange(fl * .5, h - fl * .6, fl):
                for j in range(n):
                    if r.random() < lit * .8:
                        u0, u1 = (j + .28) / n, (j + .72) / n
                        sc = lambda u: d + deep * u                                 # noqa: E731
                        q = [at(side, sc(u0), z + fl * .6), at(side, sc(u1), z + fl * .6), at(side, sc(u1), z), at(side, sc(u0), z)]
                        p.fills([q], LIT[r.integers(0, 5)])
    p.poly(rect(f0[0], f0[1], f1[0], f1[1]), col)
    fl = max(floor, 7.5 / s)
    n = max(2, int(w / max(bay, 7.5 / s)))
    wide, rows = w / n, np.arange(h - fl, .3, -fl)
    if style == 'bands':                                                           # balconies all the way across, as on the tall white block in telaviv-today
        for z in rows:
            y = at(0, d, z)[1]
            p.fills([rect(f0[0] + 1, y - fl * .3 * s, f1[0] - 1, y)], dk(col, 1.25))
    big = fl * s > 15
    for z in rows:
        for j in range(n):
            if style == 'rib' and j % 4 == 3:
                continue
            on = r.random() < lit
            a = at(x0 + (j + .22) * wide, d, z + fl * .74)
            b = at(x0 + (j + .78) * wide, d, z + fl * (.34 if style == 'bands' else .2))
            q = rect(a[0], a[1], b[0], b[1])
            if big:
                p.poly(q, LIT[r.integers(0, 5)] if on else DARKWIN, 1)
                if r.random() < .35:                                                # a balcony
                    p.poly(rect(a[0] - 4, b[1] - 1, b[0] + 4, b[1] + fl * .2 * s), dk(col, 1.18), 1)
            elif on:
                p.fills([q], LIT[r.integers(0, 5)])
            elif s * fl > 9:
                p.fills([q], dk(col, .74))
    if h < EYE and s > 1.9:
        roof_things(p, x0, x1, d, deep, h, r, s)


def roof_things(p, x0, x1, d, deep, h, r, s):
    """What every flat roof in Tel Aviv has: sun panels with a white tank, a stair hut, aerials."""
    w = x1 - x0
    u = r.uniform(.1, .6)
    a, b = at(x0 + w * u, d + deep * .6, h), at(x0 + w * min(.95, u + .28), d + deep * .6, h + 2.6)
    p.poly(rect(a[0], b[1], b[0], a[1]), (92, 90, 94), 1)
    for i in range(r.integers(1, 4)):
        x, dd = x0 + w * r.uniform(.05, .85), d + deep * r.uniform(.15, .5)
        q = at(x, dd, h), at(x + 2.2, dd, h + 1.3)
        p.poly([(q[0][0], q[0][1]), (q[1][0], q[0][1]), (q[1][0] + .6 * s, q[1][1]), (q[0][0] + .6 * s, q[1][1])], (52, 66, 92), 1)
        p.poly(rect(q[0][0] + .5 * s, q[1][1] - .8 * s, q[1][0] + .5 * s, q[1][1]), (176, 172, 164), 1)
    if r.random() < .5:
        x = x0 + w * r.uniform(.1, .9)
        a, b = at(x, d + deep * .3, h), at(x, d + deep * .3, h + r.uniform(3, 5))
        p.line([a, b])
        p.line([(b[0] - .9 * s, b[1] + .6 * s), (b[0] + .9 * s, b[1] + .6 * s)])


def crane(p, x, d, h, arm, way):
    m, t = at(x, d, 0), at(x, d, h)
    s = LENS / d
    c = (150, 122, 70)
    p.poly(rect(m[0] - 1.1 * s, t[1], m[0] + 1.1 * s, m[1]), c, 1)
    p.poly([(t[0] - way * arm * .3 * s, t[1] - 1.4 * s), (t[0] + way * arm * s, t[1] - .8 * s), (t[0] + way * arm * s, t[1] + .4 * s), (t[0] - way * arm * .3 * s, t[1] + 1.2 * s)], c, 1)
    p.poly([(t[0] - 1.1 * s, t[1]), (t[0], t[1] - 7 * s), (t[0] + 1.1 * s, t[1])], c, 1)
    p.dot(t[0], t[1] - 7.6 * s, 4, (226, 70, 50), 1)
    p.dot(t[0] + way * arm * s, t[1] - 1.4 * s, 3.4, (226, 70, 50), 1)


def _towers():
    """(share across, share down of its top, distance, metres wide, colour, lit, style, what is on top)"""
    return [
        # three tall dark ones on the left
        (.045, .664, 950, 33, (54, 56, 68), .30, 'rib', 'red'), (.185, .672, 1000, 27, (48, 51, 63), .22, 'flat', 'red'), (.243, .690, 1020, 25, (58, 60, 72), .26, 'rib', 'red'),
        # the cluster in the middle
        (.352, .742, 1500, 32, (78, 78, 88), .5, 'bands', ''), (.398, .716, 1450, 30, (62, 66, 80), .42, 'flat', 'mast'), (.452, .731, 1600, 42, (92, 84, 84), .55, 'flat', ''),
        (.503, .700, 1500, 30, (70, 76, 92), .46, 'rib', 'red'), (.548, .722, 1420, 26, (84, 80, 86), .5, 'bands', ''), (.594, .748, 1560, 36, (64, 66, 78), .4, 'flat', ''),
        (.665, .770, 1700, 34, (80, 76, 82), .45, 'flat', ''), (.715, .757, 1750, 28, (66, 70, 84), .4, 'rib', ''),
        # the brightly lit group on the right
        (.853, .716, 1300, 30, (126, 116, 104), .82, 'flat', ''), (.905, .690, 1250, 28, (110, 112, 120), .85, 'rib', 'red'), (.958, .705, 1280, 36, (138, 122, 102), .8, 'bands', 'mast'),
    ]


@functools.lru_cache(None)
def buildings():
    """Every one of them, far to near: [(distance, paint(pen))]."""
    out = []
    r = np.random.default_rng(40)
    for i in range(46):                                                             # a far fringe of blocks along the skyline
        d, x = r.uniform(2300, 3000), r.uniform(-.03, 1.03)
        h, w = r.uniform(34, 92), r.uniform(30, 58)
        c = [(66, 72, 88), (72, 76, 90), (60, 66, 82)][i % 3]
        out.append((d, lambda p, a=(px(x, d), d, w, 20, h, c, 300 + i, .34): box(p, *a)))
    for i, (x, top, d, w, c, lit, style, cap) in enumerate(_towers()):
        def one(p, x=x, top=top, d=d, w=w, c=c, lit=lit, style=style, cap=cap, i=i):
            h, X, s = tall(top, d), px(x, d), LENS / d
            box(p, X, d, w, w * .9, h, c, 400 + i, lit, style)
            a, b = at(X - w * .32, d, h + 5), at(X + w * .26, d, h)
            p.poly(rect(a[0], a[1], b[0], b[1]), dk(c, .85))
            if cap == 'mast':
                p.line([at(X, d, h + 5), at(X, d, h + 24)], INK, 2)
                p.dot(*at(X, d, h + 24), 3.6, (226, 70, 50), 1)
            if cap == 'red':
                p.dot(a[0] + 2, a[1] - 3, 3.6, (226, 70, 50), 1)
                p.dot(b[0] - 2, a[1] - 3, 3.6, (226, 70, 50), 1)
        out.append((d, one))
    out.append((930, lambda p: crane(p, px(.118, 930), 930, tall(.722, 930), 30, 1)))
    out.append((1190, lambda p: crane(p, px(.315, 1190), 1190, tall(.752, 1190), 34, -1)))
    n = 500
    d = 1700.
    while d > 235:                                                                  # street after street of low flats
        half = px(1.06, d)
        x = -half + r.uniform(-20, 0)
        while x < half:
            w, h = r.uniform(15, 27), r.choice([10., 13., 13., 16., 19.]) + (r.random() < .1) * 9 * (d > 420)
            dd = d + r.uniform(-.02, .02) * d
            if abs(x + w / 2 - px(LAUNCH[0], d)) < 16 and 700 < d < 860:            # the battery's own open ground
                x += w
                continue
            c = WALLS[r.integers(0, 6)]
            c = dk(c, 1.02 - .2 * (d > 900) - .1 * r.random())
            out.append((dd, lambda p, a=(x + w / 2, dd, w, r.uniform(12, 18), h, c, n, r.uniform(.18, .42)): box(p, *a)))
            if r.random() < .55 and d < 1100:
                out.append((dd - 9, lambda p, x=x + w + 2, dd=dd - 9, n=n: tree(p, x, dd, n)))
            n += 1
            x += w + r.uniform(2, 9) + (r.random() < .12) * 14
        d -= 26 + d * .055
    return sorted(out, key=lambda q: -q[0])


def tree(p, x, d, seed):
    r = np.random.default_rng([13, seed])
    s = LENS / d
    X, Y = at(x, d, r.uniform(5, 8))
    R = r.uniform(3, 4.6) * s
    q = B.LUMP[r.integers(0, len(B.LUMP))]
    p.poly(q * (R, R * .85) + (X, Y), LEAF[r.integers(0, 2)], 1)


def city(p, far, near):
    for d, one in buildings():
        if near <= d < far:
            one(p)


@functools.lru_cache(4)
def _still(w, h):
    """What never moves: the sky with everything behind the battery, and the roofs in front of it with where they are."""
    a = np.zeros((h, w, 3), np.uint8)
    p = Pen(a)
    sky(p)
    p.fills([[(0, 1560), (W, 1560), (W, H), (0, H)]], GROUND)
    city(p, 1e9, LAUNCH_D)
    f = a.copy()
    city(Pen(f), LAUNCH_D, 0)
    return a, f, (a != f).any(2)


# ------------------------------------------------------------------------------------------------ what flies
# where it comes in, where it is met (shares of the page), when (beats), the burst's reach in dots
RAID = [
    ((.11, -.05), (.215, .335), 2, 74), ((.02, .02), (.155, .215), 4, 84), ((.27, -.05), (.44, .28), 6, 150), ((.40, -.05), (.645, .205), 8, 92),
    ((.13, -.05), (.240, .240), 9, 78), ((.19, -.05), (.305, .265), 9.5, 84), ((.27, -.05), (.375, .225), 10, 78),           # the three side by side
    ((.55, -.05), (.800, .265), 11, 96), ((.00, .06), (.115, .375), 12, 78), ((.36, -.05), (.520, .185), 13, 104),
    ((.24, -.05), (.345, .400), 14, 96), ((.60, -.05), (.735, .355), 15, 124), ((.06, -.05), (.215, .180), 16.5, 92), ((.44, -.05), (.600, .300), 17.5, 110),
    ((.52, -.05), (.860, .190), 19, 96),
]
FALL = 620.                                     # dots a second they come down
L = LAUNCH
BATTERY = [
    # meets, in the air, the way after the stalk, how wide it twirls (dots), dots to a twirl (minus: it curls into little loops)
    (0, 1.55, [(.60, .60), (.44, .52), (.34, .43), (.27, .40)], 13, 150),
    (1, 1.9, [(.58, .59), (.40, .55), (.22, .48), (.10, .37), (.09, .27)], 15, -96),
    (2, 1.9, [(.63, .60), (.55, .50), (.60, .40), (.56, .33), (.49, .31)], 17, 135),
    (None, 1.9, [(.62, .58), (.55, .46), (.59, .385), (.70, .375), (.86, .40), (1.06, .44)], 11, 170, 4.6),            # hooks right over and runs off level to the right
    (3, 1.7, [(.66, .58), (.62, .45), (.67, .34), (.66, .26)], 16, -92),
    (4, 2.0, [(.56, .60), (.38, .53), (.26, .44), (.20, .33)], 14, 140),
    (5, 2.0, [(.58, .58), (.43, .50), (.36, .41), (.34, .33)], 15, -98),
    (6, 1.9, [(.60, .58), (.50, .47), (.45, .36), (.41, .27)], 13, 130),
    (None, 2.1, [(.63, .55), (.60, .43), (.68, .405), (.77, .46), (.90, .475), (1.06, .47)], 13, 150, 7.2),
    (7, 1.7, [(.69, .56), (.70, .43), (.80, .38), (.84, .31)], 15, 125),
    (8, 2.0, [(.56, .60), (.38, .58), (.20, .55), (.09, .46)], 17, -100),
    (9, 1.9, [(.63, .57), (.53, .44), (.47, .33), (.50, .25)], 15, 140),
    (None, 2.0, [(.66, .56), (.66, .42), (.74, .345), (.85, .375), (.89, .45), (.80, .47), (.79, .41), (.92, .36), (1.06, .35)], 0, 1, 11.4),     # a wide loop of its own
    (10, 1.7, [(.60, .58), (.47, .54), (.41, .48), (.33, .45)], 14, 120),
    (11, 1.6, [(.68, .57), (.72, .47), (.68, .41), (.70, .38)], 15, -90),
    (12, 2.2, [(.58, .57), (.42, .46), (.31, .36), (.19, .31), (.17, .23)], 15, 135),
    (13, 1.8, [(.64, .57), (.55, .47), (.52, .38), (.57, .33)], 16, -96),
    (14, 1.9, [(.70, .56), (.75, .42), (.90, .34), (.90, .24)], 15, 130),
]
SECOND = [                                       # other batteries: one out of sight behind the roofs on the left, and some off the page
    (None, 2.3, [(.298, .868), (.318, .72), (.325, .55), (.345, .38), (.31, .15)], 8, 190, 3.3),
    (None, 2.2, [(-.05, .31), (.12, .37), (.32, .43), (.53, .46), (.66, .435)], 0, 1, 5.3),
    (None, 1.9, [(1.05, .125), (.86, .095), (.70, .052), (.50, -.03)], 0, 1, 4.9),                                    # the long slant across the top right
    (None, 2.0, [(.298, .868), (.33, .70), (.44, .59), (.60, .60), (.68, .67), (.64, .735), (.57, .70), (.61, .63), (.74, .55)], 0, 1, 9.3),    # the wandering curl
    (None, 2.0, [(.298, .868), (.29, .68), (.23, .53), (.27, .42), (.25, .30)], 15, -94, 13.2),
]


class Flight:
    """One way, worked out once at FINE points a second."""
    FINE = 192

    def __init__(self, pts, t0, t1, amp=0., pitch=0, stalk=None, seed=0):
        curls, turns = pitch < 0, 0
        self.t0, self.t1, self.stalk = t0, t1, stalk
        q = np.asarray(pts, float) * (W, H)
        q = np.r_[[2 * q[0] - q[1]], q, [2 * q[-1] - q[-2]]]
        out = []
        for a, b, c, d in zip(q[:-3], q[1:-2], q[2:-1], q[3:]):                     # a smooth way through the points
            n = np.r_[0, np.cumsum([max(1., np.hypot(*(v - u))) ** .5 for u, v in ((a, b), (b, c), (c, d))])]
            t = np.linspace(n[1], n[2], 60, endpoint=False)[:, None]
            e = lambda u, v, i, j: ((n[j] - t) * u + (t - n[i]) * v) / (n[j] - n[i])      # noqa: E731
            A, M, Z = e(a, b, 0, 1), e(b, c, 1, 2), e(c, d, 2, 3)
            out.append(((n[2] - t) * ((n[2] - t) * A + (t - n[0]) * M) / (n[2] - n[0]) + (t - n[1]) * ((n[3] - t) * M + (t - n[1]) * Z) / (n[3] - n[1])) / (n[2] - n[1]))
        way = np.concatenate(out + [q[-2:-1]])
        s = np.r_[0, np.cumsum(np.hypot(*np.diff(way, axis=0).T))]
        m = max(8, int((t1 - t0) * self.FINE))
        u = np.linspace(0, 1, m)
        go = (.55 * u + .45 * u ** 1.7) if stalk else u                             # a rocket gathers speed
        w = np.stack([np.interp(go * s[-1], s, way[:, i]) for i in (0, 1)], 1)
        if amp:
            turns = (s[-1] - (stalk or 0)) / abs(pitch)
            d = np.gradient(w, axis=0)
            d /= np.maximum(np.hypot(*d.T), 1e-6)[:, None]
            k0 = stalk / s[-1] if stalk else .05
            v = np.clip((go - k0) / (1 - k0), 0, 1)
            env = np.clip(v / .16, 0, 1) * np.clip((1 - v) / .12, 0, 1)
            r = np.random.default_rng([51, seed])
            th = 2 * np.pi * turns * (v + .05 * np.sin(2 * np.pi * v + r.uniform(0, 6)))
            size = amp * env * (1 + .25 * np.sin(v * 7 + r.uniform(0, 6)))
            round_ = 1.75 if curls else .4                                          # seen nearly end on it draws little loops; from the side, a leaning wave. Near 1 it draws cusps: never
            w = w + np.stack([-d[:, 1], d[:, 0]], 1) * (size * np.sin(th))[:, None] + d * (size * round_ * (np.cos(th) - 1))[:, None]
        self.way = w

    def i(self, t):
        return int(np.clip((t - self.t0) * self.FINE, 0, len(self.way) - 1))

    def up(self, t):
        return self.t0 <= t < self.t1

    def at(self, t):
        i = self.i(t)
        a, b = self.way[max(0, i - 3)], self.way[min(len(self.way) - 1, i + 3)]
        return self.way[i], float(np.arctan2(*(b - a)[::-1]))

    def trail(self, p, t, stalk_wide=1.):
        """The line it has left: widest and palest at its head, in flat steps, thinner and duller as it ages."""
        if t <= self.t0:
            return
        now, bits, young = self.i(t), [], 0.
        for old, col, wide in TRAIL:
            a, b = self.i(t - old), self.i(t - young)
            if t - young > self.t0 and b > a:
                q = self.way[a:b + 1:2] if b - a > 4 else self.way[a:b + 1]
                bits.append((np.r_[q, [self.way[b]]], col, wide))
            young = old
        if now < 1:
            return
        for q, _, wide in bits:
            p.line(q, INK, dots=wide + 3)
        for q, col, wide in bits[::-1]:
            p.line(q, col, dots=wide)


@functools.lru_cache(None)
def flights():
    """(falling, interceptors, when and where each burst is)."""
    fall = []
    for a, b, beat, size in RAID:
        t1, far = beat * BEAT, np.hypot((b[0] - a[0]) * W, (b[1] - a[1]) * H)
        fall.append(Flight([a, ((a[0] + b[0]) / 2 - .008, (a[1] + b[1]) / 2), b], t1 - far / FALL, t1))
    up, hits = [], [(beat * BEAT, b[0] * W, b[1] * H, size) for a, b, beat, size in RAID]
    for i, (meets, secs, pts, amp, turns, *end) in enumerate(BATTERY):
        t1 = (RAID[meets][2] if meets is not None else end[0]) * BEAT
        j = .012 * np.sin(i * 2.4)
        pts = [L, (.765 + j * .3, .78), (.708 + j, .69)] + list(pts) + ([RAID[meets][1]] if meets is not None else [])
        up.append(Flight(pts, t1 - secs * 1.12, t1, amp, turns, stalk=560., seed=i))
    for i, (_, secs, pts, amp, turns, end) in enumerate(SECOND):
        up.append(Flight(pts, end * BEAT - secs, end * BEAT, amp, turns, seed=60 + i))
        x, y = pts[-1]
        if 0 < x < 1:
            hits.append((end * BEAT, x * W, y * H, 52))
    return fall, up, hits


def turned(pts, x, y, th, s):
    c, n = np.cos(th) * s, np.sin(th) * s
    q = np.asarray(pts, float)
    return np.stack([x + q[:, 0] * c - q[:, 1] * n, y + q[:, 0] * n + q[:, 1] * c], 1)


def dart(p, f, t):
    """An interceptor: a slim white dart with fins on its flame."""
    (x, y), th = f.at(t)
    fl = 1 + .3 * np.sin(t * 71 + f.t1 * 9)
    p.poly(turned([(-16, -4.5), (-30 * fl, -6), (-52 * fl, 0), (-30 * fl, 6), (-16, 4.5)], x, y, th, 1.), (236, 128, 44), 1)
    p.fills([turned([(-16, -2.5), (-36 * fl, 0), (-16, 2.5)], x, y, th, 1.)], (255, 232, 160))
    p.poly(turned([(-16, -3), (-22, -10), (-10, -4), (4, -4), (8, -8), (11, -4), (20, -3), (29, 0), (20, 3), (11, 4), (8, 8), (4, 4), (-10, 4), (-22, 10), (-16, 3)], x, y, th, 1.), (232, 228, 216), 2)


def falling(p, f, t):
    """An Iranian missile coming down: a heavy sand-coloured cone in front of a short thick white streak, as in his photo."""
    (x, y), th = f.at(t)
    fl = 1 + .12 * np.sin(t * 53 + f.t1 * 7)
    long = 205 * fl
    p.poly(turned([(-20, -13), (-58, -12), (-long * .62, -7), (-long, 0), (-long * .7, 6), (-62, 13), (-20, 13)], x, y, th, 1.), (238, 142, 58))
    p.fills([turned([(-20, -8), (-58, -8), (-long * .8, -1), (-62, 8), (-20, 8)], x, y, th, 1.)], (255, 246, 222))
    p.poly(turned([(-30, -10), (-38, -21), (-14, -11), (22, -11), (50, 0), (22, 11), (-14, 11), (-38, 21), (-30, 10)], x, y, th, 1.), (176, 158, 122))
    p.poly(turned([(22, -11), (50, 0), (22, 11)], x, y, th, 1.), (132, 62, 48))


VIEW = B.View((0, 0, 0), 10000., 0., 0.)          # ten dots to a metre, 1000 m off: a page place is (x / 10, -y / 10, 1000)


def sparks(p, x, y, t, size, seed):
    """About ten burning bits thrown clear of a hit, falling by their own weight."""
    r = np.random.default_rng([71, seed])
    n = 11 if size > 60 else 5
    th, v, life, rad = r.uniform(0, 6.28, n), r.uniform(1.3, 3.4, n) * size, r.uniform(.9, 2.1, n), r.uniform(3.2, 6.2, n)

    def way(i, u):
        g = (1 - np.exp(-2.6 * u)) / 2.6
        return x + np.cos(th[i]) * v[i] * g, y + np.sin(th[i]) * v[i] * g + 105 * u * u
    for i in range(n):
        if .04 < t < life[i]:
            a, b = np.array(way(i, t)), np.array(way(i, max(0, t - .1)))
            w = rad[i] * (1 - .5 * t / life[i])
            d = (b - a) / max(1e-6, np.hypot(*(b - a)))
            n_ = np.array([-d[1], d[0]])
            p.poly([a + n_ * w, a - d * w + n_ * w * .6, a - d * w - n_ * w * .6, a - n_ * w, b], (250, 176, 74) if t < life[i] * .6 else (226, 110, 46), 1)


PUFF = [(66, 58, 56), (88, 75, 68), (112, 95, 82)]


def launch_smoke(p, up, t):
    """Brown smoke beside the stalk: each launch feeds it, it leans left, swells and breaks up."""
    todo = [[], [], []]
    for j, f in enumerate(up):
        if not f.stalk or t < f.t0:
            continue
        r = np.random.default_rng([81, j])
        for i in range(17):
            u = i / 16.
            born = f.t0 + .03 + .34 * u
            age = t - born
            life = (2.9 - 1.3 * u) * r.uniform(.8, 1.2)
            dx, dy, big, rot, sh = r.normal(0, 7), r.normal(0, 9), r.uniform(.7, 1.3), r.uniform(0, 6.3), r.integers(0, len(B.LUMP))
            if not 0 < age < life:
                continue
            x, y = f.way[f.i(born)]
            q = age / life
            rad = (6 + 19 * (1 - u) + 22 * q) * big * min(1., age / .12) * min(1., (1 - q) / .35) ** .7
            x, y = x + 11 + dx * (1 + 2 * q) - 30 * age, y + dy - 14 * age
            todo[(i + j) % 3].append((B._turn(B.LUMP[sh], rot), x * p.k, y * p.k, rad * p.k, rad * p.k))
    for c, got in zip(PUFF, todo):
        B.heap(p.a, got, c)


def paint(img, t):
    """The whole picture on a PIL page."""
    from PIL import Image
    w, h = img.size
    back, front, mask = _still(w, h)
    a = back.copy()
    p = Pen(a)
    fall, up, hits = flights()
    launch_smoke(p, up, t)
    for f in up:
        f.trail(p, t)
    for f in fall:
        if f.up(t):
            falling(p, f, t)
    for f in up:
        if f.up(t):
            dart(p, f, t)
    a[mask] = front[mask]
    for i, (t0, x, y, size) in enumerate(hits):
        if t >= t0:
            sparks(p, x, y, t - t0, size, i)
            b = B.Burst(900 + i, (x / 10, -y / 10, 1000.), t0, size / 10, look='night')
            for _, one in b.items(VIEW_K(p.k), t):
                one(a)
    img.paste(Image.fromarray(a))
    rustic.mine(img, (0, 0, w, h), np.ones((h, w), bool))
    return img


@functools.lru_cache(4)
def VIEW_K(k):
    return B.View((0, 0, 0), 10000., 0., 0., w=1080)


# ------------------------------------------------------------------------------------------------ the word for places.py
def zoomed(img, t, zoom, paint=paint):
    """Under the film's own camera (z, cx, cy): the whole page is painted, then cut and made bigger."""
    from PIL import Image
    z, cx, cy = zoom
    if abs(z - 1) < 1e-4 and abs(cx - 540) < .01 and abs(cy - 960) < .01:
        return paint(img, t)
    k = img.width / W
    full = paint(img.copy(), t)
    w, h = W / z, H / z
    img.paste(full.resize(img.size, Image.LANCZOS, ((cx - w / 2) * k, (cy - h / 2) * k, (cx + w / 2) * k, (cy + h / 2) * k)))
    return img


from places_parts import kind    # noqa: E402


@kind('telaviv', params={'start': 'f'}, defaults={'start': None}, band=True)
def telaviv(p, img, cam, a, t):
    """All of shot 5 in one line. `start`: the second on the film's clock when it begins."""
    cam = getattr(cam, 'cam', cam)
    zoomed(img, t - (START[0] if a['start'] is None else a['start']), (cam.z, cam.cx, cam.cy))


if __name__ == '__main__':
    import practice
    practice.strip(sys.argv[1], lambda im, t: paint(im, t), [float(v) for v in sys.argv[2:]] or [1., 3., 5.8], tall=1400)
