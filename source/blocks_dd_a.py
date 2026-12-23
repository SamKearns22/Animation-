"""MAP  blocks_dd_a: Dumbsday's Steve, Thor and Sam Wilson as flat drawings, front, side and back (group A of notes/dumbsday-flat-plan.md).

  dd_steve ...... charcoal T-shirt, short sleeves over bare arms, leather belt; Thor's hammer in his right hand
  dd_thor ....... the kit's Thor in V2's armour: a raised ridge, three pairs of silver discs, dark shoulder guards over bare arms, bracers, belt, the red cape
  dd_samw ....... the Captain America suit: star, stripes, red shoulders, stand collar, belt; the shield on his left arm
  HELD .......... what a hand holds, drawn over it: 'hammer', 'shield'. A frame's F['held'] = {'R': dict(kind='hammer', turn=0)} beats the person's own;
                  F['held'] = {} is empty hands. hammer: turn, degrees off the forearm's own line. shield: sq, how far it faces us (1 full on; None: worked out)

blocks_flat loads this file by itself. Faces: references/faces/evans, hemsworth, mackie (trace.py).
"""
import math

import numpy as np

import blocks_body as B
import blocks_flat as FL
import blocks_wear as W
from blocks_body import dk

dbl, mir, curve = W.dbl, W.mir, W.curve
circ = lambda x, y, r, n=33: [(x + r * math.cos(t), y + r * math.sin(t)) for t in np.linspace(0, 2 * np.pi, n)[:-1]]
STEEL, STEEL_D, LEATHER, LEATHER_D = (176, 178, 180), (132, 134, 138), (98, 68, 48), (66, 46, 34)
RED, SILVER, BLUE, WHITE = (178, 36, 44), (200, 202, 206), (40, 62, 132), (232, 232, 230)


def star(x, y, r, sq=1., k=.40, turn=0.):
    return [(x + sq * (r if i % 2 == 0 else r * k) * math.sin(turn + i * math.pi / 5), y + (r if i % 2 == 0 else r * k) * math.cos(turn + i * math.pi / 5)) for i in range(10)]


# ------------------------------------------------------------------------------------------------ belts
BELT = (-.012, -.054)                                       # its top and bottom, at the foot of the shirt


def belt(col, buckle, back):
    a, b = BELT
    D = [dict(p=dbl((-.36, a), (.36, a), (.36, -.14), (-.36, -.14)), c=col, w=1, back=back, lap=1)]
    if not back:
        x, y = .024, (a + b) / 2 - .001
        D += [dict(p=dbl((-x, a - .004), (x, a - .004), (x, b + .005), (-x, b + .005)), c=buckle, w=.9, lap=1), dict(p=dbl((-x * .5, y + .008), (x * .5, y + .008), (x * .5, y - .008), (-x * .5, y - .008)), c=col, w=.7, lap=1)]
    return D


def side_belt(S, G, m, at, col, buckle):
    """The belt from the side, along the lap when he sits; the buckle edge on at the front."""
    q = m & S.poly(FL._hem_band(G, at, BELT[0]))
    S.fill(q, col)
    S.line(FL._hem_band(G, at, BELT[0], None), 1, clip=m)
    f = FL._w(G, .02)[1] * G['face']
    a, b = FL._hem_band(G, at, BELT[0] - .003, f - .020 * G['face']), FL._hem_band(G, at, BELT[0] - .003, f + .03 * G['face'])
    up = FL._on(G, 0.)[2] * .036 * G['k']
    S.shape(S.poly([a, b, b - up, a - up]), buckle, .9, clip=m)


# ------------------------------------------------------------------------------------------------ Steve: the T-shirt
def tee(s, n):
    top = s['top']
    D = belt(s['belt'], s['metal'], 0) + belt(s['belt'], s['metal'], 1)
    return D + [dict(p=q, closed=0, w=.8, col=s['crease']) for q in ([(.150, .030), (.118, .046), (.090, .050)], [(-.146, .062), (-.120, .072), (-.100, .070)])]


def _side_tee(S, G, m):
    s, g = G['s'], G['face']
    f = lambda y: FL._w(G, y)[1]
    at = lambda p: FL.body(G, np.array(p, float) * [g, 1])
    side_belt(S, G, m, at, s['belt'], s['metal'])
    if FL._bend_hip(G) < 40:
        S.line(at(curve([(f(.06) - .030, .060), (f(.05) - .062, .050), (f(.04) - .090, .030)], False)), .8, s['crease'], clip=m)
    S.stroke(S.edge(m)[0], 1, closed=True)


def _crew(S, G, n, q, col=None):
    """A T-shirt's round neck: one narrow band."""
    s, v, g = G['s'], G['view'], G['face']
    c = col or dk(s['top'], 1.22)
    if v == 'front':
        p = [(-n - .004, .515), (-n - .004, .515), (-n * .62, .496), (0, .486), (n * .62, .496), (n + .004, .515), (n + .004, .515), (n + .020, .503), (n + .020, .503), (n * .70, .480), (0, .468), (-n * .70, .480), (-n - .020, .503), (-n - .020, .503)]
    elif v == 'back':
        p = [(-n - .002, .519), (-n - .002, .519), (0, .511), (n + .002, .519), (n + .002, .519), (n + .018, .503), (n + .018, .503), (0, .492), (-n - .018, .503), (-n - .018, .503)]
    else:
        p = np.array([(.066, .492), (.066, .492), (.020, .503), (-.040, .518), (-.064, .526), (-.064, .526), (-.080, .504), (-.080, .504), (-.036, .497), (.018, .484), (.060, .470), (.076, .466), (.076, .466), (.078, .482)]) * [q * g, 1]
    G['stand'] = S.poly(FL.body(G, curve(p)))
    S.shape(G['stand'], c, .9)
    G['stand'] = FL.cv2.dilate(G['stand'], np.ones((2 * int(S.lw) + 1,) * 2, np.uint8))      # the shoulder's line never runs over it


# ------------------------------------------------------------------------------------------------ Thor: V2's armour
def _discs(top, bot):
    return [(y, r) for y, r in zip(np.linspace(top, bot, 3), (.0265, .0235, .0205))]


def dd_armour(s, n):
    """The kit's armour with V2's three pairs of discs, the ridge and dark plates at the shoulders."""
    m, top, gd = s['metal'], s['top'], s['guard']
    D = [d for d in W.armour(s, n)]
    skin = [d for d in D[:3]]                               # the bare neck and its line
    back = [d for d in D if d.get('back')]
    plate = [(n + .026, .479), (n + .026, .479), (n + .044, .464), (.122, .440), (.156, .405), (.36, .395), (.36, .395), (.36, .479), (.36, .479)]
    F = [dict(p=q, c=gd, w=1) for q in (plate, mir(plate))]
    r0 = [(-.017, .438), (-.017, .438), (-.020, .30), (-.013, .10), (-.013, .10), (.013, .10), (.013, .10), (.020, .30), (.017, .438), (.017, .438)]
    F.append(dict(p=r0, c=dk(top, 1.28), w=.85))
    F += [dict(p=q, closed=0, w=.8) for q in ([(.020, .345), (.080, .325), (.150, .335)], mir([(.020, .345), (.080, .325), (.150, .335)]), [(.018, .235), (.075, .215), (.145, .225)], mir([(.018, .235), (.075, .215), (.145, .225)]))]
    for (y, r), x in zip(_discs(.383, .172), (.092, .084, .076)):
        for sg in (-1, 1):
            F += [dict(p=circ(sg * x, y, r), c=m, w=1, raw=1), dict(p=circ(sg * x, y, r * .55), c=dk(m, .80), w=.6, raw=1)]
    F += [dict(d, c=s['belt']) for d in D if d.get('c') == (74, 56, 46) and not d.get('back')]
    F.append(dict(p=dbl((-.030, .092), (.030, .092), (.036, .061), (.030, .030), (-.030, .030), (-.036, .061)), c=m, w=1))
    F.append(dict(p=circ(0, .061, .013), c=dk(m, .80), w=.6, raw=1))
    return skin + F + back


def _side_dd_armour(S, G, m):
    s, g = G['s'], G['face']
    f = lambda y: FL._w(G, y)[1]
    at = lambda p: FL.body(G, np.array(p, float) * [g, 1])
    nk = curve([(-.14, .487), (-.02, .484), (.040, .468), (f(.44) + .03, .430)], False)
    S.fill(m & S.poly(at(np.vstack([nk, [(.3, .60), (-.3, .60)]]))), B.face_of(s).P['col']['shade'])
    S.line(at(nk), 1, clip=m)
    ys = np.linspace(.095, .432, 12)                        # the ridge down the front, edge on
    rd = [(f(min(y, .45)) - .010, y) for y in ys]
    S.fill(m & S.poly(at(rd + [(f(min(y, .45)) + .03, y) for y in ys[::-1]])), dk(s['top'], 1.28))
    S.line(at(rd), .8, clip=m)
    for y0 in (.335, .225):
        S.line(at(curve([(f(y0) - .010, y0), (f(y0) - .055, y0 - .012), (f(y0) - .120, y0 + .004)], False)), .8, clip=m)
    for y, r in _discs(.383, .172):
        for q, c, w in ((r, s['metal'], .9), (r * .55, dk(s['metal'], .80), .6)):
            S.shape(S.poly(at([(f(y) - .036 + q * .50 * math.cos(t), y + q * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 33)[:-1]])), c, w, clip=m)
    S.shape(S.poly(at([(-.36, .085), (.36, .085), (.36, .038), (-.36, .038)])), s['belt'], .9, clip=m)
    S.shape(S.poly(at([(f(.06) - .022, .092), (f(.06) + .02, .092), (f(.06) + .02, .030), (f(.06) - .022, .030)])), s['metal'], .9, clip=m)
    S.stroke(S.edge(m)[0], 1, closed=True)
    FL._cape(S, G)


# ------------------------------------------------------------------------------------------------ Sam Wilson: the suit
STRIPE = (.205, BELT[0])                                    # the stripes' top and foot


def dd_cap(s, n):
    top = s['top']
    a, b = STRIPE[0], BELT[1] - .02
    D = [dict(p=dbl((-.36, a), (.36, a), (.36, b), (-.36, b)), c=WHITE, w=1, lap=1)]
    e = lambda u, y: (u * (.186 + .012 * np.clip((.10 - y) / .15, 0, 1)), y)
    U = np.linspace(-1, 1, 10)
    ys = np.linspace(a, b, 5)
    for i in range(0, 9, 2):
        l, r = [e(U[i] - (i == 0) * .8, y) for y in ys], [e(U[i + 1] + (i == 8) * .8, y) for y in ys]
        D.append(dict(p=l + r[::-1], c=RED, w=.7, raw=1, lap=1))
    red = [(n + .030, .52), (n + .030, .52), (n + .034, .470), (.098, .400), (.128, .318), (.128, .318), (.36, .300), (.36, .300), (.36, .52), (.36, .52)]
    D += [dict(p=q, c=RED, w=1) for q in (red, mir(red))]
    D.append(dict(p=star(0, .328, .070), c=WHITE, w=1, raw=1))
    D += belt(s['belt'], s['metal'], 0)
    rb = [(n + .030, .52), (n + .030, .52), (n + .040, .470), (.105, .400), (.132, .330), (.132, .330), (.36, .312), (.36, .312), (.36, .52), (.36, .52)]
    D += [dict(p=q, c=RED, w=1, back=1) for q in (rb, mir(rb))] + [dict(p=[(0, .47), (0, .20), (0, BELT[0])], closed=0, w=.8, back=1)] + belt(s['belt'], s['metal'], 1)
    return D


def _suit_neck(S, G, n, q):
    """The suit's low stand collar, close round the neck."""
    v, g = G['view'], G['face']
    if G['side']:
        p = np.array([(.066, .464), (.066, .464), (.070, .496), (.066, .518), (.066, .518), (0, .526), (-.070, .536), (-.070, .536), (-.082, .505), (-.088, .478), (-.088, .478), (-.01, .462)]) * [q * g, 1]
    else:
        a, b, d = n * 1.20, n * 1.08, -.014 if v == 'front' else .004
        p = [(-a, .478), (-a, .478), (-b, .526), (-b, .526), (0, .526 + d), (b, .526), (b, .526), (a, .478), (a, .478), (0, .466 + d)]
    G['stand'] = S.poly(FL.body(G, curve(p)))
    S.shape(G['stand'], dk(G['s']['top'], 1.14))
    if v == 'front':
        S.line(FL.body(G, [(0, .509), (0, .452)]), .8)
    G['stand'] = FL.cv2.dilate(G['stand'], np.ones((int(S.lw) | 1,) * 2, np.uint8))


def _side_cap(S, G, m):
    s, g = G['s'], G['face']
    f, b = (lambda y: FL._w(G, y)[1]), (lambda y: FL._w(G, y)[2])
    at = lambda p: FL.body(G, np.array(p, float) * [g, 1])
    ys = np.linspace(STRIPE[0], .02, 7)
    low = [(x, y) for y in (-.03, -.12) for x in (0,)]
    fx = lambda u, y: u * f(max(y, .02)) + (0 if y > .02 else .008 * u)
    yy = np.r_[ys, -.02, BELT[1]]
    st = lambda u0, u1: S.poly(FL._seated_skirt(G, P := np.array([(fx(u0, y) * g, y) for y in yy] + [(fx(u1, y) * g, y) for y in yy[::-1]]), FL.body(G, P)))
    S.fill(m & st(-.02, 1.4), WHITE)
    for u0, u1 in ((.95, 1.4), (.55, .78), (-.02, .27)):
        S.shape(st(u0, u1), RED, .7, clip=m)
    S.line(at([(-.02 * f(STRIPE[0]), STRIPE[0]), (f(STRIPE[0]) + .03, STRIPE[0])]), 1, clip=m)
    q = [(-b(.45) - .05, .53), (f(.45) + .04, .53), (f(.45) - .030, .455), (f(.40) - .052, .405), (f(.33) - .080, .330), (f(.33) - .080, .330), (-b(.33) + .030, .318), (-b(.33) + .030, .318), (-b(.40) - .05, .40)]
    S.shape(S.poly(at(curve(dbl(q[0], q[1]) + q[2:]))), RED, 1, clip=m)
    S.shape(S.poly(at(star(f(.332) - .014, .332, .062, .30))), WHITE, .9, clip=m)
    side_belt(S, G, m, at, s['belt'], s['metal'])
    S.stroke(S.edge(m)[0], 1, closed=True)


def _cap_arm(S, G, sd, Sh, path, rr, t, m):
    """The end of the sleeve: a red band at the wrist."""
    k = G['k']
    E, Wr = G['el' + sd], G['wr' + sd]
    d = B.unit(Wr - E)
    S.shape(S.tube([Wr - d * .040 * k, Wr + d * .002 * k], np.array([.0475, .0460]) * k * (.3 + .7 * G['s']['limb']), start=False), RED, .9)


# ------------------------------------------------------------------------------------------------ things held
def hammer(S, G, sd, how):
    """Mjolnir gripped in the fist, along the line of the forearm (hanging: head down; pointing: head first; raised: aloft). Real size."""
    k = how.get('scale', 1.12)
    h, w = G['hand' + sd], G['wr' + sd]
    u = B.unit(h - G['el' + sd])
    if 'aim' in how:                                        # which way the head points, degrees: 0 up, 90 to the right of the picture
        a = math.radians(how['aim'])
        u = np.array([math.sin(a), math.cos(a)])
    a = math.radians(how.get('turn', 0)) * G['face']
    u = np.array([u[0] * math.cos(a) - u[1] * math.sin(a), u[0] * math.sin(a) + u[1] * math.cos(a)])
    v = np.array([-u[1], u[0]])
    at = lambda q: h + (np.array(q, float) @ np.stack([v, u])) * k
    pom = at([(0, -.088)])[0]
    dn = B.unit(np.array([0, -1.]) * .8 - u * .6)           # the wrist strap hangs from the pommel
    n = np.array([-dn[1], dn[0]])
    lp = curve([pom, pom + dn * .055 * k + n * .026 * k, pom + dn * .115 * k + n * .010 * k, pom + dn * .118 * k - n * .010 * k, pom + dn * .055 * k - n * .022 * k])
    L = S.pt(lp)
    S.stroke(L, .014 * S.px * k / S.lw + 2.2, closed=True)
    S.stroke(L, .014 * S.px * k / S.lw, LEATHER_D, closed=True)
    S.shape(S.poly(at(dbl((-.0165, -.085), (.0165, -.085), (.0165, .135), (-.0165, .135)))), LEATHER, soft=.6 * S.ss)
    for y in np.arange(-.066, .118, .030):                  # the silver strip wound round it
        S.line(at([(-.0155, y - .009), (.0155, y + .009)]), 2.2, SILVER)
    S.shape(S.poly(at(dbl((-.021, -.100), (.021, -.100), (.021, -.078), (-.021, -.078)))), STEEL, .9, soft=.6 * S.ss)
    S.shape(S.poly(at(dbl((-.024, .112), (.024, .112), (.024, .136), (-.024, .136)))), STEEL_D, .9, soft=.6 * S.ss)
    y0, y1, x1, c = .132, .252, .108, .016                  # the head: a block, its long edges bevelled, a groove near each end
    S.shape(S.poly(at(dbl((-x1, y0 + c), (-x1 + c, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1 - c), (x1 - c, y1), (-x1 + c, y1), (-x1, y1 - c)))), STEEL, soft=.7 * S.ss)
    for sg in (-1, 1):
        S.shape(S.poly(at(dbl((sg * x1, y0 + c), (sg * (x1 - c), y0), (sg * (x1 - .030), y0), (sg * (x1 - .030), y1), (sg * (x1 - c), y1), (sg * x1, y1 - c)))), STEEL_D, .9, soft=.7 * S.ss)
    for y in (y0 + .022, y1 - .022):
        S.line(at([(-x1 + .030, y), (x1 - .030, y)]), .8)
    G.setdefault('props', {})[sd] = dict(kind='hammer', head=at([(0, (y0 + y1) / 2)])[0], pommel=pom)


def shield(S, G, sd, how):
    """The shield strapped to the forearm: full face when it is on our side or held across him, narrow when it hangs at his side facing out; its plain back from behind it."""
    k, r = G['k'], .38 * how.get('scale', 1.)
    E, H = G['el' + sd], G['hand' + sd]
    c = E + (H - E) * how.get('along', .72)
    mid, ax, _ = FL._on(G, .25)
    back = False
    if G['side']:
        sq = 1.
        back = sd != G['near']
    else:
        x = abs((H - mid) @ ax) / k                         # his hand in front of him, or out beside him
        low = np.clip((G['sh' + sd][1] - H[1]) / k / .45, 0, 1)
        sq = .40 + .60 * float(1 - np.clip((x - .10) / .14, 0, 1) * low)
        if G['view'] == 'back':
            sq, back = .40 + .60 * float(1 - low), False
    sq = how['sq'] if how.get('sq') is not None else sq
    back = how.get('back', back)
    if not G['side'] and H[1] < G['sh' + sd][1]:            # held across him it stays under his chin
        c[1] = min(c[1], FL._on(G, B.COLLAR)[0][1] + .035 * k - r)
    tilt = math.radians(how.get('tilt', 0))
    out = np.sign((G['sh' + sd] - mid) @ ax) if not G['side'] else 0
    c = c + np.array([out * .035 * (1 - sq), .01]) * k
    R = lambda q: c + np.array(q, float) @ np.array([[math.cos(tilt), math.sin(tilt)], [-math.sin(tilt), math.cos(tilt)]])
    el = lambda rad, dx=0.: S.poly(R([(sq * rad * math.cos(t) + dx, rad * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 73)[:-1]]))
    if back:
        S.shape(el(r), STEEL_D)
        S.shape(el(r * .90), STEEL, .7)
        for y in (-.07, .07):
            S.shape(S.poly(R(dbl((-.13 * sq, y - .016), (.13 * sq, y - .016), (.13 * sq, y + .016), (-.13 * sq, y + .016)))), LEATHER, .85)
    else:
        th = out * .030 * (1 - sq)                          # turned from us, the dish bulges the way it faces
        if sq < .9:
            S.shape(el(r), dk(RED, .72))
        for rad, col, w in ((1., RED, 1), (.79, SILVER, .8), (.605, RED, .8), (.41, BLUE, .8)):
            S.shape(el(r * rad * (1 if sq > .9 else .985), th * (1 - rad * .3) * k), col, w)
        S.shape(S.poly(R([(x + th * .88 * k, y) for x, y in star(0, 0, r * .385, sq)])), WHITE, .9, soft=.7 * S.ss)
    G.setdefault('props', {})[sd] = dict(kind='shield', c=c, r=r, sq=sq)


# ------------------------------------------------------------------------------------------------ the three
B.WEAR.setdefault('dd_tee', dict(hem=BELT[1], grow=.016, sleeve=.5, vneck=0))
B.WEAR.setdefault('dd_cap', dict(hem=BELT[1], grow=.018, sleeve=1., vneck=0))
W.DESIGN.update(dd_tee=tee, dd_armour=dd_armour, dd_cap=dd_cap)
FL.GARB.update(dd_tee=dict(side=_side_tee, collar=_crew), dd_armour=dict(side=_side_dd_armour), dd_cap=dict(side=_side_cap, collar=_suit_neck, arm=_cap_arm))
FL.HELD.update(hammer=hammer, shield=shield)
_M = dict(B.MAN, torso='m2', style='none', skin=B.SK, hair=(40, 34, 32), brow=(40, 34, 32))
PEOPLE = dict(
    dd_steve=dict(_M, face='evans', unit=.00089, size=1.015, long=1.25, wide=1.27, waist=1.07, hips=1.06, limb=1.13, shx=.172, deep=1.10, thigh=.376, shin=.376, uarm=.315, farm=.276, neck=74, wear='dd_tee', short=.66, seam=.135,
                  top=(48, 49, 56), crease=(24, 20, 22), legs=(84, 66, 50), belt=(58, 42, 34), metal=(180, 184, 190), shoe=(44, 34, 30), held=dict(R=dict(kind='hammer'))),
    dd_thor=dict(B.CAST['thor'], design='dd_armour', guard=(66, 70, 80), belt=(42, 38, 40)),
    dd_samw=dict(_M, face='mackie', unit=.00093, size=.99, long=1.25, wide=1.25, waist=1.07, hips=1.05, limb=1.10, shx=.172, deep=1.10, thigh=.376, shin=.376, uarm=.315, farm=.276, neck=72, wear='dd_cap', guard=RED,
                 top=(46, 60, 104), legs=(40, 50, 84), belt=(92, 60, 42), metal=(200, 202, 206), shoe=(104, 40, 42), held=dict(L=dict(kind='shield'))),
)
B.CAST.update(PEOPLE)
