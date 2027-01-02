"""MAP  blocks_laps: what lies, stands or sits ON somebody's lap (Sam, 2 Jan 2027, notes/archive/laps-left-over-job.md parts 1 and 13). It is laid on the thighs as they are drawn, so it goes with them as they turn or lean.

  f['on_lap'] = dict(kind='book') ... in somebody's frame (blocks_poses.sit). kind: THINGS: book (open), shut book, paper, papers (a stack), clipboard, phone, mug; cat; person (who=, f=: somebody small, see child()).
                                      on='L'|'R': on that thigh (a phone, a mug, a child; the near one if left out); col: its colour
  hand place 'on_it' (blocks_poses) . a hand on the thing: at its edge, round the mug, on the cat's back, round the child's waist. arms 'lap' become it by themselves for the hand that can reach
  draw(S, G) ........................ called by blocks_flat._person over the body and under the hands
  child(who, adult, ...) ............ the frame of a child sat on an adult's thigh
  HAND .............................. the same thing once it is picked up: its name among blocks_flat.HELD (before getting up it is always in a hand)
From behind nothing of it is seen: his body is in front of it. References: references/sitting/cat-on-lap.jpg, turned-armchair-paper-on-lap.jpg
"""
import math

import numpy as np

import blocks_body as B
import blocks_flat as FL
from blocks_body import dk

#             half its width, its length on the lap, its thickness, how far along the thigh its middle lies, one thigh only
THINGS = {
    'book': (.155, .215, .022, .62, 0), 'shut book': (.078, .215, .030, .60, 0), 'paper': (.105, .297, .003, .64, 0), 'papers': (.105, .297, .016, .64, 0), 'clipboard': (.112, .315, .010, .64, 0),
    'phone': (.037, .150, .010, .62, 1), 'mug': (.040, .080, .096, .66, 1)}
HAND = {'book': 'book', 'shut book': 'book', 'paper': 'paper', 'papers': 'paper', 'clipboard': 'clipboard', 'phone': 'phone', 'mug': 'mug'}
COL = {'book': (124, 48, 52), 'shut book': (52, 78, 108), 'paper': (244, 241, 232), 'papers': (244, 241, 232), 'clipboard': (132, 92, 58), 'phone': (44, 46, 54), 'mug': (222, 226, 224)}
PAGE, PRINT = (244, 241, 232), (120, 122, 126)


class Lap:
    """The top of the lap, or of one thigh: o, the middle of the thing in the picture; X across him, F towards the knees, N up off it, each one metre long in the picture, and as they are in space."""

    def __init__(self, G, t, on=None):
        s, J, k, tip = G['s'], G['J'], G['k'], G['tip']
        self.two = lambda v: np.array([v[0], v[1] - tip * v[2]])
        sds = on or 'LR'
        legs, floor = J['F'].get('legs'), J['F'].get('floor_sat')
        H, K = (np.mean([G[j + sd] for sd in sds], 0) for j in ('hip', 'kn'))
        h3, k3 = (np.mean([J[j + sd] for sd in sds], 0) for j in ('hip', 'kn'))
        F = B.unit(k3 - h3)
        r = .084 * k * (.35 + .65 * s['limb']) * s.get('thighs', 1.)
        X = B.unit((J['hipR'] - J['hipL']) * [1, 0, 1])
        X = X if X[0] > 0 or G['side'] else -X
        N = np.cross(F, X)
        N = B.unit(N if N[1] > 0 else -N)
        if floor == 'floor':                                            # cross-legged: in the hollow of his shins
            F, N = B.unit(F * [1, 0, 1]), np.array([0., 1., 0.])
            K = H + self.two(F) * .36 * k
        elif on is None and G['side']:                                  # side on the near thigh is the one we see it lie on
            H, K = G['hip' + G['near']], G['kn' + G['near']]
        if legs == 'crossed' and on is None:                           # across the knee that is on top
            r *= 1.25
        self.X3, self.F3, self.N3 = X, F, N
        self.k = max(k, .80)
        self.X, self.F, self.N = (self.two(v) * self.k for v in (X, F, N))
        self.o = H + (K - H) * t + self.two(N) * r * (.96 if floor != 'floor' else .55)
        four = J['F'].get('four')
        if four and on is None:                                         # an ankle on the other knee: it leans on the shin laid across, from his belly up over the top of it
            s3 = J['kn' + four] * .5 + J['an' + four] * .5
            f = B.unit((s3 - h3) * [1, 0, 1])
            lo, hi = h3 + f * .13 * k + [0, r * 1.05, 0], s3 + [0, .064 * k, 0]
            F = B.unit(hi - lo)
            N = np.cross(F, X)
            N = B.unit(N if N[1] > 0 else -N)
            self.F3, self.N3 = F, N
            self.F, self.N = self.two(F) * self.k, self.two(N) * self.k
            self.o = (G['hip' + G['near']] if G['side'] else H) + self.two(hi - h3) - self.F * .035
        self.eye = np.array([0., tip, 1.]) / math.hypot(tip, 1.)
        self.G = G

    def at(self, a, d, u=0.):
        return self.o + self.X * a + self.F * d + self.N * u

    def box(self, S, a0, a1, d0, d1, u0, u1, col, sides=None, w=.9, soft=None):
        """A block on the lap: its top, then the sides of it we can see."""
        F = [((a0, d1, a1, d1), self.F3), ((a0, d0, a1, d0), -self.F3), ((a1, d0, a1, d1), self.X3), ((a0, d0, a0, d1), -self.X3)]
        for (a, d, a_, d_), n in F:
            if u1 - u0 > .004 and n @ self.eye > .06:
                S.shape(S.poly(np.array([self.at(a, d, u0), self.at(a_, d_, u0), self.at(a_, d_, u1), self.at(a, d, u1)])), sides or dk(col, .86), w * .9, soft=.5)
        if self.N3 @ self.eye > .05:
            S.shape(S.poly(np.array([self.at(a0, d0, u1), self.at(a1, d0, u1), self.at(a1, d1, u1), self.at(a0, d1, u1)])), col, w, soft=soft or .8 * S.ss)
        elif u1 - u0 <= .004:                                           # a sheet seen edge on is one thick line
            S.line([self.at((a0 + a1) / 2, d0, u1), self.at((a0 + a1) / 2, d1, u1)], 2.2, col=col)
            S.line([self.at((a0 + a1) / 2, d0, u1 + .003), self.at((a0 + a1) / 2, d1, u1 + .003)], .8)

    def print_(self, S, a0, a1, d0, d1, u, n):
        if self.N3 @ self.eye > .15:
            for i, d in enumerate(np.linspace(d0, d1, n)):
                S.line([self.at(a0, d, u), self.at(a1 - (a1 - a0) * .28 * (i % 3 == 2), d, u)], .55, col=PRINT)


def side_of(G, how):
    """Which thigh a small thing is on: the one it was put on, or the near one (facing us, his right)."""
    return how.get('on') or (G['near'] if G['side'] else 'L' if how['kind'] == 'person' and (G.get('turned') or 0) > 0 else 'R')      # (a child sits on the side he is turned to, so that both faces show)


def lap_of(G, how):
    w, l_, h, t, one = THINGS[how['kind']]
    return Lap(G, how.get('t', t), side_of(G, how) if one else None)


def hand(G, sd):
    """(where the hand lies, which way the forearm comes) for 'on_it'; None when the thing is out of this hand's reach."""
    how = G['J']['F'].get('on_lap')
    if not how or G['view'] == 'back':
        return None
    r, o = B.hand_r(G['s']) * G['k'], 1. if G['sh' + sd][0] > (G['shL'][0] + G['shR'][0]) / 2 else -1.
    g = G['face']
    near = not G['side'] or sd == G['near']
    if how['kind'] == 'person':
        return _round(G, sd, how, o)
    if how['kind'] == 'cat':
        P = Lap(G, .48)
        return (P.o + (np.array([g * (-.06 if near else .02), .150 if near else .165]) if G['side'] else np.array([o * .125, .085])) * P.k, (.80, -.62) if G['side'] else (-.20, -1))
    w, l_, h, t, one = THINGS[how['kind']]
    if one and sd != side_of(G, how):
        return None
    P = lap_of(G, how)
    if G['side']:
        if how['kind'] == 'mug':
            return P.o + np.array([-g * .050, .046]) * P.k, (.85, -.50)
        return P.at(0., (-.34 if near else -.06) * max(l_, .2), h) + [0, r * .72], (.80, -.62)
    if how['kind'] == 'mug':
        return P.o + np.array([o * .058, .046]) * P.k, (-.10, -1)
    return P.at(o * w, .10 * l_ if l_ > .2 else 0., h) + np.array([o * r * .30, r * .25]), (-.14, -1)


def _round(G, sd, how, o):
    """Round a child: the arm on its side goes behind it, the hand on its waist; the other hand on its knee."""
    C = how.get('G')
    if C is None:
        C = how['G'] = small(G, how)
    c = C['k']
    if G['side']:
        if sd == G['near']:
            return FL.body(C, [(C['face'] * .03, .10)])[0], (.75, -.45)
        return None
    if sd == side_of(G, how):
        w = FL._w(C, .08)[0]
        return FL.body(C, [(o * (w + .006), .085)])[0], (-.10, -1)
    q = C['near'] if C['side'] else min('LR', key=lambda d: C['kn' + d][0] * o * -1)      # the knee nearest this hand
    return C['kn' + q] * .6 + C['hip' + q] * .4 + [0, .075 * c], (-.70, -.55)


def arms(G, a):
    """His arms with each hand that lies on his lap put on the thing that is there, where it can reach it."""
    how = G['J']['F'].get('on_lap')
    if not how or how['kind'] != 'person' and not ('lap' in str(a) or 'on_it' in str(a)):
        return a
    import blocks_poses as PO
    a = PO.named(a)
    can = {sd: hand(G, sd) is not None for sd in a}
    if how['kind'] == 'person' and can.get(side_of(G, how)):                # his arm on the child's side goes round it, wherever it would have rested: on the arm of the chair it lay across the child's face
        sd = side_of(G, how)
        a[sd] = [('on_it' if n in ('armrest', 'hang') else n, w) for n, w in a[sd]]
    return {sd: [('on_it' if n in ('lap', 'on_it') and can[sd] else 'lap' if n == 'on_it' else n, w) for n, w in q] for sd, q in a.items()}


# ------------------------------------------------------------------------------------------------ drawing them
def draw(S, G):
    how = G['J']['F'].get('on_lap')
    if not how or G['view'] == 'back' or how.get('coming'):             # (coming: his hand is on its way there with it, seated.on)
        return
    kind = how['kind']
    if kind == 'person':
        return _person(S, G, how)
    if kind == 'cat':
        return _cat(S, G, how)
    import rustic
    rustic.straight(S, lambda: _thing(S, G, how))


def _thing(S, G, how):
    kind, P = how['kind'], lap_of(G, how)
    w, l_, h, t, one = THINGS[kind]
    c = tuple(how.get('col') or COL[kind])
    a, b = -l_ / 2, l_ / 2
    if kind == 'mug':
        r, q = w * P.k, (1. if G['hip' + side_of(G, how)][0] > G['sp'][:, 0].mean() else -1.) if not G['side'] else -G['face']
        e = max(.10, G['tip'])
        T = np.linspace(0, 2 * np.pi, 41)[:-1]
        ring = lambda y, k_=1.: P.o + np.stack([r * k_ * np.cos(T), y * P.k + r * k_ * e * np.sin(T)], 1)      # noqa: E731
        u = np.linspace(-1.35, 1.35, 15)
        loop = lambda q_: [P.o + [q * (w + .004) * P.k + q * q_ * math.cos(v) * .9 * P.k, (.048 + q_ * math.sin(v)) * P.k] for v in u]      # noqa: E731
        S.shape(S.poly(np.array(loop(.030) + loop(.018)[::-1])), c, .9)
        S.shape(S.poly(np.vstack([ring(0.)[20:], ring(h)[:21]])), c)
        S.shape(S.poly(ring(h)), dk(c, .9), .9)
        S.shape(S.poly(ring(h - .006, .84)) & S.poly(ring(h)), how.get('drink', (110, 74, 50)), .6)
        return
    if kind == 'book':                                                  # open, its pages to him
        P.box(S, -w, w, a, b, 0., .006, c)
        for g in (-1, 1):
            x0, x1 = sorted((g * .002, g * (w - .007)))
            P.box(S, x0, x1, a + .006, b - .006, .006, h, PAGE, dk(PAGE, .88), .8)
            P.print_(S, x0 + .018, x1 - .016, a + .032, b - .036, h, 8)
        return
    if kind == 'shut book':
        P.box(S, -w, w, a, b, 0., h, c, PAGE)
        P.print_(S, -w * .55, w * .55, a + .045, a + .070, h, 2)
        return
    if kind == 'phone':
        P.box(S, -w, w, a, b, 0., h, c)
        if P.N3 @ P.eye > .1:
            S.shape(S.poly(np.array([P.at(x, d, h) for x, d in ((-w + .004, a + .009), (w - .004, a + .009), (w - .004, b - .009), (-w + .004, b - .009))])), (150, 186, 204), .6)
        return
    if kind == 'clipboard':
        P.box(S, -w, w, a, b, 0., h, c)
        P.box(S, -w + .010, w - .010, a + .030, b - .010, h, h + .001, PAGE, w=.7)
        P.print_(S, -w + .026, w - .026, a + .065, b - .040, h + .001, 8)
        P.box(S, -.035, .035, a + .004, a + .034, h, h + .010, (150, 154, 160), w=.8)
        return
    P.box(S, -w, w, a, b, 0., h, c)
    P.print_(S, -w + .020, w - .020, a + .034, b - .038, h, 9)


def _cat(S, G, how):
    """A cat lying on the lap, its chest and paws over the knees, its head up (references/sitting/cat-on-lap.jpg): cat.py's own cat, its own head and colours."""
    import cat as C
    P, g, k = Lap(G, .48), G['face'], max(G['k'], .80)
    m = 1. / C.K                                                       # dots of its own drawing to the metre
    if G['side']:
        slope = float(np.clip(P.F[1] / (P.F[0] * g), -.5, .5))              # it lies along the thigh
        D = C.Pen(S, lambda q: P.o + np.stack([g * np.asarray(q, float)[..., 0], np.asarray(q, float)[..., 1] + slope * np.asarray(q, float)[..., 0]], -1) * C.K * k, C.K * k)
        C._tail(D, (-370, 120), -150, 120, 60, 0., 330.)
        body = D.poly(C.curve([(-430, 40), (-420, 150), (-340, 250), (-180, 295), (0, 285), (150, 270), (255, 255), (330, 190), (345, 90), (330, 10), (100, -12), (-300, -10)]))
        D.shape(body, C.BLACK)
        D.shape(body & D.poly(C.curve([(210, 330), (225, 200), (190, 110), (120, 60), (-60, 40), (-200, -40), (500, -60), (500, 330)])), C.WHITE)
        D.line(C.curve([(-120, 5), (-95, 95), (-170, 165), (-265, 150)], closed=False), .8, clip=body)      # the haunch it lies on
        D.shape(D.tube([(215, 40), (330, 22), (420, 16)], [36, 33, 34]), C.WHITE)
        yaw = how.get('look', 0.)
        H = np.array([330., 330.])
        E = C.Pen(S, lambda q: D.to(H + C.HEAD * np.asarray(q, float)[..., :2]), D.k * C.HEAD)
        neck = D.tube([(235, 190), (290, 270), H], [95, 88, 78])
        D.shape(neck & ~D.disc(H, 60), C.BLACK, hide=body)
        D.shape(neck & D.poly([(300, 120), (420, 120), (460, 330), (345, 290)]), C.WHITE, w=0)
        (C._front_head(E) if yaw > .5 else C._side_head(E, dict(ears=0., eyes=0.)))
        return
    q_ = P.o - P.F * .02
    D = C.Pen(S, lambda q: q_ + np.asarray(q, float)[..., :2] * C.K * k * [1, 1], C.K * k)
    f = float(G.get('turned') or 0.)
    C._tail(D, (-205, 40), *(-150, -110, 30), 0., 240.)
    body = D.poly(C.curve([(-265, 20), (-262, 130), (-200, 225), (-90, 275), (40, 285), (160, 255), (235, 170), (250, 50), (215, -25), (0, -45), (-220, -30)]))
    D.shape(body, C.BLACK)
    D.shape(body & D.poly(C.curve([(-120, 270), (-150, 120), (-175, 30), (-150, -80), (190, -80), (200, 40), (165, 140), (120, 270)])), C.WHITE)
    for s in (-1, 1):                                                  # its front legs over his thighs, a paw hanging over each
        q = [(s * 70, 90), (s * 115, 10), (s * 130, -75), (s * 130, -118)]
        D.shape(D.tube(C._path(q), C._spread(C._path(q), [(0, 46), (.5, 40), (.8, 36), (1, 42)])), C.WHITE, hide=body & D.poly([(-400, 400), (400, 400), (400, 30), (-400, 30)]))
        for e in (-13, 13):
            D.line([(s * 130 + e, -150), (s * 130 + e, -128)], .6)
    H = np.array([22. * f, 345.])
    C._front_head(C.Pen(S, lambda q: D.to(H + C.HEAD * 1.06 * np.asarray(q, float)[..., :2]), D.k * C.HEAD * 1.06), 0.)


# ------------------------------------------------------------------------------------------------ somebody small
SMALL = 1.32                                                     # nobody taller than this sits on a lap (about ten years old)


def child(who, adult=None, **k):
    """The frame of a child sat on a grown-up's thigh, feet hanging: blocks_poses.sit with a seat too high for its feet."""
    import blocks_poses as PO
    s = B.CAST[who]
    return PO.sit(who, .62 * s['size'] + .10, **k)


def small(G, how):
    """The drawing of the child on his lap, put where the thigh is."""
    f = dict(how['f'])
    inn = G.get('turned') or 0.
    f.update(tip=G['tip'])
    if inn:
        f['turned'] = inn
    P = Lap(G, .68 if not G['side'] else .80, side_of(G, how))
    root = np.asarray(f['root'], float)

    def put(add):
        f['root'] = root + add
        C = FL.track(how['who'], [f], view=G['view'])[0]
        hip = (C['hipL'] + C['hipR']) / 2 if not G['side'] else C['hip' + C['near']]
        return C, P.o + [0, (FL._under(C['s']) - .020) * C['k']] - hip          # how far it still is from its place on the thigh
    d0 = put(np.zeros(3))[1]

    w = (d0 - put(np.array([.1, 0., 0.]))[1])[0] / .1                   # (facing us or side on, across the picture is x: blocks_poses.turn)
    return put(np.array([d0[0] / w, d0[1], 0.]))[0]


def _person(S, G, how):
    """The child, his arm behind it and his hand on its waist. Drawn inside his own drawing, so that one line and one paper look go round both."""
    C = how.get('G') or small(G, how)
    sd = side_of(G, how)
    if sd in G.get('arm', {}) and 'on_it' in str(G['arm'][sd]) and not G['side']:
        FL._arm(S, G, sd)
        G['arm_done'] = (sd,)
    keep, did = S.bare if hasattr(S, 'bare') else None, S.did
    S.did = lambda name: None
    try:
        FL._person(S, C)
    finally:
        del S.did
        S.bare = keep
    if G.get('arm_done'):
        r = B.hand_r(G['s']) * G['k']
        S.shape(S.disc(G['hand' + sd], r), B.face_of(G['s']).P['col']['skin'])
