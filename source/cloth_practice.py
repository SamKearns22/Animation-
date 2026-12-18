#!/usr/bin/env python3
"""MAP  cloth_practice: the grey practice clips for capes and a hooded cloak (Dumbsday practice chat, 18 Dec; Sam's Y
to Q7 option 1; rule 86 learn first; rule 38 front-on views). Grey people from the crowd pack (their own heads, their
clothes turned grey: CLAUDE.md "People in tests"). No film's file is loaded; nothing of any film is drawn.

  people() ............ two crowd-pack men in grey: the caped walker and the floater
  capes(t) ............ the poses and frames at time t: the walker comes towards us 3 steps and stops (the cape swings
                        on past his legs and settles); the floater bobs, rises 0.35 m and stops (the cloak trails then
                        drops on); from 5.2 s a gust from the left that dies away
  clip(OUT) ........... cloth worked out first for the whole clip (numbers), checked (cloth.faults), then drawn, 4 at
                        a time; MP4 at 1080 x 1920, 24 a second

    python3 source/cloth_practice.py clip OUT.mp4 [secs]
    python3 source/cloth_practice.py still OUT.png T
"""
import math
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cloth as CL           # noqa: E402
import moves as MV           # noqa: E402
import people as PK          # noqa: E402
import people_parts as PPt   # noqa: E402
import sets                  # noqa: E402

B, V = PPt.B, PPt.V
W, H, FPS = 1080, 1920, 24
BG, FLOOR, LINE = (232, 230, 226), (204, 200, 192), (186, 182, 174)
GREY, GREY_D = (150, 150, 156), (118, 118, 124)
NECK = 890 * V.M_PER_UNIT         # neck base above the soles (m)
SECS = 9.0
CAPE_RED = (176, 46, 44)
CLOAK_GREEN = (58, 82, 62)


def people():
    PK.install(PK.load('brexit-is-done'))      # the crowd pack's heads (never the old bald default)
    men, i = [], 0
    while len(men) < 2:
        m = PK.pooled(i, 'london')
        i += 1
        if m.get('figure') in V.WOMAN_LEGS or m.get('hat_c') or not 1.74 <= m.get('height', 1.78) <= 1.86:
            continue
        men.append(dict(m, jacket=GREY, sleeve=GREY, trousers=GREY_D, name='grey %d' % len(men)))
    assert not any(PK.head_faults(m) for m in men)
    return men


def cam():
    return sets.Cam((0.0, 1.15, -4.3), (0.0, 1.05, 0.0), focal=1000.0 * W / 540)


# ----------------------------------------------------------------------------------------------- the moves
WALK_V, WALK_SPS = 0.85, 2.0             # 0.42 m steps (1.25 at 1.9 made 0.66 m steps: the body dropped
#                                           11 cm each step to reach, and the jerk threw the cape over his shoulders)
WALK_START, WALK_END = 0.8, 2.9          # s: three steps and a bit, ending as a foot lands (cyc 0: both down)
START_EASE = 0.3                          # s: easing from standing into the first step
SETTLE = 0.45                             # s: the trailing foot brought up beside the other, the body upright


def _ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def _blend(a, b, k):
    out = dict(a)
    for key, v in b.items():
        if key in a and isinstance(v, tuple) and isinstance(a[key], tuple) and len(v) == len(a[key]):
            out[key] = tuple(x + (y - x) * k for x, y in zip(a[key], v))
        elif key in a and isinstance(v, (int, float)) and isinstance(a[key], (int, float)):
            out[key] = a[key] + (v - a[key]) * k
    return out


def walker(sp, t):
    """(world x, z of the neck, its drop (m), pose): 3 steps towards us, a stop, the feet brought together."""
    z0 = 3.0
    t_walk = WALK_END - WALK_START
    dist_end = WALK_V * t_walk
    if t <= WALK_START:
        return 0.0, z0, 0.0, V.standing(sp)
    if t <= WALK_END:
        d = WALK_V * (t - WALK_START)
        j = MV.front_walk(sp, d, WALK_V, WALK_SPS)
        k = _ease((t - WALK_START) / START_EASE)       # into the first step from standing (no snap to mid-stride)
        if k < 1:
            j = _blend(V.standing(sp), j, k)
        return j.get('_sway', 0.0) * V.M_PER_UNIT * k, z0 - d, j.get('bob', 0.0) * V.M_PER_UNIT * k, j
    jw = MV.front_walk(sp, dist_end, WALK_V, WALK_SPS)
    k = _ease((t - WALK_END) / SETTLE)
    j = _blend(jw, V.standing(sp), k)
    sw = jw.get('_sway', 0.0) * (1 - k)
    # the body still travels a little as it comes to rest over the front foot (no dead stop)
    extra = 0.10 * (1 - (1 - min(1.0, (t - WALK_END) / SETTLE)) ** 2)
    return sw * V.M_PER_UNIT, z0 - dist_end - extra, j.get('bob', 0.0) * V.M_PER_UNIT, j


RISE_AT, RISE_LEN, RISE_M = 2.4, 0.7, 0.35


def floater(sp, t):
    """(world x, z, height off the floor (m) of the soles, pose): hovering, a slow bob; a rise and stop."""
    j = V.standing(sp)
    lift = 0.45 + 0.05 * math.sin(2 * math.pi * t / 2.6)
    lift += RISE_M * _ease((t - RISE_AT) / RISE_LEN)
    for sd, sg in (('L', -1), ('R', 1)):               # the feet hang, toes a little down, slightly apart
        fx, fy, fz = j['foot' + sd]
        j['foot' + sd] = (fx + sg * 6, fy - 6, fz - 10)
    return 0.0, 2.2, lift, j


def wind(t):
    """A breeze over the plain, then a gust from the left (5.2 s) that dies away by 7.8 s (m/s, world)."""
    base = np.array([0.4 + 0.25 * math.sin(t * 1.3), 0.0, -0.2])
    g = 0.0
    if t > 5.2:
        u = (t - 5.2)
        g = 5.0 * (1 - math.exp(-u * 3.0)) * math.exp(-max(0.0, u - 1.0) * 1.1)
    gust = np.array([g, 0.6 * g * math.sin(t * 7.0) * 0.15, -0.15 * g])
    return base + gust


X_WALK, X_FLOAT = -0.45, 0.62


def frames_at(men):
    def walk_fr(t):
        x, z, drop, j = walker(men[0], t)
        return CL.Frame.facing(X_WALK + x, NECK - drop, z, 0.0), j, wind(t)

    def float_fr(t):
        x, z, lift, j = floater(men[1], t)
        return CL.Frame.facing(X_FLOAT + x, NECK + lift, z, 0.0), j, wind(t)
    return walk_fr, float_fr


def simulate(men, secs=SECS):
    """The cloth for the whole clip, worked out before anything is drawn: settled for 2.5 s first (still air)."""
    walk_fr, float_fr = frames_at(men)
    fw, jw, _ = walk_fr(0.0)
    ff, jf, _ = float_fr(0.0)
    cape = CL.cape(jw, colour=CAPE_RED, name='cape')
    cloak = CL.cloak(jf, colour=CLOAK_GREEN, name='cloak')
    hood = CL.hood(jf, colour=CLOAK_GREEN, name='hood')
    out = {}
    for cl, fn in ((cape, walk_fr), (cloak, float_fr), (hood, float_fr)):
        fr0, j0, _ = fn(0.0)
        cl.start(fr0, j0)
        cl.run(lambda t, fn=fn: (fn(0.0)[0], fn(0.0)[1], np.zeros(3)), -4.0, 0.0, keep=False)
        cl.log.clear()
        out[cl.name] = cl.run(fn, 0.0, secs)
    faults = CL.faults(cape) + CL.faults(cloak) + CL.faults(hood)
    return (cape, cloak, hood), out, faults


# ----------------------------------------------------------------------------------------------- the picture
def place(c, wx, wy, wz):
    """Screen point of a world point and the kit scale there (pixels per kit unit)."""
    (X, Y), k = c.project((wx, wy, wz))
    return X, Y, k * V.M_PER_UNIT


def ground(c):
    img = Image.new('RGBA', (W, H), BG + (255,))
    g = ImageDraw.Draw(img)
    hz = c.project((0.0, c.pos[1], 80.0))[0][1]
    g.rectangle([0, hz, W, H], fill=FLOOR)
    for k in range(-6, 7):
        a = c.project((k * 1.0, 0.0, 6.0))[0]
        b = c.project((k * 1.0, 0.0, -3.0))[0]
        g.line([a, b], fill=LINE, width=2)
    for zz in range(-3, 7):
        a = c.project((-8.0, 0.0, zz))[0]
        b = c.project((8.0, 0.0, zz))[0]
        g.line([a, b], fill=LINE, width=2)
    return img


def shadow(img, c, wx, wz, k=1.0):
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    g = ImageDraw.Draw(sh)
    (X, Y), ppm = c.project((wx, 0.0, wz))
    g.ellipse([X - 0.32 * ppm * k, Y - 0.05 * ppm * k, X + 0.32 * ppm * k, Y + 0.05 * ppm * k], fill=(0, 0, 0, 46))
    img.alpha_composite(sh)


def draw(men, cloths, sims, i, label=True):
    t = sims['cape'][i][0]
    c = cam()
    img = ground(c)
    walk_fr, float_fr = frames_at(men)
    fw, jw, _ = walk_fr(t)
    ff, jf, _ = float_fr(t)
    B.SS = 1
    order = sorted([('w', fw), ('f', ff)], key=lambda q: -q[1].pos[2])      # far first
    for who, fr in order:
        if who == 'w':
            shadow(img, c, fr.pos[0], fr.pos[2])
            X, Y, s = place(c, *fr.pos)
            CL.person(img, B.Cam(1.0, 540, 960), X, Y, s, men[0], t, 0.0, jw, [(cloths[0], sims['cape'][i][1])])
        else:
            lift = fr.pos[1] - NECK
            shadow(img, c, fr.pos[0], fr.pos[2], max(0.4, 1 - lift))
            X, Y, s = place(c, *fr.pos)
            CL.person(img, B.Cam(1.0, 540, 960), X, Y, s, men[1], t, 0.0, jf,
                      [(cloths[1], sims['cloak'][i][1]), (cloths[2], sims['hood'][i][1])])
    if label:
        g = ImageDraw.Draw(img)
        g.rectangle([0, 0, W, 40], fill=(255, 255, 255))
        g.text((12, 12), 'PRACTICE (grey): cape and hooded cloak, by weight  %.2f s' % t, fill=(20, 20, 20))
    return img.convert('RGB')


_JOB = {}


def _run(args):
    idx, tmp = args
    men, cloths, sims = _JOB['men'], _JOB['cloths'], _JOB['sims']
    for i in idx:
        draw(men, cloths, sims, i).save(os.path.join(tmp, '%04d.png' % i))


def clip(out, secs=SECS):
    men = people()
    cloths, sims, faults = simulate(men, secs)
    print('\n'.join(faults) or 'cloth checks: no faults')
    _JOB.update(men=men, cloths=cloths, sims=sims)
    n = len(sims['cape'])
    tmp = tempfile.mkdtemp(prefix='capes-')
    from multiprocessing import Pool
    w = min(4, os.cpu_count() or 1)
    with Pool(w) as pool:
        pool.map(_run, [(list(range(r, n, w)), tmp) for r in range(w)])
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(tmp, '%04d.png'),
                    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', out], check=True)
    print(out, tmp)
    return faults, tmp


def still(out, t):
    men = people()
    cloths, sims, faults = simulate(men, t + 1.0 / FPS)
    print('\n'.join(faults) or 'cloth checks: no faults')
    draw(men, cloths, sims, len(sims['cape']) - 1).save(out)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'clip':
        clip(a[1], float(a[2]) if len(a) > 2 else SECS)
    elif a[0] == 'still':
        still(a[1], float(a[2]))
