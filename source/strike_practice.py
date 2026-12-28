#!/usr/bin/env python3
"""MAP  strike_practice: First Strike's practice clip: a tower falling by day (DAY seconds), then a missile swarm on a low quay by night. All drawn by swarm.py, blast.py and towers.py; the plain places here are
only somewhere to stand, not the film's.
    python3 source/strike_practice.py strip OUT.jpg [T ...]  |  clip OUT.mp4  |  time
"""
import os
import sys
import time

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blast as B                # noqa: E402
import practice                  # noqa: E402
import swarm                     # noqa: E402
import towers                    # noqa: E402

practice.LOOK[0] = 'rough'       # First Strike's practice clip, passed by Sam 28 Dec: it comes out as it was
DAY, SECS = 4.4, 8.3


class Set:
    """Flat still things painted at one distance."""

    def __init__(self, far, fn):
        self.far, self.fn = far, fn

    def items(self, view, t):
        return [(self.far, lambda a: self.fn(a, view, t))]


# ------------------------------------------------------------------------------------------------ day
def day():
    V = B.View((0, 150, 0), 4750, 330)
    T = towers.Tower(1, -25, 500, 27, 22, 122, 'flats', turn=-24)
    hit = .75
    T.hit(hit, .66, quick=2.4)
    one = swarm.Swarm(7, [tuple(T.struck)], [(hit, 1)], sides=dict(high=1), flight=(.85, .85), size=11, near=14, start=(92, 92))
    more = [towers.Tower(2, 42, 640, 30, 24, 96, 'glass', turn=-24), towers.Tower(3, -58, 610, 26, 22, 84, 'bands', turn=-24), towers.Tower(4, 6, 700, 34, 24, 70, 'flats', turn=20, wall=(206, 190, 176))]
    r = np.random.default_rng(3)
    low = [towers.Tower(20 + i, x, z, r.uniform(20, 32), 18, r.uniform(9, 22), ('bands', 'flats')[i % 2], turn=-24, wall=[(214, 200, 178), (196, 170, 148), (186, 190, 184)][i % 3])
           for i, (x, z) in enumerate([(-78, 760), (-40, 800), (0, 850), (45, 790), (88, 830), (74, 700), (-90, 680)])]

    def ground(a, v, t):
        h, w = a.shape[:2]
        L = lambda z: v.at((0, 0, z))[1]                                         # noqa: E731
        a[:] = (166, 198, 206)
        for x, y, rx, ry, k in ((180, 210, 150, 46, 3), (330, 190, 110, 40, 9), (840, 120, 170, 42, 12)):
            B.heap(a, [(B.LUMP[k], x, y, rx, ry), (B.LUMP[k + 1], x + rx * .8, y + 14, rx * .6, ry * .7)], (222, 224, 214))
        B.poly(a, [(-9, v.horizon - 16), (260, v.horizon - 26), (620, v.horizon - 14), (w + 9, v.horizon - 24), (w + 9, v.horizon + 60), (-9, v.horizon + 60)], (128, 156, 152))
        B.poly(a, [(-9, v.horizon + 20), (w + 9, v.horizon + 20), (w + 9, h), (-9, h)], (92, 142, 160))
        B.poly(a, [(-9, L(960)), (400, L(930)), (w + 9, L(985)), (w + 9, h + 9), (-9, h + 9)], (176, 168, 148))
        for z0, z1, c in ((560, 590, (124, 122, 120)), (455, 482, (124, 122, 120))):
            B.poly(a, [(-9, L(z1)), (w + 9, L(z1)), (w + 9, L(z0)), (-9, L(z0))], c)
            y = (L(z0) + L(z1)) / 2
            for x in range(20, w, 150):
                B.poly(a, [(x, y - 3), (x + 62, y - 3), (x + 62, y + 3), (x, y + 3)], (222, 212, 190), 0)

    def trees(row, z, n, seed):
        q = np.random.default_rng(seed)
        P = [(x + q.uniform(-3, 3), q.uniform(3, 5), int(q.integers(0, 36))) for x in np.linspace(-62, 62, n) * z / 500]

        def fn(a, v, t):
            for c, up, k in (((70, 98, 72), 0, 0), ((98, 124, 84), .35, 5)):
                B.heap(a, [(B.LUMP[(i + k) % 36], *v.xy((x, r * (.7 + up), z)), r * v.f / z * (1 - up), r * v.f / z * (.8 - up)) for x, r, i in P], c)
        return Set(z, fn)
    return V, [Set(9999, ground), trees(0, 730, 9, 1), trees(0, 600, 8, 2), trees(1, 452, 9, 4), T, one, *more, *low]


# ------------------------------------------------------------------------------------------------ night
def night():
    V = B.View((0, 12, 0), 3400, 1240)
    Z, TOP = 340., 3.
    sheds = [towers.Tower(31, -19, Z + 6, 40, 14, 13, 'shed', base=TOP), towers.Tower(32, 25, Z + 8, 24, 12, 9, 'shed', base=TOP, wall=(120, 92, 80))]
    for s in sheds:
        s.look = 'night'

    def where(i, r):
        if i in (0, 5):
            return tuple(sheds[i > 0].point(.45, .55) - (0, 0, 1))
        k = r.uniform()
        if k < .11:
            return r.uniform(-50, 50), 0., Z - r.uniform(15, 190)                    # short, in the water
        return r.uniform(-54, 54), TOP, Z + r.uniform(1, 16)
    sw = swarm.Swarm(9, where, [(.7, 1), (1.4, 2), (1.95, 11), (2.8, 90), (SECS - DAY + 1.2, 460)], view=V, look='night', sides=dict(left=1, right=1, high=.8, over=.5), first='left')
    first = {i: t for t, _, i in sw.arrivals}
    sheds[0].hit(first[0], how='blown', quick=1.3, blast=17)
    sheds[1].hit(first[5], how='blown', quick=1.3, blast=13)
    things = [sw, *sheds]
    land = []
    for t, p, i in sw.arrivals:
        r = np.random.default_rng([41, i])
        wet = p[1] < 1
        if wet:
            things.append(B.Burst(1000 + i, p, t, r.uniform(7, 12), 'splash', 'night', n=9, near=1))
            continue
        land.append((t, p[0]))
        if i not in (0, 5):
            things.append(B.Burst(1000 + i, p, t, r.uniform(6, 13), look='night', n=11, slow=.8, near=12))
        if i % 4 == 0:
            things.append(B.Debris(2000 + i, p, t, 6, .8, throw=20, ground=TOP, look='night', near=13, stay=i < 60))
    land = np.array(land)
    for m, x in enumerate(np.linspace(-50, 50, 9)):
        near = np.sort(land[np.abs(land[:, 1] - x) < 7.5, 0])

        def grow(t, near=near):                                                  # stronger with every hit on this stretch, and it stays
            return float(min(1.5, .55 * np.clip((t - near) / .3, 0, 1).sum() ** .45)) if len(near) and t > near[0] else 0.
        P = np.array([x, TOP, Z + 3 + m % 3])
        things += [B.Fire(60 + m, P, 16, near[0], tall=17, look='night', grow=grow, near=4), B.Smoke(80 + m, P + (0, 5, 5), 12, near[0] + .15, rise=30, wind=3, life=4.5, every=.09, big=9, look='night', grow=grow),
                   B.Shine(90 + m, (x, 0, Z - 2), 15, near[0], 34, grow=grow)]

    def back(a, v, t):
        h, w = a.shape[:2]
        a[:] = (46, 56, 84)
        B.poly(a, [(-9, 1190), (120, 1130), (300, 1150), (470, 1105), (690, 1140), (860, 1095), (w + 9, 1150), (w + 9, 1300), (-9, 1300)], (34, 42, 58))
        B.poly(a, [(-9, v.horizon), (w + 9, v.horizon), (w + 9, h + 9), (-9, h + 9)], (26, 40, 62))

    def quay(a, v, t):
        x0, x1 = -70, 70
        P = lambda x, y, z: tuple(v.xy((x, y, z)))                                # noqa: E731
        B.poly(a, [P(x0, TOP, Z), P(x1, TOP, Z), P(x1, TOP, Z + 26), P(x0, TOP, Z + 26)], (82, 84, 90))
        B.poly(a, [P(x0, 0, Z), P(x1, 0, Z), P(x1, TOP, Z), P(x0, TOP, Z)], (64, 66, 76))
        for x in range(-60, 61, 10):
            B.poly(a, [P(x - .6, .4, Z), P(x + .6, .4, Z), P(x + .6, TOP - .3, Z), P(x - .6, TOP - .3, Z)], (44, 46, 54), 1.4)

    def ripples(a, v, t):
        q = np.random.default_rng(8)
        for _ in range(46):
            y = 1290 + 630 * q.uniform() ** 1.2
            x, wd, ph = q.uniform(0, 1080), q.uniform(30, 90) * (.5 + (y - 1290) / 500), q.uniform(0, 6)
            wd *= .7 + .3 * np.sin(ph + 2.2 * t)
            B.poly(a, np.array([[-1, 0], [-.3, -1], [.4, -.8], [1, 0], [.3, .9], [-.5, .7]]) * (wd / 2, 2.2 + (y - 1290) / 210) + (x, y), (44, 62, 88), 0)
    return V, [Set(9999, back), Set(Z + 30, quay), Set(Z - .5, ripples), *things]


SHOT = {}


def draw(img, t):
    k = t >= DAY
    if k not in SHOT:
        SHOT[k] = (night if k else day)()
    V, things = SHOT[k]
    return B.scene(img, V, t - DAY * k, things)


BLANK = Image.new('RGB', (1080, 1920))
if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'strip':
        practice.strip(sys.argv[2], draw, [float(x) for x in sys.argv[3:]], bg=BLANK, tall=900)
    elif what == 'clip':
        practice.clip(sys.argv[2], draw, SECS, bg=BLANK)
    else:
        for t in (0., 1.5, 3.5, DAY + .1, DAY + 2, SECS - .1):
            draw(BLANK.copy(), t)
            a = time.time()
            draw(BLANK.copy(), t)
            b = time.time()
            practice.picture(draw, t, BLANK)
            print(f'{t:.1f}s: things {b - a:.2f}s, with the paper {time.time() - b:.2f}s', 'in the air', SHOT[t >= DAY][1][3 if t >= DAY else 5].up(t - DAY * (t >= DAY)))
