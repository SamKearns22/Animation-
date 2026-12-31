#!/usr/bin/env python3
"""MAP  blocks_auld_binface: Auld Lang Syne, the English village (31 Dec 2026): Nigel Farage's covert coat, and Count Binface. Drawn new from photos: his fawn covert coat with the brown velvet collar,
three buttons and flap pockets over a checked shirt (New Statesman 2015, Telegraph 2015); Binface as he was at the Clacton by-election of August 2026 (AP, NPR, The Times, WSJ).

  In a people file, one line:   flat: WORDS          (blocks_uniforms.OWN sends the word here)
    covert [R G B] ......... the coat over his own shirt and tie (`outfit: suit ...`); fawn unless a colour is given
    binface ................ the whole costume over any plain man: grey suit, silver plates, black gloves and boots, black cape lined in silver, and the bin
  dress(s, line) ........... puts it on
  person(S, G) ............. Binface: the kit's own body and arms, and the bin where the head would be. He has no mouth: while he talks or sings the bin dips and bobs a little with each word; a nod, a tilt
                             (`turns:`, `nods:`, `shakes:`) and a turn of the head all move the bin's slot, vent and flutes round it. No feeling can show on him but those
  bin_(S, G) ............... the bin itself, a round drum: a mark at so many degrees from its front comes out where it belongs in any view
"""
import math
import os
import re
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blocks_body as B
import blocks_flat as FL
import blocks_poses as PO
import blocks_uniforms as UN
from blocks_dd_b import On, _leaf, _lifted, cuff, stand

dk, _curve, body = B.dk, FL._curve, FL.body
FAWN, VELVET, BUTTON = (166, 144, 104), (78, 54, 42), (104, 80, 52)
CHECK_A, CHECK_B = (150, 176, 206), (206, 184, 142)
STRIPE = (214, 190, 140)
TIN, FLUTE, LID, SEAM = (186, 190, 195), (142, 147, 154), (203, 206, 210), (120, 125, 132)
SLOT, VENT = (50, 70, 126), (28, 28, 33)
SUIT, PANEL, PLATE, GLOVE, BOOT = (78, 80, 88), (56, 57, 65), (180, 184, 190), (36, 36, 42), (40, 40, 46)
CAPE, LINING, AMBER = (36, 36, 43), (164, 168, 176), (222, 150, 58)
B.WEAR['bin_suit'] = dict(hem=-.070, grow=.014, sleeve=1.0, vneck=0)


def dress(s, line):
    kind, *nums = line.replace(',', ' ').split()
    if nums and (len(nums) != 3 or not all(re.fullmatch(r'\d+', q) for q in nums)):
        raise ValueError(f'flat {line!r}: a colour is three numbers')
    if kind == 'covert':
        if s['wear'] != 'two_piece':
            raise ValueError('covert goes over a shirt and tie (outfit: suit ..., shirt ..., tie ...)')
        c = tuple(int(q) for q in nums) or FAWN
        s = dict(s, wear='robe', kit='covert', robe=c, top=c, robe_long=.47, gape=.145, uni=dict(kind='overcoat', under='shirt', scarf=None))
        s.pop('design', None)
        return s
    s = {k: v for k, v in s.items() if k not in ('design', 'short', 'seam', 'tie', 'shirt', 'robe')}
    return dict(s, wear='bin_suit', kit='binface', top=SUIT, legs=SUIT, shoe=BOOT, cape=CAPE, guard=PLATE, above=.14, draw=person, uni=dict(kind='binface'))


# ------------------------------------------------------------------------------------------------ the covert coat
def _shut(s):
    return .250                                                                # where the fronts meet, metres above the hips


def _covert_paint(S, G, m):
    o = On(S, G, m)
    if o.v == 'back':
        o.line([(0, .48), (0, .02)], .7)
        o.line([(0, .02), (0, -.26)], .85)


def _covert_vee(S, G):
    """What shows in the neck of the buttoned coat: a countryman's checked shirt (thin lines of blue and tan, never bold) and the striped tie."""
    s, n, y0 = G['s'], FL._neck_w(G), _shut(G['s'])
    o = On(S, G, S.poly(body(G, [(-n - .02, .515), (n + .02, .515), (n + .02, .43), (.004, y0), (-.004, y0), (-n - .02, .43)])))
    S.fill(o.m, s['shirt'])
    for x in np.arange(-3, 4) * .030 + .015:
        o.strap([(x, .22), (x, .53)], .0014, CHECK_A, 0)
    for i, y in enumerate(np.arange(.24, .53, .030)):
        o.strap([(-.16, y), (.16, y)], .0014, CHECK_B if i % 2 else CHECK_A, 0)
    tie = np.minimum(S.poly(o.at([(-.0120, .470), (.0120, .470), (.0245, .300), (.0225, .200), (-.0225, .200), (-.0245, .300)])), o.m)
    S.fill(tie, s['tie'])
    for y in (.425, .370, .315, .260):
        S.fill(np.minimum(S.poly(o.at([(-.04, y - .018), (.04, y + .018), (.04, y + .0255), (-.04, y - .0105)])), tie), STRIPE)
    S.stroke(S.edge(tie)[0], .8, closed=True)


def _covert_front(S, G):
    """Both fronts' lapels, the velvet collar on them, buttons, pockets: a coat buttoned up."""
    s, n, y0 = G['s'], FL._neck_w(G), _shut(G['s'])
    c = s['robe']
    for sg in (-1, 1):                                                          # his left front over his right
        lap = [(n * .98, .505), (n + .030, .505), (n + .058, .470), (n + .058, .470), (n + .040, .428), (n + .040, .428), (n + .080, .418), (n + .080, .418), (n + .054, .340), (.014, y0 - .004), (-.001, y0 - .004), (-.001, y0 - .004), (n * .34, .330), (n * .76, .425)]
        _leaf(S, G, _curve(lap) * [sg, 1], c, .9)
        col = [(n * .97, .500), (n * 1.10, .542), (n * 1.10, .542), (n + .040, .522), (n + .074, .462), (n + .074, .462), (n + .040, .428), (n + .040, .428), (n + .012, .440), (n * .82, .440)]
        _leaf(S, G, _curve(col) * [sg, 1], VELVET, .9)


def _covert_collar(S, G):
    s, n, v = G['s'], FL._neck_w(G), G['view']
    c = s['robe']
    G['stand'] = S.mask() if G.get('stand') is None else G['stand']
    if v == 'front':
        _covert_vee(S, G)
        for sg in (1, -1):
            _leaf(S, G, np.array([(sg * .004, .478), (sg * n * .96, .530), (sg * (n + .008), .506), (sg * (n * .72), .430)]), s['shirt'], .8)
        _leaf(S, G, np.array([(-.0165, .488), (.0165, .488), (.0120, .453), (-.0120, .453)]), s['tie'], .8)
        if G.get('sat', 0) < .3:
            all_ = ~S.mask()
            o = On(S, G, all_)
            o.line([(.004, _shut(s)), (.006, .0), (.012, -.285 if G['kn' + 'L'][1] < G['hipL'][1] - .2 else -.05)], .85)      # the front edge
            for y in (_shut(s) - .030, _shut(s) - .125, _shut(s) - .220):
                o.ball(-.012, y, .0085, BUTTON, .7)
            w = o.w(.02)
            for sg in (1, -1):                                                 # flap pockets
                a, b = .070, min(w - .012, .150)
                if b - a > .045:
                    o.piece([(sg * a, .030), (sg * b, .040), (sg * b, -.004), (sg * a, -.012)], c, .8)
            o.piece([(.078, .300), (.140, .312), (.140, .292), (.078, .281)], c, .75)                                             # the welt on his left breast
        _covert_front(S, G)
    elif v == 'back':
        _leaf(S, G, _curve([(-n * 1.02, .506), (-n * 1.0, .532), (-n * 1.0, .532), (0, .524), (n * 1.0, .532), (n * 1.0, .532), (n * 1.02, .506), (0, .500)]), s['shirt'], .8)
        _leaf(S, G, _curve([(-n * 1.10, .524), (-n * 1.10, .524), (0, .514), (n * 1.10, .524), (n * 1.10, .524), (n + .036, .490), (n + .036, .490), (0, .468), (-n - .036, .490), (-n - .036, .490)]), VELVET, .9)
    else:
        _leaf(S, G, _curve([(-.076, .546), (-.076, .546), (-.020, .528), (.040, .500), (.074, .478), (.074, .478), (.066, .446), (.066, .446), (.020, .478), (-.080, .510), (-.080, .510)]) * [G['face'], 1], s['shirt'], .8)
        f, o, y0 = (lambda y: FL._w(G, y)[1]), On(S, G, G['torso']), _shut(s)     # noqa: E731
        ys = np.linspace(y0 + .02, .50, 9)
        fx = [f(min(y, .455)) for y in ys]
        o.piece([(x - .040 * ((y - y0) / (.5 - y0)) ** .8, y) for x, y in zip(fx, ys)] + [(x + .05, y) for x, y in zip(fx, ys)][::-1], s['shirt'], .75)
        o.piece([(x - .012, y) for x, y in zip(fx, ys)] + [(x + .05, y) for x, y in zip(fx, ys)][::-1], s['tie'], .7)
        _covert_leaf(S, G)
        UN._pocket(S, G, G['torso'])


def _covert_leaf(S, G):
    UN._long_leaf(S, G)
    f = lambda y: FL._w(G, y)[1]                                               # noqa: E731
    p = [(-.090, .532), (-.090, .532), (-.030, .520), (.022, .496), (f(.42) - .040, .432), (f(.42) - .040, .432), (f(.42) - .064, .428), (f(.42) - .064, .428), (-.010, .460), (-.098, .492), (-.098, .492)]
    _leaf(S, G, _curve(p) * [G['face'], 1], VELVET, .9)


def _covert_arm(S, G, sd, path, rr, m):
    if G['side'] and sd == G['near'] and G['el' + sd][1] < G['sh' + sd][1]:
        _covert_leaf(S, G)
    if G['view'] == 'front' and _lifted(G, sd):
        _covert_front(S, G)
    if not (G['side'] and sd != G['near']):
        cuff(S, G, path, rr, m, -.075, -.070, dk(G['s']['robe'], .7), 0)


FL.KIT['covert'] = dict(paint=_covert_paint, collar=_covert_collar, arm=_covert_arm)


# ------------------------------------------------------------------------------------------------ Count Binface: the suit
def _suit_paint(S, G, m):
    o = On(S, G, m)
    if o.v == 'back':
        return                                                                 # the cape covers it
    if o.side:
        f = o.f
        o.piece([(f(.40) - .075, .425), (f(.40) + .05, .425), (f(.27) + .05, .255), (f(.27) - .060, .270)], PANEL, .8)
        o.piece([(-.30, .070), (.30, .070), (.30, .028), (-.30, .028)], GLOVE, .8)
        o.piece([(f(.05) - .020, .084), (f(.05) + .05, .084), (f(.05) + .05, .014), (f(.05) - .020, .014)], PLATE, .8)
        return
    for y in (.205, .175, .145, .115):                                         # the ribs of the suit down his middle
        o.line([(-.150, y + .012), (0, y), (.150, y + .012)], .55, dk(SUIT, .72))
    for sg in (1, -1):                                                         # dark breast plates
        o.piece(np.array(_curve([(.008, .395), (.008, .395), (.085, .405), (.142, .375), (.146, .315), (.100, .268), (.030, .262), (.008, .280), (.008, .280)])) * [sg, 1], PANEL, .9)
        o.line(np.array([(.120, .355), (.100, .300), (.040, .288)]) * [sg, 1], .6, dk(PANEL, .62))
    o.piece([(-.34, .070), (.34, .070), (.34, .028), (-.34, .028)], GLOVE, .85)
    o.piece([(-.058, .232), (.058, .232), (.066, .205), (.058, .120), (-.058, .120), (-.066, .205)], GLOVE, .9)      # the box on his front: a grille and one amber lamp
    for x in (-.030, -.015, 0, .015, .030):
        o.line([(x, .160), (x, .132)], .7, SEAM, 0)
    o.piece([(-.016, .205), (.016, .205), (.016, .188), (-.016, .188)], AMBER, .7)
    o.piece([(-.030, .080), (.030, .080), (.036, .050), (.030, .018), (-.030, .018), (-.036, .050)], PLATE, .9)


def _suit_collar(S, G):
    """The silver plates over his collar bones, a black band at the throat, and from the side his cape."""
    n, v = FL._neck_w(G), G['view']
    G['stand'] = S.mask() if G.get('stand') is None else G['stand']
    if v == 'back':
        return
    stand(S, G, GLOVE, .540, .455, 1.24)
    if v == 'front':
        for sg in (1, -1):
            _leaf(S, G, _curve([(n * .35, .432), (n * .35, .432), (n * .95, .492), (n + .040, .505), (n + .120, .470), (n + .120, .470), (n + .112, .420), (n + .070, .372), (n + .020, .366), (n + .020, .366), (n * .75, .402)]) * [sg, 1], PLATE, .95)
            _leaf(S, G, np.array([(n + .050, .424), (n + .076, .428), (n + .078, .402), (n + .052, .398)]) * [sg, 1], PANEL, .75)
        return
    g = G['face']
    f = lambda y: FL._w(G, y)[1]                                               # noqa: E731
    _leaf(S, G, _curve([(-.050, .505), (-.050, .505), (.030, .492), (f(.45) - .006, .455), (f(.38) + .004, .385), (f(.38) + .004, .385), (f(.38) - .060, .375), (-.030, .430)]) * [g, 1], PLATE, .95)
    FL._cape(S, G)
    c = G.pop('caped', None)
    if c is not None:
        G['torso'] = G['torso'] | c


def _suit_arm(S, G, sd, path, rr, m):
    if G['side'] and sd != G['near']:
        return
    cuff(S, G, path, rr, m, -.175, -.030, PLATE, .85, grow=.006)               # the silver gauntlet over the forearm
    cuff(S, G, path, rr, m, -.128, -.114, GLOVE, .6, grow=.007)
    S.shape(S.disc(G['hand' + sd], B.hand_r(G['s']) * G['k']), GLOVE)
    how = (G['J']['F'].get('held') or {}).get(sd)
    if how and sd not in G.get('laid', ()):
        FL.hold(S, G, sd, how)


def _suit_leg(S, G, sd, path, rr, m):
    """A silver plate on the knee and one on the shin, each inside the leg's own edge."""
    if G['side'] and sd != G['near'] or G['view'] == 'back':
        return
    k, K, A, H = G['k'], G['kn' + sd], G['an' + sd], G['hip' + sd]
    for a, b, half, y0, y1, pts in ((K, A, .044, -.055, .055, 'knee'), (K, A, .040, .100, .285, 'shin')):
        d = B.unit(b - a) if np.linalg.norm(b - a) > 1e-6 else np.array([0, -1.])
        d = B.unit(d + B.unit(K - H)) if pts == 'knee' else d
        q = np.array([-d[1], d[0]])
        out = G['face'] * .016 if G['side'] else 0.
        P = _curve([(-half, y0 + .02), (-half * .7, y0), (half * .7, y0), (half, y0 + .02), (half * .92, y1 - .03), (half * .5, y1), (-half * .5, y1), (-half * .92, y1 - .03)])
        if G['side'] and q[0] < 0:
            q = -q
        S.shape(S.poly(a + (np.outer(P[:, 0] + out, q) + np.outer(P[:, 1], d)) * k), PLATE, .8, clip=m)


FL.KIT['binface'] = dict(paint=_suit_paint, collar=_suit_collar, arm=_suit_arm, leg=_suit_leg)


# ------------------------------------------------------------------------------------------------ the bin
TOP, RIM, NECK_, LOW, FOOT = -352., -306., -292., 186., 262.                   # heights on it in the head's own units (0 the bridge of the nose, y down): the lid's shoulder, its rim's foot, the drum's top, where the front is cut in, its foot
R_ = lambda y: float(np.interp(y, [NECK_, LOW, FOOT], [172., 122., 112.]))     # noqa: E731  half its width there


def _pose(G):
    """(degrees it is turned: 0 its front to us, + to the right of the picture (side on: the way he faces); how far it nods, degrees; how far it has dropped with a word, units)"""
    J = G['J']
    Rh = J['R'][B.B['head']]
    H = B.Ry(-FL.VIEWS[G['view']]) @ Rh
    yaw = float(np.clip(FL._yaw(H), -60, 60))
    nod = float(np.clip(math.degrees(math.asin(float(np.clip(-H[1, 2], -1, 1)))), -14, 14))
    ex = J['F'].get('ex', {}) or {}
    sung = float(np.clip(ex.get('jaw', 0.), 0, 1)) if ex.get('say') else 0.
    shake = float(J['F'].get('shake', 0.))
    if G['side']:
        base = 90. - abs(yaw) * 0 + (0 if not J['F'].get('head_in') else -50.)
    else:
        base = (180. if G['view'] == 'back' else 0.) + yaw + shake + 27. * float(G.get('turned') or 0)
    return base, nod + 3.5 * sung, 9. * sung


def bin_(S, G):
    q = PO.spots(G)
    th, nod, drop = _pose(G)
    at_ = q['at']
    bow = 9. - nod * 1.1                                                       # his bin is taller than our eyes: its rings curve up in the middle; as he nods they flatten and dip
    P = lambda pts: np.array([at_(x, y + drop) for x, y in pts])               # noqa: E731
    ring = lambda y, r, a=-1., b=1., n=25: [(r * x, y - bow * (1 - x * x)) for x in np.linspace(a, b, n)]      # noqa: E731
    slip = lambda y: y + nod * 1.6                                             # noqa: E731  what is on its front rides down as it nods

    def mark(deg, y, half):                                                    # (x left, x right) of a mark `half` degrees each way round the drum; None: round the back
        a, b = [math.radians(np.clip((deg + th + e + 180) % 360 - 180, -90, 90)) for e in (-half, half)]
        mid = (deg + th + 180) % 360 - 180
        return None if abs(mid) > 90 + half * .4 or abs(math.sin(b) - math.sin(a)) < .035 else (R_(y) * math.sin(a), R_(y) * math.sin(b))

    def patch(deg, half, ys, narrow=None):
        """A mark's outline from the top down, curved with the drum. narrow(y): its half width in degrees there."""
        L, R = [], []
        for y in ys:
            m = mark(deg, y, half if narrow is None else narrow(y))
            if m is None:
                return None
            c = lambda x: slip(y) - bow * (1 - (x / R_(y)) ** 2)               # noqa: E731,B023
            L.append((m[0], c(m[0]))), R.append((m[1], c(m[1])))
        return R + L[::-1]
    # the lugs at its sides, behind it unless they come round to us
    lugs = []
    for deg in (90, -90):
        a = (deg + th + 180) % 360 - 180
        x, y = R_(-205) * math.sin(math.radians(a)), slip(-205)
        lugs.append((abs(a) < 80, x, y, math.cos(math.radians(a))))
    for front, x, y, c in lugs:
        if not front and c > -.3:
            sg = 1 if x > 0 else -1
            S.shape(S.poly(P(_curve([(x - sg * 6, y - 26), (x + sg * 17, y - 24), (x + sg * 24, y - 12), (x + sg * 24, y + 12), (x + sg * 17, y + 24), (x - sg * 6, y + 26)]))), LID, .9)
    # the wire handle on the lid
    w = 46 * max(.35, abs(math.cos(math.radians(th))))
    S.line(P(_curve([(-w, TOP - 30), (-w, TOP - 30), (-w * .94, TOP - 62), (-w * .6, TOP - 70), (w * .6, TOP - 70), (w * .94, TOP - 62), (w, TOP - 30), (w, TOP - 30)], False)), 2.6)
    S.line(P(_curve([(-w, TOP - 30), (-w, TOP - 30), (-w * .94, TOP - 62), (-w * .6, TOP - 70), (w * .6, TOP - 70), (w * .94, TOP - 62), (w, TOP - 30), (w, TOP - 30)], False)), 1.2, LID)
    # the drum: cut away in front in a blunt point over his chest
    cut = float(np.clip(math.cos(math.radians(th)), -1, 1))
    side = [(R_(y), y) for y in np.r_[min(NECK_ - 14, TOP + 8), np.linspace(NECK_ - 14, LOW, 8)[1:]]]      # up inside the lid, so that nothing shows between them as it tips
    if G['side']:                                                              # from the side the point is at the front only
        foot = [(R_(LOW) * .96, LOW + 24), (R_(FOOT) * .70, FOOT - 8), (R_(FOOT) * .20, FOOT - 6), (-R_(LOW) * .55, LOW + 14), (-R_(LOW), LOW)]
        drum = side + foot + [(-x, y) for x, y in side[::-1]]
    elif cut > 0:
        off = 40 * math.sin(math.radians(th))
        drum = side + [(58 + off * .8, FOOT - 8), (50 + off, FOOT), (-50 + off, FOOT), (-58 + off * .8, FOOT - 8)] + [(-x, y) for x, y in side[::-1]]
    else:
        drum = side + ring(LOW + 26, R_(LOW), -1, 1)[::-1] + [(-x, y) for x, y in side[::-1]]
    D = S.poly(P(drum))
    S.shape(D, TIN, 1)
    for deg in (28, -28, 64, -64, 100, -100, 136, -136, 172):                  # pressed flutes, round at the top
        y = np.r_[np.linspace(-268, -246, 5), np.linspace(-220, 150, 9)]
        p = patch(deg, 7.6, y, lambda v: 7.6 * math.sqrt(max(0.02, 1 - ((-246 - v) / 23.) ** 2)) if v < -246 else 7.6)
        if p:
            S.shape(S.poly(P(p)), FLUTE, .6, clip=D)
    if G['side'] or cut > 0:                                                   # the turned-in edge round the point
        S.line(P(drum[7:-7]) if not G['side'] else P([(x * .93, y - 12) for x, y in drum[8:13]]), .5, SEAM, clip=D)
    p = patch(0, 41, [-252, -238, -215, -196], lambda v: float(np.interp(v, [-252, -196], [45, 29])))                          # the slot he is meant to look out of
    if p:
        S.shape(S.poly(P(p)), VENT, .9, clip=D)
        p = patch(0, 38, [-244, -232, -215, -204], lambda v: float(np.interp(v, [-244, -204], [40, 29])))
        S.shape(S.poly(P(p)), SLOT, 0, clip=D)
    p = patch(0, 21, np.linspace(-42, 62, 6))                                  # and the square one he really does
    if p:
        S.shape(S.poly(P(p)), SEAM, .8, clip=D)
        p = patch(0, 17.5, np.linspace(-32, 52, 6))
        S.shape(S.poly(P(p)), VENT, .7, clip=D)
    for front, x, y, c in lugs:                                                # a lug turned to us
        if front:
            h = 30 * max(.4, c)
            S.shape(S.poly(P(_curve([(x - h, y - 15), (x - h * .8, y - 20), (x + h * .8, y - 20), (x + h, y - 15), (x + h, y + 10), (x + h * .8, y + 16), (x - h * .8, y + 16), (x - h, y + 10)]))), LID, .9)
    # the lid
    top = [(168, TOP), (150, TOP - 24), (96, TOP - 34)]
    S.shape(S.poly(P(_curve(top + [(-x, y) for x, y in top[::-1]] + [(-168, TOP + 10), (168, TOP + 10)]))), LID, 1)
    rim = ring(TOP, 189) + [(192, TOP + 6), (190, RIM)] + ring(RIM, 188)[::-1] + [(-190, RIM), (-192, TOP + 6)]
    S.shape(S.poly(P(rim)), LID, 1)
    S.line(P(ring(RIM - 15, 190)), .6, SEAM)


def person(S, G):
    """Everything of him but the head is the kit's; where the head would be laid, nothing; the bin goes on over the collar, under the arms in front of him, over his cape from behind."""
    s = dict(G['s'])
    s.pop('draw')
    if G['view'] == 'front':
        s['cape'] = tuple(min(255, int(v / .72)) for v in LINING)              # from the front we see its lining (blocks_flat._lining lays it at .72)
    G['s'] = s
    own, was, back = FL._head, G.get('before_arms'), G['view'] == 'back'

    def unseen(S, G):
        own(S, G)
        return lambda *a: None

    def first(S, G):
        bin_(S, G)
        S.did('head')
        if was:
            was(S, G)
    FL._head = unseen
    if not back:
        G['before_arms'] = first
    try:
        FL._person(S, G)
        if back:
            bin_(S, G)
            S.did('head')
    finally:
        FL._head = own
    return S
