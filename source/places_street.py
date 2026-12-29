#!/usr/bin/env python3
"""MAP  The places kit's ordinary street (places and props job, 24 Dec; Sam's note over eight films: the blank street, "ends in blank void", nothing outside).
Every piece stands on one plan in metres at its real size and is drawn true from any camera, like the rooms of places_furniture.py (its Fr does the shapes).

A STREET IN ONE LINE (under `## plan`):   ready: street  (a terrace each side)    ready: high street  (shops)      `without:` and the film's `colours:` as for a room
OR PIECE BY PIECE:
  street: x -5.2 to 5.2, z 0 to 30, depth -40 to 66, road -3 3     the ground and all round it: the road and its markings, pavements and kerbs, the sky and its clouds, and roofs and
      trees all the way round the horizon, so no camera finds an empty edge. It runs away from us; people stand at height 0 on pavement and road alike.
      sky, tarmac, pavement: colours; weather sun | cloud | dusk; ground suburb: lawns, a verge and a path (source/places_suburb.py has its houses)
  terrace: at 9.2 0, depth 12, faces left, wide 60, deep 8      a row of brick houses (style bay: bay windows, gables, a small front yard and wall | plain: flat fronts on the pavement)
  shop row: at -9 0, depth 12, faces right, wide 48, words BAKER / CHEMIST / NEWS      a parade with flats over it; the names are used in turn
  parked car, street lamp, street tree: at X 0, depth D      `faces` is the way its front points
A row whose front the lens has gone behind is taken away, as a room's wall is: stand the camera inside the houses to look across the road.

Map: the street itself 40 | house fronts 130 | shops 270 | car 350 | lamp, tree 440
"""
import math
import random

import numpy as np

from body import INK
from places_furniture import DT, LW, Fr, _words, lt, piece
from places_parts import kind
from setparts import dk, mix

GLASS = (196, 214, 222)
LAWN = (142, 172, 104)
STONE = (232, 224, 206)
SLATE = (98, 96, 106)
FAR = 38                         # dots to a metre: under this a house keeps its shapes and loses its small lines


# ================================================================================================ the street itself
WEATHER = {'sun': ((168, 206, 230), (248, 249, 247)), 'cloud': ((206, 214, 220), (228, 232, 235)), 'dusk': ((236, 186, 150), (248, 216, 190))}


@kind('street', params={'road': 'nums', 'sky': 'c', 'cloud': 'c', 'tarmac': 'c', 'pavement': 'c', 'weather': 's', 'markings': 's', 'ground': 's'},
      defaults={'road': (-3., 3.), 'tarmac': (112, 115, 122), 'pavement': (186, 181, 171), 'weather': 'sun', 'markings': 'dashes'}, plan=True, band=True)
def street(p, img, cam, a, t):
    """The ground, the sky and the horizon all round (x: pavement to pavement, depth: how far the road runs)."""
    pc = a['piece']
    sky, puff = WEATHER[a['weather']]
    sky, puff = a.get('sky') or sky, a.get('cloud') or puff
    x0, x1, d0, d1 = pc.x0, pc.x1, pc.d0, pc.d1
    ox, od, oz = pc.cam_at
    f, r_ = pc._f, pc._r
    mx, md = .5 * (x0 + x1), .5 * (max(d0, -20.) + min(d1, 60.))
    rnd = random.Random(int(a.get('seed', 0)) * 13 + 4)

    def lay(pts, fill, line=INK, lw=DT):
        q = pc.poly3(pts)
        if q:
            p.poly(q, fill, line, lw)
    ahead = lambda s, g, z: (ox + f[0] * g + r_[0] * s, z, od + f[1] * g + r_[1] * s)         # noqa: E731
    lay([ahead(-900, 700, -60), ahead(900, 700, -60), ahead(900, 700, 900), ahead(-900, 700, 900)], sky, None)

    def round_(b, D):                                                                         # a point of the plan at bearing b, D metres off the street's middle
        return mx + D * math.sin(b), md + D * math.cos(b)

    def facing(b, D, pts, fill, line=INK, lw=DT):
        """A flat shape out there, square to the street's middle: pts (metres along, height)."""
        x, d = round_(b, D)
        c, s = math.cos(b), math.sin(b)
        lay([(x + u * c, z, d - u * s) for u, z in pts], fill, line, lw)
    green = a.get('ground') == 'suburb'                                                       # an American suburb: lawn, a grass verge and a path instead of paving up to the walls; mostly trees round the horizon (Keyboard Karen, 29 Dec)
    n = 15
    for i in range(n):                                                                        # clouds: flat, scalloped, each its own
        b, D = 2 * math.pi * (i + rnd.uniform(-.25, .25)) / n, 420.
        z, w, h, k = (95, 185, 285)[i % 3] + rnd.uniform(-18, 18), rnd.uniform(48, 84), rnd.uniform(17, 27), rnd.choice((3, 4, 5))
        top = [(-w + 2 * w * j / 40, z + h * (1 - (2 * j / 40 - 1) ** 2) ** .5 * (.72 + .28 * abs(math.sin(math.pi * k * j / 40)))) for j in range(41)]
        x, d = round_(b, D)
        s, g = (x - ox) * r_[0] + (d - od) * r_[1], (x - ox) * f[0] + (d - od) * f[1]
        if g > 40:                                                                            # level and square to the lens: a cloud turned to the plan leans like a card
            lay([ahead(s + u, g, q) for u, q in top + [(w * .92, z - h * .2), (-w * .92, z - h * .2)]], puff, None)
    haze = lambda c, u: mix(c, sky, u)                                                        # noqa: E731
    for ring, (D, fade) in enumerate(((190., .62), (125., .38))):                             # roofs, trees and a spire, paler the further off
        b = 0.
        while b < 2 * math.pi:
            w = rnd.uniform(9, 17) if ring else rnd.uniform(14, 26)
            if rnd.random() < (1. if green else .34):
                h, k = rnd.uniform(6, 10), rnd.choice((3, 4, 5))
                facing(b, D, [(-.8 * w + 1.6 * w * j / 24, h * (.35 + .65 * (1 - (2 * j / 24 - 1) ** 2) ** .5) * (.84 + .16 * abs(math.sin(math.pi * k * j / 24)))) for j in range(25)] + [(.8 * w, -2), (-.8 * w, -2)],
                       haze((112, 148, 104), fade), INK, .8)
            else:
                h, c = rnd.uniform(5.4, 7.4), rnd.choice(((172, 104, 84), (190, 134, 104), (206, 192, 168), (156, 98, 84)))
                facing(b, D, [(-w * .55, -2), (w * .55, -2), (w * .55, h), (-w * .55, h)], haze(c, fade), INK, .8)
                facing(b, D, [(-w * .55, h), (w * .55, h), (w * .5, h + 2.6), (-w * .5, h + 2.6)], haze(SLATE, fade), INK, .8)
            b += w * (1.02 if ring else 1.08) / D
    g = 230.
    lay([(mx - g, 0, md - g), (mx + g, 0, md - g), (mx + g, 0, md + g), (mx - g, 0, md + g)], haze(LAWN if green else (150, 158, 132), .1), None)       # open ground between the last house and the horizon
    x0, x1 = min(x0, ox - 6 if ox < x0 else x0), max(x1, ox + 6 if ox > x1 else x1)           # the lens stands in a row that is taken away: the pavement runs on under it
    # the road, its pavements
    lay([(x0, 0, d0), (x1, 0, d0), (x1, 0, d1), (x0, 0, d1)], LAWN if green else a['pavement'], None if green else INK, LW)
    ra, rb = a['road'][:2]
    lens = lambda x, d: pc.L.ppm(max(.1, pc.cam_d(x, d)))                                     # noqa: E731

    def rule(A, B_, col, lw):
        (xa, da), (xb, db) = A, B_
        ca, cb = pc.cam_d(xa, da), pc.cam_d(xb, db)
        if max(ca, cb) < .1:
            return
        if min(ca, cb) < .1:
            u = (.1 - ca) / (cb - ca)
            m = (xa + (xb - xa) * u, da + (db - da) * u)
            A, B_ = (m, B_) if ca < .1 else (A, m)
        p.line([pc.P(A[0], 0, A[1]), pc.P(B_[0], 0, B_[1])], col, lw)
    joint = dk(a['pavement'], .84)
    e = .9
    walks = ((ra - 3.1, ra - 1.7), (rb + 1.7, rb + 3.1)) if green else ((x0, ra), (rb, x1))
    if green:
        for lo, hi in walks:
            lay([(lo, 0, d0), (hi, 0, d0), (hi, 0, d1), (lo, 0, d1)], a['pavement'], INK, DT)
    for lo, hi in walks:                                                       # paving slabs, near ones only: a few a different grey
        m = max(1, round((hi - lo) / .75))
        for j in range(int((d1 - d0) / e)):
            d = d0 + j * e
            if lens(.5 * (lo + hi), d) < 62 or abs(d - od) > 24:
                continue
            for i in range(m):
                q0, q1 = lo + (hi - lo) * i / m, lo + (hi - lo) * (i + 1) / m
                shade = random.Random(j * 31 + i + int(lo * 7)).random()
                if shade < .22:
                    lay([(q0, 0, d), (q1, 0, d), (q1, 0, d + e), (q0, 0, d + e)], tuple(int(v * (.95 if shade < .12 else 1.04)) for v in a['pavement']), None)
            rule((lo, d), (hi, d), joint, .9)
        for i in range(1, m):
            q = lo + (hi - lo) * i / m
            rule((q, max(d0, od - 24)), (q, min(d1, od + 24)), joint, .9)
    lay([(ra, 0, d0), (rb, 0, d0), (rb, 0, d1), (ra, 0, d1)], a['tarmac'], INK, DT)
    for _ in range(0 if green else 7):                                                        # mended patches
        u, d, w, l = rnd.uniform(ra + .5, rb - 1.6), rnd.uniform(max(d0, -12), min(d1, 34)), rnd.uniform(.7, 1.5), rnd.uniform(1.2, 3.4)
        lay([(u, 0, d), (u + w, 0, d), (u + w, 0, d + l), (u, 0, d + l)], tuple(int(v * .93) for v in a['tarmac']), None)
    if green:                                                                                 # cracks sealed with tar, as American residential roads have, and a manhole
        for _ in range(16):
            u, d, run, over = rnd.uniform(ra + .3, rb - .3), rnd.uniform(max(d0, od - 26), min(d1, od + 26)), rnd.uniform(1.2, 4.5), rnd.uniform(-1.6, 1.6)
            m = [(u + over * k / 8 + rnd.uniform(-.10, .10), d + run * k / 8) for k in range(9)]
            m = [(min(max(x, ra + .15), rb - .15), y) for x, y in m]
            lay([(x - .025, 0, y) for x, y in m] + [(x + .03, 0, y) for x, y in reversed(m)], dk(a['tarmac'], .80), None)
        for x, d in ((-1.5, 6.4), (1.4, -8.)):
            lay([(x + .34 * math.cos(g), 0, d + .34 * math.sin(g)) for g in np.linspace(0, 2 * math.pi, 28, endpoint=False)], dk(a['tarmac'], .86), INK, DT)
    for s, q in ((1, ra), (-1, rb)):                                                          # the kerb: a pale stone and its shade in the gutter
        lay([(q - s * .16, 0, d0), (q, 0, d0), (q, 0, d1), (q - s * .16, 0, d1)], lt(a['pavement'], .34), INK, DT)
        lay([(q, 0, d0), (q + s * .1, 0, d0), (q + s * .1, 0, d1), (q, 0, d1)], dk(a['tarmac'], .82), None)
        if a['markings'] == 'yellow':
            for o in (.3, .45):
                lay([(q + s * o, 0, d0), (q + s * (o + .07), 0, d0), (q + s * (o + .07), 0, d1), (q + s * o, 0, d1)], (232, 196, 84), None)
    if a['markings'] != 'none':
        c = .5 * (ra + rb)
        for j in range(int((d1 - d0) / 5)):
            d = d0 + j * 5
            lay([(c - .05, 0, d), (c + .05, 0, d), (c + .05, 0, d + 2.4), (c - .05, 0, d + 2.4)], (240, 239, 232), None)


# ================================================================================================ house fronts
def _pane(F, at, s0, s1, t0, t1, r, small, curtain=None, bars=1):
    """A sash window on a sheet: white frame, glass, a curtain or blind behind it, its bars."""
    F.rect(at, s0, s1, t0, t1, (246, 243, 234), .8 if small else DT)
    g = .07
    F.rect(at, s0 + g, s1 - g, t0 + g, t1 - g, GLASS, .8, None if small else INK)
    w = s1 - s0 - 2 * g
    if curtain and w > .5:
        for q0, q1 in ((s0 + g, s0 + g + w * .24), (s1 - g - w * .24, s1 - g)):
            F.rect(at, q0, q1, t0 + g, t1 - g, curtain, .8, None if small else INK)
    if small:
        return
    F.rect(at, s0 + g, s1 - g, (t0 + t1) / 2 - .03, (t0 + t1) / 2 + .03, (246, 243, 234), .7)
    for i in range(1, bars + 1):
        q = s0 + g + w * i / (bars + 1)
        F.line([at(q, t0 + g), at(q, t1 - g)], (246, 243, 234), 2.2)


DOORS = ((58, 96, 82), (156, 56, 50), (50, 74, 122), (42, 44, 50), (206, 162, 70), (98, 66, 102))
CURTAINS = ((222, 206, 176), (196, 120, 104), (150, 172, 176), (214, 214, 206), (176, 158, 190), None)


def _front(F, v):
    return lambda s, z: (s, v, z)


def _ends(F, v0, v1, eave, ridge, col):
    """The row's end wall, where the lens sees it, up to its roof."""
    for u, s in ((-F.w / 2, -1), (F.w / 2, 1)):
        if (F.lens[0] - u) * s > .01:
            F.poly([(u, v0, 0), (u, v1, 0), (u, v1, eave), (u, (v0 + v1) / 2, ridge), (u, v0, eave)], dk(col, .84))


def _row(F, unit):
    """(number, left edge, width) of each house or shop in a row, far ones first."""
    n = max(1, round(F.w / unit))
    w = F.w / n
    return sorted(((i, -F.w / 2 + i * w, w) for i in range(n)), key=lambda q: -abs(q[1] + q[2] / 2 - F.lens[0]))


def _seen_as(F, u, w, v):
    """Dots to a metre ALONG the front as the lens sees it: a house down a long street is squeezed, and its small lines would run into one black bar."""
    k = F.pc.L.ppm(max(.1, F.near(u + w / 2, v, 0)))
    return k * abs(v - F.lens[1]) / max(.1, math.hypot(v - F.lens[1], u + w / 2 - F.lens[0]))


def _stack(F, u, v, z, h, col):
    """A chimney with its pots."""
    F.box((u - .34, u + .34, v - .3, v + .5, z, z + h), dk(col, .9), DT, cut=.02)
    F.box((u - .4, u + .4, v - .36, v + .56, z + h, z + h + .1), dk(col, .8), DT, cut=.01)
    for q in (-.18, .18):
        F.drum(u + q, v + .1, z + h + .1, z + h + .5, .12, .1, (206, 138, 100), lw=DT)


@piece('terrace', (30., 8., 8.2), {'style': 's', 'unit': 'n', 'doors': 'c'}, {'style': 'bay', 'unit': 5.})
def terrace(p, img, cam, a, t):
    """A row of brick houses: each its own door, curtains and bay, one roof along them all, chimneys at the party walls."""
    F = Fr(a, p)
    bay = a['style'] == 'bay'
    yard = 1.5 if bay else 0.
    wall, back = -F.d / 2 + yard, F.d / 2
    if F.lens[1] > -F.d / 2 - .05:                                                            # the lens has gone in: the row is taken away
        return
    c, tr = a['colour'] or (180, 98, 76), a['second'] or STONE
    eave, ridge = 5.5, F.h
    mid = (wall + back) / 2
    _ends(F, wall, back, eave, ridge, c)
    if bay:                                                                                   # the yards are paved
        F.poly([(-F.w / 2, -F.d / 2, 0), (F.w / 2, -F.d / 2, 0), (F.w / 2, wall, 0), (-F.w / 2, wall, 0)], (188, 170, 150), None)
    seed = int(a.get('seed', 0))
    for i, u, w in _row(F, a['unit']):                                                        # every chimney before any roof: its foot is behind the ridge
        if i % 2 == 0 and F.near(u, mid, 0) > .1:
            _stack(F, u, mid, ridge - .5, 1.5, c)
    for i, u, w in _row(F, a['unit']):
        r = random.Random(seed * 101 + i * 7 + 1)
        small = _seen_as(F, u, w, wall) < FAR
        ln = DT if small else LW
        near = F.near(u + w / 2, wall, 0)
        if max(near, F.near(u, wall, 0), F.near(u + w, wall, 0)) < .1:
            continue
        flip = i % 2 == 1                                                                     # doors in pairs, as terraces are built
        S = (lambda q: u + w - q) if flip else (lambda q: u + q)
        at = _front(F, wall)

        def rect(s0, s1, z0, z1, col, lw=DT, line=INK, v=wall):
            lo, hi = sorted((S(s0), S(s1)))
            F.rect(_front(F, v), lo, hi, z0, z1, col, lw, line)
        F.poly([(u, wall - .25, eave - .05), (u + w, wall - .25, eave - .05), (u + w, mid, ridge), (u, mid, ridge)], a.get('roof') or SLATE, INK, ln)
        F.poly([(u, wall, 0), (u + w, wall, 0), (u + w, wall, eave), (u, wall, eave)], c, INK, ln)
        F.rect(at, u, u + w, 2.86, 3.04, tr, DT)
        F.rect(at, u, u + w, eave - .16, eave, tr, DT)
        door, cur = a.get('doors') or r.choice(DOORS), r.choice(CURTAINS)
        rect(3.24, 4.36, 0, 2.62, tr)                                                         # the doorway: stone round it, a light over it, a step
        rect(3.36, 4.24, 2.12, 2.48, GLASS, .8)
        rect(3.36, 4.24, .14, 2.08, door)
        if not small:
            for z0, z1 in ((.3, .95), (1.1, 1.92)):
                for s in (3.46, 3.84):
                    rect(s, s + .3, z0, z1, dk(door, .84), .8)
            F.oval(at, S(4.14), 1.08, .035, fill=(222, 186, 96), lw=.8)
            rect(3.7, 3.9, 1., 1.06, (222, 186, 96), .7)
        F.box((min(S(3.2), S(4.4)), max(S(3.2), S(4.4)), wall - .35, wall, 0, .14), tr, DT, cut=.004)
        lo, hi = sorted((S(3.3), S(4.3)))
        rect(3.14, 4.46, 5.0, 5.16, tr)
        rect(3.14, 4.46, 3.42, 3.54, tr)
        _pane(F, at, lo, hi, 3.54, 5.0, r, small, cur)
        if not small:
            q = u + w if flip else u + .06                                                    # the drainpipe two houses share (before the bays, which may hide it)
            F.leg((q, wall - .06, 0), (q, wall - .06, eave - .1), .03, dk(c, .62), .8)
        lo, hi = sorted((S(.5), S(2.7)))
        if bay:                                                                               # the bay: brick, stone, glass, and its gable
            v = wall - .7
            for z0, z1, g0, g1 in ((0, 2.95, .8, 2.6), (2.95, eave, 3.62, 5.1)):
                b = (lo, hi, v, wall, z0, z1)
                F.box(b, c, ln, faces=('left', 'right', 'front'), cut=.006)
                for f, W_ in (('left', .7), ('right', .7), ('front', hi - lo)):
                    if not F.seen(b, f):
                        continue
                    sh = F.on(b, f)
                    F.rect(sh, 0, W_, g0 - z0 - .16, g0 - z0, tr, DT)
                    F.rect(sh, 0, W_, g1 - z0, g1 - z0 + .2, tr, DT)
                    if f == 'front':
                        for j, (q0, q1) in enumerate(((.06, .56), (.62, W_ - .62), (W_ - .56, W_ - .06))):
                            _pane(F, sh, q0, q1, g0 - z0, g1 - z0, r, small, cur if j == 1 else None, 0)
                    else:
                        _pane(F, sh, .08, W_ - .08, g0 - z0, g1 - z0, r, small, None, 0)
            top = [(lo - .16, v - .08, eave), (hi + .16, v - .08, eave), ((lo + hi) / 2, v - .08, eave + 1.65)]
            for s, q in ((-1, lo - .16), (1, hi + .16)):                                      # the little roof behind the gable
                if (F.lens[0] - (lo + hi) / 2) * s > 0:
                    F.poly([(q, v - .08, eave), (q, wall + .3, eave), ((lo + hi) / 2, wall + 2.2, eave + 1.65), ((lo + hi) / 2, v - .08, eave + 1.65)], dk(a.get('roof') or SLATE, .9), INK, ln)
            F.poly(top, tr, INK, ln)
            F.poly([(lo + .16, v - .08, eave + .14), (hi - .16, v - .08, eave + .14), ((lo + hi) / 2, v - .08, eave + 1.38)], lt(c, .06), INK, DT)
        else:
            for z0, z1 in ((.95, 2.45), (3.54, 5.0)):
                F.rect(at, lo + .2 - .14, hi - .2 + .14, z1, z1 + .16, tr, DT)
                F.rect(at, lo + .2 - .14, hi - .2 + .14, z0 - .12, z0, tr, DT)
                _pane(F, at, lo + .2, hi - .2, z0, z1, r, small, cur)
    if bay:                                                                                   # the front walls, all after the houses: they stand before them
        v0 = -F.d / 2
        F.poly([(-F.w / 2, v0, .004), (F.w / 2, v0, .004), (F.w / 2, v0 + .02, .004), (-F.w / 2, v0 + .02, .004)], dk(c, .6), None)
        for i, u, w in _row(F, a['unit']):
            if max(F.near(u, v0, 0), F.near(u + w, v0, 0)) < .1:
                continue
            small = F.pc.L.ppm(max(.1, F.near(u + w / 2, v0, 0))) < FAR
            S = (lambda q: u + w - q) if i % 2 else (lambda q: u + q)
            r = random.Random(seed * 77 + i)
            runs = sorted((tuple(sorted((S(0), S(3.1)))), tuple(sorted((S(4.5), S(w))))), key=lambda q: -abs(sum(q) / 2 - F.lens[0]))
            if r.random() < .5 and not small:                                                 # a bush in the yard
                q, h = S(r.uniform(.7, 2.2)), r.uniform(.9, 1.2)
                F.poly([(q + .55 * math.cos(6.283 * j / 40) * (1 + .1 * abs(math.sin(3.14 * 7 * j / 40))), v0 + .5, h * .62 + .5 * h * math.sin(6.283 * j / 40) * (1 + .1 * abs(math.sin(3.14 * 7 * j / 40)))) for j in range(40)],
                       r.choice(((104, 142, 92), (124, 150, 88), (88, 128, 96))), INK, DT)
            for q0, q1 in runs:
                b = (q0, q1, v0, v0 + .22, 0, .72)
                F.box(b, lt(c, .04), DT if small else LW, cut=.004)
                F.box((q0, q1, v0 - .04, v0 + .26, .72, .82), tr, DT, cut=.004)
                if F.seen(b, 'front') and F.pc.L.ppm(max(.1, F.near((q0 + q1) / 2, v0, 0))) > 90:
                    sh = F.on(b, 'front')
                    for _ in range(int(9 * (q1 - q0))):                                       # a few bricks picked out
                        s, z = r.uniform(.1, max(.12, q1 - q0 - .34)), .075 * r.randrange(1, 9)
                        F.rect(sh, s, s + .21, z - .035, z + .03, r.choice((dk(c, .88), lt(c, .16))), .6, dk(c, .72))
            for s in (3.1, 4.5):
                q = S(s)
                F.box((q - .17, q + .17, v0 - .06, v0 + .28, 0, 1.08), lt(c, .04), DT if small else LW, cut=.004)
                F.box((q - .21, q + .21, v0 - .1, v0 + .32, 1.08, 1.18), tr, DT, cut=.004)


# ================================================================================================ shops
SIGNS = ((56, 112, 92), (170, 54, 50), (48, 78, 132), (210, 160, 62), (92, 62, 98), (58, 62, 70))
GOODS = ((214, 96, 74), (236, 192, 92), (96, 148, 164), (240, 236, 222), (122, 158, 108), (190, 120, 150))


@piece('shop row', (30., 9., 9.6), {'words': 's', 'unit': 'n'}, {'words': 'BAKER / CHEMIST / NEWSAGENT / CAFE / BARBER / FLOWERS', 'unit': 6.})
def shop_row(p, img, cam, a, t):
    """A parade of shops: each its sign, its window of goods, its door, and a flat over it."""
    F = Fr(a, p)
    wall, back = -F.d / 2, F.d / 2
    if F.lens[1] > wall - .05:
        return
    names = [q.strip() for q in a['words'].split('/') if q.strip()]
    seed, eave, ridge = int(a.get('seed', 0)), 6.4, F.h
    base = a['colour'] or (176, 108, 86)
    _ends(F, wall, back, eave, ridge, base)
    mid = (wall + back) / 2
    at = _front(F, wall)
    for i, u, w in _row(F, a['unit']):
        if F.near(u, mid, 0) > .1:
            _stack(F, u, mid, ridge - .5, 1.4, base)
    for i, u, w in _row(F, a['unit']):
        if max(F.near(u, wall, 0), F.near(u + w, wall, 0)) < .1:
            continue
        r = random.Random(seed * 91 + i * 5 + 2)
        small = _seen_as(F, u, w, wall) < FAR
        ln = DT if small else LW
        c = (base, (226, 214, 190), dk(base, .92), (206, 190, 168))[i % 4]
        sign = SIGNS[(i + seed) % len(SIGNS)]
        F.poly([(u, wall - .2, eave - .05), (u + w, wall - .2, eave - .05), (u + w, mid, ridge), (u, mid, ridge)], SLATE if i % 4 != 1 else (150, 92, 76), INK, ln)
        F.poly([(u, wall, 0), (u + w, wall, 0), (u + w, wall, eave), (u, wall, eave)], c, INK, ln)
        cur = r.choice(CURTAINS)
        for q in (.75, w - 2.15):                                                             # the flat's windows
            F.rect(at, u + q - .1, u + q + 1.5, 4.0, 4.12, STONE, DT)
            _pane(F, at, u + q, u + q + 1.4, 4.12, 5.6, r, small, cur, 2)
        F.rect(at, u + .1, u + w - .1, 0, 3.4, dk(sign, .86), ln)                             # the shopfront's own wood
        F.rect(at, u + .35, u + w - 1.75, .55, 2.55, GLASS, DT)
        n = 4                                                                                 # its goods on two shelves
        for j, z in enumerate((.6, 1.35)):
            s = u + .5
            while s < u + w - 2.2:
                g, h = r.uniform(.22, .5), r.uniform(.22, .55)
                F.rect(at, s, s + g, z, z + h, r.choice(GOODS), .8, None if small else INK)
                s += g + r.uniform(.03, .16)
            F.rect(at, u + .35, u + w - 1.75, z - .05, z, (246, 243, 234), .7)
        for q in (1, 2):
            s = u + .35 + (w - 2.1) * q / 3
            F.rect(at, s - .035, s + .035, .55, 2.55, dk(sign, .86), .8)
        F.rect(at, u + w - 1.5, u + w - .45, .06, 2.55, sign, DT)                             # the door, glass to the knee
        F.rect(at, u + w - 1.36, u + w - .59, .75, 2.4, GLASS, .8)
        if not small:
            F.rect(at, u + w - 1.25, u + w - .85, 1.35, 1.6, (248, 246, 238), .8)             # its OPEN card
            F.rect(at, u + w - .55, u + w - .5, 1.05, 1.35, (222, 186, 96), .7)
        lo, hi = u + .1, u + w - .1
        b = (lo, hi, wall - .18, wall, 2.62, 3.4)
        F.box(b, sign, ln, cut=.004)                                                          # the sign, and its name
        sh = F.on(b, 'front')
        word = names[(i + seed) % len(names)]
        long_ = min(hi - lo - .5, .46 * len(word))
        o = (hi - lo - long_) / 2
        if F.pc.L.ppm(max(.1, F.near(u + w / 2, wall, 0))) > 22:
            _words(F, img, word, [sh(o, .17), sh(o + long_, .17), sh(o + long_, .61), sh(o, .61)], (250, 246, 232))
        if (i + seed) % 3 == 1:                                                               # an awning, striped, over every third window
            k0, k1, m = u + .3, u + w - 1.7, 8
            for j in range(m):
                s0, s1 = k0 + (k1 - k0) * j / m, k0 + (k1 - k0) * (j + 1) / m
                col = sign if j % 2 else (246, 242, 230)
                F.poly([(s0, wall - .18, 2.62), (s1, wall - .18, 2.62), (s1, wall - 1.1, 2.16), (s0, wall - 1.1, 2.16)], col, INK, DT)
                F.poly([(s0, wall - 1.1, 2.16), (s1, wall - 1.1, 2.16), (s1, wall - 1.1, 1.98), (s0, wall - 1.1, 1.98)], dk(col, .92), INK, DT)


# ================================================================================================ a car
@piece('parked car', (1.76, 4.2, 1.48), {'plate': 's'}, {'plate': ''})
def parked_car(p, img, cam, a, t):
    """An ordinary hatchback, its nose the way it `faces`."""
    F = Fr(a, p)
    F.shadow(img, cam, .06, .2)
    c = a['colour'] or (196, 66, 58)
    w, L, H = F.w / 2, F.d / 2, F.h
    side = [(-L + .06, .26), (-L, .4), (-L + .02, .62), (-L + .16, .76), (-L + .95, .93), (L - .3, 1.0), (L - .06, .9), (L, .6), (L - .05, .26)]             # the body from the side: nose at -L (v), up
    cab = [(-L + .95, .93), (-L + 1.62, H - .1), (-L + 1.95, H), (L - 1.0, H), (L - .52, H - .1), (L - .16, .98)]                 # and the cabin on it
    glass_, dark = (150, 176, 188), (48, 50, 56)
    lu, lv, lz = F.lens

    def skin(ring, half, cols, closed=True):
        """The strips across the car that the lens sees; ring goes nose to tail over the top."""
        n = len(ring)
        for j in range(n if closed else n - 1):
            (v0, z0), (v1, z1) = ring[j], ring[(j + 1) % n]
            nx, nz = -(z1 - z0), v1 - v0                                                      # outward: left of the way nose to tail over the top
            if (lv - v0) * nx + (lz - z0) * nz > 1e-6:
                h0, h1 = half(z0), half(z1)
                F.poly([(-h0, v0, z0), (h0, v0, z0), (h1, v1, z1), (-h1, v1, z1)], cols(j), INK, LW)

    def flank(ring, half, col, s, lw=LW):
        F.poly([(s * half(z), v, z) for v, z in ring], col, INK, lw)
    seen = [s for s in (-1, 1) if (lu - s * w) * s > 0]
    whole = lambda z: w                                                                       # noqa: E731
    lean = lambda z: w - .04 - .2 * max(0., z - .93)                                          # noqa: E731

    def cabin():
        skin(cab, lean, lambda j: (glass_, lt(c, .08), lt(c, .1), lt(c, .06), glass_)[min(j, 4)], closed=False)
        for s in seen:
            flank(cab, lean, dk(c, .92), s)
            m = -L + 2.35
            for ring in ([(-L + 1.2, 1.0), (-L + 1.68, H - .16), (-L + 1.98, H - .08), (m - .05, H - .08), (m - .05, 1.0)], [(m + .05, 1.0), (m + .05, H - .08), (L - 1.0, H - .08), (L - .66, H - .16), (L - .42, 1.02)]):
                flank(ring, lambda z: lean(z) + .004, glass_, s, DT)

    def body():
        skin(side, whole, lambda j: (dk(c, .8), c, lt(c, .05), lt(c, .1), lt(c, .12), c, dk(c, .94), dk(c, .8), dark)[j])
        for s in seen:
            flank(side, whole, dk(c, .88), s)
            at = lambda v, z, s=s: (s * (w + .004), v, z)                                     # noqa: E731
            for v in (-L + 1.25, -L + 2.35, L - .82):
                F.line([at(v, .4), at(v, .93)], dk(c, .55), DT)
            for v in (-L + 2.08, L - 1.06):
                F.rect(at, v, v + .18, .78, .82, dk(c, .55), .7)
            F.line([at(-L + .1, .42), at(L - .05, .42)], dk(c, .6), DT)
        if lv < -L:                                                                           # the nose: lamps, grille, plate
            at = lambda s, z: (s, -L - .004, z)                                               # noqa: E731
            for s in (-1, 1):
                F.rect(at, min(s * w * .58, s * w * .96), max(s * w * .58, s * w * .96), .5, .64, (250, 244, 214), DT)
            F.rect(at, -w * .5, w * .5, .48, .6, dark, DT)
            F.rect(at, -.27, .27, .35, .46, (246, 246, 240), DT)
        if lv > L:                                                                            # the tail: lamps, plate, bumper
            at = lambda s, z: (s, L + .004, z)                                                # noqa: E731
            for s in (-1, 1):
                F.rect(at, min(s * w * .66, s * w * .98), max(s * w * .66, s * w * .98), .6, .82, (176, 40, 42), DT)
            F.rect(at, -.27, .27, .58, .7, (240, 204, 84), DT)
            F.rect(at, -w * .98, w * .98, .32, .46, dk(c, .8), DT)

    def wheels(which):
        for s in which:
            for v in (-L + .78, L - .78):
                ring = lambda rr, o: [(s * (w - .02 + o), v + rr * math.cos(6.283 * i / 26), .31 + rr * math.sin(6.283 * i / 26)) for i in range(26)]      # noqa: E731
                if s in seen:
                    F.hull(ring(.31, .02) + ring(.31, -.16), dark)
                    F.poly(ring(.2, .024), (186, 190, 196), INK, DT)
                    F.poly(ring(.06, .026), (110, 114, 122), INK, .8)
                else:
                    F.hull(ring(.31, 0) + ring(.31, -.2), dk(dark, .8))
    def mirrors(which):
        for s in which:
            F.box((min(s * w, s * (w + .16)), max(s * w, s * (w + .16)), -L + 1.28, -L + 1.38, .95, 1.07), dk(c, .9), DT, cut=.004)
    wheels([s for s in (-1, 1) if s not in seen])
    mirrors([s for s in (-1, 1) if s not in seen])
    for q in ((cabin, body) if lz < .95 else (body, cabin)):
        q()
    for s in seen:                                                                            # the arches, then the wheels in them
        for v in (-L + .78, L - .78):
            F.poly([(s * (w + .005), v + .38 * math.cos(math.pi * i / 14), .31 + .38 * math.sin(math.pi * i / 14)) for i in range(15)], dk(c, .42), INK, DT)
    wheels(seen)
    mirrors(seen)


# ================================================================================================ a lamp, a tree
@piece('street lamp', (.3, .3, 6.2), {'arm': 'n', 'lit': 'n'}, {'arm': 1.3})
def street_lamp(p, img, cam, a, t):
    """A tall steel lamp post: its base, its curved arm out over the road (the way it `faces`), its lamp."""
    F = Fr(a, p)
    c, H, q = a['colour'] or (106, 118, 112), F.h, a['arm']
    F.shadow(img, cam, .02, .14, round_=True)
    F.drum(0, 0, 0, 1.1, .1, .1, c)
    F.drum(0, 0, 1.1, H - .5, .06, .045, c)
    bend = [(0, -q * .5 * (1 - math.cos(k)), H - .5 + .5 * math.sin(k)) for k in np.linspace(0, math.pi / 2, 7)] + [(0, -q, H)]
    q2 = F.two_pts(bend)
    if len(q2) == len(bend):
        k = .045 * F.pc.L.ppm(max(.1, F.near(0, 0, H))) / F.pc.k
        F.p.line(q2, INK, 2 * k + 2 * LW)
        F.p.line(q2, c, 2 * k)
    F.box((-.14, .14, -q - .5, -q + .05, H - .07, H + .06), dk(c, .92), LW, cut=.004)
    if F.lens[2] < H:
        F.poly([(-.1, -q - .44, H - .07), (.1, -q - .44, H - .07), (.1, -q - .05, H - .07), (-.1, -q - .05, H - .07)], (255, 238, 170) if a.get('lit') else (238, 236, 220), INK, DT)


@piece('street tree', (2.8, 2.8, 5.6), {'trunk': 'c'}, {})
def street_tree(p, img, cam, a, t):
    """A pavement tree: a trunk that forks, and flat clumps of leaf, each its own green."""
    F = Fr(a, p)
    r = random.Random(int(a.get('seed', 0)) * 9 + 5)
    g, b = a['colour'] or (116, 156, 98), a.get('trunk') or (122, 96, 76)
    F.shadow(img, cam, -1.0, .14, round_=True)
    pc = F.pc
    cr = pc._r
    side = lambda s, z: (F.x + s * cr[0], z, F.y + s * cr[1])                                 # noqa: E731   the picture's own left-to-right through the trunk
    put = lambda pts, col, lw=LW: (lambda q: q and F.p.poly(q, col, INK, lw))(pc.poly3([side(*q) for q in pts]))       # noqa: E731
    H, R, fork = F.h, F.w / 2, F.h * .42
    put([(-.13, 0), (.13, 0), (.09, fork), (.55, fork + 1.), (.45, fork + 1.05), (0, fork + .25), (-.42, fork + 1.), (-.52, fork + .94), (-.09, fork)], b)
    clumps = [(-.52, .60, .62), (.55, .62, .60), (0., .56, .55), (-.34, .78, .60), (.36, .80, .58), (0., .86, .60), (.02, .70, .66)]
    for i, (s, z, q) in enumerate(clumps):
        rr, k, ph = R * q * r.uniform(.92, 1.08), r.choice((7, 8, 9)), r.uniform(0, 3)
        cs, cz = s * R + r.uniform(-.08, .08), H * z
        put([(cs + rr * math.cos(e) * (1 + .09 * abs(math.sin(k * e / 2 + ph))), cz + .84 * rr * math.sin(e) * (1 + .09 * abs(math.sin(k * e / 2 + ph)))) for e in np.linspace(0, 6.283, 56)[:-1]],
            dk(g, .84 + .05 * i) if i < 4 else lt(g, .04 * (i - 3)), LW if i < 6 else DT)
