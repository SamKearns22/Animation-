"""MAP  blocks_seats: what the flat people sit on and at (body kit stage 6, part 1; Sam, 23 Dec). Flat drawings, one colour a shape, the people's own thin line. Side on and facing us.

  at_seat(who, kind, view, arms=None, **k) ... everything for one person at one seat: dict(f=the frame, view, kind, seat=its measures). kind: 'chair', 'bench', 'desk', 'car'
  draw(S, who, sc, others=()) ................ the lot in the right order: what is behind, the person, what is in front of them, the hands on top
  bench, desk, car ........................... the pieces themselves, in metres; a car has its near side (the driver's, on the right as in Britain: view 'right') and its front

  seat(S, x, h, kind, ...) ................... a sofa, an armchair, an office chair, a bar stool, a throne, from any side (Sam, 2 Jan): `sits: 0.44 on a sofa`. SEATS: each one's measures; KINDS: the words
  rest(G, sd, o) ............................. where a forearm lies on such a seat's arm ('armrest', blocks_poses)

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


# ------------------------------------------------------------------------------------------------ seats to sit back in (Sam, 2 Jan 2027, notes/archive/laps-left-over-job.md part 10)
# Measured from references/sitting/seat-*.jpg. Metres from the middle of the seat: wide (half the seat between its arms), arm (how thick an arm is), up (the arm's top over the seat), deep (its front edge), back (how high the back stands over the seat)
SEATS = {
    'sofa': dict(wide=.80, arm=.17, up=.20, deep=.34, back=.42, thick=.17, pad=.15, h=.43, col=(126, 138, 122)),
    'armchair': dict(wide=.285, arm=.135, up=.20, deep=.34, back=.50, thick=.16, pad=.15, h=.43, col=(150, 96, 74)),
    'office chair': dict(wide=.25, arm=.045, up=.20, deep=.24, back=.58, thick=.05, pad=.07, h=.47, col=(74, 78, 86)),
    'bar stool': dict(wide=.18, arm=0., up=0., deep=.18, back=0., thick=0., pad=.05, h=.74, col=(150, 104, 66)),
    'throne': dict(wide=.30, arm=.075, up=.24, deep=.30, back=.88, thick=.07, pad=.09, h=.50, col=(140, 46, 50)),
}
GOLD, FEET = (196, 158, 78), (84, 60, 44)
KINDS = {'sofa': 'sofa', 'couch': 'sofa', 'armchair': 'armchair', 'office chair': 'office chair', 'bar stool': 'bar stool', 'stool': 'bar stool', 'throne': 'throne'}
FRONT, BACK = .345, -.195                                        # where a hand lies along an arm; the front of every back, which his shoulder blades meet (blocks_poses.sit)


def _at(x, face, front, yaw, tip, off=0.):
    """(a across, up, d ahead) -> the picture; and how near us a place is. off: how far across from whoever sits there its middle is."""
    if not front:
        return (lambda a, u, d: np.array([x + face * d, u])), lambda a, d: -a * face
    c, s_ = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    return (lambda a, u, d: np.array([x + (a + off) * c + d * s_, u - tip * (d * c - (a + off) * s_)])), lambda a, d: d * c - a * s_


END = SEATS['sofa']['wide'] * 2 / 3                              # at one end of a sofa: on its end cushion, as far from its arm as in an armchair


def rest(G, sd, o):
    """(elbow, hand) on the arm of the seat he is in, before the thickness of his own arm; None if that arm is out of his reach (the middle of a sofa). o: which side of the picture."""
    kind = G['J']['F'].get('seat_kind') or 'armchair'
    c = SEATS[kind]
    if not c['arm']:
        raise ValueError(f'a {kind} has no arms to rest a hand on')
    q = FL.seat_of(G)
    off = q.get('off', 0.)
    at, _ = _at(q['x'], q['face'], q['front'], q.get('yaw', 0.), q.get('tip', FL.LAP if q['front'] else 0.), off)
    a = (c['wide'] + c['arm'] * .42) * ((1. if G['view'] == 'front' else -1.) * o if q['front'] else q['face'] * (-1 if sd == G['near'] else 1))
    if abs(a + off) > .46:
        return None
    f = c['deep'] - .045
    return at(a, q['h'] + c['up'], f - .30), at(a, q['h'] + c['up'], f)


def seat(S, x, h, kind, face=1, front=False, part='all', yaw=0., tip=FL.LAP, col=None, empty=False, off=0.):
    """One seat, flat, seen as its sitter is. part: 'all'; 'far', all that is behind him, and 'near', the arm between him and us (side on or turned in); from behind, 'seat', all but its back, and 'back'.
    empty: nobody in it (the cushion is not pressed down). off: its middle is this far across from him (one end of a sofa, END)."""
    c = SEATS[kind]
    col = tuple(col or c['col'])
    at, near = _at(x, face, front, yaw, tip, off)
    lo, hi = dk(col, .84), dk(col, 1.10)
    W, A, F_, T = c['wide'], c['arm'], c['deep'], c['thick']
    soft = {'sofa': .030, 'armchair': .030, 'office chair': .022}.get(kind, .006) * S.px
    P = lambda q, w, r=soft, n=1.: S.shape(S.poly([at(*p) for p in q]), w, n, soft=r)      # noqa: E731
    cos_ = math.cos(math.radians(yaw)) if front else 0.

    def box(a0, a1, u0, u1, d0, d1, w, top=None, r=soft):
        """A block of it: its top, then whichever of its sides are towards us."""
        if not front:
            return P([(0, u0, d0), (0, u0, d1), (0, u1, d1), (0, u1, d0)], w, r)
        side = [((a0, d1), (a1, d1)), ((a1, d1), (a1, d0)), ((a1, d0), (a0, d0)), ((a0, d0), (a0, d1))]
        mid = near((a0 + a1) / 2, (d0 + d1) / 2)
        seen = [(p, q) for p, q in sorted(side, key=lambda e: near((e[0][0] + e[1][0]) / 2, (e[0][1] + e[1][1]) / 2))
                if near((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) - mid > .004 and abs((at(p[0], 0, p[1]) - at(q[0], 0, q[1]))[0]) > .008]
        faces = [S.poly([at(a, u1, d) for a, d in ((a0, d0), (a1, d0), (a1, d1), (a0, d1))])] + [S.poly([at(p[0], u0, p[1]), at(q[0], u0, q[1]), at(q[0], u1, q[1]), at(p[0], u1, p[1])]) for p, q in seen]
        whole = np.zeros_like(faces[0])                                  # one thing: its corners are rounded all together, so no wall shows between its sides
        for m in faces:
            whole |= m
        rim = np.zeros_like(whole)
        for e in S.edge(cv2.morphologyEx(whole, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)), r):
            cv2.fillPoly(rim, [np.round(e).astype(np.int32)], 255)
        S.shape(rim, w, 1.)
        for m, c_ in zip(faces, [top or w] + [w] * len(seen)):
            S.shape(m & rim, c_, .9, soft=.5)
    if kind == 'bar stool':
        if part in ('back', 'near'):
            return
        legs = [(a, d) for a in (-1, 1) for d in (-1, 1)] if front else [(0, -1), (0, 1)]
        for a, d in sorted(legs, key=lambda q: near(*q) if front else 0):
            P([(a * .125 - .016, h - .03, d * .125), (a * .125 + .016, h - .03, d * .125), (a * .170 + .016, 0, d * .170), (a * .170 - .016, 0, d * .170)] if front else [(0, h - .03, d * .125 - .016), (0, h - .03, d * .125 + .016), (0, 0, d * .170 + .016), (0, 0, d * .170 - .016)], lo if front and near(a, d) < 0 else col, .004 * S.px)
        y = h * .36
        for e in ((-.158, .158),):                                       # the rung his feet rest on
            P([(e[0], y - .014, .155), (e[1], y - .014, .155), (e[1], y + .014, .155), (e[0], y + .014, .155)] if front else [(0, y - .014, e[0]), (0, y - .014, e[1]), (0, y + .014, e[1]), (0, y + .014, e[0])], col, .004 * S.px)
        if front:
            t = np.linspace(0, 2 * np.pi, 60)
            disc = lambda u: np.stack([x + .185 * np.cos(t), u + tip * .185 * np.sin(t)], 1)      # noqa: E731
            S.shape(S.poly(cv2.convexHull(np.vstack([disc(h), disc(h - .045)]).astype(np.float32))[:, 0]), col)
            S.shape(S.poly(disc(h)), hi)
        else:
            P([(0, h - .045, -.185), (0, h - .045, .185), (0, h, .185), (0, h, -.185)], col, .014 * S.px)
        return
    metal, frame = (112, 116, 122), GOLD if kind == 'throne' else col
    B0, B1 = BACK - T, BACK                                             # the back's far and near face

    def back():
        if kind == 'office chair':
            box(-.030, .030, h - .05, h + .22, B0 - .02, B0 + .01, metal, r=.004 * S.px)
            box(-.225, .225, h + .11, h + c['back'], B0, B1, col, hi)
            return
        if kind == 'throne':
            u1 = h + c['back']
            if front:
                d_ = B1 if cos_ > 0 else B0
                arch = [(a, u1 + .10 * (1 - (a / (W + .03)) ** 2) ** .5, d_) for a in np.linspace(-W - .03, W + .03, 21)]
                S.shape(S.poly([at(-W - .03, .0 if cos_ < 0 else h - .1, d_), *[at(*p) for p in arch], at(W + .03, .0 if cos_ < 0 else h - .1, d_)]), GOLD)
                S.shape(S.poly([at(-W + .035, h + (.02 if cos_ > 0 else .05), d_), *[at(a * (W - .035) / (W + .03), u - .060, d) for a, u, d in arch], at(W - .035, h + (.02 if cos_ > 0 else .05), d_)]), col, .9)
                for a in (-W - .03, W + .03):
                    S.shape(S.disc(at(a, u1 + .035, d_), .035), GOLD, .9)
                S.shape(S.disc(at(0, u1 + .125, d_), .045), GOLD, .9)
            else:
                P([(0, 0, B0), (0, 0, B0 + .05), (0, h - .1, B1), (0, u1 + .05, B1 - .01), (0, u1 + .05, B0 - .01)], GOLD, .006 * S.px)
                S.shape(S.disc(at(0, u1 + .075, (B0 + B1) / 2 - .01), .040), GOLD, .9)
            return
        if front:
            full = cos_ < 0                                             # from behind it goes down to the floor
            if kind == 'sofa' and not full:
                box(-W - .02, W + .02, .07, h + c['back'] - .05, B0 - .03, B0, lo)
                for a in sorted((-1, 0, 1), key=lambda a: near(a * W, 0.)):      # three back cushions, the nearest last
                    box((a - .5) * W * 2 / 3 + .004, (a + .5) * W * 2 / 3 - .004, h - .02, h + c['back'], B0, B1, col, hi)
            else:
                box(-W - (A * .6 if full else .0), W + (A * .6 if full else .0), .07 if full else h - .04, h + c['back'], B0, B1, col, hi)
        else:
            P([(0, .07, B0 + .02), (0, .07, B1), (0, h + .03, B1), (0, h + c['back'] - .01, B1 - .004), (0, h + c['back'], B0 + .02), (0, h + c['back'] - .03, B0 - .035)], col)

    def arm(a_):
        u = h + c['up']
        if kind == 'office chair':
            m = a_ * (W + A / 2)
            box(m - .012, m + .012, h - .03, u - .02, .00, .03, metal, r=.003 * S.px)
            box(m - A / 2, m + A / 2, u - .035, u, -.14, FRONT - .07, (58, 60, 66), (70, 72, 78), r=.010 * S.px)
        elif kind == 'throne':
            m = a_ * (W + A / 2)
            box(m - .022, m + .022, h - .1, u - .03, F_ - .09, F_ - .04, GOLD, r=.004 * S.px)
            box(m - A / 2, m + A / 2, u - .05, u, B1, F_, GOLD, dk(GOLD, 1.08), r=.012 * S.px)
            S.shape(S.disc(at(m, u - .03, F_), .042), GOLD, .9)
        else:
            i, o_ = a_ * W, a_ * (W + A)
            box(min(i, o_), max(i, o_), .07, u, B1 - .05, F_ + .01, dk(col, .93), hi)

    def base():
        if kind == 'office chair':
            for i in sorted(range(5), key=lambda i: near(*(np.array([math.cos(math.radians(72 * i + 18)), math.sin(math.radians(72 * i + 18))]) * .27)) if front else 0):      # five feet on castors: they stay where they are on the floor, whichever way the seat swivels
                q = math.radians(72 * i + 18)
                e = (np.array([x + .27 * math.cos(q), .045 - tip * .27 * math.sin(q)]) if front else np.array([x + .27 * math.cos(q), .045]))
                m = np.array([x, .105])
                n = B.unit(np.array([-(e - m)[1], (e - m)[0]]))
                S.shape(S.disc(e - [0, .020], .026), (52, 52, 56), .9)
                S.shape(S.poly([m + n * .024, m - n * .024, e - n * .015, e + n * .015]), metal, .9)
            S.shape(S.poly([(x - .026, .09), (x + .026, .09), (x + .026, h - c['pad']), (x - .026, h - c['pad'])]), metal)
            return
        if kind == 'throne':
            for a, d in sorted([(a, d) for a in (-1, 1) for d in (B1, F_ - .04)], key=lambda q: near(q[0] * W, q[1])):
                box(a * W - .035, a * W + .035, 0., h - .08, d - .02, d + .04, GOLD, r=.004 * S.px)
            box(-W - .02, W + .02, h - .20, h - c['pad'], B1, F_ - .01, GOLD, r=.006 * S.px)
            return
        for a, d in sorted([(a, d) for a in (-1, 1) for d in (B1 - .04, F_ - .07)], key=lambda q: near(q[0] * W, q[1])):
            box(a * (W + A * .4) - .022, a * (W + A * .4) + .022, 0., .09, d, d + .045, FEET, r=.003 * S.px)
        box(-W, W, .07, h - c['pad'] + .01, B1 - .05, F_ - .004, lo, r=.004 * S.px)

    def cushion():
        n = 3 if kind == 'sofa' and front else 1
        give = 0. if empty or kind in ('throne',) else .016 if kind != 'office chair' else .008      # it gives a little under him: its edge dips where he sits
        for i in sorted(range(n), key=lambda i: near(-W + 2 * W * (i + .5) / n, 0.)):
            a0, a1 = -W + 2 * W * i / n, -W + 2 * W * (i + 1) / n
            box(a0 + .003, a1 - .003, h - c['pad'], h + (0 if front else give), B1, F_, col, hi, r=min(soft, .014 * S.px))
        if give and front and cos_ > 0:
            e = [(a - off, h - give * math.exp(-(a / .20) ** 2) + .002, F_) for a in np.linspace(-.34, .34, 31)]
            e = [p for p in e if abs(p[0]) < W - .02]
            S.fill(S.poly([at(*p) for p in e] + [at(e[-1][0], h + .010, F_), at(e[0][0], h + .010, F_)]), hi)
            S.line([at(*p) for p in e], .9)
    arms_ = [a for a in (-1, 1)] if A else []
    if front:
        arms_.sort(key=lambda a: near(a * W, 0.))
        if abs(near(W, 0.) - near(-W, 0.)) < .02:
            split = (arms_, [])
        else:
            split = (arms_[:1], arms_[1:])
    else:
        split = ([face] if A else [], [-face] if A else [])              # the one beyond him, the one on our side
    if part == 'near':
        return [arm(a) for a in split[1]] and None
    if part == 'back':
        return back()
    if cos_ < 0 and front:
        base(); cushion(); [arm(a) for a in arms_]
        return back() if part == 'all' else None
    if front:
        if split[1]:                                                     # turned: the seat hides the inside of the arm beyond it
            back(); [arm(a) for a in split[0]]; base()
        else:
            base(); back()
        cushion()
        [arm(a) for a in split[0]] if not split[1] else None
        base_front = None                                                # noqa: F841
    else:
        [arm(a) for a in split[0]]; back(); base(); cushion()
    if part == 'all':
        [arm(a) for a in split[1]]
