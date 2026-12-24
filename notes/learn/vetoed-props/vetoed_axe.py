#!/usr/bin/env python3
"""Vetoed: the axe swing (axe.py's plan, judged by numbers) on the film's own clock, for source/vetoed.py.

The film's hook (agreed with the moves chat, 17 Dec):
    trump_pose:  elif T['in1'] <= t < T['out2']:  return AXE.trump_axe(t, j, f, walking, T)
    people_at:   desk shot: out += AXE.axe_items(t, T)          (the axe flying after he lets go)

Timing is keyed only on the film's names (T['in1'], T['mark1'], T['chop1..3'], T['drop_axe'], T['out2']): each is
an anchor of axe.py's clip clock (WALK, BITES, RELEASE), stretched piecewise between them, so a retimed film keeps
every bite on its beat. His body is the film's (moves.gait / views.standing, drawn by midterminal_set.put); only his
arms, lean, bob and the axe come from here. The axe is axe.py's own solid axe, drawn through the film's camera
(CAMS['desk'], the same numbers axe.py judges through), so what was judged is what is drawn.
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'source'))
import body as _B                   # noqa: E402

_keep = (_B.SS,)
import axe as A                     # noqa: E402  (practice.py sets body.SS = 1 on import: put back below)
import vetoed_practice as PR               # noqa: E402
_B.SS = _keep[0]
import views as V                   # noqa: E402


def clip_time(t, T):
    """Film seconds -> axe.py's clip seconds, by the film's own beat names."""
    anchors = [(T['in1'], 0.0), (T['mark1'], A.WALK[1]), (T['chop1'], A.BITES[0]), (T['chop2'], A.BITES[1]),
               (T['chop3'], A.BITES[2]), (T['drop_axe'], A.RELEASE),
               (T['out2'], A.RELEASE + (T['out2'] - T['drop_axe']))]
    if t <= anchors[0][0]:
        return 0.0
    for (fa, ca), (fb, cb) in zip(anchors, anchors[1:]):
        if t < fb:
            return ca + (cb - ca) * (t - fa) / max(1e-6, fb - fa)
    fa, ca = anchors[-1]
    return ca + (t - fa)


def _blade_rng(parts):
    """The blade's depth range from the lens (m), for the picture check."""
    pts = [np.asarray(q, float) for poly in parts['head'] for q in poly]
    ds = [math.dist(A.CAM.pos, q) for q in pts]
    return min(ds), max(ds)


def _draw_axe_on(img, parts, cut, mask=None):
    """axe.py's axe (world solids) through the film's camera onto img (any SS: drawn at 1080 wide, scaled). The blade
    is recorded for the picture check (source/cover.py) at its real depth (Sam, 17 Dec, axe chat 5: the blade was
    drawn under his head and under the bill's cut and no check could see it: the axe was never recorded). mask: an
    alpha (1080 x 1920, L) cut out of both layers (his fists over the haft)."""
    import cover
    near, far = _blade_rng(parts)

    def lay_of(pp):
        lay = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
        PR.draw_axe(lay, pp, cut)
        if mask is not None:
            a = ImageChops.multiply(lay.getchannel('A'), mask)
            lay.putalpha(a)
        return lay if img.size == lay.size else lay.resize(img.size, Image.LANCZOS)
    img.alpha_composite(lay_of(dict(parts, head=([], []))))          # the haft
    with cover.thing(img, 'axe blade', near, far):
        img.alpha_composite(lay_of(dict(parts, haft=[], haft_side=[])))   # the blade


def _over_desk(parts):
    """True when every axe point that the desk's back edge would hide on screen is really above the desk top (so the
    film draws the axe and arms over the desk: trump_items' `fwd`)."""
    (_, y_back), _ = A.CAM.project((0.0, A.TOP, A.DESK_TOP[1][2]))
    pts = [np.asarray(p, float) for k in ('haft', 'haft_side') for p in parts[k]]
    pts += [np.asarray(p, float) for poly in parts['head'] for p in poly]
    low = [p for p in pts if A.CAM.project(tuple(p))[0][1] > y_back]
    if not low:
        return False
    x0, _, z0 = A.DESK_TOP[0]
    x1, _, z1 = A.DESK_TOP[1]
    return all(p[1] >= A.TOP - A.BITE - 0.005 and x0 <= p[0] <= x1 and z0 <= p[2] <= z1 for p in low)


def trump_axe(t, j, f, walking, T):
    """(j, fwd) for the film at t: his arms on the haft where axe.py's plan holds it, lean and bob, the axe as a held
    prop drawn through the film's camera; after he lets go, the arms swing down to his sides (axe.py's `after`)."""
    import vetoed as F
    c = clip_time(t, T)
    pl = A.load_plan()
    st, ex = A.state_full(c, pl)
    how, (x, z) = F.trump_at(t)
    import moves                      # chat 5: his body as axe.py judged it (walking or not, its own clock): the film's
    j = moves.gait(F.trump_sp(t), c, 'brisk') if st.get('walk') else V.standing(F.trump_sp(t))   # own body folded
    #                                   the L elbow under 25 degrees at 17.08-17.5 and the kit refused the frames
    j['props'] = []
    j['lean'] = j.get('lean', 0.0) + st.get('lean', 0.0)
    j['bob'] = j.get('bob', 0.0) + st.get('bob', 0.0)
    if st.get('butt') is None:                                  # let go: arms down to his sides
        if st.get('after'):
            q0, u = st['after']
            rest = V.standing(A.SP)
            for side in 'LR':
                el, wr = np.asarray(rest['el' + side], float), np.asarray(rest['wr' + side], float)
                q1 = el + PR.unit(wr - el) * (V.F.FORE * 0.98 + V.F.HAND['fist'])
                q = np.asarray(q0[side], float) + (q1 - np.asarray(q0[side], float)) * u
                V.arm_to(j, side, tuple(q), A.pole_vec(j, side, tuple(q), ('mix', 'out', 'down', u)), 'fist')
        j['grip'] = set()
        return j, False
    butt = np.asarray(st['butt'], float) + (x - st.get('x', A.X_MARK), 0.0, z - st['z'])   # with him, if he is off it
    j = A.pose(dict(st, t=c, x=x, z=z, butt=butt))[0]         # chat 5: the very pose axe.py judged (its body, lean, bob
    j['props'] = []                                           # and fitted arms), with him where the film has him
    parts, sol, _ = A.axe_geom(butt, st['u'], st['b'])
    cut = A.bite_now(c)
    centre = butt + PR.unit(st['u']) * 0.45
    wrap = math.dist(A.CAM.pos, centre) < math.dist(A.CAM.pos, (x, 1.35 * A.H / 1.75, z)) - 0.15

    sp = F.trump_sp(t)

    def draw(p, j2, parts=parts, cut=cut, wrap=wrap):
        if wrap:                                                # the axe nearer than his shoulders: arms over it
            for sd in ('L', 'R'):
                V.arm(p, j2, sd, sp)
        _draw_axe_on(p.img, parts, cut)
    draw.held = True
    import cover                                            # the whole axe (haft too) recorded at its true depth for
    ds = [math.dist(A.CAM.pos, q) for q in A.axe_points(sol)]   # the picture check (complex-move fault 2: at 17.125 s
    cover.held_depth(draw, min(ds), max(ds))                # the haft showed with the blade off frame, unrecorded)
    draw.cover_name = 'axe'
    j['props'] = [draw]
    if wrap:
        j['wrap'] = {'L', 'R'}
    j['grip'] = {'L', 'R'}
    return j, _over_desk(parts)


def axe_items(t, T):
    """The axe in flight after he lets go (axe.py's falling arc), as a people_at item: (x, z, draw(im, cam))."""
    c = clip_time(t, T)
    if c < A.RELEASE or t >= T['out2'] + 1.0:
        return []
    pl = A.load_plan()
    fly = A.flight(pl, c - A.RELEASE)
    butt, u, b = fly
    parts, _, _ = A.axe_geom(butt, u, b)
    mid = np.asarray(butt, float) + PR.unit(u) * 0.45
    if mid[1] < -0.2:
        return []

    def draw(im, cam, parts=parts):
        _draw_axe_on(im, parts, False)
    return [(float(mid[0]), float(mid[2]), draw)]


def held_axe_items(t, T):
    """The held axe drawn again over him (Sam, 17 Dec, axe chat 5: "Clipping through neck as he swings, clips through
    desk line as it lands"). As a held prop the kit draws it BEFORE his head, and the bill's cuts are drawn after him,
    so his head and the cut covered a blade that is really 40-60 cm nearer us (axe.py measures it: the LAYER test).
    This item is sorted by the axe's nearest point, so it is drawn over him and the bill; only his fists stay over
    the haft (cut out of this layer where they grip)."""
    import vetoed as F
    if not (T['in1'] <= t < T['drop_axe']):
        return []
    c = clip_time(t, T)
    st, _ = A.state_full(c, A.load_plan())
    if st.get('butt') is None:
        return []
    _, (x, z) = F.trump_at(t)
    butt = np.asarray(st['butt'], float) + (x - st.get('x', A.X_MARK), 0.0, z - st['z'])
    parts, sol, _ = A.axe_geom(butt, st['u'], st['b'])
    cut = A.bite_now(c)
    u = PR.unit(st['u'])
    grips = [butt + u * A.GRIP_BUTT, butt + u * st.get('slide', A.GRIP_HIGH)]
    pts = [np.asarray(p, float) for p in A.axe_points(sol)]
    near = min(pts, key=lambda p: math.dist(A.CAM.pos, p))
    from PIL import ImageDraw

    def draw(im, cam, parts=parts, cut=cut, grips=grips):
        m = Image.new('L', (1080, 1920), 255)
        d = ImageDraw.Draw(m)
        for g in grips:                                     # his fists stay over the haft where they hold it
            (X, Y), k = A.CAM.project(tuple(float(v) for v in g))
            r = 1.35 * V.F.HAND['fist'] * A.UNIT * k if k else 30
            d.ellipse((X - r, Y - r, X + r, Y + r), fill=0)
        _draw_axe_on(im, parts, cut, mask=m)
    return [(float(near[0]), float(near[2]) - 0.02, draw)]
