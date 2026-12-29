#!/usr/bin/env python3
"""MAP  The places kit's desert scrubland outside Gaza (Keyboard Karen, 29 Dec 2026; photos: references/keyboard-karen/gaza). Flat, on one plan in metres, true from any camera.

  gaza land: x -400 to 400, z 0 to 60, depth -40 to 900      the empty hazy sky, the dust, darker patches of it, and the dirt track with its two wheel ruts winding from the wall to the lens (TRACK: the plan's own metres)
  gaza city: at X 0, depth D       the skyline behind the wall: shattered blocks (floors hanging, holes, bare rods), a few still standing, rubble at their feet, a broken minaret. seed
  gaza smoke: at X 0, depth D      one drift of grey smoke going up and leaning with the wind; it creeps (a new drawing every half second), seed, rise and girth (metres), lean
  gaza wall: at X 0, depth D, runs X1 D1    the tall grey concrete slabs from X D to X1 D1, a watchtower, lamp poles, coils of wire on top
  gaza dust: at X 0, depth D, across W, along L, n 7, wind 1.3, seed    dust running along the ground on the wind, curling over at the front and thinning away (Sam, 29 Dec: "Add some swirls of dust")
  gaza whirl: at X 0, depth D, rise 5, drift .35, seed   a dust devil turning a way off, wandering along at `drift` metres a second
  gaza strike: at X 0, depth D, age 0, seed   a missile coming down on the city and what it leaves: fireball, black smoke, flame that stays (Sam, 29 Dec). age: seconds since it comes into sight, by the plan's `changes: the strike age 0 to 60, from TIME by TIME +60, evenly` in every shot that can see it; it lands at LANDS. Nothing is drawn at 0
  scrub: at X 0, depth D, wide 1.1, seed       a dry thorny bush;   stones: at X 0, depth D, seed      a few stones
  scatter: at X 0, depth D, across W, along L, n 14, seed      many of both over a stretch of ground, never on the track

Far things are paler, with a thinner line (haze()). Map: helpers 30 | land 60 | city 130 | smoke 215 | wall 250 | scrub, stones 320 | dust 380 | strike 450
"""
import math
import random

import numpy as np

from body import INK
from places_furniture import DT, lt, piece
from places_parts import kind
from setparts import dk, mix

SKY, LOW = (206, 212, 212), (226, 220, 206)              # overhead, and along the horizon
DUST, TRACK_C, RUT = (214, 190, 150), (228, 208, 172), (210, 188, 150)
CONCRETE = (176, 174, 166)
RUIN = ((178, 168, 152), (190, 180, 162), (164, 156, 146), (200, 188, 166), (170, 158, 138))
SMOKE = ((112, 112, 116), (138, 138, 140), (160, 160, 160))
BUSH = ((190, 160, 112), (202, 174, 126), (178, 152, 110), (206, 182, 138))
STONE = ((186, 170, 144), (168, 154, 132), (202, 188, 162))
# the middle of the track, metres on the plan (x across, d away from the first camera), from behind the lens to the gate in the wall
TRACK = ((1.5, -8), (.75, -1), (.15, 3), (-.35, 6.5), (-.2, 10), (.8, 15), (1.7, 21), (1.2, 30), (-1.8, 42), (-6.6, 58), (-13, 82), (-21, 118))
WIDE = 2.5


def haze(c, D):
    """A colour D metres off, gone towards the pale of the horizon."""
    return mix(c, LOW, min(.62, max(0., (D - 25) / 420)))


def ink(D):
    return mix(INK, haze((120, 112, 100), D), min(.75, max(0., (D - 40) / 260)))


def _way(n=150):
    from scipy.interpolate import CubicSpline
    T = np.asarray(TRACK, float)
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(T, axis=0).T) ** .5)]
    u = np.r_[np.linspace(0, s[-1] * .55, n), np.linspace(s[-1] * .55, s[-1], n // 2)[1:]]
    P = CubicSpline(s, T)(u)
    d = np.gradient(P, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    return P, np.stack([d[:, 1], -d[:, 0]], 1)


_WAY = _way()


def on_track(x, d, room=.35):
    P, _ = _WAY
    return np.hypot(P[:, 0] - x, P[:, 1] - d).min() < WIDE / 2 + room


@kind('gaza land', params={'sky': 'c', 'dust': 'c'}, defaults={'sky': SKY, 'dust': DUST}, plan=True, band=True, ground=True)
def land(p, img, cam, a, t):
    """Sky, haze, dust and the track."""
    pc = a['piece']
    ox, od, _ = pc.cam_at
    f, r_ = pc._f, pc._r
    ahead = lambda s, g, z: (ox + f[0] * g + r_[0] * s, z, od + f[1] * g + r_[1] * s)         # noqa: E731

    def lay(pts, fill, line=None, lw=DT):
        q = pc.poly3(pts)
        if q:
            p.poly(q, fill, line, lw)
    lay([ahead(-900, 800, -60), ahead(900, 800, -60), ahead(900, 800, 900), ahead(-900, 800, 900)], a['sky'])
    for k, (z, u) in enumerate(((62, .35), (34, .7), (15, 1.))):                               # the haze over the horizon: flat bands, their edges long and uneven
        r = random.Random(k + 5)
        top = [ahead(-420 + 21 * i, 790, z + r.uniform(-4, 4) + 5 * math.sin(i * .45 + 2 * k)) for i in range(41)]
        lay(top + [ahead(420, 790, -5), ahead(-420, 790, -5)], mix(a['sky'], LOW, u))
    lay([ahead(-900, -3, 0), ahead(900, -3, 0), ahead(900, 760, 0), ahead(-900, 760, 0)], haze(a['dust'], 300))
    lay([ahead(-900, -3, 0), ahead(900, -3, 0), ahead(900, 150, 0), ahead(-900, 150, 0)], haze(a['dust'], 95))
    lay([ahead(-900, -3, 0), ahead(900, -3, 0), ahead(900, 60, 0), ahead(-900, 60, 0)], a['dust'])
    r = random.Random(11)
    for i in range(46):                                                                        # broad flat patches where the ground is darker or paler, and low far rises
        d = 1.5 * (90 ** (i / 45.)) + r.uniform(0, 1)
        x, w, l = r.uniform(-.5, .5) * (4 + d * .9), r.uniform(.5, 1.5) * (1 + d * .06), r.uniform(.12, .34) * (1 + d * .12)
        n = 18
        lay([(x + w * (1 + .16 * math.sin(3 * g + i)) * math.cos(g), 0, d + l * math.sin(g) * (1 + .2 * math.cos(2 * g + i))) for g in np.linspace(0, 2 * math.pi, n, endpoint=False)],
            haze(dk(a['dust'], .94) if i % 3 else lt(a['dust'], .22), d))
    P, N = _WAY
    rr = np.random.default_rng(4)
    wob = np.convolve(rr.normal(0, 1, len(P) + 8), np.ones(5) / 5, 'same')[4:-4]
    def ribbon(lo, hi, k, col, line, jit):
        """The strip between lo and hi metres off the track's middle, cut where it passes the lens."""
        L, R = P + N * (lo + jit * wob)[:, None], P + N * (hi + jit * wob[::-1])[:, None]
        for i in range(0, len(P) - 1, k):
            j = min(i + k, len(P) - 1)
            D = pc.cam_d(*P[(i + j) // 2])
            if D < -1:
                continue
            pts = [(x, 0, d) for x, d in L[i:j + 1]] + [(x, 0, d) for x, d in R[i:j + 1][::-1]]
            lay(pts, haze(col, max(D, 0)))
        if line:
            for E in (L, R):
                Q = [q for q in E if pc.cam_d(*q) > .25]
                if len(Q) > 2:
                    near = [q for q in Q if pc.cam_d(*q) < 70]
                    if len(near) > 2:
                        p.line([pc.P(x, 0, d) for x, d in near], dk(a['dust'], .62), DT)
    one = np.ones(len(P))
    ribbon(-one * WIDE / 2, one * WIDE / 2, 3, TRACK_C, True, .07)
    for s in (-1, 1):
        ribbon(one * (s * .66 - .12), one * (s * .66 + .12), 3, RUT, False, .02)


# ================================================================================================ the city behind the wall
def _ruin(r, w, h, state):
    """One block's front: (outline, [(hole, shade)], [lines], [rods]) metres, u along and z up. state 0 standing, 1 broken at the top, 2 a stump."""
    fl = 3.1
    n = max(2, int(h / fl))
    top = []
    if state == 0:
        top = [(-w / 2, h), (w / 2, h)]
    else:
        m = int(w / 1.4) + 3
        for i in range(m + 1):
            u = -w / 2 + w * i / m
            q = h * (.62 if state == 1 else .32) + h * (.34 if state == 1 else .22) * math.sin(math.pi * (i / m) ** r.choice((.6, 1.4))) + r.uniform(-.09, .09) * h
            top += [(u, round(q / fl * 2) * fl / 2 + r.uniform(-.3, .3))]
            if r.random() < .55 and i < m:
                top += [(u + w / m * .5, top[-1][1]), (u + w / m * .5, top[-1][1] - r.uniform(.6, 2.6))]
    out = [(-w / 2, -1)] + top + [(w / 2, -1)]
    roof = lambda u: np.interp(u, [q[0] for q in top], [q[1] for q in top])                      # noqa: E731
    holes = []
    c = max(2, int(w / 3.0))
    for k in range(n):
        for i in range(c):
            u, z = -w / 2 + (i + .5) * w / c, k * fl + 1.0
            if z + 1.7 > roof(u) - .5 or r.random() < .10:
                continue
            if r.random() < (.10 if state == 0 else .30):                                         # blown out: a ragged hole over two windows
                a, b = w / c * r.uniform(.42, .72), r.uniform(1.1, 1.9)
                if z + b + .8 < roof(u) and abs(u) + a < w / 2:
                    holes.append([(u + a * math.cos(g) * r.uniform(.75, 1.1), z + .8 + b * math.sin(g) * r.uniform(.75, 1.1)) for g in np.linspace(0, 2 * math.pi, 9, endpoint=False)])
                    continue
            holes.append([(u - .55, z), (u + .55, z), (u + .55, z + 1.5), (u - .55, z + 1.5)])
    lines = [[(-w / 2, k * fl), (w / 2, k * fl)] for k in range(1, n) if min(roof(-w / 2 + .1), roof(w / 2 - .1)) > k * fl + .4]
    rods = [[(u, roof(u) - .2), (u + r.uniform(-.7, .7), roof(u) + r.uniform(.7, 1.9))] for u in (r.uniform(-w / 2 + .3, w / 2 - .3) for _ in range(0 if state == 0 else 5))]
    return out, holes, lines, rods


@piece('gaza city', (110, 1, 26), params={'spread': 'n', 'reach': 'n', 'blocks': 'n'}, defaults={'spread': 120, 'reach': 120, 'blocks': 26}, band=True)
def city(p, img, cam, a, t):
    """The skyline, square to the lens: far rows first."""
    pc = a['piece']
    x0, d0 = pc.mid[0], pc.mid[1]
    r = random.Random(int(a.get('seed', 0)) * 17 + 3)
    n = int(a['blocks'])
    spots = []
    for i in range(n):
        spots.append((x0 + a['spread'] * ((i + r.uniform(.2, .8)) / n - .5), d0 + a['reach'] * r.random(), r.uniform(9, 17), r.uniform(11, 27), r.choice((0, 1, 1, 1, 2, 2))))
    for i, (x, d, w, h, st) in enumerate(sorted(spots, key=lambda q: -q[1])):
        D = pc.cam_d(x, d)
        if D < 5:
            continue
        rr = random.Random(int(x * 97) + i)
        col, ln = haze(rr.choice(RUIN), D), ink(D)
        ux, ud = pc._r
        at = lambda u, z: (x + u * ux, z, d + u * ud)                                             # noqa: E731,B023
        out, holes, lines, rods = _ruin(rr, w, h, st)
        q = pc.poly3([at(*v) for v in out])
        if not q:
            continue
        for rod in rods:
            p.line([pc.P(*at(*v)) for v in rod], ln, .8)
        if st == 0 or rr.random() < .5:                                                          # its side, turned from the light
            s = 1 if x < pc.cam_at[0] else -1
            u, zt = s * w / 2, out[-2][1] if s > 0 else out[1][1]
            e = s * w * .22
            side = pc.poly3([at(u, -1), at(u + e, -1), at(u + e, zt - rr.uniform(0, 1.2)), at(u, zt)])
            if side:
                p.poly(side, dk(col, .84), ln, .9)
        p.poly(q, col, ln, .9)
        for hole in holes:
            q = pc.poly3([at(*v) for v in hole])
            if q:
                p.poly(q, dk(col, .60), None)
        for ln_ in lines:
            p.line([pc.P(*at(*v)) for v in ln_], dk(col, .80), .7)
        heap = [(-w * .75 + w * 1.5 * k / 12, (0 if k in (0, 12) else rr.uniform(.5, 1.) * (3.6 if st else 1.8))) for k in range(13)]
        q = pc.poly3([at(*v) for v in heap])
        if q:
            p.poly(q, dk(col, .93), ln, .8)


@piece('gaza minaret', (4, 4, 24), band=True)
def minaret(p, img, cam, a, t):
    """A minaret still up among the ruins, its top broken off."""
    pc = a['piece']
    x, d = pc.mid[0], pc.mid[1]
    D = pc.cam_d(x, d)
    if D < 5:
        return
    ux, ud = pc._r
    at = lambda u, z: (x + u * ux, z, d + u * ud)                                                 # noqa: E731
    col, ln = haze((206, 196, 174), D), ink(D)
    for q, c in (([(-1.5, 0), (1.5, 0), (1.25, 17), (-1.25, 17)], col), ([(-2.1, 17), (2.1, 17), (2.1, 18.1), (-2.1, 18.1)], dk(col, .9)), ([(-1.1, 18.1), (1.1, 18.1), (1.05, 23), (.5, 22.2), (.1, 24.4), (-.5, 23.2), (-1.05, 23.8)], col)):
        p.poly(pc.poly3([at(*v) for v in q]), c, ln, .9)
    for z in (6, 11.5, 20):
        p.poly(pc.poly3([at(-.3, z), at(.3, z), at(.3, z + 1.4), at(-.3, z + 1.4)]), dk(col, .6), None)


# ================================================================================================ smoke
@piece('gaza smoke', (12, 1, 70), params={'rise': 'n', 'girth': 'n', 'lean': 'n'}, defaults={'rise': 70, 'girth': 12, 'lean': .5}, band=True)
def smoke(p, img, cam, a, t):
    """A slow grey drift: lumps that rise a little, spread and thin out with height."""
    pc = a['piece']
    x, d = pc.mid[0], pc.mid[1]
    D = pc.cam_d(x, d)
    if D < 5:
        return
    ux, ud = pc._r
    seed = int(a.get('seed', 0))
    r = random.Random(seed * 31 + 7)
    T = math.floor((t or 0) * 2) / 2                                                             # a new drawing twice a second: it creeps, it does not boil
    n = 34
    puffs = []
    for i in range(n):
        u0, s0, k0, off = r.random(), r.uniform(.7, 1.25), r.uniform(-1, 1), r.random() * 9
        u = (u0 + T * .010) % 1.
        z = a['rise'] * u ** 1.15
        w = a['girth'] * (.42 + 1.05 * u) * s0
        puffs.append((u, x + (a['lean'] * z * (.35 + .65 * u) + k0 * a['girth'] * (.20 + .55 * u)), z, w, off))
    for lay_ in (0, 1):                                                                          # dark lumps behind, paler ones over them: two flat greys, no line between
        for u, px, z, w, off in sorted(puffs, key=lambda q: q[2]):
            c = mix(haze(SMOKE[1 if lay_ else 0], D * .25), mix(SKY, LOW, .4), min(.88, .10 + .80 * u ** 1.6))
            k = .72 if lay_ else 1.
            m = 36
            pts = [(px - (0 if not lay_ else .16 * w) + k * w * .5 * math.cos(g) * (1 + .13 * math.sin(3 * g + off)), z + (0 if not lay_ else .10 * w) + k * w * .40 * math.sin(g) * (1 + .13 * math.cos(4 * g + off))) for g in np.linspace(0, 2 * math.pi, m, endpoint=False)]
            q = pc.poly3([(x + (qx - x) * ux, max(-1, qz), d + (qx - x) * ud) for qx, qz in pts])
            if q:
                p.poly(q, c, None)


# ================================================================================================ the wall
@piece('gaza wall', (2, 1, 8), params={'runs': 'nums', 'tall': 'n', 'tower': 'n'}, defaults={'runs': (0., 200.), 'tall': 8.0, 'tower': .38}, band=True)
def wall(p, img, cam, a, t):
    """Slabs of concrete side by side, each a touch its own grey; wire along the top, lamp poles, one watchtower."""
    pc = a['piece']
    A, B_ = np.array(pc.mid[:2], float), np.array(a['runs'][:2], float)
    way = B_ - A
    L = float(np.linalg.norm(way))
    e = way / L
    H = a['tall']
    n = int(L / 2.4)
    r = random.Random(int(a.get('seed', 0)) + 9)
    slabs = [(i, A + e * L * i / n, A + e * L * (i + 1) / n, r.uniform(.95, 1.05), r.uniform(-.05, .05)) for i in range(n)]
    poles = [(A + e * L * f, None) for f in (.05, .17, .30, .47, .66, .86)]
    for q, _ in poles:                                                                           # behind it
        D = pc.cam_d(*q)
        if D > 5:
            c = haze((112, 112, 110), D)
            p.line([pc.P(q[0], H - .5, q[1]), pc.P(q[0], H + 6.5, q[1])], mix(c, ink(D), .3), 1.5)
            p.line([pc.P(q[0] - .9, H + 6.5, q[1]), pc.P(q[0] + .9, H + 6.5, q[1])], mix(c, ink(D), .3), 2.2)
    tw = A + e * L * a['tower']
    D = pc.cam_d(*tw)
    if D > 5:                                                                                    # the watchtower: a round shaft, a wider cabin with a dark band of glass, a flat lid
        ux, ud = pc._r
        at = lambda u, z: (tw[0] + u * ux, z, tw[1] + u * ud)                                     # noqa: E731
        c, ln = haze((168, 166, 158), D), ink(D)
        for q, col in (([(-1.5, 0), (1.5, 0), (1.5, H + 5), (-1.5, H + 5)], c), ([(-1.5, H + 5), (1.5, H + 5), (2.5, H + 6.4), (-2.5, H + 6.4)], dk(c, .86)), ([(-2.5, H + 6.4), (2.5, H + 6.4), (2.5, H + 9.4), (-2.5, H + 9.4)], c),
                       ([(-2.5, H + 7.3), (2.5, H + 7.3), (2.5, H + 8.7), (-2.5, H + 8.7)], haze((66, 78, 84), D)), ([(-2.9, H + 9.4), (2.9, H + 9.4), (2.7, H + 10.1), (-2.7, H + 10.1)], dk(c, .8))):
            p.poly(pc.poly3([at(*v) for v in q]), col, ln, 1.)
        for u in (-1.2, 0, 1.2):
            p.line([pc.P(*at(u, H + 7.3)), pc.P(*at(u, H + 8.7))], ln, .8)
        p.line([pc.P(*at(1.6, H + 10.1)), pc.P(*at(1.6, H + 13.5))], ln, .9)
    for i, u, v, k, dz in sorted(slabs, key=lambda q: -pc.cam_d(*((q[1] + q[2]) / 2))):
        D = pc.cam_d(*((u + v) / 2))
        if D < 3:
            continue
        c, ln = haze(dk(CONCRETE, k), D), ink(D)
        q = pc.poly3([(u[0], -1, u[1]), (v[0], -1, v[1]), (v[0], H + dz, v[1]), (u[0], H + dz, u[1])])
        if q:
            p.poly(q, c, ln, .9 if D < 170 else .6)
            foot = pc.poly3([(u[0], -1, u[1]), (v[0], -1, v[1]), (v[0], .9, v[1]), (u[0], .9, u[1])])
            p.poly(foot, dk(c, .90), None)
            if D < 170 and i % 3 == 1:                                                           # the lifting holes
                m = (u + v) / 2
                p.line([pc.P(m[0], H * .80, m[1]), pc.P(m[0], H * .80 - .45, m[1])], dk(c, .6), 1.6)
    top = []
    for i in range(int(L / 1.1)):                                                                # wire: one loose coil
        q = A + e * (i * 1.1)
        top.append((q[0], H + .15 + (.85 if i % 2 else 0) + .1 * math.sin(i * 1.7), q[1]))
    top = [q for q in top if pc.cam_d(q[0], q[2]) > 5]
    for i in range(0, len(top) - 1, 12):
        D = pc.cam_d(top[i][0], top[i][2])
        if D < 200:
            p.line([pc.P(*q) for q in top[i:i + 13]], mix(ink(D), haze(CONCRETE, D), .25), .7)


# ================================================================================================ scrub and stones
def _bush(p, pc, x, d, w, seed):
    D = pc.cam_d(x, d)
    if D < .35:
        return
    r = random.Random(int(seed) * 71 + 5)
    ux, ud = pc._r
    at = lambda u, z: (x + u * ux, z, d + u * ud)                                                 # noqa: E731
    h = w * r.uniform(.40, .58)
    c = haze(r.choice(BUSH), D)
    lw = 1. if D < 9 else .8
    k0 = 9 if D > 14 else 15
    tips, pts = [], [(-w * .30, 0)]
    for i in range(k0):                                                                          # a tangle of dry stalks: uneven tips fanning out, shallow gaps between them
        g = math.pi * (i + .5) / k0 + r.uniform(-.07, .07)
        q = r.uniform(.78, 1.12)
        tips.append((-w / 2 * math.cos(g) * q, h * math.sin(g) ** .6 * q))
        g2 = math.pi * (i + 1) / k0
        pts += [tips[-1]] + ([(-w / 2 * math.cos(g2) * .80, h * math.sin(g2) ** .6 * .80)] if i < k0 - 1 else [])
    pts.append((w * .30, 0))
    q = pc.poly3([at(*v) for v in pts])
    if not q:
        return
    sh = pc.poly3([(x + w * .52 * math.cos(g) + w * .08, 0, d + w * .14 * math.sin(g)) for g in np.linspace(0, 2 * math.pi, 16, endpoint=False)])
    if sh:
        p.poly(sh, haze(dk(DUST, .82), D), None)
    p.poly(q, c, ink(D) if D > 40 else mix(INK, c, .30), lw * .85)
    if D < 30:
        for i, e in enumerate(tips):                                                             # the stalks themselves
            if D < 12 or i % 2:
                p.line([pc.P(*at(e[0] * .30, 0)), pc.P(*at(e[0] * .62, e[1] * .52)), pc.P(*at(e[0] * .93, e[1] * .93))], dk(c, .72), .7)


def _stone(p, pc, x, d, w, r):
    D = pc.cam_d(x, d)
    if D < .35 or D > 45:
        return
    ux, ud = pc._r
    h, c = w * r.uniform(.45, .7), haze(r.choice(STONE), D)
    pts = [(w / 2 * math.cos(g) * r.uniform(.85, 1.1), max(0, h * math.sin(g) * r.uniform(.85, 1.1))) for g in np.linspace(0, math.pi, 7)]
    sh = pc.poly3([(x + w * .62 * math.cos(g) + w * .12, 0, d + w * .2 * math.sin(g)) for g in np.linspace(0, 2 * math.pi, 12, endpoint=False)])
    if sh:
        p.poly(sh, haze(dk(DUST, .82), D), None)
    q = pc.poly3([(x + u * ux, z, d + u * ud) for u, z in pts])
    if q:
        p.poly(q, c, INK if D < 25 else ink(D), .8)


@piece('scrub', (1., .4, .5))
def scrub(p, img, cam, a, t):
    pc = a['piece']
    _bush(p, pc, pc.mid[0], pc.mid[1], pc.real[0], a.get('seed', 0))


@piece('scatter', (1, 1, .5), params={'across': 'n', 'along': 'n', 'n': 'n'}, defaults={'across': 12, 'along': 20, 'n': 16}, band=True)
def scatter(p, img, cam, a, t):
    """Bushes and stones over a stretch of ground, thicker further off, never on the track."""
    pc = a['piece']
    r = random.Random(int(a.get('seed', 0)) * 13 + 1)
    out = []
    for i in range(int(a['n'])):
        x, d = pc.mid[0] + a['across'] * r.uniform(-.5, .5), pc.mid[1] + a['along'] * r.uniform(-.5, .5)
        out.append((x, d, r.random(), r.uniform(.45, 1.35), i, random.Random(i * 7 + 1)))
    for x, d, u, w, i, rr in sorted(out, key=lambda q: -pc.cam_d(q[0], q[1])):
        if on_track(x, d, w / 2 + .1):
            continue
        if u < .62:
            _bush(p, pc, x, d, w, i + int(a.get('seed', 0)) * 50)
        else:
            _stone(p, pc, x, d, .10 + .16 * rr.random(), rr)


# ================================================================================================ dust on the wind
DUST_C = ((226, 206, 168), (238, 222, 190), (206, 182, 142))


def _ribbon(pc, pts, ws, ux, ud):
    """A flat strip along pts (metres along the wind, metres up), ws thick, no pen line: [(x, d) its foot on the plan, points] -> the picture's points."""
    (x, d), P = pts
    P, ws = np.asarray(P, float), np.asarray(ws, float)
    g = np.gradient(P, axis=0)
    n = np.c_[-g[:, 1], g[:, 0]] / (np.hypot(*g.T) + 1e-9)[:, None] * ws[:, None] / 2
    return pc.poly3([(x + ux * q, max(.005, z), d + ud * q) for q, z in np.vstack([P + n, (P - n)[::-1]])])


@piece('gaza dust', (1, 1, 1), params={'across': 'n', 'along': 'n', 'n': 'n', 'wind': 'n'}, defaults={'across': 20, 'along': 24, 'n': 7, 'wind': 1.3}, band=True)
def dust(p, img, cam, a, t):
    """Dust lifted off the ground by the wind: long thin streaks lying along the sand, the front one rolling over into a loose curl; they swell, run on and thin to nothing. Pale and flat, close to the sand's own
    colour, twelve drawings a second. (First drawn as rows of lumps: it read as stones.)"""
    pc = a['piece']
    ux, ud = pc._r
    T, S = math.floor((t or 0) * 12) / 12, int(a.get('seed', 0))
    out = []
    for i in range(int(a['n'])):
        r = random.Random(S * 101 + i * 17 + 3)
        life, lag = r.uniform(3.2, 5.2), r.uniform(0, 6)
        lap = math.floor((T + lag) / life)
        u = (T + lag) / life - lap                                                              # how far through its life; each time it comes back somewhere else
        q = random.Random(S * 101 + i * 17 + 3 + 1009 * lap)
        x, d = pc.mid[0] + a['across'] * q.uniform(-.5, .5) + a['wind'] * life * (u - .5), pc.mid[1] + a['along'] * q.uniform(-.5, .5)
        out.append((x, d, u, q.uniform(.75, 1.35), q.random() * 6.3, q.random() < .62))
    for x, d, u, size, off, curls in sorted(out, key=lambda v: -pc.cam_d(v[0], v[1])):
        D = pc.cam_d(x, d)
        if D < 5:
            continue
        g = math.sin(math.pi * min(1., max(0., u))) ** .8                                       # swelling, then thinning
        if g < .05:
            continue
        for j, (back, up, long_, thick, col) in enumerate(((.9, .02, 2.6, .10, 2), (.35, .09, 2.1, .085, 1), (0., .17, 1.7, .07, 0))):
            v = np.linspace(0, 1, 26)
            P = np.c_[(v - 1) * long_ * size * (.55 + .45 * g) - back * size, up * size + .035 * size * np.sin(v * 5.2 + off + j * 2 - T * 2.4) * (.3 + v)]
            w = thick * size * g * np.sin(np.pi * np.clip(v, .001, .999)) ** .7 * (1 + .22 * np.sin(v * 11 + off + j - T * 3))
            if j == 2 and curls:                                                                # the front streak goes over into a curl, tightening
                e = np.linspace(-math.pi / 2, -math.pi / 2 + 2 * math.pi * (.45 + .75 * min(1., u * 1.6)), 34)
                rr = np.linspace(.17, .055, 34) * size * (.5 + .5 * g) * (1 + .10 * np.sin(np.linspace(0, 9, 34) + off))
                C = np.c_[rr * np.cos(e), P[-1, 1] + rr[0] + rr * np.sin(e)]
                P = np.vstack([P[:-1], C + [P[-1, 0], 0]])
                w = np.r_[thick * size * g * np.sin(np.pi / 2 * v[:-1]) ** .7, thick * size * g * np.linspace(1., .10, 34) * 1.15]
            q = _ribbon(pc, ((x, d), P), w, ux, ud)
            if q:
                p.poly(q, haze(DUST_C[col], D * .8), None)


@piece('gaza whirl', (2, 1, 6), params={'rise': 'n', 'drift': 'n'}, defaults={'rise': 5., 'drift': .35}, band=True)
def whirl(p, img, cam, a, t):
    """A dust devil a way off: one thin leaning funnel of dust, narrow at the foot, wider and fainter going up until it is the sky's own colour, with pale bands winding round it as it turns; a low skirt of dust
    at its foot. Flat, no line. It wanders along the ground. (First drawn as piled lumps: it read as a stack of stones.)"""
    pc = a['piece']
    ux, ud = pc._r
    T, S = math.floor((t or 0) * 12) / 12, int(a.get('seed', 0)) * 2.7
    x0, d0 = pc.mid[0] + a['drift'] * T + .3 * math.sin(T * .7 + S), pc.mid[1]
    D = pc.cam_d(x0, d0)
    if D < 6:
        return
    H = a['rise'] * (1 + .05 * math.sin(T * .9 + S))
    way = lambda v: H * (.13 * v ** 1.5 + .05 * v * np.sin(3.4 * v - T * 1.7 + S))              # noqa: E731
    rad = lambda v: a['rise'] * (.020 + .10 * v ** 1.3)                                         # noqa: E731
    sky = mix(SKY, LOW, .55)
    tone = lambda c, v: mix(haze(c, D * .8), sky, float(np.clip(.18 + .86 * v ** .9, 0, 1)))    # noqa: E731
    put = lambda P, c: (lambda q: q and p.poly(q, c, None))(pc.poly3([(x0 + ux * q, max(.005, z), d0 + ud * q) for q, z in P]))      # noqa: E731
    for k, (w, h, col) in enumerate(((1.5, .34, 2), (1.0, .24, 0))):                            # its skirt
        put([(w * .5 * math.cos(g) * (1 + .16 * math.sin(3 * g + T * 4 + k)), .10 + h * .5 * math.sin(g) * (1 + .2 * math.cos(2 * g - T * 5 + k))) for g in np.linspace(0, 2 * math.pi, 26, endpoint=False)], tone(DUST_C[col], 0.))
    n, up = 15, .80
    for k in range(5):                                                                          # its top is no edge at all: torn streaks going off down the wind, almost the sky's own colour
        v = np.linspace(0, 1, 16)
        z0, l = H * (up - .10 + .055 * k), a['rise'] * (.30 + .10 * math.sin(k * 2.1 + S))
        P = np.c_[way(up) + (k - 2) * rad(up) * .30 + v * l - .1 * l, z0 + .10 * l * np.sin(v * 3 + k - T * 1.6) + .22 * l * v]
        w = a['rise'] * .050 * np.sin(np.pi * v ** .6) ** .8
        put(np.vstack([P + np.c_[0 * w, w / 2], (P - np.c_[0 * w, w / 2])[::-1]]), tone(DUST_C[2 if k % 2 else 1], .62 + .05 * k))
    for i in range(n):                                                                          # the funnel, foot to top: each length a little nearer the sky's colour
        v = up * np.linspace(i / n, min(1., (i + 1.15) / n), 9)
        edge = lambda sg: np.c_[way(v) + sg * rad(v) * (1 + .20 * np.sin(v * 17 + sg * 1.3 - T * 6 + S)), v * H]      # noqa: B023,E731
        q = np.vstack([edge(-1), edge(1)[::-1]])
        if i > n - 5:                                                                           # torn along its upper edge
            e = np.linspace(-1, 1, 11)
            q = np.vstack([edge(-1), np.c_[way(v[-1]) + e * rad(v[-1]), v[-1] * H + H * .030 * (i - n + 5) / 4 * np.sin(e * 9 + i * 2 + T * 3)], edge(1)[::-1]])
        put(q, tone(DUST_C[2], float(v[0]) * 1.12))
    for i in range(6):                                                                          # pale bands winding up round it, on the side towards us
        v0 = ((i + T * .55) / 6.) % 1.
        if v0 > .62 or v0 < .03:
            continue
        s_ = np.linspace(-1, 1, 16)
        vv = v0 + .055 * (s_ + 1) * (.6 + v0)
        P = np.c_[way(vv) + rad(vv) * .92 * s_, vv * H - .05 * H * (.3 + v0) * (1 - s_ ** 2)]
        w = .017 * H * (.45 + v0) * np.sqrt(np.clip(1 - s_ ** 2, 0, 1))
        put(np.vstack([P + np.c_[0 * w, w], (P - np.c_[0 * w, w])[::-1]]), tone(DUST_C[0], float(v0)))


# ================================================================================================ the missile strike
# Drawn from references/keyboard-karen/strike (AP, Gaza City, 1 June 2025; EPA): a fireball of a few big lumps, pale in the middle and dark red at the rims, gone in a second or so; black smoke boiling out of its foot, rolling up into a head,
# greyer the higher and older it is; then the black column goes on, with flame at its foot. Played straight.
LANDS = .5                                               # s from its first sight to the hit
FIRE = ((248, 214, 118), (240, 164, 62), (214, 92, 38), (150, 52, 34))
BLACK = ((44, 41, 43), (60, 56, 58), (73, 69, 70))


def _strike_lumps(seed, q):
    """[(x, z, width, colour, how old)] of the cloud q seconds after the hit, metres from the foot."""
    fire, dark = [], []
    r = random.Random(seed * 53 + 11)
    for i in range(17):                                                                          # the fireball: thrown out at once, slowing, then lifting as it goes dark
        g, far = r.uniform(-.1, 1.1) * math.pi, math.sqrt(r.random())
        size, hot, off = r.uniform(8.5, 14.5) * (1.12 - .45 * far), r.uniform(.8, 1.25) * (.62 - .34 * far), r.random() * 9
        go = 1 - math.exp(-q * 6.5)
        x, z = 13. * far * math.cos(g) * go, 9 + 14. * far * math.sin(g) * go + 9. * q * (1 - .35 * far)
        k = q / hot
        c = FIRE[0] if k < .8 else FIRE[1] if k < 1.5 else FIRE[2] if k < 2.2 else FIRE[3] if k < 2.8 else None
        if c:
            fire.append((x, z, size * (.30 + .70 * go) * (1 if k < 2.2 else .82), c, off, k))
        else:
            dark.append((x + .30 * (q - 2.8 * hot) * 4, z, size * 1.05, q - .2, off))
    n = int(min(q, 60.) / .11)
    for i in range(max(0, n - 170), n + 1):                                                      # and the smoke, fed from its foot for as long as it burns
        s = random.Random(seed * 97 + i * 13 + 5)
        a = q - .10 - i * .11
        if a <= 0:
            continue
        push = 1.25 if i < 12 else 1.                                                            # the first of it was thrown up by the blast
        z = 5 + push * (40 * (1 - math.exp(-a / 2.6)) + 1.9 * a) * s.uniform(.82, 1.12)
        x = s.uniform(-1, 1) * (3.2 + .16 * z) + .36 * max(0., z - 8) * (.35 + .010 * z)
        dark.append((x, z, (6.2 + 9.5 * (1 - math.exp(-a / 2.4)) + .35 * a) * s.uniform(.78, 1.2), a, s.random() * 9))
    return fire, dark


@piece('gaza strike', (30, 1, 70), params={'age': 'n'}, defaults={'age': 0.}, band=True)
def strike(p, img, cam, a, t):
    """The missile, its fireball, the black smoke and the flame that stays."""
    age = math.floor(float(a['age']) * 12 + 1e-6) / 12
    if age <= 0:
        return
    pc = a['piece']
    x0, d0 = pc.mid[0], pc.mid[1]
    D = pc.cam_d(x0, d0)
    if D < 5:
        return
    ux, ud = pc._r
    at = lambda u, z: (x0 + u * ux, max(-1., z), d0 + u * ud)                                     # noqa: E731
    seed, ln = int(a.get('seed', 0)), ink(D * .5)

    def lump(x, z, w, off, col, line=None, turn=0.):
        ring = [(x + w * .5 * math.cos(g) * (1 + .10 * math.sin(3 * g + off)), z + w * .45 * math.sin(g) * (1 + .10 * math.cos(4 * g + off))) for g in np.linspace(turn, turn + 2 * math.pi, 44, endpoint=False)]
        q = pc.poly3([at(*v) for v in ring])
        if q:
            p.poly(q, col, line, .9)
    if age < LANDS:                                                                              # down out of the sky on one straight line, nose first
        u = age / LANDS
        way = np.array([-.42, -1.]) / math.hypot(.42, 1.)
        nose = np.array([0., 10.]) - way * (1 - u) * 92.
        nrm = np.array([-way[1], way[0]])
        for j in range(9):                                                                       # its thin trail, widening and paling behind it
            q = nose - way * (6.5 + j * 5.2)
            lump(q[0], q[1], 1.3 + .22 * j, j * 1.7, mix((150, 148, 146), mix(SKY, LOW, .4), .10 + .09 * j))
        P = lambda f, s: tuple(nose - way * f + nrm * s)                                         # noqa: E731
        lump(*(nose - way * 6.2), 2.0, 1., FIRE[1])
        for ring, c in (([P(0, 0), P(1.1, .48), P(5.6, .48), P(5.6, -.48), P(1.1, -.48)], (74, 78, 80)), ([P(4.3, .48), P(6.0, 1.35), P(6.0, .48)], (52, 54, 56)), ([P(4.3, -.48), P(6.0, -1.35), P(6.0, -.48)], (52, 54, 56))):
            q = pc.poly3([at(*v) for v in ring])
            if q:
                p.poly(q, c, ln, .8)
        return
    q = age - LANDS + 1 / 24.
    fire, dark = _strike_lumps(seed, q)
    sky = mix(SKY, LOW, .4)
    fade = lambda z, old: min(.80, .04 + .62 * min(1., max(0., z - 26) / 70) ** 1.3 + .016 * max(0., old - 3))      # noqa: E731
    order = sorted(dark, key=lambda v: -v[1])                                                    # the high, old smoke behind, the fresh black in front
    for x, z, w, old, off in order:
        lump(x, z, w * 1.10, off, haze(mix(BLACK[0], sky, fade(z, old)), D * .22))
    for x, z, w, old, off in order:                                                              # the lit side of each roll: two flat greys, no line between them
        lump(x - .13 * w, z + .10 * w, w * .74, off + 1, haze(mix(BLACK[1], sky, fade(z, old)), D * .22))
    for i, (x, z, w, old, off) in enumerate(order):
        if i % 2 == 0:
            lump(x - .20 * w, z + .17 * w, w * .46, off + 2, haze(mix(BLACK[2], sky, fade(z, old)), D * .22))
    if q > .55:                                                                                  # the flame that stays at its foot: a few tongues, each its own height and pace, a new drawing eight times a second
        grow, T = min(1., (q - .55) / .9), math.floor(q * 8) / 8
        for layer, (c, k) in enumerate(((FIRE[2], 1.), (FIRE[1], .66), (FIRE[0], .36))):
            for i in range(6):
                r = random.Random(seed * 29 + i)
                u, tall, wide = -7. + 2.7 * i + r.uniform(-.9, .9), r.uniform(6.5, 13.) * (1 - .13 * abs(i - 2.6)), r.uniform(1.9, 3.1)
                h = tall * grow * k * (.80 + .20 * math.sin(T * r.uniform(5, 9) + i * 2.1) + .10 * math.sin(T * 13 + i))
                sway = .9 * math.sin(T * r.uniform(3, 6) + i) + .10 * h
                v = np.linspace(0, 1, 9)
                half = wide * (.55 + .45 * k) * grow * (1 - v) ** .75 * (.62 + .55 * np.sin(np.pi * np.minimum(1, v * 1.5)))
                mid = u + sway * v ** 1.6 + .22 * wide * np.sin(v * 6 + T * 7 + i)
                f = pc.poly3([at(m - s, 10. + h * z) for m, s, z in zip(mid, half, v)] + [at(m + s, 10. + h * z) for m, s, z in list(zip(mid, half, v))[::-1]])
                if f:
                    p.poly(f, c, None)
    if q > .2:                                                                                   # what is left of the block it hit, scorched, its windows alight
        r = random.Random(seed * 61)
        top = [(-10.5, 11.5), (-9.2, 14.8), (-7.6, 14.1), (-6.9, 11.8), (-4.4, 11.2), (-3.2, 12.9), (-1.6, 10.6), (1.2, 10.1), (2.6, 11.7), (4.4, 10.8), (6., 13.4), (7.3, 16.6), (8.8, 16.1), (9.6, 12.2)]
        c = haze((104, 94, 84), D * .4)
        p.poly(pc.poly3([at(*v) for v in [(-10.8, -1)] + top + [(10., -1)]]), c, ln, .9)
        for u, z in ((-9., 11.), (-5.6, 8.6), (-1., 7.6), (3.4, 8.4), (7.6, 12.4), (7.4, 8.4)):
            hot = q > .8 and math.sin(math.floor(q * 8) * .9 + u * 3) > -.55
            p.poly(pc.poly3([at(u - .7, z), at(u + .7, z), at(u + .7, z + 1.7), at(u - .7, z + 1.7)]), (FIRE[1] if u < 0 else FIRE[2]) if hot else dk(c, .45), None)
    for x, z, w, c, off, k in sorted(fire, key=lambda v: -v[5]):                                 # hottest in front
        lump(x, z, w * 1.14, off, FIRE[3] if k > 1.5 else FIRE[2])
    for x, z, w, c, off, k in sorted(fire, key=lambda v: -v[5]):
        lump(x, z, w, off, c)
        if k < 1.5:
            lump(x - .06 * w, z + .05 * w, w * .60, off + 1, FIRE[0] if k > .8 else (252, 232, 168))
    for i in range(24):                                                                          # what it throws: bits of the building, each falling by its own weight, behind the wall for good
        r = random.Random(seed * 41 + i)
        vx, vz, size = r.uniform(-19, 19), r.uniform(8, 21), r.uniform(.28, .75)
        z = 12 + vz * q - 4.9 * q * q
        if z > 4 and q > .12:
            g = r.random() * 6 + q * r.uniform(-7, 7)
            u = vx * q
            f = pc.poly3([at(u + size * math.cos(g + h) * k, z + size * math.sin(g + h) * k) for h, k in ((0, 1.3), (1.2, .7), (2.3, .8), (3.5, 1.1), (4.9, .5))])
            if f:
                p.poly(f, haze((70, 64, 60), D * .3), None)
