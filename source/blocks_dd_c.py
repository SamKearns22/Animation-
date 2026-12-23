#!/usr/bin/env python3
"""MAP  blocks_dd_c: Dumbsday's people drawn flat, group C (notes/dumbsday-flat-plan.md): Yelena, Mystique, Nightcrawler. Heroes, so no caricature push.

Import it and the three are in the cast: dd_yelena, dd_mystique, dd_nightcrawler, each front, side and back like everyone in blocks_flat.
  PEOPLE ............... their builds (true heights), colours and which of the drawn clothes below they wear
  heads ................ references/faces/pugh, romijn, cumming (trace.py): dark roots are 'patches', Mystique's scales 'spots', Nightcrawler's marks thin lines
  _yelena, _mystique, _night ... the clothes on the body (blocks_flat.KIT 'paint'), then collar, sleeve and leg
  _dress ............... Mystique's long skirt: straight from the hips, pushed by the legs, trailing by 'sway'; over the lap when she sits
  _tail ................ Nightcrawler's tail: behind him in front and from the side, over him from behind; it curls slowly all the time (G['tail'], from _alive)
Look: python3 notes/learn/body-kit/ddc.py OUT.jpg who:view ... (the same words as zoom.py)
"""
import math
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blocks_body as B
import blocks_flat as FL
from blocks_body import dk
from blocks_dd_b import On, cuff, stand
from blocks_flat import _curve, _neck_w, _on, body

WOMAN = dict(B.WOMAN, torso='f2', long=1.24, wide=1.18, waist=1.00, hips=1.05, limb=.90, deep=1.06, thigh=.376, shin=.376, uarm=.306, farm=.268, neck=74)
MAN = dict(B.MAN, torso='m2', unit=.00089, long=1.25, wide=1.20, waist=1.06, hips=1.03, limb=1.02, deep=1.08, thigh=.376, shin=.376, uarm=.315, farm=.276, neck=76)
OLIVE, RIG, STRAP = (74, 80, 58), (44, 47, 38), (36, 36, 34)
CREAM, YOKE, STEEL = (226, 217, 198), (52, 92, 160), (168, 172, 180)
COAT, PIPE = (52, 50, 66), (142, 52, 54)


def _alive(out):
    """The slow curl of the tail, picture by picture: never still, and it drags behind when he moves."""
    x = np.array([g['J']['P'][0] for g in out])
    v = np.gradient(x) * 24. if len(x) > 1 else np.zeros(1)
    v = np.convolve(np.pad(v, 6, 'edge'), np.hanning(15)[1:-1] / np.hanning(15).sum(), 'valid')
    for i, g in enumerate(out):
        t = g['J']['F'].get('t', i / 24.)
        g['tail'] = (math.sin(2 * math.pi * t / 3.4), math.sin(2 * math.pi * t / 2.3 + 1.1), float(np.clip(v[i], -1.5, 1.5)))


PEOPLE = {
    'dd_yelena': dict(WOMAN, face='pugh', unit=.00088, size=.905, wear='dd_tac', kit='yelena', top=OLIVE, legs=(62, 67, 48), shoe=(38, 36, 34)),
    'dd_mystique': dict(WOMAN, face='romijn', unit=.00090, size=.985, wide=1.21, waist=.96, wear='dd_dress', kit='mystique', top=CREAM, robe=CREAM, legs=CREAM, shoe=(206, 194, 172)),
    'dd_nightcrawler': dict(MAN, face='cumming', size=.945, wear='dd_coat', kit='night', top=COAT, legs=(92, 42, 50), shoe=(36, 33, 36), cloth=_alive),
}
B.WEAR.update(dd_tac=dict(hem=-.055, grow=.012, sleeve=1.0, vneck=0), dd_dress=dict(hem=-.055, grow=.010, sleeve=1.0, vneck=0), dd_coat=dict(hem=-.085, grow=.022, sleeve=1.0, vneck=0))
_box = lambda x, y, w, h: _curve([p for p in ((x - w, y + h), (x + w, y + h), (x + w, y - h), (x - w, y - h)) for _ in (0, 1)])


def _belt(o, y, h, col, buckle=STEEL):
    o.piece([(-.4, y + h), (.4, y + h), (.4, y - h), (-.4, y - h)], col)
    if o.side:
        o.piece([(o.f(y) - .014, y + h + .004), (o.f(y) + .03, y + h + .004), (o.f(y) + .03, y - h - .004), (o.f(y) - .014, y - h - .004)], buckle, .8)
    elif o.v == 'front':
        o.piece(_box(0, y, .021, h + .004), buckle, .8)
        o.piece(_box(0, y, .012, h - .006), col, .6)


def _pouch(o, x, y, w, h, col, w_=.85):
    o.piece(_box(x, y, w, h), col, w_)
    o.piece(_box(x, y + h * .62, w + .0015, h * .38), dk(col, .80), w_ - .1)


# ------------------------------------------------------------------------------------------------ Yelena
def _yelena(S, G, m):
    """Olive tactical suit: zip and yoke seams, a dark chest rig with two pouches on two shoulder straps, a belt with a pouch at each hip."""
    o = On(S, G, m)
    y0, y1 = .345, .225                                                 # the rig's top and foot
    if o.side:
        f, b = o.f, o.b
        o.line([(-.006, .44), (.004, .33), (-.002, .20), (-.010, .09)], .7)
        o.strap([(f(.36) - .034, y0 - .004), (f(.42) - .040, .410), (.030, .470), (.004, .500)], .0135, RIG)
        o.strap([(-b(.36) + .030, y0 - .012), (-b(.42) + .026, .42), (-.034, .485), (-.006, .505)], .0135, RIG)
        o.piece(_curve([(.4, y0), (.4, y0), (f(.32) - .062, y0), (f(.32) - .062, y0), (f(.28) - .058, y1 + .010), (f(.28) - .058, y1 + .010), (.4, y1 + .004), (.4, y1 + .004)]), RIG)
        o.piece(_curve([(-.4, y0 - .006), (-.4, y0 - .006), (-.062, y0 - .010), (-.062, y0 - .010), (-.058, y0 - .052), (-.058, y0 - .052), (-.4, y0 - .058), (-.4, y0 - .058)]), RIG)
        o.piece(_curve([p for p in ((f(.30) - .046, .326), (f(.30) + .006, .326), (f(.30) + .006, .246), (f(.27) - .046, .246)) for _ in (0, 1)]), OLIVE, .8)
        o.piece([(f(.30) - .048, .328), (f(.30) + .05, .328), (f(.30) + .05, .300), (f(.30) - .048, .300)], dk(OLIVE, .80), .75)
        _belt(o, .046, .019, STRAP)
        _pouch(o, .004, .018, .030, .040, dk(OLIVE, .88))
        return
    n = _neck_w(G)
    if o.v == 'front':
        o.line([(0, .47), (0, -.06)], .85)
        for sg in (1, -1):
            o.line([(sg * .076, .235), (sg * .070, .15), (sg * .084, .07)], .7)
            o.line([(sg * (n + .010), .462), (sg * .100, .430), (sg * .150, .405)], .7)
    else:
        o.line([(0, .49), (0, -.06)], .7)
        for sg in (1, -1):
            o.line([(sg * .100, .22), (sg * .084, .15), (sg * .094, .07)], .7)
    for sg in (1, -1):
        o.strap([(sg * .078, y0 - .01), (sg * .082, .42), (sg * .080, .520)], .0135, RIG)
    if o.v == 'front':
        o.piece(_curve([(-.113, y0 - .012), (-.103, y0), (-.103, y0), (.103, y0), (.103, y0), (.113, y0 - .012), (.108, y1 + .012), (.096, y1), (.096, y1), (-.096, y1), (-.096, y1), (-.108, y1 + .012)]), RIG)
        for sg in (1, -1):
            _pouch(o, sg * .050, .286, .033, .042, OLIVE)
        o.line([(0, y0), (0, y1)], .8)
    else:
        o.piece(_box(0, y0 - .034, .113, .026), RIG)
        o.piece(_box(0, y0 - .034, .026, .013), dk(RIG, 1.35), .7)
    _belt(o, .046, .019, STRAP)
    for sg in (1, -1):
        x = sg * (o.w(.02) - .036)
        _pouch(o, x, .016, .027, .040, dk(OLIVE, .88))


def _yelena_arm(S, G, sd, path, rr, m):
    """A band and a zip pocket on the upper arm, a dark guard round the forearm."""
    cuff(S, G, path, rr, m, -.110, -.006, RIG, grow=.0025)
    cuff(S, G, path, rr, m, -.066, -.048, dk(RIG, 1.35), .7, grow=.0040)


def _yelena_leg(S, G, sd, path, rr, m):
    """Tall laced boots, a knee guard, and a strap with a pouch round her right thigh."""
    k, lk = G['k'], .35 + .65 * G['s']['limb']
    H, K, A = G['hip' + sd], G['kn' + sd], G['an' + sd]
    a, u = K + (A - K) * .36, B.unit(A - K)
    n = np.array([-u[1], u[0]])
    p = np.linspace(a, A - u * .02 * k, 8)
    r = np.interp(np.linspace(0, 1, 8), [0, .5, 1], [.074, .070, .062]) * k * lk
    foot = []
    S.shape = lambda q, *c, **w: foot.append(q)                        # the foot's own outline, so boot and foot are one shape
    try:
        FL._shoe(S, G, sd, G['s']['shoe'])
    finally:
        del S.shape
    b = FL._close(S.tube(np.vstack([p, A[None]]), np.r_[r, r[-1]], start=False) | foot[0], .05 * k * S.px)
    S.shape(b, G['s']['shoe'])
    S.line([a + u * .026 * k + n * x * .080 * k * lk for x in (-1, 1)], .7, clip=b)
    if G.get('sat', 0) > .3:
        return
    d = B.unit(K - H)
    q = np.array([-d[1], d[0]])
    if sd == 'R':                                                      # the strap goes round, the pouch hangs on the outside
        c = H + (K - H) * .52
        S.shape(S.poly([c + q * x * k - d * y * k for x, y in ((-.2, .012), (.2, .012), (.2, -.012), (-.2, -.012))]), STRAP, .85, clip=m)
        if not G['side'] or sd == G['near']:
            out = 0. if G['side'] else float(np.sign((H - (G['hipL'] + G['hipR']) / 2) @ q)) * .040
            P = [c + q * (out + x) * k - d * y * k for x, y in ((-.026, .050), (.026, .050), (.026, -.050), (-.026, -.050))]
            S.shape(S.poly(_curve([z for z in P for _ in (0, 1)])), dk(OLIVE, .72), .85, clip=cv2.dilate(m, np.ones((3, 3), np.uint8)))


FL.KIT['yelena'] = dict(paint=_yelena, collar=lambda S, G: stand(S, G, dk(OLIVE, .84), .532, spread=1.40), arm=_yelena_arm, leg=_yelena_leg)


# ------------------------------------------------------------------------------------------------ Mystique
def _skirt(G):
    """Her long skirt as one flat outline in the picture, and where its folds run."""
    s, k, g = G['s'], G['k'], G['face']
    c0, sw, sat = _on(G, 0.)[0], G.get('sway', 0.) / k, FL._lift(G)
    lk = .35 + .65 * s['limb']
    y0 = .050
    yh = FL._hem_y(G, (s['thigh'] + s['shin']) * .99)
    u = np.linspace(0, 1, 12)
    legs = []
    for sd in 'LR':
        K, A = G['kn' + sd], G['an' + sd]
        t = np.clip((yh - K[1]) / min(A[1] - K[1], -1e-3), 0, 1) if A[1] < K[1] - 1e-3 else 1.
        legs.append(((K + (A - K) * t)[0] - c0[0]) / k * g)
    Y = lambda t: c0[1] + (yh - c0[1]) * t
    if G['side']:
        f, b = FL._w(G, .0)[1], FL._w(G, .0)[2]
        hf, hb = max(f + .035 + sw * g, max(legs) + .095 * lk), min(-b - .045 + sw * g, min(legs) - .095 * lk)
        front = np.stack([c0[0] + g * k * (f + .004 + (hf - f) * u ** 1.1), Y(u)], 1)
        back = np.stack([c0[0] + g * k * (-b - .004 + (hb + b) * u ** 1.1), Y(u)], 1)
        ys = Y(u)
        for sg, e in ((1, front), (-1, back)):                          # a knee or calf pushes the cloth out, and it hangs straight again below
            need = np.max([sg * g * np.interp(-ys, -np.array([G[j + sd][1] for j in ('hip', 'kn', 'an')]), [G[j + sd][0] for j in ('hip', 'kn', 'an')]) for sd in 'LR'], 0) + np.linspace(.05, .100, len(u)) * k * lk
            x = np.maximum(sg * g * e[:, 0], np.where(u > .15, need, -9e9))
            e[:, 0] = sg * g * _taut(ys, x)
        ease = ((1 - u) ** 2)[:, None]
        front = front + (body(G, [(g * (f + .004), 0)])[0] - front[0]) * ease
        back = back + (body(G, [(g * (-b - .004), 0)])[0] - back[0]) * ease
        if sat > 0:                                                    # sat down: over the lap to the knee, then straight down
            H, K = G['hip' + G['near']], G['kn' + G['near']]
            up = np.array([0, .098 * k * lk])
            kn = K + [g * .085 * k * lk, 0]
            a = np.clip(u / .5, 0, 1)[:, None]
            lap = np.where(u[:, None] <= .5, (H + up + [g * .06 * k, 0]) * (1 - a) + (K + up) * a, kn + ([kn[0] - g * .02 * k, yh] - kn) * ((u[:, None] - .55) / .45))
            seat = np.where(u[:, None] <= .5, (H - [g * .13 * k, .02 * k]) * (1 - a) + (K - [g * .10 * k, .085 * k * lk]) * a, (K - [g * .10 * k, .085 * k * lk]) + (np.array([K[0] - g * .07 * k, yh]) - (K - [g * .10 * k, .085 * k * lk])) * ((u[:, None] - .5) / .5))
            front, back = front * (1 - sat) + lap * sat, back * (1 - sat) + seat * sat
        front = np.vstack([body(G, [(g * FL._w(G, y0)[1], y0)]), front])
        back = np.vstack([body(G, [(-g * FL._w(G, y0)[2], y0)]), back])
        l, r = back, front
    else:
        w0 = FL._w(G, .0)[0]
        hx = max(w0 + .050, max(abs(x - sw * .3) for x in legs) + .080 * lk, *[abs(G['kn' + sd][0] - c0[0]) / k * sat + .100 * lk for sd in 'LR'])
        kn = sat * (max(abs(G['kn' + sd][0] - c0[0]) for sd in 'LR') / k + .112 * lk) * np.clip(u / .09, 0, 1)      # sat facing us the cloth goes round the knees
        side = lambda sg: np.stack([c0[0] + k * (sg * np.maximum(w0 + .004 + (hx - w0) * u ** 1.1, kn) + sw * u ** 1.4), Y(u)], 1)
        l, r = [np.vstack([body(G, [(sg * FL._w(G, y0)[0], y0)]), side(sg)]) for sg in (-1, 1)]
    e = np.linspace(.08, .92, 9)[:, None]
    hem = r[-1] + (l[-1] - r[-1]) * e - [0, 1] * np.sin(math.pi * e) * .016 * k
    return np.vstack([r, hem, l[::-1]]), l, r


def _taut(y, x):
    """Cloth pulled over what is under it: straight between the places it rests on, never dipping in."""
    h = []
    for q in zip(-y, x):
        while len(h) > 1 and (h[-1][1] - h[-2][1]) * (q[0] - h[-2][0]) <= (q[1] - h[-2][1]) * (h[-1][0] - h[-2][0]):
            h.pop()
        h.append(q)
    return np.interp(-y, [q[0] for q in h], [q[1] for q in h])


def _dress(S, G, o):
    P, l, r = _skirt(G)
    q = S.poly(P)
    G['skirt'] = q
    S.shape(q, CREAM)
    for t in (.24, .52, .77) if not o.side else (.34, .66):              # soft folds, straight down from the belt
        a = l * (1 - t) + r * t
        S.line(a[3:-1] if t != .52 else a[2:-3], .65, dk(CREAM, .62), clip=q)


def _mystique(S, G, m):
    """The long cream dress: a blue V yoke from the shoulders to a point on the chest, a dark belt with a pouch on her right hip, the skirt to the ankles."""
    o = On(S, G, m)
    n = _neck_w(G)
    if o.side:
        f, b = o.f, o.b
        yk = [(f(.36) + .05, .325), (f(.36) + .05, .325), (f(.38) - .035, .365), (.012, .405), (-.03, .412), (-b(.40) - .05, .395), (-b(.40) - .05, .395), (-.3, .56), (-.3, .56), (.3, .56), (.3, .56)]
        o.line([(f(.33) - .055, .275), (f(.29) - .020, .262), (f(.28) + .02, .268)], .7, dk(CREAM, .62))
    elif o.v == 'front':
        yk = [(0, .255), (0, .255), (.052, .325), (.104, .388), (.144, .440), (.144, .440), (.150, .56), (.150, .56), (-.150, .56), (-.150, .56), (-.144, .440), (-.144, .440), (-.104, .388), (-.052, .325)]
        for sg in (1, -1):
            o.line([(sg * .110, .262), (sg * .088, .19), (sg * .096, .09)], .7, dk(CREAM, .62))
    else:
        yk = [(0, .330), (0, .330), (.074, .380), (.144, .440), (.144, .440), (.150, .56), (.150, .56), (-.150, .56), (-.150, .56), (-.144, .440), (-.144, .440), (-.074, .380)]
        o.line([(0, .33), (0, .08)], .7, dk(CREAM, .62))
        for sg in (1, -1):
            o.line([(sg * .108, .27), (sg * .084, .19), (sg * .094, .09)], .7, dk(CREAM, .62))
    G['yoke'] = S.poly(o.at(_curve(yk))) & m
    S.shape(G['yoke'], YOKE, .9)


def _mystique_skirt(S, G):
    """The skirt from the belt down, over the body; then the belt, its pouch, and the high collar."""
    o = On(S, G, G['torso'] if G.get('torso') is not None else S.mask())
    _dress(S, G, o)
    o2 = On(S, G, G['torso'] | G['skirt'])
    _belt(o2, .062, .017, (48, 44, 48))
    x = None if o.v == 'left' else .010 if o.v == 'right' else -(o.w(.05) - .040)                       # her right hip: seen from her right, in front and from behind
    if x is not None:
        o2.piece(_curve([(x - .030, .058), (x - .030, .058), (x + .030, .058), (x + .030, .058), (x + .027, -.005), (x + .014, -.018), (x - .014, -.018), (x - .027, -.005)]), (62, 54, 54), .85)
        o2.piece(_curve([(x - .032, .060), (x - .032, .060), (x + .032, .060), (x + .032, .060), (x + .024, .026), (x, .016), (x - .024, .026)]), (48, 44, 48), .8)
    stand(S, G, CREAM, .538, spread=1.30)


def _mystique_arm(S, G, sd, path, rr, m):
    if G.get('yoke') is not None and G.get('torso') is not None and B.unit(G['el' + sd] - G['sh' + sd])[1] > -.6:      # an arm held up: its root never bites into the yoke
        S.shape(G['yoke'] & ~G['stand'], YOKE, .9)
    cuff(S, G, path, rr, m, -.040, -.002, YOKE, grow=.002)


FL.KIT['mystique'] = dict(paint=_mystique, collar=_mystique_skirt, arm=_mystique_arm)


# ------------------------------------------------------------------------------------------------ Nightcrawler
def _night(S, G, m):
    """A dark leather jacket: red piping from collar to hem each side of the zip, a seam across the chest, a dark top in its open neck."""
    o = On(S, G, m)
    if o.side:
        f = o.f
        o.piece([(f(.40) - .012, .385), (f(.40) + .05, .385), (f(.44) + .05, .54), (.0, .54), (f(.45) - .040, .47)], (30, 29, 36))
        o.line([(f(.38) - .040, .395), (f(.30) - .036, .28), (f(.15) - .038, .14), (f(.0) - .034, -.10)], 1.5, PIPE)
        o.line([(-.012, .44), (.000, .30), (-.008, .10), (-.006, -.08)], .7)
        o.line([(f(.10) - .078, .115), (f(.04) - .062, .035)], .8)
        o.line([(-.4, -.050), (.4, -.050)], .75)
        return
    n = _neck_w(G)
    if o.v == 'front':
        o.piece([(-n - .02, .54), (n + .02, .54), (n + .002, .462), (0, .385), (-n - .002, .462)], (30, 29, 36))
        o.line([(0, .385), (0, -.10)], .9)
        for sg in (1, -1):
            o.line([(sg * (n + .012), .455), (sg * .066, .36), (sg * .056, .20), (sg * .060, -.10)], 1.5, PIPE)
            o.line([(sg * .066, .345), (sg * .100, .350), (sg * .134, .359)], .75)
            o.line([(sg * .092, .120), (sg * .122, .035)], .85)
    else:
        o.line([(0, .47), (0, -.10)], .75)
        o.line([(-.140, .336), (-.08, .329), (0, .326), (.08, .329), (.140, .336)], .75)
        for sg in (1, -1):
            o.line([(sg * .108, .33), (sg * .096, .20), (sg * .104, -.10)], 1.5, PIPE)
    o.line([(-.4, -.050), (.4, -.050)], .75)


def _night_collar(S, G):
    """The jacket's own tall collar, turned up and open in front."""
    n, v, g = _neck_w(G), G['view'], G['face']
    c = dk(COAT, 1.25)
    f = lambda y: FL._w(G, y)[1]
    keep = S.mask()

    def leaf(p):
        q = S.poly(body(G, _curve(p) * [g, 1]))
        S.shape(q, c)
        return q
    if v == 'front':                                                 # the black top's neckline runs up under the collar in one line, with no nick at its corners
        q = _curve([(-n * 1.10, .530), (-n * .86, .516), (-n * .5, .501), (0, .499), (n * .5, .501), (n * .86, .516), (n * 1.10, .530)], False)
        keep |= S.poly(body(G, np.vstack([q, [(n * 1.10, .48), (-n * 1.10, .48)]])))      # the shoulder's line never runs over it
        S.fill(keep, (30, 29, 36))
        S.line(body(G, q), 1)
        for sg in (1, -1):
            keep |= leaf([(sg * x, y) for x, y in ((.006, .378), (.006, .378), (n * .70, .438), (n - .002, .490), (n * 1.12, .548), (n * 1.12, .548), (n + .030, .520), (n + .044, .476), (n + .044, .476), (n + .022, .430), (.010, .366), (.010, .366))])
    elif v == 'back':
        keep |= leaf([(-n * 1.42, .470), (-n * 1.42, .470), (-n * 1.18, .530), (-n * 1.18, .530), (0, .522), (n * 1.18, .530), (n * 1.18, .530), (n * 1.42, .470), (n * 1.42, .470), (0, .452)])
    else:
        keep |= leaf([(-.086, .540), (-.086, .540), (-.030, .530), (.022, .520), (.040, .500), (f(.45) - .020, .452), (f(.39) - .004, .382), (f(.39) - .004, .382), (f(.41) - .040, .398), (.020, .446), (-.050, .456), (-.108, .462), (-.108, .462), (-.104, .505)])
    G['stand'] = cv2.dilate(keep, np.ones((int(S.lw) | 1,) * 2, np.uint8))


def _night_arm(S, G, sd, path, rr, m):
    cuff(S, G, path, rr, m, -.052, -.002, dk(COAT, 1.25), grow=.002)


def _tail(S, G):
    """The tail as one tapering curl with a flat spade at its end, from the root of his spine."""
    k, v, g = G['k'], G['view'], G['face']
    a, b, drag = G.get('tail', (0., 0., 0.))
    skin = B.face_of(G['s']).P['col']['skin']
    root = _on(G, -.030)[0]
    fl = G['J']['F'].get('floor', 0.)
    if G['side']:                                                    # out behind him, down, and up again
        o, x0 = -g, FL._w(G, 0.)[2] - .030
        P = [(x0 - .03, .0), (x0 + .050, -.040), (x0 + .135, -.180), (x0 + .190 + .012 * b, -.350), (x0 + .285 + .02 * a, -.455 + .01 * b), (x0 + .395 + .03 * a, -.400 + .02 * b), (x0 + .430 + .045 * a, -.270 + .03 * b), (x0 + .385 + .055 * a, -.165 + .03 * b)]
    else:                                                            # out past his left side, so it is on the right in front and on the left from behind
        o = 1. if v == 'front' else -1.
        P = [(.0, -.040 if v == 'back' else .010), (.022, -.110 if v == 'back' else -.080), (.085, -.230), (.170 + .010 * b, -.365), (.300 + .02 * a, -.440 + .01 * b), (.415 + .03 * a, -.400 + .02 * b), (.455 + .035 * a, -.295 + .02 * b), (.425 + .04 * a, -.225 + .02 * b)]
    up = FL._lift(G)                                                  # sat down it comes up behind the seat, never along the floor
    if up:
        b0 = x0 if G['side'] else .13
        P2 = [(P[0][0], P[0][1]), (b0 + .060, -.020), (b0 + .150, -.070), (b0 + .245, -.045), (b0 + .310 + .01 * b, .050), (b0 + .320 + .02 * a, .175 + .01 * b), (b0 + .275 + .03 * a, .275 + .02 * b), (b0 + .200 + .035 * a, .290 + .02 * b)]
        P = np.array(P) * (1 - up) + np.array(P2) * up
    q = np.array([(o * x, y) for x, y in P])
    u = np.linspace(0, 1, len(q))
    q[:, 0] -= drag * .10 * u ** 1.5
    c = root + _curve(q, False) * k
    c[:, 1] = np.maximum(c[:, 1], fl + .05 * k)
    t = B.along(c)
    r = np.interp(t, [0, .15, .6, 1], [.030, .024, .0165, .0115]) * k
    d = B.unit(c[-1] - c[-6])
    n = np.array([-d[1], d[0]])
    sp = [(-.004, .010), (-.004, .010), (-.012, .034), (-.030, .058), (-.030, .058), (.030, .046), (.075, .022), (.112, 0), (.112, 0), (.075, -.022), (.030, -.046), (-.030, -.058), (-.030, -.058), (-.012, -.034), (-.004, -.010), (-.004, -.010)]
    m = S.tube(c, r, start=v != 'back', end=True)
    S.poly(_curve(np.array([c[-1] + (d * x + n * y) * k for x, y in sp])), m)
    if v == 'back':                                                  # it comes out from under the jacket
        m = m & ~G['torso']
    S.shape(m, skin, soft=1.2 * S.ss)


def _night_behind(S, G):
    """Behind his neck in front: the inside of the turned-up collar, so no page shows between neck and collar. Then the tail."""
    if G['view'] == 'front':
        n = _neck_w(G)
        S.shape(S.poly(body(G, _curve([(-n * 1.12, .548), (-n * 1.12, .548), (0, .540), (n * 1.12, .548), (n * 1.12, .548), (n + .030, .47), (n + .030, .47), (-n - .030, .47), (-n - .030, .47)]))), dk(COAT, .72))
    if G['view'] != 'back':
        _tail(S, G)


FL.KIT['night'] = dict(paint=_night, collar=_night_collar, arm=_night_arm, behind=_night_behind, over=lambda S, G: _tail(S, G) if G['view'] == 'back' else None)

for _n, _s in PEOPLE.items():
    B.CAST[_n] = dict(style='none', skin=B.SK, hair=(40, 34, 32), brow=(40, 34, 32), **_s)

if __name__ == '__main__':
    for _n in PEOPLE:
        _m = FL.proportions(_n)
        print(_n, {a: round(b, 2) if a != 'faults' else b for a, b in _m.items()})
