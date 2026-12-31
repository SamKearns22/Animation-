"""MAP  blocks_auld_kyiv: clothes for the command bunker of Auld Lang Syne (31 Dec 2026): Volodymyr Zelensky's own black top, and today's Ukrainian field uniform in its pixel pattern. Flat drawings, front, side, back and
turned in, on any build. References: references/faces/zelensky/08 (his top), references/auld-lang-syne/kyiv/uniform-1 to -4.

  In a people file, one line:   flat: WORDS
    trident ................ his black long-sleeved top: short stand collar, three-button opening, the small grey trident on his left breast, black belt
    pixel RANK ............. the field jacket and trousers: sand, tan and olive squares in patches that bend round the body, two slanted breast pockets with flaps, the front flap over the zip, cuffs, a dark olive T-shirt at the neck,
                             the blue and yellow flag on both sleeves with a dark olive shield under it, the rank on a tab in the middle of the chest. RANK: major, colonel, brigadier, general
    pixel RANK, fleece ..... an olive fleece jacket, zipped, over the same trousers: flag and tab too
  dress(s, line) ........... puts it on a CAST entry (blocks_uniforms.dress_as calls it)
  round_shoulders(F) ....... a line of people, arms round each other's shoulders, every arm behind every body: the two lines it needs are in source/auld_kyiv.py

HOW  Tiles: one fixed sheet of colour squares (seeded) | cloth(S, m, base, X, Y, at) .. lays it on a mask through a lattice of points that bow round the body: only where the cloth's own colour shows, so a hand, a cup or a pen line in front
  is never painted over | _body, _limb .. the lattice of the trunk and of an arm or leg, along its own path, so the squares go with every bend.
"""
import cv2
import numpy as np
from PIL import Image, ImageDraw

import blocks_body as B
import blocks_flat as FL
import blocks_shapes  # noqa: F401  (the plain garments these go over)
import blocks_wear as W
from blocks_dd_b import On

dk = B.dk
SAND, TAN, OLIVE, DARK = (186, 172, 132), (160, 144, 102), (124, 118, 80), (96, 90, 62)      # the base first; low contrast, as the cloth is at a few paces
SHIRT, TAB, FLEECE = (78, 82, 62), (84, 84, 60), (100, 104, 76)
BLUE, YELLOW, GOLD = (44, 98, 176), (246, 206, 70), (226, 204, 138)
BLACK, GREY = (45, 45, 51), (150, 150, 156)
CELL = .021                                                      # a square, metres: three dots wide on a phone when five people fill the page


def _tiles(n=96, seed=2027):
    """Which colour each square has: blotches of several squares, ragged at their edges, wrapping round."""
    r = np.random.RandomState(seed)
    up = lambda k: np.kron(r.rand(n // k, n // k), np.ones((k, k)))                                # noqa: E731
    a, b, c = (.62 * (up(4) + np.roll(up(4), 2, 1)) / 2 + .26 * up(2) + .12 * r.rand(n, n) for _ in range(3))
    q = lambda v, p: v > np.quantile(v, 1 - p)                                                     # noqa: E731
    out = np.zeros((n, n), int)
    out[q(a, .34)] = 1
    out[q(b, .30)] = 2
    out[q(c, .13)] = 3
    return out


TILES = _tiles()


def cloth(S, m, base, X, Y, at=(0, 0)):
    """The pattern on a mask. X, Y (rows + 1, columns + 1): the lattice's corners in the world; at: where on the sheet of squares it begins."""
    y, x = np.nonzero(m)
    if not len(y):
        return
    y0, y1, x0, x1 = y.min(), y.max() + 1, x.min(), x.max() + 1
    p = S.pt(np.stack([X, Y], -1)) - [x0, y0]
    own = (m[y0:y1, x0:x1] > 127) & (np.abs(S.im[y0:y1, x0:x1].astype(np.int16) - np.array(base, np.int16)).max(-1) <= 3)
    n = len(TILES)
    k = TILES[np.add.outer(at[0] + np.arange(X.shape[0] - 1), np.zeros(X.shape[1] - 1, int)) % n, np.add.outer(np.zeros(X.shape[0] - 1, int), at[1] + np.arange(X.shape[1] - 1)) % n]
    q = np.round(np.stack([p[:-1, :-1], p[:-1, 1:], p[1:, 1:], p[1:, :-1]], 2) * 16).astype(np.int32)
    box = S.im[y0:y1, x0:x1]
    for c, col in ((1, TAN), (2, OLIVE), (3, DARK)):
        f = np.zeros(own.shape, np.uint8)
        for quad in q[k == c]:
            cv2.fillConvexPoly(f, quad, 255, cv2.LINE_8, 4)
        box[(f > 0) & own] = col


def _bow(w, n):
    """n + 1 places across something w wide each way, squares of one size on the cloth: narrower towards its edges."""
    return w * np.sin(np.linspace(-np.pi / 2, np.pi / 2, n + 1))


def _body(S, G, m, base, at):
    ys = np.arange(.60, -.16, -CELL)
    half = [(FL._w(G, y)[1] + FL._w(G, y)[2]) / 2 if G['side'] else FL._w(G, y)[0] for y in ys]
    mid = [(FL._w(G, y)[1] - FL._w(G, y)[2]) / 2 * G['face'] if G['side'] else 0. for y in ys]
    n = int(round(np.pi * float(np.median(half)) / CELL))
    P = np.array([FL.body(G, np.c_[c + _bow(h * 1.04, n), np.full(n + 1, y)]) for y, h, c in zip(ys, half, mid)])
    cloth(S, m, base, P[..., 0], P[..., 1], at)


def _limb(S, path, rr, m, base, at):
    path, rr = np.asarray(path, float), np.asarray(rr, float)
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
    k = float(np.median(rr)) * 1.0
    t = np.arange(0, L[-1] + CELL, CELL)
    c = np.stack([np.interp(t, L, path[:, j]) for j in (0, 1)], 1)
    d = np.gradient(c, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
    nn, r = np.stack([-d[:, 1], d[:, 0]], 1), np.interp(t, L, rr) * 1.12
    n = max(4, int(round(np.pi * k / CELL)))
    P = c[:, None] + nn[:, None] * (np.sin(np.linspace(-np.pi / 2, np.pi / 2, n + 1))[None, :] * r[:, None])[..., None]
    cloth(S, m, base, P[..., 0], P[..., 1], at)


# ------------------------------------------------------------------------------------------------ on the chest
def _pockets(o, top, y=.330, hi=.036):
    """Two slanted breast pockets with their flaps, lower towards the arm."""
    if o.v == 'front':
        for sg in (1, -1):
            a, b = sg * o.w(.33) * .20, sg * o.w(.33) * .74
            o.line([(a, y - .012), (a + sg * .004, y - .118), (b, y - .128), (b + sg * .004, y - .030)], .7, round_=False)
            o.piece([(a, y + .018), (b, y - .002), (b, y - .002 - hi), (a, y + .018 - hi)], top, .8)
    elif o.side:
        a, b = o.f(.33) - .020, o.f(.33) - .086
        o.piece([(a, y + .010), (b, y - .002), (b, y - .002 - hi), (a, y + .010 - hi)], top, .7)


def _tab(o, rank, col=TAB):
    """The rank, on its tab over the front flap: gold bars and diamonds, large enough to be seen, no letters."""
    if o.v != 'front':
        return
    y = .262
    o.piece([(-.027, y + .034), (.027, y + .034), (.027, y - .034), (-.027, y - .034)], col, .8)
    dia = lambda x, yy, r: o.piece([(x, yy + r * 1.25), (x + r, yy), (x, yy - r * 1.25), (x - r, yy)], GOLD, 0)      # noqa: E731
    bar = lambda yy: o.piece([(-.017, yy + .0035), (.017, yy + .0035), (.017, yy - .0035), (-.017, yy - .0035)], GOLD, 0)      # noqa: E731
    if rank == 'general':
        dia(0, y + .012, .0095), dia(0, y - .014, .0095)
    elif rank == 'brigadier':
        dia(0, y + .004, .0125)
    elif rank == 'colonel':
        bar(y - .022), dia(-.0095, y - .004, .0072), dia(.0095, y - .004, .0072), dia(0, y + .016, .0072)
    else:
        bar(y - .018), dia(0, y + .006, .0085)


def _field(S, G, m):
    s, o = G['s'], On(S, G, m)
    u, n, top = s['uni'], FL._neck_w(G), s['top']
    if not u['fleece']:
        _body(S, G, m, top, (u['at'], {'front': 0, 'back': 31, 'left': 52, 'right': 52}[G['view']]))
    if o.v == 'front':
        o.piece([(-n * .80, .54), (n * .80, .54), (n * .52, .468), (0, .440), (-n * .52, .468)], SHIRT, .8)         # the T-shirt at the neck
        if u['fleece']:
            o.line([(.0, .44), (.001, .2), (0, -.08)], .9)                                      # its zip and its puller
            o.piece([(-.004, .418), (.004, .418), (.004, .392), (-.004, .392)], (170, 170, 164), .5)
            a, b = -o.w(.33) * .66, -o.w(.33) * .24
            o.line([(a, .338), (b, .338)], .8)
        else:
            o.line([(-.021, .435), (-.021, -.10)], .8, round_=False), o.line([(.021, .435), (.021, -.10)], .8, round_=False)      # the flap over the zip
            _pockets(o, top)
            for sg in (1, -1):                                                                  # the plain tapes over the pockets (a name and an army: no words)
                a, b = sg * o.w(.36) * .22, sg * o.w(.36) * .66
                o.piece([(a, .378), (b, .378), (b, .360), (a, .360)], TAB, .7)
        _tab(o, u['rank'], TAB if not u['fleece'] else dk(TAB, .8))
    elif o.side:
        if not u['fleece']:
            _pockets(o, top)
        else:
            o.line([(o.f(.12) - .05, .10), (o.f(.05) - .07, .0)], .7)
    else:
        o.line([(-o.w(.40) * .82, .400), (0, .388), (o.w(.40) * .82, .400)], .7)


def _neck(S, G):
    """The jacket's collar, laid open; a fleece's stands up."""
    s, n, v = G['s'], FL._neck_w(G), G['view']
    if G['side'] and G.get('torso') is not None:                                               # from the side the plain garment draws the body itself: what is on it goes on after
        _field(S, G, G['torso'])
        for e in S.edge(G['torso']):
            S.stroke(e, 1, closed=True)
    c, fl = s['top'], s['uni']['fleece']
    put = lambda p, col=None: S.shape(S.poly(FL.body(G, np.asarray(p, float) * [{'front': 1, 'right': 1, 'left': -1, 'back': -1}[v], 1])), col or c, .85)      # noqa: E731
    if v == 'front':
        for sg in (1, -1):
            put([(sg * n * .16, .432), (sg * n * .90, .526), (sg * (n + .020), .506), (sg * (n + .016), .462), (sg * n * .50, .400 if not fl else .418)])
    elif G['side']:
        put([(-.092, .478), (-.082, .524), (.020, .516), (.072, .482), (.094, .436), (.052, .428), (-.010, .466)])
    else:
        put([(-n - .024, .484), (-n - .004, .526), (n + .004, .526), (n + .024, .484), (0, .470)])


def _frame(path, rr):
    d = np.gradient(np.asarray(path, float), axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
    return d, np.stack([-d[:, 1], d[:, 0]], 1), np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]


def _patch(S, path, rr, m, at, box, col, w=.8):
    """A piece sewn on a sleeve: box = [(across -1..1, metres along)], from the point `at` metres down the arm; it narrows towards the sleeve's edge with the cloth."""
    path = np.asarray(path, float)
    d, nn, L = _frame(path, rr)
    q = []
    for u, a in box:
        c, r = np.array([np.interp(at + a, L, path[:, j]) for j in (0, 1)]), np.interp(at + a, L, rr)
        v = np.array([np.interp(at + a, L, nn[:, j]) for j in (0, 1)])
        q.append(c + v / (np.linalg.norm(v) + 1e-9) * r * np.sin(np.clip(u, -1, 1) * np.pi / 2))
    S.shape(S.poly(np.array(q)), col, w, clip=m)


def _sleeve(S, G, sd, path, rr, m):
    s, k = G['s'], G['k']
    u, top = s['uni'], s['top']
    path, rr = np.asarray(path, float), np.asarray(rr, float)
    if not u['fleece']:
        _limb(S, path, rr, m, top, (u['at'] + 40, 7 if sd == 'L' else 63))
    skin = tuple((s.get('tint') or {}).get('skin', s.get('skin', B.SK)))
    d, nn, L = _frame(path, rr)
    if G['view'] == 'back' and sd in G.get('tucked', ()):
        return
    out = 0.
    if G['view'] in ('front', 'back'):                                                          # the patches sit on the outside of the arm: seen from the front they lie near its outer edge
        up = np.array([np.interp(.12 * k, L, nn[:, j]) for j in (0, 1)])
        side = np.sign(path[0, 0] - FL.body(G, [(0, .4)])[0][0]) or 1
        out = .42 * (1 if up[0] * side > 0 else -1)
    elif sd != G['near']:
        return _cuff(S, G, sd, path, rr, m, skin)
    b = .34
    a0, h = .088 * k, .036 * k
    _patch(S, path, rr, m, a0, [(out - b, 0), (out + b, 0), (out + b, h), (out - b, h)], BLUE, .8)
    _patch(S, path, rr, m, a0, [(out - b * .97, h * .5), (out + b * .97, h * .5), (out + b * .97, h * .97), (out - b * .97, h * .97)], YELLOW, 0)
    _patch(S, path, rr, m, a0 + h * 1.35, [(out - b, 0), (out + b, 0), (out + b, h * .9), (out, h * 1.6), (out - b, h * .9)], TAB, .75)
    _cuff(S, G, sd, path, rr, m, skin)


def _cuff(S, G, sd, path, rr, m, skin):
    """The buttoned cuff; the hand, and what it holds, stay in front of it."""
    if sd in G.get('tucked', ()):
        return
    k, L = G['k'], _frame(path, rr)[2]
    a = L[-1] - .040 * k
    if a < .1 * k:
        return
    i = [np.interp(a, L, path[:, j]) for j in (0, 1)]
    nn = np.array([np.interp(a, L, _frame(path, rr)[1][:, j]) for j in (0, 1)])
    r = np.interp(a, L, rr)
    hand = S.disc(G['hand' + sd], B.hand_r(G['s']) * k * 1.04)
    S.line(np.array([i + nn * r * q for q in (-1, 0, 1)]), .75, clip=m & ~hand)


def _trouser(S, G, sd, path, rr, m):
    u = G['s']['uni']
    _limb(S, path, rr, m, G['s']['legs'], (u['at'] + 11, 17 if sd == 'L' else 44))
    k = G['k']
    if G.get('sat', 0) > .3 and not G['side']:
        return
    path, rr = np.asarray(path, float), np.asarray(rr, float)
    L = _frame(path, rr)[2]
    if G['side'] and sd == G['near'] or not G['side']:                                          # the cargo pocket on the outside of the thigh
        side = np.sign(path[0, 0] - FL.body(G, [(0, .0)])[0][0]) or 1
        up = _frame(path, rr)[1][len(path) // 4]
        out = 0. if G['side'] else .62 * (1 if up[0] * side > 0 else -1)
        a, h, b = L[-1] * .34, .115 * k, .40 if G['side'] else .34
        for box in ([(out - b, 0), (out + b, 0)], [(out - b, h * .24), (out + b, h * .24)], [(out - b, 0), (out - b, h), (out + b, h), (out + b, 0)]):
            q = []
            for uu, aa in box:
                c, r = np.array([np.interp(a + aa, L, path[:, j]) for j in (0, 1)]), np.interp(a + aa, L, rr)
                v = np.array([np.interp(a + aa, L, _frame(path, rr)[1][:, j]) for j in (0, 1)])
                q.append(c + v * r * np.sin(np.clip(uu, -1, 1) * np.pi / 2))
            S.line(np.array(q), .65, clip=m)


FL.KIT['field'] = dict(paint=_field, collar=_neck, arm=_sleeve, leg=_trouser)
FL.KIT['fleece'] = dict(paint=_field, collar=_neck, arm=_sleeve, leg=_trouser)


# ------------------------------------------------------------------------------------------------ his own black top
TRIDENT = [(0, 1.), (.10, .78), (.085, .30), (.20, .20), (.33, .30), (.33, .62), (.25, .90), (.50, .98), (.50, -.12), (.26, -.12), (.17, -.30), (.05, -.38), (0, -.62)]      # the right half of the small state arms, point up: our own plain cut of it


def _black(S, G, m):
    o, s = On(S, G, m), G['s']
    n = FL._neck_w(G)
    line = dk(BLACK, .45)
    if o.v == 'front':
        o.line([(-.011, .455), (-.011, .345), (.013, .345), (.013, .455)], .7, line, round_=False)      # the opening, its three buttons
        for y in (.430, .398, .366):
            o.ball(.001, y, .0045, (92, 92, 98), 0)
        x, y, h = o.w(.34) * .46, .322, .024
        half = [(px * h * 1.05, py * h) for px, py in TRIDENT]
        o.piece([(x + a, y + b) for a, b in half] + [(x - a, y + b) for a, b in half[::-1]], GREY, 0)
    elif o.v == 'back':
        o.line([(-o.w(.42) * .8, .420), (0, .408), (o.w(.42) * .8, .420)], .7, line)


def _stand(S, G):
    s, n, v = G['s'], FL._neck_w(G), G['view']
    if G['side'] and G.get('torso') is not None:
        for e in S.edge(G['torso']):
            S.stroke(e, 1, closed=True)
    c = dk(BLACK, 1.16)
    put = lambda p: S.shape(S.poly(FL.body(G, np.asarray(p, float) * [{'front': 1, 'right': 1, 'left': -1, 'back': -1}[v], 1])), c, .85)      # noqa: E731
    if v == 'front':
        for sg in (1, -1):
            put([(sg * .004, .446), (sg * n * .55, .470), (sg * (n + .004), .532), (sg * (n + .012), .500), (sg * n * .72, .446), (sg * .004, .420)])
    elif G['side']:
        put([(-.090, .480), (-.082, .518), (.020, .506), (.076, .458), (.086, .426), (.052, .430), (-.010, .468)])
    else:
        put([(-n - .016, .488), (-n - .002, .522), (n + .002, .522), (n + .016, .488), (0, .476)])


FL.KIT['trident'] = dict(paint=_black, collar=_stand)


def dress(s, line):
    """`flat: trident` | `flat: pixel RANK[, fleece]` of a people file on a person."""
    head, *more = [q.strip() for q in line.split(',')]
    kind, *q = head.split()
    if kind == 'trident':
        return dict(s, wear='plain_jumper', kit='trident', top=BLACK, legs=(54, 54, 58), shoe=(44, 38, 36), uni=dict(kind='trident'), hand=.80, unit=B.head_unit(s) * 1.09)      # (his traced head came out small beside the others': their size, shoulders and all, set side by side)
    if kind != 'pixel' or len(q) != 1 or q[0] not in ('major', 'colonel', 'brigadier', 'general') or any(w != 'fleece' for w in more):
        raise ValueError(f'flat {line!r}: trident, or pixel major | colonel | brigadier | general, then fleece')
    f = 'fleece' in more
    at = dict(major=5, colonel=23, brigadier=41, general=67)[q[0]]
    return dict(s, wear='plain_jumper', kit='fleece' if f else 'field', top=FLEECE if f else SAND, legs=SAND, shoe=(122, 100, 72), uni=dict(kind='pixel', rank=q[0], fleece=f, at=at), hand=.82 if s.get('hand', 1) >= .8 else s.get('hand', .82))


# ------------------------------------------------------------------------------------------------ arms round each other's shoulders
def round_shoulders(F):
    """A line of people facing us, arms round each other's shoulders (Sam, 31 Dec: "arms around each other"). F: the film (FROM_PLAN). In its plan `A hand L: on B` then means: his arm goes behind B's back and his hand comes to rest on
    B's FAR shoulder (everywhere else `on B` is the near one, from the front). Returns extra(t) for the film's file, laid over the five once the kit has drawn them: every BODY again, far to near, without the arms that reach behind
    a neighbour (each cut off at its shoulder seam, _cut), so every such arm is behind every body and shows only in the gaps between them; then those hands, on top of the shoulders they hold, wherever everybody is as they sway."""
    was, P, deep = F.spot, __import__('blocks_people'), []

    def spot(s, w, mk, sd, to, t, view):
        if to[0] != 'on' or to[1] not in F.cast or view != 'front':
            return was(s, w, mk, sd, to, t, view)
        if deep:                                                    # asked only where the other's shoulders are: his own arms hang meanwhile (each waited for the other's for ever)
            return F.named_at(w, mk, sd, 'hang', t, view)
        cam, _ = F.level(s['view'])
        x, d = F.seen(s['view'], mk['x'], mk['d'])
        o = F.mark(to[1], t)
        deep.append(1)
        try:
            f = F.frame(s, to[1], o, t, plain_=True)
        finally:
            deep.pop()
        G = P.laid(to[1], f[0], f[1])
        ox, od = F.seen(s['view'], o['x'], o['d'])
        q = max((G['sh' + j] for j in 'LR'), key=lambda j: abs(ox + j[0] - x))
        X, Y = cam.p(ox + q[0] * .72, od, o['up'] + q[1] + .040)
        X0, Y0 = cam.foot(x, d, mk['up'], F.hang(w, t))
        k = cam.ppm(d, mk['up'])
        return np.array([(X - X0) / k, (Y0 - Y) / k, -.27])                    # well behind his own chest: the kit then draws the whole arm behind his body, which ends it on his own outline
    F.spot = spot
    frame, reaches = F.frame, F.reaches

    def behind_(w, t):
        """The sides whose hand is round a neighbour's shoulders at t."""
        out = []
        for sd in 'LR':
            a, b, _ = F.now(F.K[w]['hand ' + sd], t)
            to = (b or a or {}).get('at')
            if to and to[0] == 'on' and to[1] in F.cast:
                out.append((sd, to[1]))
        return out

    def straight(s, w, mk, t, plain_=False):                         # an arm round somebody goes straight out behind him: the elbow back, away from us, not drooping below his shoulder
        f, view, *q = frame(s, w, mk, t, plain_)
        if not plain_ and view == 'front':
            for sd, _ in behind_(w, t):
                B.reach(f, w, 'arm' + sd, B.joints(w, f)['wr' + sd], pole=np.array([0, .25, -1.]))
        return (f, view, *q)
    F.frame = straight

    def there():                                                     # each hand against the shoulder it is on as they both sway (the plan's own check measures from him standing still)
        out = [q for q in reaches() if not any(f"{w}'s {dict(L='left', R='right')[sd]} hand cannot get on {o}:" in q for w in F.cast for sd, o in behind_(w, .001))]
        for s in F.D['shots']:
            for t in np.arange(s['t0'] + .01, s['t1'], .25):
                P_ = {p['who']: (p, P.laid(p['who'], p['f'], p['view'])) for p in F.state(t)['people']}
                for w, (p, G) in P_.items():
                    for sd, o in behind_(w, t):
                        if o in P_:
                            b, H = P_[o]
                            x = [(b['X'] + H['sh' + j][0] / b['m'], b['Y'] - H['sh' + j][1] / b['m']) for j in 'LR']
                            x = max(x, key=lambda q: abs(q[0] - p['X']))
                            off = np.hypot(p['X'] + G['hand' + sd][0] / p['m'] - x[0], p['Y'] - G['hand' + sd][1] / p['m'] - x[1]) * p['m']
                            if off > .12:
                                out.append(f"{w}'s hand is {off * 100:.0f} cm from {o}'s far shoulder at {t:.2f} s")
        return out
    F.reaches = there

    def extra(t):
        s, st = F.shot(t), F.state(t)
        cam, near = B_cam(st), min(q['d'] for q in st['people']) - .2
        hands, bodies = [], []
        for p in st['people']:
            G, arms = P.laid(p['who'], p['f'], p['view']), []
            for sd in 'LR':
                a, b, _ = F.now(F.K[p['who']]['hand ' + sd], t)
                to = (b or a or {}).get('at')
                if to and to[0] == 'on' and to[1] in F.cast:
                    arms.append(sd)
                    X, Y = p['X'] + G['hand' + sd][0] / p['m'], p['Y'] - G['hand' + sd][1] / p['m']
                    hands.append((X, Y, B.hand_r(F.cast[p['who']]) * G['k'] / p['m'], tuple(B.face_of(F.cast[p['who']]).P['col']['skin']), p['m']))
            bodies.append((p['d'], p, G, arms))

        clear = {}

        def behind(im):                                              # the bunker before anybody stands in it: what shows in a gap where no arm is
            clear['im'] = np.array(im.convert('RGB'))

        def go(im):
            page = np.array(im.convert('RGB'))
            who = [(p, G, arms, *_alone(im, cam, p, G, arms)) for _, p, G, arms in sorted(bodies, key=lambda q: -q[0])]
            for _, _, _, _, _, _, zone in who:
                page[zone] = clear.get('im', page)[zone]            # (asked for on its own, by the list of things: the page as it is)
            at = {p['who']: cam.P(p['X'], p['Y'])[0] for p, *_ in who}
            for p, G, arms, whole, _, own, _ in who[::-1]:          # the arms, each as far as the middle of the neighbour it goes behind: never out again past his far shoulder
                x = at[p['who']]
                lo, hi = max([v for v in at.values() if v < x], default=x), min([v for v in at.values() if v > x], default=x)
                m = own.copy()
                m[:, :max(0, int(lo))] = m[:, int(hi):] = 0
                _lay(page, whole, m)
            for _, _, _, _, body, _, _ in who:                       # the bodies over them all
                _lay(page, body)
            im.paste(Image.fromarray(page).convert(im.mode))
            for X, Y, r, skin, m in hands:
                _hand(im, cam, X, Y, r, skin, m)
        far = max(q['d'] for q in st['people']) + .25
        return [(far, behind, 0), (near, go, [[round(float(v), 2) for v in q[:2]] for q in hands])] if hands else []
    return extra


def _lay(page, rgba, m=None):
    a = rgba[..., 3:] / 255. * (1. if m is None else m[..., None])
    page[:] = np.round(rgba[..., :3] * a + page * (1 - a)).astype(np.uint8)


def _alone(im, cam, p, G, arms):
    """One of the line drawn alone on a clear page, twice: (whole, without the arms that reach behind a neighbour, where those arms are: whatever differs; the ground they cover)."""
    import blocks_people as P

    def drawn():
        new = Image.new('RGBA', im.size, (0, 0, 0, 0))
        P.draw(new, cam, p['who'], p['f'], p['X'], p['Y'], p['m'], view=p['view'], shadow=False)
        return np.array(new)
    whole, arm, edge = drawn(), FL._arm, FL._far_edge
    FL._arm = lambda S, G, sd, *a, **k: None if sd in arms else arm(S, G, sd, *a, **k)
    FL._far_edge = lambda S, G, sd, was: None if sd in arms else edge(S, G, sd, was)      # (turned in, the kit asks where an arm that is not there ends)
    try:
        body = drawn()
    finally:
        FL._arm, FL._far_edge = arm, edge
    zone = np.zeros(whole.shape[:2], np.uint8)
    for sd in arms:
        cv2.polylines(zone, [np.array([np.round(cam.P(p['X'] + G[j + sd][0] / p['m'], p['Y'] - G[j + sd][1] / p['m'])) for j in ('sh', 'el', 'hand')], np.int32)], False, 255, int(.30 * cam.S(1.) / p['m']))
    return whole, body, (whole != body).any(-1).astype(np.float32), zone > 0


def B_cam(st):
    import body
    return body.Cam(*st['cam']) if not hasattr(st['cam'], 'P') else st['cam']


def _hand(img, cam, X, Y, r, skin, m):
    """A circle hand laid on a shoulder: flat, one thin line, drawn four times too big and brought down."""
    import houseline
    (x, y), k = cam.P(X, Y), cam.S(1.)
    R, n = r * k, 4
    w = max(1., houseline.nib(k / m))
    a = int(np.ceil(R + 3))
    x0, y0 = int(np.floor(x)) - a, int(np.floor(y)) - a
    size = 2 * a + 1
    big = Image.new('L', (size * n, size * n), 0)
    c = ((x - x0) * n, (y - y0) * n)
    disc = lambda q, v, im: ImageDraw.Draw(im).ellipse([c[0] - q * n, c[1] - q * n, c[0] + q * n, c[1] + q * n], fill=v)      # noqa: E731
    disc(R + w / 2, 255, big)
    img.paste(Image.new(img.mode, (size, size), tuple(FL.INK) + ((255,) if img.mode == 'RGBA' else ())), (x0, y0), big.resize((size, size), Image.BOX))
    big = Image.new('L', (size * n, size * n), 0)
    disc(R - w / 2, 255, big)
    img.paste(Image.new(img.mode, (size, size), skin + ((255,) if img.mode == 'RGBA' else ())), (x0, y0), big.resize((size, size), Image.BOX))


# ------------------------------------------------------------------------------------------------ round two: worn out and smiling (Sam, 31 Dec, 16:03)
SLAPS = (3.08, 3.66, 4.24)                                          # the hand lands, seconds of the clip


def _hand_at(t):
    """The general's left hand, metres from between his feet: lying on Zelensky's back, up beside his ear, down again with a smack, three times, and there it stays."""
    on, up = (.36, 1.27, -.16), (.31, 1.80, -.40)                    # (up: also away from us, so that the arm goes nearly straight and does not fold)
    keys = [(-9., *on), (SLAPS[0] - .50, *on)]
    for n, q in enumerate(SLAPS):
        h = up if n == 0 else (up[0], up[1] - .04, up[2])
        keys += [(q - .25, *h), (q - .10, *h), (q, *on), (q + .12, *on)]
    keys.append((99., *on))
    k = np.array(keys)
    return np.array([np.interp(t, k[:, 0], k[:, j]) for j in (1, 2, 3)])


def _jolt(t):
    """How far each slap knocks him forward, 0 to 1: at once, then back."""
    return max([float(np.interp(t - q, [-.02, .04, .12, .42], [0, 1, .85, 0])) for q in SLAPS])


def _bags(who, F):
    """One thin line under each eye, on this person's own head. (Sam, 31 Dec, 16:31: "Tiredness under eyes a bit heavy. Weary, war-weary, but still fighting": there were dark pouches here.)"""
    P = B.face_of(F.cast[who]).P
    if P.get('weary'):
        return
    P['weary'] = 1
    for e in P['eyes'].values():
        lo = np.array(e['lo'], float)
        x0, x1, y = lo[:, 0].min(), lo[:, 0].max(), lo[:, 1].max()
        m, w = (x0 + x1) / 2, (x1 - x0) / 2
        e['crease'] = list(e.get('crease', []))[:1] + [dict(p=[(m - w * .66, y + 7), (m, y + 13), (m + w * .66, y + 7)], w=1.8, a=.9)]


TURN = dict(zelensky=(1, 1.30, 1.80), colonel=(-1, 1.40, 1.90), general=(1, 1.50, 2.00))      # which way each comes round to the others, from when, by when
STEP = dict(zelensky=(0., 5.15), general=(-.47, 5.25), colonel=(.45, 5.25), brigadier=(1.06, 5.65), major=(-1.08, 5.65))     # where each stands once the camera is in, on the place's plan (from 1.15 by 2.35, as it travels)
LET_GO = 1.76                                                        # until then Zelensky's arms are behind the two beside him


def _ease(t, a, b):
    u = min(1., max(0., (t - a) / (b - a)))
    return u * u * (3 - 2 * u)


def _by_degrees(P):
    """A person part of the way round (f['turned'] = .4): the kit's turned-in drawing is made for 27 degrees; its angle is ONE number in the body and one in the head, so it is drawn at that share of it."""
    import math
    import blocks_face as BF

    def at(f, go):
        u = abs(float(f.get('turned') or 0.))
        if not 0 < u < 1:
            return go()
        was = FL.INWARD, FL.SHOULDERS, FL.HIPS, BF.TURNED
        c = math.cos(math.radians(27. * u))
        FL.INWARD, FL.SHOULDERS, FL.HIPS, BF.TURNED = 27. * u, (c, c), c, 27. * u
        try:
            return go()
        finally:
            FL.INWARD, FL.SHOULDERS, FL.HIPS, BF.TURNED = was
    draw, laid = P.draw, P.laid

    def draw_(img, cam, who, f, *a, **k):
        head = getattr(B.face_of(who if isinstance(who, dict) else P.CAST[who]), '__dict__', {}) if hasattr(P, 'CAST') else {}
        for q in (head, getattr(head.get('F'), '__dict__', {})):      # (the head keeps how far its dome comes forward, at the angle it was first asked for)
            q.pop('_dome', None)
        arm, edge = FL._arm, FL._far_edge
        if f.get('armless') and not _by_degrees.whole:
            FL._arm = FL._far_edge = lambda *b, **c: None
        try:
            return at(f, lambda: draw(img, cam, who, f, *a, **k))
        finally:
            FL._arm, FL._far_edge = arm, edge
    P.draw, P.laid = draw_, lambda who, f, *a, **k: at(f, lambda: laid(who, f, *a, **k))


_by_degrees.whole = False


def weary(F):
    """War-weary, smiling, still fighting: lids a little down over steady eyes, a line under them, brows nearly level, heads up, small quiet mouths; the general's three slaps, and Zelensky knocked forward by each."""
    P = __import__('blocks_people')
    spot, frame, mark, turned_in = F.spot, F.frame, F.mark, F.turned_in
    _by_degrees(P)

    def mark_(w, t):
        m = mark(w, t)
        u = _ease(t, 1.15, 2.35)
        return m and dict(m, x=m['x'] + (STEP[w][0] - m['x']) * u, d=m['d'] + (STEP[w][1] - m['d']) * u)

    def turned_(w, mk, v, t):
        if w not in TURN:
            return turned_in(w, mk, v, t)
        sg, a, b = TURN[w]
        u = round(_ease(t, a, b), 3)
        return sg * u if u > .04 else 0
    droop = dict(zelensky=(.64, 1., 0.), general=(.64, 1., 1.), colonel=(.62, 1., 0.), brigadier=(.64, 2., -1.), major=(.60, 2., 2.))      # lids, the chin's sink and the head's tip, degrees
    for w in droop:
        _bags(w, F)

    def spot_(s, w, mk, sd, to, t, view):
        if w == 'general' and sd == 'L' and to[0] == 'to':
            u = _ease(t, 1.35, 2.0)
            return _hand_at(t) * u + np.array([.585, 1.325, -.16]) * (1 - u)
        if w == 'colonel' and sd == 'R' and to[0] == 'to':                                             # her arm goes behind his back: the whole sleeve is seen as far as his outline
            u = _ease(t, 1.35, 1.9)
            return np.array([-.42, 1.24, -.16]) * u + np.array([-.575, 1.325, -.16]) * (1 - u)
        if to[0] == 'to':                                                                              # behind a neighbour: Zelensky's as far as their far shoulders, the major's and the brigadier's as far as their backs
            return np.array([*to[1:3], -.20])
        return spot(s, w, mk, sd, to, t, view)

    def frame_(s, w, mk, t, plain_=False):
        f, *q = frame(s, w, mk, t, plain_)
        lids, sink, tip = droop[w]
        f = dict(f, R=np.array(f['R']), shrug={sd: -.010 for sd in 'LR'}, ex=dict(f['ex']))
        ex = f['ex']
        if w in ('zelensky', 'colonel'):                                 # the shared smile: their heads tip in towards each other
            u = float(np.interp(t, [1.5, 1.9], [0, 1]))
            tip += (5. if w == 'zelensky' else -5.) * u
            if w == 'zelensky' and t > SLAPS[0]:                                                       # and each slap shakes a little more of a laugh out of him
                ex['smile'] = ex.get('smile', 0.) + .15
        ex.update(lids=lids, worry=.42, browL=0., browR=0., squint=.12, frown=0.)
        ex['smile'] = max(ex.get('smile', 0.), 1.05)
        silent = dict(zelensky=1.45 < t < 3.5, colonel=t < 3.5, major=t < 1.5).get(w, False)          # who only smiles, mouth shut, while the others sing (story/auld_kyiv-plan.txt, lines 1 to 3)
        if silent:
            ex.update(jaw=0., wide=.25, lip_up=0.)
        elif ex.get('jaw', 0.) > .05:                                                                 # sung through a smile: the round vowels (this line is nearly all oo and aw) as a smiler sings them, wide and showing teeth, not a small round hole
            n = {7: 5., 8: 4., 9: 4.}.get(int(round(ex.get('say', 1))))
            ex.update(wide=.8, lip_up=.30, pucker=0., say=n or ex.get('say', 1.))
        ex['jaw'] = ex.get('jaw', 0.) * .62
        f['R'][B.B['head']] = B.Rx(sink) @ f['R'][B.B['head']]
        f['tilt'] = float(f.get('tilt') or 0.) + tip
        if w == 'zelensky' and t < LET_GO:
            f['armless'] = 1
        if w == 'zelensky' and t > 2.5:
            j = _jolt(t)
            if j > .01:
                P.shift_weight(f, w, .055 * j)
                f['R'][B.B['head']] = B.Rx(7. * j) @ f['R'][B.B['head']]
                if j > .8:
                    ex['lids'] = .12
        return (f, *q)
    F.spot, F.frame, F.mark, F.turned_in = spot_, frame_, mark_, turned_

    def extra(t):
        """Zelensky's own arms while they are round the two beside him: behind both of them, in front of the two at the back; and the four hands that lie on a far shoulder (his two, the general's, the colonel's), on top of everybody."""
        if t >= LET_GO:
            return []
        st = F.state(t)
        p = {q['who']: q for q in st['people']}
        z = p['zelensky']
        cam, G = B_cam(st), P.laid('zelensky', z['f'], z['view'])
        at = {sd: (z['X'] + G['hand' + sd][0] / z['m'], z['Y'] - G['hand' + sd][1] / z['m']) for sd in 'LR'}

        def arms(im):
            _by_degrees.whole = True
            try:
                whole, _, own, _ = _alone(im, cam, z, G, ['L', 'R'])
            finally:
                _by_degrees.whole = False
            page = np.array(im.convert('RGB'))
            _lay(page, whole, own)
            im.paste(Image.fromarray(page).convert(im.mode))

        def hands(im):
            for w, sds in (('zelensky', 'LR'), ('general', 'L'), ('colonel', 'R')):
                q = p[w]
                H = P.laid(w, q['f'], q['view'])
                for sd in sds:
                    _hand(im, cam, q['X'] + H['hand' + sd][0] / q['m'], q['Y'] - H['hand' + sd][1] / q['m'], B.hand_r(F.cast[w]) * H['k'] / q['m'], tuple(B.face_of(F.cast[w]).P['col']['skin']), q['m'])
        back = (max(p['general']['d'], p['colonel']['d']) + min(p['major']['d'], p['brigadier']['d'])) / 2
        out = [(back, arms, [round(float(v), 2) for q in at.values() for v in q])]
        if t < 1.36:
            out.append((min(q['d'] for q in p.values()) - .2, hands, [round(float(v), 2) for q in at.values() for v in q]))
        return out
    return extra
