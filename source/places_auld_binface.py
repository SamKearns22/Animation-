#!/usr/bin/env python3
"""MAP  places_auld_binface: a small English village on New Year's Eve (Auld Lang Syne, 31 Dec 2026; Sam: "Fireworks above a small English village"). Flat shapes at their real size on the
plan, straight edges, true from any camera that looks up the green (facing 0). Under `## plan`:

  village sky: x -400 to 400, z -5 to 400, depth 399 to 400            the night, a lighter band low down, stars
  fireworks: x -60 to 60, z 0 to 80, depth 150 to 151, seed 3          bursts over the roofs, one after another for ever, each a function of the time; `every 0.62` seconds; `from 2`: none before that second
                                                                       flat pieces that fly out, droop and thin away: no glow, no flash
  village green: x -60 to 60, z -0.05 to 0, depth -20 to 120, dark 0.42     hills, church (its clock at midnight), thatched and slated cottages, lane, walls, bare trees, lamp post, telephone box, the grass
                                                                       `dark`: how much of the night falls on the people (film_plan.shade); the village has its own night colours
Map: pens 25 | houses 45 | church 125 | small things 170 | the green 225 | fireworks 270
"""
import math
import random

import numpy as np

from body import INK
from places_estate import night
from places_furniture import DT, LW, piece  # noqa: F401
from places_parts import kind
from setparts import dk, mix

SKY, LOW, HILL, WOOD_ = (30, 38, 74), (46, 56, 98), (38, 48, 76), (32, 42, 62)
GRASS, LANE, STONE = (64, 90, 70), (94, 96, 112), (128, 126, 134)
LIT, LIT2, DIM = (246, 204, 116), (238, 184, 96), (54, 62, 92)
K = .50                          # how much of the daylight is gone from a wall or a roof


class Pen:
    """Polygons on the plan: (x across, z up, depth)."""

    def __init__(self, p, a):
        self.p, self.pc = p, a['piece']
        self.cx, self.cd, self.cz = self.pc.cam_at

    def poly(self, pts, fill, line=INK, lw=DT, day=True):
        q = self.pc.poly3(pts)
        if q:
            self.p.poly(q, night(fill, K) if day else fill, line, lw)

    def line(self, pts, col=INK, lw=.8):
        if all(self.pc.cam_d(x, d) > .1 for x, _, d in pts):
            self.p.line([self.pc.P(x, z, d) for x, z, d in pts], col, lw)

    def flat(self, d, pts, fill, line=INK, lw=DT, day=True):
        self.poly([(x, z, d) for x, z in pts], fill, line, lw, day)


def box(x0, x1, z0, z1):
    return [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]


# ------------------------------------------------------------------------------------------------ houses
def _window(Y, d, x, z, w, h, lit, arch=False, bars=(1, 1)):
    f = .07
    Y.flat(d, box(x - f, x + w + f, z - f, z + h + f), (232, 228, 214))
    Y.flat(d, box(x, x + w, z, z + h), lit or DIM, INK, .8, day=False)
    for i in range(1, bars[0] + 1):
        q = x + w * i / (bars[0] + 1)
        Y.line([(q, z, d), (q, z + h, d)], night((232, 228, 214), K), 1.1)
    for i in range(1, bars[1] + 1):
        q = z + h * i / (bars[1] + 1)
        Y.line([(x, q, d), (x + w, q, d)], night((232, 228, 214), K), 1.1)


def _chimney(Y, x, d, z0, z1, col=(150, 96, 78)):
    Y.flat(d, box(x - .32, x + .32, z0, z1), col)
    Y.flat(d, box(x - .38, x + .38, z1 - .16, z1), dk(col, .86))
    for s in (-.16, .16):
        Y.flat(d, [(x + s - .09, z1), (x + s + .09, z1), (x + s + .07, z1 + .32), (x + s - .07, z1 + .32)], (178, 112, 84))


def cottage(Y, x0, d, w, wall, roof, seed, thatch=True, eave=2.5, ridge=5.0, deep=5.0, beams=False, door=.5, lit=(1, 1, 0, 1)):
    """One cottage, its front square to us at depth d: the end wall we can see, the front, the roof's near slope, chimneys, windows (lit: which), a door."""
    r = random.Random(seed)
    x1, mid = x0 + w, d + deep / 2
    for x, seen in ((x0, Y.cx < x0), (x1, Y.cx > x1)):                                            # the end that looks our way
        if seen:
            Y.poly([(x, 0, d), (x, 0, d + deep), (x, eave, d + deep), (x, ridge, mid), (x, eave, d)], dk(wall, .82))
    for x in ((x0 + .7, x1 - .7) if w > 7 else (x1 - .7,) if seed % 2 else (x0 + .7,)):
        _chimney(Y, x, mid, ridge - .8, ridge + .85)
    Y.flat(d, box(x0, x1, 0, eave + .3), wall)
    if beams:
        b = (88, 70, 60)
        for q in np.linspace(x0, x1, int(w / 1.05) + 1):
            Y.flat(d, box(max(x0, q - .07), min(x1, q + .07), 0, eave + .3), b, None)
        Y.flat(d, box(x0, x1, eave * .52, eave * .52 + .14), b, None)
    n = max(2, int(w / 2.4))
    dx = x0 + w * door
    for i in range(n):
        q = x0 + w * (i + .5) / n
        if abs(q - dx) < 1.05:
            q = dx + 1.45 * (1 if q >= dx else -1)
        if x0 + .3 < q - .5 and q + .5 < x1 - .2:
            _window(Y, d, q - .5, .95, 1.0, 1.0, (LIT if lit[i % len(lit)] else None), bars=(2, 1))
    Y.flat(d, box(dx - .55, dx + .55, 0, 2.12), (232, 228, 214))
    Y.flat(d, box(dx - .45, dx + .45, 0, 2.02), r.choice(((62, 92, 82), (130, 52, 48), (58, 74, 112))))
    Y.flat(d, box(dx - .22, dx + .22, 1.42, 1.78), LIT2, INK, .7, day=False)
    o = .38 if thatch else .22                                                                     # the eaves hang out over the wall
    lo, hi = d - o, mid
    X = np.linspace(x0 - o, x1 + o, 25)
    if thatch:                                                                                    # combed straw: a soft lower edge lifted over the upstairs windows
        ups = [x0 + w * (i + .5) / n for i in range(n)]
        lift = lambda x: sum(.62 * math.exp(-((x - u) / .62) ** 4) for u in ups)                   # noqa: E731
        for i, u in enumerate(ups):
            _window(Y, d - .02, u - .42, eave - .18, .84, .62, (LIT if lit[(i + 1) % len(lit)] else None), bars=(1, 0))
        low = [(x, eave - .05 + lift(x), lo) for x in X]
        Y.poly(low + [(x1 + o * .5, ridge + .12, hi), (x0 - o * .5, ridge + .12, hi)], roof, INK, DT)
        cap = [(x0 - o * .5, ridge + .14, hi - .02)] + [(x, ridge - .42 - .14 * (i % 2), hi - .55) for i, x in enumerate(np.linspace(x0 - o * .5, x1 + o * .5, int(w / .45) | 1))] + [(x1 + o * .5, ridge + .14, hi - .02)]
        Y.poly(cap, dk(roof, .86), INK, .9)
        for q in np.linspace(x0 + .3, x1 - .3, int(w / .55)):
            t = r.uniform(.25, .5)
            Y.line([(q, eave + .75 + (ridge - eave) * .1, lo + .5), (q + r.uniform(-.05, .05), eave + .75 + (ridge - eave) * t, lo + .5 + (hi - lo) * t * .7)], night(dk(roof, .74), K), .7)
    else:
        for u in ([x0 + w * .27, x0 + w * .73] if eave > 3.6 else []):
            _window(Y, d, u - .45, eave - 1.35, .9, 1.1, LIT if r.random() < .6 else None, bars=(1, 1))
        Y.poly([(x0 - o, eave, lo), (x1 + o, eave, lo), (x1 + o, ridge + .06, hi), (x0 - o, ridge + .06, hi)], roof, INK, DT)
        for t in (.28, .52, .76):
            z, y = eave + (ridge - eave) * t, lo + (hi - lo) * t
            Y.line([(x0 - o, z, y), (x1 + o, z, y)], night(dk(roof, .8), K), .7)


# ------------------------------------------------------------------------------------------------ the church
def church(Y, x, d):
    """A small parish church: a square tower with battlements and a clock at midnight, the nave to its right with lit pointed windows, a porch."""
    s, t, w, lead = (164, 160, 152), 15.5, 5.2, (112, 118, 130)
    nx0, nx1, nd = x + w / 2, x + w / 2 + 14., d + .6
    Y.poly([(nx0, 5.0, nd - .2), (nx1 + .3, 5.0, nd - .2), (nx1 + .3, 9.2, nd + 3.6), (nx0, 9.2, nd + 3.6)], lead)
    Y.flat(nd, box(nx0, nx1, 0, 5.1), s)

    def pointed(q, z, ww, h, dd, fill, day=False, n=8):
        a = [(q - ww / 2, z), (q + ww / 2, z), (q + ww / 2, z + h * .6)]
        a += [(q + ww / 2 * math.cos(math.pi / 2 * i / n) ** .8, z + h * .6 + h * .4 * math.sin(math.pi / 2 * i / n)) for i in range(1, n + 1)]
        a += [(q - (u - q), v) for u, v in a[2:-1][::-1]]
        Y.flat(dd, a, fill, INK, .9, day=day)
    for i in range(4):
        q = nx0 + 2.0 + i * 3.4
        pointed(q, 1.3, 1.5, 3.0, nd, dk(s, .84), True)
        pointed(q, 1.45, 1.2, 2.7, nd, LIT2)
        Y.line([(q, 1.45, nd), (q, 4.1, nd)], night(s, K), 1.2)
        Y.flat(nd - .5, box(q + 1.45, q + 1.95, 0, 4.0), dk(s, .93))
    x0, x1 = x - w / 2, x + w / 2
    if Y.cx > x1:
        Y.poly([(x1, 0, d), (x1, 0, d + w), (x1, t, d + w), (x1, t, d)], dk(s, .82))
    if Y.cx < x0:
        Y.poly([(x0, 0, d), (x0, 0, d + w), (x0, t, d + w), (x0, t, d)], dk(s, .82))
    m, top = 5, [(x0 - .15, t)]                                                                    # battlements
    e = np.linspace(x0 - .15, x1 + .15, 2 * m)
    for i in range(0, 2 * m - 1, 2):
        top += [(e[i], t + 1.0), (e[i + 1], t + 1.0), (e[i + 1], t + .3)] + ([(e[i + 2], t + .3)] if i + 2 < 2 * m else [])
    Y.flat(d, box(x0, x1, 0, t), s)
    Y.flat(d, top + [(x1 + .15, t)], s)
    Y.flat(d, box(x0 - .15, x1 + .15, t - .3, t), dk(s, .88))
    for z in (4.6, 9.2):
        Y.flat(d, box(x0 - .1, x1 + .1, z, z + .25), dk(s, .88), INK, .8)
    for q in (x - .85, x + .85):
        pointed(q, 11.0, 1.1, 3.0, d, (44, 48, 66), True)
    pointed(x, 5.4, 1.2, 2.2, d, LIT2)
    ring = lambda R: [(x + R * math.cos(q), 8.55 + 1.05 + R * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 37)[:-1]]      # noqa: E731
    Y.flat(d - .02, ring(1.12), (236, 230, 208), INK, 1., day=False)
    for q in range(12):
        c, n = math.cos(q * math.pi / 6), math.sin(q * math.pi / 6)
        Y.line([(x + .88 * c, 9.6 + .88 * n, d - .03), (x + 1.0 * c, 9.6 + 1.0 * n, d - .03)], INK, 1.)
    Y.flat(d - .03, box(x - .06, x + .06, 9.5, 10.5), (40, 38, 46), None, day=False)                # both hands straight up
    Y.line([(x + 0, t + 1, d + 2), (x, t + 4.2, d + 2)], INK, 1.6)
    Y.flat(d + 2, [(x, t + 4.1), (x + 1.5, t + 3.6), (x + 1.45, t + 2.9), (x, t + 3.3)], (196, 200, 208), INK, .8)      # its flag, plain


# ------------------------------------------------------------------------------------------------ the small things
def tree(Y, x, d, h, seed):
    """A bare winter tree."""
    r = random.Random(seed)
    col = night((78, 64, 58), K + .12)

    def limb(q, z, ang, long_, wide, deep):
        q1, z1 = q + long_ * math.sin(ang), z + long_ * math.cos(ang)
        n = (math.cos(ang) * wide / 2, -math.sin(ang) * wide / 2)
        Y.flat(d, [(q - n[0], z - n[1]), (q + n[0], z + n[1]), (q1 + n[0] * .55, z1 + n[1] * .55), (q1 - n[0] * .55, z1 - n[1] * .55)], col, None, day=False)
        if deep:
            for s in (-1, 1) + ((0,) if deep > 2 else ()):
                limb(q1, z1, ang + s * r.uniform(.32, .62) + r.uniform(-.1, .1), long_ * r.uniform(.62, .78), wide * .58, deep - 1)
    limb(x, 0, r.uniform(-.05, .05), h * .30, h * .050, 4)


def lamp_post(Y, x, d):
    c = (52, 58, 66)
    Y.flat(d, box(x - .16, x + .16, 0, .35), c)
    Y.flat(d, box(x - .05, x + .05, .35, 3.1), c)
    Y.flat(d, box(x - .32, x + .32, 2.86, 2.92), c, INK, .7)
    Y.flat(d, [(x - .13, 3.1), (x + .13, 3.1), (x + .21, 3.62), (x - .21, 3.62)], LIT, INK, 1., day=False)
    Y.flat(d, [(x - .27, 3.62), (x + .27, 3.62), (x + .06, 3.90), (x - .06, 3.90)], c)


def phone_box(Y, x, d):
    """The old red telephone box, its light on; the panel over the door is plain."""
    c, w = (196, 46, 42), .45
    Y.flat(d, box(x - w, x + w, 0, 2.3), c)
    for i in range(3):
        for j in range(7):
            q, z = x - .315 + i * .22, .42 + j * .215
            Y.flat(d, box(q, q + .19, z, z + .18), LIT, INK, .6, day=False)
    Y.flat(d, box(x - w + .06, x + w - .06, 2.02, 2.20), (240, 232, 208), INK, .7, day=False)
    Y.flat(d, [(x - w - .03, 2.3)] + [(x + (w + .03) * q, 2.42 + .13 * (1 - q * q)) for q in np.linspace(-1, 1, 11)] + [(x + w + .03, 2.3)], c)


def wall_(Y, x0, x1, d, h=.8):
    """A low dry stone wall."""
    Y.flat(d, box(x0, x1, 0, h), STONE)
    r = random.Random(int(x0 * 10) + 5)
    for z in (.27, .54):
        Y.line([(x0, z, d), (x1, z, d)], night(dk(STONE, .76), K), .7)
    for k, (za, zb) in enumerate(((0, .27), (.27, .54), (.54, h))):
        q = x0 + r.uniform(.1, .5)
        while q < x1:
            Y.line([(q, za, d), (q, zb, d)], night(dk(STONE, .76), K), .7)
            q += r.uniform(.4, .8)


# ------------------------------------------------------------------------------------------------ the kinds
@kind('village sky', params={'stars': 'n'}, defaults={'stars': 150}, plan=True, band=True)
def village_sky(p, img, cam, a, t):
    """The night: one deep blue, a lighter band low down with a hand-cut edge, small stars."""
    Y = Pen(p, a)
    Y.flat(400, box(-600, 600, -60, 700), SKY, None, day=False)
    Y.flat(400, [(-600, -60), (600, -60)] + [(x, 62 + 9 * math.sin(x / 61.) + 4 * math.sin(x / 23. + 1)) for x in np.linspace(600, -600, 90)], LOW, None, day=False)
    r = random.Random(int(a.get('seed') or 0) + 11)
    for i in range(int(a['stars'])):
        x, z, q = r.uniform(-190, 190), 75 + 300 * r.random() ** .8, r.uniform(.34, .78)
        Y.flat(400, [(x + q * math.cos(u), z + q * math.sin(u)) for u in np.linspace(0, 2 * math.pi, 9)[:-1]], (226, 226, 214) if i % 3 else (176, 190, 222), None, day=False)


@kind('village green', params={'dark': 'n'}, defaults={'dark': .42}, plan=True, band=True)
def village_green(p, img, cam, a, t):
    """Everything on the ground, far to near."""
    Y = Pen(p, a)
    for d, c, z0, amp, ph in ((230, HILL, 17, 7, .4), (120, WOOD_, 6.5, 1.6, 2.)):                    # hills, then a line of woods
        X = np.linspace(-190, 190, 120)
        Y.flat(d, [(-190, -5), (190, -5)] + [(x, z0 + amp * math.sin(x / 47. + ph) + amp * .4 * math.sin(x / 17. + 2 * ph) + (.5 * math.sin(x * 1.3) if d < 200 else 0)) for x in X[::-1]], c, INK, .8, day=False)
    G = lambda pts, c, line=None: Y.poly([(x, 0, d) for x, d in pts], c, line, DT)                     # noqa: E731
    G([(-190, -20), (190, -20), (190, 125), (-190, 125)], GRASS)
    church(Y, -2.6, 37.)
    tree(Y, -9.5, 34., 11., 4)
    tree(Y, 9.4, 31., 9.5, 9)
    wall_(Y, -14, 16, 29.)
    G([(-60, 17.2), (60, 17.2), (60, 13.2), (-60, 13.2)], LANE, INK)                                   # the lane past the green
    G([(-.9, 17.2), (1.1, 17.2), (-1.4, 29.), (-2.8, 29.)], LANE, INK)                                 # and up to the church
    cottage(Y, 13.6, 23., 7.4, (206, 176, 150), (110, 112, 124), 6, thatch=False, eave=4.6, ridge=7.2, door=.5)
    cottage(Y, -20.6, 23., 7.8, (222, 214, 196), (112, 104, 108), 5, thatch=False, eave=4.6, ridge=7.0, door=.5)
    cottage(Y, 3.6, 19.5, 7.4, (234, 226, 204), (170, 146, 104), 2, door=.36, lit=(1, 0, 1))
    cottage(Y, -11.4, 19.5, 7.9, (240, 236, 224), (156, 134, 98), 3, beams=True, door=.64, lit=(0, 1, 1))
    wall_(Y, -12., -7.1, 17.6, .7), wall_(Y, -5.4, -1.6, 17.6, .7)
    wall_(Y, 1.9, 5.5, 17.6, .7), wall_(Y, 7.2, 12., 17.6, .7)
    phone_box(Y, -3.95, 12.2)
    lamp_post(Y, 4.0, 12.2)
    G([(4.0 + 1.55 * math.cos(q) * (1 + .05 * math.sin(3 * q)), 11.6 + .95 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 40)], mix(GRASS, (236, 206, 130), .34))      # the pool of its light: one flat hard-edged shape
    r = random.Random(4)
    for i in range(230):                                                                              # tufts of grass
        x, d = r.uniform(-7, 7), 2.2 + 10.5 * r.random() ** 1.2
        c = dk(GRASS, .76) if i % 3 else mix(GRASS, (255, 255, 230), .12)
        for s in (-1, 0, 1):
            h, q = r.uniform(.035, .06), x + s * .011
            Y.poly([(q - .005, 0, d), (q + .005, 0, d), (q + s * .016, h, d)], c, None)


COLOURS = ((244, 200, 92), (226, 84, 72), (120, 176, 226), (238, 232, 214), (126, 196, 138), (214, 130, 190))


@kind('fireworks', params={'every': 'n', 'from': 'n', 'low': 'n', 'high': 'n', 'across': 'n', 'big': 'n'}, defaults={'every': .62, 'from': -9., 'low': 58., 'high': 98., 'across': 48., 'big': 21.}, plan=True, band=True)
def fireworks(p, img, cam, a, t):
    """Rockets that climb and burst: each piece flies out fast, slows, droops and thins away; no two bursts alike. Metres at the piece's own depth."""
    Y = Pen(p, a)
    d = a['piece'].d0
    ev, seed, UP, LIFE = a['every'], int(a.get('seed') or 0), .95, 2.3
    for i in range(int(math.floor((t - LIFE - UP) / ev)) - 1, int(math.ceil(t / ev)) + 1):
        r = random.Random(seed * 1009 + i * 37 + 5)
        t0 = i * ev + r.uniform(0, ev * .7)                                                          # leaves the ground
        if t0 < a['from'] or not t0 <= t < t0 + UP + LIFE:
            continue
        side = (-1, 1, 0)[i % 3]                                                                     # left, right and middle in turn, so that they never sit on one another
        x = a['across'] * (side * .62 + r.uniform(-.28, .28))
        z = r.uniform(a['low'], a['high'])
        c = COLOURS[(i * 5 + r.randrange(2)) % len(COLOURS)]
        c2 = COLOURS[(i * 5 + 3) % len(COLOURS)] if i % 2 else mix(c, (255, 250, 236), .45)
        u = (t - t0) / UP
        if u < 1:                                                                                    # climbing
            e = lambda q: 1 - (1 - max(0., q)) ** 2                                                  # noqa: E731
            q, b = e(u), e(u - .16)
            bend = r.uniform(-4, 4)
            at = lambda k: (x + bend * (1 - k) ** 2, z * k)                                          # noqa: E731
            (x1, z1), (x0, z0) = at(q), at(b)
            Y.flat(d, [(x0, z0), (x1 - .42, z1), (x1, z1 + .8), (x1 + .42, z1)], (250, 224, 164), None, day=False)
            continue
        s = t - t0 - UP
        n, R = r.randrange(20, 28), a['big'] * r.uniform(.72, 1.08)
        out = lambda q: 1 - math.exp(-3.4 * max(0., q))                                              # noqa: E731  how far a piece has flown
        for ring, (m, k, col) in enumerate(((n, 1., c), (n * 2 // 3, .58, c2))):
            off = r.uniform(0, 1)
            for j in range(m):
                g, far, die = 2 * math.pi * (j + off + r.uniform(-.22, .22)) / m, k * R * r.uniform(.86, 1.10), LIFE * r.uniform(.62, 1.)
                if s >= die:
                    continue
                pos = lambda q: np.array([x + far * out(q) * math.cos(g), z + far * out(q) * math.sin(g) - 2.6 * q * q])      # noqa: E731,B023
                h, tail = pos(s), pos(max(0., s - .24 - .30 * s))
                w = .62 * (1 if ring == 0 else .8) * (1 - (s / die) ** 2.2)                          # thinner until it is gone
                v = h - tail
                L = float(np.hypot(*v)) + 1e-6
                v = v / L
                q = np.array([-v[1], v[0]]) * w
                Y.flat(d, [tail, h - q, h - q * .7 + v * w * .8, h + v * w * 1.15, h + q * .7 + v * w * .8, h + q], col, None, day=False)
