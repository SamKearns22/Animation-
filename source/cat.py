#!/usr/bin/env python3
"""cat: one ordinary black and white cat, alive or dead, flat 2D in the house look (first made for Keyboard Karen, 29 Dec 2026). Traced from photos: references/keyboard-karen/cat (03 its marks and stance, 01 its head from the side and its run).

MAP  (metres; S is a blocks_flat.Sheet; every drawing is a function of its pose, so any one can be made alone)
  draw(S, pose) .............. the cat side on, with its shadow and its own rippling line. pose from one of the three below
  arrive(t, ...) ............. pose: runs in, brakes, stops at x=stop, turns its head to us (t_look), is alarmed (t_alarm)
  run(t, x0, v) .............. pose: running on and on, x0 where it is at t=0, v metres a second; a paw on the ground stays where it landed
  stand(x, look, alarm) ...... pose: standing. look 0 side on, .5 half round, 1 facing us; alarm 0 to 1: ears back, eyes wide, tail up and thick
  front(S, x, alarm) ......... the whole cat standing front on, facing us (alarm as above)
  dead(S, t, hand, arm, sleeve, skin)  hung by the scruff from a circle hand: big Xs, the tip of its tongue out; it swings by weight. hand(t) -> (x, y) metres, any path; t=0 it hangs still
                               arm=None: no arm or hand drawn (the film's own person holds it: dead(..., arm=None), then draw their hand at the same point, over it)
  hoist(at, t0, ...) ......... a hand path for dead(): up fast from below the picture to `at`, and held
  foreleg(S, q) .............. its own near foreleg seen as the cat sees it: held up, the wrist goes limp, it flops onto the road, comes up once a little, lies still (flop(q): the timing)
  LATE ....................... said here as it is drawn: any paw that could not reach its place
face left with face=-1. Real size: 0.25 m at the shoulder (sizes.py 'cat').
    python3 source/cat.py sheet OUT.jpg      every pose
    python3 source/cat.py runs OUT.jpg       ten drawings of the run
    python3 source/cat.py deads OUT.jpg      ten drawings of it dead, swinging
    python3 source/cat.py practice OUT.mp4   the practice clip Sam said yes to (29 Dec)
"""
import math
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blocks_flat as FL                 # noqa: E402
import houseline                         # noqa: E402
import rustic                            # noqa: E402
from arceus import _two, curve, rot      # noqa: E402

K = .25 / 590                            # metres a dot of the traced photo; the ground is 0, up is +, the cat faces right, 540 is under its middle
MID = 540.
BLACK, WHITE, PINK, EAR, IRIS, PUPIL = (62, 58, 64), (238, 235, 226), (222, 150, 146), (150, 116, 116), (196, 202, 104), (26, 22, 24)
EYEBALL, TONGUE = (240, 238, 226), (222, 120, 124)
SHADOW = .80                             # the ground under it, times this
C = 'c'
LATE = []
A0, B0 = np.array([165., 470.]), np.array([890., 445.])           # the spine at rest: rump and chest
BODY = [(128, 520), (136, 556), (165, 588), (210, 610), (270, 625), (350, 632), (450, 636), (520, 634), (590, 627), (660, 615), (730, 602), (800, 592), (862, 570), (912, 520), (936, 455), (930, 385), (900, 325), (850, 285),
        (780, 266), (690, 264), (590, 272), (500, 284), (420, 298), (340, 310), (250, 320), (180, 370), (142, 440)]
BIB = [(1000, 600), (850, 590, C), (832, 520), (832, 440), (812, 372), (770, 326), (700, 312), (600, 318), (500, 326), (420, 330), (360, 316, C), (360, 180), (1000, 180)]      # the white chest and belly, cut to the body
HIP, SHO = np.array([245., 468.]), np.array([815., 408.])
H1, H2, H3 = 205., 205., 132.            # thigh, shin, the long foot
F1, F2, F3 = 152., 206., 62.             # upper arm, forearm, the paw
TAIL_AT, NECK_AT, HEAD_AT = np.array([158., 556.]), np.array([845., 490.]), np.array([985., 610.])
STAND = dict(fn=846., ff=772., hn=302., hf=378.)                  # where the balls of the feet stand
HEAD = 1.10                              # a touch bigger than life, so its face reads on a phone
smooth = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1., max(0., u)))


# ------------------------------------------------------------------------------------------------ poses
def pose(**k):
    p = dict(x=0., face=1, pel=(0., 0., 0.), sho=(0., 0., 0.), head=(0., 0., 0.), tail=(-112., -46., 40.), fat=0., look=0., ears=0., eyes=0., feet=None, shadow=True)
    p.update(k)
    if p['feet'] is None:
        p['feet'] = {n: (v - MID, 0., True) for n, v in STAND.items()}
    return p


def mix(a, b, u):
    """Between two poses (the feet are the second's)."""
    q = dict(b)
    for n in ('pel', 'sho', 'head', 'tail'):
        q[n] = tuple(np.array(a[n]) * (1 - u) + np.array(b[n]) * u)
    for n in ('fat', 'look', 'ears', 'eyes'):
        q[n] = a[n] * (1 - u) + b[n] * u
    return q


def stand(x=0., look=0., alarm=0., face=1):
    a = alarm
    return pose(x=x, face=face, look=look, ears=a, eyes=a, fat=a, pel=(6 * a, 14 * a, 9 * a), sho=(-16 * a, 6 * a, -7 * a), head=(-34 * a - 22 * look, -26 * a - 6 * look, 0.),
                tail=(-112. - 146 * a, -46. - 10 * a, 40. + 6 * a))


ON = dict(hn=0., hf=.10, ff=.42, fn=.55)                          # when in the stride each foot lands
DUTY = .30                                                        # for how much of it that foot stays down
HOME = dict(hn=285., hf=300., ff=862., fn=862.)


def _gallop(f):
    """The body at stride phase f: gathered in the air with its back bent, then stretched out."""
    w = lambda c: math.cos(2 * math.pi * (f - c))
    g = w(.93)
    return dict(pel=(48 * g, 10 - 24 * w(.17), 3 + 21 * g), sho=(-42 * g, 6 - 26 * w(.62), -1 - 17 * g), head=(26 * -g, -34 + 13 * w(.62), -6.), tail=(-172. + 13 * w(.2), -34 * w(.35), 52 * w(.5)))


def _foot(st, t, lift):
    """st: [(on, off, x, slide)]: where one paw is (metres), how high, and whether it bears weight."""
    for i, (on, off, x, slide) in enumerate(st):
        if t < on:
            if not i:
                return x, 0., True
            a = st[i - 1]
            u = (t - a[1]) / max(1e-6, on - a[1])
            return a[2] + a[3] + (x - a[2] - a[3]) * smooth(u), lift * math.sin(math.pi * u ** .85), False
        if t <= off:
            return x + slide * (1 - (1 - min(1., (t - on) / .2)) ** 3), 0., True
    return st[-1][2] + st[-1][3], 0., True


def _stances(n, v, stride, x_at0, f_at0, t_end):
    """Every time foot n is down while running at v: the ground it covers is the ground the body covers."""
    out = []
    for i in range(-3, 60):
        q = i + ON[n]
        on, mid = ((c - f_at0) * stride / v for c in (q, q + DUTY / 2))
        if on < t_end - 1e-6:
            out.append((on, on + DUTY * stride / v, x_at0 + v * mid + (HOME[n] - MID) * K, 0.))
    return out


def _feet(st, x, t):
    return {n: ((q[0] - x) / K, q[1], q[2]) for n, q in ((n, _foot(st[n], t, 120. if n[0] == 'f' else 105.)) for n in st)}


def run(t, x0=0., v=1.5, stride=.62, phase=0., face=1):
    st = {n: _stances(n, v, stride, 0., phase, 1e9) for n in ON}
    d = v * t
    return pose(x=x0 + face * d, face=face, feet=_feet(st, d, t), **_gallop((phase + d / stride) % 1))


def arrive(t, stop=0., come=1.1, v=1.5, stride=.62, brake=.16, t_look=2., t_alarm=2.3, face=1):
    """Running from `come` metres away at t=0 (it is there at once: begin with it out of the picture); its front feet plant, its weight carries on over them, its hind feet come under, it settles."""
    T, D, slide = (come - brake) / v, brake, .055
    f0 = ON['ff'] - (come - brake) / stride                        # so that a front foot lands as the brake begins
    st = {n: _stances(n, v, stride, -come, f0, T - (.05 if n[0] == 'f' else -.01)) for n in ON}
    for n, dt, s in (('ff', 0., slide), ('fn', .07, slide * .7), ('hf', .20, 0.), ('hn', .28, 0.)):
        st[n] = [q if q[1] < T + dt - .04 else (*q[:1], T + dt - .04, *q[2:]) for q in st[n]] + [(T + dt, 1e9, (STAND[n] - MID) * K - s, s)]
    if t <= T:
        x, p = -come + v * t, _gallop((f0 + v * t / stride) % 1)
        p = pose(**p)
    else:
        n = 3 * D / v                                              # how long the brake takes at this speed
        x = -D * (1 - min(1., (t - T) / n)) ** 3
        keys = [(0., pose(**_gallop(ON['ff']))),
                (.13, pose(pel=(4, 46, -9), sho=(20, -44, -13), head=(26, -44, -8), tail=(-205, -40, 30))),
                (.30, pose(pel=(34, 6, 13), sho=(26, -34, -10), head=(12, -30, -4), tail=(-232, 26, 30))),
                (.50, pose(pel=(6, -12, 3), sho=(-9, 7, 1), head=(-10, 8, 3), tail=(-190, 40, 10))),
                (.80, pose(tail=(-150, -10, 40))), (1.3, stand())]
        p = keys[-1][1]
        for (a, A), (b, B) in zip(keys, keys[1:]):
            if t - T < b:
                p = mix(A, B, smooth((t - T - a) / (b - a)))
                break
    look, alarm = min(1., max(0., (t - t_look) / .22)), min(1., max(0., (t - t_alarm) / .2))
    if look:
        p = dict(p, look=look, head=stand(look=look)['head'])
    if alarm:
        s = stand(look=1., alarm=1.)
        p = mix(p, dict(s, tail=stand(alarm=1.)['tail']), 1 - (1 - alarm) ** 2 if alarm < 1 else 1.)
    return dict(p, x=stop + face * x, face=face, feet=_feet(st, x, t))


# ------------------------------------------------------------------------------------------------ the parts
def ell(c, rx, ry, a=0., n=40):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    return rot(np.stack([rx * np.cos(t), ry * np.sin(t)], 1), a) + np.asarray(c, float)


def _path(P, n=14):
    """A smooth line through joints."""
    return curve([tuple(q) for q in P], closed=False, step=np.linalg.norm(np.diff(np.asarray(P, float), axis=0), axis=1).sum() / n / 1.4)


def _spread(path, r):
    """Widths given at the joints, spread along the smooth line."""
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
    return np.interp(L / L[-1], *zip(*r))


class Pen:
    """The sheet in the cat's own dots: `to` takes them to metres."""

    def __init__(self, S, to, k=K):
        self.S, self.to, self.k = S, to, k

    def poly(self, P):
        return self.S.poly(self.to(np.asarray(P, float)))

    def tube(self, path, r):
        return self.S.tube(self.to(np.asarray(path, float)), np.asarray(r, float) * self.k, end=True)

    def disc(self, c, r):
        return self.S.disc(self.to(np.asarray(c, float)), r * self.k)

    def shape(self, m, col, hide=None, w=1.):
        if m.any():
            self.S.shape(m, col, w, hide=hide, soft=.8 * self.S.ss)

    def line(self, P, w=.8, clip=None, col=FL.INK):
        self.S.stroke(self.S.pt(self.to(np.asarray(P, float))), w, col=col, clip=clip)


def _tail(D, base, a0, a1, a2, fat, length=520., hide=None):
    """a0: which way it leaves the rump (degrees, 0 ahead, -90 down, -180 behind, -270 up), a1 and a2: how it bends on its way."""
    u = np.linspace(0, 1, 26)
    a = np.radians(a0 + a1 * u + a2 * u * u)
    q = np.asarray(base, float) + np.vstack([[0, 0], np.cumsum(np.stack([np.cos(a), np.sin(a)], 1)[:-1] * length / 25, 0)])
    r = 31 - 6 * u + fat * (34 * np.sin(math.pi * np.clip(u * .8 + .12, 0, 1)) ** .7)
    m = D.tube(q, r)
    if fat > .25:                                                  # its hair stands out: short uneven points towards the tip
        t = np.stack([np.cos(a), np.sin(a)], 1)
        nn = np.stack([-t[:, 1], t[:, 0]], 1)
        for i in range(3, 25, 2):
            for s in (-1, 1):
                j = min(25, i + (s > 0))
                e = q[j] + s * nn[j] * r[j] * .92
                m |= D.poly([e - t[j] * 17, e + t[j] * 17, e + t[j] * 20 + s * nn[j] * (9 + 4 * ((i * i + 2 * s) % 5)) * fat])
    D.shape(m, BLACK, hide=hide)


def _paw(p, ang, down):
    """The ball of the foot p, the joint above it (ang: how far the foot leans back from upright), the toes."""
    return np.array([p[0] + 36, p[1] - 1]) if down else p + 34 * np.array([math.cos(math.radians(ang) - .9), math.sin(math.radians(ang) - .9)])


def _leg(D, joints, r, white, body, bib, keep):
    """One leg, black above and white below `white` (a share of its length); no line where it grows out of the body but round `keep`."""
    q = _path(joints)
    rr = _spread(q, r)
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]
    L /= L[-1]
    m = D.tube(q, rr)
    hide = None if body is None else body & ~bib & ~D.disc(*keep)
    D.shape(m, BLACK, hide=hide)
    i = int(np.searchsorted(L, white))
    t = q[i + 1] - q[i - 1]
    t /= np.linalg.norm(t)
    n = np.array([-t[1], t[0]])
    low = D.poly(np.vstack([[q[i] + n * 160 - t * 14, q[i] + n * rr[i] - t * 12, q[i] + n * rr[i] * .4 + t * 9, q[i] - n * rr[i] * .3 - t * 4, q[i] - n * rr[i] + t * 8, q[i] - n * 160 + t * 8], [q[i] - n * 160 + t * 900, q[i] + n * 160 + t * 900]]))
    back = D.tube(q[max(0, i - 2):], rr[max(0, i - 2):] + 3)       # only this leg's own lower end, whichever way it folds
    k = min(len(q) - 2, i + 3)
    D.shape(m & (low & back | D.tube(q[k:], rr[k:] + 3)), WHITE)


# ------------------------------------------------------------------------------------------------ the head. From the side: dots of photo 01 (facing left), turned round. From the front: photo 03's, about its middle
_s = lambda P: [((135 - q[0]) * 1.32, (165 - q[1]) * 1.45, *q[2:]) for q in P]
SIDE = dict(skull=_s([(42, 211), (45, 198), (55, 183), (61, 166), (71, 143), (88, 122), (110, 109), (135, 102), (162, 102), (188, 112), (208, 136), (217, 165), (213, 196), (196, 219), (165, 235), (130, 245), (95, 250), (68, 249), (55, 239), (50, 222, C)]),
            ear=_s([(150, 118, C), (170, 86), (196, 56), (206, 60), (214, 98), (212, 146, C)]), ear_back=_s([(168, 116, C), (198, 98), (236, 82), (243, 90), (232, 122), (212, 158, C)]),
            far=_s([(96, 128, C), (100, 88), (112, 58), (121, 58), (142, 82), (152, 116, C)]), far_back=_s([(140, 112, C), (168, 88), (204, 72), (208, 82), (196, 110), (180, 124, C)]),
            inner=_s([(172, 112, C), (196, 71), (205, 100), (202, 130, C)]), inner_back=_s([(190, 116, C), (232, 93), (222, 120), (207, 142, C)]),
            white=_s([(20, 140), (68, 142, C), (74, 162), (80, 180), (92, 193), (118, 201), (150, 206), (190, 200), (240, 184, C), (240, 290), (20, 290)]), nose=_s([(41, 214), (45, 202, C), (57, 205), (55, 214), (48, 220)]), mouth=_s([(49, 220), (58, 230), (72, 235), (86, 234)]))
EYE_SIDE = (135 - 97) * 1.32, (165 - 168) * 1.45
_m = lambda P: P + [(-q[0], q[1], *q[2:]) for q in P[::-1] if q[0]]
FRONT = dict(skull=_m([(0, 97), (40, 95), (78, 84), (104, 48), (112, 4), (109, -30), (95, -58), (70, -80), (38, -96), (0, -101)]),
             ear=[(34, 88, C), (58, 121), (83, 145), (95, 143), (105, 112), (109, 72), (103, 30, C)], ear_back=[(36, 88, C), (82, 103), (132, 110), (164, 99), (160, 82), (134, 57), (102, 22, C)],
             inner=[(56, 88, C), (72, 112), (88, 128), (96, 104), (99, 58, C)], inner_back=[(82, 80, C), (118, 91), (150, 93), (132, 68), (106, 44, C)],
             white=[(4, 36, C), (15, 10), (23, -18), (38, -40), (64, -52), (100, -56), (150, -50, C), (150, -160), (-150, -160), (-150, -52, C), (-98, -58), (-60, -50), (-34, -36), (-19, -12), (-10, 12)],
             nose=[(-15, -48), (0, -45), (15, -48), (9, -61), (0, -68), (-9, -61)])


def _between(a, b, u):
    return curve([(p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u, *p[2:]) for p, q in zip(a, b)])


def _eye(D, c, rx, ry, lid, m, wide):
    """Plain iris and pupil in one opening; lid: how far the upper lid comes down (0 open)."""
    e = ell(c, rx, ry)
    o = D.poly(e) & m & D.poly([(c[0] - 90, c[1] + ry * (1 - 2 * lid)), (c[0] + 90, c[1] + ry * (1 - 2 * lid)), (c[0] + 90, c[1] - 90), (c[0] - 90, c[1] - 90)])
    D.shape(o, IRIS)
    D.shape(D.poly(ell(c, rx * (.34 + .08 * wide), ry * (.78 - .36 * wide))) & o, PUPIL, w=0)      # an upright slit; round when it is frightened


def _side_head(D, p):
    e = p['ears']
    skull = D.poly(curve(SIDE['skull']))
    D.shape(D.poly(_between(SIDE['far'], SIDE['far_back'], e)), BLACK)
    D.shape(skull, BLACK)
    D.shape(skull & D.poly(curve(SIDE['white'])), WHITE)
    D.shape(D.poly(_between(SIDE['ear'], SIDE['ear_back'], e)), BLACK, hide=cv2.erode(skull, np.ones((3, 3), np.uint8)))
    D.shape(D.poly(_between(SIDE['inner'], SIDE['inner_back'], e)), EAR, w=.7)
    D.shape(D.poly(curve(SIDE['nose'])), PINK, w=.8)
    D.line(curve(SIDE['mouth'], closed=False), clip=skull)
    _eye(D, EYE_SIDE, 17 + 4 * e, 15 + 7 * e, .16 * (1 - e), skull, p['eyes'])


def _front_head(D, yaw=0., ears=0., eyes=0., dead=False):
    """yaw 0 facing us to 1 (half round to its own left, our right)."""
    sh = lambda P, k: np.asarray(P, float)[:, :2] * [1 - .10 * yaw, 1] + (k * yaw, 0)
    skull = D.poly(sh(curve(FRONT['skull']), 0))
    for s in (-1, 1):
        q, i = (_between(FRONT[n], FRONT[n + '_back'], ears) * [s, 1] for n in ('ear', 'inner'))
        if s < 0:
            q, i = (rot(v, -4, (-70, 60)) for v in (q, i))         # never two the same
        D.shape(D.poly(sh(q, -16)), BLACK)
        D.shape(D.poly(sh(i, -16)), EAR, w=.7)
    D.shape(skull, BLACK, hide=None)
    D.shape(skull & D.poly(sh(curve(FRONT['white']), 34)), WHITE)
    for s in (-1, 1):
        c = np.array([s * (43 if not dead else 50) * (1 - .12 * yaw) + 32 * yaw, -4. if not dead else 4.])
        if dead:                                                   # its eyes are two great Xs, on pale rounds so that black shows on black fur
            D.shape(D.poly(ell(c, 46, 48)), EYEBALL)
            for a in (47, -44):
                D.shape(D.poly(rot(np.array([(-41, -8.5), (41, -8.5), (41, 8.5), (-41, 8.5)]), a) + c), PUPIL, w=0)
        else:
            _eye(D, c, (20 + 9 * eyes) * (1 - .15 * yaw * (s > 0)), 17 + 13 * eyes, .14 * (1 - eyes), skull, eyes)
    D.shape(D.poly(sh(curve(FRONT['nose']), 42)), PINK, w=.8)
    o = 42 * yaw
    if dead:
        D.shape(D.poly(curve([(8, -77, C), (11, -100), (20, -113), (32, -111), (36, -98), (34, -79, C)])), TONGUE)
        D.line([(20, -80), (22, -98)], .6)
    D.line([(o, -67), (o, -77)], .8)
    D.line(curve([(o - 30, -86 - 4 * eyes), (o - 15, -80), (o, -77), (o + 16, -80), (o + 34, -79 - 11 * eyes)], closed=False), .9, clip=skull)


# ------------------------------------------------------------------------------------------------ side on
class Rig:
    def __init__(self, p):
        self.p = p
        (px, py, pa), (sx, sy, sa) = p['pel'], p['sho']
        self.a, self.b = A0 + (px, py), B0 + (sx, sy)
        self.pel = lambda P: rot(P, pa, A0, self.a)
        self.sho = lambda P: rot(P, sa, B0, self.b)
        ax = (B0 - A0) / np.linalg.norm(B0 - A0)
        d, n = np.linalg.norm(self.b - self.a), np.linalg.norm(B0 - A0)
        ta, tb = rot(ax[None], pa)[0] * d, rot(ax[None], sa)[0] * d
        u = np.linspace(0, 1, 60)[:, None]
        h = (2 * u ** 3 - 3 * u ** 2 + 1) * self.a + (u ** 3 - 2 * u ** 2 + u) * ta + (3 * u ** 2 - 2 * u ** 3) * self.b + (u ** 3 - u ** 2) * tb
        t = np.gradient(h, axis=0)
        t /= np.linalg.norm(t, axis=1, keepdims=True)
        fat = math.sqrt(n / d)                                     # what is gathered up gets deeper, what is stretched gets slimmer

        def skin(P):
            P = np.asarray(P, float)[:, :2]
            v = (P - A0) @ ax / n
            off = (P - A0) @ np.array([-ax[1], ax[0]]) * fat
            i = np.clip(v, 0, 1) * 59
            q = np.stack([np.interp(i, range(60), h[:, k]) for k in (0, 1)], 1)
            g = np.stack([np.interp(i, range(60), t[:, k]) for k in (0, 1)], 1)
            return q + g * ((v - np.clip(v, 0, 1)) * n)[:, None] + np.stack([-g[:, 1], g[:, 0]], 1) * off[:, None]
        self.skin = skin
        self.legs = {n: self.leg(n) for n in ('hf', 'ff', 'hn', 'fn')}

    def leg(self, n):
        x, y, down = self.p['feet'][n]
        ball = np.array([x + MID, y + 26.])
        if n[0] == 'h':
            r = self.pel(HIP[None] + ((16, 0) if n == 'hf' else (0, 0)))[0]
            dx = ball[0] - r[0] - 57
            a = 27 + .13 * dx + (0 if down else -.12 * y)
            up = ball + H3 * np.array([-math.sin(math.radians(a)), math.cos(math.radians(a))])
            j, e, miss = _two(r, up, H1, H2, 1)
        else:
            r = self.sho(SHO[None])[0]
            dx = ball[0] - r[0] - 25
            r = r + (np.clip(.26 * dx, -58, 58), 0)                # the shoulder blade slides with the leg
            a = 32 + .17 * dx + (0 if down else -1.05 * y)
            up = ball + F3 * np.array([-math.sin(math.radians(a)), math.cos(math.radians(a))])
            j, e, miss = _two(r, up, F1, F2, -1)
        if miss > 6:
            LATE.append(f'{n}: a paw {miss * K * 100:.1f} cm out of reach at x={self.p["x"]:.2f}')
        ball = ball + (e - up)
        return r, j, e, ball, _paw(ball, -a, down)


def draw(S, p):
    f, X = p['face'], p['x']
    world = lambda P: np.stack([X + f * (np.asarray(P, float)[..., 0] - MID) * K, np.asarray(P, float)[..., 1] * K], -1)
    D, R = Pen(S, world), Rig(p)
    if p['shadow']:
        lo, hi = min(v[3][0] for v in R.legs.values()), max(v[3][0] for v in R.legs.values())
        lo, hi = min(lo, R.a[0] + 20) - 50, max(hi, R.b[0] - 40) + 60
        m = D.poly(ell(((lo + hi) / 2, -4), (hi - lo) / 2, 34)) > 0
        S.im[m] = np.round(S.im[m] * SHADOW).astype(np.uint8)
    bare = S.im.copy()
    hd = p['head']
    H = R.sho(HEAD_AT[None])[0] + hd[:2]
    body = D.poly(R.skin(curve(BODY)))
    nb = R.sho(NECK_AT[None])[0]
    q = _path([nb, (nb + H) / 2 + (4, -10), H])
    neck = D.tube(q, _spread(q, [(0, 112), (.5, 88), (1, 78)]))
    whole = body | neck
    t = H - nb
    t /= np.linalg.norm(t)
    n = np.array([t[1], -t[0]])                                    # towards its throat
    bib = whole & (D.poly(R.skin(curve(BIB))) | D.poly(curve([tuple(nb + n * 12 - t * 60) + (C,), tuple(nb + n * 22 + t * 30), tuple(H + n * 40 - t * 40), tuple(H + n * 46) + (C,), tuple(H + n * 160), tuple(nb + n * 200), tuple(nb + n * 200 - t * 90)])))
    L = R.legs
    j, e = L['fn'][:2]
    bib = bib & ~D.tube([R.skin([(700, 470)])[0], j + (-4, 26), j + (0, -10), (j + e) / 2], [110, 74, 62, 52])       # the black of the shoulder goes with it as the leg reaches out over the white chest
    fr = [(0, 56), (.36, 50), (.55, 39), (.84, 32), (.93, 32), (1, 28)]
    hr = [(0, 112), (.30, 78), (.52, 46), (.70, 33), (.90, 31), (1, 28)]
    _leg(D, L['hf'], hr, .50, None, None, None)
    _leg(D, L['ff'], fr, .42, None, None, None)
    if p['fat'] < .5:
        _tail(D, R.pel(TAIL_AT[None])[0], *p['tail'], p['fat'])
    else:
        _tail(D, R.pel(TAIL_AT[None])[0] + (6, 10), *p['tail'], p['fat'])
    D.shape(whole, BLACK)
    D.shape(bib, WHITE)
    _leg(D, L['hn'], hr, .50, whole, bib, (L['hn'][1] + (10, 30), 112))
    _leg(D, L['fn'], fr, .42, whole, bib, (L['fn'][1] + (-34, -14), 50))
    look = p['look']
    ha = math.radians(hd[2])
    hw = lambda P: world(H + HEAD * (np.asarray(P, float)[..., :2] @ np.array([[math.cos(ha), math.sin(ha)], [-math.sin(ha), math.cos(ha)]])))
    G = Pen(S, hw, K * HEAD)
    if look < .25:
        _side_head(G, p)
    else:
        _front_head(G, 0. if look > .75 else 1., p['ears'], p['eyes'])
    rustic.thing(S, bare, (X, .2), 0.)


# ------------------------------------------------------------------------------------------------ front on
def front(S, x=0., alarm=0., shadow=True):
    world = lambda P: np.stack([x + np.asarray(P, float)[..., 0] * K, np.asarray(P, float)[..., 1] * K], -1)
    D, a = Pen(S, world), alarm
    if shadow:
        m = D.poly(ell((0, 6), 175, 32)) > 0
        S.im[m] = np.round(S.im[m] * SHADOW).astype(np.uint8)
    bare = S.im.copy()
    _tail(D, (30, 480 + 20 * a), *((70, -20, 60) if a > .3 else (-20, 150, -60)), a, length=520. if a > .3 else 380.)
    for s in (-1, 1):                                              # the hind feet, further off, so a little higher
        q = _path([(s * 78, 330), (s * 104, 210), (s * 88, 60), (s * 92, 42)])
        m = D.tube(q, _spread(q, [(0, 62), (.4, 46), (.8, 31), (1, 33)]))
        D.shape(m, BLACK)
        D.shape(m & D.poly([(-300, 190), (300, 184), (300, -50), (-300, -50)]), WHITE)
    body = D.poly(curve(_m([(0, 612 + 16 * a), (62, 600 + 16 * a), (112, 540), (134, 440), (130, 340), (100, 268), (0, 250)])))
    D.shape(body, BLACK)
    chest = D.poly(curve(_m([(0, 600), (58, 570), (84, 500), (92, 410), (80, 320), (56, 262), (0, 236)])))
    D.shape(chest, WHITE)
    for s in (-1, 1):
        q = _path([(s * 60, 400), (s * (56 + 6 * a), 200), (s * (54 + 10 * a), 80), (s * (56 + 12 * a), 32)])
        m = D.tube(q, _spread(q, [(0, 44), (.5, 36), (.85, 32), (1, 38)])) & D.poly([(-300, 900), (300, 900), (300, 0), (-300, 0)])
        D.shape(m, WHITE, hide=chest & D.poly([(-300, 900), (300, 900), (300, 330), (-300, 330)]))
    H = np.array([0, 590 - 30 * a])
    _front_head(Pen(S, lambda P: world(H + HEAD * np.asarray(P, float)[..., :2]), K * HEAD), 0., a, a)
    rustic.thing(S, bare, (x, .2), 0.)


# ------------------------------------------------------------------------------------------------ dead
def hoist(at=(0., 1.), t0=0., rise=.9, secs=.30, side=.22):
    """Up from `rise` below, in from one side, a little past, and held."""
    def hand(t):
        u = min(1., max(0., (t - t0) / secs))
        e = 1 - (1 - u) ** 3
        over = .035 * math.sin(math.pi * min(1., max(0., (t - t0 - secs * .75) / .3)))
        return at[0] - side * (1 - smooth(u)), at[1] - rise * (1 - e) + over
    return hand


HANG = dict(top=.30, low=.17, head=.055, arms=.09, legs=.12, tail=.15)      # how long each hanging part is, as a weight on a string (metres)


def swing(t, hand, dt=1 / 240., c=2.3):
    """How far each part hangs from straight down (degrees), after hand() has moved it about since t=0: weight and the hand's own pushes, nothing else."""
    a, w = {n: 0. for n in HANG}, {n: 0. for n in HANG}
    h = .02
    for i in range(int(round(max(0., t) / dt))):
        s = i * dt
        p0, p1, p2 = (np.array(hand(s + q)) for q in (-h, 0., h))
        ax, ay = (p2 - 2 * p1 + p0) / h ** 2
        g = min(40., max(2., 9.81 + ay))
        ax = min(40., max(-40., ax))
        acc = -(g * math.sin(a['top']) + ax * math.cos(a['top'])) / HANG['top'] - c * w['top']
        w['top'] += acc * dt
        a['top'] += w['top'] * dt
        for n in ('low', 'head', 'arms', 'legs', 'tail'):          # hung from the body, dragged by it
            L, arm = HANG[n], dict(low=.2, head=.05, arms=.13, legs=.30, tail=.32)[n]
            q = -(g * math.sin(a[n]) + (ax * .6 + arm * acc) * math.cos(a[n])) / L - (c + 2.4) * w[n]
            w[n] += min(400., max(-400., q)) * dt
            a[n] += w[n] * dt
        for n in a:
            lim = dict(top=.75, low=.95, head=.35).get(n, 1.15)
            if abs(a[n]) > lim:
                a[n], w[n] = math.copysign(lim, a[n]), 0.
    return {n: math.degrees(v) for n, v in a.items()}


def dead(S, t, hand=None, arm=(-1., -.22), sleeve=(150, 160, 166), skin=(226, 188, 160)):
    hand = hand or (lambda t: (0., 1.))
    P0 = np.array(hand(t), float)
    q = swing(t, hand)
    world = lambda P: P0 + np.asarray(P, float) * K
    D, bare = Pen(S, world), S.im.copy()
    if arm is not None:                                            # behind the cat: it is held out to one side
        d = np.array(arm) / np.linalg.norm(arm)
        S.shape(S.tube(np.array([P0 + d * .05, P0 + d * .5, P0 + d * 2.]), [.036, .05, .062]), sleeve)
    # the body: one hanging line from the scruff to the rump, bent by how its two halves swing
    u = np.linspace(0, 1, 30)
    a = np.radians(q['top'] + (q['low'] - q['top']) * np.clip((u - .35) / .65, 0, 1) ** 1.3)
    mid = np.vstack([[0, 0], np.cumsum(np.stack([np.sin(a), -np.cos(a)], 1)[:-1] * 800 / 29, 0)])
    down = np.stack([np.sin(a), -np.cos(a)], 1)
    across = np.stack([np.cos(a), np.sin(a)], 1)

    def on(v, side):
        """A place on the body: v dots down from the hand, side dots across."""
        i = min(29., max(0., v / 800 * 29))
        g = lambda M: np.array([np.interp(i, range(30), M[:, k]) for k in (0, 1)])
        return g(mid) + g(across) * side + g(down) * (v - i / 29 * 800)

    def limb(root, L, ang, r, white, bend=0.):
        b = np.radians([ang, ang + bend, ang + bend * 1.6])
        J = [np.asarray(root, float)]
        for k, s in zip(b, (.46, .38, .16)):
            J.append(J[-1] + L * s * np.array([math.sin(k), -math.cos(k)]))
        return J, r, white

    T = q['tail']
    _tail(D, on(770, 14), -90 + T * .8 + 9, T * .35 + 16, -26, 0., length=500.)
    whole = D.poly(curve([tuple(on(v, s)) for v, s in ((60, -40), (170, -72), (300, -98), (420, -108), (560, -106), (690, -118), (775, -104), (822, -50), (832, 0), (822, 50), (775, 104), (690, 118), (560, 106), (420, 108), (300, 98), (170, 72), (60, 40))]))
    hind = [limb(on(735, s * 72), 330, q['legs'] + s * 7, [(0, 80), (.30, 60), (.55, 38), (.80, 32), (1, 28)], .50, -s * 5) for s in (-1, 1)]
    for J, r, wh in hind:
        _leg(D, J, r, wh, None, None, None)
    D.shape(whole, BLACK)
    bib = whole & D.poly(curve([tuple(on(v, s)) for v, s in ((150, -80), (300, -74), (410, -50), (520, -44), (640, -66), (740, -62), (800, -30), (806, 20), (760, 62), (650, 70), (530, 46), (410, 54), (300, 78), (150, 80))]))
    D.shape(bib, WHITE)
    for s in (-1, 1):
        J, r, wh = limb(on(330, s * 84), 300, q['arms'] + s * 13, [(0, 50), (.4, 39), (.75, 31), (.9, 34), (1, 31)], .42, -s * 9)
        _leg(D, J, r, wh, whole, bib, (J[0] + (0, -110), 70))
    # the scruff pulled up into the fist, the head lolling in front of it
    n0 = on(246, 14)
    D.shape(D.poly(curve([(-34, 6, C), (-46, -60), tuple(on(150, -78)), tuple(on(258, -70)) + (C,), tuple(on(258, 74)) + (C,), tuple(on(150, 80)), (44, -60), (34, 6, C)])), BLACK, hide=whole)
    ha = math.radians(-13 + 17 * math.tanh((q['top'] * .8 + q['head'] * .9) / 26))      # it lolls, but never so far that an X turns into a +
    hw = lambda P: world(n0 + HEAD * (np.asarray(P, float)[..., :2] @ np.array([[math.cos(ha), math.sin(ha)], [-math.sin(ha), math.cos(ha)]])))
    _front_head(Pen(S, hw, K * HEAD), 0., .35, 0., dead=True)
    if arm is not None:
        S.shape(S.disc(P0, .046), skin)
    rustic.thing(S, bare, tuple(P0), q['top'])


# ------------------------------------------------------------------------------------------------ to look at
# ------------------------------------------------------------------------------------------------ its own foreleg, seen as the cat sees it
FLOP = dict(limp=.30, go=.62, down=.34, lift=.052, settle=.24)        # when the paw droops at the wrist, when the arm gives way, how long it falls, how far the paw comes up off the road once, how long that takes


def flop(q):
    """(how far down the arm is, 0 held up, 1 on the road; how limp the wrist is, 0 to 1), q seconds after we see it. It drops faster and faster, comes up once a little and lies still."""
    g = FLOP
    limp = float(np.clip((q - g['limp']) / .22, 0, 1))
    v = (q - g['go']) / g['down']
    if v < 1:
        return max(0., v) ** 2.2 + .018 * math.sin(9 * q) * (v <= 0) * min(1., q / .1), limp * limp * (3 - 2 * limp)
    w = (q - g['go'] - g['down']) / g['settle']
    return 1. - g['lift'] * math.sin(math.pi * min(1., w)), 1.


def foreleg(S, q, root=(.985, -2.02), up=(.945, -1.18), rest=(.655, -1.700)):
    """The dead or dying cat's own near foreleg stretched out in front of the lens: black above, a white sock, as in `draw` and `dead`. S: a sheet in thousandths of the picture's width (x across, y up
    from its top edge). It comes in at the bottom edge, stands up, then flops onto the road. No blood."""
    bare = S.im.copy()
    root, up, rest = (np.array(v, float) for v in (root, up, rest))
    u, limp = flop(q)

    def at(u, limp):
        """Root, bend, wrist, tip of the paw."""
        side = min(1., max(0., u)) ** 2.4                              # nearly straight down at first, over to the side as it lands
        W = np.array([up[0] + (rest[0] - up[0]) * side, up[1] + (rest[1] - up[1]) * u])
        d = (W - root) / np.linalg.norm(W - root)
        n = np.array([-d[1], d[0]])
        E = root + (W - root) * .52 + n * (-.030 + .055 * u)
        a = math.atan2(*(W - E)[::-1]) + math.radians(105 * limp * (1 - u) + 14 * u)      # held up, the paw hangs over from the wrist, to the left; on the road it lies on from the arm
        return root, E, W, W + (.112 - .012 * u) * np.array([math.cos(a), math.sin(a)])

    def parts(u, limp, d=(0., 0.)):
        R, E, W, T = (v + d for v in at(u, limp))
        t = np.linspace(0, 1, 40)[:, None]
        arm = (1 - t) ** 2 * R + 2 * t * (1 - t) * (2 * E - (R + W) / 2) + t * t * W
        r = np.interp(t[:, 0], [0, .5, .85, 1], [.100, .078, .062, .064])
        c = W + (T - W) * .50
        f = (T - W) / np.linalg.norm(T - W)
        g = np.array([-f[1], f[0]])
        v = np.linspace(0, 2 * math.pi, 60)[:, None]
        pad = c + f * .098 * np.cos(v) + g * .088 * np.sin(v) * (1 + .10 * np.cos(v))
        return arm, r, S.tube(arm, r, end=True), S.poly(pad), T, f, g

    sh = parts(1., 1., (.016, -.030))                                   # its shadow on the road, coming out to meet it
    n = int(40 * min(1., max(0., (u - .25) / .55)))
    m = (S.tube(sh[0][:n], sh[1][:n], end=True) if n > 2 else S.mask()) > 0
    if u > .85:
        m |= sh[3] > 127
    S.im[m] = np.round(S.im[m] * SHADOW).astype(np.uint8)
    arm, r, leg, pad, T, f, g = parts(u, limp)
    whole = leg | pad
    S.shape(whole, BLACK, soft=.8 * S.ss)
    i = 22
    d = arm[i + 1] - arm[i - 1]
    d /= np.linalg.norm(d)
    n = np.array([-d[1], d[0]])
    sock = pad | S.tube(arm[i:], r[i:] + .01, start=False, end=True)
    for x, w, h in ((-.62, .30, .020), (-.02, .34, .028), (.60, .32, .018)):      # its top edge in three points of fur, whichever way the arm bends
        sock = sock | S.poly([arm[i] + n * (x - w) * r[i] + d * .004, arm[i] + n * x * r[i] - d * h, arm[i] + n * (x + w) * r[i] + d * .004])
    S.shape(whole & sock, WHITE, soft=.8 * S.ss)
    for x in (-.034, .034):                                             # its toes
        t = np.linspace(0, 1, 10)[:, None]
        a, b = T + g * x * 1.15 + f * .040, T + g * x - f * .030
        S.stroke(S.pt(a + (b - a) * t), .9, clip=whole)
    rustic.thing(S, bare, tuple(T), 0.)


def _tile(fn, w=560, h=440, at=(0., .19), px=640, bg=(150, 150, 148), ss=3):
    S = FL.Sheet((w, h), at, px, bg=bg, ss=ss)
    fn(S)
    return S.done()


def _grid(out, ims, n):
    from PIL import Image
    ims += [np.full_like(ims[0], 255)] * (-len(ims) % n)
    Image.fromarray(np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)])).save(out, quality=92)
    for q in dict.fromkeys(LATE):
        print('  ', q)


def sheet(out):
    P = [stand(), stand(look=.5), stand(look=1.), stand(look=1., alarm=1.), stand(alarm=1.), run(.0), run(.2)]
    ims = [_tile(lambda S, p=p: draw(S, dict(p, x=0.))) for p in P] + [_tile(lambda S: front(S)), _tile(lambda S: front(S, alarm=1.))]
    _grid(out, ims, 3)


def deads(out):
    h = hoist((0., .40), 0., rise=1.25, secs=.32, side=.20)
    _grid(out, [_tile(lambda S, t=t: dead(S, t, h), 420, 560, (0., .10), 640, bg=(196, 188, 166)) for t in (.12, .25, .4, .6, .8, 1., 1.3, 1.6, 2., 2.6)], 5)


def runs(out):
    _grid(out, [_tile(lambda S, i=i: draw(S, dict(run(i / 10 * .62 / 1.5), x=0.)), 460, 330, (0., .16), 540) for i in range(10)], 5)


def road(top=1130, kerb=1190, low=1560):
    """A plain grey road between two pavements, straight, side on; the sky over a low wall."""
    from PIL import Image, ImageDraw
    im = Image.new('RGB', (1080, 1920), (188, 204, 210))
    d = ImageDraw.Draw(im)
    ink, lw = FL.INK, max(1, round(houseline.line(4, 4)))
    for box, col in (((-9, top - 190, 1089, top), (186, 170, 146)), ((-9, top - 214, 1089, top - 186), (206, 192, 168)), ((-9, top, 1089, kerb - 26), (184, 180, 170)), ((-9, kerb - 26, 1089, kerb), (206, 202, 192)), ((-9, kerb, 1089, low), (132, 132, 132)),
                     ((-9, low, 1089, low + 34), (206, 202, 192)), ((-9, low + 34, 1089, 1929), (184, 180, 170))):
        d.rectangle(box, fill=col, outline=ink, width=lw)
    for x in range(-60, 1100, 270):
        d.line((x + 40, top, x, kerb - 26), fill=ink, width=lw)
        d.line((x + 90, low + 34, x - 60, 1929), fill=ink, width=lw)
    return im


CUT, END = 3.75, 6.5                                               # the practice: alive, then dead


def practice_page(img, t):
    from PIL import Image
    if t < CUT:
        S = FL.Sheet((1080, 1920), (0., .56), 800., bg=np.asarray(img.convert('RGB')), ss=2)     # its feet at 1410, the middle of the road
        draw(S, arrive(t, stop=.04, come=1.0, t_look=1.75, t_alarm=2.45))
    else:
        S = FL.Sheet((1080, 1920), (0., 0.), 1560., bg=np.asarray(img.convert('RGB')), ss=2)
        dead(S, t - CUT, hoist((.0, .27), 0., rise=1.0, secs=.32, side=.17))
    img.paste(Image.fromarray(S.done()))
    return img


def practice_bg(t):
    from PIL import Image
    return road() if t < CUT else Image.new('RGB', (1080, 1920), (196, 188, 166))


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] in ('sheet', 'runs', 'deads'):
        globals()[sys.argv[1]](sys.argv[2])
    elif len(sys.argv) > 2 and sys.argv[1] == 'practice':
        import cat
        import practice
        practice.clip(sys.argv[2], cat.practice_page, END, bg=cat.practice_bg)
    else:
        print(__doc__)
