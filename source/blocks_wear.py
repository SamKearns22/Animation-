"""MAP  blocks_wear: what the body kit's people wear (Sam, 23 Dec: "work your way down the body"). Used by blocks_body for every person with a
traced head (CAST 'face').

The clothes are DRAWN, like the passed heads and shoulders (blocks_face.suit, uniform): flat shapes in metres, x to the person's own left, y up from
the hip joints. A shape is painted on the cloth of the solid body, so it turns, bends and foreshortens with it, and its edge is one house line.

  dress(J, view) ....... the whole person but the head (that is laid in by blocks_body._lay_head, neck and all)
  Cloth ................ one garment's paint: poly, line, stamp on the front or back; uv() says where a point of the body lies on it
  design(s) ............ WEAR name -> the list of shapes: two_piece (suit; a woman's with an open collar), robe (school), armour (Thor), bomber (The Patriot)
  _arms, _legs, _collars . sleeves, plain circle hands (Sam, 23 Dec: "Keep the hands circles"), trousers, shoes, collars as real bands round the neck
"""
import math
import os

import cv2
import numpy as np
from scipy.interpolate import PchipInterpolator

import blocks_body as B
from blocks_body import INK, SG, TH, YS, along, bend, body_ring, dk, on_body, rad, ring_pts, unit

S = 1100                                                  # paint dots a metre
X0, YT, YB = .36, .60, -.95
TH = np.linspace(-np.pi, np.pi, 48, endpoint=False)
mir = lambda p: [(-x, y) for x, y in p]
dbl = lambda *p: [q for q in p for _ in (0, 1)]           # every point a corner


def curve(p, closed=True, n=70):
    import blocks_face
    return blocks_face.smooth([tuple(q) for q in p], n, closed)


class Cloth:
    def __init__(self, col):
        self.im = np.full((int((YT - YB) * S), int(4 * X0 * S), 3), col, np.uint8)

    def px(self, p, back=False):
        p = np.asarray(p, float)
        return np.stack([(np.clip(p[..., 0], -X0 + .002, X0 - .002) + X0) * S + (2 * X0 * S if back else 0), (YT - p[..., 1]) * S], -1)

    def poly(self, p, col, back=False):
        cv2.fillPoly(self.im, [np.round(self.px(p, back) * 16).astype(np.int32)], col, cv2.LINE_AA, 4)

    def line(self, p, col=INK, w=.0035, back=False):
        cv2.polylines(self.im, [np.round(self.px(p, back) * 16).astype(np.int32)], False, col, max(1, int(round(w * S))), cv2.LINE_AA, 4)


def patch_uv(X, Y, F, C):
    """Corners of every patch between rows and columns: X, Y (n, m) places on the cloth, F (m,) which columns' gaps are in front; C the Cloth."""
    j2 = (np.arange(X.shape[1]) + 1) % X.shape[1] if len(F) == X.shape[1] else np.arange(1, X.shape[1])
    j = np.arange(len(F))
    c = [np.stack([A[:-1][:, j], A[:-1][:, j2], A[1:][:, j2], A[1:][:, j]], 2) for A in (X, Y)]
    f, b = C.px(np.stack(c, -1)), C.px(np.stack(c, -1), True)
    return np.where(F[None, :, None, None], f, b)


# ------------------------------------------------------------------------------------------------ the drawn clothes
def two_piece(s, n):
    """A suit: shirt, tie, lapels, one button, breast pocket, pocket flaps; without a tie the collar is open (a woman's trouser suit)."""
    f = s['sex'] == 'f'
    sh, top, D = s['shirt'], s['top'], []
    bot = .165 if not f else .185
    e = n + .012
    half = lambda y: e * np.clip((y - bot) / (.462 - bot), 0, 1) ** .9
    ys = np.linspace(bot, .462, 9)
    vee = [(-half(y), y) for y in ys] + [(-n - .006, .56), (n + .006, .56)] + [(half(y), y) for y in ys[::-1]]
    D.append(dict(p=vee, c=sh, w=0, raw=1))
    if s.get('tie'):
        t = s['tie']
        b = [(min(w, max(0, half(y) - .001)), y) for w, y in ((.0115, .464), (.017, .41), (.024, .34), (.030, .28), (.034, .235), (.034, .20), (.030, .18), (0, bot))]
        D += [dict(p=b + mir(b)[::-1], c=t, w=.85, raw=1)]          # the knot and the collar's points are real pieces: _collars
        if s.get('tie_dots'):                                    # a small woven pattern, in rows a hand's width of dots apart
            w_ = lambda y: min(float(np.interp(y, [bot, .18, .20, .235, .28, .34, .41, .464], [0, .030, .034, .034, .030, .024, .017, .0115])), max(0., half(y) - .001)) - .0040
            for i, y in enumerate(np.arange(bot + .012, .452, .0088)):
                D += [dict(p=[(x + .0023 * math.cos(q), y + .0023 * math.sin(q)) for q in np.linspace(0, 2 * np.pi, 9)[:-1]], c=s['tie_dots'], w=0, raw=1) for x in (np.arange(-3, 4) + .5 * (i % 2)) * .0105 if abs(x) < w_(y)]
    else:
        sk = 'skin'
        D += [dict(p=dbl((-n - .004, .520), (n + .004, .520), (0, .365)), c=sk, w=0), dict(p=[(0, .365), (0, bot + .01)], closed=0, w=.7)]
    a = n + .010
    k = .9 if f else 1
    lap = [(a, .503), (a, .503), (a + .020 * k, .478), (a + .032 * k, .432), (a + .032 * k, .432), (a + .010 * k, .427), (a + .010 * k, .427), (a + .036 * k, .404), (a + .036 * k, .404), (a + .030 * k, .355), (a + .004, .262), (.018, bot + .012), (.004, bot), (.004, bot)] \
        + [(half(y) - .0005, y) for y in np.linspace(bot + .04, .455, 7)]
    D += [dict(p=q, c=top, w=1) for q in (mir(lap), lap)]
    D.append(dict(p=[(.003, bot), (.005, .06), (.006, -.06)], closed=0, w=1))
    for y in (bot - .022, bot - .105) if not f else (bot - .022,):
        D.append(dict(p=[(-.010 + .0055 * math.cos(t), y + .0055 * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 13)[:-1]], c=dk(top, .55), w=.6))
    if s.get('square'):                                          # a pocket square, its folds standing out of the breast pocket
        D.append(dict(p=dbl((.116, .352), (.113, .369), (.125, .375), (.135, .367), (.148, .382), (.155, .369), (.152, .357)), c=s['square'], w=.8))
        D += [dict(p=q, closed=0, w=.6) for q in ([(.135, .367), (.133, .352)], [(.125, .375), (.122, .356)], [(.148, .382), (.143, .357)])]
    if not f:
        x = .031 if s.get('square') else 0.                       # a pocket with a square in it stands clear of the lapel
        D.append(dict(p=dbl((.082 + x, .352), (.122 + x, .360), (.123 + x, .350), (.083 + x, .342)), c=top, w=.7))
    if s.get('pin'):                                             # on his right lapel, level with the square
        D += [dict(p=q, w=w, **(dict(c=c) if c else {}), **({} if closed else dict(closed=0)), **({} if smooth else dict(raw=1))) for q, c, w, closed, smooth in pin_face(-.114, .366)]
    D += [dict(p=q, c=top, w=.8, sheet=1) for q in (dbl((.070, .030), (.140, .036), (.142, .004), (.071, -.003)), mir(dbl((.070, .030), (.140, .036), (.142, .004), (.071, -.003))))]
    D += [dict(p=[(0, .488), (0, .20), (0, -.16)], closed=0, w=.7, back=1), dict(p=[(-n - .02, .497), (-n - .012, .478), (0, .470), (n + .012, .478), (n + .02, .497)], closed=0, w=.85, back=1)]
    return D


def pin_face(cx, cy, k=.066, sx=1.):
    """[(points, colour, pen, closed, smooth)]: an enamel pin of Pikachu's face, our own drawing, metres on a chest (y up). k: the face's width; sx: narrower when the chest is seen side on. Sam, 27 Dec: "We need to
    introduce the joke sooner so please add a Pikachu face badge on the opposite side of his suit jacket to his pocket square" (the King wears it for his Christmas speech as others wear a medal)."""
    Y, INK_, RED, WH = (250, 208, 50), (34, 28, 30), (222, 62, 48), (255, 255, 255)
    at = lambda q: [(cx + x * k * sx, cy + y * k) for x, y in q]                                              # noqa: E731
    ring = lambda x, y, r: [(x + r * math.cos(t), y + r * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 17)[:-1]]      # noqa: E731
    out = []
    for g in (-1, 1):
        ear = [(-.42, .16), (-.60, .56), (-.66, .98), (-.36, .74), (-.12, .34)]
        tip = [(-.585, .56), (-.66, .98), (-.40, .77), (-.47, .62)]
        out += [(at([(g * x, y) for x, y in ear]), Y, .8, 1, 0), (at([(g * x, y) for x, y in tip]), INK_, 0, 1, 0)]
    out.append((at([(-.50, -.10), (-.45, .20), (-.25, .39), (0, .43), (.25, .39), (.45, .20), (.50, -.10), (.36, -.35), (0, -.44), (-.36, -.35)]), Y, .8, 1, 1))
    for g in (-1, 1):
        out += [(at(ring(g * .345, -.13, .115)), RED, 0, 1, 1), (at(ring(g * .21, .09, .095)), INK_, 0, 1, 1), (at(ring(g * .185, .125, .036)), WH, 0, 1, 1)]
    out += [(at(ring(0, -.03, .028)), INK_, 0, 1, 1), (at([(-.14, -.12), (-.07, -.19), (0, -.13), (.07, -.19), (.14, -.12)]), None, .55, 0, 1)]
    return out


def robe(s, n):
    """School uniform under an open robe (the HBO pair's): white collar, striped tie, V-neck jumper with its bands, the robe's fronts and hood."""
    tr = ((122, 34, 42), (206, 158, 62))
    vee = lambda d, v: [(n + .012 + d, .56), (n + .012 + d, .56), (n + .002 + d, .44), (0, v - d * 1.6), (0, v - d * 1.6), (-n - .002 - d, .44), (-n - .012 - d, .56), (-n - .012 - d, .56)]
    v = .335
    D = [dict(p=vee(.021, v), c=tr[0], w=.8), dict(p=vee(.014, v), c=tr[1], w=0), dict(p=vee(.007, v), c=tr[0], w=0), dict(p=vee(0, v), c=(238, 238, 236), w=.8),
         dict(p=dbl((-.0105, .463), (.0105, .463), (.020, .372), (0, v + .004), (-.020, .372)), c=tr[0], w=.8)]
    D += [dict(p=dbl((-a, y - .012), (a, y), (a, y - .008), (-a, y - .020)), c=tr[1], w=0) for y, a in ((.450, .0118), (.420, .0142), (.390, .0172))]
    r = s['robe']
    fr = [(n + .030, .520), (n + .030, .520), (n + .050, .460), (n + .062, .36), (n + .070, .20), (n + .074, .08), (n + .074, .08), (.35, .08), (.35, .08), (.35, .52), (.35, .52)]
    D += [dict(p=q, c=r, w=1) for q in (fr, mir(fr))]
    D += [dict(p=q, c=dk(r, 1.28), w=.7) for q in ([(.118, .372), (.118, .372), (.146, .376), (.146, .376), (.145, .350), (.132, .334), (.119, .348)],)]      # the house badge
    D[-1]['c'] = (150, 48, 52)
    D.append(dict(p=dbl((-.35, .58), (.35, .58), (.35, .05), (-.35, .05)), c=r, w=0, back=1))
    D.append(dict(p=[(-n - .05, .47), (-.085, .40), (-.045, .335), (0, .315), (.045, .335), (.085, .40), (n + .05, .47)], closed=0, w=1, back=1))          # the hood lying on his back
    D.append(dict(p=[(-n - .02, .485), (-.05, .435), (0, .415), (.05, .435), (n + .02, .485)], closed=0, w=.8, back=1))
    D.append(dict(p=[(-.24, -.012), (0, -.018), (.24, -.012)], closed=0, w=.7, hem=1))
    return D


def armour(s, n):
    """Thor: a dark sleeveless breastplate with two silver discs at the collar bones, plates below, a belt; the cape's red over each shoulder."""
    m, c, top = s['metal'], s['cape'], s['top']
    circ = lambda x, y, r: [(x + r * math.cos(t), y + r * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 17)[:-1]]
    ys, xs = .480, n + .027                                       # the neckline meets itself on the side of the neck, at one height back and front
    nk = [(-xs, ys), (-n - .006, .466), (-.045, .440), (0, .432), (.045, .440), (n + .006, .466), (xs, ys)]
    above = dbl((-.36, .60), (-.36, ys))
    D = [dict(p=above + nk + mir(above)[::-1], c='skin', w=0), dict(p=nk + [(xs + .02, ys)], closed=0, w=1), dict(p=[(-xs - .02, ys), (-xs, ys)], closed=0, w=1)]
    red = [(n + .024, ys - .001), (n + .024, ys - .001), (n + .034, .462), (.128, .418), (.128, .418), (.170, .390), (.36, .385), (.36, .385), (.36, ys - .001), (.36, ys - .001)]
    D += [dict(p=q, c=c, w=1) for q in (red, mir(red))]
    D += [dict(p=circ(x, .392, .026), c=m, w=1) for x in (-.098, .098)] + [dict(p=circ(x, .392, .013), c=dk(m, .78), w=.6) for x in (-.098, .098)]
    D += [dict(p=q, closed=0, w=.85) for q in ([(.098, .366), (.100, .27), (.086, .17), (.078, .09)], mir([(.098, .366), (.100, .27), (.086, .17), (.078, .09)]), [(-.093, .235), (-.03, .215), (0, .222), (.03, .215), (.093, .235)], [(-.082, .15), (0, .135), (.082, .15)], [(0, .432), (0, .222)])]
    for bk in (0, 1):
        D.append(dict(p=dbl((-.35, .085), (.35, .085), (.35, .038), (-.35, .038)), c=(74, 56, 46), w=1, back=bk))
    D.append(dict(p=dbl((-.030, .092), (.030, .092), (.036, .061), (.030, .030), (-.030, .030), (-.036, .061)), c=m, w=1))
    D.append(dict(p=dbl((-.36, .53), (.36, .53), (.36, .40), (-.36, .40)), c=c, w=0, back=1))
    nb = [(-xs, ys), (-n * .6, ys - .003), (0, ys - .004), (n * .6, ys - .003), (xs, ys)]                      # the cape's own neckline behind: skin above it all the way round
    D += [dict(p=above + nb + mir(above)[::-1], c='skin', w=0, back=1), dict(p=[(-xs - .02, ys)] + nb + [(xs + .02, ys)], closed=0, w=1, back=1)]
    return D


def bomber(s, n):
    """The Patriot's jacket: zip, ribbed hem, the poppy on his own left breast."""
    top = s['top']
    ah = [(.158, .60), (.158, .60), (.146, .452), (.138, .40), (.142, .34), (.158, .27), (.36, .22), (.36, .22), (.36, .60), (.36, .60)]
    D = [dict(p=q, c=s['sleeve'], w=.9, back=b) for b in (0, 1) for q in (ah, mir(ah))] + [dict(p=[(0, .50), (0, .30), (.002, .1), (.002, -.04)], closed=0, w=.9, col=(112, 112, 122))]
    x, y, r = .088, .338, .0245
    D.append(dict(p=dbl((x + r * .2, y - r * .3), (x + r * 1.6, y - r * 1.25), (x + r * .5, y - r * 1.05)), c=(52, 110, 56), w=.8))
    D.append(dict(p=[(x + r * (.78 + .22 * abs(math.cos(2 * a))) * math.cos(a), y + r * .92 * (.78 + .22 * abs(math.cos(2 * a))) * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 33)[:-1]], c=(206, 32, 38), w=1, raw=1))
    D += [dict(p=[(x + r * .34 * math.cos(a), y + r * .34 * math.sin(a)), (x + r * .72 * math.cos(a), y + r * .72 * math.sin(a))], closed=0, w=.6, col=(140, 20, 26)) for a in (.79, 2.36, 3.93, 5.5)]
    D.append(dict(p=[(x + r * .30 * math.cos(a), y + r * .30 * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 13)[:-1]], c=(24, 22, 22), w=0))
    for bk in (0, 1):
        D.append(dict(p=dbl((-.355, -.040), (.355, -.040), (.355, -.12), (-.355, -.12)), c=dk(top, .74), w=1, back=bk))
        D += [dict(p=[(q, -.044), (q, -.074)], closed=0, w=.5, back=bk, col=dk(top, 1.35)) for q in np.linspace(-.19, .19, 23)]
    D += [dict(p=q, closed=0, w=.8, col=dk(top, 1.9)) for q in ([(.085, .115), (.120, .040)], [(-.085, .115), (-.120, .040)])]
    return D


DESIGN = dict(open=lambda s, n: __import__('blocks_open').lapels(s, n), two_piece=two_piece, robe=robe, armour=armour, bomber=bomber)
_PAINT = {}


def painted(s, n):
    """(torso cloth, its lines): drawn once a person."""
    key = (s['face'], s['wear'], str(s['top']), s.get('masked'))
    if key not in _PAINT:
        C = Cloth(s['top'])
        L = []
        skin = B.face_of(s).P['col']['shade']
        for d in DESIGN[s['wear']](s, n):
            cl = d.get('closed', 1)
            p = np.asarray(d['p'], float) if d.get('raw') else curve(d['p'], bool(cl))
            if d.get('raw') and cl:
                p = np.vstack([p, p[:1]])
            if 'c' in d:
                C.poly(p, skin if d['c'] == 'skin' else d['c'], bool(d.get('back')))
            if d.get('w'):
                p = np.vstack([p, p[:1]]) if cl and not d.get('raw') else p
                if d.get('sheet'):
                    C.line(p, d.get('col', INK), .0030)
                else:
                    seg = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
                    u = np.linspace(0, seg[-1], max(8, int(seg[-1] / .006)))
                    L.append((np.stack([np.interp(u, seg, p[:, 0]), np.interp(u, seg, p[:, 1])], 1), d['w'], d.get('col', INK), bool(d.get('back'))))
        _PAINT[key] = (C, L)
    return _PAINT[key]


_BADGE = {}


def badge_sleeve(col, kind, size=.074, where=.128, ang=48):
    """A sleeve's cloth with one round sew-on badge: across the picture is the way round (degrees), down it the way along. The Patriot's
    'doodle' badge is a rude joke on purpose (Sam, 24 Dec: "lol yes it's deliberate"): never tidied, never reported to him."""
    key = (col, kind)
    if key not in _BADGE:
        im = np.full((int(.62 * S), 720, 3), col, np.uint8)        # half a degree a dot
        b = cv2.imread(os.path.join(B.HERE, 'data', 'kit', f'patriot-badge-{kind}.png'), cv2.IMREAD_UNCHANGED)
        w, h = int(math.degrees(size / .066) * 2), int(size * S)
        b = cv2.resize(b, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)
        b = b[:, ::-1] if kind == 'pp' else b                   # the left sleeve's cloth is counted from the other side
        x, y = int(ang * 2 - w / 2), int(where * S - h / 2)
        a = b[..., 3:] / 255
        im[y:y + h, x:x + w] = (im[y:y + h, x:x + w] * (1 - a) + b[..., 2::-1] * a).astype(np.uint8)
        _BADGE[key] = im
    return _BADGE[key]


# ------------------------------------------------------------------------------------------------ putting it on
def dress(J, view):
    s, k = J['s'], J['k']
    W = B.WEAR[s['wear']]
    m = B.Mesh()
    F = B.face_of(s)
    n = F.P['neck']
    nw = n['w'] * (1 + n.get('flare', .12)) * J['u'] / k          # the neck's half width at the collar, metres of a size-1 body
    far = {}
    for a, b in (('hip', 'leg'), ('sh', 'arm')):
        d = 0.0 if view is None else float((J[a + 'L'] - J[a + 'R']) @ view) / (np.linalg.norm(J[a + 'L'] - J[a + 'R']) + 1e-9)
        for sd in 'LR':
            far[b + sd] = 1 - .13 * min(1, max(0, -d * SG[sd] - .45) / .35)
    _legs(m, J, s, W, far)
    # the trunk
    C, L = painted(s, nw)
    tex = m.paint(C.im)
    g, hem = W['grow'], W['hem']
    ys = np.r_[hem, [y for y in np.r_[YS, .43, .452, .475, .495] if hem + .008 < y < .50], .505]
    ys = np.unique(np.round(ys, 4))
    tuck = (lambda y: -.030 * min(1, max(0, (.115 - y) / .02))) if s['wear'] == 'robe' else lambda y: 0          # the jumper stays inside the robe
    rg = [body_ring(J, y, g * min(1, max(.35, (.53 - y) / .06)) + tuck(y)) for y in ys]
    V = np.array([ring_pts(r, TH) for r in rg])
    sn = np.sign(np.sin(TH)) * np.abs(np.sin(TH)) ** .87
    X = np.array([sn * r[3] / k for r in rg])
    Y = np.repeat(ys[:, None], len(TH), 1)
    front = np.cos(TH + (TH[1] - TH[0]) / 2) > 0
    m.grid(V, s['top'], 'top', uv=patch_uv(X, Y, front, C), tex=tex)
    gy = lambda y: g * min(1, max(.35, (.53 - y) / .06)) + tuck(y)
    for p, w, c, bk in L:
        q = []
        for x, y in list(p) + [(9, 9)]:                       # each stretch that lies on the body; never a line straight across a gap
            if hem - .001 < y < .507 and abs(x) * k < body_ring(J, y, gy(y))[3] * .985:
                q.append(on_body(J, x, y, gy(y) + .0018, bk))
            else:
                if q and hem - .001 < y < .507:                   # the line runs on to the very side of the body, where the other side takes it up
                    r = body_ring(J, y, gy(y) + .0018)
                    q.append(r[0] + r[1] * math.copysign(r[3], x))
                if len(q) > 2:
                    m.line(q, w, c)
                q = []
    m.line(ring_pts(body_ring(J, hem, g + .001), np.linspace(-np.pi, np.pi, 40)), 1) if not W.get('skirt') else None
    _arms(m, J, s, W, far)
    _collars(m, J, s, n, nw)
    for sh in (J.get('loose') or {}).get('sheets', []):
        if sh['th'] is not None:                                  # a jacket's or robe's skirts carry on the trunk's paint
            st = np.sign(np.sin(sh['th'])) * np.abs(np.sin(sh['th'])) ** .95
            sh['uv'] = patch_uv(np.repeat(st[None] * .20, len(sh['ys']), 0), np.repeat(np.array(sh['ys'])[:, None], len(st), 1), np.cos((sh['th'][1:] + sh['th'][:-1]) / 2) > 0, C)
            sh['tex'] = tex
            if s['wear'] == 'robe':
                sh.pop('uv')
        else:
            sh['in'] = dk(sh['col'], .72)
    B._loose_sheets(m, J)
    return m


def _collars(m, J, s, n, nw):
    k, u = J['k'], J['u']
    Rc = J['sq'][-3]
    dep = (n['front'] - n['back']) / 2 * u
    A = np.linspace(-np.pi, np.pi, 56, endpoint=False)
    ca = (1 - np.cos(A)) / 2                                      # 0 in front, 1 behind

    def band(lo, hi, r0, r1, col, part='collar', rows=5):
        V = []
        for v in np.linspace(1, 0, rows):                         # from the top down, so its outside faces out
            y = lo + (hi - lo) * v
            r = (r0 + (r1 - r0) * v)
            c = np.array([J['at'](.505) + Rc[:, 1] * (q - .505) * k for q in np.broadcast_to(y, A.shape)])
            V.append(c + np.outer(np.sin(A) * nw * k * r, Rc[:, 0]) + np.outer(np.cos(A) * dep * r, Rc[:, 2]))
        m.grid(np.array(V), col, part, inner=dk(col, .72))
        return np.array(V)
    def leaf(fold, outer, col, lift=.004, nc=30, nr=6):
        """One turned-down side of a collar, a real piece from its fold to its outer edge, left and right. Each place on an edge is ('b', x, y): on the chest, or
        ('r', degrees round from the front, y, r): round the neck."""
        g = B.WEAR[s['wear']]['grow']
        for sg in (1, -1):
            def at(e):
                if e[0] == 'b':
                    return on_body(J, sg * e[1], e[2], g + lift)
                a = rad(e[1])
                return J['at'](.505) + Rc[:, 1] * (e[2] - .505) * k + Rc[:, 0] * sg * math.sin(a) * nw * k * e[3] + Rc[:, 2] * math.cos(a) * dep * e[3]
            E = []
            for edge in (fold, outer):
                q = np.array([at(e) for e in edge]); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]
                E.append(PchipInterpolator(d / d[-1], q)(np.linspace(0, 1, nc)))
            V = np.array([E[0] * (1 - v) + E[1] * v for v in np.linspace(0, 1, nr)])
            for i in range(nr):                                   # it lies on the clothes, never in them
                for j in range(nc):
                    d = V[i, j] - J['at'](.505); x, y = float(d @ Rc[:, 0]) / k, .505 + float(d @ Rc[:, 1]) / k
                    if y < .505 and float(d @ Rc[:, 2]) > -.01 * k:
                        c, _, az, w, f, _ = body_ring(J, y, g * min(1, max(.35, (.53 - y) / .06)) + lift)
                        o = float((c + az * f * (1 - min(.985, abs(x) * k / w) ** 2.3) ** (1 / 2.3) - V[i, j]) @ Rc[:, 2])
                        V[i, j] += Rc[:, 2] * max(0., o)
            m.grid(V if sg > 0 else V[:, ::-1], col, 'collar', closed=False, inner=dk(col, .8))
            for q in (V[0], V[-1], V[:, 0]):
                m.line(q, .9)

    if s['wear'] in ('two_piece', 'robe') and (s.get('tie') or s['wear'] == 'robe'):
        sh, g = s.get('shirt', (238, 238, 236)), B.WEAR[s['wear']]['grow']
        tie = s.get('tie') or (122, 34, 42)
        band(.470 + 0 * A, .492 + .030 * ca, 1.03, 1.03, sh)
        w = np.clip((np.abs(np.degrees(A)) - 55) / 40, 0, 1)
        band(.455 + .015 * w, .462 + .046 * w, 1.13, 1.16, s['top'] if s['wear'] == 'two_piece' else s['robe'])
        leaf([('r', 6, .491, 1.06), ('r', 40, .497, 1.06), ('r', 90, .510, 1.05), ('r', 180, .524, 1.05)],
             [('b', nw - .018, .434), ('b', nw + .008, .478), ('r', 100, .494, 1.14), ('r', 180, .502, 1.11)], sh)
        hw = lambda y: .0125 + .0060 * (y - .456) / .036             # the knot: a real piece, in front of the band and between the points
        kn = lambda u, y: on_body(J, u * hw(y), y, g * min(1, max(.35, (.53 - y) / .06)) + .002 + .008 * (y - .456) / .037 + .006 * (1 - u * u))
        U, Yk = np.linspace(-1, 1, 7), np.linspace(.493, .456, 6)
        m.grid([[kn(u, y) for u in U] for y in Yk], tie, 'patch', closed=False)
        m.line([kn(u, .493) for u in U] + [kn(1, y) for y in Yk[1:]] + [kn(u, .456) for u in U[::-1][1:]] + [kn(-1, y) for y in Yk[::-1][1:]], .85)
    elif s['wear'] == 'two_piece':                               # an open collar: one turned-down leaf each side, from the back of the neck to the top button
        leaf([('b', .003, .366), ('b', nw * .55, .432), ('b', nw - .004, .485), ('r', 95, .512, 1.06), ('r', 180, .522, 1.05)],
             [('b', .005, .362), ('b', nw + .014, .416), ('b', nw + .026, .462), ('r', 105, .494, 1.20), ('r', 180, .500, 1.12)], s['shirt'])
        w = np.clip((np.abs(np.degrees(A)) - 62) / 30, 0, 1)
        band(.465 + 0 * A, .470 + .034 * w, 1.15, 1.19, s['top'])
    elif s['wear'] == 'bomber':                                  # the stand collar, zipped up under his chin
        V = band(.468 + .004 * ca, .540 + .010 * ca, 1.32, 1.14, dk(s['top'], 1.12), rows=6)
        z = int(np.argmin(np.abs(A)))
        m.line(V[:, z] + Rc[:, 2] * .002, .9, (112, 112, 122))


def _arms(m, J, s, W, far):
    k, lk, R = J['k'], s['limb'], J['R']
    skin = B.face_of(s).P['col']['skin']
    for sd, sg in SG.items():
        Sh, E, Wr = J['sh' + sd], J['el' + sd], J['wr' + sd]
        f = far['arm' + sd]
        inn = J['at'](B.SHY - .03)
        S0 = Sh + unit(inn - Sh) * .030 * k - J['sq'][-6][:, 1] * .016 * k * max(0., 1 - max(0., float(unit(E - Sh) @ J['sq'][-6][:, 1]) + .5))
        fa, ua = unit(Wr - E), unit(E - Sh)
        path = bend(S0, E, Wr, .046 * k)
        t = along(path)
        fwd = R[B.B['uarm' + sd]][:, 2]                           # the way round is counted from the bone's own front, so a badge never slides
        base = s['robe'] if s['wear'] == 'robe' else s.get('sleeve', s['top'])
        c = dk(base, f)
        if s['wear'] == 'armour':                                 # a bare arm, muscled, with a bracer
            sc = dk(skin, f)
            ra = np.interp(t, [0, .10, .22, .36, .47, .53, .64, .84, 1], [.046, .066, .061, .058, .047, .046, .052, .038, .032]) * k * (.3 + .7 * lk)
            m.tube(path, ra, sc, ['pit' + sd if u < .10 else 'sleeve' + sd for u in t[:-1]], 24, flat=fwd, cap=(True, False), limb=True)
            q = int(np.searchsorted(t, .17)) + 1                  # the cape's red cap over the top of the arm
            m.tube(path[:q], ra[:q] + np.linspace(.003, .012, q) * k, dk(s['cape'], f), ['pit' + sd if u < .08 else 'cuff' + sd for u in t[:q - 1]], 24, flat=fwd, cap=(True, False), limb=True)
            a, b = E + (Wr - E) * .34, E + (Wr - E) * .93
            m.tube([a, a + (b - a) * .5, b], np.array([.0545, .050, .042]) * k * (.3 + .7 * lk), dk(s['top'], f), 'cuff' + sd, 20, flat=fwd, cap=(False, False))
        else:
            wide = {'robe': [.046, .064, .062, .064, .066, .074, .084], 'bomber': [.046, .065, .063, .060, .058, .050, .043]}.get(s['wear'], [.044, .060, .057, .053, .051, .046, .044] if s['sex'] == 'm' else [.042, .056, .055, .053, .052, .049, .049])
            rs = np.interp(t, [0, .15, .35, .5, .62, .85, 1], wide) * k * (.3 + .7 * lk)
            if s['wear'] == 'bomber':
                im = badge_sleeve(base, 'pp' if sd == 'L' else 'doodle')
                _tube_uv(m, path, rs, c, ['pit' + sd if u < .12 else 'sleeve' + sd for u in t[:-1]], fwd, (im * f).astype(np.uint8), k, sg)
                m.tube([Wr - fa * .034 * k, Wr + fa * .004 * k], np.array([.046, .043]) * k * (.4 + .6 * lk), dk(s['top'], f * .8), 'cuff' + sd, 18, flat=fwd)
            else:
                m.tube(path, rs, c, ['pit' + sd if u < .14 else 'sleeve' + sd for u in t[:-1]], 24, flat=fwd, cap=(True, False), limb=True)
                if s['wear'] == 'two_piece':
                    m.tube([Wr - fa * .02 * k, Wr + fa * .011 * k], np.array([.038, .038]) * k * (.4 + .6 * lk), s['shirt'], 'cuff' + sd, 18, flat=fwd)
                else:                                             # the jumper's cuff inside the robe's wide one
                    m.tube([Wr - fa * .03 * k, Wr + fa * .006 * k], np.array([.040, .038]) * k * (.4 + .6 * lk), dk(s['top'], f), 'cuff' + sd, 18, flat=fwd)
            be = math.degrees(math.acos(float(np.clip(ua @ fa, -1, 1))))
            if be > 55:                                           # two short folds in a bent elbow
                q = unit(fa - ua)
                sdv = unit(np.cross(q, unit(Wr - Sh)))
                for w_ in (1, -1):
                    m.line([E + q * .047 * k + sdv * w_ * .034 * k * u - ua * .02 * k * u for u in np.linspace(.4, 1.3, 5)], .7, INK)
        r = B.hand_r(s) * k
        ball(m, Wr + fa * (r * .72), r, skin if f > .99 else dk(skin, .5 + .5 * f), 'h0' + sd)


def ball(m, c, r, col, part, n=18):
    a = np.linspace(0, 2 * np.pi, n * 2, endpoint=False)
    m.grid([[c + r * np.array([math.sin(p) * math.cos(q), math.cos(p), math.sin(p) * math.sin(q)]) for q in a] for p in np.linspace(.02, np.pi - .02, n)], col, part)


def _tube_uv(m, path, r, col, part, flat, im, k, sg):
    """A sleeve with paint on it: the way round is measured from the outside of the arm towards the front, the same on both arms."""
    n0 = len(m.P)
    m.tube(path, r, col, part, 36, flat=flat, cap=(True, False), limb=True)
    nq = len(m.P[-1]) // 72                                       # rings of patches, the cap's first
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))] / k
    s = np.r_[[s[0]] * (nq + 1 - len(s)), s]
    th = np.degrees(np.linspace(0, 2 * np.pi, 37))
    if sg < 0:
        th = 180 - th
    th0, th1 = th[:-1], th[1:]
    base = np.floor(np.minimum(th0, th1) / 360) * 360
    uv = np.zeros((nq, 36, 4, 2), np.float32)
    for c, (t_, i) in enumerate(((th0, 0), (th1, 0), (th1, 1), (th0, 1))):
        uv[:, :, c, 0] = np.clip((t_ - base) * 2, 0, 719)[None]
        uv[:, :, c, 1] = np.clip(s[i:i + nq][:, None] * S, 0, im.shape[0] - 1)
    uv[..., 0] += 4096 * m.paint(im)
    m.uv[n0] = np.concatenate([uv[:, :, [0, 1, 2]], uv[:, :, [0, 2, 3]]], 1).reshape(-1, 3, 2)


def _legs(m, J, s, W, far):
    k, lk, R = J['k'], s['limb'], J['R']
    legs = s['legs']
    m.grid([ring_pts(body_ring(J, y, .004 if not W.get('skirt') else -.012), TH) for y in YS[:12]], legs, 'seat')
    for sd, sg in SG.items():
        H, Kn, A = J['hip' + sd], J['kn' + sd], J['an' + sd]
        c = dk(legs, far['leg' + sd])
        up = R[B.B['foot' + sd]][:, 1]
        end = A - up * .030 * k
        path = bend(H + (J['P'] - H) * .10 + J['sq'][5][:, 1] * .01 * k, Kn, end, .055 * k)
        t = along(path)
        r = np.interp(t, [0, .12, .3, .46, .53, .62, .8, .93, 1], [.090, .091, .081, .068, .065, .064, .060, .060, .063])
        r = r * k * (.35 + .65 * lk) * (.7 + .3 * s['hips']) * (np.interp(t, [0, .3, .5], [.88, .94, 1]) if W.get('skirt') else np.interp(t, [0, .5, .8, 1], [1, 1, .9, .8]) if s['wear'] == 'armour' else 1)
        fwd = R[B.B['thigh' + sd]][:, 2]
        m.tube(path, r, c, ['groin' + sd if u < .13 else 'leg' + sd for u in t[:-1]], 26, flat=fwd, cap=(True, False), limb=True)
        B._shoe(m, J, sd, dk(s['shoe'], far['leg' + sd]))
        if s['wear'] == 'armour':                                 # tall boots
            a = Kn + (A - Kn) * .30
            m.tube([a, a + (A - a) * .5, A - up * .045 * k], np.array([.080, .075, .066]) * k * (.35 + .65 * lk), dk(s['shoe'], far['leg' + sd]), 'shoe' + sd, 22, flat=fwd, cap=(False, False))
        if s['wear'] == 'bomber':                                 # a cargo pocket on the outside of each thigh
            q = lambda a_, y_: H + (Kn - H) * y_ + (R[B.B['thigh' + sd]][:, 0] * sg * math.cos(a_) + fwd * math.sin(a_)) * (np.interp(y_ * .5, t, r) + .004 * k)
            a_ = np.radians([-28, -10, 10, 30, 52])
            pc = dk(c, .80)
            m.grid([[q(x, y) for x in a_] for y in np.linspace(.46, .84, 7)], pc, 'patch', closed=False)
            ed = [q(x, .46) for x in a_] + [q(a_[-1], y) for y in np.linspace(.46, .84, 6)] + [q(x, .84) for x in a_[::-1]] + [q(a_[0], y) for y in np.linspace(.84, .46, 6)]
            m.line(np.array(ed), .8)
            m.line([q(x, .56) for x in a_], .7)
        be = math.degrees(math.acos(float(np.clip(unit(Kn - H) @ unit(A - Kn), -1, 1))))
        if be > 45:
            q = unit(unit(A - Kn) - unit(Kn - H))
            sdv = unit(np.cross(q, unit(A - H)))
            for w_ in (1, -1):
                m.line([Kn + q * .046 * lk * k + sdv * w_ * .036 * k * u - unit(Kn - H) * .022 * k * u for u in np.linspace(.4, 1.4, 5)], .7, INK)
