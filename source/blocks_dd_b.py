#!/usr/bin/env python3
"""MAP  blocks_dd_b: Dumbsday's people drawn flat, group B (notes/dumbsday-flat-plan.md): Cyclops, Reed Richards, Gambit, Shang-Chi. Heroes, so no caricature push.

Import it and the four are in the cast: dd_cyclops, dd_reed, dd_gambit, dd_shangchi, each front, side and back like everyone in blocks_flat.
  PEOPLE ............... their builds (true heights), colours and which of the drawn clothes below they wear
  visor, headband ...... what sits on the traced head (blocks_face 'worn'): one flat band round it, right in every view
  _cyclops, _reed ...... the clothes on the body (blocks_flat.KIT 'paint'), then collar, sleeve and held
Look: python3 notes/learn/body-kit/ddb.py OUT.jpg who:view ... (the same words as zoom.py)
"""
import math
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blocks_body as B
import blocks_face as BF
import blocks_flat as FL
from blocks_body import dk
from blocks_flat import _curve, _neck_w, _w, body

ATHLETE = dict(B.MAN, torso='m2', unit=.00089, long=1.25, wide=1.27, waist=1.06, hips=1.05, limb=1.10, shx=.172, deep=1.09, thigh=.376, shin=.376, uarm=.315, farm=.276, neck=74)
YELLOW = (232, 184, 44)
WHITE, SKY, ROLL = (238, 238, 232), (132, 188, 224), (54, 100, 156)
PEOPLE = {
    'dd_cyclops': dict(ATHLETE, face='marsden', size=.985, wear='dd_suit', kit='cyclops', top=(34, 46, 86), legs=(28, 38, 72), shoe=(30, 32, 44)),
    'dd_reed': dict(ATHLETE, face='pascal-v2', size=.956, wide=1.23, limb=1.06, waist=1.10, wear='dd_jacket', kit='reed', top=WHITE, legs=(46, 112, 140), shoe=(232, 232, 228)),
}
B.WEAR.update(dd_suit=dict(hem=-.070, grow=.014, sleeve=1.0, vneck=0), dd_jacket=dict(hem=-.075, grow=.022, sleeve=1.0, vneck=0))


# ------------------------------------------------------------------------------------------------ on the head
def _ring(F, y, off, a0, a1, n=121):
    """A ring round the traced head at height y (a number, or one a point), off units clear of it. The angle runs from a0 to a1 degrees, 0 in front, 90 his left ear. -> points, normals"""
    t = np.radians(np.linspace(a0, a1, n))
    y = np.broadcast_to(np.asarray(y, float), t.shape)
    yc = np.clip(y, F.y0, F.y1)
    w, zf, ze, zb = F.hw(yc), F.zf(yc), F.ze(yc), F.zb(yc)
    for H in F.shells:                                                 # over the hair where there is hair at this height
        I = lambda k: np.interp(y, H['ys'], H[k])
        inn = (y > H['ys'][0]) & (y < H['ys'][-1]) & (y < 20)
        w = np.where(inn, np.maximum(w, (I('xr') - I('xl')) / 2), w)
        zb = np.where(inn, np.minimum(zb, I('zb')), zb)
    s, c = np.sin(t), np.cos(t)
    zm = ze - 20
    return np.c_[(w + off) * np.sign(s) * np.abs(s) ** .8, y, np.where(c > 0, zm + (zf - zm + off) * np.abs(c) ** .8, zm - (zm - zb + off) * np.abs(c) ** .9)]


def _band(D, P, Q, col, w=2.7, tol=30, clip=None):
    """A flat band between two rings (upper P, lower Q) as this head is turned: what faces us and is not behind something, one colour, one even line."""
    mid = D.turn((P + Q) / 2)
    d = np.gradient(mid, axis=0)
    face = d[:, 0] > .10 * np.linalg.norm(d, axis=1)                    # the ring runs left to right in front of the head, and back again behind it
    k = face & D.seen(mid, tol)
    if k.sum() < 4:
        return None
    i, best, n = 0, (0, 0), len(k)                                      # its longest unbroken stretch
    while i < n:
        j = i
        while j < n and k[j]:
            j += 1
        best = max(best, (j - i, i))
        i = j + 1
    a, b = best[1], best[1] + best[0]
    g = np.vstack([D.turn(P[a:b]), D.turn(Q[a:b])[::-1]])
    q = D.px(g)
    m, at = D.shape([q], clip)
    if m is None:
        return None
    D.paint(m, col, at)
    if w:
        e = np.vstack([q, q[:2]])
        t = w * D.hs['pen'] * D.ink * D.S / 2 if D.hs else w * D.S / 2
        d = np.gradient(e, axis=0)
        L = np.hypot(*d.T) + 1e-6
        nr = np.c_[-d[:, 1], d[:, 0]] / L[:, None]
        lm, la = D.shape([np.vstack([e[i:i + 2] + nr[i:i + 2] * t, (e[i:i + 2] - nr[i:i + 2] * t)[::-1]]) for i in range(len(e) - 1)], clip, 0, [(p, t) for p in e])
        if lm is not None:
            D.paint(lm, BF.INK, la)
    return m, at


def visor(D):
    """Cyclops's visor: a dark casing from ear to ear with one ruby strip across both eyes."""
    F = D.F
    t = np.linspace(-1, 1, 161)
    zear = F.P['ear']['z'] + 4

    def path(y, off):                                                  # seen from above: a shallow curve across the face, a round corner, straight back to the ears
        x0 = float(F.hw(0)) + 7 + off
        z0 = float(F.zf(-30)) + 14 + off
        e = np.abs(t)
        u = np.clip(e / .62, 0, 1)
        x = np.sign(t) * np.where(e < .62, x0 * np.sin(u * np.pi / 2) ** .92, x0 + 1.5 * (e - .62) / .38)
        zc = z0 - 74 * (1 - np.cos(u * np.pi / 2)) ** 1.0
        z = np.where(e < .62, zc, zc.min() + (zear - zc.min()) * (e - .62) / .38)
        return np.c_[x, np.broadcast_to(y, t.shape), z]
    e = np.abs(t)
    up = np.interp(e, [0, .5, .7, 1], [-36, -35, -30, -8])
    lo = np.interp(e, [0, .10, .22, .5, .7, 1], [12, 15, 21, 21, 15, 7])
    _band(D, path(up, 0), path(lo, 0), (44, 46, 62), tol=40)
    s = e < .60
    k = np.interp(e, [0, .5, .60], [1, 1, .62])
    c = (up + lo) / 2
    _band(D, path(c + (up - c) * k + 9, 1.5)[s], path(c + (lo - c) * k - 9, 1.5)[s], (206, 30, 40), 2.2, tol=40)


def temples(D):
    """Reed's grey: one flat patch in the hair over each ear."""
    hair = cv2.erode((D.N == BF.HAIR).astype(np.uint8), np.ones((3, 3), np.uint8)).astype(np.float32)
    hair = np.clip(cv2.resize(hair, (D.W, D.H), interpolation=cv2.INTER_LINEAR) * 2 - 1, 0, 1)
    e, _ = D.edge(D.field(D.N == BF.HAIR), D.P.get('lw', 2.6))              # the hair's own pen line stays on top
    p = BF.smooth([(-84, 40), (-84, 40), (-82, -2), (-76, -40), (-76, -40), (-96, -58), (-128, -62), (-164, -50), (-190, -22), (-190, -22), (-172, -8), (-156, 10), (-156, 10), (-142, -6), (-126, -6), (-114, 16), (-104, 40), (-104, 40)], 90, True)
    for sd in (-1, 1):
        D.poly(D.F.on_hair(p, 0, sd), (150, 144, 140), hair * (1 - e), seen=True)


_load = BF.load
WORN = {'marsden': [visor], 'pascal-v2': [temples]}


def _dressed(name, *a, **k):
    P = _load(name, *a, **k)
    if name in WORN:
        P['worn'] = WORN[name]
    return P


BF.load = _dressed


# ------------------------------------------------------------------------------------------------ drawing on the body
class On:
    """Drawing on this body in this view: x to the right in front, to his front from the side; y up from the hips; metres."""

    def __init__(self, S, G, m):
        self.S, self.G, self.m, self.v = S, G, m, G['view']
        self.sg = {'front': 1, 'right': 1, 'left': -1, 'back': -1}[self.v]
        self.side, self.wide = G['side'], G['s']['wide'] / 1.27
        self.f, self.b, self.w = (lambda y: _w(G, y)[1]), (lambda y: _w(G, y)[2]), (lambda y: _w(G, y)[0])

    def at(self, p):
        return body(self.G, np.asarray(p, float) * [self.sg, 1])

    def piece(self, p, col, w=.9, round_=False, clip=None):
        q = _curve(p) if round_ else np.asarray(p, float)
        self.S.shape(self.S.poly(self.at(q)), col, w, clip=self.m if clip is None else clip)

    def strap(self, p, r, col, w=.9):
        q = _curve(p, False) if len(p) > 2 else np.linspace(p[0], p[1], 12)
        self.S.shape(self.S.poly(self.at(_ribbon(q, r))), col, w, clip=self.m)

    def line(self, p, w=.75, col=B.INK, round_=True):
        self.S.line(self.at(_curve(p, False) if round_ and len(p) > 2 else p), w, col, clip=self.m)

    def ball(self, x, y, r, col, w=.9, sq=1.):
        t = np.linspace(0, 2 * np.pi, 40)[:-1]
        self.piece(np.c_[x + sq * r * np.cos(t), y + r * np.sin(t)], col, w)


def _ribbon(q, r):
    q = np.asarray(q, float)
    d = np.gradient(q, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
    n = np.stack([-d[:, 1], d[:, 0]], 1) * r
    return np.vstack([q + n, (q - n)[::-1]])


def cuff(S, G, path, rr, m, a, b, col, w=.9, grow=.003):
    """A band round a sleeve from a to b (metres down the arm from the shoulder; below nought, metres up from the wrist)."""
    k = G['k']
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))] / k
    a, b = [q if q > 0 else L[-1] + q for q in (a, b)]
    s = np.linspace(a, b, 7)
    p = np.stack([np.interp(s, L, path[:, j]) for j in (0, 1)], 1)
    S.shape(S.tube(p, np.interp(s, L, rr) + grow * k, start=False), col, w)


def stand(S, G, col, top=.548, low=.468, spread=1.32, w=1., ribs=None):
    """A close stand collar or a roll neck: one band round the foot of the neck, alike in every view."""
    n, s, v = _neck_w(G), G['s'], G['view']
    top = min(top, .527) if v == 'back' else top                        # behind, it stops under the corners of the jaw
    nk = B.face_of(s).P['neck']
    q = (nk['front'] - nk['back']) / 2 * s['unit'] / .0685
    if G['side']:
        p = np.array([(.074, low), (.074, low), (.080, (low + top) / 2), (.072, top - .010), (.072, top - .010), (0, top - .002), (-.078, top + .006), (-.078, top + .006), (-.090, (low + top) / 2), (-.096, low + .012), (-.096, low + .012), (-.01, low - .002)]) * [q * G['face'], 1]
    else:
        a, b, dip = n * spread, n * 1.10, -.012 if v == 'front' else .004
        p = [(-a, low + .012), (-a, low + .012), (-b, top), (-b, top), (0, top + dip), (b, top), (b, top), (a, low + .012), (a, low + .012), (0, low + dip)]
    G['stand'] = S.poly(body(G, _curve(p)))
    S.shape(G['stand'], col, w)
    if ribs:
        for x in np.linspace(-.8, .8, 7):
            a, b = (x * n * 1.08, top - .012), (x * n * 1.24, low + .008)
            if G['side']:
                a, b = (x * .072 * q * G['face'], top - .010), (x * .084 * q * G['face'] - .004 * G['face'], low + .008)
            S.line(body(G, [a, b]), .55, ribs, clip=G['stand'])
    G['stand'] = cv2.dilate(G['stand'], np.ones((int(S.lw) | 1,) * 2, np.uint8))


# ------------------------------------------------------------------------------------------------ Cyclops
def _cyclops(S, G, m):
    """Navy suit, two yellow straps crossing at a round buckle in front and behind, a yellow belt."""
    o = On(S, G, m)
    y0, r = .315, .0155
    if o.side:
        f, b = o.f, o.b
        o.line([(-.012, .44), (.004, .30), (-.004, .10)], .7)
        for e, sg in ((f, 1), (b, -1)):
            o.strap([(sg * (e(y0) + .02), y0 - .004), (sg * (e(.40) - .030), .405), (sg * .030, .478), (sg * .004, .500)], r, YELLOW)
            o.strap([(sg * (e(y0) + .02), y0 + .004), (sg * (e(.20) - .024), .200), (sg * (e(.08) - .062), .055)], r, YELLOW)
    else:
        n = _neck_w(G)
        for sg in (1, -1):
            o.line([(sg * .112, .36), (sg * .118, .24), (sg * .104, .09)], .7)
        for sg in (1, -1):
            o.strap([(sg * (n + .040) * -1, .520), (sg * .098, .060)] if 0 else [(-sg * (n + .046), .520), (-sg * .030, y0 + .052), (sg * .030, y0 - .052), (sg * .108, .055)], r, YELLOW)
        o.ball(0, y0, .0275, (168, 172, 180))
        o.ball(0, y0, .0140, (120, 124, 134), .7)
    o.piece([(-.4, .076), (.4, .076), (.4, .036), (-.4, .036)], YELLOW)
    if o.side:
        o.piece([(o.f(.06) - .020, .082), (o.f(.06) + .03, .082), (o.f(.06) + .03, .030), (o.f(.06) - .020, .030)], (62, 64, 78))
    elif o.v == 'front':
        o.piece(_curve([(-.030, .083), (-.030, .083), (.030, .083), (.030, .083), (.030, .029), (.030, .029), (-.030, .029), (-.030, .029)]), (62, 64, 78))
        o.ball(0, .056, .0135, (168, 172, 180), .7)


FL.KIT['cyclops'] = dict(paint=_cyclops, collar=lambda S, G: stand(S, G, dk(G['s']['top'], .82), .545), arm=lambda S, G, sd, path, rr, m: cuff(S, G, path, rr, m, .175, .212, YELLOW))

# ------------------------------------------------------------------------------------------------ Reed
def _reed(S, G, m):
    """White jacket: zip, a blue panel down each side, slant pockets, a waistband; the blue roll neck shows in its open neck."""
    o = On(S, G, m)
    hem = -.075
    if o.side:
        f, b = o.f, o.b
        o.piece([(f(.40) - .004, .372), (f(.40) + .04, .372), (f(.44) + .05, .52), (-.02, .52), (f(.45) - .05, .47)], ROLL)
        o.piece([(-.026, .235), (-.026, .235), (.024, .235), (.024, .235), (.034, .10), (.036, hem - .02), (.036, hem - .02), (-.040, hem - .02), (-.040, hem - .02), (-.036, .10)], SKY, round_=True)
        o.line([(-.4, hem + .042), (.4, hem + .042)], .8)
        o.line([(f(.12) - .050, .125), (f(.06) - .066, .030)], .8)
        return
    if o.v == 'front':
        n = _neck_w(G)
        o.piece([(-n - .02, .53), (n + .02, .53), (n + .004, .462), (0, .372), (-n - .004, .462)], ROLL)
        o.line([(0, .372), (0, -.10)], .9)
        o.piece([(-.009, .366), (.009, .366), (.007, .346), (-.007, .346)], (150, 154, 160), .7)
        for sg in (1, -1):
            o.line([(sg * .070, .130), (sg * .098, .030)], .85)
    else:
        o.line([(-.21, .335), (-.10, .318), (0, .314), (.10, .318), (.21, .335)], .75)
    for sg in (1, -1):
        p = [(o.w(y) - (.022 + .014 * np.clip((.22 - y) / .3, 0, 1)), y) for y in np.linspace(.205, .0, 8)]
        p = p + [(p[-1][0], hem - .02)]
        o.piece([(sg * x, y) for x, y in p] + [(sg * .4, hem - .02), (sg * .4, .215), (sg * (o.w(.215) - .002), .217)], SKY)
    o.line([(-.4, hem + .042), (.4, hem + .042)], .8)


def _keep(S, G, m):
    """This piece stays whole beside the shoulder: the arm's own line never runs over it."""
    G['stand'] = G['stand'] | cv2.dilate(m, np.ones((int(S.lw) | 1,) * 2, np.uint8))


def _leaf(S, G, p, col, w=1.):
    m = S.poly(body(G, p))
    S.shape(m, col, w)
    _keep(S, G, m)


def _reed_collar(S, G):
    """The roll neck, and the jacket's wide sky-blue collar lying open over the shoulders."""
    stand(S, G, ROLL, .543, .450, 1.20, ribs=dk(ROLL, .74))
    n, v, g = _neck_w(G), G['view'], G['face']
    f = lambda y: _w(G, y)[1]
    if v == 'front':
        for sg in (1, -1):
            p = [(.004, .372), (.004, .372), (n * .62, .432), (n + .002, .480), (n * 1.10, .522), (n * 1.10, .522), (n + .034, .500), (n + .070, .478), (n + .070, .478), (n + .068, .436), (n + .050, .394), (n + .050, .394), (n + .018, .408), (.030, .372), (.004, .366), (.004, .366)]
            _leaf(S, G, _curve(p) * [sg, 1], SKY)
    elif v == 'back':
        p = [(-n * 1.10, .522), (-n * 1.10, .522), (0, .512), (n * 1.10, .522), (n * 1.10, .522), (n + .034, .500), (n + .066, .474), (n + .066, .474), (n * .8, .448), (0, .440), (-n * .8, .448), (-n - .066, .474), (-n - .066, .474), (-n - .034, .500)]
        _leaf(S, G, _curve(p), SKY)
    else:
        _reed_leaf(S, G)


def _reed_leaf(S, G):
    """The collar from the side; laid again over the shoulder once the arm is drawn."""
    n, v, g = _neck_w(G), G['view'], G['face']
    f = lambda y: _w(G, y)[1]
    if G['side']:
        p = [(-.082, .526), (-.082, .526), (-.030, .512), (.030, .488), (f(.44) - .020, .440), (f(.38) - .002, .374), (f(.38) - .002, .374), (f(.38) - .040, .372), (f(.40) - .078, .392), (f(.40) - .078, .392), (.010, .432), (-.050, .452), (-.104, .458), (-.104, .458), (-.106, .490)]
        _leaf(S, G, _curve(p) * [g, 1], SKY)


def _reed_arm(S, G, sd, path, rr, m):
    cuff(S, G, path, rr, m, -.050, -.0005, SKY, grow=.0015)
    if G['side'] and sd == G['near'] and G['el' + sd][1] < G['sh' + sd][1]:
        _reed_leaf(S, G)


FL.KIT['reed'] = dict(paint=_reed, collar=_reed_collar, arm=_reed_arm)

for _n, _s in PEOPLE.items():
    B.CAST[_n] = dict(style='none', skin=B.SK, hair=(40, 34, 32), brow=(40, 34, 32), **_s)
