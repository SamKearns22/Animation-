#!/usr/bin/env python3
"""MAP  cosmic: FLAT MAGIC AND A BLACK HOLE (Christmas Preach practice, 25 Dec 2026), after Sam's picture references/christmas-preach/sam-6-arceus-cosmic.jpg. Hard-edged flat shapes on a blocks_flat.Sheet,
in the page's metres; the only soft thing is the kit's one glow, put on afterwards by the film (kit.glow at the star).

  night(S, c, r, ground) ........ deep blue and stars, opening out from c as a hard-edged circle r metres wide (three steps of blue); ground: the height where the ground begins (it turns dark too)
  star(S, c, u, t, size) ........ the gold star and its long curling arms, each ending in a four-point star; u 0 to 1: how far it has opened
  circle(S, c, R, u, t) ......... the ring of light on the ground: rings, lines and small circles, seen at a slant; u 0 to 1: drawn open
  hole(S, c, r, t) .............. a black hole r metres across its middle: a lumpy black disc, its turning blades of light
  snap(S, c, a, r) .............. a seconds after it has shut: a thin ring and splinters, gone in a third of a second
  drawn_in(a, c, n, ...) ........ [(x, y, degrees turned, size)] for n pictures: anything taken from a into the hole at c, whole: it circles in, turning faster and shrinking, never stretched
  spin(S, fn, about, to, deg, size) .. draws fn(sheet) (its own metres) turned about a point and at a size: how a person or a prop goes in
  loose(S, c, t, t0, n, ground) . stones, leaves: small things lifted off the ground and circling in
  hanging(q, i, n) .............. a person pulled off their feet and streaming out from what they hold: a key for blocks_acts (hands ahead and above the head, clear of the face; legs kicking), hips at height 2; held_at(q, way): which way its hands point
"""
import math
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blocks_flat as FL                 # noqa: E402

GOLD, PALE, WHITE, BLACK, VIOLET, TEAL = (248, 212, 92), (255, 238, 170), (240, 248, 244), (14, 12, 20), (142, 96, 196), (92, 190, 196)
SKY = [(52, 92, 128), (36, 58, 112), (24, 30, 76)]
EARTH = [(74, 100, 116), (54, 74, 100), (42, 54, 84)]
TAU = 2 * math.pi


def _lump(c, r, n=30, a=.035, seed=0, turn=0.):
    t = np.linspace(0, TAU, n * 3, endpoint=False)
    w = 1 + a * (np.sin(3 * t + seed) + .7 * np.sin(5 * t + 2.1 * seed + 1) + .5 * np.sin(8 * t + 3 * seed))
    return np.array(c) + np.stack([np.cos(t + turn), np.sin(t + turn)], 1) * (r * w)[:, None]


def _four(c, r, turn=0., thin=.20):
    t = np.arange(8) * TAU / 8 + turn
    d = np.where(np.arange(8) % 2 == 0, r, r * thin)
    return np.array(c) + np.stack([np.cos(t), np.sin(t)], 1) * d[:, None]


def night(S, c, r, ground=0., reach=14.):
    if r <= .02:
        return
    sky, land = S.mask(), S.mask()
    y = int(np.clip(S.pt((0, ground))[1], 0, S.H))
    sky[:y], land[y:] = 255, 255
    ink = np.abs(S.im.astype(int) - np.array(FL.INK)).sum(-1) < 40
    for k, f in enumerate((1., .86, .70)):
        m = S.poly(_lump(c, r * f, seed=k, a=.012))
        for part, col in ((sky, SKY[k]), (land, EARTH[k])):
            q = m & part
            S.fill(q, col) if part is sky else S.im.__setitem__((q > 0) & ~ink, col)
    m = S.poly(_lump(c, r * .70, seed=2, a=.012)) & sky
    for j, (x, h, w, tall, col) in enumerate(((-2.2, 3.4, 2.6, .55, (38, 42, 96)), (2.0, 5.3, 2.4, .50, (52, 40, 100)), (-1.6, 6.9, 2.2, .40, (30, 56, 98)), (2.4, 2.6, 2.0, .42, (34, 60, 102)))):
        S.fill(S.poly(_lump((0, 0), 1., seed=j * 3 + 1, a=.09) * (w, tall) + (x, h)) & m, col)          # clouds of stars: flat patches of another blue
    rs = np.random.default_rng(5)
    for _ in range(90):
        p = np.array([rs.uniform(-5, 5), rs.uniform(ground + .4, ground + 9)])
        z = rs.choice([.018, .026, .05, .085], p=[.45, .35, .14, .06])
        if np.linalg.norm(p - c) < r * .97:
            S.fill(S.poly(_four(p, z, thin=.28)) if z > .04 else S.disc(p, z * .55), WHITE)


def star(S, c, u, t, size=1.):
    if u <= .01:
        return
    c = np.array(c, float)
    o = 1 + .10 * math.sin(min(1., u) * math.pi)
    n = 9
    for j in range(n):
        a = math.radians(198 - 216 * (-.02 + j / (n - 1) * 1.04)) + .05 * math.sin(t * .9 + j)
        L = size * (1.75 + .5 * ((j * 5) % 3)) * min(1., max(0., u * 1.5 - .06 * ((j * 4) % 6))) * o
        if L < .1:
            continue
        s = np.linspace(0, 1, 40)
        side = 1. if math.cos(a) >= 0 else -1.
        drop = .95 * abs(math.cos(a)) + .15
        x = c[0] + np.cos(a) * L * np.sin(s * 1.45) + side * .06 * L * np.sin(s * TAU * .8 + t * 1.3 + j)
        y = c[1] + np.sin(a) * L * s * .62 - drop * L * s ** 2.6 * .95
        r = size * (.085 * (1 - s) ** .8 + .014)
        P = np.stack([x, y], 1)
        S.fill(S.tube(P, r * 1.0, end=True), GOLD)
        S.fill(S.poly(_four(P[-1], .13 * size * min(1, u * 1.2), turn=.25 * math.sin(t * 2 + j))), PALE)
    for r, w in ((.62, .018), (.80, .014)):
        q = S.disc(c, r * size * min(1., u * 1.3)) & ~S.disc(c, max(.001, (r - w * 2) * size * min(1., u * 1.3)))
        S.fill(q, GOLD)
    k = 14
    a = np.arange(2 * k) * TAU / (2 * k) + t * .35
    d = size * min(1., u * 1.4) * o * np.where(np.arange(2 * k) % 2 == 0, .56 + .08 * np.sin(np.arange(2 * k) * 2.3), .33)
    S.fill(S.poly(c + np.stack([np.cos(a), np.sin(a)], 1) * d[:, None]), GOLD)
    S.fill(S.poly(_lump(c, .27 * size * min(1., u * 1.4) * o, a=.02)), PALE)


def circle(S, c, R, u, t, tilt=.27):
    if u <= .01:
        return
    c = np.array(c, float)
    m = S.mask()
    v = min(1., u) * (1 + .06 * math.sin(min(1., u) * math.pi))
    th = lambda w: max(1, int(round(w * S.px)))

    def ell(p, r, w):
        q = S.pt(c + np.array(p) * (1, tilt))
        cv2.ellipse(m, tuple(int(a * 16) for a in q), (int(r * S.px * 16), int(r * tilt * S.px * 16)), 0, 0, 360, 255, th(w), cv2.LINE_8, 4)
    ell((0, 0), R * v, .060)
    ell((0, 0), R * v * .90, .022)
    ell((0, 0), R * v * .55 * min(1, u * 1.1), .032)
    if u > .35:
        w = min(1., (u - .35) / .5)
        turn = t * .22
        P = [np.array([math.cos(turn + j * TAU / 6), math.sin(turn + j * TAU / 6)]) * R * .90 * v for j in range(6)]
        for j in range(6):
            a, b = P[j], P[(j + 2) % 6]
            b = a + (b - a) * w
            cv2.line(m, *(tuple(int(z) for z in S.pt(c + q * (1, tilt))) for q in (a, b)), 255, th(.018), cv2.LINE_8)
        for j in range(6):
            ell(P[j], R * .11 * w, .026)
            ell(P[j] * .612, R * .065 * w, .020)
    S.fill(m, WHITE)


def hole(S, c, r, t, blades=7):
    if r <= .01:
        return
    c = np.array(c, float)
    for k, (col, reach, wide, sp, ph) in enumerate(((VIOLET, 1.95, .62, -2.6, 0.), (TEAL, 1.66, .50, -3.3, .5), (GOLD, 1.42, .40, -4.2, .2))):
        for j in range(blades):
            a0 = sp * t + (j + ph) * TAU / blades
            s = np.linspace(0, 1, 16)
            rad_out = r * (.92 + (reach - .92) * (1 - s) ** 1.5 * (1 + .12 * math.sin(j * 2.4 + k)))
            rad_in = r * (.86 + (reach - .92) * (1 - s) ** 1.5 * (1 - .34 * np.sin(s * math.pi)) * (1 + .12 * math.sin(j * 2.4 + k)) - .0)
            a = a0 - s * wide * 2.6
            out = np.stack([np.cos(a), np.sin(a)], 1) * rad_out[:, None]
            inn = np.stack([np.cos(a - .10 * np.sin(s * math.pi) - .16 * s), np.sin(a - .10 * np.sin(s * math.pi) - .16 * s)], 1) * np.minimum(rad_in, rad_out)[:, None]
            S.fill(S.poly(c + np.vstack([out, inn[::-1]])), col)
    S.fill(S.poly(_lump(c, r * 1.07, a=.016, seed=1, turn=-t * 5)), PALE)
    S.fill(S.poly(_lump(c, r, a=.018, seed=1, turn=-t * 5)), BLACK)


def snap(S, c, a, r=.6):
    if not 0 <= a < .34:
        return
    u = a / .34
    R = r * (.25 + 2.3 * (1 - (1 - u) ** 2.2))
    S.fill(S.disc(c, R) & ~S.disc(c, R - .07 * (1 - u) - .004), PALE)
    for j in range(11):
        t = j * TAU / 11 + .3 * math.sin(j * 7)
        d, p = np.array([math.cos(t), math.sin(t)]), R * (.55 + .35 * ((j * 3) % 4) / 3)
        L = .22 * (1 - u) + .02
        n = np.array([-d[1], d[0]]) * .028 * (1 - u)
        q = np.array(c) + d * p
        S.fill(S.poly([q - d * L, q + n, q + d * L, q - n]), GOLD if j % 2 else WHITE)
    if u < .3:
        S.fill(S.poly(_four(c, r * .9 * (1 - u * 2), thin=.12)), WHITE)


# ------------------------------------------------------------------------------------------------ into the hole
def drawn_in(a, c, n, turns=1.25, deg=0., spins=1.6, way=1, keep=.9, last=.03):
    """From a round and into c. way: 1 anticlockwise. keep: metres from the middle where it begins to shrink. deg: how it is turned at the start."""
    a, c = np.array(a, float), np.array(c, float)
    R0, th0 = float(np.linalg.norm(a - c)), math.atan2(*(a - c)[::-1])
    out = []
    for i in range(n):
        u = i / max(1, n - 1)
        r = R0 * (1 - u ** 1.9)
        th = th0 + way * turns * TAU * (u ** 1.55)
        z = float(np.clip(r / min(keep, R0), 0, 1)) ** .85
        out.append((*(c + r * np.array([math.cos(th), math.sin(th)])), deg + way * spins * 360 * u ** 1.7, max(last, z)))
    return out


def spin(S, fn, about, to, deg=0., size=1., half=1.6):
    """fn(sheet) draws in its own metres; what it draws is turned and laid with its point `about` at `to`."""
    if size * S.px * half < 6 * S.ss:
        return
    w = int(2 * half * S.px * size / S.ss)
    Q = FL.Sheet((w, w), about, S.px * size / S.ss, ss=S.ss)
    bg = np.array(FL.INK, np.uint8) + np.array((2, 1, 2), np.uint8)
    Q.im[:] = bg
    fn(Q)
    al = (Q.im != bg).any(-1).astype(np.uint8) * 255
    im = Q.im.copy()
    im[al == 0] = 0
    p = S.pt(np.array(to, float))
    M = cv2.getRotationMatrix2D((Q.W / 2, Q.H / 2), deg, 1.)
    R = int(Q.W * .75)
    x0, y0, x1, y1 = max(0, int(p[0]) - R), max(0, int(p[1]) - R), min(S.W, int(p[0]) + R), min(S.H, int(p[1]) + R)
    if x1 <= x0 or y1 <= y0:
        return
    M[:, 2] += p - (Q.W / 2, Q.H / 2) - (x0, y0)
    c, k = (cv2.warpAffine(v, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR).astype(np.float32) for v in (im, al))
    v = S.im[y0:y1, x0:x1]
    v[:] = np.clip(np.round(v * (1 - k[..., None] / 255) + c), 0, 255).astype(np.uint8)


def loose(S, c, t, t0, t1, n=46, ground=0., wide=3.4, cols=((150, 148, 144), (120, 118, 116), (176, 172, 166))):
    """Small things off the ground: each lifts when its turn comes, circles in and is gone. t0: the pull begins; none starts after t1."""
    for j in range(n):
        rs = np.random.default_rng(j * 13 + 1)
        s, d = rs.uniform(t0, t1), rs.uniform(.75, 1.25)
        u = (t - s) / d
        if not 0 <= u < 1:
            continue
        a = np.array([c[0] + rs.uniform(-wide, wide), ground - rs.uniform(-.1, .9)])
        P = drawn_in(a, c, 40, turns=rs.uniform(.35, .7), spins=rs.uniform(1, 3), way=1 if rs.uniform() < .85 else -1)
        x, y, g, z = P[int(u * 39)]
        r = rs.uniform(.025, .06) * (.35 + .65 * z)
        k = np.arange(5) * TAU / 5 + rs.uniform(-.3, .3, 5) + math.radians(g)
        S.shape(S.poly((x, y) + np.stack([np.cos(k), np.sin(k)], 1) * r * np.array([1.15, .85])), cols[j % 3], .6, soft=.5 * S.ss)


def hanging(q, t, kick=1.):
    k, y = q.k, 2.
    s = math.sin(t * 9.) * kick
    leg = lambda a, b: (a, y - (q.T + q.S) * .93 + b, 38.)
    return q.key((0., y), (3 + 4 * s, -2, -5), -16 + 3 * s, leg((.02 + .20 * s) * k, .05 * k * (1 + s)), leg((-.10 - .20 * s) * k, .05 * k * (1 - s)), hL=('at', q.arm * .56, y + q.sh + q.arm * .74, -.2, -1.),
                 hR=('at', q.arm * .56 - .08 * k, y + q.sh + q.arm * .74 - .13 * k, -.2, -1.), knee=0.)


def held_at(q, way):
    """How far round from straight up their hands are, degrees: turn hanging() by the way to the knot less this, and the hands point at it."""
    return math.degrees(math.atan2(-way * q.arm * .56, q.sh + q.arm * .74))


def level(q, d):
    """A key moved so that its hips are at (0, 2): ready to be turned about them. (the key, where the hips were)"""
    o, v = np.array(d['hip'], float) - (0., 2.), {n: np.array(a, float) for n, a in d.items()}
    v['hip'] = v['hip'] - o
    for sd in 'LR':
        v[sd][:2] = v[sd][:2] - o
        v['h' + sd] = v['h' + sd] - o
    return v, np.array(d['hip'], float)


def between(a, b, u):
    return {n: a[n] * (1 - u) + b[n] * u for n in a}
