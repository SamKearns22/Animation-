#!/usr/bin/env python3
"""MAP  flatsolid: the flat 2D people (blocks_flat) as true distances and solid shapes, handed to the two clipping checks by themselves (Sam, 24 Dec: "make sure our clipping comprehension, identification and
fixing is as strong as it can possibly be"; 17 Dec: "None of these tools should be opt-in"). Why: cover.py and world.py learned the old people (views.person) and never the new ones, so a hand inside
someone's chest and a man standing in a table passed in silence (notes/clipping-job.md). Nothing here changes how anybody is drawn.

  zs(G, sd) .................... how far in front of the hips (metres, + towards us) a shoulder, elbow and hand are. A hand put somewhere by name (folded, on the lap ...) is laid ON the body there
  bands(G, d) .................. {part: (nearest, furthest)} from the lens, for someone whose middle is d metres away
  zmap(G, lab, names, at, d) ... the same for every dot of the drawing: (near, far) maps, arms and legs following their own bones
  solids(who, G, place) ........ clipcheck solids (body, head, arms, forearms, hands, thighs, shins, feet) where the drawing really put them; place(x, y, z) -> room metres
  sunk(G) ...................... [(hand or forearm, how deep m)]: his own arm inside his own chest, where the drawing shows it
  lies_over(G, sd) ............. how much of his forearm and hand lies over his own trunk in the picture
  switch(G) .................... {side: 'front' | 'behind'} for each arm that lies across his own body: an arm that changes between two pictures went through him (world's OWN check)

blocks_people.draw calls cover.flat_person (cover's layers, one a part) and, inside cover.nearest(img), lays every dot by its distance: whoever is nearer shows, whatever order a film draws in.
"""
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blocks_body as B                 # noqa: E402
import blocks_flat as FL                # noqa: E402

BODY = .12              # m: a body's half depth, as cover.TORSO
HEAD_R = .100           # m: the skull
HAND = .045
SUNK = .11              # m: an own hand or forearm this deep inside the chest is through his clothes, not resting on them (the worst in 25,000 pictures of recorded moves: .107; a flat sleeve over a flat chest hides less)
SUNK_MIN = .30          # the share of the forearm and hand that must lie over the trunk in the picture


def _ring(G, y):
    """(middle of the body at height y in the picture and in depth, across, front: 3D; half width, front, back in metres)."""
    J, k = G['J'], G['k']
    c, ax, az = B.body_ring(J, y, 0.)[:3]
    w, f, b = (v * k for v in FL._w(G, y))
    p = FL._on(G, y)[0]
    return np.array([p[0], p[1], c[2]]), ax, az, w, f, b


def _trunk(G):
    if '_trunk' not in G:
        G['_trunk'] = [_ring(G, y) for y in np.linspace(.03, B.SHY - .05, 6)]
    return G['_trunk']


def _surface(G, p, front=True):
    """How far in front of the hips the clothes are at a place in the picture (None: the trunk is not there)."""
    J = G['J']
    best = None
    for c, ax, az, w, f, b in _trunk(G):
        if best is None or abs(p[1] - c[1]) < best[0]:
            best = (abs(p[1] - c[1]), c, ax, az, w, f, b)
    dy, c, ax, az, w, f, b = best
    half = max(abs(ax[0]) * w, abs(az[0]) * max(f, b))
    if dy > .10 or abs(p[0] - c[0]) > half:
        return None
    u = min(.95, abs(p[0] - c[0]) / max(half, 1e-6))
    fwd = max(az[2] * f, -az[2] * b, abs(ax[2]) * w)                     # the side of the trunk that is towards us, whichever way he faces
    bck = max(-az[2] * f, az[2] * b, abs(ax[2]) * w)
    return float(c[2] - J['P'][2] + (fwd if front else -bck) * (1 - u ** 2.3) ** (1 / 2.3))


def zs(G, sd):
    J = G['J']
    z0 = J['P'][2]
    sh, el, ha = (float(J[q + sd][2] - z0) for q in ('sh', 'el', 'palm'))
    how = G.get('arm', {}).get(sd)
    if how and how != 'hang':                                            # put there by name on the flat drawing: its bones were never moved in depth
        front = G.get('z' + sd, 1) > 0
        for i, q in enumerate(('hand', 'el')):
            z = _surface(G, G[q + sd], front)
            v = (z + (HAND if front else -HAND)) if z is not None else (.06 if front else -.06)
            if i == 0:
                ha = v
            else:
                el = v if z is not None else (sh + ha) / 2
    return sh, el, ha


def bands(G, d):
    out = {'body': (d - BODY, d + BODY), 'head': (d - .10, d + .10), 'before': (d - .6, d)}
    J = G['J']
    for sd in 'LR':
        z = [d - v for v in zs(G, sd)]
        out['arm' + sd] = (min(z) - HAND, max(z) + .02)
    z = [d - (J[q + sd][2] - J['P'][2]) for sd in 'LR' for q in ('hip', 'kn', 'an')]
    out['legs'] = (min(z) - .06, max(z) + .06)
    return out


def _along(px, line, z):
    """The depth of each dot (metres in the picture) by the nearest place on a bent line."""
    px = np.asarray(px, np.float32)
    best = np.full(len(px), 1e9, np.float32)
    out = np.zeros(len(px), np.float32)
    for a, b, za, zb in zip(line, line[1:], z, z[1:]):
        v = b - a
        t = np.clip(((px - a) @ v) / max(1e-9, v @ v), 0, 1)
        q = np.hypot(px[:, 0] - np.float32(a[0]) - t * np.float32(v[0]), px[:, 1] - np.float32(a[1]) - t * np.float32(v[1]))
        m = q < best
        best = np.where(m, q, best)
        out = np.where(m, za + (zb - za) * t, out)
    return out


def zmap(G, lab, names, at, d):
    """near and far for every dot. at(xs, ys) -> the dots in the person's own metres."""
    near, far = np.full(lab.shape, d - BODY, np.float32), np.full(lab.shape, d + BODY, np.float32)      # his shadow and soft edges go with him
    R = bands(G, d)
    J = G['J']
    for i, nm in enumerate(names, 1):
        ys, xs = np.nonzero(lab == i)
        if not len(ys):
            continue
        n, f = R.get(nm, R['body'])
        if nm in ('armL', 'armR'):
            sd = nm[-1]
            z = _along(at(xs, ys), [G['sh' + sd], G['el' + sd], G['hand' + sd]], zs(G, sd))
            n, f = d - z - HAND, d - z + HAND
        elif nm == 'legs':
            p = at(xs, ys)
            z = np.max([_along(p, [G['hip' + sd], G['kn' + sd], G['an' + sd]], [J[q + sd][2] - J['P'][2] for q in ('hip', 'kn', 'an')]) for sd in 'LR'], 0)
            n, f = d - z - .07, d - z + .07
        near[ys, xs], far[ys, xs] = n, f
    return near, far


def solids(who, G, place):
    import clipcheck as C
    J, s, k = G['J'], G['s'], G['k']
    z0 = J['P'][2]
    lk = .3 + .7 * s['limb']
    P = lambda p, z: np.asarray(place(float(p[0]), float(p[1]), float(z)))
    unit = float(np.linalg.norm(P((0, 1), 0) - P((0, 0), 0)))            # room metres to one of his
    out = []
    T = _trunk(G)
    for u in (-1, 0, 1):
        for a, b in ((0, 2), (2, 5)):
            q, r = [], []
            for c, ax, az, w, f, bk in (T[a], T[b]):
                rr = (f + bk) / 2
                m = c + az * (f - bk) / 2 + ax * u * max(0., w - rr)
                q.append(P(m, m[2] - z0))
                r.append(rr)
            out.append(C.capsule(who, 'body', q[0], q[1], min(r) * unit))
    import blocks_poses as PO
    sp = PO.spots(G)
    h = (sp['crown'] + sp['chin']) / 2
    out.append(C.sphere(who, 'head', P(h, J['H'][2] - z0), HEAD_R * k * s.get('head', 1.) * unit))
    for sd in 'LR':
        a, e, w = zs(G, sd)
        S, E, H = P(G['sh' + sd], a), P(G['el' + sd], e), P(G['hand' + sd], w)
        out += [C.capsule(who, 'arm' + sd, S, E, .045 * k * lk * unit), C.capsule(who, 'forearm' + sd, E, H, .036 * k * lk * unit), C.sphere(who, 'hand' + sd, H, HAND * unit)]
        z = lambda q: J[q + sd][2] - z0
        hp, kn, an = P(G['hip' + sd], z('hip')), P(G['kn' + sd], z('kn')), P(G['an' + sd], z('an'))
        out += [C.capsule(who, 'thigh' + sd, hp, kn, .062 * k * lk * unit), C.capsule(who, 'shin' + sd, kn, an, .045 * k * lk * unit),
                C.capsule(who, 'foot' + sd, P(G['heel' + sd], z('heel')), P(G['ball' + sd], z('ball')), .03 * k * unit)]
    return out


def _over(G, sd):
    """The points of a forearm and hand that lie over his own trunk in the picture, with their depth: [(z, front of the clothes there, back of them)], and what share of them."""
    a, e, h = zs(G, sd)
    out, n = [], 9
    for u in np.linspace(.15, 1, n):
        p = G['el' + sd] * (1 - u) + G['hand' + sd] * u
        f = _surface(G, p)
        if f is not None:
            out.append((e * (1 - u) + h * u, f, _surface(G, p, False)))
    return out, len(out) / n


def lies_over(G, sd):
    """How much of a forearm and hand (0 to 1) lies over his own trunk in the picture."""
    return sum(_surface(G, G['el' + sd] * (1 - u) + G['hand' + sd] * u) is not None for u in np.linspace(.15, 1, 9)) / 9


def sunk(G):
    out = []
    if G['side']:                                                        # side on the near arm is always drawn over him and the far one under: nothing can show through (wide hips read as sunk: 10 passed moves, 24 Dec)
        return out
    for sd in 'LR':
        if G.get('arm', {}).get(sd) or sd in FL.arms_behind(G):
            continue
        pts, share = _over(G, sd)
        deep = [min(f - z, z - b) for z, f, b in pts if b < z < f]
        if share >= SUNK_MIN and deep and max(deep) > SUNK:
            out.append(('arm' + sd, round(max(deep), 3)))
    return out


def switch(G):
    out = {}
    if G['side']:
        return out
    bh = FL.arms_behind(G)
    for sd in 'LR':
        if _over(G, sd)[1] >= SUNK_MIN:
            out[sd] = 'behind' if sd in bh else 'front'
    return out
