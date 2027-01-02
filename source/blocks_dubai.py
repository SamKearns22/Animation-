#!/usr/bin/env python3
"""MAP  blocks_dubai: everybody in the Dubai street of This Again... (shot 6, 2 Jan 2027). Flat drawings in the house style, all invented, seen from the SIDE (the hats and headcloths are drawn for that view only).
Page: notes/this-again-dubai-job.md. The street itself: places_dubai.py. Photos: references/this-again/sources.tsv (dubai-uniform-*).

  CAST_ .................... who they are: put into the body kit's cast by people()
  wear(s, words) ........... the new clothes on a cast entry: kandura (white robe, headcloth, black cord) | abaya R G B (long black, headscarf R G B) | site R G B (overalls, hi-vis, hard hat) | rider R G B (helmet, box on his back)
                             police (sand shirt and trousers, dark green beret, belt, red cord; no real badge) | expat R G B (polo, shorts, flip-flops)
  phone(S, p, ang) ......... the expat's phone, its back a little towards us
  RUN ...................... who runs for the shelter: (who, the second they reach the ramp's mouth, metres away when they come in, and at the mouth, how much faster than the kit's run)
  fight() .................. the expat filming, the two policemen, the blows: every one's drawings for the whole shot, worked out once
  items(t) ................. everybody in the picture at second t of the shot: [(metres away, draw(PIL page, its array))], for places_dubai.paint
"""
import copy
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blocks_body as B                 # noqa: E402
import blocks_flat as FL                # noqa: E402
import blocks_shapes as SH              # noqa: E402
import blocks_skirts as SK              # noqa: E402
import blocks_uniforms as UN            # noqa: E402
import blocks_auld_blessed as AB        # noqa: E402,F401  (its robe top and sandals)
import blocks_folk as FO                # noqa: E402
import blocks_poses as PO               # noqa: E402
from blocks_dd_b import On, _curve, cuff      # noqa: E402

dk = B.dk
SAND, GREEN, GOLD, CORD, BELT, WINE = (206, 180, 138), (38, 66, 56), (206, 168, 84), (172, 50, 52), (62, 50, 42), (92, 42, 40)
WHITE, BLACK, CLOTH = (240, 238, 230), (40, 40, 46), (236, 234, 226)
HIVIS, SILVER = (236, 128, 52), (206, 208, 204)
if len(FO.SKINS) < 7:                                                        # the seventh: a fair man who has been in the sun too long
    FO.SKINS.append(dict(FO.SKINS[1], skin=(232, 150, 126), shade=(208, 120, 98)))


# ------------------------------------------------------------------------------------------------ on the head (side view)
def _at(G):
    q, F = PO.spots(G), B.face_of(G['s'])
    return q['at'], F.y0, F.y1


def _lay(S, at, P, col, w=1., smooth=True):
    S.shape(S.poly(np.array([at(x, y) for x, y in (_curve(P) if smooth else P)])), col, w)


def _ln(S, at, P, w=.7, col=B.INK):
    S.line(np.array([at(x, y) for x, y in (_curve(P, False) if len(P) > 2 else P)]), w, col)


def _blow(G):
    """How far loose cloth trails behind him (head units), from how he sways."""
    return float(np.clip(G.get('sway', 0.) * G['face'] * -420, -70, 46))


def _ghutra(S, G):
    at, y0, y1 = _at(G)
    H, b = y1 - y0, _blow(G)
    P = [(96, y1 - .70 * H), (92, y0 + 6), (40, y0 - 22), (-34, y0 - 30), (-112, y0 - 10), (-158, y1 - .66 * H), (-176 - .3 * b, y1 - .28 * H), (-196 - .8 * b, y1 + 34), (-200 - b, y1 + 104), (-120 - b, y1 + 122),
         (-46 - .7 * b, y1 + 92), (-14 - .4 * b, y1 + 30), (-2, y1 - .14 * H), (22, y1 - .40 * H), (54, y1 - .62 * H)]
    _lay(S, at, P, CLOTH)
    _ln(S, at, [(-40, y1 - .44 * H), (-70 - .3 * b, y1 - .10 * H), (-84 - .8 * b, y1 + 70)], .6, dk(CLOTH, .62))
    _ln(S, at, [(-104, y1 - .46 * H), (-130 - .3 * b, y1 - .06 * H), (-146 - .9 * b, y1 + 84)], .6, dk(CLOTH, .62))
    for d in (0, 17):                                                       # the black cord, twice round
        _ln(S, at, [(98, y1 - .785 * H - d), (-30, y1 - .80 * H - d), (-150, y1 - .70 * H - d)], 2.6, BLACK)


def _sheila(S, G, col):
    at, y0, y1 = _at(G)
    H, b = y1 - y0, _blow(G)
    P = [(104, y1 - .76 * H), (90, y0 + 4), (36, y0 - 20), (-36, y0 - 28), (-116, y0 - 6), (-164, y1 - .62 * H), (-170 - .3 * b, y1 - .24 * H), (-150 - .6 * b, y1 + 30), (-166 - b, y1 + 92), (-90 - .6 * b, y1 + 118), (20, y1 + 104),
         (66, y1 + 62), (72, y1 + 8), (40, y1 - .06 * H), (30, y1 - .26 * H), (36, y1 - .48 * H), (64, y1 - .66 * H)]
    _lay(S, at, P, col)
    _ln(S, at, [(28, y1 - .20 * H), (-30, y1 + 4), (-100 - .4 * b, y1 + 40)], .6, dk(col, .6) if sum(col) > 260 else (88, 86, 92))
    _ln(S, at, [(40, y1 + 16), (0, y1 + 44), (-70, y1 + 84)], .6, dk(col, .6) if sum(col) > 260 else (88, 86, 92))


def _hard_hat(S, G, col):
    at, y0, y1 = _at(G)
    H = y1 - y0
    _lay(S, at, [(116, y1 - .74 * H), (108, y0 + 2), (60, y0 - 34), (-26, y0 - 48), (-112, y0 - 26), (-160, y1 - .72 * H), (-164, y1 - .62 * H), (-30, y1 - .68 * H)], col)
    _lay(S, at, [(166, y1 - .69 * H), (160, y1 - .735 * H), (100, y1 - .775 * H), (-40, y1 - .735 * H), (-170, y1 - .66 * H), (-172, y1 - .61 * H), (-40, y1 - .685 * H), (96, y1 - .715 * H)], col, .9)
    _ln(S, at, [(74, y0 - 26), (-30, y0 - 34), (-120, y0 - 8)], .7)


def _bike_helmet(S, G, col):
    at, y0, y1 = _at(G)
    H = y1 - y0
    P = [(92, y1 - .62 * H), (134, y1 - .70 * H), (128, y1 - .92 * H), (70, y0 - 26), (-28, y0 - 42), (-118, y0 - 18), (-170, y1 - .62 * H), (-166, y1 - .30 * H), (-124, y1 - .10 * H), (-52, y1 - .08 * H), (4, y1 - .12 * H), (34, y1 - .24 * H), (40, y1 - .46 * H)]
    _ln(S, at, [(-10, y1 - .12 * H), (46, y1 + 4)], 2., BLACK)
    _lay(S, at, P, col)
    _ln(S, at, [(-168, y1 - .48 * H), (-60, y1 - .58 * H), (40, y1 - .66 * H), (130, y1 - .74 * H)], .8)


def _beret(S, G):
    at, y0, y1 = _at(G)
    H = y1 - y0
    for y in (-.06, .02):                                                   # the two ends of its ribbon, at the back
        _ln(S, at, [(-160, y1 - .62 * H), (-188, y1 - (.60 + y) * H), (-206, y1 - (.52 + y) * H)], 2.2, GREEN)
    _lay(S, at, [(118, y1 - .76 * H), (126, y0 - 2), (96, y0 - 38), (20, y0 - 44), (-80, y0 - 30), (-162, y0 + 14), (-196, y1 - .76 * H), (-170, y1 - .62 * H), (-40, y1 - .68 * H)], GREEN)
    _lay(S, at, [(118, y1 - .80 * H), (116, y1 - .715 * H), (-30, y1 - .655 * H), (-166, y1 - .575 * H), (-170, y1 - .65 * H), (-30, y1 - .735 * H)], dk(GREEN, .72), .8)
    _lay(S, at, [(104, y0 - 12), (122, y0 + 8), (114, y0 + 34), (92, y0 + 30), (84, y0 + 4)], GOLD, .7)


# ------------------------------------------------------------------------------------------------ on the body
def _fold_lines(S, G, m, A, Bb):
    a, b = np.asarray(A), np.asarray(Bb)
    c = G['s']['skirt']['col']
    col = dk(c, .66) if sum(c) > 260 else (84, 82, 88)
    at = lambda P, u: np.array([np.interp(u, np.linspace(0, 1, len(P)), P[:, j]) for j in (0, 1)])      # noqa: E731
    for f, u0 in ((.28, .18), (.52, .34), (.76, .12)):
        S.line(np.array([at(a, u) + (at(b, u) - at(a, u)) * (.5 + (f - .5) * (.72 + .28 * u)) for u in np.linspace(u0, .95, 9)]), .55, col, clip=m)
    if G['s']['uni']['kind'] in ('kandura', 'abaya'):                       # one long garment: no seam at the waist
        y0, y1, e = .150, .050, .010
        f, b_ = (min(FL._w(G, y)[1] for y in (y0, .10, y1)), min(FL._w(G, y)[2] for y in (y0, .10, y1))) if G['side'] else (0, 0)
        if G['side']:
            S.fill(S.poly(FL.body(G, [(x * G['face'], y) for x, y in ((-b_ + e, y0), (f - e, y0), (f - e, y1), (-b_ + e, y1))])), c)


def _torso(S, G, m):
    o, s = On(S, G, m), G['s']
    u = s['uni']
    k = u['kind']
    if k == 'site':
        o.piece([(-.5, .55), (.5, .55), (.5, -.04), (-.5, -.04)], HIVIS, 0)
        for y in (.30, .10):
            o.piece([(-.5, y), (.5, y), (.5, y - .045), (-.5, y - .045)], SILVER, .7)
        o.strap([(-.03, .52), (-.02, .30)], .022, SILVER, .7)
    elif k == 'police':
        if o.side:
            x = o.f(.33) - .045
            o.piece([(x - .032, .352), (x + .040, .352), (x + .040, .250), (x - .032, .258)], dk(SAND, 1.06), .7)
            o.piece([(x - .034, .356), (x + .042, .356), (x + .042, .326), (x - .034, .326)], dk(SAND, 1.06), .7)
        else:
            o.line([(0, .44), (.002, .2), (0, 0)], .7)
        o.piece([(-.5, .030), (.5, .030), (.5, -.050), (-.5, -.050)], BELT, .8)
        if o.side:
            o.piece([(-.06, .042), (.02, .042), (.02, -.075), (-.06, -.075)], dk(BELT, .8), .8)       # a pouch on it
    elif k == 'rider':
        o.piece([(-.5, .30), (.5, .30), (.5, .245), (-.5, .245)], WHITE, .7)
    elif k == 'kandura' and o.side:
        o.line([(o.f(.3) - .03, .42), (o.f(.2) - .03, .22), (o.f(.1) - .03, .10)], .5, dk(WHITE, .66))


def _torso_side(S, G):
    """From the side every garment's marks are laid here; then what is on his back."""
    if not (G['side'] and G.get('torso') is not None):
        return
    _torso(S, G, G['torso'])
    for e in S.edge(G['torso']):
        S.stroke(e, 1, closed=True)
    u = G['s']['uni']
    if u['kind'] == 'rider':                                                # the big square box of a delivery rider
        q = lambda P: FL.body(G, [(x * G['face'], y) for x, y in P])           # noqa: E731
        b = FL._w(G, .25)[2]
        S.shape(S.poly(q([(-b - .40, .56), (-b + .012, .56), (-b + .012, .06), (-b - .40, .06)])), u['col'], 1)
        S.shape(S.poly(q([(-b - .40, .45), (-b + .012, .45), (-b + .012, .41), (-b - .40, .41)])), SILVER, .7)
        S.line(q([(-b + .01, .50), (.03, .47), (.05, .30), (-b + .01, .14)]), 2.4, BLACK)
    elif u['kind'] in ('police',):                                          # his shirt's collar
        q = lambda P: FL.body(G, [(x * G['face'], y) for x, y in P])           # noqa: E731
        S.shape(S.poly(q([(-.090, .480), (-.078, .524), (.020, .512), (.070, .478), (.084, .434), (.046, .428), (-.010, .468)])), dk(SAND, 1.04), .85)


def _arms(S, G, sd, path, rr, m):
    u = G['s']['uni']
    near = not G['side'] or sd == G['near']
    f = 1 if near else FL.FAR
    if u['kind'] == 'site':                                                 # the vest has no sleeve: a silver band on the overall's
        cuff(S, G, path, rr, m, .16, .20, tuple(int(c * f) for c in SILVER), .6)
    elif u['kind'] == 'police':
        cuff(S, G, path, rr, m, -.034, -.0005, dk(SAND, .92 * f), .7)
        if near:
            d = np.linalg.norm(np.diff(path, axis=0), axis=1)
            L = np.r_[0, np.cumsum(d)] / G['k']
            P = lambda a: np.array([np.interp(a, L, path[:, j]) for j in (0, 1)])                        # noqa: E731
            e = B.unit(P(.10) - P(.0))
            n = np.array([-e[1], e[0]])
            S.shape(S.poly(np.array([P(.0) + n * .050 * G['k'] - e * .05 * G['k'], P(.0) - n * .050 * G['k'] - e * .05 * G['k'], P(.035) - n * .050 * G['k'], P(.035) + n * .050 * G['k']])) & m, GREEN, .7)
            q = [P(.02) + n * .040 * G['k'], P(.09) + n * .055 * G['k'], P(.155) + n * .01 * G['k'], P(.14) - n * .04 * G['k'], P(.03) - n * .050 * G['k']]
            S.line(_curve(np.array(q), False), 2.6, CORD)
            S.shape(S.poly(np.array([P(.20) + n * .035 * G['k'], P(.20) - n * .03 * G['k'], P(.27) - n * .03 * G['k'], P(.27) + n * .035 * G['k']])) & m, GREEN, .6)     # a plain green patch: no real badge


def _top(S, G):
    """What is on his head: last of all, over the hair."""
    if not G['side']:
        if G['view'] == 'front' and G['s']['uni']['kind'] == 'police':       # one drawing as he turns round
            at, y0, y1 = _at(G)
            H = y1 - y0
            _lay(S, at, [(-130, y1 - .74 * H), (-142, y0 + 4), (-96, y0 - 34), (0, y0 - 44), (96, y0 - 36), (146, y0 + 2), (130, y1 - .74 * H), (0, y1 - .80 * H)], GREEN)
            _lay(S, at, [(-128, y1 - .70 * H), (-130, y1 - .775 * H), (0, y1 - .835 * H), (130, y1 - .775 * H), (128, y1 - .70 * H), (0, y1 - .755 * H)], dk(GREEN, .72), .8)
            _lay(S, at, [(40, y0 - 16), (58, y0 + 2), (52, y0 + 26), (34, y0 + 26), (26, y0 + 2)], GOLD, .7)
        return
    u = G['s']['uni']
    k = u['kind']
    if k == 'kandura':
        _ghutra(S, G)
    elif k == 'abaya':
        _sheila(S, G, u['col'])
    elif k == 'site':
        _hard_hat(S, G, u['col'])
    elif k == 'rider':
        _bike_helmet(S, G, u['col'])
    elif k == 'police':
        _beret(S, G)


FL.KIT['dubai'] = dict(paint=_torso, collar=_torso_side, arm=_arms, over=_top)


# ------------------------------------------------------------------------------------------------ shorts over bare legs; flip-flops
_LEGS = SK.legs


def _with_shorts(S, G, sides):
    c = G['s'].get('shorts')
    if not c:
        return _LEGS(S, G, sides)
    for sd in sides:
        _LEGS(S, G, [sd])
        p, r, u = SK._path(G, sd)
        n = max(3, int((u <= .46).sum()))
        k = G['k']
        rr = np.asarray(r[:n]) + np.linspace(.004, .020, n) * k
        col = c if not G['side'] or sd == G['near'] else dk(c, .86)
        ring = None
        if G['side'] and B.unit(G['kn' + sd] - G['hip' + sd])[0] * G['face'] > .6:          # a thigh well forward: the seat of the shorts goes round behind it, as the kit's own leg does
            H, g, un = G['hip' + sd], G['face'], FL._under(G['s']) * k + .006 * k
            v = np.linspace(0, 2 * np.pi, 40)
            o = lambda z, w: np.asarray(z) + w * np.stack([np.cos(v), np.sin(v)], 1)          # noqa: E731
            import cv2
            ring = S.poly(cv2.convexHull(np.vstack([o(H + [-.05 * k * g, -.03 * un], un * .99), o(H, un * .99)]).astype(np.float32))[:, 0])
        t = B.unit(p[n - 1] - p[n - 2])
        m = S.tube(p[:n], rr)
        if ring is not None:
            m = m | ring
        e = np.array([-t[1], t[0]])
        cut = S.poly(np.array([p[n - 1] + e * .3 * k, p[n - 1] - e * .3 * k, p[n - 1] - e * .3 * k - t * .9 * k, p[n - 1] + e * .3 * k - t * .9 * k]))
        S.shape(m & cut, col, 1)
        S.line(np.array([p[n - 1] - t * .022 * k + e * rr[-1], p[n - 1] - t * .022 * k - e * rr[-1]]), .6, dk(c, .6), clip=m)


SK.legs = _with_shorts
_FOOT = SK.foot


def _flipflop(S, G, sd, leg, skin):
    """A bare foot on a flat rubber sole with one strap over the toes."""
    if G['s'].get('shoes') != 'flipflop':
        return _FOOT(S, G, sd, leg, skin)
    k, col = G['k'], G['s']['shoe']
    H, Bl = G['heel' + sd], G['ball' + sd]
    if not G['side']:
        return _FOOT(S, dict(G, s=dict(G['s'], shoes='sandal')), sd, leg, skin)
    fw = B.unit(Bl - H)
    up = np.array([-fw[1], fw[0]]) * G['face']
    q = lambda x, y: Bl + (fw * (x - .115) + up * y) * k                      # noqa: E731
    S.shape(S.poly(np.array([q(-.080, .014), q(.190, .014), q(.194, -.004), q(-.082, -.004)])), col, .9)
    f = S.poly(FL._curve([q(*p) for p in [(-.070, .034), (-.064, .014), (.030, .014), (.115, .014), (.166, .014), (.182, .026), (.170, .044), (.130, .054), (.084, .072), (.056, .094), (.036, .116), (-.034, .116), (-.056, .084)]]))
    S.shape(FL._close(f | leg, .045 * k * S.px), skin)
    S.line(np.array([q(.150, .050), q(.110, .060), q(.060, .020)]), 2.4, col)


SK.foot = _flipflop


# ------------------------------------------------------------------------------------------------ who they are
def wear(s, words):
    kind, *nums = words.split()
    c = tuple(int(v) for v in nums) or None
    s = dict(s)
    s.pop('short', None), s.pop('seam', None)
    if kind in ('kandura', 'abaya'):
        col = WHITE if kind == 'kandura' else (48, 46, 54)
        s.update(wear='robe_top', top=col, bare=True, shoes='sandal' if kind == 'kandura' else 'pump', shoe=(104, 74, 52) if kind == 'kandura' else (44, 40, 44),
                 skirt=dict(long=.90, flare=.055, col=col, kind='plain', belt=None, tuck=True, print=_fold_lines))
    elif kind == 'site':
        s.update(wear='tucked_jumper', top=(62, 88, 128), legs=(62, 88, 128), shoe=(74, 58, 46))
    elif kind == 'rider':
        s.update(wear='plain_jumper', top=c, legs=(56, 58, 66), shoe=(60, 56, 58))
    elif kind == 'police':
        s.update(wear='tucked_jumper', top=SAND, legs=dk(SAND, .97), shoe=WINE)
    elif kind == 'expat':
        s = UN.dress_as(s, f'polo {c[0]} {c[1]} {c[2]}, badge 238 234 224, plain')
        s.update(bare=True, shorts=(74, 92, 84), shoes='flipflop', shoe=(52, 64, 96))
        return s
    else:
        raise ValueError(words)
    s['kit'], s['uni'] = 'dubai', dict(kind=kind, col=c)
    return s


def _man(n, build, hair, shape, nose, beard, skin, col='black', old=0, **k):
    s = FO.someone(n, 'm', build=build, **k)
    s['face'] = FO.head('man', hair, shape, nose, None, beard, skin, col, n % 4, old)
    return s


def _woman(n, build, hair, shape, nose, skin, col='black', old=0, **k):
    s = FO.someone(n, 'w', build=build, **k)
    s['face'] = FO.head('woman', hair, shape, nose, None, None, skin, col, n % 4, old)
    return s


def people():
    C = {}
    C['du_kandura'] = wear(_man(1, 'average', 'crop', 'long', 'big', 'full', 3), 'kandura')
    C['du_kandura2'] = wear(_man(2, 'stocky', 'crop', 'round', 'broad', 'tache', 2, old=1), 'kandura')
    C['du_abaya'] = wear(_woman(3, 'hourglass', 'bob', 'plain', 'plain', 3), 'abaya 52 50 58')
    C['du_abaya2'] = wear(_woman(4, 'slim', 'bob', 'narrow', 'small', 2), 'abaya 120 92 104')
    C['du_rider'] = wear(_man(5, 'slim', 'crop', 'narrow', 'plain', None, 4), 'rider 66 148 140')
    C['du_site1'] = wear(_man(6, 'athletic', 'crop', 'square', 'broad', 'tache', 4), 'site 232 190 70')
    C['du_site2'] = wear(_man(7, 'average', 'crop', 'plain', 'big', None, 5), 'site 238 236 228')
    C['du_suit'] = _man(8, 'average', 'parted', 'square', 'plain', None, 2, wear='suit')
    C['du_suit'].update(top=(60, 66, 86), legs=(60, 66, 86), tie=(150, 66, 60))
    C['du_blouse'] = dict(_woman(9, 'straight', 'tied', 'pointed', 'plain', 4, wear='jumper'), top=(226, 222, 212), legs=(66, 70, 88), shoe=(52, 46, 48))
    C['du_dress'] = _woman(10, 'pear', 'long', 'round', 'small', 1, 'brown', wear='dress')
    C['du_shirt'] = dict(_man(11, 'slim', 'quiff', 'long', 'plain', None, 3, wear='jumper'), top=(206, 146, 62), legs=(66, 70, 88), shoe=(60, 46, 40))           # the man the debris falls on
    C['du_dad'] = dict(_man(12, 'stocky', 'crop', 'round', 'broad', 'full', 3, wear='tee'), top=(150, 86, 70), legs=(72, 76, 92))
    C['du_mum'] = dict(_woman(13, 'full', 'bun', 'round', 'plain', 3, wear='jumper'), top=(176, 112, 128), legs=(84, 78, 92))
    C['du_girl'] = FO.someone(14, 'w', age=8)
    C['du_boy'] = FO.someone(17, 'm', age=11)
    for k, t in (('du_girl', (222, 176, 84)), ('du_boy', (88, 138, 160))):
        C[k] = dict(C[k], top=t)
        C[k]['face'] = FO.head('girl-8' if k == 'du_girl' else 'boy-11', 'tied' if k == 'du_girl' else 'quiff', 'plain', 'plain', None, None, 3, 'black')      # by age: the face must belong to the age of the body (blocks_young)
    C['du_old'] = dict(_man(15, 'older', 'parted', 'long', 'big', 'tache', 3, 'grey', 2, wear='jumper'), top=(128, 144, 120), legs=(104, 94, 80))
    C['du_nurse'] = dict(_woman(16, 'slim', 'bun', 'plain', 'small', 2, wear='tee'), top=(104, 158, 168), legs=(104, 158, 168), shoe=(232, 230, 224))
    C['du_x1'] = dict(_man(41, 'average', 'curls', 'plain', 'broad', None, 5, wear='tee'), top=(196, 152, 78), legs=(84, 88, 100))
    C['du_x2'] = dict(_woman(42, 'athletic', 'bob', 'plain', 'small', 0, 'blond', wear='jumper'), top=(150, 74, 78), legs=(70, 74, 92))
    C['du_x3'] = dict(_man(43, 'heavy', 'bald', 'round', 'broad', 'full', 1, 'brown', wear='jumper'), top=(226, 220, 206), legs=(74, 84, 104))
    C['du_x4'] = dict(_woman(44, 'hourglass', 'long', 'narrow', 'plain', 3, wear='tee'), top=(122, 104, 152), legs=(52, 56, 74))
    C['du_x5'] = dict(_man(45, 'slim', 'crop', 'pointed', 'big', 'tache', 4, wear='jumper'), top=(98, 130, 92), legs=(80, 72, 62))
    C['du_expat'] = wear(_man(21, 'stocky', 'crop', 'round', 'small', None, 6, 'copper', 1), 'expat 106 172 182')
    C['du_cop1'] = wear(_man(31, 'athletic', 'crop', 'square', 'big', 'full', 3), 'police')
    C['du_cop2'] = wear(_man(32, 'average', 'crop', 'long', 'plain', 'tache', 4), 'police')
    B.CAST.update(C)
    return C


CAST_ = people()
BLACK_EYE = CAST_['du_expat']['face'] + '-hit'


def _bruise():
    """His own head with a flat purple-blue patch round the eye that was hit: laid on the skin under the eye's own lines, so it goes wherever the head goes."""
    import blocks_face as FB
    P = copy.deepcopy(FB.load(CAST_['du_expat']['face']))
    r = np.random.default_rng(4)
    th = np.linspace(0, 2 * np.pi, 15)[:-1]
    w = r.uniform(.9, 1.12, 14)
    P['shades'] = list(P.get('shades') or []) + [dict(p=[(-52 + 41 * w[i] * math.cos(a), 10 + 35 * w[i] * math.sin(a)) for i, a in enumerate(th)], c=(124, 88, 132), over=1)]
    B._FACES[BLACK_EYE, False, ()] = FB.Face(P)


_bruise()
SCARED = [dict(open=1.15, brow=.8, brow_in=.7, mo=.35, mw=.16), dict(open=1.1, brow=.6, brow_in=.8, mo=.12, mw=.14), dict(open=1.25, brow=1., brow_in=.6, mo=.6, mw=.16, teeth=.4), dict(open=1., brow=.3, brow_in=.7, mc=-.3)]


def phone(S, p, ang=0., face=1, scale=1.):
    """A phone in a dark case at p, its back a little towards us: three lenses. ang: degrees its top leans away from him."""
    a = math.radians(ang) * face
    c, s = math.cos(a), math.sin(a)
    q = lambda P: np.array([np.asarray(p) + [(x * face * c + y * s) * scale, (-x * face * s + y * c) * scale] for x, y in P])       # noqa: E731
    S.shape(S.poly(q([(-.030, -.090), (-.036, -.084), (-.036, .084), (-.030, .090), (.030, .084), (.036, .078), (.036, -.078), (.030, -.084)])), (46, 48, 58), 1)
    S.shape(S.poly(q([(-.006, .076), (.028, .072), (.028, .020), (-.006, .022)])), (92, 96, 108), .6)
    for y in (.061, .036):
        S.shape(S.disc(q([(.011, y)])[0], .0085 * scale), (28, 28, 34), .5)


# ------------------------------------------------------------------------------------------------ the run for the shelter
import blocks_acts as AC                # noqa: E402
import blocks_bouts as BO               # noqa: E402
import blocks_falls as BF               # noqa: E402
import places_dubai as PD               # noqa: E402

FPS = 24
FAR_X = -540 / 1300.                    # the left edge of the picture, metres across for each metre away
# who, when at the ramp's mouth, how far away coming in, how far away at the mouth, how much faster than the kit's own run
RUN = [('du_site1', -.55, 8.2, 8.0, 1.1), ('du_blouse', -.38, 9.1, 8.6, 1.15), ('du_kandura', -.2, 7.3, 7.3, 1.1), ('du_x1', -.05, 8.8, 8.5, 1.1), ('du_dress', .12, 8.5, 8.2, 1.2), ('du_suit', .28, 7.8, 7.7, 1.15),
       ('du_boy', .42, 7.0, 7.1, 1.3), ('du_x2', .55, 9.1, 8.7, 1.15), ('du_mum', .74, 7.6, 7.6, 1.2), ('du_girl', .80, 7.1, 7.2, 1.42), ('du_dad', .98, 8.1, 7.9, 1.15),
       ('du_rider', 1.12, 9.0, 8.7, 1.15), ('du_abaya', 1.3, 7.5, 7.5, 1.2), ('du_x3', 1.45, 8.5, 8.3, 1.1), ('du_old', 1.72, 7.9, 7.8, 1.2), ('du_site2', 1.9, 9.1, 8.7, 1.15), ('du_nurse', 2.1, 7.6, 7.6, 1.2),
       ('du_x4', 2.35, 8.6, 8.3, 1.2), ('du_x5', 2.6, 8.0, 7.9, 1.2), ('du_abaya2', 2.95, 8.1, 8.0, 1.25), ('du_kandura2', 3.3, 8.8, 8.5, 1.2)]
_R, _F = {}, {}


def _run(who, v, fast=1.):
    """A long run, `fast` times the kit's: every drawing of it, and where its hips are. The recording itself is paced (Move.slower): picking its drawings out at a faster step gave long and short strides by turns."""
    if (who, v, fast) not in _R:
        q = AC.Q(who)
        k = (1 + .5 * (AC._slow(q) - 1)) / fast
        F = AC.face(AC.M.fit(who, AC.looped(AC._recorded(who, 'run'), 3.4 / k).slower(k)), v)
        _R[who, v, fast] = (F, np.array([f['root'][0] for f in F]))
    return _R[who, v, fast]


def _runner(i, t):
    """(frame, metres across, metres away) of runner i at t, or None when not in the picture."""
    who, tm, d0, d1, fast = RUN[i]
    F, X = _run(who, 'right', fast)
    n = len(F)
    mid = int(n * .62)
    k = mid + int(round((t - tm) * FPS))
    if not 0 <= k < n - 1:
        return None
    x = PD.RAMP_X + (X[k] - X[mid])
    u = float(np.clip((PD.RAMP_X - x) / 4.2, 0, 1))
    d = d1 + (d0 - d1) * u
    if x < FAR_X * d - .8 or x > PD.RAMP_X + 2.3:
        return None
    return dict(F[k], face=dict(B.FACE, **SCARED[i % 4])), x, d


def _victim(t):
    """The running man the heavy piece comes down on: he is under it, and out of sight, from the drawing it lands."""
    x1, d1 = PD.CRUSH_AT                                                     # he comes the other way, round the front of the ramp, nobody near him: seen whole all the way
    if t >= PD.T['crush'] - 1e-6:
        return None
    F, X = _run('du_shirt', 'left', 1.)
    mid = int(len(F) * .70)
    k = mid + int(round((t - PD.T['crush']) * FPS))
    if k < 0:
        return None
    x = x1 + X[k] - X[mid]
    if x > -FAR_X * 6 + .8:
        return None
    return dict(F[k], face=dict(B.FACE, **SCARED[2])), x, d1 + .05


# ------------------------------------------------------------------------------------------------ the man with the phone, and the two who come for it
AWAY, NEAR = 4.7, 4.55                  # how far off all three of them are; and the two policemen once he is down: on our side of him, so a boot and its leg lie over him, never behind
HIM = -.46                              # where he is hit
START = .40                             # how much nearer the landing place he stands at first
LEANS = [(0, 24), (.5, 32), (.8, 36), (1.5, 10), (2.1, 2), (4.2, 0), (4.7, -24), (5.25, -24)]      # the phone: when, leaning back how far
UPSET = dict(open=1.15, brow=.7, brow_in=.7, mo=.35, mw=.15)
SHOCK = dict(open=1.9, brow=1.8, brow_in=.4, mo=1.8, mw=.14)                                      # eyes wide, brows up, mouth fallen open
STUNNED = dict(open=1.65, brow=1.5, brow_in=.7, mo=1.1, mw=.14)
GRIM = dict(open=.8, brow=-.8, brow_in=-.9, brow_out=.3, mc=-.25, mw=.2)


def _shift(d, z):
    for n in ('hip', 'L', 'R', 'hL', 'hR'):
        d[n] = np.array(d[n], float)
        d[n][0] += z
    return d


def _hold(E, z, feet, h, ahead=.42, lean=0., low=0., head=-6., near=None, pitch=(0, 0)):
    """Him with the phone, `h` metres up and `ahead` of him, in both hands; near: the far hand somewhere else (thrown up: on the far side, so it never covers his face). z: where his hips are; feet: the front one, the back one."""
    q, k = E.q, E.q.k
    at = ('at', z + ahead * k, h * .955 - .05, -.2, -1)
    return q.key((z, q.up * (.955 - low)), (2 + lean, 3 + lean, 4 + lean), head, q.foot(feet[0], pitch[0]), q.foot(feet[1], pitch[1]), hL=near or ('at', at[1] - .015, at[2] + .03, -.2, -1), hR=at)


def _slower(Z, t, *new):
    """The keys a blow of the kit laid from t on, at their new seconds after it: a blow arrives over three drawings, never in one."""
    i = [j for j, q in enumerate(Z.keys) if q[0] > t + .01]
    for j, (dt, e) in zip(i, new):
        Z.keys[j] = (t + dt, Z.keys[j][1], e)
    del Z.keys[i[0] + len(new):]


def _drawn_back(Z, t, wind, lead):
    """A punch's wind-up, earlier and seen: back by t - lead, from t - wind."""
    j = next(i for i, q in enumerate(Z.keys) if abs(q[0] - (t - .085)) < .02)
    Z.keys[j] = (t - lead, Z.keys[j][1], None)
    while Z.keys[j - 1][0] > t - wind:
        del Z.keys[j - 1]
        j -= 1
    if Z.keys[j - 1][0] < t - wind - .05:
        Z.keys.insert(j, (t - wind, Z.keys[j - 1][1]))
        j += 1
    hit = Z.keys[j + 1]
    Z.keys[j + 1] = (hit[0], hit[1], 'line')


def _boot(Z, t, p, stand, back, kicks):
    """A kick at somebody on the ground: the leg `kicks` ('L' or 'R', the one on our side) goes back bent, swings through low and stops ON him at p; he stands on the other, at `stand`. back: where the foot comes from and goes back to."""
    q, k = Z.q, Z.q.k
    o = 'R' if kicks == 'L' else 'L'
    f = lambda foot: {kicks: foot, o: q.foot(stand)}                            # noqa: E731
    arms = lambda a, b: {'h' + kicks: a, 'h' + o: b}                            # noqa: E731
    K = lambda hip, sp, hd, foot, ar: q.key(hip, sp, hd, f(foot)['L'], f(foot)['R'], **ar)            # noqa: E731
    Z.add(t - .23, K((stand - .03 * k, q.up * .945), (10, 15, 18), 12, (stand - .40 * k, q.an + .26 * k, 62.), arms((34, 78), (-30, 20))), None)
    Z.add(t - .08, K((stand + .01 * k, q.up * .945), (8, 12, 15), 16, ((stand + p[0]) / 2 - .10 * k, q.an + .33 * k, 20.), arms((6, 50), (4, 60))), 'line')        # over whatever of him lies in between
    hit = K((stand + .04 * k, q.up * .94), (2, 8, 14), 18, (p[0], p[1], -14.), arms((-26, 16), (34, 84)))
    Z.add(t, hit, 'line')
    Z.add(t + .10, hit)
    Z.add(t + .36, K((stand - .10 * k, q.up * .945), (8, 12, 14), 12, q.foot(back, 10), arms((24, 70), (16, 66))))
    return Z


def fight():
    if _F:
        return _F
    T = PD.T
    n = int(9.4 * FPS)
    c, hit, blow, kick = T['crush'], T['punch'], T['body'], T['kick']
    E = BO.Fighter('du_expat', HIM, 'right', gap=.15)
    E.bounce = .004
    s, g = START, .15
    k = E.q.k
    f0, f1 = (s + g, s - g), (g, -g)
    E.add(0, _hold(E, s, f0, 1.60, lean=-2, head=-18))
    E.add(.45, _hold(E, s, f0, 1.62, lean=-3, head=-21))
    E.add(c - .68, _hold(E, s, f0, 1.63, lean=-4, head=-24))                                # he sees it coming
    up = lambda z, a, h: ('at', z + a * k, h, .2, -1)                                         # noqa: E731
    E.add(c - .50, _hold(E, s - .07, f0, 1.42, .36, lean=-7, low=.02, head=-16, near=up(s, .30, 1.50), pitch=(0, 14)), 'line')
    E.add(c - .33, _hold(E, s - .22, (s + g, s - g - .34), 1.30, .36, lean=-9, low=.035, head=-8, near=up(s - .22, .26, 1.72), pitch=(10, 0)), 'line')
    E.add(c - .14, _hold(E, s - .40, (g + .02, s - g - .34), 1.24, .38, lean=-8, low=.05, head=2, near=up(s - .40, .24, 1.76), pitch=(0, 8)), 'line')
    E.add(c + .02, _hold(E, -.05, (g, -g - .16), 1.20, .38, lean=-4, low=.07, head=8, near=up(-.05, .25, 1.74)), 'line')
    E.add(c + .18, _hold(E, -.10, (g, -g - .16), 1.16, .40, lean=8, low=.11, head=14, near=up(-.10, .27, 1.66)), 'out')       # it lands: he ducks behind his arm
    E.add(c + .42, _hold(E, -.10, (g, -g - .16), 1.18, .40, lean=6, low=.10, head=10, near=up(-.10, .28, 1.64)))
    E.add(c + .95, _hold(E, -.05, (g, -g - .16), 1.46, .40, lean=-3, low=.01, head=-2, near=up(-.05, .28, 1.40)))
    E.add(c + 1.35, _hold(E, -.03, (g, -g - .16), 1.50, .42, lean=-2, head=-4))                # and films it
    E.add(c + 2.2, _hold(E, .0, (g, -g - .16), 1.49, .42, lean=2, head=-3))
    E.add(hit - 1.10, _hold(E, .0, (g, -g - .16), 1.50, .42, lean=2, head=-3))
    E.add(hit - .62, _hold(E, -.03, (g, -g - .16), 1.27, .37, lean=-1, head=2))                # he has noticed them: the phone comes down a little
    E.add(hit - .10, _hold(E, -.05, (g, -g - .16), 1.25, .36, lean=-4, head=0))
    E.f = [g, -g - .16]
    # the first policeman: straight in, past the fallen piece, and hits him in the face, then in the belly
    A = BO.Fighter('du_cop1', .6, 'left')
    A.add(0, A.ready())
    A.X = HIM + 1.2
    p = E.spot('face')
    d = A.ready()
    sh = d['hL'] - d['oL']
    A.X += p[0] - (A.X - (sh[0] + A.q.arm * .95 + A.q.r * 1.6 + .30 * A.q.k))
    stop1 = hit - .42
    run1 = _arrive('du_cop1', A, stop1, 1.1)
    A.keys = []
    A.add(0, run1['key'])
    A.add(stop1, run1['key'])
    A.strike(hit, E, 'cross', 'face', wind=.20, hold=.10, back=.34)
    _drawn_back(A, hit, .40, .25)
    E.rest(hit)
    E.hurt(hit, 'head', 1., then=False)
    _slower(E, hit, (.17, 'out'), (.33, None))
    E.add(hit + .56, E.ready(hL=(60, 138), hR=(44, 132)))                                   # his hands go to his face
    A.strike(blow, E, 'body', 'belly', wind=.24, hold=.14, back=.34)
    _drawn_back(A, blow, .36, .24)
    A.keys = [q for q in A.keys if not hit + .12 < q[0] < blow - .25]                          # from the one blow straight into the next wind-up
    E.hurt(blow, 'belly', .9, then=False)
    _slower(E, blow, (.25, 'out'), (.42, None))
    # the second runs on round behind him, turns through the front, and kicks him in the back: down he goes on his face
    fl = _fallen()
    z0 = float(fl[0]['root'][2])
    for g_ in fl:                                                                            # a kick, not a shove off a cliff: he goes down nearer where he stood, and stays in the picture
        g_['root'] = np.array([g_['root'][0], g_['root'][1], z0 + .74 * (g_['root'][2] - z0)], float)
    k0 = AC.read(E.q, fl[0])
    sz = E.mid() - k0['hip'][0]
    E.rest(kick)
    hunch = E.keys[-1][1]
    C = BO.Fighter('du_cop2', HIM - 1.0, 'right')
    G = E.drawing()
    w = FL.body(G, [(-(FL._w(G, .06)[2] - .012), .06)])[0]
    C.add(0, C.ready())
    C.X = float(w[0]) - .80 * C.q.k
    stop2 = kick - .70
    CL = BO.Fighter('du_cop2', C.X, 'left')
    CL.add(0, CL.ready())
    run2 = _arrive('du_cop2', CL, stop2, 1.25)
    CL.keys = []
    CL.add(0, run2['key'])
    CL.add(stop2, run2['key'])
    CL.add(stop2 + .20, CL.easy(hL=(24, 70), hR=(20, 60)), 'out')
    C.keys = []
    C.add(0, C.easy(hL=(24, 70), hR=(20, 60)))
    C.rest(kick - .42)
    C._kick(kick, (np.asarray(w) - [C.X, 0]), .26, .12, .5)
    hang = next(i for i, q in enumerate(C.keys) if q[0] > kick + .13)
    del C.keys[hang:]                                                                         # no hop back to his guard: the leg comes down in front and he walks on to him
    for i, q in enumerate(C.keys):
        if abs(q[0] - kick) < .01:
            C.keys[i] = (q[0], q[1], 'line')
        elif abs(q[0] - kick + .10) < .01:
            C.keys[i] = (kick - .17, q[1], None)
    # he lies where he fell: what the boots are aimed at, read off his own drawing
    rest = dict(fl[-1], root=np.asarray(fl[-1]['root'], float) + [0, 0, sz])
    Gl = FL.track('du_expat', E.place([rest]), view='right')[0]
    hipx, neckx = float(np.asarray(Gl['J']['P'])[0]), float(np.asarray(Gl['sp'][-1])[0])
    at = lambda x, y: np.array([x * NEAR / AWAY, 2. - (2. - y) * NEAR / AWAY])                 # noqa: E731  a place on him, in the nearer plane the two of them stand in
    belly, ribs = at(hipx + .30 * (neckx - hipx), .15), at(hipx + .55 * (neckx - hipx), .18)
    reach = lambda z: (z.q.T + z.q.S) * .97                                                    # noqa: E731
    span = lambda z, y: math.sqrt(reach(z) ** 2 - (z.q.up * .94 - y) ** 2)                     # noqa: E731
    toe = .17                                                                                  # an ankle stops this far short, so that the toe of the boot is what meets him
    # the second: down with the foot, one long step, and the first boot is on its way as he lands
    pc = (belly - [C.X, 0]) - [toe * C.q.k, 0]
    st = pc[0] - span(C, pc[1]) - .04 * C.q.k
    zf = C.f[0]
    land = min(zf + .48 * C.q.k, st - .24 * C.q.k)
    C.add(kick + .30, C.q.key((zf + .20 * C.q.k, C.q.up * .93), (8, 12, 14), 6, C.q.foot(zf, 24), C.q.foot(land, -6), hL=(20, 70), hR=(30, 84)), 'line')
    C.add(kick + .54, C.q.key(((land + st) / 2 + .02, C.q.up * .945), (8, 12, 14), 8, ((land + st) / 2, C.q.an + .12 * C.q.k, 16.), C.q.foot(land, 10), hL=(34, 84), hR=(8, 50)), 'line')
    C.add(kick + .80, C.q.key((st - .10 * C.q.k, C.q.up * .945), (8, 12, 14), 12, C.q.foot(st), C.q.foot(land, 26), hL=(10, 56), hR=(30, 76)), 'line')
    # the first: while the other kicks, one step back with the leg on our side, before he has gone down; then he stands, and it is that leg he kicks with
    pa = (ribs - [A.X, 0]) * [-1, 1] - [toe * A.q.k, 0]
    sa = pa[0] - span(A, pa[1]) - .04 * A.q.k
    ba = sa - .36 * A.q.k
    a0 = list(A.f)
    A.keys = [q for q in A.keys if q[0] < blow + .2]
    way = sa - a0[1]
    r1 = a0[1] + .55 * way
    St = lambda z, L, R, pl, pr, lift, hl, hr: A.q.key((z, A.q.up * lift), (5, 9, 12), 8, A.q.foot(L, pl), A.q.foot(R, pr), hL=hl, hR=hr)      # noqa: E731
    A.add(blow + .36, St((a0[0] + a0[1]) / 2 - .05, a0[0], a0[1], 0, 20, .93, (40, 120), (10, 100)))
    A.add(blow + .55, St((a0[0] + r1) / 2, a0[0], r1, 16, 0, .945, (34, 108), (18, 100)), 'line')
    A.add(blow + .75, St((r1 + ba) / 2 + .06, ba, r1, 8, 0, .945, (26, 96), (22, 96)), 'line')
    A.add(blow + .96, St(sa - .10 * A.q.k, ba, sa, 10, 0, .95, (24, 84), (20, 90)))
    hits = []
    for t, who in T['boots']:
        z, pz, sz_, bk, leg = (C, pc, st, land, 'R') if who == 'du_cop2' else (A, pa, sa, ba, 'L')
        z.rest(t - .46)
        _boot(z, t, pz, sz_, max(bk, sz_ - .42 * z.q.k), leg)
        hits.append((t, 1 if who == 'du_cop2' else -1))
    for z, H in ((A, [hit, blow] + [t for t, w_ in T['boots'] if w_ == 'du_cop1']), (C, [kick] + [t for t, w_ in T['boots'] if w_ == 'du_cop2'])):
        z.mood(0, GRIM)
        for t in sorted(H):
            z.mood(t - .2, GRIM).mood(t - .05, BO.EFFORT).mood(t + .12, BO.EFFORT).mood(t + .25, GRIM)
    E.mood(0, UPSET).mood(c - .70, UPSET).mood(c - .55, SHOCK).mood(c + .9, SHOCK).mood(c + 1.5, STUNNED).mood(hit - .9, STUNNED).mood(hit - .6, UPSET).mood(hit, UPSET)
    E.mood(hit + .08, BO.PAIN).mood(blow - .1, BO.DAZED).mood(blow, BO.DAZED).mood(blow + .08, dict(BO.FRIGHT, mo=1.)).mood(kick - .1, BO.PAIN).mood(kick, BO.PAIN)
    # ------------------------------------------------------------ the drawings
    nk = int(round(kick * FPS))
    FE = E.frames(n)[:nk]
    lie, go = [], []                                                                         # from bent over his belly into the fall, over the first few pictures of it
    for j in range(8):
        d, u = _shift(AC.read(E.q, fl[j]), sz), min(1., j / 6.)
        go.append((j / FPS, {m: np.asarray(hunch[m], float) * (1 - u) + np.asarray(d[m], float) * u for m in d}, 'line'))
    go = AC.play(E.q, go)
    fl = [dict(g_, root=np.asarray(g_['root'], float) - [0, 0, sz]) for g_ in go[:7]] + list(fl[7:])
    down = int(.55 * FPS)
    for j in range(n - nk):
        q = dict(fl[min(j, len(fl) - 1)])
        q['root'], q['R'] = np.asarray(q['root'], float) + [0, 0, sz], np.array(q['R'])
        now = kick + j / FPS
        q['face'] = dict(B.FACE, **(dict(BO.FRIGHT, mo=.9) if j < down else BO.PAIN))
        for t, way in hits:                                                                    # each boot jolts him along the ground; his legs jerk up from the knee and drop
            a = now - t
            if a >= 0:
                q['root'] = q['root'] + [0, 0, way * .055 * (1 - math.exp(-a / .05))]
                u = math.sin(math.pi * min(1., a / .34)) ** .8 if a < .34 else 0.
                for sd, much in (('L', 26.), ('R', 15.)):
                    for bone in ('shin' + sd, 'foot' + sd):
                        q['R'][B.B[bone]] = B.Rx(much * u) @ q['R'][B.B[bone]]
                q['tilt'] = float(q.get('tilt', 0.)) - 7. * u
                q['face'] = dict(B.FACE, **(dict(BO.PAIN, mo=.9) if a < .25 else BO.PAIN))
        lie.append(q)
    lie = E.place(lie)
    for f in FE + lie:                                                                        # his face turned in towards us all the way through: it is what the shot is about
        f['loll'] = True
        if not f.get('limp'):
            f['ex'] = dict(f.get('ex', {}), look=(.45, 0.))
    GE = FL.track('du_expat', FE, view='right') + FL.track('du_expat', lie, view='right')
    flat_ = False
    for G in GE:                                                                              # turned in (three-quarter) while he is up; once his head is on its side, the straight drawing: the other is cut square when it lies
        flat_ = flat_ or abs(FL.head_roll(G)) > 42
        G['J']['F']['head_in'] = not flat_
    for i in range(nk + int(.50 * FPS), len(GE)):                                             # down: his lowest edge is ON the paving, in every drawing
        GE[i]['low'] = -.01                                                                   # (BF.lowest: a centimetre into it in every one of them: measured)
    for i, G in enumerate(GE):                                                                # the black eye, from the drawing after the first punch
        if i > hit * FPS + 1:
            G['s'] = dict(G['s'], face=BLACK_EYE)
    FA = A.frames(n)[run1['n']:]
    a1, b1 = run2['n'], int(round((stop2 + .20) * FPS))
    turn = b1 + 2                                                                              # one drawing of him from the front, between the one way and the other
    FF = [dict(q, root=np.array([CL.X, q['root'][1], 0.])) for q in AC.face([C.q.frame(C.easy(hL=(24, 70), hR=(20, 60)))] * 2, 'front')]
    for q in FF:
        q['face'] = dict(B.FACE, **GRIM)
    out = {'du_expat': GE,
           'du_cop1': [None] * run1['skip'] + FL.track('du_cop1', run1['F'], view='left') + FL.track('du_cop1', FA, view='left'),
           'du_cop2': [None] * run2['skip'] + FL.track('du_cop2', run2['F'], view='left') + FL.track('du_cop2', CL.frames(n)[a1:b1], view='left') + FL.track('du_cop2', FF, view='front') + FL.track('du_cop2', C.frames(n)[turn:], view='right')}
    _F.update(out)
    return _F


KEPT = os.path.join(HERE, 'blocks_dubai_fall.json')


def _fallen():
    """His fall on to his face, from the push on. Kept in a file of its own: working it out takes 15 seconds, and a render's four helpers would each do it. Delete the file to work it out again."""
    import json
    new = lambda o: o.tolist() if hasattr(o, 'tolist') else float(o)                          # noqa: E731
    if not os.path.exists(KEPT):
        F = BF.fall('shoved_on', 'du_expat')['F'][BF.FALLS['shoved_on']('du_expat', 1.)['i']:]
        json.dump(F, open(KEPT, 'w'), default=new)
        return [dict(g) for g in F]
    F = json.load(open(KEPT))
    for g in F:
        g['root'], g['R'] = np.array(g['root']), np.array(g['R'])
    return F


def _arrive(who, z, t, fast):
    """A run from off the right of the picture that ends where the fighter z stands, at t; and that last stride as the fight's first key. Nothing of it is jumped or stretched: the last drawing of the run IS the first key."""
    F, R = _run(who, 'left', fast)
    last, n, G, skip = len(F) - 4, int(round(t * FPS)), [], 0
    for i in range(n):
        j = last - (n - i)
        x = z.X + .12 + (R[j] - R[last]) if j >= 0 else 99.
        if x > 3.6:
            skip = i + 1
            continue
        f = dict(F[j], face=dict(B.FACE, **GRIM))
        f['root'] = np.array([x, f['root'][1], f['root'][2]], float)
        G.append(f)
    key = AC.read(z.q, _ahead(who, fast, last))
    _shift(key, -key['hip'][0] - .12)
    return dict(F=G, skip=skip, n=n, key=key)


def _ahead(who, fast, i):
    """Drawing i of the same run, facing +z as the fight's keys do."""
    q = AC.Q(who)
    k = (1 + .5 * (AC._slow(q) - 1)) / fast
    return AC.M.fit(who, AC.looped(AC._recorded(who, 'run'), 3.4 / k).slower(k))[i]


# ------------------------------------------------------------------------------------------------ on the page
def _under(S, G):
    xs = [float(np.asarray(G[j + sd])[0]) for j in ('hand', 'heel', 'ball', 'kn') for sd in 'LR'] + [float(np.asarray(G['sp'][-1])[0])]
    a, b, y = min(xs) - .04, float(np.asarray(G['sp'][-1])[0]) + .30, G['low']
    u = np.linspace(0, 2 * np.pi, 60)
    S.fill(S.poly(np.c_[(a + b) / 2 + (b - a) / 2 * np.sign(np.cos(u)) * np.abs(np.cos(u)) ** .5, y + .012 + .040 * np.sign(np.sin(u)) * np.abs(np.sin(u)) ** .8]), (156, 145, 124))


def _card(G, px, ox, oy, over=None, shade=True):
    """One drawing, see-through round it, laid at the page's (ox, oy): where x = 0 on the ground is."""
    s = G['s']
    c = G['J']['P'][0]
    xs = [G[j + sd][0] for j in ('hand', 'el', 'heel', 'ball') for sd in 'LR'] + [c, G['sp'][-1][0]]
    ys = [G[j + sd][1] for j in ('hand', 'el') for sd in 'LR'] + [G['sp'][-1][1] + .52 * s['size'] ** .3]
    lo, hi, y1 = min(xs) - (.72 if s.get('uni', {}).get('kind') == 'rider' else .46), max(xs) + .46, max(ys) + .24
    x0, y0 = int(math.floor(ox + lo * px)), int(math.floor(oy - y1 * px))
    w, h = int(math.ceil((hi - lo) * px)) + 2, int(math.ceil((y1 + .16) * px)) + 2
    at = ((x0 + w / 2 - ox) / px, (oy - y0 - h / 2) / px)
    im = []
    for bg in ((0, 0, 0), (255, 255, 255)):
        S = FL.Sheet((w, h), at, px, bg=bg)
        if shade and 'low' in G:                                            # lying: one flat shadow right under him from end to end
            _under(S, G)
        elif shade:
            FL.shadow(S, G)
        FL.person(S, dict(G))
        if over:
            over(S, G)
        im.append(S.done().astype(np.float32))
    a = np.clip(1 - (im[1] - im[0]).mean(-1) / 255, 0, 1)
    col = np.where(a[..., None] > .004, im[0] / np.maximum(a[..., None], .004), 0)
    return np.dstack([np.clip(col, 0, 255), a * 255]).round().astype(np.uint8), x0, y0


def _holding(t):
    """His phone, until the first punch: in the hand on our side, the other helps when it is there."""
    def go(S, G):
        a = float(np.interp(t, [q[0] for q in LEANS], [q[1] for q in LEANS]))
        h = np.asarray(G['hand' + G['near']])
        phone(S, h + [.035, .075], -a, 1, 1.12)
        S.shape(S.disc(h, B.hand_r(G['s']) * G['k']), B.face_of(G['s']).P['col']['skin'], 1)
    return go


def _loose(a, t):
    """The phone knocked out of his hands: through the air, down on the paving, and skidding to a stop towards us."""
    u = t - PD.T['punch']
    fly = .58
    p0, p1, p2 = np.array([HIM + .36, 1.30, AWAY]), np.array([.30, .02, 4.25]), np.array([.66, .02, 4.0])
    if u < fly:
        v = u / fly
        p = p0 + (p1 - p0) * v + [0, 4 * .38 * v * (1 - v), 0]
        X, Y = PD.xy(*p)
        s, g = PD.F / p[2], 9.5 * u
        wide = .075 * (.35 + .65 * abs(math.cos(1.3 * g)))
        q = [(-wide / 2, -.085), (wide / 2, -.085), (wide / 2, .085), (-wide / 2, .085)]
        PD.poly(a, [(X + (x * math.cos(g) - y * math.sin(g)) * s, Y + (x * math.sin(g) + y * math.cos(g)) * s) for x, y in q], (46, 48, 58), 2)
        return
    v = min(1., (u - fly) / .6)
    p = p1 + (p2 - p1) * (1 - (1 - v) ** 2)
    th = .5 + 2.6 * (1 - (1 - v) ** 2)
    c, n = math.cos(th), math.sin(th)
    f = lambda P: [(p[0] + (x * c - y * n), .012, p[2] + (x * n + y * c) * 1.15) for x, y in P]                  # noqa: E731
    PD.q3(a, f([(-.045, -.095), (.045, -.095), (.045, .095), (-.045, .095)]), (46, 48, 58), 2)
    PD.q3(a, f([(-.036, -.084), (.036, -.084), (.036, .084), (-.036, .084)]), (150, 178, 186), 1.)
    if v > .0:
        PD.line(a, [PD.xy(*q) for q in f([(-.036, .03), (.0, .01), (.012, -.03), (.036, -.05)])], 1.2)


def items(t):
    """Everybody at t, for places_dubai.paint."""
    import blocks_crowd as CR
    t = round(t * 12) / 12.
    out = []

    def put(G, x, d, drop=0., over=None, shade=True, z=None):
        def go(im, a):
            k = a.shape[1] / PD.W
            X, Y = PD.xy(x, -drop, d)
            CR.lay(a, _card(G, PD.F / d * k, X * k, Y * k, over, shade))
        out.append((d if z is None else z, go))
    for i in range(len(RUN)):
        r = _runner(i, t)
        if r:
            f, x, d = r
            f = dict(f, root=np.array([0., f['root'][1], f['root'][2]]))
            put(FL.track(RUN[i][0], [f], view='right')[0], x, d, PD.SLOPE * max(0., x - PD.RAMP_X))
    r = _victim(t)
    if r:
        f, x, d = r
        put(FL.track('du_shirt', [dict(f, root=np.array([0., f['root'][1], f['root'][2]]))], view='left')[0], x, d)
    S = fight()
    i = int(round(t * FPS))
    T, on = PD.T, lambda a, b: float(AC.M.smooth(np.clip((t - a) / (b - a), 0., 1.)))              # noqa: E731
    for who in ('du_cop1', 'du_cop2', 'du_expat'):
        G = S[who][min(i, len(S[who]) - 1)]
        if G is None:
            continue
        x = float(G['J']['P'][0])
        d = AWAY
        if who == 'du_cop1':                                                                       # they come from further off: past the piece, then in to him; their distance only ever changes smoothly
            d = AWAY + .42 * float(np.clip((x - .5) / 1.5, 0, 1)) if t < T['punch'] - .4 else AWAY - (AWAY - NEAR) * on(T['body'] + .2, T['body'] + .7)
            z = d - .02
        elif who == 'du_cop2':
            d = AWAY + .12 + .36 * float(np.clip((x - .5) / 1.5, 0, 1)) - .12 * on(T['kick'] - .6, T['kick'] - .2) - (AWAY - NEAR) * on(T['kick'] + .15, T['kick'] + .6)
            z = d + .01
        else:
            z = d
        put(G, 0., d, G.get('low', 0.), _holding(t) if who == 'du_expat' and t < T['punch'] - 1e-6 else None, z=z)
    if t >= PD.T['punch'] - 1e-6:
        out.append((4.1, lambda im, a: _loose(a, t)))
    return out


if __name__ == '__main__':
    import blocks_acts as AC
    import cv2
    out = sys.argv[1]
    names = sys.argv[2].split(',') if len(sys.argv) > 2 else list(CAST_)
    px, cols = 210, 6
    rows = []
    for a in range(0, len(names), cols):
        S = FL.Sheet((cols * 300, 440), (cols * 300 / px / 2, .93), px, bg=(222, 212, 192))
        for i, w in enumerate(names[a:a + cols]):
            v = 'left' if 'cop' in w else 'right'
            d = AC.act('run', w, v)
            F = d['F']
            F = [dict(f, face='calm') if 'face' not in f else f for f in F]
            G = FL.track(w, F, view=v)[14 + 3 * i]
            x = G['J']['P'][0]
            dx = (i + .5) * 300 / px - x
            S.at = np.array([cols * 300 / px / 2 - dx, .93])
            FL.shadow(S, G)
            FL.person(S, G)
        rows.append(S.done())
    im = np.vstack(rows)
    cv2.imwrite(out, im[..., ::-1])
