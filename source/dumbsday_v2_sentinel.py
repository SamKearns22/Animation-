#!/usr/bin/env python3
"""Dumbsday: the Sentinels, giant robots in the smoke behind the heroes and behind Doom (refs: references/dumbsday/
trailer-01-sentinels-close, trailer-59-sentinel-hands, 03-doom-sentinels-hd, trailer-46/47 wide). Started from
Prepper Minister's robot (source/prepper_robot.py: a real 3D figure of ellipsoids and tapered limbs, drawn in the house
style: flat metal in three tones, one outline), COPIED here rather than imported (the freeze: new work never loads a
finished film's file), and rebuilt to the trailer's Sentinel:

What the references show, and where each is drawn:
- a heavy humanoid of weathered dark bronze-grey metal, much bulkier than the Centurion (`chest`, `belly`, `pelvis`);
- the head: a rounded helmet (`helm`) over a humanlike metal face (`face`) with a heavy brow (`brow`), two deep-set
  GLOWING GREEN eyes (`eyeL`, `eyeR`), cheek plates (`cheek*`) and a slotted mouth grille (`grille`);
- a ribbed collar round the neck (`collar`) and broad layered shoulder plates (`shoulder*`, `pauldron*`);
- vents across the chest (`vent*`), a segmented waist (`rib*`);
- long arms with heavy forearms (`fore*`) ending in big open five-fingered hands (`palm*`, `finger*`) whose palms hold a
  GLOWING warm-white core (`core*`; trailer-01, -59);
- thick plated legs (`thigh*`, `shin*`) on broad feet (`foot*`).
They are 18 m tall (`HEIGHT`), seen only far off in haze (rule 3's murk, Sam's Q5): every part is tinted towards the
haze colour with distance (outline too), the glowing eyes and palms least, so they read as lights through the smoke.

Their only moves (Sam's acting list): a slow sway (`sway`), and in shot 8 a sag (`sag`): shoulders drop, heads tip
down, hands sink.

    python3 source/dumbsday_v2_sentinel.py sheet OUT.jpg    one Sentinel alone: front, three-quarter, side; and sagging
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import burnham as B              # noqa: E402
from ed import INK               # noqa: E402

HEIGHT = 18.0                     # the giants' height in the film (m)
BUILT = 2.1                       # the figure is built at this height, then scaled up
METAL = ((104, 98, 88), (66, 63, 58), (160, 152, 136))            # lit, shadow, highlight: weathered bronze-grey
METAL_D = ((78, 75, 70), (50, 48, 46), (122, 116, 104))           # the darker plates (face, waist, neck, joints)
SLOT = ((26, 28, 26), (18, 20, 18), (50, 54, 50))
GREEN, GREEN_L = (96, 236, 130), (214, 255, 220)                  # the eyes (trailer-01: green)
CORE, CORE_L = (255, 226, 160), (255, 250, 232)                   # the palm cores (warm white)
UPPER, FORE = 0.34, 0.33
THIGH, SHIN = 0.5, 0.46


# ------------------------------------------------------------------------------------------------ maths (copied)
def _n(v):
    v = np.asarray(v, float)
    n = np.linalg.norm(v)
    return v / n if n > 1e-9 else v


def rot(axis, ang):
    """Rotation matrix about a unit axis (Rodrigues)."""
    a = _n(axis)
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + math.sin(ang) * K + (1 - math.cos(ang)) * K @ K


def yaw_m(deg):
    """Local (x right, y up, z forward) to world for a body facing `deg` (0 = north, 90 = east)."""
    r = math.radians(deg)
    fwd = np.array([math.sin(r), 0.0, math.cos(r)])
    right = np.array([math.cos(r), 0.0, -math.sin(r)])
    return np.column_stack([right, [0.0, 1.0, 0.0], fwd])


def ik(root, target, l1, l2, pole):
    root, target = np.asarray(root, float), np.asarray(target, float)
    d = target - root
    dist = min(max(np.linalg.norm(d), 1e-6), (l1 + l2) * 0.999)
    dn = _n(d)
    end = root + dn * dist
    a = (l1 * l1 - l2 * l2 + dist * dist) / (2 * dist)
    h = math.sqrt(max(l1 * l1 - a * a, 0.0))
    pl = np.asarray(pole, float)
    pl = _n(pl - dn * float(np.dot(pl, dn)))
    return root + dn * a + pl * h, end


STAND = dict(pos=(0.0, 0.0), yaw=0.0, lean=0.0, tilt=0.0, head_yaw=0.0, head_pitch=0.0, drop=0.0,
             handR=(0.42, 0.9, 0.16), handL=(-0.42, 0.9, 0.16), poleR=(0.6, 0.0, -1.0), poleL=(-0.6, 0.0, -1.0),
             footR=(0.15, 0.08, 0.03), footL=(-0.15, 0.08, 0.03))


def pose(**kw):
    p = dict(STAND)
    p.update(kw)
    return p


def sway(t, phase=0.0):
    """The slow sway: a giant's weight shifting, one cycle in about 6 s (small: 1.2 degrees side to side)."""
    w = 2 * math.pi * (t / 6.2 + phase)
    return dict(tilt=1.2 * math.sin(w), lean=0.6 * math.sin(w * 0.5 + 1.0), head_yaw=3.0 * math.sin(w * 0.7 + phase))


def sag(k):
    """Shot 8 (the acting list: "shoulders sag, heads tip down"), k 0..1: the shoulders drop, the head tips forward,
    the hands sink and come in, the back rounds a little."""
    k = max(0.0, min(1.0, k))
    return dict(drop=0.06 * k, head_pitch=24.0 * k, lean=7.0 * k,
                handR=(0.32, 0.92 - 0.1 * k, 0.16 + 0.04 * k), handL=(-0.32, 0.92 - 0.1 * k, 0.16 + 0.04 * k))


def skeleton(p):
    """Joints at the built size, about the origin (the giant's own frame turned to its facing)."""
    W = yaw_m(p['yaw'])
    hipC = np.array([0.0, 1.05, 0.0])
    U = rot([1, 0, 0], math.radians(p['lean'])) @ rot([0, 0, 1], math.radians(-p['tilt']))
    def up(v):
        return hipC + U @ (np.asarray(v, float) - hipC)
    J = {'hipC': hipC}
    dr = p.get('drop', 0.0)
    for s, sg in (('R', 1), ('L', -1)):
        J['hip' + s] = np.array([sg * 0.14, 1.02, 0.0])
        J['sh' + s] = up([sg * 0.36, 1.6 - dr, 0.0])
        J['hand' + s] = up(p['hand' + s])
        J['el' + s], J['wr' + s] = ik(J['sh' + s], J['hand' + s], UPPER, FORE, U @ np.asarray(p['pole' + s], float))
        J['knee' + s], J['ankle' + s] = ik(J['hip' + s], p['foot' + s], THIGH, SHIN, [sg * 0.15, 0.1, 1.0])
    J['chest'] = up([0, 1.44, 0])
    J['neck'] = up([0, 1.70 - dr * 0.5, 0.02])
    H = U @ rot([0, 1, 0], math.radians(-p['head_yaw'])) @ rot([1, 0, 0], math.radians(p['head_pitch']))
    J['head'] = J['neck'] + H @ np.array([0, 0.19, 0.03])
    return {k: W @ v for k, v in J.items()}, {'chest': W @ U, 'head': W @ H, 'root': W}


def _ell(c, R, ax, n=9, e=1.0, taper=0.0):
    """Points and normals on a (super)ellipsoid: centre c, frame R (columns x, y, z), semi-axes ax."""
    pts, nrm = [], []
    for i in range(n + 1):
        th = -math.pi / 2 + math.pi * i / n
        for k in range(2 * n):
            ph = 2 * math.pi * k / (2 * n)
            ct, st, cp, sp_ = math.cos(th), math.sin(th), math.cos(ph), math.sin(ph)
            sgn = lambda v: math.copysign(abs(v) ** e, v)
            w = 1.0 - taper * (0.5 - 0.5 * st)
            x, y, z = ax[0] * sgn(ct) * sgn(cp) * w, ax[1] * sgn(st), ax[2] * sgn(ct) * sgn(sp_) * w
            pts.append(c + R @ np.array([x, y, z]))
            nrm.append(R @ _n([x / ax[0] ** 2, y / ax[1] ** 2, z / ax[2] ** 2]))
    return np.array(pts), np.array(nrm)


def _seg(a, b, r0, r1, n=8):
    """A tapered limb from a to b with rounded ends (radius r0 at a, r1 at b)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    ax = _n(b - a)
    ref = np.array([0, 0, 1.0]) if abs(ax[2]) < 0.9 else np.array([1.0, 0, 0])
    u = _n(np.cross(ax, ref))
    v = np.cross(ax, u)
    pts, nrm = [], []
    for cen, r, sg in ((a, r0, -1), (b, r1, 1)):
        for i in range(n + 1):
            th = math.pi / 2 * i / n
            for k in range(2 * n):
                ph = 2 * math.pi * k / (2 * n)
                d = (u * math.cos(ph) + v * math.sin(ph)) * math.cos(th) + ax * sg * math.sin(th)
                pts.append(cen + d * r)
                nrm.append(d)
    return np.array(pts), np.array(nrm)


class Part:
    def __init__(self, name, pts, nrm, tone, lw=1.6, glow=False):
        self.name, self.pts, self.nrm, self.tone, self.lw, self.glow = name, pts, nrm, tone, lw, glow
        self.c = pts.mean(axis=0)


# ------------------------------------------------------------------------------------------------ the Sentinel
def parts(p):
    """Every part at the built size (2.1 m) about the origin."""
    J, Fr = skeleton(p)
    C, H, R0 = Fr['chest'], Fr['head'], Fr['root']
    out = []
    X = lambda v: np.asarray(v, float)
    def add(name, pn, tone, **kw):
        out.append(Part(name, pn[0], pn[1], tone, **kw))
    hipC = J['hipC']
    add('pelvis', _ell(hipC + R0 @ X([0, -0.02, 0]), R0, (0.2, 0.1, 0.14), e=0.6), METAL)
    for i in range(3):
        add(f'rib{i}', _ell(hipC + C @ X([0, 0.1 + 0.07 * i, 0]), C, (0.18, 0.04, 0.13), n=7, e=0.7), METAL_D)
    add('belly', _ell(J['chest'] + C @ X([0, -0.17, 0.02]), C, (0.24, 0.11, 0.15), e=0.6), METAL)
    add('chest', _ell(J['chest'], C, (0.36, 0.22, 0.2), e=0.5, taper=0.3), METAL)
    for i in range(3):                                          # chest vents
        add(f'vent{i}', _ell(J['chest'] + C @ X([0, 0.06 - 0.055 * i, 0.165]), C, (0.12 - 0.02 * i, 0.012, 0.012),
                             n=6, e=0.4), SLOT, lw=1.0)
    add('collar', _ell(J['neck'] + C @ X([0, -0.04, -0.01]), C, (0.16, 0.06, 0.13), e=0.7), METAL_D)
    for s, sg in (('R', 1), ('L', -1)):
        Rs = C @ rot([0, 0, 1], math.radians(sg * 18))
        add('shoulder' + s, _ell(J['sh' + s] + C @ X([sg * 0.02, 0.03, 0]), Rs, (0.18, 0.12, 0.18), e=0.6), METAL)
        add('pauldron' + s, _ell(J['sh' + s] + C @ X([sg * 0.05, 0.09, 0]), Rs, (0.16, 0.05, 0.16), e=0.6), METAL_D)
    for i in range(2):
        add(f'neck{i}', _ell(J['neck'] + H @ X([0, 0.03 + 0.04 * i, 0]), H, (0.06, 0.025, 0.06), n=7), METAL_D)
    out += head_parts(J['head'], H)
    for s, sg in (('R', 1), ('L', -1)):
        sh, el, wr = J['sh' + s], J['el' + s], J['wr' + s]
        add('upper' + s, _seg(sh, el, 0.1, 0.085), METAL_D)
        add('elbow' + s, _ell(el, C, (0.095, 0.095, 0.095), n=7), METAL)
        add('fore' + s, _seg(el, wr, 0.13, 0.1), METAL)
        out += hand_parts(s, wr, _n(wr - el), C)
    for s, sg in (('R', 1), ('L', -1)):
        hip, kn, an = J['hip' + s], J['knee' + s], J['ankle' + s]
        add('thigh' + s, _seg(hip, kn, 0.135, 0.105), METAL)
        add('knee' + s, _ell(kn, R0, (0.105, 0.1, 0.11), n=7), METAL_D)
        add('shin' + s, _seg(kn, an, 0.12, 0.09), METAL)
        fwd = R0 @ X([0, 0, 1])
        add('foot' + s, _ell(an + X([0, -0.04, 0]) + fwd * 0.07, R0, (0.11, 0.06, 0.19), e=0.6), METAL_D)
    return out, J


def head_parts(c, H, hs=1.25):
    """A rounded helmet over a humanlike metal face: heavy brow, two deep-set green eyes, cheek plates, a grille."""
    X = lambda v: np.asarray(v, float) * hs
    out = [Part('helm', *_ell(c + H @ X([0, 0.04, -0.02]), H, tuple(X([0.135, 0.15, 0.15])), e=0.85), METAL),
           Part('face', *_ell(c + H @ X([0, -0.03, 0.07]), H, tuple(X([0.1, 0.13, 0.085])), e=0.75, taper=0.35), METAL_D),
           Part('brow', *_ell(c + H @ X([0, 0.035, 0.15]), H, tuple(X([0.095, 0.02, 0.02])), n=7, e=0.5), METAL),
           Part('grille', *_ell(c + H @ X([0, -0.1, 0.145]), H, tuple(X([0.04, 0.02, 0.012])), n=6, e=0.4), SLOT, lw=1.0)]
    for s, sg in (('R', 1), ('L', -1)):
        out.append(Part('cheek' + s, *_ell(c + H @ X([sg * 0.075, -0.05, 0.1]), H, tuple(X([0.03, 0.06, 0.04])), n=7, e=0.7),
                        METAL))
        out.append(Part('fin' + s, *_ell(c + H @ X([sg * 0.13, 0.05, -0.01]), H, tuple(X([0.02, 0.07, 0.1])), n=7, e=0.6),
                        METAL_D))
        out.append(Part('socket' + s, *_ell(c + H @ X([sg * 0.042, 0.005, 0.152]), H, tuple(X([0.026, 0.016, 0.01])), n=6),
                        SLOT, lw=0.8))
        out.append(Part('eye' + s, *_ell(c + H @ X([sg * 0.042, 0.004, 0.164]), H, tuple(X([0.016, 0.01, 0.005])), n=6),
                        (GREEN, GREEN, GREEN_L), lw=0.0, glow=True))
    return out


def hand_parts(s, wr, fd, C, size=1.35):
    """A big open hand (trailer-59, `size` times a person's): a broad palm facing forward with a glowing core, four
    jointed fingers and the thumb on the outer side (palms forward, as in the references)."""
    X = lambda v: np.asarray(v, float)
    side = C @ X([1 if s == 'R' else -1, 0, 0])
    fwd = C @ X([0, 0, 1])
    c = wr + fd * 0.08
    R = np.column_stack([_n(side - fd * float(np.dot(side, fd))), fd, fwd])
    out = [Part('palm' + s, *_ell(c, R, (0.07, 0.08, 0.03), n=7, e=0.7), METAL_D),
           Part('core' + s, *_ell(c + fwd * 0.03, R, (0.032, 0.032, 0.006), n=7), (CORE, CORE, CORE_L), lw=0.0,
                glow=True)]
    for k, o in enumerate((-0.045, -0.015, 0.015, 0.045)):
        base = c + fd * 0.075 + R[:, 0] * o
        mid = base + fd * 0.06 + fwd * 0.02
        tip = mid + fd * 0.045 + fwd * 0.03
        out.append(Part(f'finger{s}{k}', *_seg(base, mid, 0.016, 0.015, n=5), METAL))
        out.append(Part(f'fingertip{s}{k}', *_seg(mid, tip, 0.015, 0.012, n=5), METAL))
    tb = c + R[:, 0] * 0.065 + fd * 0.01
    th = tb + R[:, 0] * 0.018 + fd * 0.06 + fwd * 0.035
    out.append(Part('thumb' + s, *_seg(tb, th, 0.019, 0.015, n=5), METAL))
    for q in out:                                               # the whole hand scaled about the wrist
        q.pts = wr + (q.pts - wr) * size
        q.c = q.pts.mean(axis=0)
    return out


# ------------------------------------------------------------------------------------------------ drawing
def project(cam, P):
    """Many world points at once: screen x, y (1080 x 1920) and depth."""
    d = P - np.asarray(cam.pos)
    z = np.maximum(d @ np.asarray(cam.f), cam.NEAR)
    k = cam.focal / z
    x, y = (d @ np.asarray(cam.r)) * k, -(d @ np.asarray(cam.u)) * k
    return 540 + x + cam.shake[0], 960 + y + cam.shake[1], d @ np.asarray(cam.f)


def _hull(xy):
    pts = sorted(set((round(float(a), 1), round(float(b), 1)) for a, b in xy))
    if len(pts) < 3:
        return pts
    def cr(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, hi = [], []
    for q in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], q) <= 0:
            lo.pop()
        lo.append(q)
    for q in reversed(pts):
        while len(hi) >= 2 and cr(hi[-2], hi[-1], q) <= 0:
            hi.pop()
        hi.append(q)
    return lo[:-1] + hi[:-1]


FLAT = B.Cam(1.0, 540, 960)


def _mix(a, b, k):
    return tuple(int(round(x + (y - x) * k)) for x, y in zip(a, b))


def light(cam):
    """The light: the hazy sun, high and behind the giants' left shoulder as the camera sees them (soft: the murk)."""
    return _n(np.asarray(cam.u) * 0.8 - np.asarray(cam.r) * 0.4 - np.asarray(cam.f) * 0.2)


def draw_part(pen, cam, part, L, haze, k):
    X, Y, D = project(cam, part.pts)
    if (D < cam.NEAR + 0.02).any():
        return
    kk = k * (0.35 if part.glow else 1.0)
    lit, shade, hi = (_mix(c, haze, kk) for c in part.tone)
    line = _mix(INK, haze, k * 0.85)
    h = _hull(zip(X, Y))
    if len(h) < 3:
        return
    pen.poly(h, lit, None)
    if not part.glow:
        dark = (part.nrm @ L) < -0.05
        if dark.sum() >= 3:
            hs = _hull(zip(X[dark], Y[dark]))
            if len(hs) >= 3:
                pen.poly(hs, shade, None)
    if part.lw:
        pen.poly(h, None, line, part.lw)


def draw(img, cam, at, facing, t=0.0, phase=0.0, sag_k=0.0, haze=(150, 140, 124), k=None, height=HEIGHT):
    """One Sentinel standing at plan point `at` (x, z) facing `facing` degrees, swaying (phase: each its own), sagging
    by sag_k (shot 8). k: how far into the haze (None: from its distance to the lens). Returns its eye and palm points
    (world), for the glows and the checks."""
    p = pose(yaw=facing)
    sw = sway(t, phase)
    p.update(sw)
    if sag_k:
        sg = sag(sag_k)
        p.update(drop=sg['drop'], head_pitch=sw['head_yaw'] * 0 + sg['head_pitch'], lean=sw['lean'] + sg['lean'],
                 handR=sg['handR'], handL=sg['handL'])
    ps, J = parts(p)
    sc = height / BUILT
    base = np.array([at[0], 0.0, at[1]])
    for q in ps:
        q.pts = base + q.pts * sc
        q.c = q.pts.mean(axis=0)
    dist = float(np.dot(base + np.array([0, height * 0.6, 0]) - np.asarray(cam.pos), np.asarray(cam.f)))
    if k is None:
        k = haze_k(dist)
    pen = B.Pen(img, FLAT)
    L = light(cam)
    for part in sorted(ps, key=lambda q: -float(np.dot(q.c - np.asarray(cam.pos), np.asarray(cam.f)))):
        draw_part(pen, cam, part, L, haze, k)
    glows = [q.c for q in ps if q.glow]
    return dict(glows=glows, top=base + np.array([0, height, 0]), base=base, k=k)


def haze_k(dist):
    """How far into the haze a thing at `dist` metres sits: 0 near, about 0.55 at 40 m, 0.8 at 90 m (the murk)."""
    return max(0.0, min(0.86, 1.0 - math.exp(-dist / 55.0)))


def solids(at, height=HEIGHT):
    """One upright column for the audits (name, centre, radius): a giant is never touched."""
    return [('sentinel', (at[0], height * 0.5, at[1]), height * 0.18)]


def sheet(out):
    """One Sentinel alone, front, three-quarter and side, then sagging (shot 8), no haze, against plain grey: for the
    look while building (Right first time 3) and Sam's sheet."""
    from PIL import Image, ImageDraw
    import sets as S
    import body
    B.SS = body.SS = 1
    tiles = []
    for yaw, sk, lab in ((180, 0.0, 'front'), (215, 0.0, 'three-quarter'), (270, 0.0, 'side'), (180, 1.0, 'sagging')):
        im = Image.new('RGBA', (1080, 1920), (186, 180, 168, 255))
        cam = S.Cam((0.0, 9.0, -30.0), (0.0, 9.0, 0.0), focal=1450.0)
        draw(im, cam, (0.0, 0.0), yaw, t=0.0, sag_k=sk, k=0.0)
        ImageDraw.Draw(im).text((30, 30), lab, fill=(20, 20, 20))
        tiles.append(im.convert('RGB').resize((540, 960)))
    sh = Image.new('RGB', (540 * 4, 960), (255, 255, 255))
    for i, t in enumerate(tiles):
        sh.paste(t, (540 * i, 0))
    sh.save(out, quality=90)


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == 'sheet':
        sheet(sys.argv[2])
    else:
        print(__doc__)
