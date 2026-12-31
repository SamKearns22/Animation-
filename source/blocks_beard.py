"""MAP  blocks_beard: beards and facial hair as flat HAIR (Sam, 24 Dec: "The beard still look strange as it's one thick coloured block"; his Y the same day). Every head that has a
`beard` in its trace, or an invented one, gets it by itself: blocks_face (front) and blocks_side (side) call it; a film does nothing.

One beard, two views. Every piece is worked out once as (angle round the face, height): 0 under the nose, about 90 the sideburn, the way a trace's `beard` edge is written. The front view and
the side view each only place those pieces.

  what makes it hair ... the moustache is a piece of its own, a little darker, and goes with the mouth's corners; no pen line on the cheek: the beard ends there in short curved hairs of its own
                         colour; a slightly uneven bottom edge; a few long strands that follow how it grows; a sideburn runs on into short hair of the same colour. Flat colours, one even line outside.
  never ................ bare patches under the lip ("blank kidney bean shapes"), a lighter band along the cheek or saw teeth ("rudimentary"), a gap between beard and long hair (all Sam, 24 Dec)
  kinds ................ beard=dict(kind=...): full (no word needed), stubble, tache (alone: over the lip), goatee, long; edge, foot, thick as before
  sheet ................ python3 source/blocks_beard.py OUT.jpg     every kind, front and side
  pieces(P, F, side, ex) one half of it          front_shape, front, front_over, front_join: blocks_face          side, side_over, side_join: blocks_side          lips(P): a mouth redder than the skin inside a beard
"""
import os
import sys

import cv2
import numpy as np
from scipy.interpolate import PchipInterpolator

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blocks_face as BF

mix = lambda a, b, t: tuple(int(round(p + (q - p) * t)) for p, q in zip(a, b))
K = dict(stubble=.25, long=78, hair=8, gap=3.1, tuft=3.5)      # stubble: how much of the hair's colour a shaved chin has; long: how far a long beard hangs below the chin; hair: how long the short hairs of the cheek's edge are; gap: from one to the next; tuft: the points along the bottom


def bend(q, u=np.linspace(0, 1, 24)[:, None]):
    """One plain bow through three points."""
    a, m, b = q; k = 2 * m - (a + b) / 2
    return (1 - u) ** 2 * a + 2 * u * (1 - u) * k + u * u * b


def seeded(P, side):
    return np.random.RandomState(int(abs(P['mouth_y']) * 7 + len(P['beard']['edge']) * 13 + side * 101))


def hairs(q, size, gap, rs, back=1):
    """Short hairs along the curve q (n, 2): each a thin curved sliver rooted under the edge, lying up and back towards the ear, over the one before. No two the same."""
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; out, s = [], gap * .3; u = np.linspace(0, 1, 9)
    while s < d[-1]:
        p = np.array([np.interp(s, d, q[:, 0]), np.interp(s, d, q[:, 1])]); fade = min(1., .45 + s / 30)
        l = size * rs.uniform(.65, 1.25) * fade; w = gap * rs.uniform(.75, 1.05); a = rs.uniform(-.16, .16) + .30
        root = p + [0, size * .55]; tip = p + np.array([back * np.sin(a) * .8, -np.cos(a)]) * l; bow = (root + tip) / 2 + [-back * l * .16, 0]
        c = np.outer((1 - u) ** 2, root) + np.outer(2 * u * (1 - u), bow) + np.outer(u * u, tip); h = w * (1 - u ** 1.5)[:, None] * [[1, 0]]
        out.append(np.vstack([c - h, (c + h)[::-1]])); s += gap * rs.uniform(.7, 1.3)
    return out


def pieces(P, F, side=1, ex={}):
    """One half of the beard, all as (angle, height): full (runs on below the jaw), tache, strands."""
    b = P['beard']; e = np.array(b['edge'], float); f = PchipInterpolator(e[:, 0], e[:, 1]); my = P['mouth_y']; rs = seeded(P, side)
    M = P['mouth']; w = max(abs(M['ot'][0][0]), abs(M['ot'][-1][0])); wa = float(np.degrees(np.arctan2(w, F.Z(np.array([w * 1.]), np.array([my * 1.]))[0] + 60)))      # the mouth's corner, as an angle
    lo = max(y for _, y in M['ob']); hi = min(y for _, y in M['ot'])
    T = {'wa': wa}
    foot = [y for x, y in b['edge'] if x > 95 and y < 45]
    end = 118. if foot else e[-1, 0]
    a = np.linspace(wa * .9, end, 90); y = f(a)
    if foot:                                                          # up the cheek in one hollow sweep to the hair before the ear
        y0, a0 = f(wa * .9), wa * .9
        u = (a - a0) / (92 - a0); y = np.where(a < 92, np.minimum(y0 + 6 + (min(foot[0], 0) - y0) * np.clip(u, 0, 1) ** 1.75, 999), min(foot[0], 0) - (a - 92) * 1.2)
        y = np.maximum(y, -12 - np.clip(a - 92, 0, 40) * .3)              # a sideburn starts beside the ear, not beside the brow
    K_ = kind(P)
    if K_ == 'goatee':                                                # only round the mouth and on the chin: down the traced edge from the moustache
        end = e[-2, 0]; a = np.linspace(wa * .9, end, 60); y = f(a)
    top = np.stack([a, y], 1)
    down = [(end, 330), (0, 330)]
    T['full'] = np.vstack([[(0, f(0) + 7)], [(wa * .35, f(5) + 6)], [(wa * .8, (f(16) + my) / 2 - 3)], top, down]); T['top'] = top      # (it lies on under the moustache: a smile opens no gap above the lip)
    T['size'] = K['hair'] * (.45 if K_ == 'goatee' else 1); T['edge'] = hairs(top, T['size'], K['gap'], rs)
    # the moustache: from under the nose out over the corner of the mouth, its lower edge in points
    up = BF.smooth([(0, f(0) + 4), (5, f(5) + 1), (wa * .40, f(min(wa * .40, 16)) + 1), (wa * .80, (f(16) + my) / 2 - 7), (wa * 1.12, my - 1), (wa * 1.30, my + 13), (wa * 1.33, my + 24)], 50)
    dn = BF.smooth([(wa * 1.33, my + 24), (wa * 1.18, my + 13), (wa * 1.02, my + 2), (wa * .80, my - 3), (wa * .45, hi + 1), (4, hi + 1.5), (0, hi + .5)], 50)
    k = dn[::-1]                                                       # one plain curve: points along it came out as stairs
    T['tache'] = np.vstack([up, k[::-1]]); T['tache_line'] = k
    if K_ == 'tache' and 'foot' in b:                                 # a big moustache with a shape of its own
        ft = np.array(b['foot'], float); g = PchipInterpolator(ft[:, 0], ft[:, 1]); x = np.linspace(0, e[-1, 0], 40); k = np.stack([x, np.maximum(g(x), f(x))], 1)
        T['tache'] = np.vstack([np.stack([x, f(x)], 1), k[::-1]]); T['tache_line'] = k
    r = lambda q: np.array(q, float) + [rs.uniform(-3, 3), rs.uniform(-4, 4)]
    T['strands'] = [r(q) for q in ([(85, 52), (82, 78), (74, 104)], [(70, 88), (65, 110), (55, 131)], [(58, 126), (52, 142), (43, 157)], [(29, 146), (25, 160), (18, 172)], [(9, 150), (8, 163), (5, 175)])]
    T['tache_strands'] = [np.array(q, float) for q in ([(wa * .42, f(16) + 6), (wa * .72, my - 12), (wa * .92, my - 1)],)]
    if K_ == 'goatee':                                                # the moustache's ends run into the strip beside the mouth, never past it
        lim = lambda q: np.stack([np.minimum(q[:, 0], np.interp(q[:, 1], y, a) - .2 + np.maximum(0, my + 14 - q[:, 1]) * .8), q[:, 1]], 1)
        T['tache'], T['tache_line'] = lim(T['tache']), lim(T['tache_line'])
        T['strands'] = [r(q) for q in ([(wa * .95, 158), (wa * .85, 168), (wa * .66, 178)], [(8, 160), (7, 170), (5, 179)])] if not bare(P) else []
    if K_ == 'tache' and 'foot' in b:
        n = e[-1, 0]; T['tache_strands'] = [np.array([(u * .55 * n, f(u * .55 * n) + 9), (u * .86 * n, (f(u * .8 * n) + g(u * .8 * n)) / 2), (u * n, g(u * n) - 7)]) for u in (.18, .42, .66, .86)]
    sm, wd, pk, jw = (ex.get(k, 0) for k in ('smile', 'wide', 'pucker', 'jaw'))
    for k in ('tache', 'tache_line', 'tache_strands'):                 # the moustache goes where the mouth's corners go
        w_ = lambda q: np.stack([q[:, 0] * (1 + .16 * wd + .10 * max(sm, 0) - .34 * pk - .10 * jw), q[:, 1] - sm * 13 * np.clip(q[:, 0] / wa, 0, 1.1) ** 2], 1)
        T[k] = [w_(q) for q in T[k]] if k == 'tache_strands' else w_(T[k])
    return T


def alike(P):
    """Hair and beard near enough one colour, and the hair short: a sideburn then runs on into the hair with no line across it."""
    c = P['col']
    if kind(P) not in ('full', 'long'):
        return False
    return np.abs(np.subtract(c.get('beard', c['hair']), c['hair'])).max() < 32


def colours(P):
    c = P['col']; b = c.get('beard', c['hair'])
    if kind(P) == 'stubble':                                          # one thin flat colour, skin and hair together
        b = mix(c['skin'], b, K['stubble'])
    light = sum(b) > 330
    return dict(full=b, tache=tuple(c.get('tache') or mix(b, (18, 14, 14), .19)), strand=tuple(c.get('beard_strand') or (mix(b, (18, 14, 14), .34) if light or sum(b) > 190 else mix(b, (255, 236, 214), .22))), ink=mix(b, BF.INK, .62))      # (a trace may name its own: Brand's dark moustache on a grey beard)


def kind(P):
    """full, stubble, tache, goatee or long: a trace's or blocks_folk's beard=dict(kind=...); with no word its shape tells: a foot is a moustache, an edge that runs down off the face a goatee, else full. None: no beard."""
    b = P.get('beard')
    if not b or P.get('knit'):
        return None
    return b.get('kind') or ('tache' if 'foot' in b else 'full' if b['edge'][-1][1] < 200 else 'goatee')


def hairy(P):
    return kind(P) is not None


def bare(P):
    """Skin or a tuft that a trace lays over its beard (Mackie: the bare chin inside the ring, the tuft under the lip)."""
    return [q for q in P.get('shades', []) if q.get('over')]


def tufts(m, per, at, size, wide, down=1, slant=0.):
    """Points along the bottom of a mask: polygons in its own dots. per: dots a head unit; at: where, in dots."""
    out = []
    for i, x in enumerate(at):
        x = int(round(x)); w = int(wide * per * (.85 + .3 * (i * 37 % 10) / 10) / 2)
        if x - w < 1 or x + w >= m.shape[1] - 1:
            continue
        y = [np.flatnonzero(m[:, q]).max() if m[:, q].any() else -1 for q in (x - w, x, x + w)]
        if min(y) < 0:
            continue
        L = size * per * (.8 + .4 * (i * 53 % 10) / 10); t = np.array([2. * w, y[2] - y[0]]); n = np.array([-t[1], t[0]]) / np.hypot(*t)
        tip = np.array([x, y[1]]) + n * L + np.array([slant * per * np.sign(m.shape[1] / 2 - x) if slant < 0 else slant * per, 0])
        a, b = np.array([x - w, y[0] - 3 * per]), np.array([x + w, y[2] - 3 * per])
        bow = lambda p, u=np.linspace(0, 1, 7)[:, None]: (1 - u) ** 2 * p + 2 * u * (1 - u) * (p * .45 + tip * .55 + n * -.0 * L) + u * u * tip
        out.append(np.vstack([bow(a), bow(b)[::-1]]))
    return out


def lips(P):
    """An invented man's mouth was the skin's own tan, a shade darker: inside a beard it read as a bare grey patch. A mouth is redder than the skin."""
    c = P['col']; a, b = c['skin'], c['lip']
    if not hairy(P) or b[0] - b[1] > (a[0] - a[1]) * 1.25:
        return P
    q = mix(c.get('shade', a), (188, 84, 80), .52); return {**P, 'col': {**c, 'lip': q, 'lip_low': q}}


def front_shape(d):
    """The front view's first step, once it is known which dot is skin and which is beard: one outline round both, a few points along the bottom."""
    d.on = hairy(d.P) and d.R[2, 2] > .87            # facing us, and turned or nodding as far as a front head goes (25 and 14 degrees: at .97 Thor's beard flicked back to the old one whenever he glanced aside); the back of a head keeps the plain beard
    if not d.on:
        return
    N, r = d.N, BF.RES; me = N == BF.BEARD
    face = ((N == BF.SKIN) | me).astype(np.uint8); F = d.F
    v = np.array([-66., -31., 6., 43., 74.]); y = np.full(5, F.y1 - 20.); at = (d.turn(np.c_[v, y, F.Z(v, y)])[:, 0] - d.box[0]) * r      # they go with the head when it tilts
    q = np.zeros_like(face)
    for p in tufts(face, r, at, K['tuft'], 38):
        cv2.fillPoly(q, [np.round(p * 16).astype(np.int32)], 1, 8, 4)
    if kind(d.P) not in ('full', 'long'):
        q[:] = 0
    if kind(d.P) == 'long':
        d.hang_ = hang(F.y1); v = d.turn(np.c_[d.hang_, np.full(len(d.hang_), -10.)])
        cv2.fillPoly(q, [np.round((v[:, :2] - [d.box[0], d.box[1]]) * r * 16).astype(np.int32)], 1, 8, 4)
    q = (q > 0) & ((N == 0) | (N == BF.NECK) | (N == BF.HAIRIN) | (N == BF.CLOTH))
    d.D[q] = d.D[me].max() if me.any() else 0
    d.me = me; N[q | me] = BF.SKIN; d.tuft = q                             # the face and its beard are one outline: no pen line across the cheek
    d.under = d.P.get('lines', []); d.P = {**d.P, 'lines': [], 'beard_strokes': []}


def ang(d, x, y):
    return np.degrees(np.arctan2(x, d.F.Z(np.asarray(x, float), np.asarray(y, float)) + 60))


def out(d, q, sg):
    """(angle, height) -> a point on the face, on the side sg."""
    q = np.asarray(q, float); F = d.F; y = np.clip(q[:, 1], F.y0, F.y1); xs = np.linspace(0, 1, 90)[None] * np.maximum(F.hw(y), 1)[:, None]
    a = np.maximum.accumulate(ang(d, xs.ravel(), np.repeat(y, 90)).reshape(xs.shape), 1)
    e = d.turn(np.c_[xs.ravel(), np.repeat(y, 90), F.Z(xs.ravel(), np.repeat(y, 90))] * [sg, 1, 1])[:, 0].reshape(xs.shape) * sg; edge = xs[np.arange(len(y)), np.argmax(np.where(xs > 40, e, -999), 1)]      # where a turned face goes out of sight: the far sideburn stops there (it folded back over the cheek to the eye)
    x = np.array([np.interp(v, a[i], xs[i]) if v < a[i, -1] else xs[i, -1] + (v - a[i, -1]) * 3 for i, v in enumerate(q[:, 0])])
    x = np.where((q[:, 1] < 60) & (edge < xs[:, -1] - .5), np.minimum(x, edge), x)
    X = F.on_skin(np.stack([sg * np.minimum(x, xs[:, -1]), y], 1), 1.); X[:, 0] += sg * np.maximum(x - xs[:, -1], 0); X[:, 1] += q[:, 1] - y
    return X


def hang(y1):
    """What hangs below the chin of a long beard, from the front: (x, y), one lumpy tapering piece ending in a few points."""
    L = K['long']; h = BF.smooth([(-88, y1 - 66), (-90, y1 - 20), (-76, y1 + L * .36), (-50, y1 + L * .74), (-34, y1 + L * .86), (-34, y1 + L * .86), (-22, y1 + L * .80), (-4, y1 + L), (-4, y1 + L), (12, y1 + L * .84), (32, y1 + L * .88), (32, y1 + L * .88), (52, y1 + L * .70), (78, y1 + L * .32), (90, y1 - 20), (88, y1 - 66)], 90)
    return h


def hang_side(chin, y1):
    """The same from the side: (z, y)."""
    L = K['long']; return BF.smooth([(chin - 6, y1 - 34), (chin + 8, y1 + 4), (chin + 6, y1 + L * .48), (chin - 4, y1 + L * .88), (chin - 4, y1 + L * .88), (chin - 14, y1 + L * .82), (chin - 26, y1 + L), (chin - 26, y1 + L), (chin - 42, y1 + L * .84), (chin - 64, y1 + L * .54), (chin - 84, y1 + 6), (chin - 88, y1 - 30)], 80)


def moustache(d, clip, TT, c):
    k = kind(d.P); e = d.ex
    if k == 'stubble':
        return
    if k == 'tache':                                                  # it hangs from the lip: a dropping jaw does not pull it out of shape
        d.ex = {**e, 'jaw': 0}
    for sg in (1, -1):
        T = TT[sg]
        d.poly(out(d, T['tache'], sg), c['tache'], clip, seen=False)
        for q in T['tache_strands']:
            d.stroke(bend(out(d, q, sg)), 1.6, mix(c['tache'], c['strand'], .75) if c['strand'] > c['tache'] else mix(c['tache'], BF.INK, .4), clip=clip, seen=False)
    for sg in (1, -1):
        d.stroke(out(d, TT[sg]['tache_line'], sg), 1.7 if k != 'tache' else 2.2, c['ink'], clip=clip, seen=False)
    d.ex = e


def front_over(d, face):
    """After the mouth: a moustache on its own lies over the lip."""
    if kind(d.P) == 'tache':
        moustache(d, face, {sg: pieces(d.P, d.F, sg, d.ex) for sg in (1, -1)}, colours(d.P))


def front(d, skin, face):
    """The beard on the front view, under the eyes, nose and mouth."""
    c = colours(d.P); line = d.P['col'].get('line', BF.INK)
    for ln in d.under:                                     # the skin's own creases first: the beard lies over them
        q = BF.smooth(ln['p'], 40); q = q + [0, -d.ex.get('brow', 0) * 8 if ln.get('brow') else 0]
        if ln.get('smile'):
            q = q + np.c_[np.sign(q[:, 0]) * d.ex.get('smile', 0) * 5, -d.ex.get('smile', 0) * 3 * np.ones(len(q))]
        if q[:, 1].max() < d.P['mouth_y'] - 4:
            d.stroke(d.lay(q), ln.get('w', 1.8), ln.get('c', line), ln.get('ends', (.2, .2)), clip=face, a=ln.get('a', 1), belly=ln.get('belly', 0))
    TT = {sg: pieces(d.P, d.F, sg, d.ex) for sg in (1, -1)}
    if kind(d.P) == 'tache':
        return
    q = np.vstack([out(d, TT[1]['full'], 1), out(d, TT[-1]['full'], -1)[::-1]]); d.poly(q, c['full'], face, seen=False)      # both halves in one piece: no seam down the chin
    if 'under' in d.P['beard']:                                    # stubble grows right up under this nose, in one easy line from cheek to cheek: a bare patch showed over his lip (Sam, 30 Dec: "beard coverage")
        x = np.linspace(-64, 64, 70); y = d.P['beard']['under'] + 46 * BF.ss(np.abs(x), 18, 64); b = np.full(70, d.P['mouth_y'] - 2.)
        d.poly(d.F.on_skin(np.vstack([np.c_[x, np.minimum(y, b)], np.c_[x, b][::-1]]), 1.), c['full'], face, seen=False)
    for sg in (1, -1) if d.scale * K['hair'] > 2 else ():          # (far off, a hair is smaller than a dot)
        for h in TT[sg]['edge']:
            d.poly(out(d, h, sg), c['full'], face, seen=False)
    t = cv2.resize(d.tuft.astype(np.float32), (d.W, d.H), interpolation=cv2.INTER_LINEAR); d.paint(np.minimum(np.clip(cv2.GaussianBlur(t, (0, 0), 1.5) * 4, 0, 1), face), c['full'])
    if kind(d.P) == 'stubble':
        return
    for q in bare(d.P):
        d.poly(d.F.on_skin(BF.smooth(q['p'], 60, True)), q.get('c', d.P['col']['skin']), face, seen=False)
    for sg in (1, -1):
        for q in TT[sg]['strands']:
            d.stroke(bend(out(d, q, sg)), 1.8, c['strand'], clip=face, seen=False)
    if kind(d.P) == 'long':
        y = d.F.y1; L = K['long']
        for q in ([(-58, y - 12), (-52, y + L * .25), (-38, y + L * .55)], [(-24, y - 4), (-22, y + L * .38), (-14, y + L * .72)], [(14, y + 2), (14, y + L * .34), (8, y + L * .66)], [(48, y - 14), (46, y + L * .24), (34, y + L * .58)]):
            d.stroke(np.c_[bend(np.array(q)), np.full(24, -10.)], 1.8, c['strand'], clip=face, seen=False)
    moustache(d, face, TT, c)


def front_join(d, lw):
    """After the ink: a sideburn runs on up into short hair of its own colour."""
    if alike(d.P) and not BF.hang_long(d.F):
        n = max(3, int(round(2.2 * lw * d.ink * d.scale * BF.RES / d.scale)) | 1); e = np.ones((n, n), np.uint8); h = (d.N == BF.HAIR).astype(np.uint8); b = d.me.astype(np.uint8)
        j = cv2.dilate(h, e) & cv2.dilate(b, e) & cv2.erode(cv2.morphologyEx(h | b, cv2.MORPH_CLOSE, e), np.ones((3, 3), np.uint8))
        d.paint(np.clip(d.field(j > 0, .8) * 1.6 - .3, 0, 1), d.P['col']['hair'])


def side(d, sk, N):
    """The same beard on the side view."""
    P, c = d.P, d.P['col']
    K_ = kind(P); T, c = pieces(P, d.F, 1, d.ex), colours(P)
    wa = T['wa']; L = abs(P['mouth']['it'][-1][0]) * .66 + 2                  # the side view's mouth runs this far back: the moustache goes round its corner
    z0 = lambda q: np.stack([d.fl(q[:, 1]) - np.interp(q[:, 0], [-9, 0, wa * .5, wa, wa * 1.35, 52, 84, 103, 118, 128], [-30, 0, L * .42, L, L * 1.34, max(L * 1.34 + 8, 50), 92, 138, 146, 152]), q[:, 1]], 1)
    z = lambda q: d.low(z0(q))
    d.tache_ = T, c, z0 if K_ == 'tache' else z
    if K_ == 'tache':                                                 # drawn over the mouth, by side_over
        return
    per = d.scale * d.sup; t = P['beard'].get('thick', 6)
    fat = cv2.dilate(sk, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(round(t * per)) + 1,) * 2))
    open_ = lambda q: np.vstack([[(150, q[0, 1])], q, [(150, 400)]])                       # a piece reaches past the profile and is cut to it
    fq = z(T['full'])
    if d._ear_h() < 45:                                         # long hair hides the ear: the beard runs back under it, or a slice of bare cheek shows between them (Sam, 24 Dec)
        n = len(fq) - 2; fq = np.vstack([fq[:n], [fq[n - 1] - [90, 0], (fq[n, 0] - 90, 400)], fq[n:]])
    full = d.mask(open_(fq))
    for h in hairs(z(T['top'][T['top'][:, 0] < (999 if d._ear_h() < 45 else 97)]), T['size'], K['gap'] * 1.3, seeded(P, 1), -1):
        cv2.fillPoly(full, [np.round(d.dots(h) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    body = np.minimum(full, np.where(d.mask([(d.o['corner'][0] + 16, P['mouth_y'] + 18), (200, P['mouth_y'] + 18), (200, 500), (d.o['corner'][0] + 16, 500)]) > 0, fat, sk))
    if d._ear_h() < 45:                                         # (the kit leaves the jaw out under long hair: here it is wanted, down to the jaw's own line)
        body = np.maximum(body, np.minimum(full, d.mask(np.vstack([d.low(d.under), [(d.under[-1, 0] - 40, d.under[-1, 1] - 30), (d.under[-1, 0] - 40, -60), (d.o['corner'][0] + 30, -60), (d.o['corner'][0] + 30, d.y1 - 50)]]))))
    if d._ear_h() >= 45:
        body = np.minimum(body, 255 - d.mask([(-400, 20), (d.o['corner'][0] - 15, 20), (d.o['corner'][0] - 15, 400), (-400, 400)]))      # it ends in front of the ear
    g_ = cv2.GaussianBlur(body, (0, 0), 3.2 * per); body = np.where(d.mask([(-400, P['mouth_y'] + 8), (200, P['mouth_y'] + 8), (200, 500), (-400, 500)]) > 0, np.clip((g_.astype(np.float32) - 127) * 6 + 127, 0, 255), body).astype(np.uint8)      # no steps where it leaves the skin
    q = np.zeros_like(body); at = d.dots(d.low(np.array([(d.o['chin'] - 6. - v, d.y1) for v in (8, 40, 72)])))[:, 0]
    if K_ == 'long':
        q = d.mask(d.low(hang_side(d.o['chin'], d.y1)))
    for p in tufts(body, per, at, K['tuft'], 38, slant=0) if K_ == 'full' else []:
        cv2.fillPoly(q, [np.round(p * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
    body = np.maximum(body, q); whole = np.maximum(sk, body)
    d.paint(np.maximum(np.minimum(full, body), q), c['full'])
    if K_ != 'stubble':
        for b_ in bare(P):
            p = BF.smooth(b_['p'], 60, True); p = p[p[:, 0] >= 0]; p = np.vstack([[(0, p[0, 1])], p, [(0, p[-1, 1])]]) if len(p) else p
            p = z(np.stack([ang(d, p[:, 0], p[:, 1]), p[:, 1]], 1)); p[p[:, 0] > z(np.array([[1.5, 120.]]))[0, 0] - 0, 0] += 40
            d.paint(np.minimum(d.mask(p), sk), b_.get('c', P['col']['skin']))
        for s in T['strands']:
            d.ink(bend(z(s)), .7, c['strand'], cv2.erode(body, np.ones((3, 3), np.uint8)))
    if K_ == 'long':
        y, x, H = d.y1, d.o['chin'], K['long']
        for s in ([(x - 14, y - 10), (x - 10, y + H * .3), (x - 16, y + H * .66)], [(x - 40, y - 8), (x - 34, y + H * .26), (x - 34, y + H * .56)], [(x - 64, y - 14), (x - 58, y + H * .12), (x - 52, y + H * .34)]):
            d.ink(d.low(bend(np.array(s, float))), .7, c['strand'], body)
    d.bm = body
    outline(d, sk, body, N) if K_ == 'stubble' else side_over(d, sk, N)


def outline(d, sk, m, N):
    """The one pen line round the face with its beard, where the beard is."""
    whole = np.maximum(sk, m); line = np.zeros_like(whole); cs, _ = cv2.findContours((whole > 127).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(line, cs, -1, 255, max(1, int(round(d.lw * d.sup))), cv2.LINE_AA)
    line = np.minimum(line, cv2.dilate(m, np.ones((int(d.lw * d.sup) + 3 | 1,) * 2, np.uint8))); d.paint(line, BF.INK)
    N[(m > 127) | (line > 127)] = BF.BEARD; d.skin = np.maximum(d.skin, cv2.erode(m, np.ones((3, 3), np.uint8)))


def side_over(d, sk, N):
    """The moustache from the side: under the mouth in a beard, over it when it stands alone."""
    T, c, z = d.tache_; alone = kind(d.P) == 'tache'; per = d.scale * d.sup; g = 1.2 if not alone else 1.2 + d.P['beard'].get('thick', 6) * .9
    q = z(T['tache']); n = len(T['tache_line'])
    m = np.minimum(d.mask(np.vstack([[(150, q[0, 1])], q, [(150, q[-1, 1])]])), cv2.dilate(sk, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(g * per) | 1,) * 2)))
    d.paint(m, c['tache'])
    for s in T['tache_strands']:
        d.ink(bend(z(s)), .6, mix(c['tache'], BF.INK, .4) if c['strand'] < c['tache'] else c['strand'], m)
    d.ink(z(T['tache_line']), .7 if not alone else .9, c['ink'], m)
    outline(d, sk, m if alone else np.maximum(m, d.bm), N)


def side_join(d):
    """As front_join, from the side, before the ear is drawn."""
    h = [q for _, q, _ in d.hair if q[:, 1].max() < 125]
    if h and d.bm is not None and alike(d.P):                                        # a sideburn runs on up into short hair: no line across it
        e = np.ones((int(d.lw * d.sup * 1.6) | 1,) * 2, np.uint8); m = np.zeros_like(d.bm)
        for q in h:
            m = np.maximum(m, d.mask(q, True))
        join = np.minimum(cv2.dilate(m, e), cv2.dilate(d.bm, e)); join = cv2.erode(np.minimum(join, cv2.morphologyEx(np.maximum(m, d.bm), cv2.MORPH_CLOSE, e)), np.ones((3, 3), np.uint8))
        inner = cv2.erode(cv2.morphologyEx(np.maximum(m, d.bm), cv2.MORPH_CLOSE, e), np.ones((int(d.lw * d.sup * .9) | 1,) * 2, np.uint8))
        d.paint(np.minimum(join, inner), d.P['col']['hair'])


# ------------------------------------------------------------------------------------------------ the sheet
SHOWN = (('Stubble', 'stubble', 'crop', 1, 'dark'), ('Moustache', 'tache', 'parted', 1, 'brown'), ('Goatee', 'goatee', 'bald', 3, 'black'), ('Long', 'long', 'parted', 1, 'grey'), ('Sam Wilson', None, 'mackie', 0, ''), ('Big moustache', None, 'invented-ferryman', 0, ''))


def cell(i, view, f):
    import blocks_body as B
    import blocks_flat as FL
    import blocks_folk as FO
    import blocks_people as BP
    import blocks_poses as PO
    from PIL import Image
    _, b, h, skin, col = SHOWN[i]
    BP.cast('beards', f"""
# m: M
head: house {h if b is None else 'evans'}
body: 1.80 m, man, build average
outfit: jumper {('92 126 86', '62 104 142', '176 72 62', '74 78 92', '52 66 98', '46 92 110')[i]}, trousers 58 62 78, shoes 36 28 24
""")
    if b:
        B.CAST['m'].update(face=FO.head('man', h, 'plain', 'plain', None, b, skin, col), tint={})
    px = 1100; top = BP.tall('m') + .055
    S = FL.Sheet((int(px * .40), int(px * .475)), (0, top - .2375), px, bg=(230, 226, 220)); FL.person(S, FL.track('m', [PO.turn(PO.stand('m'), view)], view=view)[0]); Image.fromarray(np.array(S.done())[..., :3]).save(f)


def sheet(out):
    """Every kind of beard but the full one, front and side, two kinds a row of a phone-shaped picture."""
    import subprocess
    from PIL import Image, ImageDraw, ImageFont
    import blocks_body as B
    jobs = [(i, v) for i in range(len(SHOWN)) for v in ('front', 'right')]; fs = [f'{out}.{k}.png' for k in range(len(jobs))]
    for a in range(0, len(jobs), 4):
        if any([p.wait() for p in [subprocess.Popen([sys.executable, __file__, 'cell', str(i), v, f]) for (i, v), f in list(zip(jobs, fs))[a:a + 4]]]):
            raise SystemExit('a cell was not drawn')
    ims = [np.array(Image.open(f)) for f in fs]
    for f in fs:
        os.remove(f)
    im = B.paper(Image.fromarray(np.vstack([np.hstack(ims[k:k + 2]) for k in range(0, len(ims), 2)]))).convert('RGB'); h = im.size[1] // len(SHOWN); d = ImageDraw.Draw(im)
    for i, n in enumerate(SHOWN):
        d.text((12, i * h + 8), n[0], font=ImageFont.truetype(os.path.join(BF.HERE, 'fonts', 'DejaVuSans-Bold.ttf'), 23), fill=(80, 72, 68))
        if i:
            d.line([(0, i * h), (im.size[0], i * h)], fill=(150, 144, 138), width=3)
    im.save(out, quality=93)


if __name__ == '__main__':
    if sys.argv[1:2] == ['cell']:
        cell(int(sys.argv[2]), *sys.argv[3:5])
    else:
        sheet(sys.argv[1])
