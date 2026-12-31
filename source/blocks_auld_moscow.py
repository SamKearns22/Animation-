"""MAP  blocks_auld_moscow: what Vladimir Putin and Kim Jong Un wear in Auld Lang Syne (31 Dec 2026), drawn from their photos (references/faces/putin a04, a05; references/faces/kim k02, k06, k07).
Flat drawings, one colour a shape, front, side and back; blocks_putin.py and blocks_kim.py (found by the head's name) bring them in.

  SEVEN['putin'] ........... his own body and a dark suit, white shirt, dark red tie (`head: house putin` is enough)
  SEVEN['kim'] ............. his own body and the black buttoned suit: closed collar, five buttons, four pocket flaps, the small red pin on his left breast
  flat: greatcoat R G B .... for anybody: a long winter overcoat worn buttoned up. `, double`: two rows of buttons, closed high (Kim); else one row with the shirt and tie in its V (Putin). `, pin`: the red pin
  holds: R champagne ....... for anybody: a tall champagne glass by its stem, bubbles rising (`tilt`, `level` as any held thing)
  fade(D) .................. Kim's shaved sides and back: one flat patch of stubble on the skin under his block of hair, front, side, back and turned (references/faces/kim/trace.py `worn`)
"""
import re

import numpy as np

import blocks_body as B
import blocks_face as BF
import blocks_flat as FL
import blocks_shapes as SH
from blocks_dd_b import On, _curve, _leaf, _w

dk = B.dk
WHITE, PIN, BUTTON = (240, 239, 234), (196, 40, 44), (22, 22, 26)
SUIT, SHOE = (46, 46, 53), (30, 28, 32)
_own = lambda word: {k: v for k, v in SH.shape(word, 'm').items() if k not in ('short', 'seam', 'style', 'skin', 'hair', 'brow')}      # noqa: E731
B.SEVEN['putin'] = dict(_own('average'), face='putin', wear='two_piece', top=(44, 47, 60), legs=(44, 47, 60), shirt=WHITE, tie=(122, 30, 44), shoe=SHOE)
B.SEVEN['kim'] = dict(_own('heavy'), face='kim', wear='two_piece', kit='kim', top=SUIT, legs=SUIT, shirt=SUIT, tie=None, shoe=SHOE)
for _n in ('putin', 'kim'):
    B.SEVEN[_n].update(hand=.80, arms=.92)                       # hands as in First Strike: a fifth of the head's height
    B.CAST[_n] = dict(style='none', skin=B.SK, hair=(40, 34, 32), brow=(40, 34, 32), **B.SEVEN[_n])
mir = lambda p: [(-x, y) for x, y in p]                          # noqa: E731


def _pin(o, x, y):
    """The party pin: a small red flag."""
    o.piece([(x - .0105, y + .008), (x + .0105, y + .010), (x + .0105, y - .007), (x - .0105, y - .009)], PIN, .6)


# ------------------------------------------------------------------------------------------------ Kim's black buttoned suit
def _suit(S, G, m):
    o, s = On(S, G, m), G['s']
    c = s['top']
    if o.v == 'front':
        o.line([(.012, .470), (.014, .20), (.014, -.16)], .8)
        for y in np.linspace(.395, .035, 5):
            o.ball(-.001, y, .0078, BUTTON, .55)
        for sg in (1, -1):
            for x, y, w, h in ((.108, .335, .040, .024), (.118, .050, .050, .028)):
                o.piece([(sg * (x - w), y), (sg * (x + w), y + .004), (sg * (x + w), y - h + .004), (sg * x, y - h - .006), (sg * (x - w), y - h)], c, .7)
        _pin(o, .100, .372)
    elif o.side:
        x = o.f(.05) - .070
        o.piece([(x - .040, .052), (x + .034, .056), (x + .034, .026), (x - .003, .018), (x - .040, .022)], c, .7)
    else:
        o.line([(0, .486), (0, -.14)], .7)


def _closed_collar(S, G, c, low=0.):
    """A collar that stands and folds over, shut at the throat: the same cloth, front, side and back."""
    n = FL._neck_w(G)
    G['stand'] = S.mask() if G.get('stand') is None else G['stand']
    if G['view'] == 'front':
        for sg in (-1, 1):
            _leaf(S, G, _curve([(sg * .001, .470 - low), (sg * .001, .470 - low), (sg * n * .62, .492), (sg * n * 1.03, .532), (sg * n * 1.03, .532), (sg * n * 1.17, .498), (sg * n * .96, .462 - low * .6), (sg * .046, .436 - low), (sg * .046, .436 - low)]), c, .9)
    elif G['side']:
        _leaf(S, G, _curve([(-.084, .548), (-.084, .548), (-.020, .530), (.044, .500), (.080, .476), (.080, .476), (.070, .436), (.070, .436), (.018, .470), (-.092, .502), (-.092, .502)]) * [G['face'], 1], c, .9)
    else:
        _leaf(S, G, _curve([(-n * 1.06, .500), (-n * 1.04, .530), (-n * 1.04, .530), (0, .522), (n * 1.04, .530), (n * 1.04, .530), (n * 1.06, .500), (n * 1.06, .500), (0, .488), (-n * 1.06, .500)]), c, .9)


FL.KIT['kim'] = dict(paint=_suit, collar=lambda S, G: _closed_collar(S, G, G['s']['top']))


# ------------------------------------------------------------------------------------------------ the overcoat, buttoned up
def greatcoat(s, nums, more, line):
    """`flat: greatcoat R G B, double, pin` on a CAST entry (blocks_uniforms.dress_as)."""
    if len(nums) != 3 or not all(re.fullmatch(r'\d+', q) for q in nums) or any(q not in ('double', 'pin') for q in more):
        raise ValueError(f'flat {line!r}: greatcoat R G B, then double, pin')
    c, two = tuple(int(v) for v in nums), 'double' in more
    s = dict(s, wear='robe', kit='greatcoat', robe=c, under=s['top'], top=c, robe_long=.72 if two else .60, gape=.135, uni=dict(kind='greatcoat', double=two, pin='pin' in more))
    s.pop('design', None)
    return s


def _coat_paint(S, G, m):
    """On the body under the coat's fronts: from behind its seam, half belt and vent."""
    o, s = On(S, G, m), G['s']
    if o.v == 'back':
        o.line([(0, .486), (0, .104)], .7)
        o.piece([(-.088, .104), (.088, .104), (.088, .068), (-.088, .068)], s['robe'], .8)
        for x in (-.072, .072):
            o.ball(x, .086, .0070, BUTTON, .5)
        o.line([(0, .066), (0, -.40)], .8)


def _coat_front(S, G):
    """Everything on the front, over the two panels: shut down the middle, the V with what is under it, the collar and lapels, buttons, pockets."""
    s, n, v, u = G['s'], FL._neck_w(G), G['view'], G['s']['uni']
    c, two = s['robe'], u['double']
    G['stand'] = S.mask() if G.get('stand') is None else G['stand']
    whole = ~S.mask()
    o = On(S, G, whole)
    if v == 'back':
        _leaf(S, G, _curve([(-n * 1.10, .526), (-n * 1.10, .526), (0, .516), (n * 1.10, .526), (n * 1.10, .526), (n + .036, .488), (n + .036, .488), (0, .466), (-n - .036, .488), (-n - .036, .488)]), c, .9)
        return
    low = .330 if two else .245                                   # where it shuts
    if G['side']:
        f, g = (lambda y: _w(G, y)[1]), G['face']
        ys = np.linspace(low, .49, 9)
        edge = [(f(min(y, .455)) - .040 * ((y - low) / (.49 - low)) ** .8, y) for y in ys]
        m = G['torso']
        o.piece(edge + [(f(min(y, .455)) + .05, y) for y in ys[::-1]], s['under'] if two else s.get('shirt', WHITE), .75, clip=m)
        if not two:
            o.piece([(f(min(y, .455)) - .013, y) for y in ys] + [(f(min(y, .455)) + .05, y) for y in ys[::-1]], s.get('tie') or s['under'], .7, clip=m)
            _leaf(S, G, _curve([(-.076, .546), (-.076, .546), (-.020, .528), (.040, .500), (.074, .478), (.074, .478), (.066, .446), (.066, .446), (.020, .478), (-.080, .510), (-.080, .510)]) * [g, 1], s.get('shirt', WHITE), .8)
        else:
            _closed_collar(S, G, s['under'])
        z = f(low)
        lap = [(-.090, .528), (-.090, .528), (-.030, .516), (.022, .492), (f(.42) - .036, .430), (z - .012, low), (z - .012, low), (f(.36) - .064, .352), (f(.40) - .088, .400), (f(.40) - .088, .400), (f(.42) - .060, .424), (f(.42) - .060, .424), (-.010, .460), (-.098, .492), (-.098, .492)]
        _leaf(S, G, _curve(lap) * [g, 1], c, .9)
        x = -.004
        o.piece([(x - .022, .055), (x + .002, .064), (x + .038, -.036), (x + .014, -.044)], c, .75, clip=whole)
        return
    P = FL._skirt(G)
    a, b = P['a'][0], P['b'][0]
    k = min(len(a), len(b))
    cut = lambda q: q[q[:, 1] < FL.body(G, [(0, low + .05)])[0][1]]                    # noqa: E731
    S.fill(S.poly(np.vstack([cut(a[:k]), cut(b[:k])[::-1]])) if G['pose_sat'] is None else S.mask(), c) if 'pose_sat' in G else S.fill(S.poly(np.vstack([cut(a), cut(b)[::-1]])), c)
    S.line(np.array([a[-1], b[-1]]), 1.)
    # what is under it, in the V
    if two:
        _v(S, G, n, low, s['under'])
        o.line([(0, .46), (.001, low + .01)], .6)
        _closed_collar(S, G, s['under'])
    else:
        _v(S, G, n, low, s.get('shirt', WHITE))
        t = s.get('tie')
        if t:
            o.piece([(-.0115, .462), (.0115, .462), (.0225, low + .060), (0, low - .004), (-.0225, low + .060)], t, .75, clip=whole)
        for sg in (1, -1):
            _leaf(S, G, _curve([(sg * .004, .488), (sg * .004, .488), (sg * n * .6, .497), (sg * n * 1.02, .522), (sg * n * 1.02, .522), (sg * n * 1.12, .499), (sg * n * .84, .436), (sg * n * .84, .436), (sg * .018, .466), (sg * .018, .466)]), s.get('shirt', WHITE), .85)
        if t:
            _leaf(S, G, _curve([(-.0170, .490), (-.0170, .490), (.0170, .490), (.0170, .490), (.0120, .456), (.0120, .456), (-.0120, .456), (-.0120, .456)]), t, .85)
    # collar and lapels
    e = .052 if two else .020                                     # how far the upper front laps over
    for sg in (-1, 1):
        x = e if sg > 0 else -e
        p = [(sg * n * 1.00, .502), (sg * n * 1.07, .540), (sg * n * 1.07, .540), (sg * (n + .034), .522), (sg * (n + .066), .474), (sg * (n + .066), .474), (sg * (n + .036), .446), (sg * (n + .036), .446), (sg * (n + .070), .430), (sg * (n + .070), .430), (sg * (n + .044), low + .075), (x if sg > 0 else -.004, low), (x if sg > 0 else -.004, low), (sg * (n * .60), low + .070 + (.02 if two else .05)), (sg * n * .93, .452)]
        _leaf(S, G, _curve(p), c, .9)
        S.line(FL.body(G, np.array([(sg * (n + .036), .446), (sg * (n + .004), .470)])), .8)
    # its edge, all the way down, and the buttons
    foot = lambda x: a[-1] * (.5 + x / .4) + b[-1] * (.5 - x / .4)                      # noqa: E731
    top = [FL.body(G, [(-e, y)])[0] for y in (low, .20, .08, .0)] if not two else [FL.body(G, [(-e, y)])[0] for y in (low + .012, .20, .08, .0)]
    sway = (a[-1] + b[-1]) / 2 - FL.body(G, [(0, 0.)])[0]
    end = np.array([top[-1][0] + sway[0], (a[-1][1] + b[-1][1]) / 2])
    S.line(np.vstack([top, [top[-1] + (end - top[-1]) * q for q in (.35, .7, 1.)]]), .85)
    for y in (np.linspace(low - .030, .030, 3) if two else np.linspace(low - .026, .020, 3)):
        for x in ((-.036, .050) if two else (0.,)):
            o.ball(x, y, .0098 if two else .0088, BUTTON, .55)
    # pockets
    w = o.w(.02) - .040
    for sg in (1, -1):
        o.piece([(sg * (w - .046), .040), (sg * (w + .010), .048), (sg * (w + .012), .016), (sg * (w - .044), .008)], c, .75, clip=G['torso'] | S.poly(P['a' if sg > 0 else 'b'][1]))
    if u['pin']:
        _pin(o, n + .092, .386)


def _v(S, G, n, low, c):
    S.shape(S.poly(FL.body(G, _curve([(-n * 1.04, .515), (-n * 1.04, .515), (0, .500), (n * 1.04, .515), (n * 1.04, .515), (n * .66, low + .10), (.004, low - .004), (.004, low - .004), (-n * .66, low + .10)]))), c, .8)


FL.KIT['greatcoat'] = dict(paint=_coat_paint, collar=_coat_front)


# ------------------------------------------------------------------------------------------------ Kim's shaved sides
STUBBLE = (172, 142, 120)


def fade(D):
    """The shaved hair under his block, in stubble's colour, and the block's own lower edge: from behind, turned in and square on (from the side blocks_side draws the piece with its colour itself)."""
    hair = D.mask([BF.HAIR])
    e, _ = D.edge(D.field(D.N == BF.HAIR), D.P.get('lw', 2.6))
    if D.R[2, 2] > .3:                                            # facing us, or turned in: only what stands beside the ear, below his sideburns
        q = np.array([(-300, -37, -100), (300, -37, -100), (300, 200, -100), (-300, 200, -100.)])
        D.poly(q, STUBBLE, hair * (1 - e), seen=False)
        D.stroke(np.c_[np.linspace(-300, 300, 60), np.full(60, -37.), np.full(60, -100.)], 2.4, BF.INK, (1, 1), clip=hair, seen=False)
        return
    for sd in (-1, 1):
        top = BF.smooth([(-70, -36), (-112, -44), (-160, -54), (-215, -60), (-250, -64), (-264, -66)], 60)      # (z, y) of the block's lower edge, its sideburn to the middle of the back
        x = np.interp(top[:, 0], [-264, -258, -240, -200, -150, -110, -70], [0, 34, 72, 108, 128, 136, 140])
        X = np.c_[sd * x, top[:, 1], top[:, 0]]
        D.poly(np.vstack([X, X[::-1] + [0, 190, 0]]), STUBBLE, hair * (1 - e), seen=False)
        D.stroke(X, 2.4, BF.INK, (1, 1), clip=hair, seen=False, flat=False)


fade.flat = 1


# ------------------------------------------------------------------------------------------------ the champagne
def champagne(S, G, sd, how):
    """A champagne flute held by its stem, the fist round it: foot below, gold wine above (.064 x .25 m, a real one's size). Reached out past his shoulder to meet another it leans that way, so the rims touch and not the fists."""
    import blocks_poses as BP
    h, (c, ax, _) = G['hand' + sd], FL._on(G, .25)
    out = (h - c) @ ax / G['k']
    if G['view'] == 'front':
        u = float(np.clip((abs(out) - .285) / .05, 0, 1))
        how = dict(how, tilt=how.get('tilt', 0.) + 20.5 * u * u * (3 - 2 * u) * (1 if out > 0 else -1))
    at, o, k = BP._prop(S, G, sd, how)
    glass, wine = (222, 230, 232), how.get('col', (222, 164, 62))
    cv = lambda P: S.poly(at(_curve(P)))                          # noqa: E731
    S.shape(S.poly(at([(-.031, -.078), (.031, -.078), (.027, -.071), (.005, -.066), (.005, .026), (-.005, .026), (-.005, -.066), (-.027, -.071)])), glass, soft=.7 * S.ss)
    S.shape(cv([(-.005, .022), (-.005, .022), (-.024, .056), (-.031, .106), (-.028, .172), (-.028, .172), (.028, .172), (.028, .172), (.031, .106), (.024, .056), (.005, .022), (.005, .022)]), glass, soft=.8 * S.ss)
    S.shape(cv([(-.004, .031), (-.004, .031), (-.0208, .060), (-.0268, .106), (-.0255, .146), (-.0255, .146), (.0255, .146), (.0255, .146), (.0268, .106), (.0208, .060), (.004, .031), (.004, .031)]), wine, soft=.5 * S.ss)
    BP._fist(S, G, sd, how, S.disc(h, B.hand_r(G['s']) * G['k'] * .98) & S.poly(at([(-.2, -.2), (.2, -.2), (.2, .2), (-.2, .2)])), BP._skin(G), .9)


FL.HELD['champagne'] = champagne
