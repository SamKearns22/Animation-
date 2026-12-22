#!/usr/bin/env python3
"""MAP  dancer: a person who can really dance (Birthday, made again, 22 Dec 2026). For any film.

The old dancers were flat boxes: a pose held only hand places, a lean and a height. Here each dancer is a solid body
drawn flat: a chest block and a hips block on a bending spine (each turns, tips and shifts by itself), legs solved up
from feet fixed to the floor, arms of one length always, fingers, clothes that follow, and the film's approved heads
(shocking_cast) unchanged on top. Everything goes through one depth buffer (dancer_raster.c), so an arm in front of a
face, a leg behind a leg or four people in a heap are always layered right, with one ink line wherever a thing ends.

  SPEC ............ the four dancers' builds and clothes
  POSE ............ every number a pose can hold (see POSE below), pose() makes one, mirror() flips it, mix() blends two
  skeleton ........ the joints from a pose: hips and feet first, then legs, spine, chest, arms, head. Bones never stretch
  Mesh / build .... the solid shapes of one dancer from the joints
  Strands ......... hair and ties as weighted strands in time (gravity, their own weight, kept off the body)
  render .......... everyone in one picture: RGBA layer + who is where (for the seen / touching checks)
  capsules ........ the body as rounded rods in metres, for the clipping check

    python3 source/dancer.py sheet OUT.jpg [who]      every pose of dance_moves, one dancer

Units: 1 unit = 1.52 mm (the kit's). A person's own axes: x to our right, y up from the floor, z towards us.
"""
import ctypes
import hashlib
import math
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import shocking_cast as SC                      # noqa: E402  the approved heads and shirt fronts
from ink import curve, open_curve               # noqa: E402

U = 0.00152
INK = (24, 20, 22)
rad = math.radians


# ------------------------------------------------------------------------------------------------ the drawing engine
def _lib():
    src = os.path.join(HERE, 'dancer_raster.c')
    tag = hashlib.md5(open(src, 'rb').read()).hexdigest()[:10]
    so = os.path.join(tempfile.gettempdir(), f'dancer_raster_{tag}.so')
    if not os.path.exists(so):
        tmp = so + f'.{os.getpid()}'
        subprocess.run(['gcc', '-O3', '-march=native', '-ffast-math', '-shared', '-fPIC', '-o', tmp, src, '-lm'], check=True)
        os.replace(tmp, so)
    return ctypes.CDLL(so)


_L = _lib()
_c = lambda a: a.ctypes.data_as(ctypes.c_void_p)
_f = ctypes.c_float


# ------------------------------------------------------------------------------------------------ the dancers
def dk(c, k):
    return tuple(int(v * k) for v in c[:3])


SPEC = {
    'farage': dict(size=1.0, sh=100, chest=1.0, waist=1.0, hips=1.0, skin=SC.F_SKIN, jacket=(46, 96, 196), trousers=(42, 88, 182),
                   shirt=(246, 214, 220), tie=(226, 140, 170), shoe=(30, 24, 22), head_dy=0, cuff=(246, 214, 220)),
    'jenrick': dict(size=0.98, sh=100, chest=1.05, waist=1.12, hips=1.03, skin=SC.J_SKIN, jacket=(40, 50, 88), trousers=(36, 45, 80),
                    shirt=(246, 246, 246), tie=(40, 110, 66), shoe=(30, 24, 22), head_dy=-6, cuff=(246, 246, 246)),
    'tice': dict(size=1.03, sh=108, chest=1.05, waist=1.0, hips=1.0, skin=SC.T_SKIN, jacket=(52, 58, 72), trousers=(46, 52, 66),
                 shirt=(246, 246, 246), tie=(34, 160, 160), shoe=(30, 24, 22), head_dy=-2, cuff=(246, 246, 246)),
    'braverman': dict(size=0.95, sh=80, chest=0.86, waist=0.8, hips=1.03, skin=SC.S_SKIN, jacket=(206, 204, 198), trousers=(196, 194, 188),
                      shirt=(248, 246, 242), tie=None, shoe=(40, 36, 40), head_dy=-4, heel=26, cuff=(206, 204, 198)),
}
THIGH, SHIN, ANKLE_UP, ANKLE_BACK = 262.0, 250.0, 54.0, 50.0
UPPER, FORE = 196.0, 178.0
HIPW, LUMB, LOW, UPP = 50.0, 84.0, 62.0, 232.0   # hip joint out; the free spine; hips block above the joints; chest block
SHY = 186.0                                       # shoulder joint up the chest block


HEADART, TORSOART, HAIRS = dict(SC.HEADS), dict(SC.TORSOS), {}


def register(who, spec, head, torso, hair=()):
    """Another person for this kit: a build (SPEC), a head drawn by head(img, pen, sp, t, hx, hy) and a shirt front."""
    SPEC[who], HEADART[who], TORSOART[who], HAIRS[who] = spec, head, torso, hair


# ------------------------------------------------------------------------------------------------ turning
def Rx(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


def Ry(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def Rz(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def turn3(yaw, side, fwd):
    """yaw: front turns to our right; side: the top leans to our right; fwd: the top leans the way it faces."""
    return Rz(-rad(side)) @ Ry(rad(yaw)) @ Rx(rad(fwd))


def unit(v):
    v = np.asarray(v, float)
    return v / (np.linalg.norm(v) or 1e-9)


# ------------------------------------------------------------------------------------------------ the pose
# hips: hx, hz off the spot (units), hh the hip joints' height, h_yaw/h_side/h_fwd; chest: c_yaw/c_side/c_fwd (its own,
# not added to the hips'), cx/cz the chest slid across/forward on the spine; head: yaw/side/nod (its own), neck (units
# up, -20 sunk .. 15 long); sL/sR shoulders raised (units); feet fL/fR (x, z, yaw, heel off the floor deg, lift);
# kL/kR knees opened out (deg); aL/aR the hand from its shoulder (out, up, towards us) in arm lengths, eL/eR the
# elbow's way (out, up, towards us); oL/oR on the body instead: (0..1, place) with place a number: see SPOTS;
# gL/gR fingers (index curl, others' curl, spread, thumb out); wL/wR the hand's bend (out, up, towards us) and pL/pR the
# palm's way. Screen-left is L. Faces: mood, look (-1..1), nodface (down +).
POSE = dict(hx=0, hz=0, hh=536, h_yaw=0, h_side=0, h_fwd=0, c_yaw=0, c_side=0, c_fwd=2, cx=0, cz=0, yaw=0, side=0, nod=0, neck=0,
            sL=0, sR=0, fL=(-62, 0, -14, 0, 0), fR=(62, 0, 14, 0, 0), kL=0, kR=0,
            aL=(.2, -.95, .12), aR=(.2, -.95, .12), eL=(.6, -.2, -.8), eR=(.6, -.2, -.8),
            hipL=0., hipR=0., kneL=0., kneR=0., thiL=0., thiR=0., nekL=0., nekR=0.,
            gL=(.3, .4, .2, .3), gR=(.3, .4, .2, .3), wL=(0, 0, 0), wR=(0, 0, 0), pL=(-1, 0, .3), pR=(-1, 0, .3),
            look=0., mouth=0., mood='smug')
HAND = {'fist': (1., 1., 0., 0.), 'flat': (0., 0., .1, .25), 'jazz': (.05, .08, 1., 1.), 'soft': (.18, .35, .3, .5),
        'point': (0., 1., 0., .3), 'claw': (.45, .5, .7, .8), 'loose': (.3, .4, .2, .3)}


def pose(base=None, **k):
    q = dict(base or POSE)
    for n, v in k.items():
        if n in ('g',):
            q['gL'] = q['gR'] = HAND[v] if isinstance(v, str) else v
        elif n in ('gL', 'gR'):
            q[n] = HAND[v] if isinstance(v, str) else v
        elif n in ('a', 'e', 'w', 'p', 'k', 'on_hip', 'on_knee', 'on_thigh'):
            m = {'on_hip': 'hip', 'on_knee': 'kne', 'on_thigh': 'thi'}.get(n, n)
            q[m + 'L'] = q[m + 'R'] = v
        elif n not in q:
            raise KeyError(n)
        else:
            q[n] = v
    return q


def mirror(q):
    """The same pose the other way round."""
    o = dict(q)
    for n in ('hx', 'h_yaw', 'h_side', 'c_yaw', 'c_side', 'cx', 'yaw', 'side', 'look'):
        o[n] = -q[n]
    for n in list(q):
        if n.endswith('L') and n[:-1] + 'R' in q:
            o[n], o[n[:-1] + 'R'] = q[n[:-1] + 'R'], q[n]
    for n in ('fL', 'fR'):
        f = o[n]
        o[n] = (-f[0], f[1], -f[2]) + tuple(f[3:])
    return o


# ------------------------------------------------------------------------------------------------ the joints
def _two(a, b, l1, l2, pole, lo=0.0):
    """The middle joint between a and b (bones l1, l2) bent towards pole; b is pulled in when it is out of reach."""
    d = b - a
    n = np.linalg.norm(d)
    u = d / (n or 1e-9)
    m = min(max(n, abs(l1 - l2) + 2, lo), l1 + l2 - 0.8)
    b = a + u * m
    x = (l1 * l1 - l2 * l2 + m * m) / (2 * m)
    h = math.sqrt(max(0.0, l1 * l1 - x * x))
    p = np.asarray(pole, float)
    p = p - u * p.dot(u)
    if np.linalg.norm(p) < 1e-3:
        p = np.cross(u, (1, 0, 0))
    return a + u * x + unit(p) * h, b


def _foot(f, spec):
    """(ball, ankle, forward, up) of a foot (x, z, yaw, heel up, lift)."""
    x, z, yaw, heel, lift = f
    fw = np.array([math.sin(rad(yaw)), 0, math.cos(rad(yaw))])
    up = np.array([0, 1.0, 0])
    h = rad(heel)
    f2, u2 = fw * math.cos(h) - up * math.sin(h), up * math.cos(h) + fw * math.sin(h)
    ball = np.array([x, lift, z], float)
    return ball, ball - f2 * ANKLE_BACK + u2 * (ANKLE_UP + spec.get('heel', 0)), f2, u2


def skeleton(who, q, root=None):
    """Every joint of `who` in pose q, in units from the spot on the floor. root (3x3, pivot, to): the whole body turned
    over about pivot and put at `to` (someone falling or lying)."""
    s = SPEC[who]
    k = s['size']
    J = dict(who=who, q=q)
    Rp, Rc = turn3(q['h_yaw'], q['h_side'], q['h_fwd']), turn3(q['c_yaw'], q['c_side'], q['c_fwd'])
    P = np.array([q['hx'], q['hh'] * 1.0, q['hz']], float)
    hipw = HIPW * (.5 + .5 * s['hips'])
    feet = {sd: _foot(q['f' + sd], s) for sd in 'LR'}
    for _ in range(6):                                    # never a leg longer than itself: the hips come down
        bad = 0.0
        for sd, sg in (('L', -1), ('R', 1)):
            H = P + Rp @ np.array([sg * hipw, 0, 0])
            A = feet[sd][1]
            d2 = (THIGH + SHIN - 3) ** 2 - (H[0] - A[0]) ** 2 - (H[2] - A[2]) ** 2
            bad = max(bad, H[1] - (A[1] + math.sqrt(max(d2, 1e4))))
        if bad < .05:
            break
        P[1] -= bad
    J['P'], J['Rp'], J['Rc'] = P, Rp, Rc
    for sd, sg in (('L', -1), ('R', 1)):
        H = P + Rp @ np.array([sg * hipw, 0, 0])
        ball, A, f2, u2 = feet[sd]
        ya = rad(q['f' + sd][2] + sg * q['k' + sd])
        pole = np.array([math.sin(ya), .25, math.cos(ya)])
        Kn, A = _two(H, A, THIGH, SHIN, pole, lo=120)
        J['hip' + sd], J['kn' + sd], J['an' + sd], J['ball' + sd], J['ff' + sd], J['fu' + sd] = H, Kn, A, ball, f2, u2
    up_p, up_c = Rp[:, 1], Rc[:, 1]
    B0 = P + up_p * LOW
    d = unit(up_p + up_c)
    d = unit(d + (Rc[:, 0] * q['cx'] + Rc[:, 2] * q['cz']) / LUMB)
    T0 = B0 + d * LUMB
    J['B0'], J['T0'] = B0, T0
    N = T0 + up_c * UPP
    J['N'] = N
    lean = unit(up_c * .55 + np.array([0, 1, 0]) * .45 + np.array([math.sin(rad(q['side'])), 0, math.sin(rad(q['nod'])) * .8]) * .8)
    J['nk'] = lean
    J['H'] = N + lean * (146 + q['neck'] + s['head_dy']) + Rc[:, 2] * 8
    J['side'] = q['side']
    # arms
    L = UPPER + FORE
    for sd, sg in (('L', -1), ('R', 1)):
        m = np.array([sg, 1, 1.0])
        a = np.asarray(q['a' + sd], float)
        sh0 = T0 + Rc @ np.array([sg * s['sh'], SHY, -4])
        el_up = max(0.0, a[1] + .25) * 26 + q['s' + sd]   # the collar bone lifts with the arm, and comes in
        sh = sh0 + up_c * el_up - Rc[:, 0] * sg * max(0.0, el_up) * .28
        T = sh + a * m * L
        pole = np.asarray(q['e' + sd], float) * m
        hand_dir = None
        palm = np.asarray(q['p' + sd], float) * m
        bend = np.asarray(q['w' + sd], float) * m
        on = []
        for n in ('hip', 'kne', 'thi', 'nek'):
            u = q[n + sd]
            if u <= 0.001:
                continue
            if n == 'hip':                                # the heel of the hand on the hip bone, elbow out
                pt = P + Rp @ np.array([sg * (102 * s['hips'] + 14), 52, 22])
                hd, pm, po = Rp @ np.array([-sg * .55, -.55, .65]), Rp @ np.array([-sg, 0, 0]), np.array([sg * 1.0, .1, -.25])
            elif n in ('kne', 'thi'):
                kn, hp, an = J['kn' + sd], J['hip' + sd], J['an' + sd]
                t = .97 if n == 'kne' else .62
                ax = unit(kn - hp)
                nrm = unit(np.array([0, .8, .6]) - ax * ax.dot(np.array([0, .8, .6])))
                pt = hp + (kn - hp) * t + nrm * (50 if n == 'kne' else 60) - ax * 46
                hd, pm, po = unit(ax + np.array([0, -.15, .1])), -nrm, np.array([sg * 1.0, .35, -.2])
            else:                                         # behind the head, elbows wide
                pt = J['H'] + np.array([sg * 58, -10, -64])
                hd, pm, po = np.array([-sg * .8, .5, 0]), np.array([0, 0, 1.0]), np.array([sg * 1.0, .25, .15])
            on.append((u, pt, unit(po), unit(pm), unit(hd)))
        if on:                                            # two places at once (sliding thigh to knee): between them
            tot = sum(o[0] for o in on)
            pt, po, pm, hd = (sum(o[0] * o[i] for o in on) / tot for i in (1, 2, 3, 4))
            u = min(1.0, tot)
            T, pole, palm = T + (pt - T) * u, pole + (po - pole) * u, palm + (pm - palm) * u
            hand_dir = (hd, u)
        E, W = _two(sh, T, UPPER, FORE, pole, lo=95)
        fa = unit(W - E)
        ha = unit(fa + bend)
        if hand_dir is not None:
            ha = unit(ha * (1 - hand_dir[1]) + unit(hand_dir[0]) * hand_dir[1])
        pn = palm - ha * palm.dot(ha)
        if np.linalg.norm(pn) < .05:
            pn = np.cross(ha, (0, 1, .2))
        J['sh' + sd], J['el' + sd], J['wr' + sd], J['ha' + sd], J['pn' + sd] = sh, E, W, ha, unit(pn)
    if k != 1.0 or root is not None:
        for n, v in J.items():
            if isinstance(v, np.ndarray) and v.shape == (3,) and n not in DIRS:
                J[n] = v * k
    J['k'] = k
    J['headup'] = unit(np.array([math.sin(rad(q['side'])), math.cos(rad(q['side'])), 0]))
    if root is not None:
        R, pivot, to = root
        for n, v in list(J.items()):
            if isinstance(v, np.ndarray):
                if v.shape == (3, 3):
                    J[n] = R @ v
                elif n in DIRS:
                    J[n] = R @ v
                else:
                    J[n] = R @ (v - pivot) + to
    return J


DIRS = {'ffL', 'ffR', 'fuL', 'fuR', 'haL', 'haR', 'pnL', 'pnR', 'nk', 'headup'}


# ------------------------------------------------------------------------------------------------ solid shapes
PARTS = ['none', 'jacket', 'sleeveL', 'sleeveR', 'armpitL', 'armpitR', 'seat', 'legL', 'legR', 'crotchL', 'crotchR', 'shoeL', 'shoeR',
         'shirt', 'collar', 'neck', 'tie', 'head', 'crown', 'hair', 'cuffL', 'cuffR'] + [f'{a}{s}{i}' for s in 'LR' for a in ('hand',) for i in range(6)]
PID = {n: i for i, n in enumerate(PARTS)}
NP = len(PARTS)
GROUP = {n: i for i, n in enumerate(PARTS)}
for n in ('armpitL', 'armpitR'):
    GROUP[n] = GROUP['jacket']
for n in ('crotchL', 'crotchR'):
    GROUP[n] = GROUP['seat']
GROUP['crown'] = GROUP['hair']
CHAIN = {n: 100 + i for i, n in enumerate(PARTS)}         # one limb's own pieces never draw a line between them
for a, b in (('armpitL', 'sleeveL'), ('armpitR', 'sleeveR'), ('crotchL', 'legL'), ('crotchR', 'legR')):
    CHAIN[a] = CHAIN[b]
LIGHT = unit((-.5, .75, .55))


class Mesh:
    def __init__(self):
        self.P, self.UV, self.N, self.mat, self.part = [], [], [], [], []

    def grid(self, V, mat, part, closed=True, uv=None, shade=None):
        """V (n, m, 3): rings of points; closed: each ring joins up. part: a number, or one a ring gap."""
        V = np.asarray(V, float)
        n, m = V.shape[:2]
        dv = np.gradient(V, axis=0)
        du = (np.roll(V, -1, 1) - np.roll(V, 1, 1)) if closed else np.gradient(V, axis=1)
        nr = np.cross(du, dv)
        nr /= np.linalg.norm(nr, axis=2, keepdims=True) + 1e-9
        c = V.mean(1, keepdims=True)
        if closed and ((V - c) * nr).sum() < 0:
            nr = -nr
        i = np.arange(n - 1)[:, None]
        j = np.arange(m if closed else m - 1)[None, :]
        j2 = (j + 1) % m
        a, b, cc, d = (i, j), (i, j2), (i + 1, j2), (i + 1, j)
        ct = (n - 1) * j.size

        def tri(X):
            A, B, C, D = (np.broadcast_to(X[p], (n - 1, j.size, X.shape[2])).reshape(ct, -1) for p in (a, b, cc, d))
            return np.concatenate([np.stack([A, B, C], 1), np.stack([A, C, D], 1)])
        self.P.append(tri(V))
        self.N.append(tri(nr))
        self.UV.append(tri(uv) if uv is not None else np.zeros((2 * ct, 3, 2)))
        self.mat += [mat] * (2 * ct)
        pp = np.broadcast_to(np.asarray(part).reshape(-1, 1) if np.ndim(part) else np.asarray([[part]]), (n - 1, j.size)).ravel()
        self.part += list(pp) * 2

    def tube(self, pts, r, mat, part, m=18, flat=None, cap=(True, True)):
        """A tube through pts with radii r (a number or (across, deep) each); flat: the direction 'deep' points."""
        pts = np.asarray(pts, float)
        r = np.asarray(r, float)
        if r.ndim == 1:
            r = np.stack([r, r], 1)
        T = np.gradient(pts, axis=0)
        T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9
        ref = np.asarray(flat if flat is not None else (0, 0, 1.0), float)
        th = np.linspace(0, 2 * np.pi, m, endpoint=False)
        rings, parts = [], []
        prev = None
        for i, (p, t, (ra, rb)) in enumerate(zip(pts, T, r)):
            f = ref - t * ref.dot(t) if prev is None or flat is not None else prev - t * prev.dot(t)
            if np.linalg.norm(f) < 1e-2:
                f = np.cross(t, (0, 1.0, 0)) if abs(t[1]) < .9 else np.cross(t, (1.0, 0, 0))
            f = unit(f)
            prev = f
            g = np.cross(f, t)
            rings.append((p, g, f, ra, rb))
        out = []
        ring = lambda p, g, f, ra, rb: p + np.outer(np.cos(th) * ra, g) + np.outer(np.sin(th) * rb, f)
        pr = list(part) if np.ndim(part) else [part] * (len(pts) - 1)
        if cap[0]:
            p, g, f, ra, rb = rings[0]
            for a in (89, 62, 32):
                out.append(ring(p - T[0] * min(ra, rb) * math.sin(rad(a)), g, f, ra * math.cos(rad(a)), rb * math.cos(rad(a))))
                parts.append(pr[0])
        for i, q in enumerate(rings):
            out.append(ring(*q))
            if i < len(rings) - 1:
                parts.append(pr[i])
        if cap[1]:
            p, g, f, ra, rb = rings[-1]
            for a in (32, 62, 89):
                out.append(ring(p + T[-1] * min(ra, rb) * math.sin(rad(a)), g, f, ra * math.cos(rad(a)), rb * math.cos(rad(a))))
                parts.append(pr[-1])
        self.grid(np.array(out), mat, parts)


def bend(a, b, c, r=46.0, n=6):
    """The line a-b-c with the corner at b rounded: a limb's middle."""
    r1, r2 = min(r, np.linalg.norm(b - a) * .45), min(r, np.linalg.norm(c - b) * .45)
    p, q = b + unit(a - b) * r1, b + unit(c - b) * r2
    u = np.linspace(0, 1, n)[:, None]
    m = (1 - u) ** 2 * p + 2 * u * (1 - u) * (b * .82 + (p + q) * .09) + u ** 2 * q
    s1 = np.linspace(0, 1, 7)[:-1, None]
    s2 = np.linspace(0, 1, 7)[1:, None]
    return np.vstack([a + (p - a) * s1, m, q + (c - q) * s2])


def along(pts):
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
    return d / d[-1]


# the body's cross sections: height from the hip joints when standing straight, half width, half depth
BODY = [(-58, 60, 50), (-44, 90, 66), (-20, 104, 76), (10, 105, 78), (40, 99, 74), (70, 88, 66), (100, 80, 59), (128, 80, 58), (160, 88, 62),
        (205, 99, 69), (250, 107, 72), (290, 112, 68), (318, 112, 60), (338, 106, 54), (354, 88, 48), (366, 60, 43), (376, 44, 38)]
BY = np.array([b[0] for b in BODY], float)
TOP = LOW + LUMB + UPP


def _rings(J, ys, grow, s, hem=0.0, sway=(0, 0)):
    """Rings of the body at heights ys (hip joints 0), each on the bent spine; returns centres, across, towards-front, sizes."""
    k = J['k']
    P, B0, T0, Rp, Rc = J['P'], J['B0'], J['T0'], J['Rp'], J['Rc']
    out = []
    for y in ys:
        if y <= LOW:
            c, R = P + Rp[:, 1] * y * k, Rp
        elif y >= LOW + LUMB:
            c, R = T0 + Rc[:, 1] * (y - LOW - LUMB) * k, Rc
        else:
            u = (y - LOW) / LUMB
            t0, t1 = Rp[:, 1] * LUMB * k, Rc[:, 1] * LUMB * k
            c = B0 * (2 * u ** 3 - 3 * u ** 2 + 1) + t0 * (u ** 3 - 2 * u ** 2 + u) + T0 * (3 * u ** 2 - 2 * u ** 3) + t1 * (u ** 3 - u ** 2)
            M = Rp * (1 - u) + Rc * u
            R = np.stack([unit(M[:, 0]), unit(M[:, 1]), unit(M[:, 2])], 1)
        w = np.interp(y, BY, [b[1] for b in BODY])
        d = np.interp(y, BY, [b[2] for b in BODY])
        wz = max(0.0, 1 - abs(y - 110) / 90)
        hz = max(0.0, 1 - abs(y - 5) / 95)
        cz = 1 - wz - hz if wz + hz < 1 else 0
        f = (wz * s['waist'] + hz * s['hips'] + cz * s['chest']) / (wz + hz + cz)
        sc = (s['sh'] / 100.0) if y > 300 else 1.0
        w, d = (w * f * sc + grow) * k, (d * (.5 + .5 * f) + grow) * k
        out.append((c, R[:, 0], R[:, 2], w, d))
    return out


def _loft(rs, th):
    e = .86                                              # a little squarer than an oval
    c, s = np.cos(th), np.sin(th)
    X, Z = np.sign(s) * np.abs(s) ** e, np.sign(c) * np.abs(c) ** e
    return np.array([c0 + np.outer(X * w, ax) + np.outer(Z * d, az) for c0, ax, az, w, d in rs]), X


# ------------------------------------------------------------------------------------------------ painted cloth
class _PenCam:
    def __init__(self, at, px):
        self.P, self.s, self.z, self.k = at, 1.0, px, px

    def S(self, v):
        return v * self.k


class ArtPen:
    """burnham.Pen's own calls (poly, line, ell), onto any picture: at = (x, y) -> pixels. Line widths as the kit's."""
    def __init__(self, img, at, px, keep=None):
        self.img, self.d, self.at, self.px, self.keep = img, ImageDraw.Draw(img), at, px, keep
        self.cam = _PenCam(at, px)                       # (the people kit's heads ask the pen for its camera)

    def w(self, lw):
        return max(1, int(round(lw * .86 * self.px)))

    def poly(self, pts, fill, line=INK, lw=4):
        if self.keep and not self.keep(pts):
            return
        q = [self.at(*p) for p in pts]
        if fill is not None:
            self.d.polygon(q, fill=tuple(fill[:3]) + (255,))
        if line:
            self.d.line(q + [q[0], q[1]], fill=tuple(line[:3]) + (255,), width=self.w(lw), joint='curve')

    def ell(self, cx, cy, rx, ry, fill, line=INK, lw=4, rot=0, n=30):
        a = np.linspace(0, 2 * math.pi, n, endpoint=False)
        self.poly([(cx + rx * math.cos(t) * math.cos(rot) - ry * math.sin(t) * math.sin(rot),
                    cy + rx * math.cos(t) * math.sin(rot) + ry * math.sin(t) * math.cos(rot)) for t in a], fill, line, lw)

    def line(self, pts, colr=INK, lw=4):
        if self.keep and not self.keep(pts):
            return
        self.d.line([self.at(*p) for p in pts], fill=tuple(colr[:3]) + (255,), width=self.w(lw), joint='curve')


TEXPX, TW = 3.0, 132.0                                   # the painted front: pixels a unit; half its width
_TEX = {}
HEM = 418.0                                              # the jacket's length from the neck (just over the hip joints)


def front_art(who):
    """The jacket's front, painted flat once (the approved shirt, lapels, badge), then wrapped round the turning chest."""
    if ('f', who) in _TEX:
        return _TEX['f', who]
    s = SPEC[who]
    im = Image.new('RGBA', (int(2 * TW * TEXPX), int((HEM + 14) * TEXPX)), s['jacket'] + (255,))
    at = lambda x, y: ((x + TW) * TEXPX, (y + 14) * TEXPX)
    p = ArtPen(im, at, TEXPX, keep=(lambda pts: max(abs(q[0]) for q in pts) > 17.5) if s['tie'] else None)
    seam = dk(s['jacket'], .72)
    p.poly([(-48, -14), (48, -14), (26, 150), (3, 246), (-3, 246), (-26, 150)], s['shirt'], None)
    if s['tie']:
        for sg in (-1, 1):                               # the shirt collar's two points
            p.poly([(sg * 3, 6), (sg * 40, -13), (sg * 47, 22), (sg * 24, 44)], s['shirt'], INK, 1.9)
    sp = dict(jacket=s['jacket'], shirt=s['shirt'], tie=s['tie'], skin=s['skin'])
    TORSOART[who](None, p, sp, 0.0)
    for sg in (-1, 1):                                   # the pocket flaps
        p.poly([(sg * 46, 330), (sg * 92, 322), (sg * 94, 340), (sg * 48, 349)], s['jacket'], seam, 2.0)
        p.line([(sg * 66, 96), (sg * 60, 200), (sg * 64, 322)], seam, 1.6)
    p.line([(0, 246), (2, 262), (4, 280)], INK, 2.2)
    p.ell(-7, 256, 5.5, 5.5, dk(s['jacket'], .55), INK, 1.4)
    a = np.array(im)                                     # below the button the fronts curve away from each other
    m = Image.new('L', im.size, 0)
    cut = [at(4, 276), at(18, 320), at(40, 372), at(66, HEM + 4), at(-58, HEM + 4), at(-32, 372), at(-10, 320)]
    ImageDraw.Draw(m).polygon(cut, fill=255)
    a[np.array(m) > 0, 3] = 0
    _TEX['f', who] = a
    return a


def back_art(who):
    if ('b', who) not in _TEX:
        s = SPEC[who]
        im = Image.new('RGBA', (int(2 * TW * TEXPX), int((HEM + 14) * TEXPX)), s['jacket'] + (255,))
        p = ArtPen(im, lambda x, y: ((x + TW) * TEXPX, (y + 14) * TEXPX), TEXPX)
        seam = dk(s['jacket'], .72)
        p.line([(0, 10), (0, 300)], seam, 1.8)
        p.line([(0, 300), (3, HEM)], INK, 2.4)
        _TEX['b', who] = np.array(im)
    return _TEX['b', who]


def tie_art(who):
    if ('t', who) not in _TEX:
        s = SPEC[who]
        im = Image.new('RGBA', (int(40 * 4), int(236 * 4)), (0, 0, 0, 0))
        p = ArtPen(im, lambda x, y: ((x + 20) * 4, (y + 4) * 4), 4, keep=lambda pts: max(abs(q[0]) for q in pts) <= 17.5)
        TORSOART[who](None, p, dict(jacket=s['jacket'], shirt=s['shirt'], tie=s['tie'], skin=s['skin']), 0.0)
        _TEX['t', who] = np.array(im)
    return _TEX['t', who]


# ------------------------------------------------------------------------------------------------ one dancer's shapes
def _hand(m, J, sd, mat):
    k = J['k']
    a, n = J['ha' + sd], J['pn' + sd]
    sg = 1 if sd == 'R' else -1
    th = unit(np.cross(a, n)) * -sg                      # towards the thumb
    w = J['wr' + sd]
    ci, co, sp, to = J['q']['g' + sd]
    kn = w + a * 50 * k
    k = k * 1.2                                           # hands a touch large: they are read on a phone
    m.tube([w - a * 6 * k, w + a * 14 * k, w + a * 34 * k, kn], [(15 * k, 11 * k), (19 * k, 12 * k), (24 * k, 12 * k), (23 * k, 10 * k)], mat,
           PID['hand' + sd + '0'], 14, flat=n)
    for i, (off, ln) in enumerate(((17.5, 37), (6, 41), (-6, 38), (-17, 30))):
        c = ci if i == 0 else co
        d = unit(a + th * (off / 17.5) * (.05 + .36 * sp))
        ang = [rad(95 * c), rad(95 * c + 80 * c)]
        b = w + a * (47 - abs(off) * .15) * k + th * off * k
        seg = [b - a * 10 * k, b]
        x = b
        for g, l in zip((0.55 * ang[0], ang[0], ang[1]), (.4, .34, .3)):
            x = x + (d * math.cos(g) + n * math.sin(g)) * ln * l * k
            seg.append(x)
        m.tube(seg, np.array([7.6, 7.8, 7.6, 7.2, 6.2]) * k, mat, PID[f'hand{sd}{i + 1}'], 9)
    b = w + a * 14 * k + th * 15 * k
    d = unit(a * (1 - .35 * to) + th * (.25 + 1.0 * to) + n * (.55 - .45 * to))
    d2 = unit(d + a * .35 - th * .5 * (1 - to) + n * .4 * (1 - to))
    m.tube([b - d * 6 * k, b + d * 20 * k, b + d * 24 * k + d2 * 16 * k], np.array([9.5, 9.0, 7.0]) * k, mat, PID[f'hand{sd}5'], 9)


def _shoe(m, J, sd, spec, mat, sole):
    k = J['k']
    ball, f, u = J['ball' + sd], J['ff' + sd], J['fu' + sd]
    side = np.cross(u, f)
    heel = spec.get('heel', 0)
    pr = [(-80, 22, 40, heel), (-72, 28, 52, heel), (-50, 31, 60, heel * .95), (-26, 31, 54, heel * .7), (-6, 33, 42, heel * .25), (14, 34, 35, 0),
          (30, 30, 30, 0), (41, 18, 20, 0)]
    if heel:
        pr = [(a, b * .86, c, e) for a, b, c, e in pr]
    th = np.linspace(0, 2 * np.pi, 16, endpoint=False)
    out = []
    flip = min(1.0, max(0.0, J['q']['f' + sd][3]) / 60)
    for y, w, h, lift in pr:
        c = ball + f * y * k
        if y > 0:                                        # the toe stays on the floor when the heel comes up
            fl = np.array([f[0], 0, f[2]])
            c = ball + unit(f * (1 - flip) + unit(fl) * flip) * y * k
        X, Y = np.cos(th) * w, np.sin(th)
        Y = np.where(Y < 0, Y * 3, Y * (h - 3) + 0) + 3 + lift
        out.append(c + np.outer(X * k, side) + np.outer(np.maximum(Y, lift) * k, u))
    out = [out[0].mean(0) + (out[0] - out[0].mean(0)) * .05] + out + [out[-1].mean(0) + (out[-1] - out[-1].mean(0)) * .05]
    m.grid(np.array(out), mat, PID['shoe' + sd])
    if heel:
        b = ball - f * 66 * k
        m.tube([b + u * (heel + 6) * k, b + u * 3 * k], np.array([12, 7.0]) * k, mat, PID['shoe' + sd], 8)


def surface(J, s, x, y, off=0.0):
    """The point on the front of the chest at (x across, y down from the neck), off units proud of it."""
    c, ax, az, w, d = _rings(J, [TOP - y], 9 + off, s)[0]
    t = max(-.98, min(.98, x * J['k'] / w))
    return c + ax * t * w + az * d * math.cos(math.asin(t)) ** .9


def build(J, strands=None):
    """The dancer's solid shapes: (Mesh, colours) from the joints."""
    who = J['who']
    s = SPEC[who]
    k = J['k']
    m = Mesh()
    M = {n: i for i, n in enumerate(('jacket', 'front', 'back', 'trousers', 'shoe', 'shirt', 'skin', 'tie', 'hair', 'ends', 'cuff', 'far'))}
    # the hips and legs
    ys = np.array([-58, -50, -36, -15, 10, 40, 70, 95.0])
    V, _ = _loft(_rings(J, ys, 0, s), np.linspace(0, 2 * np.pi, 40, endpoint=False))
    m.grid(V, M['trousers'], PID['seat'])
    for sd in 'LR':
        H, Kn, A = J['hip' + sd], J['kn' + sd], J['an' + sd]
        inn = (J['P'] - H) * .10
        path = bend(H + inn, Kn, A - J['fu' + sd] * 14 * k, 34 * k)
        t = along(path)
        r = np.interp(t, [0, .12, .3, .46, .53, .62, .8, .93, 1], [60, 62, 56, 45, 43, 44, 39, 36, 39]) * k * (.45 + .55 * s['hips']) * (1 if who != 'braverman' else .92)
        m.tube(path, r, M['trousers'], [PID['crotch' + sd] if u < .13 else PID['leg' + sd] for u in t[:-1]], 22, cap=(True, False))
        _shoe(m, J, sd, s, M['shoe'], None)
    # the jacket: front painted, back plain, open below the button
    ys = np.r_[np.linspace(TOP - HEM, 60, 10), np.linspace(72, 160, 8), np.linspace(176, 300, 8), np.linspace(310, 374, 9)]
    rs = _rings(J, ys, 9, s)
    sw = J.get('hem', np.zeros(3))
    fl = []
    for y, (c, ax, az, w, d) in zip(ys, rs):              # the skirt of the jacket: flares a little and lags the hips
        u = max(0.0, (70 - y) / (70 - (TOP - HEM)))
        fl.append((c + sw * u ** 1.5, ax, az, w * (1 + .07 * u) + 5 * k * u, d * (1 + .10 * u) + 7 * k * u))
    th = np.linspace(-np.pi / 2, np.pi / 2, 31)
    V, X = _loft(fl, th)
    W = np.array([r[3] for r in fl])[:, None] / k
    uv = np.stack([(X[None, :] * W + TW) / (2 * TW), np.broadcast_to(((TOP - ys + 14) / (HEM + 14))[:, None], (len(ys), len(th)))], 2)
    m.grid(V, M['front'], PID['jacket'], closed=False, uv=uv)
    V2, X2 = _loft(fl, np.linspace(np.pi / 2, 3 * np.pi / 2, 31))
    uv2 = np.stack([(X2[None, :] * W + TW) / (2 * TW), uv[:, :, 1]], 2)
    m.grid(V2, M['back'], PID['jacket'], closed=False, uv=uv2)
    # arms
    for sd, sg in (('L', -1), ('R', 1)):
        S, E, Wr = J['sh' + sd], J['el' + sd], J['wr' + sd]
        inn = J['T0'] + J['Rc'][:, 1] * (SHY - 6) * k
        S0 = S + unit(inn - S) * 14 * k
        fa = unit(Wr - E)
        path = bend(S0, E, Wr - fa * 10 * k, 24 * k)
        t = along(path)
        b = .9 if who == 'braverman' else 1.0
        r = np.interp(t, [0, .15, .35, .5, .6, .85, 1], [40, 43, 39, 36, 35, 31, 32]) * k * b
        m.tube(path, r, M['jacket'], [PID['armpit' + sd] if u < .16 else PID['sleeve' + sd] for u in t[:-1]], 20, cap=(True, False))
        m.tube([Wr - fa * 24 * k, Wr - fa * 1 * k], np.array([25, 25]) * k * b, M['cuff'], PID['cuff' + sd], 14, cap=(False, True))
        _hand(m, J, sd, M['skin'])
    # neck and collar
    N, H = J['N'], J['H']
    up = unit(H - N)
    m.tube([N - J['Rc'][:, 1] * 22 * k, N + up * 30 * k, H - up * 30 * k], np.array([37, 34, 34]) * k * (1 if who != 'braverman' else .8), M['skin'], PID['neck'], 18)
    if s['tie']:
        cc = N - J['Rc'][:, 1] * 12 * k
        cu = unit(J['Rc'][:, 1] + up * .5)
        m.tube([cc, cc + cu * 27 * k], np.array([46, 42]) * k, M['shirt'], PID['collar'], 20, cap=(False, False))
        pts, sides = tie_line(J, strands)
        y = np.linspace(0, 1, len(pts))
        q = np.stack([pts - sides * 20 * k, pts, pts + sides * 20 * k], 1)
        uvt = np.stack([np.broadcast_to(np.array([0, .5, 1.0]), (len(pts), 3)), np.broadcast_to(y[:, None], (len(pts), 3))], 2)
        m.grid(q, M['tie'], PID['tie'], closed=False, uv=uvt)
    if strands and 'hair' in strands:
        for x, r0, tipc in strands['hair']:
            n = len(x)
            r = np.interp(np.linspace(0, 1, n), [0, .15, .6, .9, 1], [.8, 1, .95, .55, .12]) * r0 * k
            m.tube(x, np.stack([r, r * .62], 1), M['hair'], PID['hair'], 10)
    # colours: flat, with one darker tone on the side away from the light
    tex = [front_art(who), back_art(who)] + ([tie_art(who)] if s['tie'] else [])
    cols = [None] * len(M)
    def two(c, sh=.80):
        return tuple(c) + dk(c, sh)
    cols[M['jacket']] = two(s['jacket']) + (-.12, -1)
    cols[M['front']] = (100, 100, 100, 80, 80, 80, -.12, 0)
    cols[M['back']] = (100, 100, 100, 80, 80, 80, -.12, 1)
    cols[M['trousers']] = two(s['trousers']) + (-.05, -1)
    cols[M['shoe']] = two(s['shoe'], .7) + (-.05, -1)
    cols[M['shirt']] = two(s['shirt'], .86) + (-.3, -1)
    cols[M['skin']] = two(s['skin'], .86) + (-.15, -1)
    cols[M['tie']] = (100, 100, 100, 82, 82, 82, -2, 2)
    cols[M['hair']] = two(SC.S_HAIR, .72) + (-.1, -1)
    cols[M['ends']] = two(SC.S_HAIR_L, .8) + (-.1, -1)
    cols[M['cuff']] = two(s['cuff'], .85) + (-.2, -1)
    cols[M['far']] = two(s['jacket'], .7) + (2, -1)
    return m, np.array(cols, np.float32), tex


def tie_line(J, strands=None):
    """The tie's middle line and its across direction, lying down the shirt front or swinging (strands)."""
    s = SPEC[J['who']]
    if strands and 'tie' in strands:
        pts = strands['tie']
        u = np.linspace(0, 1, 24)
        n = np.linspace(0, 1, len(pts))
        pts = np.stack([np.interp(u, n, pts[:, i]) for i in range(3)], 1)
    else:
        pts = np.array([surface(J, s, 0, y, 7) for y in np.linspace(-4, 232, 24)])
    T = np.gradient(pts, axis=0)
    sd = np.cross(J['Rc'][:, 2], T)
    sd = -sd / (np.linalg.norm(sd, axis=1, keepdims=True) + 1e-9)
    sd = np.where((sd @ J['Rc'][:, 0])[:, None] < 0, -sd, sd)
    return pts, sd


# ------------------------------------------------------------------------------------------------ the head (approved art)
HAIRS.update({'farage': (SC.F_HAIR, SC.F_HAIR_D), 'jenrick': (SC.J_HAIR, SC.J_HAIR_D), 'tice': (SC.T_HAIR, SC.T_HAIR_L, SC.T_HAIR_D), 'braverman': ()})
BLINK = 'blink'


def _only_crown(p, hx, hy, hw, hh, part, col, dark, length=270, ends=None, wave=8):
    p.poly(SC._crown(hx, hy, hw, hh, part)[0], col, None)


def head_sprite(who, J, px, t, face):
    """The approved head drawn by its own code, tilted; its hair lags the head a little (face['lag'], units). Returns
    RGBA, its corner, the crown (hair only, for the ink) and the middle."""
    s = SPEC[who]
    c = J['cam'](J['H'])
    k = J['k'] * px / c[2]                                # px: the pixels a unit takes 1 m away
    up = J['headup']
    a = math.atan2(up[0], up[1])
    ca, sa = math.cos(a), math.sin(a)
    half = int(230 * k)
    x0, y0 = int(c[0]) - half, int(c[1]) - half
    ox, oy = c[0] - x0, c[1] - y0
    lag = face.get('lag', 0.0)
    q = J['q']
    hc = HAIRS[who]

    def at(x, y):
        return ox + (x * ca - y * sa) * k, oy + (x * sa + y * ca) * k
    im = Image.new('RGBA', (2 * half, 2 * half), (0, 0, 0, 0))
    p = ArtPen(im, at, k)
    if lag and hc:
        hh = 100.0

        def wrap(f):
            def g(pts, col, *a_, **k_):
                if col is not None and tuple(col[:3]) in hc:
                    pts = [(x + lag * max(0.0, (-y - 45) / hh) ** 1.2, y) for x, y in pts]
                return f(pts, col, *a_, **k_)
            return g
        p.poly, p.line = wrap(p.poly), wrap(p.line)
    sp = dict(skin=s['skin'], mood=face.get('mood', 'smug'), turn=max(-1.5, min(1.5, q['yaw'] / 24.0)),
              down=max(-1.2, min(1.2, q['nod'] / 14.0)), look=q['look'], blink=face.get('blink', False), who=who, laugh=face.get('laugh', False))
    if face.get('mouth'):
        sp['mouth'] = 'v:' + face['mouth']
    for n in ('lid', 'gaze_dy', 'brow_dy'):
        if n in face:
            sp[n] = face[n]
    keep = SC.long_hair_front
    SC.long_hair_front = _only_crown
    try:
        HEADART[who](im, p, sp, t, 0.0, 0.0)
    finally:
        SC.long_hair_front = keep
    crown = None
    if who == 'braverman':
        cr = Image.new('RGBA', im.size, (0, 0, 0, 0))
        hw, hh = 60, 88
        pts = SC._crown(0, 0, hw, hh, -hw * .22)[0]
        cp = ArtPen(cr, at, k)
        cp.poly(pts, SC.S_HAIR, SC.S_HAIR, 5.5)
        crown = np.array(cr)
    return np.array(im), (x0, y0), crown, c, half, k


# ------------------------------------------------------------------------------------------------ hair and ties in time
G = 9.81 / U


class Strands:
    """Hair and a tie as weighted strands, stepped through the dance in time order: they fall, they are flung, they are
    kept off the head and chest, and they settle. step(J, t, origin) -> what build() draws (units from the spot)."""
    DT = 1 / 240

    def __init__(self, who):
        self.who, self.t, self.x, self.prev = who, None, None, None
        self.spec = []                                   # (root on the head, first way it goes, length, points, radius, drag)
        if who == 'braverman':
            for sg in (-1, 1):                           # the front locks that frame the face, then the back
                for i, (rx, ry, rz, ln, r) in enumerate(((60, -8, 20, 262, 15), (66, 2, 4, 275, 17), (66, 6, -16, 280, 18))):
                    self.spec.append(((sg * rx, -ry, rz), (sg * .25, -1, .1), ln, 9, r, 2.4 + .3 * i))
            for i in range(7):
                a = (i - 3) / 3
                self.spec.append(((a * 54, 4 + 10 * (1 - a * a), -50 + 14 * a * a), (a * .1, -1, -.2), 285 - 14 * abs(a), 9, 20, 2.2 + .1 * i))

    def roots(self, J):
        up = J['headup']
        q = J['q']
        yaw = rad(q['yaw'] * .6)
        right = unit(np.cross(up, np.array([0, 0, 1.0])))
        fw = unit(np.cross(right, up))
        fw2, r2 = fw * math.cos(yaw) + right * math.sin(yaw), right * math.cos(yaw) - fw * math.sin(yaw)
        k = J['k']
        return [(J['H'] + (r2 * a[0] + up * a[1] + fw2 * a[2]) * k, unit(r2 * d[0] + up * d[1] + fw2 * d[2])) for a, d, *_ in self.spec]

    def step(self, J, t, origin=(0.0, 0.0)):
        """origin: where the spot is in the room (units), so travelling also drags the hair."""
        s = SPEC[self.who]
        k = J['k']
        o = np.array([origin[0], 0.0, origin[1]])
        ro = self.roots(J)
        R = np.array([r[0] for r in ro]).reshape(-1, 3) + o
        D = np.array([r[1] for r in ro]).reshape(-1, 3)
        nT = 9
        tie_rest = np.array([surface(J, s, 0, y, 7) for y in np.linspace(-4, 232, nT)]) + o if s['tie'] else None
        head, chest = J['H'] + o, (J['T0'] + J['Rc'][:, 1] * 100 * k + o, J['Rc'])
        now = dict(R=R, D=D, tie=tie_rest, head=head, c0=chest[0], Rc=J['Rc'])
        if self.x is None:
            n = 9
            self.x = np.array([[r + d * a[2] * k * i / (n - 1) for i in range(n)] for (r, d), a in zip([(R[i], D[i]) for i in range(len(R))], self.spec)]) if len(R) else np.zeros((0, n, 3))
            self.o = self.x.copy()
            self.tx = tie_rest.copy() if s['tie'] else None
            self.to = self.tx.copy() if s['tie'] else None
            self.t, self.prev = t, now
            self._run(now, now, .6, k)
            return self._out(now, o)
        T = t - self.t
        if T > 1e-6:
            self._run(self.prev, now, T, k)
        self.t, self.prev = t, now
        return self._out(now, o)

    def _run(self, a, b, T, k):
        n = max(1, int(round(T / self.DT)))
        dt = T / n
        L = np.array([sp[2] * k / 8 for sp in self.spec])[:, None] if self.spec else None
        for i in range(1, n + 1):
            u = i / n
            lerp = lambda q: a[q] + (b[q] - a[q]) * u
            if self.spec:
                R, D = lerp('R'), lerp('D')
                x, o = self.x, self.o
                v = (x - o) / dt
                new = x + (x - o) * (1 - 3.2 * dt) + np.array([0, -G, 0]) * dt * dt
                self.o, x = x, new
                hc, cc, Rc = lerp('head'), lerp('c0'), lerp('Rc')
                for _ in range(6):
                    x[:, 0] = R
                    x[:, 1] += (R + D * L - x[:, 1]) * .10
                    for j in range(8):
                        d = x[:, j + 1] - x[:, j]
                        q = np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
                        e = d * (1 - L / q)
                        if j == 0:
                            x[:, 1] -= e
                        else:
                            x[:, j] += e * .5
                            x[:, j + 1] -= e * .5
                self._off(x[:, 1:], hc, np.eye(3), np.array([66, 96, 66]) * k)
                self._off(x[:, 1:], cc, Rc, np.array([112, 150, 82]) * k)
                y = x[:, 1:] - hc                        # never a beard: hair flung across the face slides off to its own side
                face = (np.abs(y[..., 0]) < 60 * k) & (y[..., 1] > -112 * k) & (y[..., 1] < 70 * k) & (y[..., 2] > 0)
                own = np.where(R[:, 0] >= hc[0], 1.0, -1.0)[:, None]
                x[:, 1:, 0] += np.where(face, (hc[0] + own * 62 * k - x[:, 1:, 0]) * .25, 0)
                self.x = x
            if self.tx is not None:
                rest = lerp('tie')
                Rc = b['Rc']
                x, o = self.tx, self.to
                new = x + (x - o) * (1 - 5.5 * dt) + np.array([0, -G, 0]) * dt * dt
                self.to, x = x, new
                l = np.linalg.norm(np.diff(rest, axis=0), axis=1)
                for _ in range(6):
                    x[0], x[1] = rest[0], rest[1]
                    for j in range(1, len(x) - 1):
                        d = x[j + 1] - x[j]
                        e = d * (1 - l[j] / (np.linalg.norm(d) + 1e-9))
                        w = 0 if j == 1 else .5
                        x[j] += e * w
                        x[j + 1] -= e * (1 - w)
                for j in range(1, len(x) - 1):               # silk is a little stiff: it bends, it never crumples
                    x[j + 1] += ((2 * x[j] - x[j - 1]) - x[j + 1]) * .16
                f = Rc[:, 2]
                g = ((x - rest) * f).sum(1)                  # never through the shirt
                hit = g < 0
                x[hit] -= f * g[hit][:, None]
                self.tx = x

    @staticmethod
    def _off(x, c, R, r):
        """Push points out of a rounded block (centre c, axes R, half sizes r)."""
        q = (x - c) @ R / r
        n = np.linalg.norm(q, axis=-1, keepdims=True)
        x += np.where(n < 1, (q / (n + 1e-9) - q) * r, 0) @ R.T

    def _out(self, now, o):
        out = {}
        if self.spec:
            out['hair'] = [(np.array(_smooth(self.x[i] - o)), sp[4], None) for i, sp in enumerate(self.spec)]
        if self.tx is not None:
            out['tie'] = self.tx - o
        return out


def _smooth(x, n=3):
    """More points on a strand, on a smooth curve through its own."""
    p = np.vstack([2 * x[0] - x[1], x, 2 * x[-1] - x[-2]])
    out = []
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1:i + 3]
        for u in np.linspace(0, 1, n, endpoint=False):
            out.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    return out + [x[-1]]


# ------------------------------------------------------------------------------------------------ the picture
class Cam:
    """The film's camera (shocking.Cam3: focal length in px of a 1080 wide frame, height, horizon row) at `scale`."""
    def __init__(self, foc=1400.0, h=1.6, horizon=820.0, cx=540.0, scale=1.0, shift=(0.0, 0.0)):
        self.foc, self.h, self.horizon, self.cx, self.scale, self.shift = foc, h, horizon, cx, scale, shift

    def pts(self, W):
        W = np.asarray(W, float)
        z = np.maximum(W[..., 2], .05)
        return np.stack([(self.cx + self.shift[0] + self.foc * W[..., 0] / z) * self.scale,
                         (self.horizon + self.shift[1] + self.foc * (self.h - W[..., 1]) / z) * self.scale, z], -1)


def to_world(p, X, Z):
    p = np.asarray(p, float)
    return np.stack([X + p[..., 0] * U, p[..., 1] * U, Z - p[..., 2] * U], -1)


def render(size, cam, people, t=0.0, line=1.0):
    """people: dicts (J, X, Z, face, strands). size (w, h) px already at cam.scale. Returns (RGB, id buffer, depth):
    id = 0 empty, else 1000 * (person + 1) + part, negative = ink over the background."""
    W, H = size
    zb = np.full((H, W), 1e9, np.float32)
    ib = np.zeros((H, W), np.int32)
    cb = np.zeros((H, W, 3), np.uint8)
    lo, hi = np.array([W, H]), np.array([0, 0])
    npart = NP * len(people) + 1
    cls, grp, chn = np.ones(npart + NP, np.int32), np.zeros(npart + NP, np.int32), np.zeros(npart + NP, np.int32)
    for i, pr in enumerate(people):
        J, X, Z = pr['J'], pr['X'], pr['Z']
        base = i * NP
        J['cam'] = lambda p, X=X, Z=Z: cam.pts(to_world(p, X, Z))
        m, cols, tex = build(J, pr.get('strands'))
        P = np.concatenate(m.P)
        S = cam.pts(to_world(P, X, Z))
        nl = (np.concatenate(m.N) @ LIGHT).astype(np.float32)
        uv = np.concatenate(m.UV).astype(np.float32)
        ti, off, data = [], 0, []
        for a in tex:
            ti += [off, a.shape[1], a.shape[0]]
            data.append(a.ravel())
            off += a.size
        S32 = S.reshape(-1, 9).astype(np.float32)
        mat, part = np.array(m.mat, np.int32), np.array(m.part, np.int32) + base
        _L.raster(len(S32), _c(S32), _c(uv), _c(nl), _c(mat), _c(part), _c(cols), _c(np.array(ti, np.int32)), _c(np.concatenate(data)), W, H, _c(zb), _c(ib), _c(cb))
        b = S.reshape(-1, 3)
        im, (x0, y0), crown, c, half, k = head_sprite(J['who'], J, cam.foc * cam.scale * U, t, pr.get('face', {}))
        zc = c[2] - 34 * U
        if pr.get('back'):
            im = back_head(J, im.shape, c, x0, y0, k)
        im = np.ascontiguousarray(im)
        if crown is not None:
            crown = np.ascontiguousarray(crown)
            _L.card(_c(crown), 2 * half, 2 * half, x0, y0, _f(zc + 16 * U), _f(0), _f(c[0]), _f(c[1]), _f(1), _f(1), PID['crown'] + base, PID['neck'] + base, W, H, _c(zb), _c(ib), _c(cb))
        _L.card(_c(im), 2 * half, 2 * half, x0, y0, _f(zc), _f(45 * U), _f(c[0]), _f(c[1]), _f(80 * k), _f(115 * k), PID['head'] + base, PID['neck'] + base, W, H, _c(zb), _c(ib), _c(cb))
        lo = np.minimum(lo, np.minimum(b[:, :2].min(0), (x0, y0)))
        hi = np.maximum(hi, np.maximum(b[:, :2].max(0), (x0 + 2 * half, y0 + 2 * half)))
        for n, j in PID.items():
            cls[base + j] = 0 if n in ('head', 'none') else 1
            grp[base + j] = base + GROUP[n]
            chn[base + j] = base + CHAIN[n]
    lo, hi = np.clip(lo.astype(int) - 8, 0, (W, H)), np.clip(hi.astype(int) + 8, 0, (W, H))
    r = 1.55 * line * cam.scale * cam.foc / 1400 * 2.9
    _L.ink(W, H, int(lo[0]), int(lo[1]), int(hi[0]), int(hi[1]), _c(zb), _c(ib), _c(cb), _c(cls), _c(grp), _c(chn), _f(26 * U), _f(r * .95), _f(r * .72),
           _c(np.array(INK, np.uint8)), 0)
    return cb, ib, zb


def back_head(J, shape, c, x0, y0, k):
    """The head from behind (a spin's two or three drawings): the hair's own colour, the ears, the nape."""
    who = J['who']
    s = SPEC[who]
    im = Image.new('RGBA', (shape[1], shape[0]), (0, 0, 0, 0))
    p = ArtPen(im, lambda x, y: (c[0] - x0 + x * k, c[1] - y0 + y * k), k)
    hw, hh = SC.CAST[who]['hw'], SC.CAST[who]['hh']
    hair = {'farage': SC.F_HAIR, 'jenrick': SC.J_HAIR, 'tice': SC.T_HAIR, 'braverman': SC.S_HAIR}[who]
    for sg in (-1, 1):
        p.poly(curve([(sg * (hw - 4), -26), (sg * (hw + 16), -30), (sg * (hw + 18), 4), (sg * (hw - 2), 26)], 4), s['skin'], INK, 2.4)
    p.poly(curve([(-hw, -10), (-hw * .8, -hh * .9), (0, -hh * 1.2), (hw * .8, -hh * .9), (hw, -10), (hw * .8, hh * .8), (0, hh), (-hw * .8, hh * .8)], 5), s['skin'], INK, 2.6)
    b = hh * (.5 if who != 'braverman' else 1.05)
    p.poly(curve([(-hw - 3, 0), (-hw * .84, -hh * .92), (0, -hh * 1.24), (hw * .84, -hh * .92), (hw + 3, 0), (hw * .72, b), (0, b + 12), (-hw * .72, b)], 5), hair, INK, 2.6)
    for x in (-.45, -.15, .15, .45):
        p.line(open_curve([(x * hw * .7, -hh), (x * hw * 1.2, -hh * .3), (x * hw, b - 14)], 4), dk(hair, .8), 1.6)
    return np.array(im)


def flat(cb, ib, bg, scale=2):
    """The dancers over a background (RGB array the same size), brought down to size."""
    out = np.where((ib != 0)[..., None], cb, bg).astype(np.uint8)
    return Image.fromarray(out).resize((out.shape[1] // scale, out.shape[0] // scale), Image.BOX) if scale > 1 else Image.fromarray(out)


# ------------------------------------------------------------------------------------------------ touching
def capsules(J, X, Z):
    """The body as rounded rods: name -> (from, to, radius) in metres of the room."""
    k = J['k']
    w = lambda p: to_world(p, X, Z)
    r = lambda v: v * k * U
    out = {}
    for sd in 'LR':
        out['thigh' + sd] = (w(J['hip' + sd]), w(J['kn' + sd]), r(48))
        out['shin' + sd] = (w(J['kn' + sd]), w(J['an' + sd]), r(36))
        out['foot' + sd] = (w(J['ball' + sd] - J['ff' + sd] * 60 * k + J['fu' + sd] * 24 * k), w(J['ball' + sd] + J['ff' + sd] * 34 * k + J['fu' + sd] * 18 * k), r(20))
        out['arm' + sd] = (w(J['sh' + sd]), w(J['el' + sd]), r(36))
        out['fore' + sd] = (w(J['el' + sd]), w(J['wr' + sd]), r(30))
        out['hand' + sd] = (w(J['wr' + sd]), w(J['wr' + sd] + J['ha' + sd] * 50 * k), r(16))
    for n, sx in (('L', -1), ('R', 1)):
        out['hips' + n] = (w(J['P'] + J['Rp'] @ np.array([sx * 38, -5, 0]) * k), w(J['P'] + J['Rp'] @ np.array([sx * 24, 60, 0]) * k), r(62))
        out['chest' + n] = (w(J['T0'] + J['Rc'] @ np.array([sx * 30, 20, 0]) * k), w(J['T0'] + J['Rc'] @ np.array([sx * 40, 150, 0]) * k), r(62))
    out['head'] = (w(J['H'] - J['headup'] * 30 * k), w(J['H'] + J['headup'] * 30 * k), r(72))
    return out


def rods_gap(a, b):
    """The gap (metres, negative = overlap) between two rounded rods."""
    p1, q1, r1 = a
    p2, q2, r2 = b
    d1, d2, r = q1 - p1, q2 - p2, p1 - p2
    A, E, f = d1 @ d1 + 1e-12, d2 @ d2 + 1e-12, d2 @ r
    c, b_ = d1 @ r, d1 @ d2
    den = A * E - b_ * b_
    s = min(1, max(0, (b_ * f - c * E) / den)) if den > 1e-12 else 0
    tt = (b_ * s + f) / E
    if tt < 0:
        tt, s = 0, min(1, max(0, -c / A))
    elif tt > 1:
        tt, s = 1, min(1, max(0, (b_ - c) / A))
    return float(np.linalg.norm(p1 + d1 * s - p2 - d2 * tt) - r1 - r2)


NEAR = [('arm', 'chest'), ('arm', 'head'), ('shin', 'foot'), ('thigh', 'hips'), ('hand', 'fore'), ('foot', 'foot')]


def clashes(people, deep=.035, skip=()):
    """What passes through what among solved dancers [(name, J, X, Z)]: (a, part, b, part, metres deep), worst first.
    One dancer's own neighbouring parts (a shoulder on its chest, a hand resting on a knee) are not counted."""
    caps = [(n, capsules(J, X, Z), J) for n, J, X, Z in people]
    out = []
    for i, (a, ca, Ja) in enumerate(caps):
        for sd in 'LR':                                  # his own hands and forearms through his own body
            for p in ('fore' + sd, 'hand' + sd):
                for o in ('head', 'chestL', 'chestR', 'hipsL', 'hipsR', 'thighL', 'thighR'):
                    rest = max(Ja['q'][c + sd] for c in ('hip', 'kne', 'thi', 'nek'))
                    if rest > .05 and (o[:4] in ('hips', 'thig') or o == 'head'):
                        continue
                    g = rods_gap(ca[p], ca[o])
                    if g < -deep:
                        out.append((a, p, a, o, -g))
        for b, cb, Jb in caps[i + 1:]:
            if (a, b) in skip or (b, a) in skip:
                continue
            if np.linalg.norm(ca['hipsL'][0] - cb['hipsL'][0]) > 2.6:
                continue
            for p, u in ca.items():
                for o, v in cb.items():
                    if np.linalg.norm((u[0] + u[1] - v[0] - v[1]) / 2) > .9:
                        continue
                    g = rods_gap(u, v)
                    if g < -deep:
                        out.append((a, p, b, o, -g))
    return sorted(out, key=lambda x: -x[4])
