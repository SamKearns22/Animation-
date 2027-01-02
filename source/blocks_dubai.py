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
        s = UN.dress_as(s, f'polo {c[0]} {c[1]} {c[2]}, badge 238 234 224, plain, shades')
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
        C[k]['face'] = FO.head('girl' if k == 'du_girl' else 'boy', 'parted', 'plain', 'plain', None, None, 3, 'black')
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
RUN = [('du_site1', -.15, 8.2, 8.0, 1.1), ('du_blouse', .15, 9.1, 8.6, 1.15), ('du_kandura', .42, 7.3, 7.3, 1.1), ('du_x1', .6, 8.8, 8.5, 1.1), ('du_dress', .85, 8.5, 8.2, 1.2), ('du_suit', 1.1, 7.8, 7.7, 1.15),
       ('du_boy', 1.38, 7.0, 7.1, 1.3), ('du_x2', 1.5, 9.1, 8.7, 1.15), ('du_mum', 1.78, 7.6, 7.6, 1.2), ('du_girl', 1.84, 7.1, 7.2, 1.42), ('du_dad', 2.15, 8.1, 7.9, 1.15),
       ('du_rider', 2.42, 9.0, 8.7, 1.15), ('du_abaya', 2.66, 7.4, 7.4, 1.2), ('du_x3', 2.85, 8.5, 8.3, 1.1), ('du_old', 3.2, 7.9, 7.8, 1.2), ('du_site2', 3.38, 9.1, 8.7, 1.15), ('du_nurse', 3.62, 7.2, 7.3, 1.15),
       ('du_x4', 3.9, 8.6, 8.3, 1.2), ('du_x5', 4.2, 7.6, 7.6, 1.15), ('du_abaya2', 5.0, 8.1, 8.0, 1.25), ('du_kandura2', 5.5, 8.8, 8.5, 1.2)]
_R, _F = {}, {}


def _run(who, v):
    """A long run, faster than the kit's: every drawing of it, and where its hips are (metres from the first)."""
    if (who, v) not in _R:
        F = AC.act('run', who, v)['F']
        m = AC.run(who, 3.2)
        F = AC.face(m['F'], v)
        _R[who, v] = (F, np.array([f['root'][0] for f in F]))
    return _R[who, v]


def _runner(i, t):
    """(frame, metres across, metres away) of runner i at t, or None when not in the picture."""
    who, tm, d0, d1, fast = RUN[i]
    F, X = _run(who, 'right')
    n = len(F)
    mid = int(n * .62)
    j = mid + (t - tm) * FPS * fast
    if not 0 <= j < n - 1:
        return None
    k = int(j)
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
    F, X = _run('du_shirt', 'left')
    fast, mid = 1.0, int(len(F) * .70)
    j = mid + (t - PD.T['crush']) * FPS * fast
    if j < 0:
        return None
    k = int(j)
    x = x1 + X[k] - X[mid]
    if x > -FAR_X * 6 + .8:
        return None
    return dict(F[k], face=dict(B.FACE, **SCARED[2])), x, d1 + .05


# ------------------------------------------------------------------------------------------------ the man with the phone, and the two who come for it
AWAY = 4.7                              # how far off all three of them are
HIM = -.46                              # where he stands
AIM = [(0, 1.60, 24), (1.2, 1.62, 30), (2.4, 1.60, 20), (3.6, 1.63, 34), (4.4, 1.62, 36), (4.62, 1.52, 8), (5.1, 1.50, 2), (6.4, 1.49, 0), (8.2, 1.50, 2)]      # the phone: when, how high, leaning back how far
GAPE = dict(open=1.4, brow=1.15, brow_in=.75, mo=1., mw=.16, teeth=.3)
UPSET = dict(open=1.15, brow=.7, brow_in=.7, mo=.35, mw=.15)
GRIM = dict(open=.8, brow=-.8, brow_in=-.9, brow_out=.3, mc=-.25, mw=.2)


def _shift(d, z):
    for n in ('hip', 'L', 'R', 'hL', 'hR'):
        d[n] = np.array(d[n], float)
        d[n][0] += z
    return d


def _phone_key(E, t, lean=0., back=0., low=0.):
    h, a = (float(np.interp(t, [q[0] for q in AIM], [q[j] for q in AIM])) for j in (1, 2))
    k = E.q.k
    z = .42 * k
    return E.key((E.mid() + back, E.q.up * (.955 - low)), (2 + lean, 3 + lean, 4 + lean), -6 - .5 * a + lean, hL=('at', z + back, h * .955 - .05, -.2, -1), hR=('at', z + back - .015, h * .955 - .02, -.2, -1))


def fight():
    if _F:
        return _F
    T = PD.T
    n = int(12.6 * FPS)
    E = BO.Fighter('du_expat', HIM, 'right', gap=.15)
    E.bounce = .005
    E.add(0, _phone_key(E, 0))
    for t in (1.2, 2.4, 3.6, 4.35):
        E.add(t, _phone_key(E, t, lean=-2))
    c = T['crush']
    E.add(c + .10, _phone_key(E, 4.5, lean=10, back=-.06, low=.10), 'in')                    # he ducks from the crash
    E.add(c + .34, _phone_key(E, 4.9, lean=8, back=-.07, low=.08))
    E.add(c + .80, _phone_key(E, 5.3, lean=-3, back=-.05))                                  # up again, and films it
    E.add(c + 1.7, _phone_key(E, 6.2, lean=3, back=.02))
    E.add(c + 2.9, _phone_key(E, 7.4, lean=5, back=.04))
    E.add(T['punch'] - .12, _phone_key(E, 8.2, lean=2, back=.03))
    E.mood(0, UPSET).mood(c - .05, UPSET).mood(c + .08, dict(open=.25, brow=.3, brow_in=.7, mo=.3, mw=.2)).mood(c + .45, GAPE).mood(T['punch'] - .05, GAPE)
    # the first policeman: straight in, past the fallen piece, and hits him in the face, then in the belly
    A = BO.Fighter('du_cop1', .6, 'left')
    A.add(0, A.ready())
    A.X = HIM + 1.2
    p = E.spot('face')
    d = A.ready()
    sh = d['hL'] - d['oL']
    A.X += p[0] - (A.X - (sh[0] + A.q.arm * .95 + A.q.r * 1.6 + .30 * A.q.k))
    run1 = _arrive('du_cop1', A, T['punch'] - .34, 1.0)
    A.keys = []
    A.add(0, run1['key'])
    A.add(T['punch'] - .34, run1['key'])
    A.strike(T['punch'], E, 'cross', 'face', wind=.20, hold=.10, back=.30)
    E.hurt(T['punch'], 'head', 1., then=False)
    E.add(T['punch'] + .48, E.ready(hL=(60, 138), hR=(44, 132)))                            # his hands go to his face
    E.mood(T['punch'] + .04, BO.PAIN).mood(T['body'] - .1, BO.DAZED)
    A.strike(T['body'], E, 'body', 'belly', wind=.24, hold=.12, back=.34)
    E.hurt(T['body'], 'belly', .9, then=False)
    E.mood(T['body'] + .05, dict(BO.FRIGHT, mo=.8)).mood(T['kick'] - .1, BO.PAIN)
    # the second runs on round behind him, turns, and kicks him in the back: down he goes on his face
    fl = _fallen()
    z0 = float(fl[0]['root'][2])
    for g in fl:                                                                             # a kick, not a shove off a cliff: he goes down nearer where he stood, and stays in the picture
        g['root'] = np.array([g['root'][0], g['root'][1], z0 + .74 * (g['root'][2] - z0)], float)
    k0 = AC.read(E.q, fl[0])
    sz = E.mid() - k0['hip'][0]
    E.rest(T['kick'])
    hunch = E.keys[-1][1]
    C = BO.Fighter('du_cop2', HIM - 1.0, 'right')
    G = E.drawing()
    w = FL.body(G, [(-(FL._w(G, .06)[2] - .012), .06)])[0]
    C.add(0, C.ready())
    C.X = float(w[0]) - .80 * C.q.k
    turn = T['punch'] + .70
    run2 = _arrive('du_cop2', dict(X=C.X + .1, view='left'), turn - .10, 1.45)
    C.keys = []
    C.add(0, C.easy())
    C.add(turn - .10, C.easy())
    C.guard(turn + .25)
    C.rest(T['kick'] - .45)
    C._kick(T['kick'], (np.asarray(w) - [C.X, 0]), .28, .12, .5)
    C.guard(T['kick'] + .75)
    A.guard(T['body'] + .6)
    A.f = [A.f[0] - .34, A.f[1] - .34]                                                      # out of the way as he falls
    A.add(T['kick'] + .25, A.ready())
    for z, t, kx in ((C, T['down1'], .30), (A, T['down2'], .66)):                             # he is down, and they go on
        rest = [q['root'][2] for q in fl][-1] + sz + HIM
        p = np.array([rest + kx - .30, .21])
        m = (p[0] - z.X) * z.g - .80 * z.q.k
        z.f = [m + .21, m - .21]
        z.add(t - .42, z.ready())
        z._kick(t, (p - [z.X, 0]) * [z.g, 1], .26, .12, .40)
        z.guard(t + .60)
        if z is C:                                                                           # and steps back to let the other in
            z.f = [m + .21 - .42, m - .21 - .42]
            z.add(t + .95, z.ready())
    for z, hit in ((A, (T['punch'], T['body'], T['down2'])), (C, (T['kick'], T['down1']))):
        z.mood(0, GRIM)
        for t in hit:
            z.mood(t - .2, GRIM).mood(t - .05, BO.EFFORT).mood(t + .15, BO.EFFORT).mood(t + .35, GRIM)
    E.mood(T['kick'] + .04, dict(BO.FRIGHT, mo=.9)).mood(T['kick'] + 1., BO.PAIN).mood(12.5, BO.PAIN)
    out = {}
    nk = int(round(T['kick'] * FPS))
    FE = E.frames(n)[:nk]
    lie = []
    go = []                                                                                  # from bent over his belly into the fall, over the first few pictures of it
    for j in range(8):
        d, u = _shift(AC.read(E.q, fl[j]), sz), min(1., j / 5.)
        go.append((j / FPS, {m: np.asarray(hunch[m], float) * (1 - u) + np.asarray(d[m], float) * u for m in d}, 'line'))
    go = AC.play(E.q, go)
    fl = [dict(g, root=np.asarray(g['root'], float) - [0, 0, sz]) for g in go[:7]] + list(fl[7:])
    for j in range(n - nk):
        q = dict(fl[min(j, len(fl) - 1)])
        q['root'] = np.asarray(q['root'], float) + [0, 0, sz]
        q['face'] = dict(B.FACE, **(dict(BO.FRIGHT, mo=.9) if j < 20 else BO.PAIN))
        for hit in (T['down1'], T['down2']):                                                  # each kick shoves him a little and he curls from it
            a = nk / FPS + j / FPS - hit
            if a > 0:
                q['root'] = q['root'] + [0, .03 * math.sin(math.pi * min(1, a / .22)), (.07 if hit == T['down1'] else -.05) * min(1, a / .12)]
        lie.append(q)
    lie = E.place(lie)
    out['du_expat'] = FL.track('du_expat', FE, view='right') + FL.track('du_expat', lie, view='right')
    for z, r, v in ((A, run1, 'left'), (C, run2, 'left')):
        na = r['n']
        F = z.frames(n)[na:]
        out[z.who] = [None] * r['skip'] + FL.track(z.who, r['F'], view=v) + FL.track(z.who, F, view=z.view)
    bare = dict(B.CAST['du_expat'], uni={k: v for k, v in B.CAST['du_expat']['uni'].items() if k != 'shades'})      # the sunglasses go at the first punch
    for G in out['du_expat'][int(round(T['punch'] * FPS)):]:
        G['s'] = bare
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
    """A run from off the right of the picture that ends where the fighter z stands, at t; and that last stride as the fight's first key."""
    X = z.X if not isinstance(z, dict) else z['X']
    F, R = _run(who, 'left')
    last = len(F) - 4
    n = int(round(t * FPS))
    G, skip = [], 0
    for i in range(n):
        j = last - (n - i) * fast
        x = X + .10 + (R[int(j)] - R[last]) if j >= 0 else 99.
        if x > 3.6:
            skip = i + 1
            continue
        f = dict(F[int(j)], face=dict(B.FACE, **GRIM))
        f['root'] = np.array([x, f['root'][1], f['root'][2]], float)
        G.append(f)
    key = None
    if not isinstance(z, dict):
        raw = AC.run(who, 3.2)['F'][last]
        key = AC.read(z.q, raw)
        _shift(key, -key['hip'][0] - .10)
    return dict(F=G, skip=skip, n=n, key=key)


# ------------------------------------------------------------------------------------------------ on the page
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
        if shade:
            FL.shadow(S, G)
        FL.person(S, dict(G))
        if over:
            over(S, G)
        im.append(S.done().astype(np.float32))
    a = np.clip(1 - (im[1] - im[0]).mean(-1) / 255, 0, 1)
    col = np.where(a[..., None] > .004, im[0] / np.maximum(a[..., None], .004), 0)
    return np.dstack([np.clip(col, 0, 255), a * 255]).round().astype(np.uint8), x0, y0


def _holding(t):
    """His phone, in both hands until the first punch."""
    def go(S, G):
        a = float(np.interp(t, [q[0] for q in AIM], [q[2] for q in AIM]))
        sd = G['near']
        p = np.asarray(G['hand' + sd]) + [.030, .075]
        phone(S, p, -a, 1, 1.12)
        S.shape(S.disc(np.asarray(G['hand' + sd]) + [.0, .0], B.hand_r(G['s']) * G['k']), B.face_of(G['s']).P['col']['skin'], 1)
    return go


def _loose(a, t):
    """The phone knocked out of his hands: through the air, down on the paving, and skidding to a stop towards us."""
    u = t - PD.T['punch']
    fly = .58
    p0, p1, p2 = np.array([HIM + .46, 1.52, AWAY]), np.array([.30, .02, 4.25]), np.array([.66, .02, 4.0])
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
    for who, z in (('du_cop1', AWAY - .01 if PD.T['punch'] - .34 < t < PD.T['body'] + .3 else AWAY + .05), ('du_cop2', AWAY + .04), ('du_expat', AWAY)):
        G = S[who][min(i, len(S[who]) - 1)]
        if G is not None:
            d = AWAY
            x = G['J']['P'][0]
            if who != 'du_expat' and x > .4 and t < PD.T['punch']:                              # they come from further off: past the piece, then in to him
                d = AWAY + .42 * min(1., (x - .4) / 1.6)
            put(G, 0., d, 0., _holding(t) if who == 'du_expat' and t < PD.T['punch'] - 1e-6 else None, z=z + d - AWAY)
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
