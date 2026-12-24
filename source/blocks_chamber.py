"""MAP  blocks_chamber: what the House of Commons people wear that nobody else does (House of Commons on the body kit, chat 1; Sam, 23 Dec). Flat drawings, one colour a shape, front, side and back.

  gown(s) ........... the Speaker's black gown, open over a black waistcoat, white shirt and tie, as on 17 Dec (references/commons/speaker-gown): the kit's robe with its own fronts
  printed(s, c) ..... a dress with a printed ribbon swirl in the colour c, a high neck and long sleeves (Laura Trott, 17 Dec); the print lies on the cloth and goes with it
  In a people file: `flat: gown` or `flat: swirl 214 160 176` (blocks_people puts them on)
"""
import numpy as np

import blocks_body as B
import blocks_flat as FL
from blocks_dd_b import On, cuff, stand

dk = B.dk
GOWN, VEST = (43, 43, 49), (25, 25, 29)


# ------------------------------------------------------------------------------------------------ the Speaker
def gown(s):
    s = {k: v for k, v in s.items() if k not in ('short', 'seam')}
    s.update(wear='robe', kit='gown', robe=GOWN, top=VEST, legs=(30, 30, 35), shirt=s.get('shirt', (244, 244, 242)), tie=s.get('tie', (56, 88, 178)))
    return s


def _gown(S, G, m):
    """Waistcoat, shirt and tie between the gown's fronts; behind, the yoke and the gathers under it."""
    o, s = On(S, G, m), G['s']
    n = FL._neck_w(G)
    if o.v == 'back':
        o.line([(-.20, .372), (-.10, .345), (0, .338), (.10, .345), (.20, .372)], .8)
        for x in (-.12, -.06, 0, .06, .12):
            o.line([(x, .345 + abs(x) * .16), (x * 1.06, .25)], .6)
        return
    ln = (70, 70, 78)
    if o.side:
        f = o.f
        ys = np.linspace(.33, .50, 9)
        fx = [f(min(y, .455)) for y in ys]
        o.piece([(x - .052 * ((y - .33) / .17) ** .8, y) for x, y in zip(fx, ys)] + [(x + .04, y) for x, y in zip(fx, ys)][::-1], s['shirt'], .8)
        o.piece([(x - .014, y) for x, y in zip(fx, ys)] + [(x + .04, y) for x, y in zip(fx, ys)][::-1], s['tie'], .75)
        for e in S.edge(m):
            S.stroke(e, 1, closed=True)
        return
    bot = .275
    h = lambda y: (n + .010) * np.clip((y - bot) / (.462 - bot), 0, 1) ** .9
    ys = np.linspace(bot, .462, 9)
    o.piece([(-h(y), y) for y in ys] + [(-n - .006, .56), (n + .006, .56)] + [(h(y), y) for y in ys[::-1]], s['shirt'], .85)
    b = [(min(w, max(0, h(y) - .001)), y) for w, y in ((.0115, .464), (.017, .42), (.023, .37), (.027, .33), (.026, .30), (0, bot))]
    o.piece(b + [(-x, y) for x, y in b][::-1], s['tie'], .85)
    o.line([(0, bot), (0, -.05)], .8, ln)
    for y in (.235, .175, .115, .055):
        o.ball(.010, y, .0055, (88, 88, 96), .5)


def _gown_arm(S, G, sd, path, rr, m):
    """A white cuff showing at the end of the wide sleeve."""
    Wr, E, k = G['wr' + sd], G['el' + sd], G['k']
    fa = B.unit(Wr - E)
    lk = (.3 + .7 * G['s']['limb'])
    c = S.tube([Wr - fa * .004 * k, Wr + fa * .016 * k], np.array([.036, .036]) * k * (.4 + .6 * lk), start=False)
    if np.linalg.norm(Wr - E) > .12 * k:
        S.shape(c & ~m & ~S.disc(G['hand' + sd], B.hand_r(G['s']) * k), G['s']['shirt'], .8)


FL.KIT['gown'] = dict(paint=_gown, arm=_gown_arm, cover=True)


# ------------------------------------------------------------------------------------------------ the printed dress
def printed(s, c, long=.60):
    s = {k: v for k, v in s.items() if k not in ('short', 'seam')}
    s.update(wear='plain_jumper', kit='swirl', print=c)
    s['skirt'] = dict(s['skirt'], print=_skirt_print, long=long)
    return s


def _ribbon(x, y, r, a, turn, w):
    """One printed ribbon, a long S that swells and ends in points: (x, y) its middle, r its size, a which way it lies (degrees), turn how much it curls (150: a full S), w its width."""
    q = np.linspace(0, 1, 40)
    h = np.radians(a) + np.radians(turn) * np.sin(2 * np.pi * q) * (1.15 - .3 * q)      # the way it heads at each step: out one way, back the other
    p = np.cumsum(np.c_[np.cos(h), np.sin(h)], 0) / 40 * r * 4.2
    p = p - p.mean(0)
    d = w * .40 * np.sin(np.pi * q) ** .8 * (.55 + .45 * np.cos(4 * np.pi * q) ** 2)
    n = np.c_[-np.sin(h), np.cos(h)]
    return np.vstack([p + n * d[:, None], (p - n * d[:, None])[::-1]]) + [x, y]


# where the curls lie, front and back alike: x across (metres), y up from the hips
BODY = [(x, y, r, a, 62 if i % 2 else -70, w) for i, (x, y, r, a, _, w) in enumerate([(-.115, .400, .052, 200, 150, .021), (.060, .415, .046, 20, 160, .019), (.128, .335, .050, 250, 150, .021), (-.030, .320, .056, 100, 160, .021), (-.120, .255, .046, 330, 150, .019), (.055, .235, .054, 190, 150, .021), (-.045, .160, .050, 20, 150, .020), (.100, .130, .046, 270, 150, .019)])]
SKIRT = [(x, y, r, a, -66 if i % 2 else 72, w) for i, (x, y, r, a, _, w) in enumerate([(.18, .16, .060, 200, 150, .024), (.58, .12, .056, 30, 160, .022), (.86, .30, .052, 260, 150, .022), (.36, .38, .064, 100, 150, .024), (.70, .52, .060, 200, 150, .024), (.15, .62, .056, 330, 150, .022), (.46, .74, .062, 30, 150, .024), (.84, .82, .054, 110, 150, .022)])]
ARM = [(.16, .3), (.36, -.3), (.62, .3), (.84, -.25)]


def _swirl(S, G, m):
    o, c = On(S, G, m), G['s']['print']
    n = FL._neck_w(G)
    for x, y, r, a, turn, w in BODY:
        p = _ribbon(x, y, r, a, turn, w)
        if o.side:
            p = (p - [x, y]) * [.8, 1] + [x * .62, y]
        elif o.v == 'back':
            p = p * [-1, 1]
        S.fill(m & S.poly(o.at(p)), c)


def _swirl_collar(S, G):
    if G['side'] and G.get('torso') is not None:                          # from the side the plain jumper draws the body itself: the print goes on after it
        _swirl(S, G, G['torso'] & ~G['skirt'] if G.get('skirt') is not None else G['torso'])
        for e in S.edge(G['torso'] & ~G['skirt'] if G.get('skirt') is not None else G['torso']):
            S.stroke(e, 1, closed=True)
    stand(S, G, G['s']['top'], .540, .470, 1.18)


def _swirl_arm(S, G, sd, path, rr, m):
    k = G['k']
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
    for i, (u, off) in enumerate(ARM):
        j = min(int(np.searchsorted(L, u * L[-1])), len(path) - 2)
        d = B.unit(path[j + 1] - path[max(0, j - 1)])
        c = path[j] + np.array([-d[1], d[0]]) * off * rr[j]
        p = _ribbon(0, 0, .034, 70 if i % 2 else 20, 66 if i % 2 else -66, .018) * k
        S.fill(m & S.poly(p @ np.array([[d[0], d[1]], [-d[1], d[0]]]) + c), G['s']['print'])


def _skirt_print(S, G, m, A, B_):
    """A, B_: the skirt's two edges, waist to hem: a curl keeps its place across and down the cloth, however it swings or lies on the lap."""
    k = G['k']
    for x, y, r, a, turn, w in SKIRT:
        i = int(round(y * (len(A) - 1)))
        c = A[i] + (B_[i] - A[i]) * x
        S.fill(m & S.poly(_ribbon(0, 0, r, a, turn, w) * k + c), G['s']['print'])


FL.KIT['swirl'] = dict(paint=_swirl, collar=_swirl_collar, arm=_swirl_arm)


def dress_as(s, line):
    """`flat: ...` of a people file on a person: 'gown', or 'swirl R G B'."""
    w = line.split()
    if w[0] == 'gown':
        return gown(s)
    if w[0] == 'swirl' and len(w) == 4:
        return printed(s, tuple(int(v) for v in w[1:]))
    raise ValueError(f'flat {line!r}: gown, or swirl R G B')
