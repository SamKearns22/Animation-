#!/usr/bin/env python3
"""MAP  Miami, seen across the water (view `bay`) and from the air (view `air`), for First Strike (28 Dec 2026). Flat shapes, one line; every tower and street has a name and a place in metres.

  city(view) .............. the one list of everything that stands: name, x and d (middle of its foot, metres), w, deep, turn (degrees), h, its style, its top, its roof. d is metres away from the camera's track
  lens(view, t) ........... the camera at t: .p(x, d, z) -> the page (1080 x 1920). `air` slides right SPEED metres a second from START['air']; everything sits still in metres and only the lens moves
  paint(img, view, t, between=[(d, draw(img))]) .. the whole picture, far to near; `between` slips a drone, a blast or a missile in at its own distance
  the places-file words: `miami sky`, `miami water`, `miami ground`, `miami city: ... far D near D` (one line a rank, so what the film's extra() draws at D metres falls between them)
  Tops: flat, step, plant, crown, mast, slant (corner heights). Styles: balcony, grid, glass, rib, bands, slab. Roofs: pool, heli, garden, tennis, ac.
Photos: references/first-strike/sam-1 (bay), sam-2 and sam-3 (air).
Map: pen | lens | faces of a tower | tower | palms, trees, cars, boats | sky | the bay's city, shore and water | the air's plan, ground, city | paint | the words for places.py
"""
import functools
import math
import os
import random
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import houseline               # noqa: E402
import rustic                  # noqa: E402
from ink import INK              # noqa: E402
from setparts import dk, mix     # noqa: E402

LENS = {'bay': (2.5, 1236., 2376.), 'air': (150., 640., 1200.)}      # height (m), the horizon's row, the lens (dots)
SPEED = 23.                      # metres a second the air view slides to the right
START = {'bay': 0., 'air': 0.}   # when each view's shot begins on the film's clock (the film sets it)
THINGS = {}                      # {view: [things]}: drones, missiles, lasers: anything with items(blast.View, seconds of the shot) -> [(metres away, paint(array))], each laid at its own distance among the towers
RAID = {}                        # {view: miami_hit.attack(...)}: the city under attack; empty, it stands whole
LW, DT = 2, 1                    # an outline, a line inside a shape: First Strike's own widths. A new film's: houseline.py
SUN = (.86, -.51)                # where the light comes from, on the plan: over the sea on the right, a little on our side


def rnd(*key):
    """A number 0 to 1 that is always the same for the same key."""
    h = 2166136261
    for c in repr(key).encode():
        h = ((h ^ c) * 16777619) & 0xffffffff
    h ^= h >> 15
    return ((h * 2246822519) & 0xffffffff) / 4294967296.


# ================================================================================================ the pen
class Pen:
    """Paints flat shapes on an array of dots. Points are in dots of the array."""
    def __init__(self, a, k=1.):
        self.a, self.k = a, k

    def c(self, col):
        return (*[int(v) for v in col[:3]], 255)[:self.a.shape[2]]

    def many(self, polys, col):
        if len(polys):
            cv2.fillPoly(self.a, [np.round(np.asarray(q) * 16).astype(np.int32) for q in polys], self.c(col), cv2.LINE_AA, 4)

    def poly(self, q, col=None, line=INK, lw=LW):
        q = np.asarray(q, float)
        if col is not None:
            cv2.fillPoly(self.a, [np.round(q * 16).astype(np.int32)], self.c(col), cv2.LINE_AA, 4)
        if line is not None:
            self.lines([q], line, lw, True)

    def lines(self, qs, col=INK, lw=DT, shut=False):
        if len(qs):
            cv2.polylines(self.a, [np.round(np.asarray(q, float) * 16).astype(np.int32) for q in qs], shut, self.c(col), max(1, int(houseline.line(lw, LW, self.k, True) + .49)) if rustic.fine() else max(1, int(round(lw * self.k))), cv2.LINE_AA, 4)


# ================================================================================================ the lens
class Lens:
    """A level camera at plan place x: p() gives the page, P() the array's dots (page zoomed by the film's camera, times k)."""
    def __init__(self, view, x=0., zoom=(1., 540., 960.), k=1.):
        self.view, self.x, self.zoom, self.k = view, x, zoom, k
        self.up, self.hz, self.f = LENS[view]

    def p(self, x, d, z=0.):
        return 540. + (x - self.x) * self.f / d, self.hz - (z - self.up) * self.f / d

    def ppm(self, d):
        return self.f / d

    def page(self, q):
        z, cx, cy = self.zoom
        q = np.asarray(q, float)
        return np.stack([((q[..., 0] - cx) * z + 540.) * self.k, ((q[..., 1] - cy) * z + 960.) * self.k], -1)

    def P(self, x, d, z):
        x, d, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(d, float), np.asarray(z, float))
        d = np.maximum(d, 1.)
        return self.page(np.stack(self.p(x, d, z), -1))

    def seen(self, x, d, half):
        return abs((x - self.x) * self.f / d) < 560. + half * self.f / d


def lens(view, t, zoom=(1., 540., 960.), k=1.):
    return Lens(view, 58. + SPEED * (t - START['air']) if view == 'air' else 0., zoom, k)


def view_of(L):
    """The same camera as blast.py and swarm.py know it (they write a place as x, up, away)."""
    import blast
    z, cx, cy = L.zoom
    return blast.View((L.x, L.up, 0.), L.f * z, (L.hz - cy) * z + 960., (540. - cx) * z + 540., 3., 1080 * L.k)


def rough(q, key, ppm, amp=1.9, shut=True):
    """An outline cut by hand: each edge in a few straight snips, nudged, always the same for the same thing (it goes along with it when the camera slides)."""
    q = np.asarray(q, float)
    if rustic.fine():
        return q                                                # settings are straight (Sam, 28 Dec)
    out, n = [], len(q)
    for i in range(n if shut else n - 1):
        a, b = q[i], q[(i + 1) % n]
        m = 1 + int(rnd(key, i, 'n') * 2.99)
        out.append(a)
        v = b - a
        L = math.hypot(*v)
        if L < 14:
            continue
        nrm = np.array([-v[1], v[0]]) / L
        for j in range(1, m):
            u = (j + .5 * (rnd(key, i, j) - .5)) / m
            out.append(a + v * u + nrm * amp * 2 * (rnd(key, i, j, 'o') - .5))
    if not shut:
        out.append(q[-1])
    return np.array(out)


# ================================================================================================ a tower's faces
HAZE = {'bay': (206, 206, 226), 'air': (226, 206, 220)}


def tone(col, n):
    """A flat colour for a face by the way it looks: towards the sun, across it, or away."""
    s = n[0] * SUN[0] + n[1] * SUN[1]
    if s > .62:
        return mix(col, (255, 238, 214), .38)
    if s > -.05:
        return mix(col, (236, 214, 220), .10)
    return mix(dk(col, .80), (112, 112, 168), .24)


def cells(F, us, zs, du, dz, keep=None):
    """Quads on a face: one for every u in us and z in zs, du wide and dz tall."""
    U, Z = np.meshgrid(us, zs)
    U, Z = U.ravel(), Z.ravel()
    if keep is not None:
        m = keep(U, Z)
        U, Z = U[m], Z[m]
    if not len(U):
        return []
    u = np.stack([U, U + du, U + du, U], -1)
    z = np.stack([Z, Z, Z + dz, Z + dz], -1)
    return list(F(u, z))


def face(pen, F, W, H, T, ppm, i, n, light, wide):
    """What one side of a tower shows. F(u, z) -> dots; W its width in metres, H its height (the lowest of its top corners); wide: how much of its width we see (1 square on)."""
    style, seed = T['style'], T['seed']
    wall, win = tone(T['col'], n), tone(T['win'], n)
    wall, win = mix(wall, light[0], light[1]), mix(win, light[0], light[1])
    pale, deep = mix(win, (250, 240, 236), .42), dk(win, .80)
    fl = max(3.4, 9.5 / ppm) * (.94 + .16 * rnd(seed, 'fl'))                       # a floor, never closer than nine and a half dots: finer lines shimmer when the city slides
    col = max(5.2, 13. / max(.05, ppm * wide)) * (.9 + .3 * rnd(seed, 'col'))
    lo = min(6., H * .12)
    nf, nc = max(1, int((H - lo - 1.5) / fl)), max(1, int(round((W - 1.6) / col)))
    fl, col = (H - lo - 1.5) / nf, (W - 1.6) / nc
    zs, us = lo + fl * np.arange(nf), .8 + col * np.arange(nc)
    some = lambda p, w: (lambda U, Z: np.array([rnd(seed, i, w, int(round(u * 10)), int(round(z * 10))) < p for u, z in zip(U, Z)], bool))      # noqa: E731
    if ppm * wide * W < 7:                                                          # a sliver: its colour is enough
        return wall, win
    if style == 'grid':
        pen.many(cells(F, us + col * .2, zs + fl * .22, col * .6, fl * .56), win)
        pen.many(cells(F, us + col * .2, zs + fl * .22, col * .6, fl * .56, some(.16, 'p')), pale)
    elif style == 'balcony':
        pen.many(cells(F, [.8], zs + fl * .40, W - 1.6, fl * .48), win)
        pen.many(cells(F, us + col * .12, zs + fl * .40, col * .5, fl * .48, some(.24, 'p')), pale)
        pen.many(cells(F, us + col * .1, zs + fl * .40, col * .72, fl * .48, some(.16, 'd')), deep)
        pen.many(cells(F, us[::2] - col * .1, [lo], col * .26, H - lo - 1.), wall)
    elif style == 'bands':
        pen.many(cells(F, [.0], zs + fl * .36, W, fl * .52), win)
        pen.many(cells(F, us, zs + fl * .36, col, fl * .52, some(.2, 'p')), pale)
    elif style == 'slab':                                                           # the big white block: small square windows, two dark seams of balconies
        pen.many(cells(F, us + col * .24, zs + fl * .24, col * .52, fl * .54), win)
        for u in (.31, .66):
            pen.many(cells(F, [W * u], [lo], W * .055, H - lo - 1.5), deep)
            pen.many(cells(F, [W * u], zs + fl * .1, W * .055, fl * .2), wall)
    elif style == 'rib':
        pen.many(cells(F, us + col * .22, [lo], col * .56, H - lo - 1.5), win)
        pen.many(cells(F, us + col * .22, zs, col * .56, fl * .26), dk(wall, .86))
        pen.many(cells(F, us + col * .22, zs + fl * .26, col * .56, fl * .74, some(.13, 'p')), pale)
    elif style == 'glass':
        pen.many(cells(F, [0.], [0.], W, H), win)
        pen.many(cells(F, us, zs, col, fl, some(.20, 'p')), mix(win, pale, .6))
        pen.many(cells(F, us, zs, col, fl, some(.13, 'd')), deep)
        pen.many(cells(F, [0.], zs, W, max(.5, 1.7 / ppm)), wall)
        pen.many(cells(F, us[1::2], [lo], max(.4, 1.5 / ppm / max(.3, wide)), H - lo), wall)
    if lo * ppm > 5:                                                                # the ground floor: darker, with doors and shops
        pen.many(cells(F, us + col * .12, [lo * .12], col * .76, lo * .62), deep)
    return wall, win


def foot(T):
    """The corners of a tower on the plan, going round."""
    if 'foot' in T:
        return T['foot']
    w, e, a = T['w'] / 2, T['deep'] / 2, math.radians(T['turn'])
    c, s = math.cos(a), math.sin(a)
    q = [(-w, -e), (w, -e), (w, e), (-w, e)]
    if T['top'] == 'round':
        q = [(-w, -e * .5), (-w * .55, -e), (w * .55, -e), (w, -e * .5), (w, e), (-w, e)]
    return [(T['x'] + u * c - v * s, T['d'] + u * s + v * c) for u, v in q]


def haze(T, view):
    d = T['d']
    if view == 'bay':
        return HAZE['bay'], min(.5, max(0., (d - 990) / 700))
    return HAZE['air'], min(.72, max(0., (d - 330) / 2100) ** .8)


def tower(pen, L, T, z0=0., only=None):
    """One tower, whole: its seen sides far to near, its roof if we look down on it, what stands on top. z0: where it stands."""
    q = foot(T)
    h = T['h']
    ppm = L.ppm(T['d'])
    light = haze(T, L.view)
    n = len(q)
    xs = [a for a, _ in q]
    mid = sum(xs) / n, sum(b for _, b in q) / n
    span = max(1., max(xs) - min(xs))
    hs = [h + T['slant'] * (a - mid[0]) / span for a, _ in q]
    line = mix(INK, light[0], light[1] * .8)
    sides = []
    for i in range(n):
        a, b = q[i], q[(i + 1) % n]
        ex, ed = b[0] - a[0], b[1] - a[1]
        W = math.hypot(ex, ed)
        nx, nd = ed / W, -ex / W                                                    # outward (the corners go round with the front first, left to right)
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        vx, vd = L.x - m[0], -m[1]
        see = (vx * nx + vd * nd) / math.hypot(vx, vd)
        if see > .004:
            sides.append((math.hypot(vx, vd), i, a, b, W, (nx, nd), see))
    for _, i, a, b, W, nrm, see in sorted(sides, key=lambda s: -s[0]):
        ha, hb = hs[i], hs[(i + 1) % n]
        F = lambda u, z, a=a, b=b, W=W: L.P(a[0] + (b[0] - a[0]) * u / W, a[1] + (b[1] - a[1]) * u / W, z0 + z)      # noqa: E731
        out = rough(F(np.array([0., W, W, 0.]), np.array([0., 0., hb, ha])), (T['seed'], i), ppm, 2. * L.k)
        wall = mix(tone(T['col'], nrm), *light)
        pen.poly(out, wall, None)
        face(pen, F, W, min(ha, hb), T, ppm, i, nrm, light, see)
        if T['mark'] and i == T.get('mark side', 0):
            marks(pen, F, W, h, T, light, nrm)
        pen.poly(out, None, line, LW)
    top = [(x, d) for x, d in q]
    if L.up > z0 + h - abs(T['slant']):                                              # we look down on it
        r = rough(L.P([x for x, _ in top], [d for _, d in top], [z0 + v for v in hs]), (T['seed'], 'roof'), ppm, 1.6 * L.k)
        rc = mix(T['roofcol'], *light)
        pen.poly(r, rc, line, LW)
        if ppm > 1.6:
            c = np.array(mid)
            inn = [c + (np.array(p) - c) * (1 - min(.12, 1.6 / max(8., T['w'])) * 2) for p in top]
            pen.poly(L.P([p[0] for p in inn], [p[1] for p in inn], [z0 + v for v in hs]), dk(rc, .93), mix(rc, INK, .45), DT)
        roof(pen, L, T, z0, light)
    crown(pen, L, T, z0, hs, light)


def sub(T, **k):
    return dict(T, mark=None, slant=0., roof=(), top='plain', **{'foot': None, **k}) if 'foot' in k else {a: b for a, b in dict(T, mark=None, slant=0., roof=(), top='plain', **k).items() if a != 'foot'}


def crown(pen, L, T, z0, hs, light):
    """What stands on top."""
    top, h, s = T['top'], T['h'], T['seed']
    if top == 'plain' or top == 'round' and T['h'] < 50:
        return
    line = mix(INK, light[0], light[1] * .8)
    if top == 'step':
        a = sub(T, w=T['w'] * .70, deep=T['deep'] * .74, h=T['h'] * .10 + 3, seed=s + 1)
        tower(pen, L, a, z0 + h)
        tower(pen, L, sub(a, w=T['w'] * .36, deep=T['deep'] * .4, h=T['h'] * .05 + 3, seed=s + 2, style='rib'), z0 + h + a['h'])
        return
    if top in ('plant', 'mast', 'round', 'flat'):
        w = T['w'] * (.34 + .3 * rnd(s, 'pw'))
        off = (rnd(s, 'po') - .5) * (T['w'] - w) * .6
        a = math.radians(T['turn'])
        tower(pen, L, sub(T, x=T['x'] + off * math.cos(a), d=T['d'] + off * math.sin(a), w=w, deep=T['deep'] * .45, h=min(7., 3 + h * .025), style='none', col=dk(T['col'], .92), seed=s + 3), z0 + h)
        if top == 'mast':
            x = T['x'] + off
            q = L.P([x, x], [T['d']] * 2, [z0 + h + 4, z0 + h + 4 + min(30., h * .16)])
            pen.lines([q], line, LW)
    if top == 'crown':                                                              # the tallest one: a dark glass band, then a pale rim
        tower(pen, L, sub(T, w=T['w'] * .97, deep=T['deep'] * .97, h=7., style='none', col=(56, 74, 104), win=(56, 74, 104), seed=s + 4), z0 + h)
        tower(pen, L, sub(T, h=2.6, style='none', col=(226, 232, 238), seed=s + 5), z0 + h + 7.)


def marks(pen, F, W, h, T, light, nrm):
    """What a local knows a tower by."""
    line = mix(INK, light[0], light[1] * .8)
    if T['mark'] == 'zigzag':                                                       # the tall orange zigzag at the foot of the white slab
        c = mix(tone((236, 112, 44), nrm), *light)
        for a, b, z1 in ((.50, .72, .46), (.72, .94, .46)):
            pen.poly(F(np.array([W * a, W * (a + .07), W * b, W * (b - .07)]), np.array([h * .015, h * .015, h * z1, h * z1])[[0, 1, 2, 3]]) if a < .6 else
                     F(np.array([W * (a - .07), W * a, W * b, W * (b - .07)]), np.array([h * z1, h * z1, h * .015, h * .015])), c, line, DT)
    if T['mark'] == 'patch':                                                        # an orange square half way up the dark brown one
        pen.poly(F(np.array([W * .12, W * .88, W * .88, W * .12]), h * np.array([.50, .50, .55, .55])), mix(tone((240, 150, 52), nrm), *light), line, DT)
    if T['mark'] == 'cap':                                                          # a warm coloured top storey
        pen.poly(F(np.array([W * .30, W * .72, W * .72, W * .30]), h * np.array([.86, .86, .95, .95])), mix(tone((240, 172, 64), nrm), *light), line, DT)
    if T['mark'] == 'middle':                                                       # a painted strip down the middle of a cream block
        pen.poly(F(np.array([W * .40, W * .60, W * .60, W * .40]), h * np.array([.03, .03, .97, .97])), mix(tone((232, 158, 92), nrm), *light), line, DT)
        n = max(3, int(h / 7))
        pen.many(cells(F, [W * .44], h * (.05 + .9 * np.arange(n) / n), W * .12, h * .9 / n * .5), mix(tone((116, 96, 108), nrm), *light))


def roof(pen, L, T, z0, light):
    """What lies on a roof we look down on: a pool, a helipad, a garden, a tennis court, boxes of plant."""
    ppm = L.ppm(T['d'])
    if ppm < 1.5:
        return
    a, z = math.radians(T['turn']), z0 + T['h']
    c, s = math.cos(a), math.sin(a)
    w, e = T['w'], T['deep']
    R = lambda u, v, up=0.: L.P(T['x'] + np.asarray(u, float) * w * c - np.asarray(v, float) * e * s, T['d'] + np.asarray(u, float) * w * s + np.asarray(v, float) * e * c, z + up)      # noqa: E731
    sq = lambda u0, u1, v0, v1: R([u0, u1, u1, u0], [v0, v0, v1, v1])               # noqa: E731
    col = lambda q: mix(q, *light)                                                  # noqa: E731
    line = mix(INK, light[0], light[1] * .8)
    for j, (what, u, v) in enumerate(T['roof']):
        if what == 'pool':
            pen.poly(sq(u - .20, u + .20, v - .20, v + .20), col((236, 222, 204)), mix(col((236, 222, 204)), INK, .5), DT)
            pen.poly(sq(u - .15, u + .15, v - .12, v + .13), col((86, 190, 214)), line, DT)
            pen.many([sq(u - .11 + .09 * i, u - .06 + .09 * i, v - .02 + .05 * (i % 2), v + .015 + .05 * (i % 2)) for i in range(3)], col((196, 236, 240)))
            if ppm > 4:
                for i in range(5):                                                  # sunbeds
                    uu = u - .17 + .075 * i
                    pen.poly(sq(uu, uu + .035, v + .15, v + .19), col((250, 246, 238)), None)
        if what == 'heli':
            th = np.linspace(0, 2 * math.pi, 25)[:-1]
            r = min(w, e) * .30
            pen.poly(R(u + r / w * np.cos(th), v + r / e * np.sin(th)), col((120, 128, 146)), line, DT)
            pen.lines([R(u + .82 * r / w * np.cos(th), v + .82 * r / e * np.sin(th))], col((244, 240, 232)), LW, True)
            g = lambda p, q, m, n: sq(u + p * r / w, u + q * r / w, v + m * r / e, v + n * r / e)         # noqa: E731
            pen.many([g(-.42, -.22, -.5, .5), g(.22, .42, -.5, .5), g(-.3, .3, -.1, .1)], col((244, 240, 232)))
        if what == 'tennis':
            pen.poly(sq(u - .24, u + .24, v - .30, v + .30), col((92, 150, 118)), line, DT)
            pen.poly(sq(u - .17, u + .17, v - .23, v + .23), col((74, 116, 178)), col((240, 240, 236)), LW)
            pen.lines([R([u - .17, u + .17], [v, v]), R([u, u], [v - .12, v + .12])], col((240, 240, 236)), DT)
        if what == 'garden':
            pen.poly(sq(u - .22, u + .22, v - .26, v + .26), col((122, 156, 92)), line, DT)
            for i in range(5):
                bush(pen, *R(u - .16 + .08 * i, v + .14 * (rnd(T['seed'], j, i) - .5)), 1.7 * ppm * L.k * L.zoom[0], col((84, 126, 78)), line, (T['seed'], j, i))
        if what == 'ac':
            for i in range(3 + int(rnd(T['seed'], j) * 3)):
                x = T['x'] + (u + .13 * i - .16) * w * c - v * e * s
                d = T['d'] + (u + .13 * i - .16) * w * s + v * e * c
                box(pen, L, x, d, min(3.4, w * .09), min(3., e * .14), 2.2, z, col((206, 204, 206)), line)


def box(pen, L, x, d, w, deep, h, z, c, line=INK, lw=DT):
    """A small plain box (roof plant, a car's body): its front, the side we see, its top."""
    x0, x1, d0, d1 = x - w / 2, x + w / 2, d - deep / 2, d + deep / 2
    if L.x < x0 or L.x > x1:
        xs, k = (x0, .74) if L.x < x0 else (x1, 1.08)
        pen.poly(L.P([xs, xs, xs, xs], [d0, d1, d1, d0], [z, z, z + h, z + h]), tuple(min(255, v) for v in dk(c, k)), line, lw)
    if L.up > z + h:
        pen.poly(L.P([x0, x1, x1, x0], [d0, d0, d1, d1], z + h), mix(c, (255, 246, 236), .4), line, lw)
    pen.poly(L.P([x0, x1, x1, x0], d0, [z, z, z + h, z + h]), c, line, lw)


# ================================================================================================ green things, cars, boats
def lump(cx, cy, rx, ry, key, n=9, bump=.17):
    th = np.linspace(0, 2 * math.pi, n * 4 + 1)[:-1]
    r = 1 + bump * np.abs(np.sin(th * n / 2 + 6 * rnd(key, 'a'))) - bump * .5 + .08 * np.sin(th * 2 + 6 * rnd(key, 'b'))
    return np.stack([cx + rx * r * np.cos(th), cy + ry * r * np.sin(th)], -1)


def bush(pen, x, y, r, c, line, key):
    if r < 1.6:
        pen.poly(lump(x, y, r, r * .8, key, 5), c, None)
        return
    q = lump(x, y - r * .5, r, r * .8, key, 7)
    pen.poly(q, c, None)
    if r > 7:
        pen.poly(lump(x - r * .22, y - r * .2, r * .62, r * .34, (key, 'u'), 6), dk(c, .84), None)
    pen.poly(q, None, line, LW if r > 9 else DT)


def palm(pen, L, x, d, h, c, line, key, z=0., sway=0.):
    """A palm: a thin leaning trunk and a star of drooping leaves."""
    s = L.ppm(d) * L.k * L.zoom[0]
    fx, fy = L.P(x, d, z)
    lean = (rnd(key, 'l') - .5) * .3 * h * s
    hx, hy = fx + lean, fy - h * s
    r = h * s * (.42 + .1 * rnd(key, 'r'))
    trunk = mix((150, 122, 98), c, .15)
    if h * s < 16:                                                                  # far off: a stroke and a tuft
        pen.lines([[(fx, fy), (hx, hy)]], dk(trunk, .7), DT)
        pen.poly(lump(hx, hy, r * .85, r * .5, key, 5, .5), c, None)
        return
    w = max(1., .16 * s)
    mx, my = fx + lean * .3, fy - h * s * .5
    pen.poly([(fx - w, fy), (mx - w * .7, my), (hx - w * .6, hy), (hx + w * .6, hy), (mx + w * .7, my), (fx + w, fy)], trunk, line, DT)
    n = 7 + int(rnd(key, 'n') * 2.9)
    leaves = []
    for i in range(n):
        a = 2 * math.pi * (i + .5 * rnd(key, i)) / n + sway * .05
        ux, uy = math.cos(a), math.sin(a) * .62 - .12
        tip = (hx + ux * r, hy + uy * r + r * .30)
        m = (hx + ux * r * .58, hy + uy * r * .62 - r * .10)
        nx, ny = -uy * r * .13, ux * r * .13
        leaves.append((uy, [(hx, hy), (m[0] + nx, m[1] + ny - r * .05), tip, (m[0] - nx, m[1] - ny + r * .07)]))
    for uy, q in sorted(leaves, key=lambda v: v[0]):
        pen.poly(q, c if uy > -.25 else dk(c, .82), line, DT)


CARS = ((232, 230, 226), (238, 240, 242), (60, 66, 80), (176, 60, 56), (92, 126, 166), (196, 198, 202), (226, 176, 72), (118, 148, 134))


def car(pen, L, x, d, along, key, light):
    """A car: body, cabin. along: 'x' it stands across the page, 'd' it points away."""
    c, line = mix(CARS[int(rnd(key, 'c') * len(CARS))], *light), mix(INK, light[0], light[1] * .8)
    w, e = (4.5, 1.9) if along == 'x' else (1.9, 4.5)
    if L.ppm(d) < 1.6:
        pen.poly(L.P([x - w / 2, x + w / 2, x + w / 2, x - w / 2], [d - e / 2, d - e / 2, d + e / 2, d + e / 2], .8), c, None)
        return
    box(pen, L, x, d, w, e, .85, .25, c, line)
    a = .58 if along == 'x' else .84
    b = .84 if along == 'x' else .58
    x0, x1, d0, d1 = x - w * a / 2, x + w * a / 2, d - e * b / 2, d + e * b / 2
    pen.poly(L.P([x0, x1, x1, x0], [d0, d0, d1, d1], [1.1, 1.1, 1.1, 1.1]), mix((66, 80, 104), *light), line, DT)
    pen.poly(L.P([x0 + w * .1, x1 - w * .1, x1 - w * .1, x0 + w * .1], [d0 + e * .1, d0 + e * .1, d1 - e * .1, d1 - e * .1], 1.6), c, None)


def yacht(pen, L, x, d, long, light, key, way=0):
    """A white motor yacht, side on; way: 1 or -1 when it is under way (a wake)."""
    c, line = mix((246, 244, 240), *light), mix(INK, light[0], light[1] * .7)
    f = -1 if way < 0 or rnd(key, 'f') < .5 and way == 0 else 1
    h = long * .11
    if way:
        pen.poly(L.P(x - f * long * np.array([.4, 2.6, 2.4, .4]), d + long * np.array([-.05, -.28, .28, .05]), 0.), mix((206, 224, 232), *light), None)
    B = lambda q: L.P([x + f * long * u for u, _ in q], d, [long * v for _, v in q])      # noqa: E731
    pen.poly(B([(-.5, 0), (.40, 0), (.54, .12), (-.5, .09)]), c, line, DT)
    pen.poly(B([(-.36, .09), (.20, .10), (.10, .19), (-.34, .19)]), c, line, DT)
    pen.poly(B([(-.28, .12), (.12, .125), (.07, .165), (-.28, .165)]), mix((52, 66, 94), *light), None)
    if h * L.ppm(d) > 2:
        pen.poly(B([(-.24, .19), (.0, .19), (-.05, .245), (-.22, .245)]), c, line, DT)


# ================================================================================================ the sky
SKY = {'bay': ((46, 104, 178), (72, 132, 200), (108, 160, 216), (150, 184, 226), (190, 198, 228), (222, 204, 224), (242, 212, 216)),
       'air': ((104, 150, 208), (138, 174, 220), (174, 192, 226), (208, 200, 224), (236, 200, 212), (248, 200, 196), (252, 212, 188))}
CLOUD = {'bay': ((198, 206, 232), (228, 214, 230)), 'air': ((246, 196, 204), (232, 176, 196))}


def torn(x, seed, wide, tall):
    """The torn lower edge of a strip of sky (dots up or down at x)."""
    y = np.zeros_like(x)
    for j, p in enumerate((1., .47, .21, .087)):
        y += tall * p ** .75 * np.sin(2 * math.pi * x / (wide * p) + 7 * rnd(seed, j))
    return y


def sky(pen, L, t):
    """Flat torn strips of colour, deep above, pink low down, each drifting a little; a few long flat clouds."""
    view, hz = L.view, L.hz
    cols = SKY[view]
    t = t - START[view]
    y0 = {'bay': 60., 'air': -40.}[view]
    pen.a[:] = pen.c(cols[0])
    x = np.linspace(-20, 1100, 141)
    n = len(cols)
    slide = L.x * L.f / 9000.                                                       # so far away that the slide hardly moves it
    for i in range(1, n):
        y = y0 + (hz - y0) * (i / n) ** {'bay': 1.45, 'air': 1.}[view] * {'bay': .86, 'air': 1.}[view] + torn(x + slide + t * (3 + i), (view, 's', i), 1500., 9.)
        q = np.concatenate([np.stack([x, y], -1), [(1100, hz + 20), (-20, hz + 20)]])
        pen.poly(L.page(q), cols[i], None)
    for i in range({'bay': 7, 'air': 8}[view]):
        u, v = rnd(view, 'cx', i), (i + .5 * rnd(view, 'cy', i)) / {'bay': 7, 'air': 8}[view]
        wide = 120 + 230 * rnd(view, 'cw', i)
        y = y0 + 70 + (hz - y0 - 190) * v
        far = .5 + .8 * v
        cx = (u * 1700 - slide * (2.2 - far) - t * (4 + 3 * u) + 300) % 1700 - 300
        th = np.linspace(0, 1, 34)
        up = np.sin(math.pi * th) ** .6 * (13 + 15 * rnd(i, 'h')) * (1 + .5 * np.abs(np.sin(th * (9 + 5 * rnd(i, 'k')) + i)))
        dn = np.sin(math.pi * th) ** .8 * (4 + 5 * np.abs(np.sin(th * 13 + i * 2)))
        xs = cx + wide * (th - .5) * 2
        c = CLOUD[view][i % 2]
        pen.poly(L.page(np.concatenate([np.stack([xs, y - up], -1), np.stack([xs, y + dn], -1)[::-1]])), c, None)
        if i % 2 == 0:
            pen.poly(L.page(np.concatenate([np.stack([xs * .7 + cx * .3, y - up * .35], -1), np.stack([xs * .7 + cx * .3, y + dn], -1)[::-1]])), mix(c, cols[2], .45), None)


# ================================================================================================ the city: one list a view
BASE = dict(turn=0., top='plant', style='balcony', col=(238, 232, 224), win=(116, 146, 178), roofcol=(206, 200, 198), roof=(), mark=None, slant=0.)
WHITE, CREAM, SAND, PINK = (242, 238, 232), (240, 224, 196), (222, 196, 160), (240, 206, 194)
SEA, TEAL, NAVY, SLATE, BROWN = (104, 158, 190), (112, 180, 184), (58, 94, 142), (112, 132, 160), (96, 72, 62)


def T(name, x, d, w, h, deep=None, **k):
    return dict(BASE, name=name, x=x, d=d, w=w, h=h, deep=deep or w * .8, seed=int(rnd(name) * 1e6), **k)


@functools.lru_cache(None)
def city(view):
    """Everything that stands, far to near: a tuple of towers."""
    got = _bay() if view == 'bay' else _air()
    names = [q['name'] for q in got]
    assert len(set(names)) == len(names), 'two towers share a name'
    return tuple(sorted(got, key=lambda q: -q['d']))


def _bay():
    """sam-1, squeezed to a tall page: the ones a local would know keep their order, their colours and their heights beside each other."""
    m = lambda x, d: (x - 540.) * d / LENS['bay'][2]                                 # noqa: E731  from a place on the page to metres
    H = lambda y, d: LENS['bay'][0] + (LENS['bay'][1] - y) * d / LENS['bay'][2]     # noqa: E731
    def at(name, px, wide, y, d, **k):
        return T(name, m(px, d), d, wide * d / LENS['bay'][2], H(y, d), **k)
    return [
        # far rank
        at('far glass', 262, 66, 838, 1180, style='glass', col=SLATE, win=(126, 154, 184), top='step', turn=14),
        at('far white', 44, 60, 1000, 1200, style='bands', col=WHITE, win=SLATE),
        at('far slant', 316, 74, 800, 1130, style='glass', col=(140, 160, 184), win=(92, 124, 162), slant=-20., top='plain', turn=-12),
        at('far cream', 640, 70, 846, 1160, style='rib', col=CREAM, win=SLATE, top='mast'),
        at('far blue', 936, 60, 880, 1200, style='glass', col=SLATE, win=SEA, top='plant'),
        at('far teal', 1034, 58, 940, 1180, style='balcony', col=WHITE, win=TEAL),
        at('navy tower', 818, 74, 600, 1080, style='glass', col=(120, 150, 186), win=NAVY, top='plant', turn=-16),
        # the middle rank
        at('pale block', 208, 78, 770, 1040, style='balcony', col=WHITE, win=(122, 164, 196), top='step', turn=10),
        at('brown tower', 398, 74, 602, 985, style='balcony', col=BROWN, win=(52, 44, 50), top='plant', mark='patch', turn=9, deep=30),
        at('panorama', 528, 128, 470, 1000, style='glass', col=(214, 230, 240), win=(142, 188, 216), top='crown', turn=-13, deep=34),
        at('bronze', 668, 70, 756, 1010, style='bands', col=(168, 128, 100), win=(74, 84, 108), top='step', turn=12),
        at('white glass', 768, 104, 806, 1010, style='bands', col=(230, 238, 244), win=(96, 142, 186), top='plant', turn=10),
        at('white round', 906, 78, 786, 1000, style='balcony', col=WHITE, win=(108, 138, 172), top='round'),
        at('blue peak', 1050, 82, 850, 1000, style='glass', col=(170, 200, 220), win=(88, 140, 184), slant=22., top='plain', turn=-10),
        # the front rank
        at('glass curve', 34, 84, 962, 940, style='bands', col=(214, 232, 238), win=(92, 154, 186), slant=13., top='plain', turn=8),
        at('striped', 132, 102, 902, 930, style='balcony', col=(238, 234, 226), win=(66, 72, 92), top='plant', mark='cap', turn=-8),
        at('zigzag slab', 274, 132, 852, 930, style='slab', col=(240, 238, 236), win=(110, 128, 156), top='plant', mark='zigzag', turn=-4),
        at('small white', 452, 62, 988, 930, style='balcony', col=WHITE, win=(132, 152, 178), turn=10),
        at('front white', 566, 116, 1064, 915, style='grid', col=(246, 240, 232), win=(134, 160, 186), top='flat', turn=-6),
        at('cream block', 690, 104, 1030, 920, style='grid', col=(232, 196, 150), win=(128, 108, 112), top='step', mark='middle', turn=6),
        at('pale blue', 802, 72, 1000, 925, style='bands', col=(206, 224, 236), win=(110, 154, 190), turn=-9),
        at('stepped cream', 978, 92, 976, 930, style='grid', col=(244, 220, 172), win=(150, 128, 116), top='step', mark='middle', turn=-7),
        at('low cream', 890, 110, 1128, 900, style='grid', col=CREAM, win=(140, 128, 132), top='flat'),
        at('low white', 1064, 76, 1108, 900, style='bands', col=WHITE, win=(128, 150, 176), top='flat'),
        at('low left', 60, 96, 1140, 900, style='grid', col=(236, 216, 196), win=(130, 126, 140), top='flat'),
        at('low middle', 408, 88, 1150, 900, style='bands', col=(238, 232, 222), win=(122, 142, 166), top='flat'),
        at('low right', 770, 70, 1160, 895, style='grid', col=WHITE, win=(130, 146, 170), top='flat'),
    ]


def shore_bay(pen, L, t):
    """The low dark strip at the foot of the city: sea wall, lumpy trees, palms standing out of them."""
    line = mix(INK, HAZE['bay'], .12)
    for rank, (d, c, tall) in enumerate(((884, (70, 104, 78), 7.5), (872, (52, 84, 66), 5.))):
        x0, x1 = -225. * d / 884, 225. * d / 884
        xs = np.linspace(x0, x1, 260)
        z = tall * (.8 + .3 * np.sin(xs / 9. + rank) + .2 * np.sin(xs / 3.7 + 2 * rank)) + 1.3 * np.abs(np.sin(xs / 1.9 + rank))
        q = np.concatenate([L.P(xs, d, z), L.P([x1, x0], d, 0.)])
        if rank == 0:
            for i in range(26):
                x = x0 + (x1 - x0) * (i + .7 * rnd('bp', i)) / 26
                palm(pen, L, x, d + 1, 12 + 6 * rnd('bh', i), mix(c, (96, 128, 84), .4), line, ('bp', i), sway=math.sin(t * 1.3 + i))
        pen.poly(q, c, line, DT)
    pen.poly(np.concatenate([L.P([-230., 230.], 868, 1.7), L.P([230., -230.], 868, 0.)]), (196, 186, 178), line, DT)      # the sea wall


# ------------------------------------------------------------------------------------------------ the bay's water
WATER = ((92, 134, 184), (70, 116, 174), (54, 100, 160), (42, 86, 146), (34, 74, 132))


def water_bay(pen, L, t):
    """The bay, bottom third: flat bands, the towers' broken reflections, and flakes of light that come and go."""
    y0 = L.hz + 6.
    x = np.linspace(-20, 1100, 90)
    P = L.page
    pen.poly(P([(-20, L.hz), (1100, L.hz), (1100, 1960), (-20, 1960)]), WATER[0], None)
    for i, y in enumerate((1262., 1330., 1452., 1640.)):
        k = (y - y0) / 680.
        yy = y + (3 + 22 * k) * np.sin(x / (60 + 240 * k) + i + t * .5) * .5 + (2 + 13 * k) * np.sin(x / (23 + 90 * k) + 2 * i - t * .8) * .5
        pen.poly(P(np.concatenate([np.stack([x, yy], -1), [(1100, 1960), (-20, 1960)]])), WATER[i + 1], None)
    # reflections: each tower's own colours, in rows that break up and spread as they come towards us
    for T_ in city('bay'):
        if T_['name'].startswith('low'):
            continue
        q = foot(T_)
        xs = [L.p(a, b, 0)[0] for a, b in q]
        cx, w = (min(xs) + max(xs)) / 2, max(xs) - min(xs)
        long = (T_['h'] * L.ppm(T_['d'])) * .74
        c = mix(T_['col'], T_['win'], .35) if T_['style'] != 'glass' else mix(T_['win'], T_['col'], .4)
        y, j = y0 + 3., 0
        while y < y0 + long:
            k = (y - y0) / 680.
            step = 6. + 46. * k
            tall = step * (.52 - .20 * (y - y0) / long)
            s = T_['seed'] % 97 + j * 1.9
            side = (5 + 34 * k) * math.sin(t * (2.1 + .5 * math.sin(s)) + s)
            half = w / 2 * (.96 - .42 * (y - y0) / long) * (.80 + .20 * math.sin(t * 2.6 + s * 2.3))
            col = mix(c, WATER[min(4, 1 + int(k * 6))], min(.88, .34 + .62 * (y - y0) / long))
            if rnd(T_['name'], j) > .16 * k * 4:
                pen.poly(P(flake(cx + side, y, half, tall, s)), col, None)
            y += step
            j += 1
    # dark folds, then light: many small far off, fewer and longer near
    for kind_, n, cols in (('dark', 150, (dk(WATER[4], .84), dk(WATER[3], .86))), ('light', 420, ((226, 236, 246), (188, 212, 238), (246, 214, 214)))):
        for i in range(n):
            life = .55 + 1.1 * rnd(kind_, i, 'l')
            c_ = t / life + rnd(kind_, i, 'p')
            turn, u = int(c_ // 1), c_ % 1.
            grow = math.sin(math.pi * u) ** .7
            v = rnd(kind_, i, turn, 'y') ** 1.45
            y = y0 + 5 + 690 * v
            k = (y - y0) / 680.
            x_ = -40 + 1160 * rnd(kind_, i, turn, 'x') + 14 * k * t % 7
            if kind_ == 'light':                                                    # the sun's road: thicker under the bright side of the sky, never even
                near = math.exp(-((x_ - 700) / (170 + 330 * k)) ** 2)
                if rnd(kind_, i, turn, 'q') > .30 + .70 * near:
                    continue
            half = (4 + 78 * k ** .85) * (.45 + .75 * rnd(kind_, i, turn, 'w')) * (.35 + .65 * grow)
            tall = (1.6 + 9.5 * k) * grow * (1. if kind_ == 'light' else 1.35)
            if tall < .7:
                continue
            pen.poly(P(flake(x_, y, half, tall, i)), cols[int(rnd(kind_, i, turn, 'c') * len(cols) * .999)], None)


def flake(x, y, half, tall, s):
    """A flat sliver of light on water: pointed ends, a lumpy middle."""
    u = np.array([-1., -.55, -.1, .4, 1., .5, .05, -.5])
    v = np.array([0., -.7 - .3 * math.sin(s), -1., -.6 + .3 * math.sin(s * 2), .1, .8, .5 + .4 * math.sin(s * 3), .9]) * .5
    return np.stack([x + half * u, y + tall * v], -1)


# ================================================================================================ Miami from the air: the plan
COAST = ((590, 120), (505, 210), (440, 300), (392, 390), (356, 470), (338, 560), (336, 660), (352, 780), (366, 900), (326, 1040), (250, 1200), (244, 1420), (150, 1700), (-40, 2050), (-460, 2500), (-1600, 2900))      # where the land stops, near to far (x, d)
ROADS = ((138., 156.), (240., 257.), (337., 353.), (440., 456.), (556., 573.), (700., 718.), (900., 918.), (1160., 1180.))      # roads that run along the page: from, to (m away)
CROSS = tuple(-860. + 97. * i + 11. * math.sin(i * 2.4) for i in range(17))         # roads that run away from us: their middles; 15 m wide
ROWS = ((158., 238.), (259., 335.), (355., 438.), (458., 554.), (575., 698.), (720., 898.), (920., 1158.), (1182., 1500.))


def coast(d):
    """How far right the land goes at d metres away."""
    ds, xs = [q[1] for q in COAST], [q[0] for q in COAST]
    return float(np.interp(d, ds, xs))


STYLES = (('balcony', WHITE, (116, 150, 180)), ('balcony', CREAM, (128, 132, 150)), ('grid', PINK, (142, 122, 142)), ('glass', (190, 214, 226), (116, 170, 200)), ('bands', WHITE, (104, 150, 184)),
          ('grid', WHITE, (124, 150, 180)), ('rib', CREAM, (124, 128, 150)), ('glass', (140, 166, 192), (78, 122, 166)), ('balcony', (244, 212, 172), (134, 118, 128)), ('bands', (228, 206, 188), (100, 122, 152)),
          ('balcony', (214, 232, 232), (100, 160, 176)), ('rib', WHITE, (92, 128, 168)), ('grid', (232, 184, 150), (120, 104, 120)), ('slab', WHITE, (112, 136, 168)))
HEROES = (      # the ones known from the first shot, and what they stand on: (row, x from, x to) kept clear for them
    ('panorama', 150, 628, 42, 252, 34, dict(style='glass', col=(214, 230, 240), win=(142, 188, 216), top='crown')),
    ('brown tower', 84, 612, 27, 214, 28, dict(style='balcony', col=BROWN, win=(52, 44, 50), top='plant', mark='patch')),
    ('zigzag slab', 40, 500, 58, 118, 22, dict(style='slab', col=(240, 238, 236), win=(110, 128, 156), top='plant', mark='zigzag')),
    ('navy tower', 216, 655, 32, 226, 30, dict(style='glass', col=(120, 150, 186), win=NAVY, top='plant')),
    ('white round', 292, 500, 34, 150, 30, dict(style='balcony', col=WHITE, win=(108, 138, 172), top='round')),
    ('stepped cream', 238, 405, 34, 96, 32, dict(style='grid', col=(244, 220, 172), win=(150, 128, 116), top='step', mark='middle')),
)


LAST = [None]


def _block(out, clear, r, c, a, b, lines_, tall):
    """One block's towers, in one or two lines, kept clear of the named ones, of the parks and of the water."""
    for ln, (d0, d1) in enumerate(lines_):
        n = 1 + int(rnd('n', r, c, ln) * (1.9 if r == 0 else 2.7)) if r < 2 else 2 + int(rnd('n', r, c, ln) * 1.5)
        x = a
        for j in range(n):
            w = (b - a) / n
            key = (r, c, ln, j)
            ww = min(w - 5, (25 + 18 * rnd(key, 'w')) if r > 1 else w * (.62 + .3 * rnd(key, 'w')))
            dd = min(d1 - d0 - 8, (20 + 16 * rnd(key, 'd')) if r > 1 else (d1 - d0) * (.34 + .34 * rnd(key, 'd')))
            xx, dm = x + w / 2 + (w - ww) * .5 * (rnd(key, 'ox') - .5), d0 + 5 + dd / 2 + (d1 - d0 - dd - 10) * rnd(key, 'od') * (.9 if r else .55)
            x += w
            if xx + ww / 2 > coast(dm - dd / 2) - 16 or xx + ww / 2 > coast(dm + dd / 2) - 16:
                continue
            if any(xx - ww / 2 < q[1] and xx + ww / 2 > q[0] and dm - dd / 2 < q[3] and dm + dd / 2 > q[2] for q in clear):
                continue
            if plot(r, c) and r < 4:
                continue
            lo, hi = tall
            h = lo + (hi - lo) * rnd(key, 'h') ** 1.25
            pick = int(rnd(key, 's') * len(STYLES))
            if pick == LAST[0]:
                pick = (pick + 5) % len(STYLES)
            LAST[0] = pick
            st, col, win = STYLES[pick]
            top = ('plant', 'step', 'mast', 'flat', 'plant', 'round')[int(rnd(key, 't') * 5.99)] if h > 34 else 'plain'
            tp = ('pool', 'garden', 'ac', 'tennis', 'heli', 'pool', 'ac')
            k1 = int(rnd(key, 'r') * 6.99)
            rf = ()
            if h <= 34:
                rf = ((tp[k1], -.22, .0), (tp[(k1 + 2) % 7], .24, .05)) if ww > 26 else ((tp[k1], 0., 0.),)
            elif h < 120 and top == 'flat':
                rf = (('heli', -.1, 0.),)
                top = 'plain'
            out.append(T(f'r{r}c{c}{"abcdefgh"[ln * 4 + j]}', xx, dm, ww, h, dd, style=st, col=col, win=win, top=top, roof=rf, turn=(rnd(key, 'a') - .5) * (0 if r < 2 else 10),
                         roofcol=((214, 206, 202), (198, 196, 204), (226, 210, 196), (188, 178, 176))[int(rnd(key, 'rc') * 3.99)]))


# the curved white block on the green point (sam-2): a hollow bow towards us
ARC = tuple((292 + 27 * math.sin(a) * 1.0, 632 + 20 * math.cos(a) * 1.0 - 14) for a in np.linspace(-1.25, 1.25, 7)) + tuple((292 + 24 * math.sin(a), 645 + 20 * math.cos(a) - 8) for a in np.linspace(1.35, -1.35, 7))


def _air():
    out = []
    for name, x, d, w, h, deep, k in HEROES:
        out.append(T(name, x, d, w, h, deep, **k))
    clear = [(8, 74, 355, 486)] + [(x - w / 2 - 9, x + w / 2 + 9, d - deep / 2 - 6, d + deep / 2 + 6) for _, x, d, w, _, deep, _ in HEROES]
    tall = ((6, 17), (12, 46), (38, 104), (62, 172), (84, 212), (74, 196), (60, 176), (46, 140))
    LAST[0] = None
    for r, (d0, d1) in enumerate(ROWS):
        for c in range(len(CROSS) - 1):
            a, b = CROSS[c] + 9.5, CROSS[c + 1] - 9.5
            far = (abs((a + b) / 2 - 110) - 115) / ((d0 + d1) / 2) > .62
            if far:
                continue
            lines_ = ((d0, d1),) if r < 2 or plot(r, c) else ((d0, (d0 + d1) / 2 - 1), ((d0 + d1) / 2 + 1, d1))
            _block(out, clear, r, c, a, b, lines_, tall[r])
    # the curved white block on its green point, and the towers along the water
    out += [dict(T('point white', 292, 618, 46, 74, 30, style='balcony', col=WHITE, win=(112, 150, 178), top='plain'), foot=ARC),
            T('point cream', 318, 770, 32, 134, 28, style='balcony', col=CREAM, win=(126, 128, 146), top='step', turn=12),
            T('point pink', 326, 905, 28, 112, 26, style='grid', col=PINK, win=(140, 122, 140), top='plant', turn=-14)]
    # the far shore across the bay (the beach): a low pale row
    for i in range(46):
        x = -1500 + 105 * i + 70 * rnd('fs', i)
        out.append(T(f'beach {i}', x, 3900 + 260 * rnd('fd', i), 46 + 60 * rnd('fw', i), 26 + 86 * rnd('fh', i) ** 1.6, 40, style='none', col=(WHITE, PINK, CREAM)[i % 3], win=SLATE, top='plain'))
    for i in range(9):                                                              # an island on the way, with its own few towers
        out.append(T(f'island {i}', 760 + 62 * i, 2290 + 60 * rnd('id', i), 30 + 22 * rnd('iw', i), 24 + 92 * rnd('ih', i), 30, style='bands', col=(WHITE, CREAM, PINK)[i % 3], win=SLATE, top='plant'))
    return out


@functools.lru_cache(None)
def plot(r, c):
    """What a block is when no tower stands on it: '', a park, a car park, tennis courts, a pool garden."""
    if r > 3:
        return ''
    if r == 0:
        return {8: 'park', 11: 'courts', 5: 'cars', 12: 'park', 14: 'park'}.get(c, '')
    q = rnd('plot', r, c)
    return 'park' if q < .10 else 'cars' if q < .19 else 'courts' if q < .26 else ''


LANDCOL, ROAD, WALK = (214, 200, 188), (122, 120, 136), (234, 222, 208)


def ground(pen, L, t, state=None):
    """The land, its roads, parks and car parks, then the bay over whatever lies past the shore."""
    lo = 118.
    hz = HAZE['air']
    fog = lambda c, d: mix(c, hz, min(.72, max(0., (d - 330) / 2100) ** .8))        # noqa: E731
    pen.poly(L.P([L.x - 60, L.x + 60, L.x + 9000, L.x - 9000], [lo, lo, 9000, 9000], 0.), fog(LANDCOL, 500), None)
    edges_ = [lo] + [v for r in ROADS for v in r] + [1500., 2900.]
    for i in range(len(edges_) - 1):
        d0, d1 = edges_[i], edges_[i + 1]
        w = d1 * .52 + 20
        road = i % 2 == 1 and i < 16
        c = fog(ROAD if road else LANDCOL, (d0 + d1) / 2)
        pen.poly(L.P([L.x - w, L.x + w, L.x + w, L.x - w], [d0, d0, d1, d1], 0.), c, None)
        if road and d0 < 720:
            pen.many([L.P([L.x - w, L.x + w, L.x + w, L.x - w], [a, a, b, b], 0.) for a, b in ((d0 - 3.2, d0), (d1, d1 + 3.2))], fog(WALK, d0))
    for c, x in enumerate(CROSS):                                                   # the roads away from us: near to far in pieces, each hazier
        for i in range(0, len(edges_) - 3):
            d0, d1 = edges_[i], edges_[i + 1]
            if not L.seen(x, d1, 12):
                continue
            pen.poly(L.P([x - 7.5, x + 7.5, x + 7.5, x - 7.5], [d0, d0, d1, d1], 0.), fog(ROAD, (d0 + d1) / 2), None)
            if d0 < 560 and i % 2 == 0:
                pen.many([L.P([a, b, b, a], [d0, d0, d1, d1], 0.) for a, b in ((x - 10.2, x - 7.5), (x + 7.5, x + 10.2))], fog(WALK, d0))
                m = np.arange(d0 + 3, d1 - 5, 9.)
                pen.many([L.P([x - .28, x + .28, x + .28, x - .28], [v, v, v + 4, v + 4], 0.) for v in m], fog((240, 232, 214), d0))
                if d0 < 460:                                                        # the crossing: white stripes
                    pen.many([L.P([x - 7 + 2 * j, x - 6 + 2 * j, x - 6 + 2 * j, x - 7 + 2 * j], [d1 - 3.4, d1 - 3.4, d1 - .6, d1 - .6], 0.) for j in range(8)], fog((240, 234, 224), d0))
    for d0, d1 in ROADS[:5]:
        m = np.arange(math.floor((L.x - d1 * .5) / 9) * 9, L.x + d1 * .5, 9.)
        m = np.array([v for v in m if min(abs(v + 2 - c) for c in CROSS) > 10])
        y = (d0 + d1) / 2
        pen.many([L.P([v, v + 4, v + 4, v], [y - .3, y - .3, y + .3, y + .3], 0.) for v in m], fog((240, 232, 214), y))
    line = lambda d: mix(INK, hz, min(.6, max(0., (d - 330) / 2100) ** .8))         # noqa: E731
    for r, (d0, d1) in enumerate(ROWS[:6]):                                         # what each block's ground is: lawns, courts, car parks
        for c in range(len(CROSS) - 1):
            a, b = CROSS[c] + 11, CROSS[c + 1] - 11
            if not L.seen((a + b) / 2, (d0 + d1) / 2, 60):
                continue
            what = plot(r, c)
            sq = lambda u0, u1, v0, v1: L.P([a + (b - a) * u for u in (u0, u1, u1, u0)], [d0 + 3 + (d1 - d0 - 6) * v for v in (v0, v0, v1, v1)], 0.)      # noqa: E731
            green = fog(((150, 176, 112), (140, 168, 116), (164, 180, 124))[(r + c) % 3], d0)
            if what == 'park':
                pen.poly(rough(sq(0, 1, 0, 1), ('lawn', r, c), 1, 1.4 * L.k), green, line(d0), DT)
                th = np.linspace(0, 2 * math.pi, 31)[:-1]
                pen.poly(L.P((a + b) / 2 + (b - a) * .24 * np.cos(th), (d0 + d1) / 2 + (d1 - d0) * .24 * np.sin(th) * (1 + .15 * np.sin(3 * th)), 0.), fog((96, 176, 196), d0), line(d0), DT)
                pen.many([sq(.47, .53, 0, .24), sq(.47, .53, .76, 1)], fog(WALK, d0))
            elif what == 'cars':
                pen.poly(sq(0, 1, 0, 1), fog((146, 144, 156), d0), line(d0), DT)
                if r < 3:
                    pen.lines([L.P([a + 3 + j * 2.9] * 2, [v, v + 5], 0.) for v in np.arange(d0 + 6, d1 - 10, 13.) for j in range(int((b - a - 6) / 2.9))], fog((226, 222, 220), d0), DT)
            elif what == 'courts':
                pen.poly(sq(0, 1, 0, 1), fog((106, 158, 122), d0), line(d0), DT)
                for i in range(3):
                    for j in range(2):
                        u, v = .06 + .32 * i, .08 + .46 * j
                        pen.poly(sq(u, u + .24, v, v + .38), fog((74, 118, 180), d0), fog((240, 240, 236), d0), LW)
                        pen.lines([[sq(u, u + .24, v + .19, v + .19)[0], sq(u, u + .24, v + .19, v + .19)[1]]], fog((240, 240, 236), d0), DT)
            else:
                g = rnd('g', r, c)
                pen.poly(rough(sq(.0, 1, 0, .12 + .08 * g), ('gl', r, c), 1, L.k), green, None)
                pen.poly(rough(sq(.0, .10, 0, 1.), ('gs', r, c), 1, L.k), green, None)
    shadows(pen, L)
    bay_air(pen, L, t, line)


def shadows(pen, L):
    """Each tower's shadow on the ground, away from the sun: one flat hard-edged darker shape for all of them together."""
    m = np.zeros(pen.a.shape[:2], np.uint8)
    for q in city('air'):
        if q['d'] > 950 or not L.seen(q['x'], q['d'], 70):
            continue
        n = min(38., q['h'] * .55)
        f = np.array(foot(q))
        both = np.concatenate([f, f + np.array([-SUN[0], -SUN[1]]) * n])
        hull = cv2.convexHull(both.astype(np.float32))[:, 0]
        cv2.fillPoly(m, [np.round(L.P(hull[:, 0], hull[:, 1], 0.) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    y0 = int((L.hz - 960) * L.zoom[0] * L.k + 960 * L.k)
    y0 = max(0, min(m.shape[0], y0))
    u = (m[y0:, :, None].astype(np.float32) / 255.) * (1 - np.array([.70, .68, .80], np.float32))
    pen.a[y0:, :, :3] = np.clip(pen.a[y0:, :, :3] * (1 - u) + .5, 0, 255).astype(np.uint8)


def bay_air(pen, L, t, line):
    """The bay past the shore: flat water, its light, the bridge, boats, the far beach's strip of land."""
    c0 = (92, 156, 178)
    far = [(x, d) for x, d in COAST]
    q = [(x, d) for x, d in far] + [(-9000, 3300), (-9000, 8000), (9000, 8000), (9000, 120)]
    d_ = np.array([v for _, v in q], float)
    pen.poly(L.P([v for v, _ in q], d_, 0.), c0, None)
    bands = ((1100, 1500, (112, 168, 188)), (1500, 2400, (134, 180, 200)), (2400, 4200, (164, 194, 212)), (4200, 9000, (192, 204, 220)))
    xs = np.linspace(L.x - 1500, L.x + 1500, 60)
    for i, (d0, d1, c) in enumerate(bands):
        w = np.linspace(-.62, .62, 60)
        near = d0 * (1 + .05 * np.sin(w * 21 + L.x / d0 * 30 + i))
        x0 = L.x + w * d0
        ok = [(x, d) for x, d in zip(x0, near)]
        pts = [(max(x, coast(d) + 2) if d < 2900 else x, d) for x, d in ok]
        pen.poly(np.concatenate([L.P([p[0] for p in pts], [p[1] for p in pts], 0.), L.P([L.x + .62 * d1, max(L.x - .62 * d1, coast(d1) if d1 < 2900 else -1e5)], d1, 0.)]), c, None)
    for i in range(330):                                                            # light on the water, held to its place: it comes and goes
        life = .7 + 1.2 * rnd('al', i)
        u = t / life + rnd('ap', i)
        n, u = int(u // 1), u % 1.
        d = 170 + 2300 * rnd('ad', i, n) ** 1.7
        x = coast(d) + 10 + 900 * rnd('ax', i, n)
        if not L.seen(x, d, 10):
            continue
        g = math.sin(math.pi * u) ** .7
        px, py = L.p(x, d)
        s = L.ppm(d)
        pen.poly(L.page(flake(px, py, (1.6 + 2.1 * s) * (.5 + .5 * g), (.9 + .5 * s) * g, i)), ((236, 238, 240), (250, 220, 214), (170, 210, 222))[i % 3], None)
    sx = [x for x, _ in COAST]
    sd = [d for _, d in COAST]
    q = [(x, d) for x, d in COAST if d < 2100]                                      # the sea wall and its path
    for off, c, w in ((-9., (160, 178, 120), 9.), (-3., WALK, 4.)):
        pen.poly(np.concatenate([L.P([x + off - w / 2 for x, _ in q], [d for _, d in q], 0.), L.P([x + off + w / 2 for x, _ in q], [d for _, d in q], 0.)[::-1]]), c, None)
    pen.lines([L.P([x for x, _ in q], [d for _, d in q], 0.)], line(700), LW)
    # the far beach and the island: flat strips of land
    for x0, x1, d0, d1, c in ((-4000, 5200, 3700, 4500, (196, 190, 178)), (690, 1420, 2180, 2440, (150, 172, 134))):
        th = np.linspace(0, 1, 40)
        top = d1 + 60 * np.sin(th * 40)
        pen.poly(np.concatenate([L.P(x0 + (x1 - x0) * th, d0 + 70 * np.abs(np.sin(th * 25)) + 200 * (2 * th - 1) ** 6, 0.), L.P(x0 + (x1 - x0) * th, top, 0.)[::-1]]), mix(c, HAZE['air'], .5), line(2400), DT)
    # the low bridge
    a, b = (238, 1330), (770, 2230)
    n = 26
    X = np.linspace(a[0], b[0], n)
    D = np.linspace(a[1], b[1], n)
    pen.lines([L.P([x, x], [d, d], [0., 7.]) for x, d in zip(X, D)], line(1500), DT)
    pen.poly(np.concatenate([L.P(X, D, 9.5), L.P(X, D, 6.5)[::-1]]), mix((236, 226, 216), HAZE['air'], .3), line(1500), DT)
    pen.poly(np.concatenate([L.P(X, D, 9.5), L.P(X, D + 24, 9.5)[::-1]]), mix((206, 198, 200), HAZE['air'], .3), line(1500), DT)


def small_things(view):
    """Palms, trees, parked and moving cars, boats: (d, kind, ...)."""
    return _small()


@functools.lru_cache(None)
def _small():
    got = []
    for j, (d0, d1) in enumerate(ROADS[:6]):                                        # along the roads
        for i in range(-34, 62):
            x = i * 15. + 6 * rnd('st', j, i)
            if min(abs(x - c) for c in CROSS) < 12 or x > coast(d0) - 14 or abs(x - 110) > 120 + d0 * .6:
                continue
            for side, d in ((0, d0 - 1.6), (1, d1 + 1.6)):
                if rnd('sp', j, i, side) < .62:
                    got.append((d, 'palm' if rnd('sk', j, i, side) < .7 else 'tree', x, (j, i, side)))
        for i in range(-20, 34):
            x = i * 26. + 15 * rnd('cx', j, i)
            if abs(x - 110) > 150 + d0 * .6:
                continue
            lane = i % 2
            if rnd('cm', j, i) < .62:
                got.append((d0 + 5 + 7.2 * lane, 'go', x, (j, i, 'c'), (1 if lane == 0 else -1) * (6 + 5 * rnd('v', j, lane))))
            if rnd('ck', j, i) < .42 and min(abs(x - c) for c in CROSS) > 14 and x < coast(d0) - 14:
                got.append((d0 + 1.3 if lane else d1 - 1.3, 'car', x, (j, i, 'p'), 'x'))
    for c, x in enumerate(CROSS):
        for i in range(40):
            d = 160 + i * 12. + 5 * rnd('cd', c, i)
            if any(a - 3 < d < b + 3 for a, b in ROADS) or x > coast(d) - 20 or abs(x - 110) > 130 + d * .6:
                continue
            if rnd('cc', c, i) < .5:
                got.append((d, 'car', x + (3.4 if rnd('cs', c, i) < .5 else -3.4), (c, i, 'x'), 'd'))
            if rnd('ct', c, i) < .5:
                got.append((d + 4, 'palm', x + (9 if i % 2 else -9), (c, i, 't')))
    for r, (d0, d1) in enumerate(ROWS[:5]):
        for c in range(len(CROSS) - 1):
            a, b = CROSS[c] + 11, CROSS[c + 1] - 11
            what = plot(r, c)
            if abs((a + b) / 2 - 110) > 170 + d0 * .6 or b > coast(d0):
                continue
            if what == 'park':
                got += [(d0 + 6 + (d1 - d0 - 12) * rnd('pd', r, c, i), 'palm' if i % 3 else 'tree', x, (r, c, i)) for i in range(26) for x in [a + 3 + (b - a - 6) * rnd('px', r, c, i)]
                        if math.hypot((x - (a + b) / 2) / ((b - a) * .3), (d0 + 6 + (d1 - d0 - 12) * rnd('pd', r, c, i) - (d0 + d1) / 2) / ((d1 - d0) * .3)) > 1]
            elif what == 'courts':
                continue
            elif what == 'cars':
                got += [(v + 2.5, 'car', a + 4.4 + 2.9 * j, (r, c, j, int(v)), 'd') for v in np.arange(d0 + 6, d1 - 10, 13.) for j in range(int((b - a - 9) / 2.9)) if rnd('pk', r, c, j, int(v)) < .7]
            else:
                got += [(d0 + 6 + 3 * rnd('gd', r, c, i), 'tree' if i % 3 == 0 else 'palm', a + (b - a) * (i + .5) / 7, (r, c, i, 'g')) for i in range(7) if rnd('gk', r, c, i) < .6]
    for i in range(150):                                                            # palms along the water
        d = 190 * (1 + i / 26.) ** 1.25
        if d < 1900:
            got.append((d, 'palm' if i % 4 else 'tree', coast(d) - 8 - 6 * rnd('wp', i), ('w', i)))
    for i in range(70):                                                             # the green point
        d = 575 + 380 * rnd('gp', i)
        got.append((d, 'palm' if i % 3 else 'tree', coast(d) - 10 - 40 * rnd('gx', i), ('gp', i)))
    for i in range(26):
        d = 330 + 1500 * rnd('yd', i) ** 1.3
        got.append((d, 'boat', coast(d) + 14 + (24 if i % 2 else 260) * rnd('yx', i), ('y', i), 0 if i % 2 else (1 if i % 4 else -1)))
    return tuple(sorted(got, key=lambda q: -q[0]))


def small(pen, L, q, t):
    d, what, x, key = q[:4]
    if what == 'go':
        stop = 1.6 + 2.4 * rnd(key, 'stop') if RAID.get('air') else 1e9                # under attack the cars pull up, one after another
        u = t - START['air']
        x = x + q[4] * (u if u < stop else stop + .5 * (1 - math.exp(-2 * (u - stop))))
        if x > coast(d) - 12:
            return
    if what == 'boat' and q[4]:
        x += q[4] * 7. * (t - START['air'])
        if x < coast(d) + 12:
            return
    if not L.seen(x, d, 9):
        return
    light = haze(dict(d=d), 'air')
    line = mix(INK, light[0], light[1] * .8)
    black = what in ('palm', 'tree') and RAID.get('air') and RAID['air'].burnt(x, d, t - START['air'])
    if black:
        light = (62, 54, 56), .86
    if what == 'palm':
        palm(pen, L, x, d, 8 + 5 * rnd(key, 'h'), mix(((92, 138, 88), (108, 148, 84), (78, 126, 92))[int(rnd(key, 'c') * 2.99)], *light), line, key, sway=math.sin(t * 1.2 + x))
    elif what == 'tree':
        bush(pen, *L.P(x, d, 0.), (3 + 2.4 * rnd(key, 'h')) * L.ppm(d) * L.k * L.zoom[0], mix((92, 134, 86), *light), line, key)
    elif what == 'boat':
        yacht(pen, L, x, d, 16 + 18 * rnd(key, 'l'), light, key, q[4])
    else:
        car(pen, L, x, d, 'x' if what == 'go' else q[4], key, light)


# ================================================================================================ the whole picture
def _array(img):
    return np.array(img.convert('RGB')) if not isinstance(img, np.ndarray) else img


def draw_sky(a, L, t):
    sky(Pen(a, L.k), L, t)


WATER_ALONE = []              # the bay as painted, before anything flies over it (own_line)


def draw_city(a, L, t, far=1e9, near=0.):
    """Everything that stands between `near` and `far` metres away, far to near."""
    pen, raid = Pen(a, L.k), RAID.get(L.view)
    todo = [(T_['d'], 'tower', T_) for T_ in city(L.view) if near <= T_['d'] < far and L.seen(T_['x'], T_['d'], T_['w']) and not (raid and raid.gone(T_['name'], t - START[L.view]))]
    if THINGS.get(L.view):
        v = view_of(L)
        todo += [(d, 'fx', fn) for th in THINGS[L.view] for d, fn in th.items(v, t - START[L.view]) if near <= d < far]
    if raid:
        todo += [(d, 'fx', fn) for d, fn in raid.items(L, t - START[L.view]) if near <= d < far]
    if L.view == 'air':
        todo += [(q[0], 'small', q) for q in small_things('air') if near <= q[0] < far]
    if L.view == 'bay' and near < 880 < far:                                         # the water lies this side of the shore: whatever flies nearer than that is in front of both (painted last, it cut the near drones off at the tree line)
        todo.append((880, 'bay', None))
    for _, what, q in sorted(todo, key=lambda v: -v[0]):
        if what == 'bay':
            shore_bay(pen, L, t)
            draw_ground(a, L, t)
            WATER_ALONE[:] = [a.copy()]
            continue
        tower(pen, L, q) if what == 'tower' else q(a) if what == 'fx' else small(pen, L, q, t)


def draw_ground(a, L, t):
    pen = Pen(a, L.k)
    ground(pen, L, t) if L.view == 'air' else water_bay(pen, L, t)


def own_line(img, view, L=None):
    """A tower's edges are cut by hand once, in rough(), and are otherwise ruled straight. The set's own wobble on top of that bent every wall and row of windows (Sam, 28 Dec: "a little wobbly in their lines"), and in the air
    view, which slides, it would ripple as well: so it is kept off the whole air view, and off the bay view down to the shore (the water keeps it)."""
    w, h = img.size
    m = np.ones((h, w), bool)
    if view == 'bay':
        low = int(round(L.P(0, 900., 0.)[1])) - 2
        m[low:] = (np.asarray(img.convert('RGB'))[low:] != WATER_ALONE[0][low:, :, :3]).any(2)      # what flies over the water keeps its own line too
    rustic.mine(img, (0, 0, w, h), m)


def paint(img, view, t, between=(), zoom=(1., 540., 960.)):
    """The whole picture on a PIL page. between: [(metres away, draw(img))]."""
    from PIL import Image
    a = _array(img)
    L = lens(view, t, zoom, a.shape[1] / 1080.)
    draw_sky(a, L, t)
    if view == 'air':
        draw_ground(a, L, t)
    cuts = sorted(between, key=lambda q: -q[0])
    last = 1e9
    for d, fn in cuts:
        draw_city(a, L, t, last, d)
        im = Image.fromarray(a)
        fn(im)
        a, last = np.array(im), d
    draw_city(a, L, t, last, 0.)
    img.paste(Image.fromarray(a))
    own_line(img, view, L)
    return img


# ================================================================================================ the word for places.py
from places_parts import kind    # noqa: E402


@kind('miami', params={'raid': 's'}, defaults={'raid': 'no'}, band=True)
def miami(p, img, cam, a, t):
    """The whole of Miami in one line: which camera, the place's view says (bay or air). `raid yes`: the city is destroyed during the shot, on the times RAID was given, or the usual ones."""
    pc = a['piece']
    view = 'air' if pc.L.p(0, 100., 0)[1] > 1300 else 'bay'
    if a['raid'] == 'yes' and view not in RAID:
        import miami_hit
        RAID[view] = miami_hit.attack(view)
    cam = getattr(cam, 'cam', cam)                                                  # the film's own camera, not the piece's
    paint(img, view, t, zoom=(cam.z, cam.cx, cam.cy))


if __name__ == '__main__':
    print(__doc__)
