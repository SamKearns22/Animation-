#!/usr/bin/env python3
"""MAP  The shingle beach at dusk of Auld Lang Syne's part "boats" (31 Dec 2026), flat, on one plan in metres. The grey sea behind it is places_sea's own `sea band`, so the dinghy at sea and the dinghy ashore share one sea.

  dusk sky: x -300 to 300, z 0 to 130, depth 300, seed      the last light in flat torn layers, slate blue overhead to a pale peach strip on the horizon (First Strike's sky, an hour later), creeping; the farthest water under it;
                                                            a low chalk headland far off (`headland 52`: how far across it begins; 0: none)
  shingle beach: x -14 to 14, depth 13.6, seed              the beach from the lens to the water's edge at that depth: flat shingle, its two banks, loose stones, a line of weed, the wet strip, and a slow wash of
                                                            white water that runs up and draws back every 6 seconds. Everybody stands on it at height 0
  groyne: at X D, long 12                                   a row of old timber posts with planks between, running out into the sea from X D
  beached dinghy: at X 0, depth D, bow right                The Patriots 2's long grey inflatable (places_sea.dinghy, the same drawing) pulled up on the shingle, bow a little up, its engine tipped out of the way
Colours: SHINGLE, WET, SKYS at the top. Photos: references/patriots-2-new/dinghy-1, -2; references/patriots-5/migrants.
"""
import math
import random

import numpy as np

import places_sea as SEA
from body import INK
from places_furniture import DT, LW, Fr, lt, piece
from places_medical import curve
from places_parts import kind
from setparts import dk, mix

SHINGLE, WET = (160, 146, 134), (112, 106, 108)
STONES = ((182, 168, 152), (138, 126, 118), (196, 184, 168), (124, 116, 114), (170, 148, 130))
SKYS = ((238, 204, 172), (226, 178, 162), (196, 154, 162), (156, 138, 162), (118, 120, 152), (90, 100, 134), (72, 84, 116))      # from the horizon up
CHALK, TURF, FOAM = (206, 200, 196), (112, 116, 104), (228, 230, 230)
TIMBER = (92, 80, 74)


@kind('dusk sky', params={'water': 'c', 'headland': 'n'}, defaults={'water': (128, 134, 150), 'headland': 52.}, plan=True, band=True)
def dusk_sky(p, img, cam, a, t):
    """The last of the light in flat torn layers, the farthest water, a low chalk headland."""
    pc = a['piece']
    x0, x1, z0, z1, d = pc.x0, pc.x1, pc.z0, pc.z1, pc.d0
    lay = lambda q, col, line=None, lw=DT: p.poly([pc.P(x, z, d) for x, z in q], col, line, lw)                      # noqa: E731
    eye, H = pc.cam_at[2], z1 - z0
    lay([(x0, eye - 2), (x1, eye - 2), (x1, z1 * 20), (x0, z1 * 20)], SKYS[0])
    r, xs, W = random.Random(int(a.get('seed', 0)) + 7), np.linspace(x0, x1, 170), x1 - x0
    for i, lo in enumerate((.055, .15, .27, .42, .60, .82)):
        ph = [(k, r.uniform(0, 6.3), r.uniform(.4, 1.)) for k in (3, 6, 11)]
        go = t * (.35 + .18 * i)
        z = [eye + H * (lo + .022 * sum(m * math.sin(2 * math.pi * k * (x + go) / W * 1.6 + e) / k ** .4 for k, e, m in ph)) for x in xs]
        lay(list(zip(xs, z)) + [(x1, z1 * 20), (x0, z1 * 20)], SKYS[i + 1])
    for i in range(5):                                                                                  # a few long flat clouds, lit from below
        cx, cz, w, h = r.uniform(-100, 100) - t * .5, eye + H * r.uniform(.22, .80), r.uniform(26, 56), r.uniform(2.2, 4.2)
        base = SKYS[int(np.clip(np.searchsorted((.055, .15, .27, .42, .60, .82), (cz - eye) / H), 0, 6))]
        n = r.randint(3, 5)
        up = [(cx - w / 2 + w * j / 24, cz + h * math.sin(math.pi * j / 24) ** .6 * (.72 + .28 * abs(math.sin(math.pi * n * j / 24)))) for j in range(25)]
        lay(up + [(cx + w / 2, cz), (cx + w * .1, cz - h * .20), (cx - w * .3, cz - h * .12)], mix(base, (242, 206, 184), .20))
    if a['headland']:
        h0 = a['headland']
        top = [(h0, .2), (h0 + 3, 4.6), (h0 + 7, 6.6), (h0 + 16, 8.0), (h0 + 30, 11.5), (h0 + 46, 12.4), (h0 + 70, 15.), (h0 + 120, 17), (x1 + 80, 18)]
        lay(top + [(x1 + 80, -2), (h0, -2)], CHALK, INK, DT)
        lay(top[1:] + [(q, z - (1.1 + .5 * math.sin(q))) for q, z in top[:0:-1]], TURF, None)
        for q in (h0 + 11, h0 + 22, h0 + 37, h0 + 56):
            z = float(np.interp(q, *zip(*top)))
            p.line([pc.P(q, z - 2.6, d), pc.P(q + 1.2, z * .45, d), pc.P(q + .5, .8, d)], dk(CHALK, .84), DT)
    lay([(x0 * 2, eye), (x1 * 2, eye), (x1 * 2, z0 - 400), (x0 * 2, z0 - 400)], a['water'], INK, DT)


def _edge(x, t, s):
    """How far the water's edge lies seaward (+) of the shore line at a place and time: a crooked line, and the slow wash (6 s)."""
    return .30 * math.sin(x * .62 + s) + .16 * math.sin(x * 1.7 + s * 2) - .34 * math.sin(2 * math.pi * t / 6. + .25 * math.sin(x * .5 + s)) - .1


@kind('shingle beach', params={'colour': 'c'}, defaults={'colour': SHINGLE}, plan=True, band=True)
def shingle(p, img, cam, a, t):
    """The shingle from the lens to the water's edge."""
    pc, c, s = a['piece'], a['colour'], int(a.get('seed', 0)) * 1.3 + .4
    x0, x1, D = pc.x0, pc.x1, pc.d0
    od = pc.cam_at[1]
    xs = np.linspace(x0, x1, 90)

    def floor(edge, col, line=None, lw=DT):
        """The shingle nearer than edge(x), one flat shape down past the lens."""
        q = pc.poly3([(x, 0., edge(x)) for x in xs] + [(x1, 0., od + .4), (x0, 0., od + .4)])
        if q:
            p.poly(q, col, line, lw)
    wash = lambda x: D + _edge(x, t, s)                                                               # noqa: E731
    floor(lambda x: wash(x) + .34 + .10 * math.sin(x * 2.3 + t * .7), FOAM, INK, DT)                    # the wash: a white lip, ragged on both sides, then the wet stones
    floor(wash, WET, INK, .8)
    floor(lambda x: D - .95 + .20 * math.sin(x * .8 + s) + .08 * math.sin(x * 2.9), mix(WET, c, .5))     # where it dries: always the same line
    floor(lambda x: D - 1.75 + .26 * math.sin(x * .55 + 2 + s), c)
    r = random.Random(int(s * 10) + 5)
    for lo, hi, f in ((D - 4.3, D - 3.9, .93), (D - 7.6, D - 6.9, .92)):                                  # the two banks the tides have left: a low step's shaded face
        up = [(x, 0., hi + .30 * math.sin(x * .42 + lo) + .10 * math.sin(x * 1.9)) for x in xs]
        dn = [(x, 0., lo + .30 * math.sin(x * .42 + lo + .25) + .16 * math.sin(x * 1.3)) for x in xs]
        q = pc.poly3(up + dn[::-1])
        if q:
            p.poly(q, dk(c, f), None, DT)
    far = D - 1.9 - od
    for i in range(900):                                                                                # loose stones: small flat ovals, thinning out with the distance; the odd bigger one has a line round it
        g_ = 1.7 + (far - 1.7) * r.random() ** 1.15
        d, x = od + g_, pc.cam_at[0] + r.uniform(-.62, .62) * (g_ + 1.)
        w, h, col, tip = r.uniform(.020, .052) * (1 + .05 * g_), r.uniform(.55, .85), r.choice(STONES), r.uniform(-.5, .5)
        big = i % 14 == 0 and g_ < 9
        w *= 1.7 if big else 1.
        q = pc.poly3([(x + w * math.cos(g + tip), 0., d + 1.7 * w * h * math.sin(g)) for g in np.linspace(0, 2 * math.pi, 15)[:-1]])
        if q:
            p.poly(q, col, dk(col, .55) if big else None, .8)
    for i in range(70):                                                                                 # the tide line: dry weed in short dark scraps
        x = x0 + (x1 - x0) * (i + r.random()) / 70
        d, w = D - 2.6 + .28 * math.sin(x * .6 + s) + r.uniform(-.10, .10), r.uniform(.05, .17)
        if r.random() < .35:
            continue
        q = pc.poly3([(x - w, 0., d), (x - w * .2, 0., d + .07), (x + w, 0., d + .03), (x + w * .4, 0., d - .06), (x - w * .5, 0., d - .05)])
        if q:
            p.poly(q, (84, 76, 66), None, DT)


@piece('groyne', (.3, 12., 1.3), {'long': 'n'}, {'long': 12.})
def groyne(p, img, cam, a, t):
    """Old timber posts with planks between them, running out from the beach into the sea, lower and lower."""
    pc = a['piece']
    X, D = pc.mid[0], pc.mid[1] - a['long'] / 2
    n = int(a['long'] / 1.5) + 1
    r = random.Random(int(a.get('seed', 0)) + 3)
    P = [(X + r.uniform(-.05, .05), D + i * 1.5, 1.15 - .062 * i + r.uniform(-.07, .09)) for i in range(n)]
    for (xa, da, ha), (xb, db, hb) in list(zip(P, P[1:]))[::-1]:
        for k in range(3):
            z0, z1 = .05 + .24 * k, .25 + .24 * k
            if z1 > min(ha, hb):
                continue
            p.poly([pc.P(xa, z0, da), pc.P(xb, z0, db), pc.P(xb, z1, db), pc.P(xa, z1, da)], dk(TIMBER, (.86, 1., 1.12)[k]), INK, DT)
        for x, d, h in ((xb, db, hb), (xa, da, ha)):
            w = .11
            p.poly([pc.P(x - w, -.4, d), pc.P(x - w * .92, h, d), pc.P(x + w * .8, h + .035, d), pc.P(x + w, -.4, d)], lt(TIMBER, .10), INK, LW)


@piece('beached dinghy', (7.6, 1.9, .9), {'bow': 's'}, {'bow': 'right'})
def beached(p, img, cam, a, t):
    """The Patriots 2's dinghy, ashore: the same tubes, seams, rope and board; the bow a little up on the bank, the engine tipped forward out of the stones, a flat shadow under her."""
    F = Fr(a, p)
    m, g = -1 if a['bow'] == 'left' else 1, .022
    co, si = math.cos(g), math.sin(g)
    R = lambda u, z, v=0.: (m * (u * co - (z + .06) * si), v, .10 + u * si + (z + .06) * co)             # noqa: E731
    c = a['colour'] or SEA.TUBE
    poly = lambda q, col, lw=LW, line=INK, v=0.: F.poly([R(u, z, v) for u, z in q], col, line, lw)       # noqa: E731
    line = lambda q, col=INK, lw=DT, v=0.: F.line([R(u, z, v) for u, z in q], col, lw)                   # noqa: E731
    F.poly([(m * u, v, 0.) for u, v in curve([(-3.8, -.5), (-3.0, -.98), (0., -1.04), (2.3, -1.00), (3.1, -.7), (2.9, .5), (0, .8), (-3.6, .6)], 6)], dk(SHINGLE, .70), None, DT)

    def tube(v, col):
        up = curve([(-3.75, .30), (-3.55, .52), (-3.0, .55), (0, .50), (2.2, .56), (3.0, .74), (3.55, 1.06), (3.85, 1.12)], 8)
        dn = curve([(3.98, .92), (3.7, .60), (3.1, .20), (2.2, .02), (0, -.06), (-3.0, -.04), (-3.6, .04), (-3.75, .30)], 8)
        poly([q[:2] for q in up + dn], col, LW, INK, v)
    tube(.72, dk(c, .84))
    poly([(-3.5, .02), (2.9, .06), (2.9, .5), (-3.5, .48)], dk(c, .6), DT, INK, .3)
    poly([(-3.66, .1), (-3.5, .1), (-3.5, .78), (-3.66, .78)], (122, 92, 62), LW, INK, .3)
    poly([(-3.70, .56), (-3.60, .70), (-4.42, 1.02), (-4.54, .86)], (84, 88, 98), DT, INK, .3)            # its leg, out behind her, off the ground
    poly([(-4.38, .74), (-4.24, .80), (-4.52, 1.26), (-4.66, 1.18)], (66, 70, 80), DT, INK, .3)
    poly([(-3.74, .66), (-3.36, .82), (-3.10, 1.10), (-3.20, 1.26), (-3.52, 1.22), (-3.82, .98)], (58, 62, 72), LW, INK, .3)
    tube(-.72, c)
    for x in (-2.7, -1.2, .3, 1.8):
        line([(x, -.04), (x + .05, .2), (x, .51)], dk(c, .66), DT, -.73)
    rope = []
    for i in range(7):
        x = -3.1 + i * .95
        rope += [(x, .36), (x + .475, .20)]
        poly([(x - .05, .30), (x + .05, .30), (x + .05, .42), (x - .05, .42)], (58, 62, 72), .8, INK, -.73)
    line(curve(rope, 6), INK, 3.4, -.735), line(curve(rope, 6), (232, 228, 214), 1.8, -.735)
    poly([(2.9, .60), (3.2, .66), (3.3, .50), (3.0, .42)], (58, 62, 72), DT, INK, -.73)
    u = np.linspace(0, 1, 40)
    way = np.array([(3.5, -.76, .74), (3.75, -.98, .26), (3.72, -1.3, .02), (3.3, -1.62, .01), (2.7, -1.5, .01), (2.3, -1.75, .01)])
    from scipy.interpolate import PchipInterpolator
    fall = [(m * q[0], q[1], q[2]) for q in PchipInterpolator(np.linspace(0, 1, len(way)), way)(u)]      # the bow rope, let fall on the stones
    F.line(fall, INK, 3.4), F.line(fall, (232, 228, 214), 1.8)
