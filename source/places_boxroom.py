#!/usr/bin/env python3
"""MAP  A box room at night, lit by its computer (The Patriots 2 built again, chat 2, 24 Dec 2026). Every piece is flat, in the plan's metres at its real size, true from any camera (places_furniture's Fr does the shapes).

  computer monitor: at X Z, depth D, faces left, lens 1      a flat screen on its foot; its front is the screen. lens 1: the camera is where the monitor is, so from behind it is not drawn
  keyboard: ...                                               with its mouse on the right (mouse 0: none); its front is the typist's side
  curry tub: ..., style foil | plastic, lid askew | off, stack 2, food 1       takeaway tubs with a smear left in them; sauce pot: ... a small round one
  lager can: ..., state upright | crushed | lying, colour R G B                      440 ml, no brand: a band and a stripe
        go 0.6, edge .25            it was knocked .6 s ago: it rocks, tips over to its left, rolls to the edge of the desk .25 m in front of it and drops (`changes: the can go 0 to 3, from T by T +3, evenly`)
  single bed: ..., colour (the duvet), second (the frame)     unmade; its front is the foot, the pillow at the far end
  cardboard box: ..., open 1                                  a brown box with its tape
  night behind: at X Z, depth D, left .16                      everything further from the lens than here sinks into the dark, .16 of it left
  screen light: at X Z, depth D, faces left, wide, high, spread .42, down .5, reach 1.4, layer front
        the whole picture goes near-black blue but for ONE hard-edged flat shape, the light thrown from the screen: at X Z, D is the middle of the screen, spread how fast it opens (metres a metre), reach how far it goes
Photos: references/patriots-2-new/ (bedroom-1, -2, takeaway-1, crushed-can-1, -2, cardboard-boxes-1).
"""
import math
import random

import numpy as np
from PIL import Image, ImageDraw

from body import INK
from places_furniture import DT, LW, Fr, lt, piece
from places_parts import kind
from setparts import dk, mix

DARK = ((7, 11, 27), (.085, .115, .19))         # the shadow of the room: a floor of near-black blue, and how much of each colour is left
LIT = ((16, 32, 70), (.50, .70, .80))           # inside the screen's light: everything in cool blue


def rod(F, a, b, r0, r1, col, cap=None, line=INK, lw=LW, n=20):
    """A round thing lying any way, from a to b (its ends: cap), one flat colour."""
    a, b = np.array(a, float), np.array(b, float)
    d = (b - a) / (np.linalg.norm(b - a) or 1.)
    s = np.cross(d, (0, 0, 1.) if abs(d[2]) < .9 else (0, 1., 0))
    s /= np.linalg.norm(s)
    w = np.cross(d, s)
    ring = lambda c, r: [tuple(c + r * (math.cos(k) * s + math.sin(k) * w)) for k in np.linspace(0, 2 * math.pi, n, endpoint=False)]       # noqa: E731
    A, B = ring(a, r0), ring(b, r1)
    F.hull(A + B, col, line, lw)
    if cap:
        L = np.array(F.lens)
        for c, R, out in ((a, A, -d), (b, B, d)):
            if (L - c) @ out > 0:
                F.poly(R, cap, line, lw)
    return A, B


def rounded(u0, u1, v0, v1, r, z, n=4):
    """A flat shape with round corners at height z, as points."""
    out = []
    for cu, cv, a0 in ((u1 - r, v1 - r, 0), (u0 + r, v1 - r, 90), (u0 + r, v0 + r, 180), (u1 - r, v0 + r, 270)):
        out += [(cu + r * math.cos(math.radians(a0 + 90 * i / n)), cv + r * math.sin(math.radians(a0 + 90 * i / n)), z) for i in range(n + 1)]
    return out


def blob(u, v, z, ru, rv, rnd, n=26, rough=.2):
    """A smear: a round shape with a few soft lobes."""
    ph = [(k, rnd.uniform(0, 6.3), rnd.uniform(.4, 1) * rough / k ** .5) for k in (2, 3, 5)]
    out = []
    for i in range(n):
        g = 2 * math.pi * i / n
        q = 1 + sum(e * math.sin(k * g + f) for k, f, e in ph)
        out.append((u + ru * q * math.cos(g), v + rv * q * math.sin(g), z))
    return out


# ================================================================================================ the computer
@piece('computer monitor', (.54, .18, .45), {'lens': 'n'}, {'lens': 0})
def computer_monitor(p, img, cam, a, t):
    """A flat screen on a foot; the front is the screen, a letter being written on it."""
    F = Fr(a, p)
    if a['lens'] and F.lens[1] > 0:                                                          # the camera sits where the screen is
        return
    c = a['colour'] or (52, 54, 62)
    w, h = F.w, F.h
    z0 = h - .33
    foot = (-.12, .12, -.09, .09, 0, .014)
    neck = (-.03, .03, .02, .05, .014, h - .12)
    b = (-w / 2, w / 2, -.02, .02, z0, h)

    def face():
        F.box(b, c)
        if F.seen(b, 'front'):
            at = F.on(b, 'front')
            F.rect(at, .014, w - .014, .024, .33 - .014, (226, 236, 246))
            F.rect(at, .014, w - .014, .33 - .046, .33 - .014, (92, 128, 176))
            r = random.Random(4)
            for i in range(7):
                F.rect(at, .05, .05 + (r.uniform(.3, .43) if i % 4 else .16), .245 - i * .029, .252 - i * .029, (104, 116, 134), line=None)
        if F.seen(b, 'back'):
            at = F.on(b, 'back')
            for i in range(5):
                F.line([at(w / 2 - .08, .07 + i * .014), at(w / 2 + .08, .07 + i * .014)], lt(c, .25), .9)
    F.parts([(foot, lambda: F.box(foot, c, DT)), (neck, lambda: F.box(neck, dk(c, .85), DT)), (b, face)])


@piece('keyboard', (.44, .135, .022), {'mouse': 'n'}, {'mouse': 1})
def keyboard(p, img, cam, a, t):
    """A plain keyboard with its rows of keys, and the mouse beside it."""
    F = Fr(a, p)
    c = a['colour'] or (62, 64, 72)
    b = (-F.w / 2, F.w / 2, -F.d / 2, F.d / 2, 0, F.h)
    F.box(b, c, DT)
    if F.seen(b, 'top'):
        at, k = F.on(b, 'top'), a['second'] or (112, 116, 126)
        for j, (s, n) in enumerate(((.018, 1), (.016, 13), (.012, 13), (.02, 13))):
            y0 = .014 + j * .029
            if n == 1:                                                                       # the space bar's row
                for s0, s1 in ((.014, .09), (.1, .27), (.28, .425)):
                    F.rect(at, s0, s1, y0, y0 + .021, k, .7)
                continue
            e = (F.w - .028) / n
            for i in range(n):
                F.rect(at, .014 + i * e, .014 + i * e + e - .005, y0, y0 + .021, k, .7)
    if a['mouse']:
        F.cushion((F.w / 2 + .07, F.w / 2 + .13, -.05, .055, 0, .034), c, .016, seam=False)
        F.line([(F.w / 2 + .1, -.02 + .05, .034), (F.w / 2 + .1, .05, .034)], dk(c, .5), .9)


# ================================================================================================ what is left of supper
@piece('curry tub', (.2, .145, .05), {'style': 's', 'lid': 's', 'stack': 'n', 'food': 'n'}, {'style': 'foil', 'lid': 'off', 'stack': 1, 'food': 1})
def curry_tub(p, img, cam, a, t):
    """A takeaway tub, empty but for the smear: foil with a crimped rim and a white card lid, or clear plastic."""
    F = Fr(a, p)
    r = random.Random(int(a.get('seed', 0)) * 5 + 2)
    how, w, d, h = a['style'], F.w / 2, F.d / 2, F.h
    sauce = a['second'] or r.choice(((206, 112, 44), (190, 90, 40), (214, 150, 58)))
    c = a['colour'] or ((190, 194, 200) if how == 'foil' else (214, 224, 226))
    for i in range(int(max(1, a['stack']))):
        z = i * h * .34
        g = (r.uniform(-.008, .008), r.uniform(-.006, .006)) if i else (0, 0)
        T = [(u + g[0], v + g[1], q) for u, v, q in rounded(-w, w, -d, d, .028, z + h)]
        if how == 'foil':                                                                    # a crimped rim: little teeth all the way round
            q = [np.array(T[k]) + (np.array(T[(k + 1) % len(T)]) - T[k]) * f for k in range(len(T)) for f in np.linspace(0, 1, max(2, int(math.dist(T[k], T[(k + 1) % len(T)]) / .006)), endpoint=False)]
            T = [(g[0] + (u - g[0]) * (1 + .022 * (-1) ** k), g[1] + (v - g[1]) * (1 + .03 * (-1) ** k), e) for k, (u, v, e) in enumerate(q)]
        Bt = [(u + g[0], v + g[1], q) for u, v, q in rounded(-w * .8, w * .8, -d * .76, d * .76, .02, z)]
        F.hull(T + Bt, dk(c, .9), INK, LW)
        if how == 'foil':                                                                    # the crimps down its sides
            for q0, q1 in list(zip([(u + g[0], v + g[1], q) for u, v, q in rounded(-w, w, -d, d, .028, z + h)], Bt))[::2]:
                m = (np.array(q0) + q1) / 2
                if (np.array(F.lens) - m)[:2] @ (m[:2] - np.array(g)) > 0:
                    F.line([tuple(np.array(q0) * .9 + np.array(q1) * .1), tuple(np.array(q0) * .2 + np.array(q1) * .8)], dk(c, .7), .8)
        if F.lens[2] > z + h:
            F.poly(T, lt(c, .35), INK, LW)
            F.poly([(u * .9 + g[0] * .1, v * .87 + g[1] * .1, q - .002) for u, v, q in T], dk(c, .8), INK, DT)
            if i == int(max(1, a['stack'])) - 1:
                F.poly([(u * .72, v * .66, q - .003) for u, v, q in T], dk(c, .92), INK, .8)
                if a['food']:
                    F.poly(blob(-w * .12, d * .06, z + h - .004, w * .52, d * .46, r), sauce, INK, .8)
                    F.poly(blob(w * .42, -d * .22, z + h - .004, w * .12, d * .15, r), sauce, INK, .7)
    if a['lid'] == 'askew':                                                                  # half on, one edge on the far rim, the near edge down on the table
        z = h * (.34 * (int(max(1, a['stack'])) - 1) + 1)
        k = math.radians(24)
        q = []
        for u, v, _ in rounded(-w * 1.02, w * 1.02, -d * 1.02, d * 1.02, .03, 0):
            x, y = u * math.cos(k) - v * math.sin(k) + w * .7, u * math.sin(k) + v * math.cos(k)
            q.append((x, y, max(.004, z + .006 - max(0., x - w * .55) * z / (w * 1.25))))
        F.poly(q, (240, 239, 232) if how == 'foil' else (228, 236, 238), INK, LW)
        F.poly([(u * .84 + w * .115, v * .84, s + .001) for u, v, s in q], None, (170, 172, 172), .8)


@piece('sauce pot', (.07, .07, .035))
def sauce_pot(p, img, cam, a, t):
    """A small round white tub with the last of the dip."""
    F = Fr(a, p)
    r, q = random.Random(int(a.get('seed', 0)) * 5 + 2), F.w / 2
    F.drum(0, 0, 0, F.h, q * .78, q, a['colour'] or (240, 238, 230), open_=(226, 214, 196))
    if F.lens[2] > F.h:
        F.poly(blob(q * .1, 0, F.h * .96, q * .62, q * .6, r), a['second'] or r.choice(((206, 112, 44), (150, 176, 96), (214, 150, 58))), INK, .8)


@piece('lager can', (.066, .066, .15), {'state': 's', 'go': 'n', 'edge': 'n'}, {'state': 'upright', 'go': 0, 'edge': .25})
def lager_can(p, img, cam, a, t):
    """A lager can, plain: silver ends, a colour, a pale band and a stripe. upright; crushed (squeezed in the middle, leaning); lying on its side along its front."""
    F = Fr(a, p)
    c, s = a['colour'] or (196, 158, 66), a['second'] or (238, 234, 220)
    go = float(a['go'] or 0)
    if go <= 0:
        return can(F, a['state'], c, s, random.Random(int(a.get('seed', 0)) + 3))
    tip, on, down = rolls_off(go, float(a['edge']))
    if down < -.75:
        return
    was = img.copy() if down else None
    leaning(F, c, s, tip, (0, -on, down))
    if down:                                                                                 # over the edge: the desk's top hides what has dropped below it, seen from beyond the desk; from this side nothing does
        if F.lens[1] > -float(a['edge']):
            y = _line_y(F, img, cam, float(a['edge']))
            img.paste(was.crop((0, y, *img.size)), (0, y))


ROCK, TIP, OFF = .35, .40, 1.05         # the can's own times: it rocks, tips over, rolls to the edge (seconds each)


def rolls_off(t, edge):
    """A knocked can t seconds on: (how far it has tipped, degrees; how far it has rolled, metres; how far below the desk). It rocks, goes over, rolls, slowing, to the edge, and drops by weight."""
    if t < ROCK:
        return 8 * math.sin(math.pi * 2 * t / ROCK) * (.6 + .4 * t / ROCK), 0., 0.
    t -= ROCK
    if t < TIP:
        return 90 * (t / TIP) ** 2.3, 0., 0.
    t -= TIP
    v = 1.6 * edge / OFF                                                                     # its speed at first; a third of it is left at the edge
    k = 2 * (v * OFF - edge) / OFF ** 2
    if t <= OFF:
        return 90., v * t - k * t * t / 2, 0.
    q = t - OFF
    return 90., edge + (v - k * OFF) * q, -9.81 * q * q / 2


def _line_y(F, img, cam, edge):
    """The desk's far edge under the can, in the picture's own rows."""
    q = F.two([(0, -edge, 0), (.05, -edge, 0), (0, -edge + .01, 0)])
    return int(cam.P(*q[0])[1])


def leaning(F, c, s, tip, at):
    """A can tipped `tip` degrees to its own left about the rim it stands on, then rolling away from its place (its stripe goes round with it)."""
    R, H, tin = .033, .15, (204, 208, 214)
    o, a = np.array(at, float), math.radians(abs(tip))
    g = 1. if tip >= 0 else -1.
    foot = o + (-g * R, 0, 0)
    ax = lambda q: tuple(foot + (g * (R * math.cos(a) - q * math.sin(a)), 0, q * math.cos(a) + R * math.sin(a)))          # noqa: E731
    rod(F, ax(0), ax(H), R * .8, R * .8, tin, dk(tin, .86))
    rod(F, ax(.009), ax(H - .012), R, R, c, tin)
    rod(F, ax(.05), ax(.104), R * 1.005, R * 1.005, s, None, INK, DT)
    k = -o[1] / R + math.radians(20)
    up = np.array([g * math.cos(a), 0, math.sin(a)])                                         # across the can, away from the floor
    e = []
    for x, q in ((.058, .45), (.096, .45), (.096, -.45), (.058, -.45)):
        e.append(tuple(np.array(ax(x)) + R * 1.01 * (math.sin(k + q) * up + np.array([0, math.cos(k + q), 0]))))
    m = np.array(ax(.077))
    n = math.sin(k) * up + np.array([0, math.cos(k), 0])
    if (np.array(F.lens) - m) @ n > 0:
        F.poly(e, dk(c, .8), INK, .8)


def can(F, state, c, s, r, at=(0, 0, 0), roll=0.):
    """One can drawn in a frame F at a place in it (also for one that rolls: roll, degrees round its own length)."""
    R, H, tin = .033, .15, (204, 208, 214)
    o = np.array(at, float)
    if state == 'lying':
        ax = lambda q: tuple(o + (q - H / 2, 0, R))                                          # noqa: E731
        rod(F, ax(0), ax(H), R * .8, R * .8, tin, dk(tin, .86))
        rod(F, ax(.009), ax(H - .012), R, R, c, tin)
        rod(F, ax(.05), ax(.1), R * 1.005, R * 1.005, s, None, INK, DT)
        k = math.radians(roll)
        q = [(x, -R * 1.01 * math.cos(k + g), R * 1.01 * math.sin(k + g)) for x, g in ((.055, .25), (.095, .25), (.095, -.25), (.055, -.25))]
        if q[0][1] < 0:
            F.poly([tuple(o + (x - H / 2, y, z + R)) for x, y, z in q], dk(c, .8), INK, .8)
        F.oval(lambda i, j: tuple(o + (H / 2 + .001, i, R + j)), 0, 0, R * .5, fill=dk(tin, .8), lw=.8) if F.lens[0] > o[0] + H / 2 else None
        return
    if state == 'crushed':                                                                   # rings squeezed and shoved sideways: the middle caves in, the top tips over
        Z = [(0, 0, 0, .82), (.008, 0, 0, 1), (.034, .001, 0, 1.0), (.052, .012, .004, .62), (.066, .017, .004, .70), (.082, .008, 0, 1.0), (.1, .004, 0, 1.0), (.106, .003, 0, .84)]
        tip = lambda z, k: z + k * .16                                                        # noqa: E731
        rings = []
        for z, du, dv, q in Z:
            rings.append([tuple(o + (du + R * q * math.cos(k) * (1.12 if q < .8 else 1), dv + R * q * math.sin(k) * (.8 if q < .8 else 1), max(0, tip(z, R * q * math.cos(k) * min(1, z / .08))))) for k in np.linspace(0, 2 * math.pi, 20, endpoint=False)])
        cols = [tin, c, c, dk(c, .82), dk(c, .9), c, tin]
        for lw in (LW * 2, 0):
            for A, B, q in zip(rings, rings[1:], cols):
                F.hull(A + B, INK if lw else q, INK if lw else None, lw)
        if F.lens[2] > .12:
            F.poly(rings[-1], dk(tin, .92), INK, DT)
            m = np.mean(rings[-1], 0)
            F.poly([tuple(m + (np.array(q) - m) * .34 + (.006, .006, .001)) for q in rings[-1]], (70, 74, 82), INK, .7)
        L = np.array(F.lens)[:2]
        g = math.atan2(L[1], L[0])
        for k0, z0, k1, z1 in ((-.7, .036, -.2, .058), (.1, .034, .3, .060), (.75, .038, .45, .056), (-.5, .062, -.75, .084), (.2, .066, .0, .086)):
            F.line([tuple(o + (.004 + R * .96 * math.cos(g + k0), R * .96 * math.sin(g + k0), z0)), tuple(o + (.014 + R * .72 * math.cos(g + k1), R * .72 * math.sin(g + k1), z1))], dk(c, .5), .9)
        return
    F.drum(o[0], o[1], o[2], o[2] + .008, R * .8, R * .98, tin, lw=DT)
    F.drum(o[0], o[1], o[2] + .138, o[2] + H, R * .98, R * .8, tin, top=dk(tin, .92))
    F.drum(o[0], o[1], o[2] + .007, o[2] + .14, R, R, c, lw=LW)
    F.drum(o[0], o[1], o[2] + .052, o[2] + .104, R, R, s, lw=DT)
    F.drum(o[0], o[1], o[2] + .071, o[2] + .085, R, R, dk(c, .8), lw=.8)
    if F.lens[2] > o[2] + H:
        F.drum(o[0], o[1], o[2] + .138, o[2] + H, R * .98, R * .8, tin, top=dk(tin, .92), lw=DT)
        F.oval(lambda i, j: (o[0] + i, o[1] + j, o[2] + H), .006, 0, R * .32, fill=(70, 74, 82), lw=.7)


# ================================================================================================ the room's own things
@piece('single bed', (.96, 1.95, .86))
def single_bed(p, img, cam, a, t):
    """A single bed nobody has made: a slatted wooden end, a mattress, a pillow with a dent, the duvet thrown back in folds. Its front is the foot."""
    F = Fr(a, p)
    F.shadow(img, cam)
    c, wd = a['colour'] or (92, 112, 148), a['second'] or (150, 108, 70)
    w, d = F.w / 2, F.d / 2
    r = random.Random(int(a.get('seed', 0)) + 9)
    items = []
    for q in (-1, 1):
        for v, h in ((-d + .03, .46), (d - .03, F.h)):
            b = (q * (w - .03) - .03, q * (w - .03) + .03, v - .03, v + .03, 0, h)
            items.append((b, lambda b=b: F.box(b, wd)))
        s = (min(q * (w - .05), q * (w - .02)), max(q * (w - .05), q * (w - .02)), -d + .06, d - .06, .2, .33)
        items.append((s, lambda s=s: F.box(s, dk(wd, .94))))
    for v, h, lo in ((-d + .03, .44, .22), (d - .03, F.h - .03, .4)):
        b = (-w + .06, w - .06, v - .014, v + .014, lo, h)
        items.append((b, lambda b=b: F.box(b, wd)))
    m = (-w + .03, w - .03, -d + .06, d - .06, .3, .48)
    items.append((m, lambda: F.cushion(m, (226, 222, 210), .05)))
    k = (-.3, .3, d - .5, d - .1, .48, .6)
    items.append((k, lambda: (F.cushion(k, (238, 236, 228), .055, seam=False), F.line([(-.12, d - .36, .6), (.02, d - .3, .6), (.14, d - .34, .6)], dk((238, 236, 228), .62), DT))))
    y1 = d - .62                                                                             # the duvet, from the foot to where it was thrown back
    b = (-w - .015, w + .015, -d + .05, y1, .3, .56)

    def duvet():
        def skirt(f):
            n = 15
            at = (lambda s, z: (-w - .02, y1 + (-d + .05 - y1) * s, z)) if f == 'left' else (lambda s, z: (w + .02, -d + .05 + (y1 + d - .05) * s, z))
            low = [.17 + .035 * math.sin(i * 1.7 + r.uniform(0, 2)) + r.uniform(-.02, .02) for i in range(n)]
            F.poly([at(0, .55), *[at(i / (n - 1), .555 + .012 * math.sin(i * 2.1)) for i in range(1, n - 1)], at(1, .55), *[at(i / (n - 1), low[i]) for i in range(n - 1, -1, -1)]], c)
            for i in range(1, n - 1, 2):
                F.line([at(i / (n - 1), low[i] + .02), at((i + r.uniform(-.4, .4)) / (n - 1), low[i] + r.uniform(.12, .26))], dk(c, .66), DT)
        for f in ('left', 'right'):
            if F.seen(b, f):
                skirt(f)
        F.cushion((-w, w, -d + .05, y1, .47, .575), c, .05, seam=False)
        F.cushion((-w + .02, w + .01, y1 - .2, y1 + .1, .5, .67), lt(c, .1), .075, seam=False)        # the thrown-back end, a fat roll
        for i in range(5):                                                                   # long soft creases down the bed
            u, v = -w * .7 + i * w * .34, r.uniform(-d + .15, -d + .5)
            F.line([(u, v, .575), (u + r.uniform(-.03, .06), v + .3, .575), (u + r.uniform(-.02, .08), v + r.uniform(.5, .75), .575)], dk(c, .7), DT)
    items.append((b, duvet))
    F.parts(items)


@piece('cardboard box', (.45, .35, .32), {'open': 'n'}, {'open': 0})
def cardboard_box(p, img, cam, a, t):
    """A brown cardboard box with its tape, shut or with its flaps up."""
    F = Fr(a, p)
    F.shadow(img, cam)
    c, tp = a['colour'] or (188, 146, 98), a['second'] or (214, 190, 146)
    w, d, h = F.w / 2, F.d / 2, F.h
    b = (-w, w, -d, d, 0, h)
    F.box(b, c)
    for f in ('front', 'back'):
        if F.seen(b, f):
            at = F.on(b, f)
            F.rect(at, w - .025, w + .025, h - .1, h, tp, .9)
            F.rect(at, .05, .15, .05, .12, None, line=dk(c, .62), lw=.9)
    if a['open']:
        for q in ((-1, 0), (1, 0)):
            F.poly([(q[0] * w, -d, h), (q[0] * w, d, h), (q[0] * (w + .1), d, h + .1), (q[0] * (w + .1), -d, h + .1)], lt(c, .12))
        if F.lens[2] > h:
            F.poly([(-w + .01, -d + .01, h), (w - .01, -d + .01, h), (w - .01, d - .01, h), (-w + .01, d - .01, h)], dk(c, .5))
    elif F.seen(b, 'top'):
        at = F.on(b, 'top')
        F.rect(at, w - .025, w + .025, 0, 2 * d, tp, .9)


# ================================================================================================ the light
@kind('night behind', params={'left': 'n'}, defaults={'left': .16}, plan=True, band=True, dims=True)
def night_behind(p, img, cam, a, t):
    """Whatever is already painted (everything further from the lens than this) sinks into the dark, `left` of it to be seen: the light of a screen falls on who sits at it and his desk, not on the far wall."""
    A = np.asarray(img).astype(np.float32)
    A[..., :3] *= a['left']
    img.paste(Image.fromarray(A.clip(0, 255).astype(np.uint8), img.mode))


@kind('screen light', params={'faces': 's', 'wide': 'n', 'high': 'n', 'spread': 'n', 'down': 'n', 'reach': 'n'}, defaults={'faces': 'left', 'wide': .5, 'high': .29, 'spread': .42, 'down': .5, 'reach': 1.4}, plan=True, overall=True)
def screen_light(p, img, cam, a, t):
    """Night over the whole picture, people too, but for one flat hard-edged shape: the light from a screen. Seen from the side it is a wedge; from the screen itself, a rectangle round whoever sits there."""
    pc = a['piece']
    x, z, d = pc.x0, pc.z0, pc.d0
    g = math.radians({'us': 180, 'left': 270, 'away': 0, 'right': 90}[a['faces']])
    fx, fd = math.sin(g), math.cos(g)
    w, h, r = a['wide'] / 2, a['high'] / 2, random.Random(int(a.get('seed', 0)) + 1)
    pts = []
    for s in np.linspace(0, 1, 9):
        q = s * a['reach']
        for i in np.linspace(-1, 1, 9):
            for j in np.linspace(-1, 1, 9):
                if max(abs(i), abs(j)) < .99 and s < 1:
                    continue
                far = q * (1 - .10 * (i * i + j * j) * s)                                    # its end is a shallow curve
                e = 1 + (r.uniform(-.012, .012) if s else 0)
                U, V = i * (w + a['spread'] * far) * e, j * (h + (a['spread'] if j > 0 else a['down']) * far) * e
                X, D, Z = x + fx * far - fd * U, d + fd * far + fx * U, z + V
                if pc.cam_d(X, D) > .1:
                    pts.append(cam.P(*pc.P(X, Z, D)))
    import sets
    m = Image.new('L', (img.width * 2, img.height * 2), 0)
    if len(pts) > 2:
        ImageDraw.Draw(m).polygon([(u * 2, v * 2) for u, v in sets._hull(pts)], fill=255)
    m = np.asarray(m.resize(img.size, Image.BOX), np.float32)[..., None] / 255.
    A = np.asarray(img).astype(np.float32)
    c = 255. * (A[..., :3] / 255.) ** .8
    lit, dark = (np.array(q[0], np.float32) + c * np.array(q[1], np.float32) for q in (LIT, DARK))
    out = lit * m + dark * (1 - m)
    img.paste(Image.fromarray(np.dstack([out.clip(0, 255), A[..., 3:]]).astype(np.uint8), img.mode))
