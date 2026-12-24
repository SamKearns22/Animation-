#!/usr/bin/env python3
"""MAP  weightfall: a fall worked out from weight (research for R24, 24 Dec; needs `pip install pymunk`, MIT licence).

The person is twelve stiff sticks seen from the side, each with a real share of the body's weight and its real thickness, jointed so a knee or elbow bends one way only.
Muscles are springs pulling towards a pose; a fall is a list of [(second, pose, strength)]: 'arms out', then 'limp'. The floor (and any step or box) does the rest.
  start(who, F, i) ........... the sticks as frame i of a move has them, with the speed it had
  run(who, S, plan, ...) ..... keys, 24 a second, drawn by blocks_acts exactly as its own poses are
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, '../../../source'), HERE]
import numpy as np
import pymunk

import blocks_acts as AC
import blocks_body as B

FPS, SUB = 24, 40
SHARE = dict(pelvis=.26, chest=.26, head=.08, uarm=.028, farm=.022, thigh=.10, shin=.045, foot=.015)
UP = {'pelvis', 'chest', 'head'}
KIDS = [('pelvis', 'chest'), ('chest', 'head')] + [(a, b) for sd in 'LR' for a, b in (('chest', 'uarm' + sd), ('uarm' + sd, 'farm' + sd), ('pelvis', 'thigh' + sd), ('thigh' + sd, 'shin' + sd), ('shin' + sd, 'foot' + sd))]
# how far a joint can go, degrees: the child's lean less its parent's (lean: ahead is +; a limb's lean is from hanging straight down)
LIMIT = dict(chest=(-22, 55), head=(-45, 45), uarm=(-60, 185), farm=(2, 145), thigh=(-18, 125), shin=(-140, -2), foot=(-45, 25))
REST = dict(chest=2, head=0, uarm=10, farm=20, thigh=2, shin=-6, foot=0)
POWER = dict(chest=260, head=40, uarm=36, farm=16, thigh=240, shin=120, foot=22)
base = lambda n: n.rstrip('LR')


def dims(who):
    q = AC.Q(who)
    s, k = q.s, q.k
    L = dict(pelvis=q.sh * .42, chest=q.sh * .58, head=.25 * k, uarm=s['uarm'] * k, farm=s['farm'] * k, thigh=q.T, shin=q.S, foot=q.ball)
    r = dict(pelvis=(q.fr + q.bk) / 2, chest=(q.fr + q.bk) / 2 * .92, head=.10 * k, uarm=.05 * k, farm=q.r * .95, thigh=.075 * k * (1 + .3 * q.belly), shin=q.kn * .95, foot=.03 * k)
    return q, L, r


def start(who, F, i):
    """Leans and speeds of every stick at frame i (facing +z)."""
    def lean(f):
        J, R = B.joints(who, f), f['R']
        a = {}
        for n, b in (('pelvis', 'pelvis'), ('chest', 'chest'), ('head', 'head')):
            a[n] = math.atan2(R[B.B[b]][2, 1], R[B.B[b]][1, 1])
        for sd in 'LR':
            for n, p, c in (('uarm', 'sh', 'el'), ('farm', 'el', 'wr'), ('thigh', 'hip', 'kn'), ('shin', 'kn', 'an')):
                d = J[c + sd] - J[p + sd]
                a[n + sd] = math.atan2(d[2], -d[1])
            a['foot' + sd] = math.atan2(R[B.B['foot' + sd]][1, 2], R[B.B['foot' + sd]][2, 2])
        return a, J['P'][[2, 1]]
    a0, p0 = lean(F[i - 1])
    a1, p1 = lean(F[i])
    for d in (a0, a1):                                             # an arm turned towards us can look bent the wrong way: kept inside what a joint can do
        for p, c in KIDS:
            lo, hi = np.radians(LIMIT[base(c)])
            x = (d[c] - d[p] * (1 if (p in UP) == (c in UP) else -1) + math.pi) % (2 * math.pi) - math.pi
            d[c] = d[p] * (1 if (p in UP) == (c in UP) else -1) + min(max(x, lo + .02), hi - .02)
    w = {n: ((a1[n] - a0[n] + math.pi) % (2 * math.pi) - math.pi) * FPS for n in a1}
    return a1, p1, w, (p1 - p0) * FPS


def run(who, S, plan, seconds=2.5, things=(), push=(), mass=78., slick=(), pin=(), grip=.75):
    """plan [(t, {joint: degrees}, strength)]; push [(t0, t1, stick, (forward, up) newtons)]; slick [(t0, t1, foot)]; pin [(t0, t1, foot)]: caught; things: boxes (z0, z1, top)."""
    q, L, r = dims(who)
    a, hip, w, v = S
    sp = pymunk.Space()
    sp.gravity, sp.iterations = (0, -9.81), 60
    fl = pymunk.Segment(sp.static_body, (-30, -.5), (30, -.5), .5)
    sh = [fl] + [pymunk.Poly(sp.static_body, [(x0, -1), (x1, -1), (x1, y), (x0, y)], radius=.004) for x0, x1, y in things]
    for s in sh:
        s.friction, s.elasticity = grip, .12
        sp.add(s)
    # a stick runs from its joint (0,0) along its own +y (trunk) or -y (limb) or +x (foot)
    end = lambda n: (0, L[base(n)]) if n in UP else (L['foot'], 0) if base(n) == 'foot' else (0, -L[base(n)])
    Bd, shp, at = {}, {}, {'pelvis': np.array(hip, float)}
    ve = {'pelvis': np.array(v, float)}

    def turn(n, p, ang):
        c, s_ = math.cos(ang), math.sin(ang)
        return np.array([c * p[0] - s_ * p[1], s_ * p[0] + c * p[1]])
    ang = {n: (-a[n] if n in UP else a[n]) for n in a}            # pymunk turns anticlockwise with z to the right
    om = {n: (-w[n] if n in UP else w[n]) for n in a}
    joint = {}
    for p, c in KIDS:
        joint[c] = (0, 0) if base(c) == 'thigh' else end(p)
        d = turn(p, joint[c], ang[p])
        at[c] = at[p] + d
        ve[c] = ve[p] + om[p] * np.array([-d[1], d[0]])
    for n in a:
        m = SHARE[base(n)] * mass
        e = end(n)
        l = max(.05, math.hypot(*e))
        b = pymunk.Body(m, m * (l * l / 12 + r[base(n)] ** 2 / 4))
        b.center_of_gravity = (e[0] / 2, e[1] / 2)
        b.moment = m * (l * l / 12 + r[base(n)] ** 2 / 3)
        b.position, b.angle = tuple(at[n]), ang[n]
        d = turn(n, (e[0] / 2, e[1] / 2), ang[n])
        b.velocity, b.angular_velocity = tuple(ve[n] + om[n] * np.array([-d[1], d[0]])), om[n]
        rr = r[base(n)]
        A, E = (0, 0), e
        if base(n) == 'foot':
            A, E = (-q.heel, -q.an + rr), (q.ball + .02, -q.an + rr)
        elif n == 'head':
            A, E = (0, L['head'] * .60), (0, L['head'] * .64)
            rr = .135 * q.k
        elif n == 'chest':
            E = (0, L['chest'] * .9)
        s = pymunk.Segment(b, A, E, rr)
        s.filter, s.friction, s.elasticity = pymunk.ShapeFilter(group=1), grip, .10
        sp.add(b, s)
        Bd[n], shp[n] = b, s
    mus = {}
    sign = lambda c: -1 if c in UP else 1
    for p, c in KIDS:
        sp.add(pymunk.PivotJoint(Bd[p], Bd[c], joint[c], (0, 0)))
        lo, hi = np.radians(LIMIT[base(c)])
        # how the two leans become the two bodies' turn
        flip = p in UP and c not in UP                            # a limb on the trunk: its lean is measured from hanging, trunk's from standing, so lean(c) = turn(c), lean(p) = -turn(p)
        lo, hi = (-hi, -lo) if c in UP else (lo, hi)
        lim = pymunk.RotaryLimitJoint(Bd[p], Bd[c], lo, hi)
        lim.max_force = 4000
        k = POWER[base(c)]
        spg = pymunk.DampedRotarySpring(Bd[p], Bd[c], 0, 0, 0)
        sp.add(lim, spg)
        mus[c] = (spg, k)
    pins = [(t0, t1, pymunk.PivotJoint(sp.static_body, Bd['foot' + sd], tuple(np.array(Bd['foot' + sd].local_to_world((q.ball, -q.an + .02))))), [False]) for t0, t1, sd in pin]
    out, n = [], int(seconds * FPS) + 1
    dt = 1 / FPS / SUB
    T = [p[0] for p in plan]
    for i in range(n):
        out.append(_key(q, L, Bd))
        for j in range(SUB):
            t = (i + j / SUB) / FPS
            h = max(x for x in range(len(T)) if T[x] <= t + 1e-9)
            f = min(1, (t - T[h]) / .10)
            for c, (spg, k) in mus.items():
                g = lambda x: plan[x][1].get(c, plan[x][1].get(base(c), REST[base(c)]))
                u = lambda x: plan[x][2] if not isinstance(plan[x][2], dict) else plan[x][2].get(base(c), plan[x][2].get('', .1))
                tgt = g(h) * f + g(max(0, h - 1)) * (1 - f)
                st = u(h) * f + u(max(0, h - 1)) * (1 - f)
                # DampedRotarySpring's angle is a.angle - b.angle; ours is b - a
                spg.rest_angle = -math.radians(tgt) * sign(c)
                spg.stiffness, spg.damping = k * st, k * (.05 + .07 * math.sqrt(st))
            for t0, t1, nme, fo in push:
                if t0 <= t < t1:
                    b = Bd[nme]
                    e = end(nme)
                    b.apply_force_at_world_point(fo, b.local_to_world((e[0] * .8, e[1] * .8)))
            for sd in 'LR':
                shp['foot' + sd].friction = .01 if any(t0 <= t < t1 and x == sd for t0, t1, x in slick) else grip
            for t0, t1, J, on in pins:
                if t0 <= t < t1 and not on[0]:
                    sp.add(J)
                    on[0] = True
                elif t >= t1 and on[0]:
                    sp.remove(J)
                    on[0] = False
            sp.step(dt)
    return q, out


def _key(q, L, Bd):
    P = {n: b.local_to_world((0, 0)) for n, b in Bd.items()}
    deg = lambda n: math.degrees(-Bd[n].angle if n in UP else Bd[n].angle)
    p, c = deg('pelvis'), deg('chest')
    d = dict(hip=(P['pelvis'][0], P['pelvis'][1]), spine=(p, (p + c) / 2, c), head=deg('head'), knee=1.)
    for sd in 'LR':
        d[sd] = (P['foot' + sd][0], P['foot' + sd][1], -deg('foot' + sd))
        h = Bd['farm' + sd].local_to_world((0, -L['farm']))
        e, s = P['farm' + sd], P['uarm' + sd]
        m = ((h[0] + s[0]) / 2, (h[1] + s[1]) / 2)
        d['h' + sd] = ('at', h[0], h[1], e[0] - m[0], e[1] - m[1])
    return d


def frames(q, K):
    ks = []
    for i, d in enumerate(K):
        d = dict(d)
        hip = d.pop('hip')
        ks.append((i / FPS, q.key(hip, **d), 'line'))
    return AC.play(q, ks)
