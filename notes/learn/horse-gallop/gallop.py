#!/usr/bin/env python3
"""Practice (Sam's Y, 22 Dec): a horse galloping side-on, rebuilt from Muybridge's stride plate. Not in the kit until Sam
says so (today's kit horse is source/mounts.py).

    python3 gallop.py sheet OUT.jpg          the 12 moments of the plate, drawn beside it (REF= the plate's picture)
    python3 gallop.py check                  hooves never slide, no leg stretches, no joint jumps
    python3 gallop.py clip OUT.mp4           the practice clip (1080 x 1920)
    python3 gallop.py versus OUT.mp4         the kit's horse above, this one below

How it works: chest and pelvis are two blocks on a bending back; each planted hoof is fixed to the ground and the leg is
solved up from it; the hind leg's stifle and hock fold together (as a real horse's must); mane and tail are weighted
strands in the wind the horse makes; turf leaves the hoof at push-off and falls under gravity.
Units: 1 unit = 1.52 mm; x forward, y down, ground 0; withers at 1055 (1.6 m).
"""
import math
import os
import subprocess
import sys

import cv2
import numpy as np
from scipy.interpolate import CubicHermiteSpline, PchipInterpolator
from scipy.spatial import ConvexHull

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'source'))
from ink import curve, open_curve   # noqa: E402

W, H, SS, FPS = 1080, 1920, 2, 24
PERIOD, STRIDE = 0.46, 3000.0
SPEED = STRIDE / PERIOD                       # units a second (9.9 m/s)
G = 9.81 / 0.00152
INK = (24, 20, 22)
COAT, SHADE, LIGHT = (158, 88, 48), (122, 64, 38), (188, 112, 64)
FAR, FAR_SH = (112, 60, 38), (92, 48, 32)
DARK, DARK_L = (46, 34, 34), (78, 58, 54)
HOOF, SOCK = (92, 82, 76), (238, 230, 216)

# leg: (landing moment in the stride, share of the stride on the ground); 0 = the first hind hoof lands (plate no. 9)
FALL = {'HF': (0.00, 0.26), 'HN': (0.14, 0.26), 'FF': (0.33, 0.24), 'FN': (0.50, 0.25)}     # N near side, F far side
ROOT = {'F': 215.0, 'H': -590.0}              # the middle of each hoof's time on the ground, under the body
FORE = (215.0, 345.0, 205.0)                  # upper arm, forearm, cannon
HIND = (262.0, 345.0, 262.0)                  # thigh, gaskin, cannon
LINK = math.radians(26)                       # hind cannon's angle to the thigh (stifle and hock fold together)
SHO, HIP = (228.0, -812.0), (-592.0, -850.0)
LS = (-420.0, -930.0)                         # where the back bends (loins)


def sm(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def rot(p, a, c=(0.0, 0.0)):
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a))


def wave(ph, peak):
    """-1..1, highest at the stride's moment `peak`."""
    return math.cos(2 * math.pi * (ph - peak))


# ------------------------------------------------------------------------------------------------ the body's motion
class Body:
    def __init__(self, ph):
        self.ph = ph
        self.bob = -26 * wave(ph, 0.90) + 8 * wave(2 * ph, 0.9)
        self.pitch = math.radians(4.2) * wave(ph, 0.56)            # forehand down over the front legs
        self.tuck = math.radians(-3) - math.radians(11) * wave(ph, 0.93)   # loins rounded, hips under, gathered
        self.reach = 26 * wave(ph, 0.93)                           # and the whole back a little shorter
        self.nod = math.radians(6.5) * wave(ph, 0.60)

    def chest(self, p):
        q = rot(p, self.pitch, (-150, -820))
        return q[0], q[1] + self.bob

    def pelvis(self, p):
        q = rot(p, self.tuck, LS)
        return self.chest((q[0] + self.reach, q[1]))

    def at(self, p, w):
        a, b = self.chest(p), self.pelvis(p)
        return a[0] + (b[0] - a[0]) * w, a[1] + (b[1] - a[1]) * w

    def neck(self, p, w):
        return self.chest(rot(p, self.nod * w, (150, -930)))


# ------------------------------------------------------------------------------------------------ the hooves
def _swing(kind, L, sink):
    """The fetlock's path through the air (x from the root, y), leaving and landing at the ground's own speed."""
    lift = _stance(kind, 1.0, L)[0]
    land = _stance(kind, 0.0, L)[0]
    if kind == 'F':
        mid = [(0.20, -400, -345), (0.42, -120, -430), (0.62, 210, -455), (0.82, 440, -330)]
    else:
        mid = [(0.13, -520, -300), (0.30, -400, -410), (0.48, -90, -400), (0.67, 230, -320), (0.85, 420, -205)]
    k = [(0.0, *lift)] + mid + [(1.0, *land)]
    u = np.array([a[0] for a in k])
    return u, np.array([a[1] for a in k]), np.array([a[2] for a in k])


def _stance(kind, u, L):
    """(fetlock from the root, coronet anchor, hoof angle) u through the time on the ground."""
    hx = L / 2 - L * u
    tilt = math.radians(48) * max(0.0, (u - 0.72) / 0.28) ** 1.6
    toe = (hx + 43, 0.0)
    give = math.sin(math.pi * min(1.0, u / 0.9)) if u < 0.9 else 0.0
    f = rot((hx - 62 - 16 * give, -120 + 40 * give), tilt, toe)      # the fetlock sinks as it takes the weight
    return f, rot((hx - 17, -60), tilt, toe), tilt


_PATH = {}


def _path(leg):
    if leg not in _PATH:
        duty = FALL[leg][1]
        L = duty * STRIDE
        u, x, y = _swing(leg[0], L, 0)
        sw = (1 - duty)
        v = -STRIDE * sw                                              # the ground's speed, per unit of swing
        d = np.gradient(x, u)
        d[0], d[-1] = v * 0.55, v * 0.35
        dy = np.gradient(y, u)
        dy[0], dy[-1] = -900, 520
        _PATH[leg] = CubicHermiteSpline(u, x, d), CubicHermiteSpline(u, y, dy)
    return _PATH[leg]


KNEE = PchipInterpolator([0, 0.18, 0.40, 0.62, 0.84, 1.0], np.radians([2, 62, 108, 88, 14, 2]))
CURL = {'F': PchipInterpolator([0, 0.2, 0.45, 0.7, 0.9, 1.0], np.radians([20, 62, 66, 48, 12, 0])),
        'H': PchipInterpolator([0, 0.2, 0.45, 0.7, 0.9, 1.0], np.radians([20, 52, 56, 34, 6, 0]))}


def two(root, end, l1, l2, back):
    dx, dy = end[0] - root[0], end[1] - root[1]
    d = math.hypot(dx, dy)
    over = d - (l1 + l2)
    d2 = min(max(d, abs(l1 - l2) + 1), l1 + l2 - 0.5)
    a = math.acos(max(-1, min(1, (l1 * l1 + d2 * d2 - l2 * l2) / (2 * l1 * d2))))
    b = math.atan2(dy, dx) + (a if back else -a)
    return (root[0] + l1 * math.cos(b), root[1] + l1 * math.sin(b)), over


def leg(body, name, ph):
    """Joints top to fetlock, the coronet, the hoof's angle, planted?, and how far the leg falls short (units)."""
    k = name[0]
    land, duty = FALL[name]
    p = (ph - land) % 1.0
    root = ROOT[k]
    if p < duty:
        u, planted = 0.0, True
        f, c, a = _stance(k, p / duty, duty * STRIDE)
        f, c = (f[0] + root, f[1]), (c[0] + root, c[1])
    else:
        u, planted = (p - duty) / (1 - duty), False
        X, Y = _path(name)
        f = (float(X(u)) + root, float(Y(u)))
    if k == 'F':
        s = body.chest(SHO)
        rel = max(-1.0, min(1.0, (f[0] - s[0] + 20) / 430))
        top = (s[0] + 105 * rel, s[1] - 14 * rel)                    # the shoulder blade swings with the leg
        kn = float(KNEE(u)) if not planted else math.radians(2)
        hu, fo, ca = FORE
        eff = math.sqrt(fo * fo + ca * ca + 2 * fo * ca * math.cos(kn))
        elbow, over = two(top, f, hu, eff, True)
        knee, _ = two(elbow, f, fo, ca, False)
        J = [top, elbow, knee, f]
    else:
        top = body.pelvis(HIP)
        th, ga, ca = HIND
        cx, cy = th + ca * math.cos(LINK), ca * math.sin(LINK)
        lc, off = math.hypot(cx, cy), math.atan2(cy, cx)
        m, over = two(top, f, lc, ga, False)
        al = math.atan2(m[1] - top[1], m[0] - top[0]) - off
        st = (top[0] + th * math.cos(al), top[1] + th * math.sin(al))
        ho = (f[0] - ca * math.cos(al + LINK), f[1] - ca * math.sin(al + LINK))
        J = [top, st, ho, f]
    if not planted:
        kn_, f_ = J[2], J[3]
        ca_a = math.atan2(-(f_[0] - kn_[0]), f_[1] - kn_[1])
        a = ca_a + float(CURL[k](u))
        a = a + (math.radians(48) - a) * (1 - sm(u / 0.16))
        a = a * (1 - sm((u - 0.78) / 0.22)) - math.radians(7) * math.sin(math.pi * sm((u - 0.8) / 0.2))
        c = rot((f[0] + 45, f[1] + 60), a, f)
    return J, c, a, planted, over


# ------------------------------------------------------------------------------------------------ mane and tail
class Strand:
    def __init__(self, n, length, drag, seed, stiff):
        self.n, self.l, self.k, self.seed, self.stiff = n, length / (n - 1), drag, seed, stiff
        self.x = None

    def step(self, root, dirn, t, dt):
        if self.x is None:
            self.x = np.array([[root[0] + dirn[0] * self.l * i, root[1] + dirn[1] * self.l * i] for i in range(self.n)])
            self.o = self.x.copy()
        v = (self.x - self.o) / dt
        i = np.arange(self.n)
        gust = np.sin(2 * math.pi * (t * 2.6 - i * 0.16) + self.seed * 1.7) + 0.6 * np.sin(2 * math.pi * (t * 4.3 - i * 0.22) + self.seed * 2.9)
        wind = np.stack([np.full(self.n, -SPEED), gust * SPEED * 0.16], 1)
        acc = self.k * (wind - v) + np.array([0.0, G])
        new = self.x + (self.x - self.o) * 0.995 + acc * dt * dt
        self.o, self.x = self.x, new
        for _ in range(10):
            self.x[0] = root
            self.x[1] += (np.array(root) + np.array(dirn) * self.l - self.x[1]) * self.stiff
            for j in range(self.n - 1):
                d = self.x[j + 1] - self.x[j]
                q = math.hypot(*d) or 1e-6
                e = d * (1 - self.l / q)
                if j == 0:
                    self.x[1] -= e
                else:
                    self.x[j] += e * 0.5
                    self.x[j + 1] -= e * 0.5


CREST = [(-20, -1060, 0.0), (45, -1088, 0.12), (110, -1122, 0.25), (175, -1162, 0.42), (240, -1203, 0.58),
         (300, -1242, 0.72), (358, -1280, 0.86), (412, -1314, 0.95), (462, -1340, 1.0)]


def crest_at(b, u):
    """A point of the neck's top line, u 0 withers .. 1 poll."""
    i = min(len(CREST) - 2, int(u * (len(CREST) - 1)))
    f = u * (len(CREST) - 1) - i
    p = [CREST[i][j] + (CREST[i + 1][j] - CREST[i][j]) * f for j in range(3)]
    return b.neck(p[:2], p[2])


def hair_roots(b):
    out = []
    dock = b.pelvis((-752, -948))
    for i in range(7):
        out.append(((dock[0] + 3 * i, dock[1] + 5 * (i - 3)), unit(-1.0, -0.20 + 0.09 * i)))
    for i in range(15):
        out.append((crest_at(b, 0.06 + 0.92 * i / 14), unit(-1.0, -0.34)))
    out.append((b.neck((474, -1336), 1.0), unit(-0.2, -1.0)))
    return out


def unit(x, y):
    q = math.hypot(x, y)
    return (x / q, y / q)


def strands():
    s = [Strand(9, 560 + 45 * math.sin(i * 2.1), 3.4 - 0.22 * i, i, 0.35) for i in range(7)]
    s += [Strand(6, 185 + 34 * math.sin(i * 1.9), 4.2 + 0.5 * math.sin(i * 2.3), i + 20, 0.22) for i in range(15)]
    s.append(Strand(5, 105, 4.0, 77, 0.2))
    return s


def simulate(taus):
    """Every strand's points at each moment asked (seconds of the horse's own time, rising)."""
    S, dt, t, out = strands(), 1 / 480, -1.5, []
    for tau in taus:
        while t < tau - 1e-9:
            t += dt
            for s, (r, d) in zip(S, hair_roots(Body((t / PERIOD) % 1.0))):
                s.step(r, d, t, dt)
        roots = hair_roots(Body((tau / PERIOD) % 1.0))
        out.append([s.x + (np.array(r[0]) - s.x[0]) for s, r in zip(S, roots)])
    return out


# ------------------------------------------------------------------------------------------------ shapes
TORSO = [(0, -1058, 0), (-110, -1026, 0), (-240, -994, .15), (-380, -990, .5), (-490, -1014, .85), (-590, -1026, 1),
         (-690, -1004, 1), (-762, -948, 1), (-806, -870, 1), (-800, -780, 1), (-730, -700, 1), (-610, -672, .9),
         (-470, -704, .65), (-340, -664, .35), (-190, -618, .1), (-40, -594, 0), (90, -600, 0), (196, -652, 0),
         (270, -735, 0), (290, -820, 0), (240, -930, 0), (140, -1040, 0)]
NECK_LOW = [(518, -1172, 1.0), (452, -1078, .82), (390, -980, .55), (338, -880, .25), (296, -790, 0), (180, -760, 0),
            (0, -900, 0)]
HEAD = [(0, -14), (62, -36), (128, -38), (215, -24), (300, -12), (362, -8), (408, 8), (430, 38), (432, 70), (418, 92),
        (404, 114), (372, 124), (330, 108), (268, 112), (214, 138), (160, 176), (96, 190), (36, 168), (-2, 112), (-22, 48)]


def circle(c, r, n=22):
    return [(c[0] + r * math.cos(2 * math.pi * i / n), c[1] + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def hull(*shapes):
    p = np.array([q for s in shapes for q in s])
    return [tuple(v) for v in p[ConvexHull(p).vertices]]


def seg(a, b, st):
    """A muscled length from a to b: st = (how far along, width in front, width behind)."""
    d = np.array(b, float) - np.array(a, float)
    n = np.array([d[1], -d[0]]) / (np.hypot(*d) or 1)                  # towards the front of the horse
    A = np.array(a, float)
    fr = [tuple(A + d * t + n * f) for t, f, _ in st]
    bk = [tuple(A + d * t - n * r) for t, _, r in st]
    return open_curve(fr, 5) + open_curve(bk[::-1], 5)


def lerp(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def leg_shapes(name, J, c, a, body):
    """(coat pieces, dark lower pieces, hoof, pastern)"""
    f = J[3]
    hoof = [(c[0] + v[0], c[1] + v[1]) for v in (rot(q, a) for q in [(-24, -2), (20, -8), (62, 58), (-26, 60)])]
    past = [seg(f, c, [(0, 27, 27), (.5, 22, 22), (1.05, 25, 23)]), circle(f, 30)]
    if name[0] == 'F':
        coat = [hull(circle((J[0][0] - 62, J[0][1] + 8), 74), circle(J[1], 76)),
                seg(J[1], J[2], [(-.06, 80, 74), (.22, 74, 62), (.55, 48, 42), (.85, 35, 34), (1, 35, 35)])]
        low = [circle(J[2], 39), seg(J[2], f, [(0, 36, 34), (.25, 25, 29), (.75, 23, 28), (1, 27, 29)])] + past
        fade = circle(J[2], 92)
    else:
        st, ho = J[1], J[2]
        but = body.pelvis((-716, -828))
        g3 = lerp(st, ho, .34)
        back = unit(*(np.array(st) - np.array(ho)))
        d = np.array(f) - np.array(ho)
        n = np.array([-d[1], d[0]]) / np.hypot(*d)                     # behind the cannon
        heel = (ho[0] + n[0] * 44 + back[0] * 26, ho[1] + n[1] * 44 + back[1] * 26)
        coat = [hull(circle(J[0], 150), circle(st, 88)), hull(circle(but, 84), circle(g3, 62), circle(st, 84)),
                seg(st, ho, [(0, 84, 96), (.3, 66, 74), (.62, 42, 46), (.9, 34, 36), (1, 38, 36)])]
        low = [hull(circle(ho, 38), circle(heel, 15)), seg(ho, f, [(0, 37, 38), (.3, 29, 31), (.75, 26, 29), (1, 29, 30)])] + past
        fade = circle(ho, 84)
    return coat, low, hoof, fade


class Canvas:
    """The horse on its own small supersampled layer: pieces of one part share one ink line (house look)."""
    def __init__(self, img, gx, gy, s):
        self.img, self.s = img, s * SS
        self.gx, self.gy = gx * SS, gy * SS
        self.lw = max(3, int(round(5.2 * SS * (s / 0.42) ** .6)))

    def P(self, pts):
        q = np.asarray(pts, float) * self.s + (self.gx, self.gy)
        return np.round(q * 16).astype(np.int32)

    def mask(self, shapes):
        m = np.zeros(self.img.shape[:2], np.uint8)
        for sh in shapes:
            cv2.fillPoly(m, [self.P(sh)], 255, cv2.LINE_8, 4)
        return m

    def box(self, m, pad=60):
        ys, xs = np.where(m.any(1))[0], np.where(m.any(0))[0]
        if not len(ys):
            return slice(0, 0), slice(0, 0)
        return slice(max(0, ys[0] - pad), ys[-1] + pad), slice(max(0, xs[0] - pad), xs[-1] + pad)

    def ink(self, m, keep_off=None):
        """The outline just inside the part's edge (keep_off: no line where this mask is: a leg's top on the body)."""
        b = self.box(m)
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (self.lw, self.lw))
        e = cv2.dilate(m[b], k) & ~cv2.erode(m[b], np.ones((3, 3), np.uint8))
        if keep_off is not None:
            e = e & ~keep_off[b]
        self.img[b][e > 0] = INK

    def fill(self, m, col):
        self.img[m > 0] = col

    def under(self, m, dx, dy):
        """The part of a shape facing away from the light (hard-edged): where the shape moved by (dx, dy) is not."""
        M = np.float32([[1, 0, dx * self.s], [0, 1, dy * self.s]])
        return m & ~cv2.warpAffine(m, M, (m.shape[1], m.shape[0]), flags=cv2.INTER_NEAREST)

    def line(self, pts, col=INK, w=1.0, taper=True):
        """A drawn line, thin at both ends."""
        p = np.array(open_curve(pts, 10))
        t = np.linspace(0, 1, len(p))
        wd = self.lw * 0.5 * w / self.s * (np.sin(math.pi * np.clip(t, .04, .96)) ** .6 if taper else np.ones(len(p)))
        T = np.gradient(p, axis=0)
        N = np.stack([-T[:, 1], T[:, 0]], 1) / (np.hypot(*T.T)[:, None] + 1e-9)
        q = np.vstack([p + N * wd[:, None], (p - N * wd[:, None])[::-1]])
        cv2.fillPoly(self.img, [self.P(q)], col, cv2.LINE_8, 4)


def lock(x, w, tip=0.04):
    p = np.array(open_curve([tuple(v) for v in x], 6))
    t = np.linspace(0, 1, len(p))
    wd = w * (np.minimum(1, .5 + 2.0 * t) * (1 - t) ** .55 + tip * (1 - t))
    T = np.gradient(p, axis=0)
    N = np.stack([-T[:, 1], T[:, 0]], 1) / (np.hypot(*T.T)[:, None] + 1e-9)
    return [tuple(v) for v in np.vstack([p + N * wd[:, None], (p - N * wd[:, None])[::-1]])]


def draw_leg(cv, body, name, ph, over=None):
    J, c, a, planted, _ = leg(body, name, ph)
    far = name[1] == 'F'
    coat, low, hoof, fade = leg_shapes(name, J, c, a, body)
    mc, ml, mh = cv.mask(coat), cv.mask(low), cv.mask([curve(hoof, 3)])
    mf = cv.mask([fade]) & mc
    whole = mc | ml
    cv.fill(mh, tuple(int(v * (.7 if far else 1)) for v in HOOF))
    cv.ink(mh)
    base, sh = (FAR, FAR_SH) if far else (COAT, SHADE)
    cv.fill(mc, base)
    cv.fill(cv.under(mc, 20, -10) & (~over if over is not None else 255), sh)
    dark, dl = ((36, 27, 28), (36, 27, 28)) if far else (DARK, DARK_L)
    if name == 'HN':                                                   # one white sock, so the near hind reads
        cv.fill(ml | mf, dark)
        sock = cv.mask([seg(J[2], J[3], [(.45, 60, 60), (1, 60, 60)]), circle(J[3], 40), seg(J[3], c, [(0, 50, 50), (1.1, 40, 40)])]) & ml
        cv.fill(sock, SOCK)
        cv.fill(cv.under(ml, 13, -4) & sock, (204, 192, 182))
    else:
        cv.fill(ml | mf, dark)
        if not far:
            cv.fill(ml & ~cv.under(ml, -30, 6) & 0, dl)
    cv.ink(whole, over)
    return whole, J


def draw_horse(img, gx, gy, s, tau, hair):
    ph = (tau / PERIOD) % 1.0
    b = Body(ph)
    cv = Canvas(img, gx, gy, s)
    draw_leg(cv, b, 'HF', ph)
    draw_leg(cv, b, 'FF', ph)
    tail = cv.mask([lock(x, 36 - 2 * abs(i - 3)) for i, x in enumerate(hair[:7])])
    cv.fill(tail, DARK)
    cv.ink(tail)
    for i in (1, 3, 5):
        cv.line([tuple(v) for v in hair[i][1:-1]], DARK_L, .8)
    # the head's own axes, steadied against the neck's nod
    poll = b.neck((468, -1338), 1.0)
    phi = math.radians(41) + b.nod * .55 + b.pitch * .6

    def HP(q):
        r = rot(q, phi)
        return poll[0] + r[0], poll[1] + r[1]
    ear_f = [HP(v) for v in [(22, -8), (-22, -52), (-88, -74), (-60, -22), (-14, 12)]]
    me = cv.mask([curve(ear_f, 5)])
    cv.fill(me, FAR)
    cv.ink(me)
    torso = curve([b.at(p[:2], p[2]) for p in TORSO], 6)
    neck = curve([b.neck(p[:2], p[2]) for p in CREST] + [b.neck(p[:2], p[2]) for p in NECK_LOW], 6)
    head = curve([HP(v) for v in HEAD], 6)
    mt, mn, mh = cv.mask([torso]), cv.mask([neck]), cv.mask([head])
    body = mt | mn
    whole = body | mh
    cv.fill(whole, COAT)
    cv.fill(cv.under(mt | mn, 6, -62), SHADE)                          # belly, breast and throat turned from the light
    cv.fill(cv.under(whole, -4, 16) & ~mh, LIGHT)                      # a rim of light along the back
    cv.ink(whole)
    core = cv2.erode(body, np.ones((cv.lw + 2, cv.lw + 2), np.uint8))
    # the near hind leg grows out of the haunch, the near front leg out of the shoulder: no line across the coat
    wh, JH = draw_leg(cv, b, 'HN', ph, core)
    wf, JF = draw_leg(cv, b, 'FN', ph, core)
    st, el, sh = JH[1], JF[1], JF[0]
    fl = b.at((-452, -800), .6)
    cv.line([b.at((-470, -905), .7), lerp(fl, st, .35), (st[0] + 84, st[1] - 20), (st[0] + 74, st[1] + 42)], SHADE, 1.5)
    bt = b.pelvis((-690, -880))
    cv.line([bt, lerp(bt, lerp(JH[1], JH[2], .3), .5), lerp(JH[1], JH[2], .32)], SHADE, 1.3)
    g = .35 * (sh[0] - b.chest(SHO)[0])                                # the shoulder blade's edge, sliding under the coat
    cv.line([b.chest((88 + g, -985)), b.chest((150 + g, -890)), b.chest((128 + g, -780)), b.chest((62 + g, -700))], SHADE, 1.6)
    cv.line([b.neck((486, -1150), .95), b.neck((380, -1040), .6), b.neck((290, -930), .3)], SHADE, 1.3)
    # the head
    cv.fill(mh, COAT)
    muzzle = cv.mask([curve([HP(v) for v in [(318, -30), (440, -10), (450, 100), (390, 140), (312, 120), (336, 50)]], 5)]) & mh
    cv.fill(cv.under(mh, 0, -26), SHADE)
    cv.fill(muzzle, (84, 56, 48))
    e = cv2.erode(cv2.bitwise_and(mn, mn), np.ones((3, 3), np.uint8))
    cv.ink(mh, e)
    cv.line([HP(v) for v in [(20, 128), (62, 182), (128, 186), (186, 158), (232, 126)]], INK, .9)          # the cheek
    cv.line([HP(v) for v in [(196, 22), (262, 40), (322, 50)]], SHADE, 1.2)
    star = cv.mask([curve([HP(v) for v in [(78, -40), (128, -40), (196, -30), (190, -16), (128, -18), (88, -22)]], 4)]) & mh
    cv.fill(star, SOCK)
    eye = [HP(v) for v in [(102, 22), (118, 4), (142, 2), (162, 16), (150, 32), (122, 36)]]
    m = cv.mask([curve(eye, 5)])
    cv.fill(m, (246, 240, 228))
    iris = cv.mask([circle(HP((136, 18)), 17)]) & m
    cv.fill(iris, (40, 26, 24))
    cv.fill(cv.mask([circle(HP((139, 10)), 4.5)]), (250, 248, 240))
    cv.ink(m)
    cv.line([HP(v) for v in [(92, 22), (114, -4), (146, -8), (172, 12)]], INK, 1.3)
    flare = 1 + .25 * wave(ph, .1)
    nost = cv.mask([curve([HP((398 + x * flare, 40 + y * flare)) for x, y in [(-18, 6), (-4, -14), (14, -8), (14, 12), (-2, 18)]], 5)])
    cv.fill(nost, INK)
    cv.line([HP(v) for v in [(420, 90), (384, 88), (346, 78)]], INK, .9)
    ear = [HP(v) for v in [(34, -18), (-14, -66), (-84, -92), (-62, -36), (-10, 4)]]
    me = cv.mask([curve(ear, 5)])
    cv.fill(me, COAT)
    cv.fill(cv.mask([curve([HP(v) for v in [(14, -20), (-20, -56), (-70, -80), (-48, -40)]], 4)]), SHADE)
    cv.ink(me)
    # the mane, streaming off the crest, over the neck's top edge
    cr = [crest_at(b, u) for u in np.linspace(0, 1, 14)]
    band = open_curve([(x - 2, y - 8) for x, y in cr], 3) + open_curve([(x + 8, y + 30) for x, y in cr], 3)[::-1]
    mm = cv.mask([band] + [lock(x, 25) for x in hair[7:22]] + [lock(hair[22], 18)])
    cv.fill(mm, DARK)
    cv.ink(mm)
    for i in range(8, 21, 2):
        cv.line([tuple(v) for v in hair[i][:-1]], DARK_L, .7)
    return b


# ------------------------------------------------------------------------------------------------ the place
HORIZON, GY = 1130, 1420


def _ridge(n, seed, amp, rough):
    r = np.random.RandomState(seed)
    x = np.arange(n) / n * 2 * math.pi
    y = sum(r.uniform(.4, 1) / k ** rough * np.sin(k * x + r.uniform(0, 6.3)) for k in range(1, 40))
    return amp * (y - y.min()) / np.ptp(y)


def make_place():
    """Layers wider than the frame that wrap round: (picture rows, speed against the ground)."""
    sky = np.zeros((H * SS, W * SS, 3), np.uint8)
    bands = [(0, (104, 140, 178)), (300, (134, 164, 188)), (560, (176, 188, 190)), (780, (222, 202, 172)), (940, (244, 206, 148)),
             (1050, (250, 192, 118))]
    x = np.arange(W * SS)
    for y0, col in bands:
        edge = (y0 + 16 * np.sin(x / SS / 210 + y0) + 9 * np.sin(x / SS / 83 + y0 * 2)) * SS
        sky[np.arange(H * SS)[:, None] >= edge[None, :] if y0 else np.ones(sky.shape[:2], bool)] = col
    cv2.circle(sky, (262 * SS, 800 * SS), 120 * SS, (255, 226, 160), -1, cv2.LINE_AA)
    cv2.circle(sky, (262 * SS, 800 * SS), 92 * SS, (255, 244, 206), -1, cv2.LINE_AA)
    layers = []
    for seed, base, amp, rough, col, par, width in [(3, 1080, 190, 1.3, (176, 150, 158), .012, 5), (8, 1108, 120, 1.1, (142, 126, 122), .035, 5),
                                                     (5, 1128, 70, .75, (96, 104, 78), .10, 6)]:
        n = W * SS * width
        layers.append((np.round((base - _ridge(n, seed, amp, rough)) * SS).astype(int), col, par))
    r = np.random.RandomState(4)
    tufts = [(r.uniform(0, 1), HORIZON + 14 + (H - HORIZON) * r.uniform(0, 1) ** 1.7, r.uniform(.7, 1.3), r.randint(3)) for _ in range(520)]
    return sky, layers, tufts


FIELD = [(0, (150, 150, 84)), (60, (138, 144, 74)), (170, (122, 134, 64)), (330, (104, 120, 56)), (560, (84, 102, 48))]


def draw_place(place, dist, s, blur):
    sky, layers, tufts = place
    img = sky.copy()
    rows = np.arange(H * SS)[:, None]
    for top, col, par in layers:
        o = int(dist * s * SS * par) % len(top)
        t = np.take(top, np.arange(o, o + W * SS), mode='wrap')
        lo = t.min()
        m = rows[lo:HORIZON * SS] >= t[None, :]
        img[lo:HORIZON * SS][m] = col
    x = np.arange(W * SS)
    for y0, col in FIELD:
        k = max(.02, y0 / (GY - HORIZON))
        edge = (HORIZON + y0 + (7 * np.sin((x / SS + dist * s * k) / 160 / max(.3, k)) * min(1, k))) * SS
        lo = int(edge.min())
        img[lo:][rows[lo:] >= edge[None, :]] = col
    return img


def draw_tufts(img, tufts, dist, s, blur):
    """Grass at its own distance: nearer goes by faster, smeared by its own speed as an eye sees it."""
    for u, y, k, kind in tufts:
        d = (y - HORIZON) / (GY - HORIZON)
        span = (W + 700)
        px = ((u * span * 3 - dist * s * d) % (span * 3)) - 350
        if px > W + 300:
            continue
        h = 40 * d * k
        col = [(160, 158, 88), (90, 106, 50), (182, 172, 100)][kind]
        r = np.random.RandomState(int(u * 1e6))
        for j in range(5):                                             # thin blades from one root, fanned and leaning back
            lean, tall = (j - 2) * 9 * d + r.uniform(-4, 4) * d - 7 * d, h * r.uniform(.6, 1.1)
            x0 = px + (j - 2) * 4 * d
            w = 2.6 * d
            q = np.array([(x0 - w, y), (x0 + lean * .45 - w * .8, y - tall * .55), (x0 + lean, y - tall), (x0 + lean * .45 + w * .8, y - tall * .5), (x0 + w, y)])
            cv2.fillPoly(img, [np.round(q * SS * 16).astype(np.int32)], col, cv2.LINE_AA, 4)


def sweep(img, blur, s):
    """The ground smeared by its own speed, nearer rows more (the horse, which the eye follows, stays sharp)."""
    y, step = HORIZON + 4, 8
    while y < H:
        k = int(blur * s * (y + step / 2 - HORIZON) / (GY - HORIZON) * .42 * SS)
        if k > 2:
            b = img[y * SS:(y + step) * SS]
            b[:] = cv2.blur(b, (k, 1), borderType=cv2.BORDER_REFLECT)
        y += step


def turf(img, tau, gx, gy, s, what):
    """Clods and dust from every push-off: they leave at the hoof, slower than the horse, and fall under gravity."""
    n0 = int(tau / PERIOD) - 3
    dust = img.copy()
    hit = False
    clods = []
    for n in range(n0, n0 + 5):
        for li, (name, (land, duty)) in enumerate(FALL.items()):
            for part, off in (('push', duty), ('strike', 0.0)):
                t0 = (n + land + off) * PERIOD
                a = tau - t0
                if a < 0 or a > 1.0:
                    continue
                L = duty * STRIDE
                x0 = ROOT[name[0]] + (-L / 2 if part == 'push' else L / 2) + 20
                gxn = x0 - SPEED * a                                      # the ground it left has gone back this far
                r = np.random.RandomState((n * 40 + li * 7 + (part == 'push')) % 99991)
                far = name[1] == 'F'
                for i in range(6 if part == 'push' else 3):               # low dust that spreads and thins
                    q = r.uniform(size=3)
                    rad = (26 + 34 * q[0]) * (1 + 4.2 * a) * (1 - a) ** .5
                    if what == 'dust' and a < .85 and rad > 4:
                        c = (gxn + 260 * a * q[1] - 44 * i, -rad * .35 - 90 * a * q[2] - (22 if far else 0))
                        P = (int((gx + c[0] * s) * SS), int((gy + c[1] * s) * SS))
                        if -400 < P[0] < (W + 300) * SS:
                            cv2.ellipse(dust, P, (int(rad * s * SS * 1.35), int(rad * s * SS * .8)), 0, 0, 360, (206, 184, 134), -1, cv2.LINE_AA)
                            hit = True
                if part == 'push' and what == 'clods':
                    for i in range(6):
                        q = r.uniform(size=5)
                        vx, vy = (-300 - 1500 * q[0]), -(1000 + 1500 * q[1])
                        y = -20 + vy * a + G * a * a / 2
                        if y < 0:
                            clods.append((gxn + vx * a, y, 9 + 15 * q[2], q[3] * 6 + a * 14 * (q[4] - .5), far))
    if hit:
        cv2.addWeighted(dust, .42, img, .58, 0, img)
    for x, y, r_, an, far in clods:
        P = np.array([rot((r_ * k, 0), an + v) for k, v in [(1, 0), (.75, 1.1), (1.1, 2.2), (.8, 3.3), (1.05, 4.4), (.7, 5.3)]]) + (x, y)
        q = np.round((P * s + (gx, gy)) * SS * 16).astype(np.int32)
        if q[:, 0].max() > 0 and q[:, 0].min() < W * SS * 16:
            cv2.fillPoly(img, [q], (70, 56, 38), cv2.LINE_AA, 4)
            cv2.polylines(img, [q], True, INK, 3, cv2.LINE_AA, 4)


def shadow(img, tau, gx, gy, s):
    """One shadow: small and pale in the air, dark under the hooves that bear weight."""
    ph = (tau / PERIOD) % 1.0
    b = Body(ph)
    up = max(0.0, wave(ph, .88))
    lay = img.copy()
    c = (int((gx - 230 * s) * SS), int((gy + 14) * SS))
    cv2.ellipse(lay, c, (int((690 - 110 * up) * s * SS), int((74 - 16 * up) * s * SS)), 0, 0, 360, (44, 52, 28), -1, cv2.LINE_AA)
    for n in FALL:
        J, co, a, planted, _ = leg(b, n, ph)
        h = max(0.0, -co[1] - 60) / 400
        if h < 1:
            r = 90 * (1 - h)
            cv2.ellipse(lay, (int((gx + co[0] * s) * SS), int((gy + 8) * SS)), (int(r * s * SS), int(r * .26 * s * SS)), 0, 0, 360,
                        (44, 52, 28), -1, cv2.LINE_AA)
    k = .5 - .1 * up
    cv2.addWeighted(lay, k, img, 1 - k, 0, img)


# ------------------------------------------------------------------------------------------------ checks
def check():
    bad, prev = [], None
    N = 480
    for i in range(N + 1):
        ph = i / N
        b = Body(ph % 1.0)
        now = {}
        for n in FALL:
            J, c, a, planted, over = leg(b, n, ph % 1.0)
            if over > 0:
                bad.append(f'{n} at {ph:.3f}: {over:.0f} units short')
            ground = c[1] + 60 * math.cos(a) + max(0, 62 * math.sin(a) if a > 0 else 26 * math.sin(-a))
            if ground > 12:
                bad.append(f'{n} at {ph:.3f}: hoof {ground:.0f} into the ground')
            if prev:
                jump = max(math.dist(p, q) for p, q in zip(J, prev[n][0]))
                if jump > 34:
                    bad.append(f'{n} at {ph:.3f}: joint jumps {jump:.0f}')
                da = abs(a - prev[n][2])
                if da > math.radians(9):
                    bad.append(f'{n} at {ph:.3f}: hoof snaps {math.degrees(da):.0f} degrees')
                if planted and prev[n][3] and a == 0 and prev[n][2] == 0:
                    slide = (c[0] - prev[n][1][0]) + STRIDE / N
                    if abs(slide) > .5:
                        bad.append(f'{n} at {ph:.3f}: slides {slide:.1f}')
            now[n] = (J, c, a, planted)
        prev = now
    return bad


# ------------------------------------------------------------------------------------------------ pictures
PLATE = [.35, .43, .51, .59, .67, .75, .83, .92, .0, .09, .18, .27]      # the plate's numbers 1-12


def small(img):
    return cv2.resize(img, (W, H), interpolation=cv2.INTER_AREA)


def sheet(out):
    ts = sorted(PLATE)
    hs = dict(zip(ts, simulate([1.0 * PERIOD * 3 + p * PERIOD for p in ts])))
    cells = []
    for i, p in enumerate(PLATE):
        img = np.full((760 * SS, 1000 * SS, 3), (214, 208, 196), np.uint8)
        cv2.line(img, (0, 690 * SS), (1000 * SS, 690 * SS), (120, 120, 110), 3)
        draw_horse(img, 590, 690, .42, p * PERIOD, hs[p])
        cells.append(cv2.resize(img, (316, 240), interpolation=cv2.INTER_AREA))
    rows = [np.hstack(cells[:6]), np.hstack(cells[6:])]
    ref = os.environ.get('REF')
    if ref:
        r = cv2.cvtColor(cv2.imread(ref), cv2.COLOR_BGR2RGB)
        r = cv2.resize(r, (316 * 6, int(r.shape[0] * 316 * 6 / r.shape[1])))
        h = r.shape[0] // 2
        rows = [r[:h], rows[0], r[h:], rows[1]]
    cv2.imwrite(out, cv2.cvtColor(np.vstack(rows), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 90])


# the clip: full speed, then slowed to a fifth to show the stride, then full speed again (the horse's own seconds)
def clock(n):
    taus, tau = [], 1.0
    for i in range(n):
        t = i / FPS
        k = 1 - .82 * (sm((t - 3.6) / .5) - sm((t - 8.0) / .5))
        taus.append((tau, k))
        tau += k / FPS
    return taus


def frame(place, tau, k, hair, i):
    s = .42
    dist = SPEED * tau
    blur = SPEED * k / FPS
    img = draw_place(place, dist, s, blur)
    draw_tufts(img, place[2], dist, s, blur)
    sweep(img, blur, s)
    gx = 612 + 16 * math.sin(i / FPS * .9)
    shadow(img, tau, gx, GY, s)
    turf(img, tau, gx, GY, s, 'dust')
    draw_horse(img, gx, GY, s, tau, hair)
    turf(img, tau, gx, GY, s, 'clods')
    return small(img)


def _job(a):
    global _PLACE
    cv2.setNumThreads(1)
    if '_PLACE' not in globals():
        _PLACE = make_place()
    return frame(_PLACE, *a)


def _old(a):
    """The kit's horse as it is today (mounts.py), same place on the ground, same size."""
    import body as B
    import kit
    import mounts as MO
    from PIL import Image
    tau, i = a
    B.SS = SS
    kit.install(B)
    B.SS = SS
    img = Image.fromarray(np.dstack([np.full((960 * SS, W * SS, 3), (214, 208, 196), np.uint8), np.full((960 * SS, W * SS), 255, np.uint8)]), 'RGBA')
    MO.Mount('horse').draw(img, B.Cam(1.0, W / 2, 960), 612, 800, .42, tau, 'gallop')
    return np.array(img.convert('RGB'))


def _vs(a):
    tau, hair, i = a
    cv2.setNumThreads(1)
    top = _old((tau, i))
    bot = np.full((960 * SS, W * SS, 3), (214, 208, 196), np.uint8)
    draw_horse(bot, 612, 800, .42, tau, hair)
    img = np.vstack([top, bot])
    for y in (800, 1760):
        cv2.line(img, (0, (y + 2) * SS), (W * SS, (y + 2) * SS), (120, 120, 110), 4)
    cv2.line(img, (0, 960 * SS), (W * SS, 960 * SS), INK, 8)
    for y, w in ((90, 'BEFORE'), (1050, 'NOW')):
        cv2.putText(img, w, (50 * SS, y * SS), cv2.FONT_HERSHEY_DUPLEX, 1.9 * SS, INK, 4 * SS, cv2.LINE_AA)
    return small(img)


def render(out, fn, jobs):
    from multiprocessing import Pool
    pr = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                           '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out],
                          stdin=subprocess.PIPE)
    said = 0
    with Pool(4) as pool:
        for i, f in enumerate(pool.imap(fn, jobs, chunksize=2)):
            pr.stdin.write(f.tobytes())
            pc = 100 * (i + 1) // len(jobs)
            if pc // 25 > said:
                said = pc // 25
                print(f'PROGRESS {said * 25}%', flush=True)
    pr.stdin.close()
    pr.wait()
    print('done', out, len(jobs), 'frames')


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'check':
        r = check()
        print('\n'.join(r[:30]) or 'gallop: all checks pass', f'\n{len(r)} problems')
    elif cmd == 'sheet':
        sheet(sys.argv[2])
    elif cmd == 'still':
        taus = [float(x) for x in sys.argv[3:]]
        hs = simulate(taus)
        cv2.imwrite(sys.argv[2], cv2.cvtColor(np.hstack([frame(make_place(), t, float(os.environ.get('K', 1)), h, 0) for t, h in zip(taus, hs)]), cv2.COLOR_RGB2BGR))
    elif cmd == 'clip':
        c = clock(int(FPS * 11))
        hs = simulate([t for t, _ in c])
        render(sys.argv[2], _job, [(t, k, h, i) for i, ((t, k), h) in enumerate(zip(c, hs))])
    elif cmd == 'versus':
        ts = [1.0 + (i / FPS if i < 90 else 3.0 + (i - 90) / FPS * .25) for i in range(210)]
        hs = simulate(ts)
        render(sys.argv[2], _vs, [(t, h, i) for i, (t, h) in enumerate(zip(ts, hs))])
