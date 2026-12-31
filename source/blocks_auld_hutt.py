#!/usr/bin/env python3
"""MAP  blocks_auld_hutt: Prince Andrew as a great slug-bodied creature, and the gold gowns of the five fed-up women chained to him (Auld Lang Syne, 31 Dec 2026; from our film Andrew the Hutt).
HE is the joke, never they: floor-length, high-necked, long-sleeved gowns, ordinary standing poses, bored faces. Our own creature: a garden slug's skirt and tail, a shirt collar and tie; nothing traced from anyone's film.

  In a people file, one line:   flat: hutt gown [cuff L | cuff R]     the gold gown with its red trim and a plain iron cuff on that wrist (R if left out)
  creature(S, x, z, u, t, ex, ...) .. him on a blocks_flat.Sheet: x, z the middle of his foot in metres; u his size (1: 3.2 m high); breathes and sways by t; ex: a mouth and a face (blocks_speech.Lips.at gives it)
  extra(F, t) ....................... for a film's own extra(t): him on his platform and the chains, wherever the shot's place has a piece `hutt platform`. F: film_plan's FROM_PLAN
  SINGS[0] .......................... how his mouth is worked out: None: the plan's lines said by `andrew` move it (a line of the plan by somebody the shot's `people:` leaves out), and with no such line it
                                      sings slow open notes by itself; or a function t -> dict(say=.., jaw=..) or {}
  SWAY[0] ........................... seconds for one sway, there and back (4.4); or a function t -> -1 (his left of the picture) to 1: the film's shared sway goes here
  LOOK[0] ........................... a function t -> dict(look=(x, y), brow=.., lids=..), or None: his own slow looks
He faces us only: no side or back view, no walk. His head stays flat and front on (it leans with the sway); his eyes look anywhere. His arms are his own two short ones: he cannot link hands.

    python3 source/blocks_auld_hutt.py OUT.png [T]      him alone
"""
import math
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blocks_body as B                  # noqa: E402
import blocks_face as BF                 # noqa: E402
import blocks_flat as FL                 # noqa: E402
import blocks_shapes  # noqa: E402,F401
import houseline                         # noqa: E402
import rustic                            # noqa: E402
from arceus import curve                 # noqa: E402
from blocks_dd_b import On, cuff, stand  # noqa: E402

GOLD, RED, IRON = (214, 172, 74), (146, 34, 44), (92, 94, 102)
SAND, BELLY, SPOT, FOLD, FOOT = (201, 164, 118), (232, 206, 160), (174, 134, 92), (158, 120, 84), (184, 146, 102)
SHIRT, TIE = (238, 236, 230), (34, 34, 42)
CRUST, CHEESE, HAM = (190, 128, 66), (240, 196, 96), (178, 58, 46)
SINGS, SWAY, LOOK = [None], [4.4], [None]
dk = B.dk
C = 'c'                                  # a corner, in a list of points for curve()


# ================================================================================================ the gown
def _gown(S, G, m):
    o, n = On(S, G, m), FL._neck_w(G)
    if o.side:
        o.piece([(-.5, .035), (.5, .035), (.5, -.020), (-.5, -.020)], RED, .8)
        return
    yoke = [(-.5, .7), (.5, .7), (.5, .425), (.16, .405), (0, .392), (-.16, .405), (-.5, .425)]
    o.line(yoke[2:], .8)                                                    # a plain seam across the chest: a yoke, up to the neck
    o.line([(0, .392), (0, .06)], .7)
    o.piece([(-.5, .050), (.5, .050), (.5, -.012), (-.5, -.012)], RED, .8)


def _gown_collar(S, G):
    if G['side'] and G.get('torso') is not None:
        _gown(S, G, G['torso'] & ~G['skirt'] if G.get('skirt') is not None else G['torso'])
    stand(S, G, RED, .548, .470, 1.18)


def _gown_arm(S, G, sd, path, rr, m):
    cuff(S, G, path, rr, m, -.075, -.026, RED, .8)
    if sd in G['s'].get('chained', 'R'):                                    # a plain iron cuff over the sleeve's end, and the ring the chain is on
        cuff(S, G, path, rr, m, -.036, -.002, IRON, .9, grow=.008)
        p = path[-1] + np.array([0, -.010]) * G['k']
        S.shape(S.disc(p, .013 * G['k']), IRON, .8)


def _folds(S, G, m, A, B_):
    """The skirt: a red sash at the waist, long soft folds, a red band round the hem; A, B_: its two edges, waist to hem. (No red panel down the front, as the old film had: against the red platform it read as a gap
    between two trouser legs.)"""
    n = len(A)
    at = lambda x, i: A[i] + (B_[i] - A[i]) * x                             # noqa: E731
    for x, y0, y1 in ((.22, .34, .94), (.40, .20, .94), (.60, .26, .94), (.79, .38, .94)):
        q = [at(.5 + (x - .5) * (.72 + .28 * i / n), i) for i in range(int(n * y0), int(n * y1))]
        if len(q) > 2:
            S.line(np.array(q), .7, dk(GOLD, .62), clip=m)
    out = .02 * G['k']
    for i0, i1 in ((0, max(2, int(n * .055))), (int(n * .935), n)):
        a, b = [A[i] for i in range(i0, i1)], [B_[i] for i in range(i0, i1)]
        S.shape(S.poly(np.array([q + [-out, 0] for q in a] + [q + [out, 0] for q in b[::-1]])), RED, .8, clip=m)


FL.KIT['hutt_gown'] = dict(paint=_gown, collar=_gown_collar, arm=_gown_arm)


def dress_as(s, line):
    """`flat: hutt gown` on a CAST entry: floor-length, high-necked, long-sleeved."""
    import blocks_skirts as SK
    w = line.split()
    if w[:2] != ['hutt', 'gown'] or len(w) not in (2, 4):
        raise ValueError(f'flat {line!r}: hutt gown, or hutt gown cuff L (or R)')
    s = SK.dress(s, GOLD, long=1.03, flare=.12)
    for k in ('short', 'seam'):
        s.pop(k, None)
    s.update(wear='plain_jumper', kit='hutt_gown', top=GOLD, chained=w[3] if len(w) == 4 else 'R', shoe=(46, 36, 38), tights=(46, 36, 38))
    s['skirt'] = dict(s['skirt'], print=_folds)
    return s


# ================================================================================================ his head
_FACE = {}


def _face():
    """Andrew's own traced head (references/faces/andrew), spread sideways from the cheeks down, the mouth much wider."""
    if 'f' not in _FACE:
        P = BF.load('andrew')
        P = dict(P, push=P['push'] + [dict(at=(0, 205), r=(420, 105), s=(1.86, 1.0)), dict(at=(0, -20), r=(420, 160), s=(1.16, 1.0))])
        _FACE['f'] = BF.Face(P)
    return _FACE['f']


WIDE = {}


def _wide():
    """Milburn's ten mouths, as everybody's, only much wider: a slow slug's gape."""
    if not WIDE:
        for n, (gob, bent, teeth, tongue) in BF.Draw.MILBURN.items():
            kx, ky = (1.55, 1.25) if n in 'OUW' else (2.05, 1.12)
            f = lambda q: None if q is None else tuple(np.array(q) * [kx, ky, kx, ky]) if isinstance(q, tuple) else [(x * kx, y * ky) for x, y in q]      # noqa: E731
            WIDE[n] = (f(gob), bent, f(teeth), f(tongue))
    return WIDE


_HEADS = {}


def _head(ex, scale, pen):
    """His head as a picture: (RGBA, its box in the head's units), kept, since he holds a look."""
    key = (tuple(sorted((k, tuple(np.round(v, 2)) if isinstance(v, tuple) else round(float(v), 2)) for k, v in ex.items())), round(scale, 4), pen)
    if key not in _HEADS:
        if len(_HEADS) > 60:
            _HEADS.clear()
        F, was = _face(), BF.Draw.MILBURN
        BF.Draw.MILBURN = _wide()
        try:
            im, _, box = F.layer(np.eye(3), scale, dict(ex), line=pen)
        finally:
            BF.Draw.MILBURN = was
        _HEADS[key] = np.asarray(im), box
    return _HEADS[key]


CHIN = 232.                              # the lowest of his jowls, in the head's units
UNIT = .00318                            # metres a unit: the head is 1.45 m tall


# ================================================================================================ his body
def _sway(t):
    s = SWAY[0]
    return float(s(t)) if callable(s) else math.sin(2 * math.pi * t / s)


def _breath(t):
    """0 out, 1 in: in slower than out, never quite the same twice."""
    u = (t / 3.9 + .06 * math.sin(t * .7)) % 1
    return .5 - .5 * math.cos(math.pi * u / .58) if u < .58 else .5 + .5 * math.cos(math.pi * (u - .58) / .42)


BODY = [(-2.30, .10), (-2.42, .24), (-2.40, .42), (-2.28, .50), (-2.12, .44), (-1.86, .42), (-1.50, .52), (-1.14, .76), (-.84, 1.08), (-.62, 1.42), (-.46, 1.76), (-.26, 2.04), (.02, 2.22), (.46, 2.30), (.90, 2.22),
        (1.18, 2.02), (1.36, 1.74), (1.48, 1.40), (1.62, 1.02), (1.72, .64), (1.74, .30), (1.66, .06, C), (1.66, .06, C), (-2.10, .05, C)]
FRONT = [(.02, .06, C), (-.10, .40), (-.13, .80), (-.06, 1.22), (.10, 1.58), (.46, 1.72), (.84, 1.58), (1.04, 1.22), (1.14, .80), (1.12, .40), (1.02, .06, C)]
SPOTS = [(-1.94, .30, .055), (-1.66, .36, .045), (-1.44, .28, .065), (-1.20, .52, .05), (-1.02, .34, .06), (-.90, .74, .07), (-.68, .50, .05), (-.58, .98, .06), (-.42, .72, .045), (-.36, 1.30, .055), (-.30, 1.02, .04), (1.30, 1.30, .05),
         (1.44, 1.02, .06), (1.32, .74, .045), (1.52, .52, .055), (1.34, 1.60, .04)]


def creature(S, x, z, u, t, ex=None, shadow=True):
    """Him on the sheet. Returns the places other things need: dict(fist=(x, z)) of the hand that holds the chains, dict(ring) likewise."""
    sw, br = _sway(t), _breath(t)
    bare = S.im.copy()

    def W(p, lean=1.):
        """His own metres -> the sheet's: the breath swells his front, the sway bends him over more the higher up."""
        p = np.atleast_2d(np.asarray(p, float))[:, :2].copy()
        h = np.clip(p[:, 1] / 2.3, 0, 1.5)
        mid = np.exp(-((p[:, 1] - .95) / .75) ** 2)
        p[:, 0] = .5 + (p[:, 0] - .5) * (1 + .022 * br * mid * (p[:, 0] > -.8)) + lean * sw * .13 * h ** 1.5
        p[:, 1] = p[:, 1] * (1 + .012 * br) - .02 * abs(sw) * h
        return p * u + [x, z]

    def cut(pts, closed=True):
        q = curve([(a * 100, b * 100, *c) for a, b, *c in pts], closed)
        return np.asarray(q, float)[:, :2] / 100.
    if shadow:
        S.fill(S.poly(W(np.c_[-.35 + 2.22 * np.cos(np.linspace(0, 6.28, 50)), .045 + .085 * np.sin(np.linspace(0, 6.28, 50))], 0)), (74, 16, 26))
        bare = S.im.copy()
    # the foot: a slug's soft frilled skirt, under everything; it ripples along slowly
    k = np.linspace(0, 1, 120)
    end = np.minimum(1, np.minimum(k, 1 - k) / .02) ** .5                   # rounded off at both ends
    S.shape(S.poly(W(np.vstack([np.c_[-2.30 + 4.10 * k, .06 + .10 * end], np.c_[1.80 - 4.10 * k, .06 - (.034 + .014 * np.sin(k * 74 - t * .9)) * end]]), 0)), FOOT, .9)
    # the body, its spots and its folds
    m = S.poly(W(cut(BODY)))
    S.shape(m, SAND, 1.)
    for i, (a, b, r) in enumerate(SPOTS):
        g = np.linspace(0, 2 * np.pi, 22)[:-1]
        rr = r * (1 + .16 * np.sin(3 * g + i) + .10 * np.sin(2 * g + 2 * i))
        S.fill(m & S.poly(W(np.c_[a + 1.25 * rr * np.cos(g), b + .85 * rr * np.sin(g)])), SPOT)
    for q in ([(-1.62, .52), (-1.52, .34), (-1.54, .20)], [(-1.16, .78), (-1.02, .52), (-1.06, .30)], [(-.78, 1.20), (-.62, .92), (-.64, .60)], [(1.56, 1.14), (1.40, .92), (1.36, .62)]):
        S.line(W(cut(q, False)), .8, FOLD)
    f = S.poly(W(cut(FRONT)))
    S.shape(f, BELLY, .9, clip=m)
    for b, a0, a1, d in ((1.32, .10, .92, .06), (1.02, .00, 1.02, .07), (.72, -.05, 1.07, .07), (.42, -.02, 1.04, .06), (.19, .06, .98, .04)):      # the rolls of his front
        a = np.linspace(a0, a1, 30)
        S.line(W(np.c_[a, b - d * np.sin(np.pi * (a - a0) / (a1 - a0))]), .8, FOLD, clip=f)
    # the collar and the tie, small, under his chins
    top = 1.62
    S.shape(S.poly(W([(.435, top - .10), (.565, top - .10), (.550, top - .21), (.450, top - .21)])), TIE, .9)
    S.shape(S.poly(W([(.452, top - .21), (.548, top - .21), (.590, top - .66), (.500, top - .76), (.410, top - .66)])), TIE, .9)
    for sg in (-1, 1):
        S.shape(S.poly(W([(.5 + sg * .02, top - .10), (.5 + sg * .50, top + .16), (.5 + sg * .46, top - .02), (.5 + sg * .20, top - .25)])), SHIRT, .9)
    # his arms: short, thick, soft; circle hands
    lift = .5 + .5 * math.sin(2 * math.pi * t / 7.3 + 1.)
    slim = cv2.erode(m, np.ones((3, 3), np.uint8), iterations=max(1, int(S.lw)))
    fist = np.array([-.06, 1.05])
    P_ = np.array([1.70, 1.66 + .10 * lift])                                # the pizza hand comes up a little and goes down
    E1, E2 = np.array([-.62, 1.16]), np.array([1.90, 1.16 + .03 * lift])

    def limb(a, b, r0, r1, root=False):
        q = np.linspace(a, b, 24)
        r = np.linspace(r0, r1, 24) * u
        S.shape(S.tube(W(q), r, end=not root), SAND, .95)
        if root:                                                            # the shoulder grows out of him: no line across it
            S.fill(S.tube(W(q[:15]), r[:15] * np.linspace(1.12, .86, 15)) & slim, SAND)
    limb(np.array([-.24, 1.66]), E1, .215, .165, True)
    limb(E1, fist, .160, .118)
    S.fill(S.disc(W(E1)[0], .140 * u), SAND)
    S.shape(S.disc(W(fist)[0], .138 * u), BF_SKIN, .95)
    limb(np.array([1.20, 1.66]), E2, .215, .165, True)
    _pizza(S, W, P_, u)
    limb(E2, P_, .160, .118)
    S.fill(S.disc(W(E2)[0], .140 * u), SAND)
    S.shape(S.disc(W(P_)[0], .138 * u), BF_SKIN, .95)
    # his head
    px = S.px * UNIT * u                                                    # the sheet's dots to a unit of the head
    im, box = _head(ex or {}, px, S.lw)
    base = W([(.5, 1.50)])[0]
    ang = -5.0 * sw
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    p0 = S.pt(base)
    M = np.array([[1, 0, box[0] * px], [0, 1, (box[1] - CHIN) * px]])       # the picture's dots -> from his chin
    R = np.array([[c, s], [-s, c]])
    M = np.c_[R @ M[:, :2], R @ M[:, 2] + p0]
    a = cv2.warpAffine(im, M.astype(np.float32), (S.W, S.H), flags=cv2.INTER_AREA if px < 1 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0)).astype(np.float32)
    al = a[..., 3:4] / 255.
    on = al[..., 0] > 0
    S.im[on] = np.round(S.im[on] * (1 - al[on]) + a[..., :3][on] * al[on]).astype(np.uint8)
    rustic.thing(S, bare, tuple(W([(.5, 1.)], 0)[0]), 0.)
    return dict(fist=W(fist)[0])


BF_SKIN = (233, 182, 164)


def _pizza(S, W, at, u):
    """A slice of pizza held by its crust, point up to his mouth."""
    g = math.radians(14)
    r = np.array([[math.cos(g), -math.sin(g)], [math.sin(g), math.cos(g)]])
    f = lambda pts: W(np.asarray(pts, float) @ r.T + at)                    # noqa: E731
    S.shape(S.poly(f([(-.20, .06), (.20, .06), (.03, .60), (-.02, .61)])), CHEESE, .9)
    for x, y, q in ((-.07, .18, .055), (.08, .25, .052), (.00, .42, .042)):
        S.shape(S.disc(f([(x, y)])[0], q * u), HAM, .7)
    S.shape(S.poly(f([(-.235, .00), (-.215, .10), (.215, .10), (.235, .00), (.20, -.03), (-.20, -.03)])), CRUST, .9)


# ================================================================================================ the chains
def chain(S, a, b, sag, link=.075, size=1.):
    """A hanging chain from a to b (metres on the sheet): links alternately flat on and edge on."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    k = np.linspace(0, 1, 160)[:, None]
    p = a + (b - a) * k + np.array([0, -1.]) * sag * 4 * k * (1 - k)
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    n = max(3, int(L[-1] / link))
    s = np.linspace(0, L[-1], n + 1)
    q = np.stack([np.interp(s, L, p[:, j]) for j in (0, 1)], 1)
    d = np.gradient(q, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
    g = np.linspace(0, 2 * np.pi, 15)[:-1]
    for i, (c, e) in enumerate(zip(q, d)):
        w = (.027 if i % 2 == 0 else .012) * size
        o = np.array([-e[1], e[0]])
        E = lambda m_: c + np.outer(np.cos(g) * link * .66 * m_, e) + np.outer(np.sin(g) * w * m_, o)          # noqa: E731
        S.shape(S.poly(E(1.)), IRON, .7, soft=.6 * S.ss)
        if i % 2 == 0 and w * S.px > 3 * S.ss:                              # near enough to see: the hole in the link
            S.fill(S.poly(E(.48)), (52, 40, 44))
    return p


# ================================================================================================ in a film
def song(t):
    """Slow open notes, when no line of his is in the plan: a held mouth, swapped."""
    n = ('A', 'O', 'a', 'M', 'A', 'E', 'O', 'U', 'M', 'A', 'a', 'O', 'E', 'rest')
    i = int(t / .42)
    import blocks_speech as BS
    c = n[(i * 5 + i // 14) % len(n)]
    return dict(say=BS.CUT.index(c) + 1, jaw=BS.OPEN[c])


def _mouth(F, t):
    if SINGS[0] is not None:
        return dict(SINGS[0](t) or {})
    if any(ln.get('who') == 'andrew' for ln in F.lines) and 'andrew' in F.actor:
        return {k: v for k, v in next(iter(F.actor['andrew'].values())).lips(t)[0].items()}
    return song(t)


def looks(t):
    """Where he looks and how: heavy, pleased with himself; held, then swapped. He glances down at the row, then back to us."""
    if LOOK[0] is not None:
        return dict(LOOK[0](t) or {})
    u = t % 11.
    e = dict(look=(0, 0), brow=.15, lids=.84)
    if 4.0 <= u < 5.6:
        e = dict(look=(-.7, .55), brow=.55, lids=.80)
    elif 8.2 <= u < 9.4:
        e = dict(look=(.55, .55), brow=.05, lids=.72)
    if (t % 4.7) > 4.55:
        e['lids'] = 0.
    return e


def extra(F, t):
    """[(metres from the lens, draw(img), key)]: him on `hutt platform`, and a chain from his fist to the cuff of everyone in the shot who wears one."""
    st = F.state(t)
    b = next((q for q in F.pieces(st['view']) if q.it['kind'] == 'hutt platform'), None)
    if b is None:
        return []
    z, cx, cy = st['cam']
    lens, _ = F.level(st['view'])
    a = b.it.get('raw', {})
    sx, d = F.seen(st['view'], b.mid[0], b.mid[1])
    d -= .15                                                                # he lies on the front half of it
    X, Y = lens.foot(sx, d, b.z1)
    ppm = lens.ppm(d)
    ex = dict(looks(t), **_mouth(F, t))
    fist = []

    def sheet(img, X, Y, ppm, box):
        """A sheet over a part of the picture (box: metres round (0, 0), which is X Y in the film's dots)."""
        k = img.size[0] / 1080.
        q = ppm * z * k
        x0, y0 = ((X - cx) * z + 540) * k, ((Y - cy) * z + 960) * k
        l_, r_, lo, hi = max(0, int(x0 + box[0] * q)), min(img.size[0], int(x0 + box[1] * q) + 1), max(0, int(y0 - box[3] * q)), min(img.size[1], int(y0 - box[2] * q) + 1)
        if r_ - l_ < 4 or hi - lo < 4:
            return None, None
        at = ((l_ + r_) / 2 - x0) / q, (y0 - (lo + hi) / 2) / q
        S = FL.Sheet((r_ - l_, hi - lo), at, q, bg=np.asarray(img.crop((l_, lo, r_, hi)).convert('RGB')), ss=2 if k > .9 else 3)
        S.lw = houseline.nib(S.px, S.ss, k)
        S.page = k
        return S, (l_, lo)

    def him(img):
        from PIL import Image
        S, at = sheet(img, X, Y, ppm, (-2.75, 2.35, -.12, 3.5))
        if S is None:
            return
        g = creature(S, 0., 0., 1., t, ex)
        img.paste(Image.fromarray(S.done()), at)
        fist[:] = [g['fist']]
    who = [p for p in st['people'] if B.CAST.get(p['who'], {}).get('kit') == 'hutt_gown']
    if not who:
        return [(d, him, 'hutt', round(t, 3), sorted((k, str(v)) for k, v in ex.items()))]
    near = max(p['d'] for p in who) + .06

    def chains(img):
        """In the plane just behind the row: his fist seen from the lens, brought to it."""
        import blocks_people as P
        from PIL import Image
        S, at = sheet(img, 540., 960., 200., (-2.8, 2.8, -4.9, 4.9))
        if S is None:
            return
        bare = S.im.copy()
        e = fist[0] if fist else np.array([-.06, 1.07])
        A = np.array([X + e[0] * ppm - 540., 960. - (Y - e[1] * ppm)]) / 200.
        for i, p in enumerate(sorted(who, key=lambda p: p['X'])):
            G = P.laid(p['who'], p['f'], p['view'])
            w = np.asarray(G['wr' + B.CAST[p['who']]['chained']], float)
            E = np.array([p['X'] + w[0] / p['m'] - 540., 960. - (p['Y'] - w[1] / p['m'])]) / 200.
            m = 1. / p['m'] / 200.
            chain(S, A, E, .16 + .05 * (i % 3) + .012 * math.sin(1.7 * t + i), .070 * m, m)
        S.shape(S.disc(A, .138 * ppm / 200.), BF_SKIN, .95)                 # his fist closed round them, over their ends
        rustic.thing(S, bare, (0., 0.), 0.)
        img.paste(Image.fromarray(S.done()), at)
    return [(d, him, 'hutt', round(t, 3), sorted((k, str(v)) for k, v in ex.items())), (near, chains, 'chains', round(t, 3))]


if __name__ == '__main__':
    from PIL import Image
    t_ = float(sys.argv[2]) if len(sys.argv) > 2 else .8
    rustic.wear('rough') if hasattr(rustic, 'wear') else None
    S_ = FL.Sheet((1080, 760), (-.25, 1.55), 205., bg=(122, 92, 88), ss=2)
    S_.lw = houseline.nib(S_.px, 2, 1.)
    creature(S_, 0., 0., 1., t_, dict(looks(t_), **song(t_)))
    Image.fromarray(S_.done()).save(sys.argv[1])
