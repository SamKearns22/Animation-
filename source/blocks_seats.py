"""MAP  blocks_seats: what the flat people sit on and at (body kit stage 6, part 1; Sam, 23 Dec). Flat drawings, one colour a shape, the people's own thin line. Side on and facing us.

  at_seat(who, kind, view, arms=None, **k) ... everything for one person at one seat: dict(f=the frame, view, kind, seat=its measures). kind: 'chair', 'bench', 'desk', 'car'
  draw(S, who, sc, others=()) ................ the lot in the right order: what is behind, the person, what is in front of them, the hands on top
  bench, desk, car ........................... the pieces themselves, in metres; a car has its near side (the driver's, on the right as in Britain: view 'right') and its front

A bench or car is one real size, so a child's feet hang off a bench. A chair or desk fits the person (h= to fix one size for everybody in a room).
"""
import math

import cv2
import numpy as np

import blocks_body as B
import blocks_flat as FL
import blocks_poses as PO
from blocks_body import dk

WOOD, IRON, STEEL = (150, 104, 66), (62, 66, 70), (150, 154, 158)


def _q(S, x, face, y0):
    """Boxes and shapes in the picture round x, y up from the floor, ahead of him positive."""
    P = lambda pts: S.poly(np.array([(x + face * a, y0 + b) for a, b in pts], float))
    return P, lambda a, b, c, d: P([(a, c), (b, c), (b, d), (a, d)])


def bench(S, x, h, face=1, front=False, col=WOOD, wide=1.5, floor=0., slats=3):
    """A park bench: wooden slats on two iron ends."""
    P, box = _q(S, x, face, floor)
    if front:
        w = wide / 2
        for s in (-1, 1):
            S.shape(box(s * (w - .10) - .022, s * (w - .10) + .022, 0, h + .44), IRON)
        for i in range(slats):
            y = h + .16 + i * .105
            S.shape(box(-w, w, y, y + .080), col)
        for s in (-1, 1):
            S.shape(box(s * (w - .10) - .026, s * (w - .10) + .026, 0, h - .05), IRON)
        S.shape(box(-w, w, h - .055, h - .008), col)
        S.shape(box(-w, w, h - .008, h + .034), dk(col, 1.10))
        return
    c = lambda p: P(FL._curve(p, True))
    S.shape(P([(-.300, h + .46), (-.262, h + .47), (-.196, h - .02), (.235, h - .02), (.262, 0), (.222, 0), (.198, h - .075), (-.190, h - .075), (-.272, 0), (-.312, 0), (-.238, h - .02)]), IRON)
    for i in range(slats):
        y = h + .15 + i * .105
        a = -.186 - .064 * (y - h) / .46
        S.shape(P([(a + .010, y), (a + .036, y + .002), (a + .010, y + .082), (a - .016, y + .080)]), col)
    for i in range(4):
        S.shape(box(-.190 + i * .112, -.190 + i * .112 + .098, h - .030, h), col)


def bench_arm(S, x, h, face=1, floor=0.):
    """The iron arm of its near end, in front of whoever sits there."""
    P, box = _q(S, x, face, floor)
    S.shape(P([(-.27, h + .235), (.20, h + .235), (.245, h + .205), (.238, h - .04), (.205, h - .04), (.208, h + .195), (-.262, h + .200)]), IRON)


def desk(S, x, h, face=1, front=False, col=(168, 122, 80), wide=1.30, deep=.62, near=.20, floor=0., open_=False):
    """An office desk. Front on: its top seen a little from above, a panel down to the floor (open_: only legs, so theirs show). Side on: the end of it, a slab on two legs."""
    P, box = _q(S, x, face, floor)
    if front:
        w, t = wide / 2, FL.TIP
        z0, z1 = near, near + deep
        a, b = h - t * z0, h - t * z1
        fl = -t * (z1 - .03)
        if open_:
            for s in (-1, 1):
                S.shape(box(s * (w - .05) - .025, s * (w - .05) + .025, fl, b - .02), dk(col, .84))
        else:
            S.shape(box(-w + .03, w - .03, fl, b - .02), dk(col, .88))
            for s in (-1, 1):
                S.line(np.array([(x + s * (w - .16), floor + fl + .06), (x + s * (w - .16), floor + b - .10), (x, floor + b - .10)]), .7)
                S.line(np.array([(x + s * (w - .16), floor + fl + .06), (x, floor + fl + .06)]), .7)
        S.shape(P([(-w * .94, a), (w * .94, a), (w, b), (-w, b)]), dk(col, 1.10))
        S.shape(box(-w, w, b - .035, b), col)
        return
    S.shape(box(near + .12, near + .16, 0, h - .03), dk(col, .84))
    S.shape(box(near + deep - .07, near + deep - .03, 0, h - .03), dk(col, .84))
    S.shape(box(near, near + deep, h - .035, h), col)


def monitor(S, x, y, face=1, front=False, floor=0.):
    """A flat screen on a stand: its back when somebody faces us over a desk."""
    P, box = _q(S, x, face, floor)
    c = (70, 74, 82)
    if front:
        S.shape(box(-.03, .03, y, y + .10), dk(c, .8))
        S.shape(box(-.11, .11, y - .012, y + .008), dk(c, .8))
        S.shape(box(-.24, .24, y + .09, y + .38), c, soft=2. * S.ss)
    else:
        S.shape(box(-.08, .08, y, y + .014), dk(c, .8))
        S.shape(box(-.012, .012, y, y + .24), dk(c, .8))
        S.shape(P([(-.030, y + .08), (-.012, y + .08), (.012, y + .40), (-.006, y + .40)]), c)


# ------------------------------------------------------------------------------------------------ a car: a plain hatchback, 4.0 m long, 1.48 m high. x is where the driver's hips are
SEAT_CAR = .33                                                   # the seat's height above the road
GLASS, DARK = (176, 198, 204), (74, 80, 88)


def _arch(c, r, a0=0., a1=180., n=25):
    return [(c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a))) for a in np.linspace(a0, a1, n)]


def _paint(S, m, holes, col):
    """Painted metal with its windows open: what is behind them stays."""
    was = S.im.copy()
    S.shape(m, col)
    S.im[holes > 0] = was[holes > 0]
    for e in S.edge(holes):
        S.stroke(e, 1, closed=True)


def _smooth(p, n=8):
    """Straight runs with rounded corners: each corner (x, y, radius)."""
    out, p = [], [tuple(q) + (0.,) * (3 - len(q)) for q in p]
    for i, (x, y, r) in enumerate(p):
        c = np.array([x, y])
        if not r:
            out.append(c)
            continue
        a, b = np.array(p[i - 1][:2]) - c, np.array(p[(i + 1) % len(p)][:2]) - c
        la, lb = np.linalg.norm(a), np.linalg.norm(b)
        A, B_ = c + a / la * min(r, la * .49), c + b / lb * min(r, lb * .49)
        out += [(1 - u) ** 2 * A + 2 * u * (1 - u) * c + u * u * B_ for u in np.linspace(0, 1, n)]
    return np.array(out)


BODY = [(-1.98, .36, .06), (-1.97, .78, .10), (-1.90, .96, .08), (-1.62, 1.44, .16), (-1.18, 1.545, .30), (-.10, 1.555, .40), (.50, 1.42, .30), (1.06, .96, .14), (1.70, .84, .30), (1.98, .66, .16), (2.02, .36, .06)]
WINDOW = [(-.50, 1.465, .07), (.10, 1.465, .10), (.45, 1.365, .10), (.90, .935, .05), (-.50, .935, .05)]      # the driver's
REAR = [(-1.60, 1.00, .08), (-1.38, 1.385, .10), (-1.14, 1.445, .10), (-.62, 1.465, .06), (-.62, .935, .05), (-1.56, .935, .05)]
WHEELS = ((-1.26, .31), (1.30, .31))


def car_back(S, x, face=1, front=False, col=(70, 112, 150), floor=0.):
    """What is behind the driver: the inside of the car and the seat."""
    P, box = _q(S, x, face, floor)
    if not front:
        S.fill(P(_smooth([(a - (.0 if a < 0 else 0), b, r) for a, b, r in BODY])), GLASS)
        S.shape(P(_smooth([(-.26, .40, .04), (-.44, 1.06, .06), (-.43, 1.30, .05), (-.29, 1.31, .05), (-.25, 1.08, .06), (-.10, .40, .04)])), DARK)      # his seat and head rest
        S.shape(P(_smooth([(-1.36, .60, .04), (-1.44, 1.08, .06), (-1.28, 1.10, .05), (-1.18, .60, .04)])), dk(DARK, .9))
        return
    S.fill(P(_smooth(F_ROOF)), GLASS)
    for c in (0., F_OTHER):
        S.shape(P(_smooth([(c - .23, .70, .04), (c - .24, 1.10, .10), (c - .13, 1.14, .04), (c - .12, 1.36, .05), (c + .12, 1.36, .05), (c + .13, 1.14, .04), (c + .24, 1.10, .10), (c + .23, .70, .04)])), DARK)


F_OTHER = .74                                                    # facing us: the passenger's place is to our right of the driver (his left)
F_MID = F_OTHER / 2
F_ROOF = [(F_MID - .78, .86, .02), (F_MID - .60, 1.46, .12), (F_MID - .30, 1.54, .20), (F_MID + .30, 1.54, .20), (F_MID + .60, 1.46, .12), (F_MID + .78, .86, .02)]


def wheel(S, G):
    """The steering wheel, nearly upright facing the driver (guides/satire.md): a ring front on, a thin leaning oval from the side."""
    k = .95
    c = G['wheel']
    t = np.linspace(0, 2 * np.pi, 49)[:-1]
    if G['side']:
        a = math.radians(24)
        ring = lambda r, w: [c + np.array([G['face'] * (w * math.cos(u) - r * math.sin(u) * math.sin(a)), r * math.sin(u) * math.cos(a)]) for u in t]
        S.shape(S.tube([c + np.array([G['face'] * .30, -.12]), c], np.array([.016, .016]), start=False), dk(DARK, .7))
        S.shape(S.poly(np.array(ring(.185 * k, .017))), (44, 46, 52))
        return
    ring = lambda r: np.array([c + r * np.array([math.cos(u), .90 * math.sin(u)]) for u in t])
    o, i = S.poly(ring(.188 * k)), S.poly(ring(.154 * k))
    S.shape(S.poly(np.array([c + p for p in ([-.16, .030], [.16, .030], [.16, -.010], [.05, -.045], [-.05, -.045], [-.16, -.010])])), (60, 62, 68), .8)
    ink = (44, 46, 52)
    S.fill(o & ~i, ink)
    for r in (.188, .154):
        S.stroke(S.pt(ring(r * k)), 1, closed=True)


def car_front(S, x, face=1, front=False, col=(70, 112, 150), floor=0., plate=True, roll=0.):
    """The body of the car over whoever is in it: painted metal with the windows left open. roll: how far its wheels have turned (radians: metres driven / .31)."""
    P, box = _q(S, x, face, floor)
    if not front:
        m = P(_smooth(BODY))
        _paint(S, m, P(_smooth(WINDOW)) | P(_smooth(REAR)), col)
        S.shape(P([(-1.62, .27), (1.68, .27), (1.68, .375), (-1.62, .375)]), dk(DARK, .55), .9)
        for c, r in WHEELS:
            S.shape(m & P(_arch((c, .31), .375, -20, 200)), dk(DARK, .55))
        ln = lambda p, w=.8: S.line(np.array([(x + face * a, floor + b) for a, b in p]), w)
        ln(_smooth([(-.555, 1.48), (-.555, .52, .05), (-.52, .40, .04), (.80, .40, .06), (.955, .60, .10), (.945, .935)]))      # the driver's door
        ln([(-1.84, .80), (1.55, .74)], .6)
        for a in (-.44,):
            S.shape(P(_smooth([(a, .855, .012), (a + .15, .855, .012), (a + .15, .885, .012), (a, .885, .012)])), dk(col, .72), .8)
        S.shape(P(_smooth([(.74, .935, .02), (.92, .935, .03), (.94, 1.030, .03), (.76, 1.040, .03)])), dk(col, .86))
        S.shape(P(_smooth([(1.72, .70, .03), (1.965, .60, .03), (1.93, .72, .05), (1.70, .80, .03)])), (238, 236, 214), .9)
        S.shape(P(_smooth([(-1.965, .72, .02), (-1.86, .72, .02), (-1.84, .92, .03), (-1.925, .92, .03)])), (178, 46, 44), .9)
        S.shape(P(_smooth([(-2.02, .36, .03), (-2.02, .50, .04), (-1.70, .50, .02), (-1.66, .36, .02)])), dk(col, .80), .9)
        S.shape(P(_smooth([(2.05, .34, .03), (2.05, .49, .05), (1.72, .49, .02), (1.68, .34, .02)])), dk(col, .80), .9)
        for c, r in WHEELS:
            S.shape(P(_arch((c, .31), r, 0, 360)[:-1]), (48, 48, 52))
            S.shape(P(_arch((c, .31), .200, 0, 360)[:-1]), (178, 182, 186), .9)
            for i in range(5):
                a = math.radians(90 + 72 * i) - roll
                S.shape(S.tube(np.array([(x + face * (c + .05 * math.cos(a)), floor + .31 + .05 * math.sin(a)), (x + face * (c + .165 * math.cos(a)), floor + .31 + .165 * math.sin(a))]), np.array([.020, .026])), (120, 124, 130), .7)
            S.shape(P(_arch((c, .31), .040, 0, 360)[:-1]), (150, 154, 160), .8)
        return
    M = F_MID
    X = lambda p: [(M + q[0],) + tuple(q[1:]) for q in p]
    sym = lambda p: X([(-q[0],) + tuple(q[1:]) for q in p] + list(reversed(p)))
    for s in (-1, 1):
        S.shape(P(_smooth(X([(s * .62, 0, .03), (s * .62, .40), (s * .84, .40), (s * .84, 0, .04)]))), (48, 48, 52))
    body = P(_smooth(sym([(.40, .24, .04), (.86, .26, .06), (.90, .62, .10), (.86, .88, .10), (.64, 1.47, .10), (.32, 1.555, .22)])))
    _paint(S, body, P(_smooth(sym([(.40, .900, .03), (.755, .900, .06), (.575, 1.435, .09), (.28, 1.480, .20)]))), col)
    ln = lambda p, w=.8: S.line(np.array([(x + face * a, floor + b) for a, b in p]), w)
    for s in (-1, 1):
        ln(_smooth(X([(s * .72, .885), (s * .66, .74, .1), (s * .60, .62)])))                # the bonnet's edges
        S.shape(P(_smooth(X([(s * .54, .56, .04), (s * .84, .60, .04), (s * .86, .74, .06), (s * .62, .69, .05)]))), (238, 236, 214), .9)
        S.shape(P(_smooth(X([(s * .84, .92, .03), (s * 1.02, .91, .05), (s * 1.02, 1.05, .05), (s * .85, 1.05, .04)]))), dk(col, .86), .9)
    S.shape(P(_smooth(X([(-.46, .55, .04), (.46, .55, .04), (.44, .67, .05), (-.44, .67, .05)]))), (52, 54, 60), .9)
    for y in (.59, .63):
        ln(X([(-.44, y), (.44, y)]), .6)
    S.shape(P(_smooth(X([(-.88, .26, .05), (.88, .26, .05), (.89, .46, .06), (-.89, .46, .06)]))), dk(col, .84), .9)
    if plate:
        S.shape(P(_smooth(X([(-.24, .33, .02), (.24, .33, .02), (.24, .43, .02), (-.24, .43, .02)]))), (240, 240, 236), .9)


# ------------------------------------------------------------------------------------------------ somebody at one of them
def at_seat(who, kind='chair', view='right', arms=None, h=None, x=0., **k):
    """The frame of `who` sat at one seat, and the measures the drawing needs."""
    s = B.CAST[who]
    if kind == 'bench':
        h = .43 if h is None else h
    if kind == 'car':
        h = h or SEAT_CAR + .055 + .5 * max(0., .985 - s['size'])           # the seat is set so that he sees over the wheel
        f = PO.sit(who, h, lean=-8, feet=.24, head=(3, 0, 0))
        f['floor'] = h - .28                                        # he sits low, his feet out in front on the car's floor
    else:
        f = PO.sit(who, h, **{'lean': 5 if kind == 'desk' else 0, **{q: v for q, v in k.items() if q in ('lean', 'slump', 'knees', 'feet', 'tuck', 'head')}})
    f['root'] = f['root'] + [x, 0, 0] if view in ('front', 'back') else f['root'] + [0, 0, x]
    f['arms'] = arms or dict(desk='desk', car='wheel').get(kind, f['arms'])
    J = B.joints(who, f)
    if kind == 'desk':                                             # the top just over the knees and at the elbows: whichever is higher
        top = max(J['knL'][1] + .105 * s['size'] * (.35 + .65 * s['limb']) + .045, J['elL'][1] - .02, .55 * s['size'] + .10)
        near = FL._w(dict(s=s, J=J, k=J['k']), .12)[1] * J['k'] + .055 + (J['at'](.12)[2] - J['P'][2])
        f['at'] = dict(desk=(top, near + .16, .115))
        k.update(top=top, near=near)
    f = PO.turn(f, view)
    return dict(f=f, who=who, view=view, kind=kind, h=f['seat'], opt=k)


def draw(S, sc, G=None, col=None):
    """Seat, person and whatever is in front of them. G: their drawing if it is already worked out (a move)."""
    who, kind, v = sc['who'], sc['kind'], sc['view']
    G = G or FL.track(who, [sc['f']], view=v)[0]
    c = {} if col is None else dict(col=col)
    front = v in ('front', 'back')
    x, h, g = G['J']['P'][0], sc['h'], G['face']
    opt = {q: b for q, b in sc['opt'].items() if q in ('wide', 'deep', 'open_', 'slats')}
    if kind == 'bench':
        bench(S, sc.get('x', x + (0 if front else .035 * g)), h, g, front, **c, **opt)
    elif kind == 'car':
        car_back(S, x, g, front, **c)
        y = G['sp'][int(np.argmin(abs(B.YS - .30)))][1]
        G['wheel'] = np.array([x + g * .49, 1.00]) if not front else np.array([x, .935])
        r = B.hand_r(G['s']) * G['k']
        k = .95
        for sd in 'LR':
            o = 1 if G['sh' + sd][0] > x else -1
            t = G['wheel'] + (np.array([o * .165 * k, .040]) if not front else np.array([o * .170 * k, .035])) * [0 if not front else 1, 1]
            if not front:
                t = G['wheel'] + np.array([-g * .030, .050 if sd == G['near'] else .075])
            A, l1 = G['sh' + sd], G['s']['uarm'] * G['k']                # elbows down and a little out
            l2 = G['s']['farm'] * G['k'] + .72 * r
            if front:
                l1, l2 = l1 * .62, l2 * .62                             # both reach at us
            d = t - A
            if np.linalg.norm(d) > (l1 + l2) * .995:
                l1, l2 = (q * np.linalg.norm(d) / (l1 + l2) * 1.01 for q in (l1, l2))
            G['el' + sd], G['hand' + sd] = A + PO._two(d, l1, l2, np.array([o * .8 if front else -.1 * g, -1.])), t
            G['wr' + sd] = t - B.unit(t - G['el' + sd]) * r * .72
        G['before_arms'] = wheel
    else:
        FL.chair(S, **FL.seat_of(G), **(c if kind == 'chair' else {}))
    if kind == 'desk':
        o = sc['opt']
        G['before_arms'] = lambda S_, G_: desk(S_, x, o['top'], g, front, near=o['near'] if not front else o['near'], **c, **opt)
    was = S.im.copy() if kind == 'car' else None
    FL.person(S, G)
    if kind == 'car':                                              # his legs are inside: nothing of them under the car
        y = int(S.pt((0., .36))[1])
        S.im[max(y, 0):] = was[max(y, 0):]
    if kind == 'bench' and not front:
        bench_arm(S, x + .035 * g, h, g) if sc['opt'].get('arm', False) else None
    if kind == 'car':
        car_front(S, x, g, front, roll=sc.get('roll', 0.), **c)
    return G
