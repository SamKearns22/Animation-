#!/usr/bin/env python3
"""MAP  places_dubai: a Dubai street just after sunrise, the ramp of an underground car park marked SHELTER, and the debris that comes down on it (This Again shot 6, 2 Jan 2027). Flat shapes, one thin line, a still camera.
Photos: natl3-050, dubai-uniform-* in references/this-again/sources.tsv. The people: blocks_dubai.py. Page: notes/this-again-dubai-job.md.

  paint(img, t) ........ the whole shot on a page 1080 x 1920, t = seconds of the shot (0 to 9). people=False: the street and the debris alone
  START ................ [seconds on the film's clock when the shot begins]; or the word `start` in the places file: `dubai: ... start 35.5`
  T .................... every event's second: change them here (they sit on beats of .375 s)
  VIEW ................. the camera: eye 2 m up, horizon 860, lens 1300. xy(x, y, d): metres across, up and away to dots
  street(a) ............ sky, towers, road, palms (drawn once and kept);  ramp_back(a), ramp_front(a): the car park ramp, its far inside and its near wall, people between the two
  big(a, t) ............ the heavy jagged piece: falls by weight, lands at T['crush'] and stays;  effects(t): blast's things
    python3 source/places_dubai.py OUT.jpg T [T ...]      stills in the house look, side by side;  OUT.mp4: the whole 9 seconds
"""
import math
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blast as BL               # noqa: E402
import houseline                 # noqa: E402
import rustic                    # noqa: E402
from ink import INK              # noqa: E402

START = [0.]
W, H = 1080, 1920
EYE, HZ, F = 2.0, 860., 1300.
VIEW = BL.View(eye=(0., EYE, 0.), f=F, horizon=HZ, near=1.)
# seconds of the shot. hits: the burning bits (when, across, away, how big)
T = dict(crush=1.5, punch=5.25, body=6.0, kick=6.75, boots=((7.875, 'du_cop2'), (8.25, 'du_cop1'), (8.625, 'du_cop2')),
         hits=((-1.7, -1.75, 12.6, .55), (-.45, 1.0, 12.9, .5), (.375, -2.6, 9.9, .6), (3.0, -1.9, 12.2, .5), (7.125, 2.3, 12.8, .5)))      # boots: once he is down, who and when
CRUSH_AT = (.84, 5.95)                       # where the big piece lands: across, away
RAMP_X, RAMP_D0, RAMP_D1 = .78, 6.5, 9.2     # the ramp's mouth; its near wall and its far one
SLOPE = .30

SKY = [(244, 220, 178), (238, 222, 192), (222, 218, 202), (200, 210, 208), (178, 198, 206), (160, 186, 200)]
SKY_Y = [900, 760, 610, 430, 220, -10]
GLASS = [(146, 172, 180), (122, 152, 166), (168, 186, 188), (132, 160, 160), (190, 178, 156)]
PAVE, ROAD, KERB, WARM = (214, 200, 172), (150, 146, 142), (232, 226, 212), (246, 222, 170)
CONC, CONC_D, INSIDE = (196, 188, 172), (164, 156, 142), (84, 82, 84)
SIGN, WHITE = (44, 104, 84), (244, 242, 234)
CHAR, CHAR_L, METAL = (70, 68, 72), (104, 102, 104), (172, 172, 168)


def dk(c, f):
    return tuple(int(min(255, v * f)) for v in c)


def mix(a, b, u):
    return tuple(int(round(p + (q - p) * u)) for p, q in zip(a, b))


def xy(x, y, d):
    s = F / d
    return 540 + x * s, HZ - (y - EYE) * s


def poly(a, pts, col, lw=2., ink=INK):
    k = a.shape[1] / W
    BL.poly(a, np.asarray(pts, float) * k, col, lw, ink)


def line(a, pts, lw=1.5, ink=INK):
    BL.poly(a, np.asarray(pts, float) * (a.shape[1] / W), None, lw, ink, shut=False)


def q3(a, pts, col, lw=2., ink=INK):
    """A flat shape given in metres (x, y, d)."""
    poly(a, [xy(*p) for p in pts], col, lw, ink)


# ------------------------------------------------------------------------------------------------ the towers
def _grid(a, P, n, m, col, lw=1.):
    """Floors and bays on a four-cornered front P (bottom left, bottom right, top right, top left)."""
    P = np.asarray(P, float)
    at = lambda u, v: (P[0] * (1 - u) + P[1] * u) * (1 - v) + (P[3] * (1 - u) + P[2] * u) * v            # noqa: E731
    for i in range(1, n):
        line(a, [at(i / n, 0), at(i / n, 1)], lw, col)
    for j in range(1, m):
        line(a, [at(0, j / m), at(1, j / m)], lw, col)


def _tower(a, x0, x1, top, col, kind, far, foot=905):
    c = mix(col, SKY[1], far)
    ink = mix(INK, c, .25 + .6 * far)
    dark, light = mix(dk(c, .84), c, far * .4), mix(c, WARM, .55)
    g = mix(dk(c, .72), c, far * .5)
    w = x1 - x0
    lit = .30 * w                                            # the side the low sun is on, one flat paler strip
    if kind == 'flat':
        poly(a, [(x0, foot), (x1, foot), (x1, top), (x0, top)], c, 2, ink)
        _grid(a, [(x0, foot), (x1, foot), (x1, top), (x0, top)], max(3, int(w / 17)), int((foot - top) / 21), g)
        poly(a, [(x1 - lit, foot), (x1, foot), (x1, top), (x1 - lit, top)], light, 1.5, ink)
        _grid(a, [(x1 - lit, foot), (x1, foot), (x1, top), (x1 - lit, top)], 2, int((foot - top) / 21), g)
        poly(a, [(x0 + w * .2, top), (x0 + w * .7, top), (x0 + w * .7, top - 16), (x0 + w * .2, top - 16)], dark, 1.5, ink)
    elif kind == 'blade':                                    # a pointed glass tower, two leaves, the taller in front
        for s, (l, r, tp) in enumerate(((.0, .62, .10), (.34, 1., 0.))):
            l, r = x0 + w * l, x0 + w * r
            y = top + (foot - top) * tp
            P = [(l, foot), (r, foot), (r, y + (foot - y) * .22), ((l + r) / 2 + (r - l) * .30, y), (l, y + (foot - y) * .30)]
            poly(a, P, c if s else dark, 2, ink)
            for v in np.linspace(.34, .99, int((foot - y) / 24)):
                line(a, [(l, y + (foot - y) * v), (r, y + (foot - y) * v)], 1., g)
            line(a, [((l + r) / 2, foot), ((l + r) / 2, y + (foot - y) * .16)], 1., g)
        line(a, [(x0 + w * .87, top), (x0 + w * .87, top - 46)], 2, ink)
    elif kind == 'step':                                     # the tallest one, a long way off: it goes up in steps to a needle
        cx = (x0 + x1) / 2
        L, n = [], 7
        for i in range(n):
            h = .5 * w * (1 - i / n) ** .9
            y0, y1 = foot - (foot - top) * (i / n) ** .86 * .82, foot - (foot - top) * ((i + 1) / n) ** .86 * .82
            L += [(h, y0), (h, y1)]
        P = [(cx + h, y) for h, y in L] + [(cx + 1.5, top)] + [(cx - 1.5, top)] + [(cx - h * .96, y + 12) for h, y in L[::-1]]
        poly(a, P, c, 1.5, ink)
        for h, y in L[2::2]:
            line(a, [(cx - h * .9, y), (cx + h * .9, y)], 1., g)
        line(a, [(cx, foot), (cx, top + 90)], 1., g)
    elif kind == 'round':                                    # a curved top
        u = np.linspace(0, np.pi, 24)
        P = [(x0, foot)] + [((x0 + x1) / 2 - w / 2 * math.cos(v), top + 60 - 60 * math.sin(v) - 50 * (v / np.pi)) for v in u] + [(x1, foot)]
        poly(a, P, c, 2, ink)
        for y in np.arange(top + 56, foot, 22):
            line(a, [(x0, y), (x1, y)], 1., g)
        for v in (.25, .5, .75):
            line(a, [(x0 + w * v, top + 50), (x0 + w * v, foot)], 1., g)


TOWERS = ((20, 76, 560, 1, 'flat', .62), (96, 150, 470, 2, 'flat', .66), (372, 470, 120, 2, 'step', .60), (486, 540, 600, 0, 'flat', .66), (556, 612, 520, 3, 'round', .62), (1010, 1070, 560, 1, 'flat', .62),
          (-50, 70, 250, 4, 'flat', .22), (150, 268, 210, 1, 'blade', .25), (286, 366, 520, 0, 'flat', .34), (616, 716, 380, 2, 'flat', .36), (748, 846, 250, 0, 'round', .26), (900, 1010, 330, 4, 'flat', .24), (1016, 1120, 130, 1, 'flat', .18))


# ------------------------------------------------------------------------------------------------ what stands in the street
def _palm(a, x, d, tall, seed):
    r = np.random.default_rng(seed)
    s = F / d
    X, Y = xy(x, 0, d)
    lean = r.uniform(-.25, .25) * s
    u = np.linspace(0, 1, 12)
    px, py = X + lean * u ** 1.6, Y - tall * s * u
    w = s * (.17 - .07 * u) * (1 + .5 * np.exp(-u * 14))
    poly(a, np.vstack([np.c_[px - w, py], np.c_[px + w, py][::-1]]), (168, 138, 104), 1.5)
    for v in np.linspace(.08, .94, 13):
        i = np.interp(v, u, px), np.interp(v, u, py), np.interp(v, u, w)
        line(a, [(i[0] - i[2], i[1] - 3), (i[0], i[1] + 2), (i[0] + i[2], i[1] - 3)], 1., dk((168, 138, 104), .68))
    top = np.array([px[-1], py[-1]])
    L = [(th, r.uniform(.9, 1.1)) for th in np.linspace(-2.95, -.19, 13)] + [(.12, .9), (3.02, .9), (.42, .75), (2.72, .75)]
    r.shuffle(L)
    for k, (th, l) in enumerate(sorted(L, key=lambda q: -abs(q[0] + np.pi / 2))):
        l *= 1.75 * s
        v = np.linspace(0, 1, 11)
        P = top + np.c_[np.cos(th) * l * v, np.sin(th) * l * v * .92 + .62 * l * v ** 2.1]
        t = np.gradient(P, axis=0)
        t /= np.linalg.norm(t, axis=1, keepdims=True)
        n = np.c_[-t[:, 1], t[:, 0]]
        wd = .135 * l * np.sin(np.pi * np.clip(v * .94 + .06, 0, 1)) ** .6
        saw = 1 - .34 * (np.arange(len(v)) % 2)
        poly(a, np.vstack([P + n * (wd * saw)[:, None], (P - n * (wd * saw[::-1])[:, None])[::-1]]), ((92, 122, 78), (110, 138, 86), (80, 108, 74))[k % 3], 1.5)
        line(a, P[:-1], 1., (60, 82, 56))
    for o in (-.13, .0, .12):
        q = top + [o * s, .10 * s]
        poly(a, [q + [.085 * s * math.cos(g), .12 * s * math.sin(g)] for g in np.linspace(0, 6.28, 12, endpoint=False)], (176, 116, 62), 1.)


def _car(a, x, d, col, long=4.5, tall=1.5, face=1, van=False):
    """A parked car from the side, nobody's badge on it."""
    P = lambda u, y: xy(x + face * (u - .5) * long, y * tall, d)               # noqa: E731
    body = [(0, .28), (.01, .55), (.03, .64), (.10, .66), (.17, .98), (.30, 1.02), (.56, 1.0), (.70, .68), (.94, .60), (.99, .50), (1., .28)] if not van else [(0, .26), (.0, .66), (.03, .98), (.10, 1.03), (.62, 1.02), (.74, .70), (.96, .64), (1., .52), (1., .26)]
    poly(a, [P(*p) for p in body], col, 2)
    gl = ([(.15, .68), (.21, .92), (.36, .94), (.36, .68)], [(.385, .68), (.385, .94), (.55, .93), (.66, .68)]) if not van else ([(.05, .68), (.07, .93), (.30, .95), (.30, .68)], [(.325, .68), (.325, .95), (.60, .94), (.70, .69)])
    for g in gl:
        poly(a, [P(*p) for p in g], (88, 104, 112), 1.5)
    line(a, [P(.37, .66), P(.37, .30)], 1.)
    line(a, [P(.66, .66), P(.66, .30)], 1.)
    poly(a, [P(.97, .56), P(1., .50), P(.99, .44), P(.95, .48)], (240, 232, 200), 1.)
    poly(a, [P(0, .58), P(.03, .60), P(.03, .48), P(.0, .46)], (176, 66, 56), 1.)
    for u in (.185, .80):
        cx, cy = P(u, .22)
        r = .33 * F / d
        for k, c in ((1., (52, 52, 56)), (.58, (176, 178, 178)), (.18, (110, 112, 114))):
            poly(a, [(cx + r * k * math.cos(g), cy + r * k * math.sin(g)) for g in np.linspace(0, 6.28, 26, endpoint=False)], c, 1.5)


_KEPT = {}


def street(a):
    """Everything that never moves, kept once for each page size."""
    k = a.shape[1]
    if k not in _KEPT:
        b = np.zeros((a.shape[0], k, 3), np.uint8)
        _street(b)
        _KEPT[k] = b
    a[:] = _KEPT[k]


def _street(a):
    a[:] = SKY[-1]
    r = np.random.default_rng(8)
    for c, y in list(zip(SKY, SKY_Y))[::-1][1:]:
        x = np.linspace(-20, 1100, 30)
        poly(a, np.vstack([np.c_[x, y - 150 + 20 * np.sin(x / 170 + y) + r.uniform(-5, 5, 30)], [(1100, 1000), (-20, 1000)]]), c, 0)
    poly(a, [(888 + 62 * math.cos(g), 640 + 62 * math.sin(g)) for g in np.linspace(0, 6.28, 50, endpoint=False)], (255, 240, 204), 0)     # the sun, just up, between two towers
    for x0, x1, top, c, kind, far in TOWERS:
        _tower(a, x0, x1, top, GLASS[c], kind, far)
    # the far side: ground, a low wall of shops and hedge
    poly(a, [(-20, 884), (1100, 884), (1100, 1960), (-20, 1960)], mix(PAVE, ROAD, .2), 0)
    x = -7.
    for i, (w, h, c) in enumerate(((5.2, 4.3, (222, 206, 176)), (4.6, 3.6, (204, 196, 184)), (5.8, 4.8, (230, 218, 196)), (4.4, 3.9, (208, 190, 162)), (6, 4.5, (218, 208, 190)), (5, 4.1, (226, 210, 182)))):
        d = 27.
        q3(a, [(x, 0, d), (x + w, 0, d), (x + w, h, d), (x, h, d)], c, 2)
        q3(a, [(x, h, d), (x + w, h, d), (x + w, h + .3, d), (x, h + .3, d)], dk(c, .88), 1.5)
        for j in range(3):
            u = x + .35 + j * (w - .5) / 3
            q3(a, [(u, .0 if j == 1 else .4, d), (u + w / 3 - .45, .0 if j == 1 else .4, d), (u + w / 3 - .45, 2.3, d), (u, 2.3, d)], (108, 130, 138), 1.5)
            q3(a, [(u, 2.9, d), (u + w / 3 - .45, 2.9, d), (u + w / 3 - .45, h - .35, d), (u, h - .35, d)], (136, 154, 158), 1.)
        q3(a, [(x + .2, 2.75, d), (x + w - .2, 2.75, d), (x + w - .1, 2.35, d - .6), (x + .1, 2.35, d - .6)], ((160, 96, 78), (92, 118, 112), (176, 148, 96))[i % 3], 1.5)
        x += w
    q3(a, [(-12, 0, 25.5), (12, 0, 25.5), (12, 0, 23), (-12, 0, 23)], KERB, 1.)
    # the road, its lanes, the near kerb, the paving
    q3(a, [(-40, 0, 23), (40, 0, 23), (40, 0, 11.4), (-40, 0, 11.4)], ROAD, 1.5)
    for x in np.arange(-12, 12, 3.4):
        q3(a, [(x, 0, 17.3), (x + 1.7, 0, 17.3), (x + 1.7, 0, 16.9), (x, 0, 16.9)], (232, 228, 216), 0)
    q3(a, [(-20, 0, 22.5), (20, 0, 22.5), (20, 0, 22.2), (-20, 0, 22.2)], (232, 200, 110), 0)
    for x, d, tall, s in ((-6.3, 21, 6.6, 3), (-2.3, 21, 7.2, 5), (1.9, 21, 6.4, 6), (6.6, 21, 7., 9)):
        _palm(a, x, d, tall, s)
    _car(a, -2.95, 14.2, (226, 226, 220), 4.6, 1.5)
    q3(a, [(-30, .0, 11.4), (30, .0, 11.4), (30, .0, 1.), (-30, .0, 1.)], PAVE, 0)
    q3(a, [(-30, .15, 11.2), (30, .15, 11.2), (30, 0, 11.4), (-30, 0, 11.4)], KERB, 1.5)
    q3(a, [(-30, .15, 11.2), (30, .15, 11.2), (30, .15, 10.85), (-30, .15, 10.85)], KERB, 1.)
    seam = dk(PAVE, .87)
    for d in (10.2, 9.4, 8.6, 7.8, 7.0, 6.3, 5.6, 4.9, 4.3, 3.8, 3.3, 2.9, 2.5, 2.2, 1.9, 1.6):
        line(a, [xy(-12, 0, d), xy(12, 0, d)], 1., seam)
    for x in np.arange(-9, 9.1, .9):
        line(a, [xy(x, 0, 10.8), xy(x, 0, 1.3)], 1., seam)
    for x, d, w in ((-1.2, 8.9, .8), (-2.1, 5.2, .7), (.5, 3.35, .55), (1.5, 4.4, .7), (-.55, 2.75, .4)):                     # a few slabs of another batch
        i = math.floor(x / .9) * .9
        D = [10.2, 9.4, 8.6, 7.8, 7.0, 6.3, 5.6, 4.9, 4.3, 3.8, 3.3, 2.9, 2.5]
        j = next(n for n in range(len(D) - 1) if D[n] >= d >= D[n + 1])
        q3(a, [(i, 0, D[j]), (i + .9, 0, D[j]), (i + .9, 0, D[j + 1]), (i, 0, D[j + 1])], dk(PAVE, .95), 1., seam)
    # long morning shadows of the two near palms and the near palm itself, in its square of earth
    q3(a, [(-2.75, 0, 10.), (-1.85, 0, 10.), (-1.85, 0, 9.2), (-2.75, 0, 9.2)], (156, 128, 96), 1.5)
    q3(a, [(-2.42, 0, 9.5), (-2.18, 0, 9.5), (-3.3, 0, 5.2), (-3.56, 0, 5.2)], dk(PAVE, .88), 0)
    q3(a, [(RAMP_X - .04, 0, RAMP_D0), (RAMP_X - .04, 0, RAMP_D1), (RAMP_X - 1.1, 0, RAMP_D1 - 1.5), (RAMP_X - 1.1, 0, RAMP_D0 - 1.5), (4.2, 0, RAMP_D0 - 1.5), (4.2, 0, RAMP_D0)], dk(PAVE, .88), 0)      # the low sun is behind it
    _palm(a, -2.3, 9.6, 5.4, 12)
    # a lamp post
    X = 1.02
    q3(a, [(X - .09, 0, 24), (X + .09, 0, 24), (X + .06, 9, 24), (X - .06, 9, 24)], (150, 152, 150), 1.5)
    q3(a, [(X, 9, 24), (X - 1.7, 9.3, 24), (X - 1.7, 9.12, 24), (X, 8.8, 24)], (150, 152, 150), 1.5)


# ------------------------------------------------------------------------------------------------ the ramp of the car park
def ramp_back(a):
    """Its far wall, the roof's underside and the dark it goes down into: behind the people."""
    d0, d1, x0, x1 = RAMP_D0, RAMP_D1, RAMP_X, 4.2
    down = lambda x: -SLOPE * max(0., x - x0)                                       # noqa: E731
    q3(a, [(x0, 2.75, d1), (x1, 2.75, d1), (x1, down(x1), d1), (x0, 0, d1)], CONC_D, 2)
    q3(a, [(x0 + .95, 2.75, d1), (x1, 2.75, d1), (x1, down(x1), d1), (x0 + .95, down(x0 + .95), d1)], INSIDE, 1.5)
    q3(a, [(x0, 0, d0), (x0, 0, d1), (x1, down(x1), d1), (x1, down(x1), d0)], (128, 124, 118), 1.5)
    q3(a, [(x0 - .2, 2.75, d0 - .15), (x1, 2.75, d0 - .15), (x1, 2.75, d1), (x0 - .2, 2.75, d1)], dk(CONC_D, .8), 1.5)
    for i in range(3):                                                             # strip lights, off
        x = x0 + .9 + i * .9
        q3(a, [(x, 2.72, 7.6), (x + .5, 2.72, 7.6), (x + .5, 2.72, 7.9), (x, 2.72, 7.9)], (222, 218, 202), 1.)
    q3(a, [(x0 - .03, 0, d1), (x0 + .2, 0, d1), (x0 + .2, 2.75, d1), (x0 - .03, 2.75, d1)], CONC, 1.5)


def _font(px, bold=True):
    return ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{"-Bold" if bold else ""}.ttf', px)


def _sign(w, h):
    """SHELTER over its Arabic word, drawn once, large."""
    im = Image.new('RGB', (w, h), SIGN)
    d = ImageDraw.Draw(im)
    b = round(h * .035)
    d.rectangle((b, b, w - b, h - b), outline=WHITE, width=max(2, round(h * .018)))
    plain = '\u0645\u0644\u062C\u0623'                                               # meem, lam, jeem, alef with hamza: read from the right, joined
    rtl = {'direction': 'rtl', 'language': 'ar'} if _raqm() else {}
    ar = plain if _raqm() else '\uFE84\uFEA0\uFEE0\uFEE3'                                # without the joining library: the joined shapes themselves, set out from the left
    for word, tall, mid, way in ((ar, .46, .335, rtl), ('SHELTER', .29, .745, {})):
        f = _font(200)
        x0, y0, x1, y1 = d.textbbox((0, 0), word, font=f, **way)
        k = min(h * tall / (y1 - y0), w * .84 / (x1 - x0))
        f = _font(int(200 * k))
        x0, y0, x1, y1 = d.textbbox((0, 0), word, font=f, **way)
        d.text((w / 2 - (x0 + x1) / 2, h * mid - (y0 + y1) / 2), word, font=f, fill=WHITE, **way)
    return np.asarray(im)


def _raqm():
    from PIL import features
    return features.check('raqm')


_SIGN = []


def ramp_front(a):
    """The near wall, the posts, the roof's edge and the sign: in front of the people."""
    d, x0, x1 = RAMP_D0, RAMP_X, 4.2
    k = a.shape[1] / W                                                              # the paving in front hides whatever of the ramp is lower than it
    X0, Y0 = (int(round(v * k)) for v in xy(x0, 0, d))
    a[Y0:, X0:] = _KEPT[a.shape[1]][Y0:, X0:]
    q3(a, [(x0 + 1.72, 2.75, d), (x1, 2.75, d), (x1, 0, d), (x0 + 1.72, 0, d)], CONC, 2)                                           # past here it is all wall: whoever goes in is gone
    for y in (.9, 1.8):
        line(a, [xy(x0 + 1.72, y, d), xy(x1, y, d)], 1., dk(CONC, .8))
    q3(a, [(x0, 0, d), (x0, .82, d), (x0 + 1.74, .82, d), (x0 + 1.74, 0, d)], CONC, 2)
    n = 9
    for i in range(n):                                                              # black and yellow along its top
        u0, u1 = x0 + i * 1.74 / n, x0 + (i + 1) * 1.74 / n
        q3(a, [(u0, .70, d), (u1, .70, d), (u1, .82, d), (u0, .82, d)], ((226, 184, 76), (60, 58, 60))[i % 2], 1.)
    q3(a, [(x0 - .04, 0, d), (x0 + .12, 0, d), (x0 + .12, 2.75, d), (x0 - .04, 2.75, d)], dk(CONC, 1.05), 2)
    q3(a, [(x0 - .30, 2.72, d - .15), (x1, 2.72, d - .15), (x1, 3.02, d - .15), (x0 - .30, 3.02, d - .15)], dk(CONC, 1.08), 2)
    # the sign, standing on the roof's edge
    d -= .15
    sx0, sx1, sy0, sy1 = x0 - .22, x0 + 1.06, 3.14, 4.16
    for x in (sx0 + .2, sx1 - .2):
        q3(a, [(x - .03, 3.02, d), (x + .03, 3.02, d), (x + .03, sy0 + .05, d), (x - .03, sy0 + .05, d)], METAL, 1.)
    (X0, Y0), (X1, Y1) = xy(sx0, sy1, d), xy(sx1, sy0, d)
    k = a.shape[1] / W
    if not _SIGN:
        _SIGN.append(_sign(1600, int(1600 * (Y1 - Y0) / (X1 - X0))))
    X0, X1, Y0, Y1 = (int(round(v * k)) for v in (X0, X1, Y0, Y1))
    a[Y0:Y1, X0:X1] = cv2.resize(_SIGN[0], (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_AREA)
    poly(a, np.array([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)]) / k, None, 2)


# ------------------------------------------------------------------------------------------------ what falls
SPEED = 24.                                  # metres a second by the time it is down here
# the heavy piece: the tail of a missile torn off and standing on its end, two fins left, its torn edge up; metres from the middle of its foot
SHELL = [(-.56, -.06), (-.55, 1.02), (-.62, 1.30), (-.50, 1.44), (-.60, 1.86), (-.40, 1.62), (-.30, 1.70), (-.34, 2.30), (-.12, 1.82), (-.02, 1.60), (.10, 1.74), (.20, 1.52), (.34, 1.66), (.46, 1.98), (.50, 1.50), (.72, 1.42), (.57, 1.16), (.56, -.06)]
TORN = [(-.50, 1.44), (-.60, 1.86), (-.40, 1.62), (-.30, 1.70), (-.34, 2.30), (-.12, 1.82), (-.02, 1.60), (.10, 1.74), (.20, 1.52), (.34, 1.66), (.46, 1.98), (.50, 1.50), (.30, 1.30), (.12, 1.38), (-.08, 1.22), (-.30, 1.34)]
LEAN = -.15


def _turned(P, ang, at, s):
    c, n = math.cos(ang), math.sin(ang)
    P = np.asarray(P, float) - [0, .95]
    q = np.c_[P[:, 0] * c - P[:, 1] * n, P[:, 0] * n + P[:, 1] * c] + [0, .95]
    return np.c_[at[0] + q[:, 0] * s, at[1] - q[:, 1] * s]


def big_at(t):
    """Height of its foot over the ground and how far it has turned (radians) at t."""
    left = T['crush'] - t
    return (0., 0.) if left <= 1e-6 else (SPEED * left, -2.6 * left)


def big(a, t):
    left = T['crush'] - t
    if left > .9:
        return
    h, ang = big_at(t)
    x, d = CRUSH_AT
    X, Y = xy(x + .55 * max(0, left) * -1.6, h, d)
    s = F / d
    P = lambda Q: _turned(Q, ang + LEAN, (X, Y), s)                                # noqa: E731
    body, band = (198, 194, 184), (160, 84, 62)
    poly(a, P([(-.54, .10), (-1.12, -.04), (-1.16, .42), (-.90, .62), (-.96, .78), (-.55, 1.12)]), dk(body, .82), 2.2)        # one fin, bent, and its broken end
    poly(a, P([(.54, .06), (1.04, -.06), (1.20, .30), (1.02, .40), (1.10, .56), (.55, .98)]), dk(body, .70), 2.2)
    poly(a, P(SHELL), body, 2.4)
    poly(a, P([(-.55, .74), (-.24, .80), (-.10, .98), (.14, .84), (.30, 1.02), (.56, .88), (.57, 1.16), (.72, 1.42), (.50, 1.50), (-.50, 1.44), (-.62, 1.30), (-.55, 1.02)]), CHAR_L, 1.4)      # scorched towards the break
    poly(a, P(TORN), dk(CHAR, .72), 1.8)
    poly(a, P([(-.56, .46), (0, .40), (.56, .46), (.56, .60), (0, .54), (-.56, .60)]), band, 1.5)
    line(a, P([(-.56, .20), (0, .14), (.56, .20)]), 1.4)
    line(a, P([(.20, .62), (.24, .90)]), 1.4)
    for x_ in (-.44, -.30, -.10, .04, .28, .42):
        poly(a, P([(x_ + .018 * math.cos(g), .245 - .05 * (1 - (x_ / .56) ** 2) + .018 * math.sin(g)) for g in np.linspace(0, 6.28, 8, endpoint=False)]), dk(body, .7), 1.)
    for p, q in (((-.14, 1.34), (-.20, 1.98)), ((.24, 1.40), (.02, 1.96))):       # two bent rods in the torn end
        line(a, P([p, ((p[0] + q[0]) / 2 + .09, (p[1] + q[1]) / 2), q]), 3.4)


def cracks(a, t):
    """The paving it broke, under it."""
    if t < T['crush']:
        return
    x, d = CRUSH_AT
    r = np.random.default_rng(5)
    th = np.linspace(0, 2 * np.pi, 19)[:-1]
    R = 1.28 * r.uniform(.8, 1.2, 18)
    q3(a, [(x + R[i] * math.cos(v), 0, d + .62 * R[i] * math.sin(v)) for i, v in enumerate(th)], dk(PAVE, .76), 1.6)
    for i in range(0, 18, 2):
        v = th[i] + r.uniform(-.1, .1)
        q = [(x + k * math.cos(v + .12 * (-1) ** n), 0, d + .62 * k * math.sin(v + .12 * (-1) ** n)) for n, k in enumerate((R[i], R[i] * 1.25, R[i] * r.uniform(1.4, 1.8)))]
        line(a, [xy(*p) for p in q], 1.4, dk(PAVE, .5))


def shadow(a, t):
    """Its shadow on the paving, growing as it comes."""
    left = T['crush'] - t
    if 0 < left < .6:
        x, d = CRUSH_AT
        k = 1.1 - 1.2 * left
        q3(a, [(x + k * math.cos(g), 0, d + .5 * k * math.sin(g)) for g in np.linspace(0, 6.28, 30, endpoint=False)], dk(PAVE, .74), 0)


class Bit:
    """A burning scrap coming down on a slant with its smoke behind it."""

    def __init__(self, seed, t1, x, d, size, v=11.):
        r = np.random.default_rng([77, seed])
        self.t1, self.p, self.size, self.v = t1, np.array([x, 0., d]), size, np.array([r.uniform(1.2, 2.6) * (1 if x < 0 else -1), -v, 0.])
        self.r, self.seed = r.uniform(.7, 1.3, 9), seed

    def at(self, t):
        return self.p + self.v * (t - self.t1)

    def items(self, view, t):
        if not self.t1 - 2.2 < t < self.t1 + 1.1:
            return []
        return [(view.far(self.p[2]), lambda a: self.paint(a, view, t))]

    def paint(self, a, view, t):
        L = []
        for i in range(60):                                                # the smoke it leaves: one thinning rope of it, its edge lumpy
            s = t - i * .019
            if not self.t1 - 2.4 < s <= self.t1:
                continue
            n = int(round(s / .019))
            p = self.at(s) + [.004 * i + .03 * math.sin(n * .9 + self.seed), .012 * i, 0]
            X, Y, m = view.at(p)
            r = self.size * m * (.15 + .0060 * i) * (1 - (i / 62) ** 2.5) * (.8 + .4 * self.r[n % 9])
            g = np.linspace(0, 6.28, 9, endpoint=False)
            L.append((np.c_[r * np.cos(g) * self.r, r * np.sin(g) * self.r[::-1]], X, Y))
        for grow, c in ((2.2, INK), (0, (132, 126, 122))):                     # its one thin line, then the smoke
            for q, X, Y in L[::-1]:
                e = np.linalg.norm(q, axis=1, keepdims=True) + 1e-6
                BL.poly(a, q * (1 + (.7 * grow * a.shape[1] / W) / e) + (X, Y), c, 0)
        if t < self.t1:
            X, Y, m = view.at(self.at(t))
            r, j = self.size * m * .30, int(t * 12) % 3
            for c, f, u in (((196, 84, 48), 1.25, 1.9), ((236, 160, 70), .85, 1.3)):
                P = [(0, 1.), (.8, .4), (.72, -.3), (.34, -u * (.8 + .1 * j)), (.06, -.7), (-.26, -u * (1. - .12 * j)), (-.5, -.5), (-.84, -.1), (-.7, .6)]
                BL.poly(a, [(X + x * r * f, Y + y * r * f) for x, y in P], c, 1.6)
            an = t * 7 + self.seed
            BL.poly(a, [(X + r * .8 * q * math.cos(an + g), Y + r * .8 * q * math.sin(an + g)) for g, q in ((0, 1.), (1.1, .6), (2.2, 1.), (3.5, .7), (4.4, 1.1), (5.4, .5))], CHAR, 1.6)


def effects():
    x, d = CRUSH_AT
    tc = T['crush']
    TH = []
    for i, (t1, hx, hd, s) in enumerate(T['hits']):
        TH += [Bit(i, t1, hx, hd, s), BL.Burst(40 + i, (hx, .35, hd), t1, s * 2.0), BL.Debris(50 + i, (hx, .1, hd), t1, 7, .10, 5.), BL.Fire(60 + i, (hx, 0, hd), s * 1.3, t1 + .15, s * 1.25, grow=lambda t, t1=t1: max(.45, min(1., 1 - (t - t1 - 2.) / 5.))), BL.Smoke(70 + i, (hx, .5, hd), s * .9, t1 + .2, rise=1.7, wind=-.35, life=2.3, every=.26, until=t1 + 3.4)]
    TH += [BL.Dust(3, (x, 0, d - .35), tc - .06, reach=3.0, size=1.0, life=2.6, tall=1.1), BL.Dust(4, (x, 0, d + .5), tc - .06, reach=2.6, size=1.25, life=3.2, tall=1.5),
           BL.Debris(6, (x, .2, d - .3), tc, 20, .17, 6.5, colours=[CHAR, CONC, dk(PAVE, .8), CHAR_L]), BL.Smoke(8, (x - .05, 1.8, d + .25), .42, tc + .6, rise=1.5, wind=-.35, life=2.6, every=.3)]
    return TH


_FX = []


def paint(img, t, people=True):
    """The whole shot at its own second t."""
    if not _FX:
        _FX.append(effects())
    a = np.array(img.convert('RGB'))
    street(a)
    view = VIEW if a.shape[1] == W else BL.View(eye=(0., EYE, 0.), f=F, horizon=HZ, near=1., w=a.shape[1])
    fx = [it for th in _FX[0] for it in th.items(view, t)]                         # (how far, paint(array))
    todo = [(z + .001 * i, 0, fn) for i, (z, fn) in enumerate(fx)]
    todo += [(RAMP_D1 + .01, 0, ramp_back), (RAMP_D0 - .01, 0, ramp_front), (10.7, 0, lambda b: shadow(b, t)), (RAMP_D0 - .02, 0, lambda b: cracks(b, t)), (CRUSH_AT[1] - .1, 0, lambda b: big(b, t))]
    if people:
        import blocks_dubai as P
        todo += [(z, 1, fn) for z, fn in P.items(t)]
    for _, who, fn in sorted(todo, key=lambda q: -q[0]):
        if who:
            im = Image.fromarray(a)
            fn(im, a)
        else:
            fn(a)
    img.paste(Image.fromarray(a))
    return img


def _kind():
    from places_parts import kind

    @kind('dubai', params={'start': 'n'}, defaults={'start': None}, band=True)
    def dubai(p, img, cam, a, t):
        from places_telaviv import zoomed
        cam = getattr(cam, 'cam', cam)
        zoomed(img, t - (START[0] if a['start'] is None else a['start']), (cam.z, cam.cx, cam.cy), paint)


if __name__ == '__main__':
    import practice
    out, *ts = sys.argv[1:]
    if out.endswith('.mp4'):                 # the practice clip, whole
        import blocks_dubai
        blocks_dubai.fight()
        practice.clip(out, paint, 9.)
        sys.exit()
    bare = '--bare' in ts
    practice.strip(out, lambda im, t: paint(im, t, not bare), [float(t) for t in ts if t[0] != '-'], tall=1150)
else:
    _kind()
