#!/usr/bin/env python3
"""MAP  An American suburb's houses and a big luxury four by four (Keyboard Karen, 29 Dec). Flat shapes at their real size on the street kit's plan, true from any camera.

A STREET OF THEM (under `## plan`):
  street: x -22 to 22, z 0 to 30, depth -120 to 120, road -4.2 4.2, ground suburb, markings none      the road, kerbs, verge, path and lawns (source/places_street.py)
  suburb homes: at 13.2 0, depth 0, faces left, wide 170, deep 18      a row of detached houses each with its own shape, colour, garage and drive; its front edge is the kerb
  big car: at 0 0, depth 12, faces away      `faces` is the way its front points; colour C. No badge, no name, blank plates; its glass is dark, so nobody can be made out inside
      it drives: `rolls: the car from X D to X D, from TIME by TIME` in the film's plan

Map: houses 30 | car 150
"""
import math
import random

from body import INK
from places_furniture import DT, LW, Fr, lt, piece
from places_street import CURTAINS, _pane, _seen_as
from setparts import dk

SIDING = ((186, 200, 208), (236, 226, 204), (176, 96, 78), (190, 202, 176), (232, 232, 226), (206, 186, 156), (150, 170, 186))
ROOFS = ((104, 100, 106), (122, 108, 98), (92, 98, 108))
TRIM = (248, 246, 238)
SHUT = ((58, 76, 98), (74, 94, 78), (120, 52, 50), (62, 62, 68))
DRIVE = (206, 202, 192)
BUSH = ((98, 138, 86), (118, 154, 96), (84, 122, 84))
SMALL = 30                       # dots to a metre: under this a house keeps its shapes and loses its small lines


@piece('suburb homes', (68., 18., 8.8), {'lot': 'n', 'flag': 'n'}, {'lot': 17., 'flag': -1.})
def suburb_homes(p, img, cam, a, t):
    """A row of detached houses: a gabled front over the garage, a porch, shutters, a drive to the kerb and a mailbox."""
    F = Fr(a, p)
    n = max(1, round(F.w / a['lot']))
    w = F.w / n
    seed = int(a.get('seed', 0))
    for i in sorted(range(n), key=lambda i: -abs(-F.w / 2 + (i + .5) * w - F.lens[0])):
        _home(F, -F.w / 2 + i * w, w, i, random.Random(seed * 71 + i * 13 + 5), i == int(a['flag']))


def _home(F, u, w, i, r, flag):
    kerb = -F.d / 2
    if max(F.near(q, v, 0) for q in (u, u + w) for v in (kerb, F.d / 2)) < .3:                # behind the lens
        return
    mir = i % 2 == 1
    X = (lambda q: u + w - q) if mir else (lambda q: u + q)                                   # q: metres from the garage's side of the lot
    wall, gar, back = kerb + 10.4, kerb + 8.4, kerb + 17.6
    h0, h1, g0, g1 = 1.6, 14.6, 1.6, 7.8                                                      # the house, and its garage wing
    c = SIDING[(i * 3 + r.randrange(2)) % len(SIDING)]
    wing = c if r.random() < .5 else SIDING[(i * 3 + 4) % len(SIDING)]
    roof, shut = r.choice(ROOFS), r.choice(SHUT)
    eave, ridge, peak = 5.3, 8.4, 7.9
    small = _seen_as(F, u, w, wall) < SMALL
    ln = DT if small else LW
    mid = (wall + back) / 2

    def quad(q0, q1, z0, z1, col, lw=DT, line=INK, v=wall):
        F.poly([(X(q0), v, z0), (X(q1), v, z0), (X(q1), v, z1), (X(q0), v, z1)], col, line, lw)

    def side(q, va, vb, za, zb, col, tip=None):                                               # a wall end on to the road, when the lens is on its side of it
        out = (1 if q > (h0 + h1) / 2 else -1) * (-1 if mir else 1)
        if (F.lens[0] - X(q)) * out > .01:
            F.poly([(X(q), va, za), (X(q), vb, za), (X(q), vb, zb)] + ([(X(q), (va + vb) / 2, tip)] if tip else []) + [(X(q), va, zb)], dk(col, .84), INK, ln)

    def window(q, z, ww=1.1, hh=1.45, v=wall):
        if not small:
            for s in (q - .38, q + ww + .02):
                quad(s, s + .36, z - .02, z + hh + .02, shut, .8, v=v)
        lo, hi = sorted((X(q), X(q + ww)))
        _pane(F, lambda s, z_: (s, v, z_), lo, hi, z, z + hh, r, small, r.choice(CURTAINS), 1)
    # its drive over the path, and a path to the door
    F.poly([(X(g0 + .3), gar, 0), (X(g1 - .3), gar, 0), (X(g1 - .1), kerb + .9, 0), (X(g1 + .7), kerb, 0), (X(g0 - .7), kerb, 0), (X(g0 + .1), kerb + .9, 0)], DRIVE, INK, DT)
    if not small:
        F.line([(X((g0 + g1) / 2), gar, 0), (X((g0 + g1) / 2), kerb + .5, 0)], dk(DRIVE, .84), .9)
    F.poly([(X(9.4), wall, 0), (X(10.5), wall, 0), (X(10.3), wall - 1.8, 0), (X(g1 - .3), gar - 1.2, 0), (X(g1 - .3), gar - .3, 0), (X(9.2), wall - 1.2, 0)], dk(DRIVE, .97), INK, DT)
    # the house: its ends, its long roof, its front
    for q in (h0, h1):
        side(q, wall, back, 0, eave, c, ridge)
    F.poly([(X(h0 - .3), wall - .35, eave - .1), (X(h1 + .3), wall - .35, eave - .1), (X(h1 + .3), mid, ridge), (X(h0 - .3), mid, ridge)], roof, INK, ln)
    quad(h0, h1, 0, eave, c, ln)
    if not small and F.lens[2] < 40:
        for z in (1.1, 2.2, 3.3, 4.4) if c != SIDING[2] else ():
            F.line([(X(g1), wall, z), (X(h1), wall, z)], dk(c, .88), .8)
    quad(h0, h1, eave - .22, eave, TRIM, .8)
    for q in (8.9, 11.0, 13.0):
        window(q, 3.35)
    window(12.0, .95, 1.6, 1.5)
    quad(9.4, 10.5, .15, 2.35, shut if r.random() < .6 else (150, 58, 50), DT)                # the front door under its porch
    if not small:
        quad(9.62, 10.28, 1.35, 2.15, (196, 214, 222), .8)
    pv = wall - 1.5
    F.poly([(X(8.7), pv, .16), (X(11.2), pv, .16), (X(11.2), wall, .16), (X(8.7), wall, .16)], DRIVE, INK, DT)
    quad(8.7, 11.2, 0, .16, dk(DRIVE, .86), DT, v=pv)
    F.poly([(X(8.5), pv - .15, 2.62), (X(11.4), pv - .15, 2.62), (X(11.4), wall, 3.1), (X(8.5), wall, 3.1)], roof, INK, DT)
    quad(8.5, 11.4, 2.46, 2.64, TRIM, DT, v=pv - .15)
    for q in (8.75, 10.98):
        quad(q, q + .18, .16, 2.46, TRIM, DT, v=pv)
    if flag:                                                                                  # a porch flag on a short pole
        fx, fz = X(11.08), 1.75
        out = -1.35
        F.line([(fx, pv, fz), (fx, pv + out, fz + 1.1)], INK, 3.4)
        F.line([(fx, pv, fz), (fx, pv + out, fz + 1.1)], (214, 196, 150), 1.6)
        A = lambda s, k: (fx + s, pv + out * (1 - .72 * k), fz + 1.1 - .80 * k - .9 * s * .16)                 # noqa: E731
        S = lambda s: (s * (-1 if mir else 1))                                                # noqa: E731
        for j in range(7):
            k0, k1 = j / 7, (j + 1) / 7
            F.poly([(fx + S(0), pv + out * (1 - .75 * k0), fz + 1.1 - .82 * k0), (fx + S(0), pv + out * (1 - .75 * k1), fz + 1.1 - .82 * k1), (fx + S(1.25), pv + out * (1 - .75 * k1), fz + .86 - .82 * k1), (fx + S(1.25), pv + out * (1 - .75 * k0), fz + .86 - .82 * k0)],
                   (188, 58, 56) if j % 2 == 0 else (246, 244, 236), None)
        F.poly([(fx, pv + out, fz + 1.1), (fx, pv + out * .68, fz + 1.1 - .35), (fx + S(.52), pv + out * .68, fz + 1.0 - .35), (fx + S(.52), pv + out, fz + 1.0)], (56, 74, 122), None)
        F.poly([(fx, pv + out, fz + 1.1), (fx, pv + out * .25, fz + 1.1 - .82), (fx + S(1.25), pv + out * .25, fz + .86 - .82), (fx + S(1.25), pv + out, fz + .86)], None, INK, DT)
    # the garage wing stands forward of it, its gable to the road
    gm = (g0 + g1) / 2
    for q in (g0, g1):
        out = (1 if q == g1 else -1) * (-1 if mir else 1)
        if (F.lens[0] - X(q)) * out > .01:
            F.poly([(X(q), gar, 0), (X(q), wall, 0), (X(q), wall, eave), (X(q), gar, eave)], dk(wing, .84), INK, ln)
        o = .3 if q == g1 else -.3
        if (F.lens[0] - X(q)) * out > -3:
            F.poly([(X(q + o), gar - .3, eave - .15), (X(gm), gar - .3, peak), (X(gm), wall + 2.4, peak), (X(q + o), wall, eave - .15)], roof if out * F.lens[0] > 0 else dk(roof, .92), INK, ln)
    F.poly([(X(g0), gar, 0), (X(g1), gar, 0), (X(g1), gar, eave), (X(gm), gar, peak - .28), (X(g0), gar, eave)], wing, INK, ln)
    F.poly([(X(g0 - .32), gar - .02, eave - .32), (X(g0 - .32), gar - .02, eave - .08), (X(gm), gar - .02, peak + .02), (X(g1 + .32), gar - .02, eave - .08), (X(g1 + .32), gar - .02, eave - .32), (X(gm), gar - .02, peak - .26)], TRIM, INK, DT)
    window(gm - 1.35, 3.35, 1.2, 1.45, gar)
    window(gm + .25, 3.35, 1.2, 1.45, gar)
    for q in (g0 + .45, gm + .15):                                                            # two garage doors, panelled
        quad(q, q + 2.5, 0, 2.3, TRIM, DT, v=gar - .01)
        if not small:
            for z in (.58, 1.15, 1.72):
                F.line([(X(q), gar - .01, z), (X(q + 2.5), gar - .01, z)], dk(TRIM, .74), .9)
            for k in range(4):
                quad(q + .16 + k * .58, q + .58 + k * .58, 1.84, 2.16, (120, 138, 150), .7, v=gar - .012)
    # shrubs against the walls
    for q, k in ((11.9, .55), (12.9, .7), (13.9, .55), (8.2, .5)):
        b = r.choice(BUSH)
        x, _, d = F.W(X(q), wall - .55, 0)                                                    # (a round thing is as wide from any side: laid flat on the wall they stood like cypresses down the street)
        cr = F.pc._r
        pts = [(x + s * cr[0], z, d + s * cr[1]) for s, z in [(k * math.cos(g) * (1 + .07 * abs(math.sin(4 * g))), max(0, k * .8 + k * .95 * math.sin(g) * (1 + .07 * abs(math.sin(4 * g))))) for g in [2 * math.pi * j / 26 for j in range(26)]]]
        q2 = F.pc.poly3(pts)
        if q2:
            F.p.poly(q2, b, INK, DT)
    # the mailbox at the kerb
    m = X(g1 + 1.5)
    if F.near(m, kerb + .5, 0) > .4:
        F.box((m - .05, m + .05, kerb + .55, kerb + .65, 0, 1.05), (120, 92, 70), DT, cut=0)
        F.box((m - .11, m + .11, kerb + .32, kerb + .82, 1.02, 1.26), (58, 62, 70), DT, cut=.004)
        F.poly([(m + .13, kerb + .55, 1.18), (m + .13, kerb + .62, 1.18), (m + .13, kerb + .62, 1.42), (m + .13, kerb + .44, 1.42), (m + .13, kerb + .44, 1.33), (m + .13, kerb + .55, 1.33)], (204, 62, 54), INK, .8)


# ================================================================================================ the big car
@piece('big car', (2.05, 5.05, 1.87), {'lights': 'n'}, {'lights': 0.})
def big_car(p, img, cam, a, t):
    """A tall, square luxury four by four from any side: floating dark roof line, slotted grille, slim lamps, upright tail lamps."""
    F = Fr(a, p)
    F.shadow(img, cam, .04, .22)
    c = a['colour'] or (66, 71, 84)
    w, L, H = F.w / 2, F.d / 2, F.h
    glass, dark, steel, pale = (44, 50, 62), (32, 34, 40), (168, 173, 180), (247, 246, 236)
    low = [(-L + .12, .30), (-L + .03, .52), (-L, .82), (-L + .04, 1.04), (-L + .24, 1.13), (-L + 1.42, 1.20), (L - .06, 1.16), (L, 1.02), (L - .01, .62), (L - .03, .42), (L - .14, .30)]
    top = [(-L + 1.36, 1.18), (-L + 2.14, H - .13), (-L + 2.42, H - .03), (L - 1.2, H), (L - .42, H - .05), (L - .30, H - .12), (L - .06, 1.15)]
    lu, lv, lz = F.lens

    def half(z):
        return w - .06 * max(0., (.52 - z) / .22) - .10 * max(0., (z - .98) / .2) ** 1.5

    def lean(z):
        return w - .12 - .20 * max(0., z - 1.15) / .7

    def skin(ring, wide, cols, closed=True):
        for j in range(len(ring) if closed else len(ring) - 1):
            (v0, z0), (v1, z1) = ring[j], ring[(j + 1) % len(ring)]
            if (lv - v0) * -(z1 - z0) + (lz - z0) * (v1 - v0) > 1e-6:
                yield j, [(-wide(z0), v0, z0), (wide(z0), v0, z0), (wide(z1), v1, z1), (-wide(z1), v1, z1)], cols[min(j, len(cols) - 1)]

    def on(ring, k, off):
        """(s, height) on the nose or the tail: how far along the car that height is."""
        q = sorted((z, v) for v, z in k)

        def at(s, z):
            for (z0, v0), (z1, v1) in zip(q, q[1:]):
                if z <= z1 or (z1, v1) == q[-1]:
                    return (s, v0 + (v1 - v0) * (z - z0) / (z1 - z0) + off, z)
        return at
    seen = [s for s in (-1, 1) if (lu - s * w) * s > 0]

    def flank(ring, wide, col, s, lw=LW, off=0.):
        F.poly([(s * (wide(z) + off), v, z) for v, z in ring], col, INK, lw)

    def pane(Q, col):
        """The glass in a screen: its four corners drawn in from the frame's."""
        (a0, a1, b1, b0) = Q
        def put(s, k):                                                                        # noqa: E306
            lo = [a0[i] + (a1[i] - a0[i]) * s for i in range(3)]
            hi = [b0[i] + (b1[i] - b0[i]) * s for i in range(3)]
            return tuple(lo[i] + (hi[i] - lo[i]) * k for i in range(3))
        F.poly([put(.06, .05), put(.94, .05), put(.93, .90), put(.07, .90)], col, INK, DT)
        F.poly([put(.16, .05), put(.27, .05), put(.45, .90), put(.36, .90)], lt(col, .16), None)     # a flat streak of sky: nobody can be made out behind it
        F.poly([put(.31, .05), put(.34, .05), put(.52, .90), put(.49, .90)], lt(col, .16), None)

    def cabin():
        for j, Q, col in skin(top, lean, (c, lt(c, .06), lt(c, .1), lt(c, .1), c, c), closed=False):
            F.poly(Q, col, INK, LW)
            if j == 0:
                pane(Q, glass)
            if j == 5:
                pane([Q[3], Q[2], Q[1], Q[0]], glass)
        for s in seen:
            flank(top, lean, dk(c, .9), s)
            for ring in ([(-L + 1.62, 1.22), (-L + 2.22, H - .20), (-L + 2.5, H - .14), (-L + 2.66, H - .14), (-L + 2.66, 1.22)], [(-L + 2.74, 1.22), (-L + 2.74, H - .14), (-L + 3.72, H - .13), (-L + 3.72, 1.22)], [(-L + 3.80, 1.22), (-L + 3.80, H - .13), (L - .50, H - .18), (L - .30, 1.22)]):
                flank(ring, lean, glass, s, DT, .004)

    def body():
        for j, Q, col in skin(low, half, (dk(c, .78), c, lt(c, .04), lt(c, .10), lt(c, .13), lt(c, .1), c, dk(c, .94), dk(c, .82), dk(c, .7), dark)):
            F.poly(Q, col, INK, LW if j in (2, 3, 6, 7) else DT)
        for s in seen:
            flank(low, half, dk(c, .86), s)
            at = lambda v, z, s=s: (s * (half(z) + .005), v, z)                               # noqa: E731
            for v in (-L + 1.62, -L + 2.70, -L + 3.76):
                F.line([at(v, .42), at(v, 1.16)], dk(c, .5), DT)
            for v in (-L + 2.36, -L + 3.44):
                F.rect(at, v, v + .24, .98, 1.02, dk(c, .5), .7)
            F.line([at(-L + .3, .46), at(L - .2, .46)], dk(c, .55), DT)
            F.rect(at, -L + 1.46, -L + 1.54, .58, 1.06, steel, .7)
        if lv < -L:                                                                           # the nose
            at = on(low, low[:4], -.006)
            F.poly([at(-.60, 1.02), at(.60, 1.02), at(.55, .80), at(-.55, .80)], dark, INK, DT)
            for z in (.855, .91, .965):
                F.line([at(-.55, z), at(.55, z)], (120, 126, 136), 1.6)
            for s in (-1, 1):
                F.poly([at(s * .64, 1.015), at(s * .97, 1.0), at(s * .985, .90), at(s * .90, .85), at(s * .66, .87)], dark, INK, DT)
                F.poly([at(s * .67, .985), at(s * .955, .975), at(s * .955, .915), at(s * .69, .90)], (255, 250, 214) if a['lights'] else pale, INK, .8)
            F.poly([at(-.86, .60), at(.86, .60), at(.80, .455), at(-.80, .455)], dark, INK, DT)
            F.poly([at(-.82, .545), at(.82, .545), at(.80, .515), at(-.80, .515)], steel, None)
            F.poly([at(-.60, .41), at(.60, .41), at(.50, .325), at(-.50, .325)], steel, INK, DT)
            F.poly([at(-.17, .745), at(.17, .745), at(.17, .645), at(-.17, .645)], (246, 246, 240), INK, DT)
        if lv > L:                                                                            # the tail
            at = on(low, low[7:], .006)
            F.poly([at(-.88, 1.015), at(.88, 1.015), at(.88, .925), at(-.88, .925)], dark, INK, DT)
            for s in (-1, 1):
                F.poly([at(s * .87, 1.015), at(s * .955, 1.01), at(s * .97, .66), at(s * .885, .66)], (206, 44, 44), INK, DT)
            F.poly([at(-.17, .87), at(.17, .87), at(.17, .765), at(-.17, .765)], (246, 246, 240), INK, DT)
            F.line([at(-.86, .69), at(.86, .69)], dk(c, .5), DT)
            F.line([at(-.95, .60), at(.95, .60)], dk(c, .5), DT)
            F.poly([at(-.62, .42), at(.62, .42), at(.55, .325), at(-.55, .325)], dark, INK, DT)

    def wheels(which):
        for s in which:
            for v in (-L + .90, L - 1.12):
                ring = lambda rr, o: [(s * (w - .03 + o), v + rr * math.cos(6.283 * i / 28), .39 + rr * math.sin(6.283 * i / 28)) for i in range(28)]      # noqa: E731
                F.hull(ring(.39, 0) + ring(.39, -.27), dark if s in seen else dk(dark, .85))
                if s in seen:
                    F.poly(ring(.29, .012), steel, INK, DT)
                    for k in range(5):
                        g = 6.283 * k / 5 + a.get('_spin', 0.) * .2
                        F.poly([(s * (w - .01), v + q * math.cos(g + e), .39 + q * math.sin(g + e)) for q, e in ((.07, -.5), (.26, -.32), (.26, .32), (.07, .5))], dark, None)
                    F.poly(ring(.06, .02), (120, 124, 132), INK, .8)

    def mirrors(which):
        for s in which:
            F.box((min(s * (w - .10), s * (w + .16)), max(s * (w - .10), s * (w + .16)), -L + 1.72, -L + 1.86, 1.17, 1.37), dk(c, .82), DT, cut=.004)
    away = [s for s in (-1, 1) if s not in seen]
    wheels(away)
    mirrors(away)
    for q in ((cabin, body) if lz < 1.17 else (body, cabin)):
        q()
    for s in seen:
        for v in (-L + .90, L - 1.12):
            F.poly([(s * (w + .004), v + .47 * math.cos(math.pi * i / 16), .36 + .48 * math.sin(math.pi * i / 16)) for i in range(17)], dk(c, .4), INK, DT)
    wheels(seen)
    mirrors(seen)
