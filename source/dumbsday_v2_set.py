#!/usr/bin/env python3
"""Dumbsday: the battlefield, built once in 3D (metres; source/dumbsday_v2_plan.py) and seen through the film's cameras.

Sam's Q5 (18 Dec): "deliberately grey and muddy like the real film" (the joke: the heroes complain it looks flat,
cheap and muddy, and it does). So: a murky brown-grey plain under a smoky sky, everything fading into haze with
distance, the light a hazy sun behind Doom. Drawn in the house style: flat colour, one outline, hand-cut edges;
the haze is flat bands and tints, never a blur.

What the references show (rule 3; references/dumbsday/: 01, 02, 03, trailer-01, -03, -46, -47, -55, -59) and where:
  1 a smoky grey-brown sky, darker overhead, paler and warmer at the horizon ............ sky()
  2 a hazy sun glaring behind Doom (02, 03, 46, 47) ...................................... sun()
  3 a flat open plain of grey-brown mud fading into haze with distance .................. ground()
  4 gravel and small stones over the mud near the heroes (01, 55) ........................ gravel()
  5 a dead stone fountain, tiered, dry, behind the heroes (01, 55) ....................... fountain()
  6 low smoke and dust drifting across the plain (46, 47) ............................... smoke()
  7 the giant Sentinels in the haze, green eyes, glowing palms (01, 02, 03, 59) .......... dumbsday_v2_sentinel
  8 rocks, broken slabs and wreckage scattered on the ground (46, 47) .................... rocks(), slabs()
  9 bare dead trees and dark scrub at the edges (03; 01's dark hedges) .................. trees(), scrub()
 10 dead grass in tufts over the mud (01) ............................................... tufts()

    python3 source/dumbsday_v2_set.py sheet OUT.jpg          the empty battlefield from both facing cameras, and the singles
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import burnham as B              # noqa: E402
import sets as S                 # noqa: E402
import dumbsday_v2_plan as P        # noqa: E402
import dumbsday_v2_sentinel as SN   # noqa: E402
from ed import INK               # noqa: E402

HAZE = (150, 140, 124)                       # the smoke's colour at the horizon (warm grey-brown)
SKY_TOP, SKY_MID = (78, 76, 74), (112, 106, 98)
MUD, MUD_D, MUD_L = (92, 82, 68), (70, 62, 52), (116, 106, 90)
GRAVEL = ((132, 126, 116), (104, 98, 90), (150, 144, 132), (84, 78, 70))
STONE = ((128, 124, 114), (96, 92, 86), (150, 146, 136))
GRASS = ((112, 104, 72), (92, 86, 58), (128, 118, 84))
SUN_DIR = (0.32, 0.30, 0.90)                  # towards the sun: north, a little east, low (behind Doom, still 2)


def cam(name, shake=(0.0, 0.0)):
    c = P.CAMS[name]
    return S.Cam(c['pos'], c['look'], focal=c.get('focal', 1150.0), shake=shake)


def _mix(a, b, k):
    return tuple(int(round(x + (y - x) * k)) for x, y in zip(a, b))


def _ss(pts):
    return [(x * B.SS, y * B.SS) for x, y in pts]


def _poly(img, pts, fill, line=None, lw=2.0, alpha=255):
    """A flat polygon in frame pixels (1080 x 1920; drawn at B.SS)."""
    if len(pts) < 3:
        return
    if fill is None:
        pass
    elif alpha < 255:
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
        ImageDraw.Draw(lay).polygon(_ss(pts), fill=tuple(fill) + (alpha,))
        img.alpha_composite(lay)
    else:
        ImageDraw.Draw(img).polygon(_ss(pts), fill=tuple(fill))
    if line is not None:
        q = _ss(pts)
        ImageDraw.Draw(img).line(q + [q[0]], fill=tuple(line), width=max(1, int(round(lw * B.SS))), joint='curve')


def _hz(c, p3):
    return SN.haze_k(max(0.0, c.depth(p3)))


def _rng(seed):
    return np.random.default_rng(seed)


def _lumpy(cx, cy, rx, ry, seed, n=22, lump=0.22):
    """A lumpy outline (smoke, a bush, a rock's face): never a clean ellipse, never a star."""
    r = _rng(seed)
    ph = r.uniform(0, 6.3, 3)
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        k = 1 + lump * (0.5 * math.sin(3 * a + ph[0]) + 0.3 * math.sin(5 * a + ph[1]) + 0.2 * math.sin(8 * a + ph[2]))
        out.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    return out


def horizon_y(c):
    """The horizon's screen height: a point 3 km straight ahead on the ground."""
    fx, fz = c.f[0], c.f[2]
    n = math.hypot(fx, fz) or 1.0
    far = (c.pos[0] + fx / n * 3000, 0.0, c.pos[2] + fz / n * 3000)
    return c.P(far)[1]


# ------------------------------------------------------------------------------------------------ sky and sun
def sky(img, c):
    """Smoky sky: dark grey overhead, paler and warmer towards the horizon, in flat bands with ragged edges; drifting
    banks of darker smoke (lumpy, no outline)."""
    hy = horizon_y(c)
    _poly(img, [(-50, -50), (1130, -50), (1130, 1970), (-50, 1970)], SKY_TOP)
    bands = [(-900, _mix(SKY_TOP, SKY_MID, 0.35)), (-560, SKY_MID), (-320, _mix(SKY_MID, HAZE, 0.45)),
             (-150, _mix(SKY_MID, HAZE, 0.8)), (-50, HAZE)]
    r = _rng(3)
    for off, col in bands:
        y0 = hy + off
        top = [(x, y0 + 14 * math.sin(x / 97.0 + off) + r.uniform(-4, 4)) for x in range(-40, 1141, 60)]
        _poly(img, top + [(1140, 2000), (-40, 2000)], col)
    looking_at_sun = np.dot(np.asarray(c.f), _unit(SUN_DIR)) > 0.4
    for k, (dx, dy, rx, ry, tone) in enumerate([(-260, -700, 520, 120, 0.0), (330, -540, 460, 95, 0.15),
                                                (-80, -380, 620, 80, 0.3), (420, -260, 380, 60, 0.45),
                                                (-380, -180, 420, 55, 0.5)]):
        col = _mix(_mix(SKY_TOP, (60, 58, 56), 0.5), HAZE, tone)
        _poly(img, _lumpy(540 + dx, hy + dy, rx, ry, 40 + k, lump=0.28), col, alpha=200)
    if looking_at_sun:
        sun(img, c)


def _unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


def sun(img, c):
    """The hazy sun behind Doom: a pale disc in rings of warm glare (flat rings, no blur), smoke across it."""
    d = _unit(SUN_DIR)
    p3 = tuple(np.asarray(c.pos) + d * 2000.0)
    (x, y), _ = c.project(p3)
    for r_, col, a in ((520, (196, 170, 128), 60), (340, (214, 188, 142), 80), (200, (232, 210, 166), 120),
                      (110, (246, 230, 194), 170), (60, (255, 248, 228), 255)):
        _poly(img, _lumpy(x, y, r_, r_, int(r_), n=40, lump=0.06 if r_ > 60 else 0.0), col, alpha=a)
    _poly(img, _lumpy(x - 60, y + 40, 260, 34, 77, lump=0.3), _mix(SKY_MID, HAZE, 0.5), alpha=150)


# ------------------------------------------------------------------------------------------------ ground
def _flat_dirs(c):
    fx, fz = c.f[0], c.f[2]
    n = math.hypot(fx, fz) or 1.0
    f = np.array([fx / n, 0.0, fz / n])
    r = np.array([f[2], 0.0, -f[0]])
    return f, r


def _ground_frame(c):
    """Where the ground's scatter (mud bands, puddles, gravel, grass tufts) is laid from: a FIXED place in the world,
    never the moving camera (Sam, 19 Dec, shot 1: "all the heroes are sliding towards us across the ground"; the
    scatter was laid from the camera itself, so on the push-in the stones travelled with the lens and the heroes,
    fixed to their marks, slid over them). A camera that moves carries `ground_anchor`, the still camera its shot
    is based on; a still camera is its own anchor."""
    a = getattr(c, 'ground_anchor', None) or c
    f, r = _flat_dirs(a)
    return f, r, np.array([a.pos[0], 0.0, a.pos[2]])


def ground(img, c):
    """The muddy plain in flat bands, each fading further into the haze (aerial perspective in flat colour), with
    ragged far edges; the far band meets the sky's haze."""
    f, r, base = _ground_frame(c)
    edges = [0.2, 5, 9, 14, 20, 30, 45, 70, 110, 180, 320, 3000]
    rr = _rng(11)
    for i in range(len(edges) - 1, 0, -1):          # far to near
        d1 = edges[i]
        k = SN.haze_k(d1 * 0.85)
        col = _mix(MUD if i % 2 else _mix(MUD, MUD_D, 0.35), HAZE, k)
        W = d1 * 2.5 + 30
        far = [base + f * (d1 + rr.uniform(-0.04, 0.04) * d1) + r * u for u in np.linspace(-W, W, 40)]
        here = np.array([c.pos[0], 0.0, c.pos[2]])   # the band's near edge just ahead of the lens itself (never behind it)
        near = [here + f * 0.2 + r * W, here + f * 0.2 - r * W]
        pts = [c.P(tuple(q)) for q in far] + [c.P(tuple(q)) for q in near]
        _poly(img, pts, col)
    # mud patches: darker puddles of wet earth lying on the ground (flat, outlined faintly)
    for k in range(26):
        d = 4 + rr.uniform(0, 1) ** 1.6 * 60
        u = rr.uniform(-1, 1) * (d * 0.7 + 4)
        cen = base + f * d + r * u
        rx, rz = rr.uniform(0.8, 2.6), rr.uniform(0.4, 1.2)
        ring = [tuple(cen + r * rx * math.cos(a) * (1 + 0.2 * math.sin(3 * a + k)) + f * rz * math.sin(a))
                for a in np.linspace(0, 2 * math.pi, 18, endpoint=False)]
        q = c.clip(ring)
        if len(q) >= 3:
            kk = SN.haze_k(d)
            _poly(img, q, _mix(MUD_D, HAZE, kk), _mix(_mix(MUD_D, INK, 0.4), HAZE, kk), 1.2)


def gravel(img, c, seed=5):
    """Gravel and small stones over the mud near the heroes (01, 55): flat chips, each in one of four stone tones,
    the near ones with a thin dark edge; sized by their real size (2-9 cm) through the lens."""
    f, r, base = _ground_frame(c)
    rr = _rng(seed)
    for k in range(1500):
        d = 1.5 + rr.uniform(0, 1) ** 1.4 * 32
        u = rr.uniform(-1, 1) * (d * 0.55 + 1)
        cen = base + f * d + r * u
        sz = rr.uniform(0.02, 0.09)
        if c.depth(tuple(cen)) < 0.3:                 # behind the lens (the scatter is laid from a fixed place now)
            continue
        (x, y), ppm = c.project(tuple(cen))
        rad = sz * ppm
        if rad < 0.7 or not (-20 < x < 1100 and -20 < y < 1940):
            continue
        kk = SN.haze_k(d)
        col = _mix(_mix(GRAVEL[k % 4], MUD, 0.35), HAZE, kk)
        pts = _lumpy(x, y, rad, rad * 0.5, 900 + k, n=7, lump=0.3)
        _poly(img, pts, col, _mix(INK, HAZE, min(1, kk + 0.35)) if rad > 2.5 else None, 0.8)


def tufts(c, seed=9):
    """Dead grass in tufts over the mud (01): a few blades each, straw-grey, standing up from the ground."""
    f, r, base = _ground_frame(c)
    rr = _rng(seed)
    out = []
    for k in range(90):
        d = 2.5 + rr.uniform(0, 1) ** 1.3 * 40
        u = rr.uniform(-1, 1) * (d * 0.6 + 2)
        cen = base + f * d + r * u
        h = rr.uniform(0.12, 0.3)
        def draw(img, c, cen=cen, h=h, k=k):
            (x, y), ppm = c.project(tuple(cen))
            kk = _hz(c, tuple(cen))
            hh, w = h * ppm, h * ppm * 0.9
            if hh < 2:
                return
            col = _mix(GRASS[k % 3], HAZE, kk)
            pts = [(x - w * 0.5, y)]
            for b in range(5):
                bx = x - w * 0.5 + w * (b + 0.5) / 5
                pts += [(bx - w * 0.06, y - hh * (0.55 + 0.45 * ((b * 7 + k) % 3) / 2)), (bx + w * 0.06, y - hh * 0.25)]
            pts.append((x + w * 0.5, y))
            _poly(img, pts, col, _mix(INK, HAZE, min(1, kk + 0.3)), 0.9)
        out.append((tuple(cen), draw))
    return out


# ------------------------------------------------------------------------------------------------ solid things
def _blob(c, centre, ax, seed, n=26):
    """Points on a rough boulder (an ellipsoid pushed in and out), and the hull of what the lens sees."""
    rr = _rng(seed)
    pts = []
    for i in range(n):
        th = math.acos(rr.uniform(-1, 1))
        ph = rr.uniform(0, 2 * math.pi)
        k = rr.uniform(0.8, 1.12)
        pts.append((centre[0] + ax[0] * k * math.sin(th) * math.cos(ph), centre[1] + ax[1] * k * math.cos(th),
                    centre[2] + ax[2] * k * math.sin(th) * math.sin(ph)))
    return pts


def _hull(xy):
    return SN._hull(xy)


def rock(centre, ax, seed, tone=STONE):
    """A boulder: lit face, a shadow side away from the hazy sun, one outline."""
    pts = _blob(None, centre, ax, seed)
    def draw(img, c):
        if any(c.depth(q) < c.NEAR + 0.1 for q in pts):
            return
        kk = _hz(c, centre)
        scr = [c.P(q) for q in pts]
        h = _hull(scr)
        _poly(img, h, _mix(tone[0], HAZE, kk))
        dark = [c.P(q) for q in pts if q[1] < centre[1] + ax[1] * 0.1 or (q[0] - centre[0]) * SUN_DIR[0] < 0]
        hd = _hull(dark)
        if len(hd) >= 3:
            _poly(img, hd, _mix(tone[1], HAZE, kk))
        _poly(img, h, None, _mix(INK, HAZE, kk * 0.85), 1.6)
    return centre, draw


def rocks(seed=21):
    """Rocks and boulders scattered across the plain, none where anyone stands or Doom floats (kept 2 m clear)."""
    rr = _rng(seed)
    out = []
    keep = list(P.HEROES.values()) + [P.DOOM_AT, P.FOUNTAIN]
    while len(out) < 55:
        x, z = rr.uniform(-40, 40), rr.uniform(-70, 75)
        if any(math.dist((x, z), q) < 2.6 for q in keep):
            continue
        s = rr.uniform(0.15, 0.7) * (1 + abs(z) / 40)
        out.append(rock((x, s * 0.35, z), (s, s * 0.6, s * 0.8), 300 + len(out)))
    return out


def slab(centre, size, yaw, tilt, seed, tone=STONE):
    """A broken slab or a piece of wreckage lying at a tilt, half sunk in the mud (46, 47): a tilted box."""
    w, h, d = size
    rot = lambda v: _rot(v, yaw, tilt)
    corners = [rot((sx * w / 2, sy * h / 2, sz * d / 2)) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    pts = [(centre[0] + q[0], centre[1] + q[1], centre[2] + q[2]) for q in corners]
    faces = [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5)]
    def draw(img, c):
        if any(c.depth(q) < c.NEAR + 0.1 for q in pts):
            return
        kk = _hz(c, centre)
        cen = np.mean(pts, axis=0)
        seen = []
        for fc in faces:
            q = [np.asarray(pts[i]) for i in fc]
            n = np.cross(q[1] - q[0], q[3] - q[0])
            fm = np.mean(q, axis=0)
            if np.dot(n, fm - cen) < 0:
                n = -n
            if np.dot(n, np.asarray(c.pos) - fm) > 0:
                lit = float(np.dot(_unit(n), _unit(SUN_DIR)))
                col = _mix(tone[0] if lit > 0.1 else tone[1], HAZE, kk)
                seen.append((-float(np.dot(fm - np.asarray(c.pos), np.asarray(c.f))), [c.P(tuple(v)) for v in q], col))
        for _, q, col in sorted(seen):
            _poly(img, q, col, _mix(INK, HAZE, kk * 0.85), 1.6)
    return centre, draw


def _rot(v, yaw, tilt):
    x, y, z = v
    ct, st = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    y, z = y * ct - z * st, y * st + z * ct
    cy, sy = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    return (x * cy + z * sy, y, -x * sy + z * cy)


def slabs(seed=31):
    rr = _rng(seed)
    out = []
    keep = list(P.HEROES.values()) + [P.DOOM_AT, P.FOUNTAIN]
    while len(out) < 14:
        x, z = rr.uniform(-30, 30), rr.uniform(-60, 65)
        if any(math.dist((x, z), q) < 4 for q in keep) or abs(x) < 3 and -4 < z < 16:
            continue
        s = rr.uniform(0.8, 2.6)
        out.append(slab((x, 0.12 * s, z), (s, 0.22 * s, s * 0.6), rr.uniform(0, 180), rr.uniform(8, 28), 500 + len(out),
                        tone=STONE if len(out) % 3 else ((92, 86, 80), (64, 60, 56), (120, 112, 104))))
    return out


def _cyl_draw(img, c, cen, r, y0, y1, tone, kk, n=28, r1=None):
    """An upright cylinder, or a frustum (r at the bottom, r1 at the top: a bowl), lit side, shadow side, top."""
    r1 = r if r1 is None else r1
    ring0 = [(cen[0] + r * math.cos(a), y0, cen[1] + r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, n, False)]
    ring1 = [(cen[0] + r1 * math.cos(a), y1, cen[1] + r1 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, n, False)]
    sc0, sc1 = [c.P(q) for q in ring0], [c.P(q) for q in ring1]
    h = _hull(sc0 + sc1)
    line = _mix(INK, HAZE, kk * 0.85)
    _poly(img, h, _mix(tone[0], HAZE, kk))
    # the shadow side: the half of the side turned from the sun
    sh = [sc0[i] for i in range(n) if math.cos(2 * math.pi * i / n) * SUN_DIR[0] + math.sin(2 * math.pi * i / n) * SUN_DIR[2] < 0]
    sh += [sc1[i] for i in range(n) if math.cos(2 * math.pi * i / n) * SUN_DIR[0] + math.sin(2 * math.pi * i / n) * SUN_DIR[2] < 0]
    hs = _hull(sh)
    if len(hs) >= 3:
        _poly(img, hs, _mix(tone[1], HAZE, kk))
    _poly(img, h, None, line, 1.8)
    if c.pos[1] > y1:                                   # the top seen from above
        _poly(img, sc1, _mix(tone[2], HAZE, kk), line, 1.6)


def fountain():
    """The dead fountain behind the heroes (01, 55): a wide low basin, a pedestal, an upper bowl, a smaller top bowl
    and a finial, weathered grey stone, dry: the basin holds dark mud, not water; a crack and moss streaks."""
    x, z = P.FOUNTAIN
    def draw(img, c):
        kk = _hz(c, (x, 1.0, z))
        # basin: outer wall, then the mud inside seen over the rim
        _cyl_draw(img, c, (x, z), 2.2, 0.0, 0.7, STONE, kk)
        inner = [(x + 2.0 * math.cos(a), 0.62, z + 1.42 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 28, False)]
        if c.pos[1] > 0.7:
            _poly(img, [c.P(q) for q in inner], _mix(MUD_D, HAZE, kk), _mix(INK, HAZE, kk * 0.85), 1.2)
        for r0, r1, y0, y1 in ((0.5, 0.36, 0.62, 0.8), (0.34, 0.34, 0.8, 1.55), (0.36, 1.2, 1.55, 2.0),   # bowl 1
                               (0.2, 0.2, 2.0, 2.55), (0.18, 0.6, 2.55, 2.85)):                             # bowl 2
            _cyl_draw(img, c, (x, z), r0, y0, y1, STONE, kk, r1=r1)
        (fx, fy), ppm = c.project((x, 3.05, z))           # the finial: a stone ball, never a cross
        _poly(img, _lumpy(fx, fy, 0.2 * ppm, 0.2 * ppm, 61, n=18, lump=0.03), _mix(STONE[0], HAZE, kk),
              _mix(INK, HAZE, kk * 0.85), 1.6)
        # moss streaks and a crack down the basin wall (front as the lens sees it)
        to = _unit((c.pos[0] - x, 0.0, c.pos[2] - z))
        for k, (a, lo, hi_) in enumerate(((-0.5, 0.05, 0.5), (0.35, 0.1, 0.45), (0.8, 0.0, 0.5))):
            ang = math.atan2(to[2], to[0]) + a
            p0 = (x + 2.21 * math.cos(ang), hi_ * 1.3, z + 2.21 * math.sin(ang))
            p1 = (x + 2.21 * math.cos(ang + 0.03), lo, z + 2.21 * math.sin(ang + 0.03))
            q0, q1 = c.P(p0), c.P(p1)
            if k == 2:
                ImageDraw.Draw(img).line(_ss([q0, ((q0[0] + q1[0]) / 2 + 3, (q0[1] + q1[1]) / 2), q1]),
                                         fill=_mix(INK, HAZE, kk), width=max(1, int(1.6 * B.SS)))
            else:
                _poly(img, [q0, (q0[0] + 6, q0[1]), (q1[0] + 3, q1[1]), (q1[0] - 2, q1[1])], _mix((70, 78, 56), HAZE, kk))
    return (x, 1.0, z), draw


def tree(x, z, h, seed):
    """A bare dead tree (03): a crooked trunk and a few forked branches, dark, drawn as an upright card facing the
    lens (its branches spread across the frame from any camera), thick lines in one dark tone."""
    rr = _rng(seed)
    segs = []
    def grow(p, ang, length, width, depth):
        q = (p[0] + math.sin(ang) * length, p[1] + math.cos(ang) * length)
        segs.append((p, q, width))
        if depth < 3:
            for da in (-0.55 + rr.uniform(-0.2, 0.2), 0.45 + rr.uniform(-0.2, 0.2)):
                grow(q, ang + da, length * rr.uniform(0.55, 0.72), width * 0.6, depth + 1)
    grow((0.0, 0.0), rr.uniform(-0.15, 0.15), h * 0.45, h * 0.05, 0)
    def draw(img, c):
        kk = _hz(c, (x, h * 0.5, z))
        f, r = _flat_dirs(c)
        col = _mix((54, 50, 46), HAZE, kk)
        for (a, b, w) in segs:
            pa = np.array([x, 0, z]) + r * a[0] + np.array([0, a[1], 0])
            pb = np.array([x, 0, z]) + r * b[0] + np.array([0, b[1], 0])
            (xa, ya), ka = c.project(tuple(pa))
            (xb, yb), kb = c.project(tuple(pb))
            wa, wb = max(1.0, w * ka), max(0.8, w * 0.65 * kb)
            dx, dy = xb - xa, yb - ya
            n = math.hypot(dx, dy) or 1.0
            nx, ny = -dy / n, dx / n
            _poly(img, [(xa + nx * wa / 2, ya + ny * wa / 2), (xb + nx * wb / 2, yb + ny * wb / 2),
                        (xb - nx * wb / 2, yb - ny * wb / 2), (xa - nx * wa / 2, ya - ny * wa / 2)], col)
    return (x, h * 0.5, z), draw


def trees():
    spots = [(-18, -26, 7, 1), (21, -31, 6, 2), (-34, -48, 9, 3), (38, -20, 8, 4), (-20, 30, 7, 5), (23, 26, 6, 6),
             (-36, 52, 9, 7), (40, 40, 8, 8), (-8, -55, 6, 9), (9, 60, 7, 10)]
    return [tree(x, z, h, sd) for x, z, h, sd in spots]


def scrub():
    """Low dark scrub and hedges at the edges of the field (01's dark hedges behind the group): lumpy, no detail."""
    out = []
    for k, (x, z, w, h) in enumerate([(-12, -17, 5, 1.4), (9, -19, 6, 1.6), (-25, -22, 7, 1.8), (24, -24, 6, 1.5),
                                      (-14, 22, 6, 1.5), (15, 24, 7, 1.7), (-30, 28, 8, 2.0), (31, 30, 7, 1.8)]):
        def draw(img, c, x=x, z=z, w=w, h=h, k=k):
            kk = _hz(c, (x, h / 2, z))
            (cx, cy), ppm = c.project((x, h * 0.45, z))
            pts = _lumpy(cx, cy, w * 0.5 * ppm, h * 0.55 * ppm, 700 + k, n=26, lump=0.25)
            pts = [(px, min(py, c.P((x, 0, z))[1])) for px, py in pts]   # a flat foot on the ground
            _poly(img, pts, _mix((56, 60, 46), HAZE, kk), _mix(INK, HAZE, kk * 0.85), 1.4)
        out.append(((x, h / 2, z), draw))
    return out


def smoke(t=0.0):
    """Low smoke and dust drifting across the plain (46, 47): long lumpy banks lying on the ground, translucent,
    moving slowly across (0.25 m a second), no outline."""
    out = []
    for k, (x, z, w, h) in enumerate([(-6, -20, 22, 3.5), (12, -32, 30, 5), (-18, -50, 40, 8), (8, -70, 60, 12),
                                      (6, 24, 22, 3.5), (-12, 36, 30, 5), (16, 58, 44, 9), (-6, 86, 60, 13)]):
        def draw(img, c, x=x, z=z, w=w, h=h, k=k):
            xx = x + 0.25 * t * (1 if k % 2 else -1)
            if c.depth((xx, h / 2, z)) < 2:
                return
            kk = _hz(c, (xx, h / 2, z))
            (cx, cy), ppm = c.project((xx, h * 0.35, z))
            gy = c.P((xx, 0, z))[1]
            pts = _lumpy(cx, cy, w * 0.5 * ppm, h * 0.6 * ppm, 800 + k, n=30, lump=0.3)
            pts = [(px, min(py, gy + 4)) for px, py in pts]
            _poly(img, pts, _mix((166, 156, 138), HAZE, kk * 0.5), alpha=150)
        out.append(((x, h / 2, z), draw))
    return out


def sentinels(t=0.0, sag_k=0.0):
    """Every Sentinel (dumbsday_v2_sentinel), each its own sway; the two behind Doom (sentinel_dL, _dR) sag in shot 8."""
    out = []
    for k, (name, (x, z, yaw)) in enumerate(P.SENTINELS.items()):
        sk = sag_k if name in ('sentinel_dL', 'sentinel_dR') else 0.0
        def draw(img, c, x=x, z=z, yaw=yaw, k=k, sk=sk):
            SN.draw(img, c, (x, z), yaw, t=t, phase=k * 0.37, sag_k=sk, haze=HAZE)
        out.append(((x, P.SENTINEL_H * 0.6, z), draw))
    return out


def items(t=0.0, sag_k=0.0):
    return rocks() + slabs() + trees() + scrub() + [fountain()] + smoke(t) + sentinels(t, sag_k) + TUFTS_ITEMS(t)


def TUFTS_ITEMS(t):
    return []


def render(img, c, t=0.0, sag_k=0.0, people=None):
    """The battlefield through camera c on img (1080 x 1920 times B.SS); `people`: [(world point, draw(img, c))]
    drawn in depth order with the set's things."""
    sky(img, c)
    ground(img, c)
    gravel(img, c)
    things = items(t, sag_k) + tufts(c) + list(people or [])
    for ref, fn in sorted(things, key=lambda it: -c.depth(it[0])):
        if c.depth(ref) > 0.3:
            fn(img, c)
    return img


def frame(name, t=0.0, sag_k=0.0, people=None):
    img = Image.new('RGBA', (1080 * B.SS, 1920 * B.SS), (0, 0, 0, 255))
    return render(img, cam(name), t, sag_k, people)


def standins():
    """Grey upright stand-ins (1.8 m capsules) where the plan puts each person: for my own framing look only."""
    out = []
    for w, (x, z) in list(P.HEROES.items()) + [('doom', P.DOOM_AT)]:
        y0 = P.LIFT if w == 'doom' else 0.0
        def draw(img, c, x=x, z=z, y0=y0):
            (xt, yt), k = c.project((x, y0 + 1.85, z))
            (xb, yb), _ = c.project((x, y0, z))
            w_ = 0.5 * k
            _poly(img, [(xt - w_ / 2, yt), (xt + w_ / 2, yt), (xb + w_ / 2, yb), (xb - w_ / 2, yb)], (200, 200, 200), INK, 2)
        out.append(((x, 1.0, z), draw))
    return out


def sheet(out, names=('L', 'D'), labels=None, people=False):
    """The empty battlefield from each camera, side by side (full frames at half size)."""
    import body
    B.SS = body.SS = 1
    tiles = [frame(n, people=standins() if people else None).convert('RGB') for n in names]
    sh = Image.new('RGB', (540 * len(tiles) + 20 * (len(tiles) - 1), 960), (255, 255, 255))
    for i, im in enumerate(tiles):
        sh.paste(im.resize((540, 960), Image.LANCZOS), (i * 560, 0))
    sh.save(out, quality=90)
    return tiles


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] in ('sheet', 'framing'):
        sheet(sys.argv[2], tuple(sys.argv[3:]) or ('L', 'D'), people=sys.argv[1] == 'framing')
    else:
        print(__doc__)
