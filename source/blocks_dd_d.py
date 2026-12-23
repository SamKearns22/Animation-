#!/usr/bin/env python3
"""MAP  blocks_dd_d: DOCTOR DOOM as flat drawings, front, side and back (Dumbsday V2's people drawn flat, group D; notes/dumbsday-flat-plan.md).

Importing this file adds 'dd_doom' to the cast. He is drawn by blocks_flat like everyone (track, then person), but every piece of him is his own:
  _cloak_back / _cloak_over .. the cloak: hanging behind him from the front, over his back from the side and behind
  _tunic, _plate, _belt ...... the panelled chest plate, its belt and the tunic to his knees
  _arm ....................... sleeve first, the mantle over it, then the steel gauntlet and circle hand (so a hand laid on the chest lies over everything)
  _mantle, _hood, _mask ...... the green cloth over his shoulders, the hood, the steel mask (front, side; from behind only the hood). F['ex']['grin']=1: the rollercoaster's happy mask
  cloth(G list) .............. the cloak's weight: it hangs from the shoulders and upper arms, and its hem follows late (called by blocks_flat.track)
  floating(t) ................ a standing frame lifted LIFT metres, feet hanging, with V2's slow bob
  seated(t) .................. sat in the rollercoaster: arms up, happy mask, cloak blown back (F['wind'])
  POSES, V2_PLACE, perform ... his arm moves: perform([(time, 'L'|'R'|'both', pose), ...], n) gives the frames
"""
import math
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blocks_body as B          # noqa: E402
import blocks_flat as FL         # noqa: E402
from blocks_flat import INK, SG, VIEWS, _on, body, rad, wrap     # noqa: E402

STEEL, STEEL_L, STEEL_D = (168, 172, 174), (198, 202, 202), (126, 131, 135)      # V2's own colours, a step lighter in the greens so that the thin line shows on them
GREEN, LINING, INSIDE = (48, 68, 55), (31, 43, 36), (17, 21, 20)
PLATE, PANEL, STUD = (62, 67, 67), (82, 88, 87), (112, 118, 116)
TUNIC, SLEEVE, BELT, BOOT = (43, 52, 46), (57, 64, 61), (38, 40, 40), (52, 56, 58)
SLOT = (18, 20, 22)
LIFT = 1.0                       # he floats this high (V2's plan)
FPS = 24.

B.WEAR['doom'] = dict(hem=-.055, grow=.026, sleeve=1.0, vneck=0)
B.CAST['dd_doom'] = dict(B.MAN, style='none', skin=B.SK, hair=(40, 34, 32), brow=(40, 34, 32), torso='m2', face='patriot', masked=True, unit=.00089, size=1.03, long=1.25, wide=1.27, waist=1.18, hips=1.10, limb=1.16, deep=1.13,
                         thigh=.376, shin=.376, uarm=.315, farm=.276, neck=76, wear='doom', top=TUNIC, legs=TUNIC, shoe=BOOT)      # 'face' only measures the skull under the mask: it is never drawn


# ------------------------------------------------------------------------------------------------ small helps
def _smooth(p, closed=True):
    return FL._curve(np.asarray(p, float), closed)


def _hp(G, p, roll=0., shift=(0., 0.)):
    """Points of the head drawing (metres; x to the right of the picture, y up from where the head turns on the neck) where the head is now."""
    p = np.asarray(p, float) * G['k'] + np.asarray(shift, float) * G['k']
    c, s = math.cos(rad(roll)), math.sin(rad(roll))
    return G['A'] + np.stack([p[..., 0] * c + p[..., 1] * s, -p[..., 0] * s + p[..., 1] * c], -1)


def _headset(G):
    """Where the head sits, how it tilts, and which drawing of it is used."""
    s, J, v, p = G['s'], G['J'], G['view'], G['p']
    Rh, u = J['R'][B.B['head']], J['u']
    a = _on(G, B.COLLAR)[0]
    n3 = J['R'][B.B['neck']] @ np.array([0, s['neck'] * u, 7 * u])
    G['A'] = a + np.array([n3[0], n3[1] - (0 if G['side'] else FL.TIP * .6) * n3[2]])
    yaw = wrap(VIEWS[v] + (p['head'] or 0))
    if G['side']:
        roll = math.degrees(math.atan2(Rh[0, 1], Rh[1, 1])) * .9
    else:
        o = 1 if v == 'front' else -1
        roll = float(np.clip(-math.degrees(math.atan2(o * Rh[1, 0], abs(Rh[0, 0]) + .3)) * 1.3, -26, 26))
    H = B.Ry(-VIEWS[v]) @ Rh
    nod = float(np.clip(math.degrees(math.asin(float(np.clip(-H[1, 2], -1, 1)))), -16, 16))
    return 'front' if abs(yaw) < 45 else 'back' if abs(yaw) > 135 else 'side', (1 if yaw > 0 else -1), roll, nod


# ------------------------------------------------------------------------------------------------ the cloak
def cloth(out, fps=FPS):
    """The cloak's weight, picture by picture: each side of it hangs from a shoulder and that upper arm; a third, two thirds and the whole way down follow later and later, and swing
    a little past. Told once for a whole move (blocks_flat.track), so every picture of it agrees."""
    if not out:
        return
    n = len(out)
    x = np.array([[g['J']['P'][0], g['J']['P'][1]] for g in out])
    vx, vy = [np.clip(np.gradient(x[:, i]) * fps, -2.5, 2.5) if n > 1 else np.zeros(n) for i in (0, 1)]
    T = np.array([[_spread(g, sd) for sd in 'LR'] for g in out])           # how far each arm carries the cloak outwards
    wind = np.array([float(g['J']['F'].get('wind', 0.)) for g in out])     # the rollercoaster: blown back (m at the hem)
    t = np.array([float(g['J']['F'].get('t', i / fps)) for i, g in enumerate(out)])
    want = np.concatenate([T, (-.16 * vx)[:, None], (-.10 * vy)[:, None]], 1)
    prev, nodes = want, []
    for w, z in ((2 * math.pi * 1.55, .62), (2 * math.pi * 1.25, .55), (2 * math.pi * 1.0, .50)):
        s, d, o = prev[0].copy(), np.zeros(4), []
        for q in prev:
            for _ in range(4):
                d = d + (w * w * (q - s) - 2 * z * w * d) / (4 * fps)
                s = s + d / (4 * fps)
            o.append(s.copy())
        prev = np.array(o)
        nodes.append(prev)
    for i, g in enumerate(out):
        a = 2 * math.pi * t[i]
        air = [.010 * u * math.sin(a / 3.4 - 1.1 * j) + .005 * u * math.sin(a / 1.9 - 1.7 * j) for j, u in enumerate((.33, .67, 1.))]      # the air moves it a little, always
        g['cloth'] = dict(L=[m[i, 0] for m in nodes], R=[m[i, 1] for m in nodes], x=[m[i, 2] + a_ for m, a_ in zip(nodes, air)], y=float(nodes[2][i, 3]), wind=wind[i])


def _spread(G, sd):
    """0: that arm hangs; 1: held straight out; it carries the cloak on it (metres outwards of the hem)."""
    d = G['el' + sd] - G['sh' + sd]
    u = B.unit(d)
    return float(np.clip((u[1] + .97) / 1.0, 0, 1)) * (.24 if not G['side'] else .08)


def _hem_y(G):
    """The hem hangs just below his boots; never into the floor."""
    P = G['J']['P'][1]
    return max(P - .93 * G['k'] + G['cloth']['y'] + (0 if G['side'] else .55 * G['cloth']['wind']), G['J']['F'].get('floor', 0.) + .02)


def _cloak_pts(G):
    """Front or back: the cloak's outer edge on each side of the picture (+1 right, -1 left), from the shoulder to the hem."""
    k, C = G['k'], G['cloth']
    yh = _hem_y(G)
    c = _on(G, .0)[0]
    E = {}
    for sd, sg in SG.items():
        o = sg * (1 if G['view'] == 'front' else -1)
        A, u = G['sh' + sd], B.unit(G['el' + sd] - G['sh' + sd])
        up = float(np.clip((u[1] + .97) / 1., 0, 1))
        top = A + np.array([o * .015, .035]) * k * (1 - up) + (u * .11 + np.array([0, .012])) * k * up      # carried on the upper arm when that is raised
        s0 = abs(A[0] - c[0]) / k                                            # half his shoulders
        base = [s0 + .070, s0 + .105, s0 + .150]
        P = [top]
        for j, f in enumerate((.30, .64, 1.)):
            y = top[1] + (yh - top[1]) * f
            sp = C[sd][j] * (.66, .78, .88)[j]
            P.append(np.array([c[0] + o * k * (base[j] + sp) + C['x'][j] * k, y]))
        E[o] = np.array(P)
    return E, yh


def _edge(P, n=14):
    """A smooth fall through the shoulder and the three hanging points."""
    return B.smooth_line(np.c_[P, np.zeros(len(P))], n)[:, :2]


def _hem(a, b, k, dip=.022, waves=3):
    """The hem from a to b: long soft waves, one for each fold."""
    t = np.linspace(0, 1, 8 * waves + 1)[1:-1]
    return np.array([a + (b - a) * q + [0, -k * (dip * math.sin(math.pi * q) + .010 * (1 - math.cos(2 * math.pi * waves * q)) / 2)] for q in t])


def _cloak_behind(S, G):
    """From the front: its dark inside behind him, its green outside turned over along both edges."""
    k = G['k']
    E, yh = _cloak_pts(G)
    a, b = _edge(E[1]), _edge(E[-1])
    c = _on(G, .40)[0]
    m = S.poly(np.vstack([[c + [0, .03 * k]], a, _hem(a[-1], b[-1], k), b[::-1]]))
    S.shape(m, LINING)
    mid = (a + b) / 2
    for e in (a, b):                                                      # the turned edge: narrow at the shoulder, a hand wide at the hem
        w = np.linspace(.12, .30, len(e))[:, None]
        q = e + (mid - e) * w * np.array([1., 0]) + [0, 0]
        S.shape(S.poly(np.vstack([e, [(e[-1] + q[-1]) / 2 - [0, .012 * k]], q[::-1]])), GREEN, .9)
    for t in (.36, .64):                                                    # two folds inside, seen below the tunic
        S.line((a * t + b * (1 - t))[len(a) // 2:] + [0, .008 * k], .6, clip=m)


def _cloak_back(S, G):
    """From behind: the whole cloak, shoulders to hem."""
    k = G['k']
    E, yh = _cloak_pts(G)
    a, b = _edge(E[1]), _edge(E[-1])
    c = _on(G, .44)[0]
    m = S.poly(np.vstack([[c + [0, .03 * k]], a, _hem(a[-1], b[-1], k, waves=4), b[::-1]]))
    S.shape(m, GREEN)
    top = _on(G, .30)[0]
    for t in (.24, .41, .59, .76):
        q = a * t + b * (1 - t)
        i = int(len(q) * (.34 if .3 < t < .7 else .24))
        S.line(q[i:-1], .7, clip=m)
    return m


def _cloak_side(S, G, part):
    """From the side: over the back and down, trailing behind him. part 'far': its inside, seen past his legs."""
    k, g, C = G['k'], G['face'], G['cloth']
    yh = _hem_y(G)
    b = lambda y: FL._drape(G, y)[2]
    at = lambda p: body(G, np.array(p, float) * [g, 1])
    c = _on(G, 0.)[0]
    back0, tr = at([(-b(.44) - .020, .44)])[0], C['wind']
    P = [back0]
    F0 = at([(-.045, .30)])[0]
    Q = [F0]
    for j, f in enumerate((.32, .66, 1.)):
        y = back0[1] + (yh - back0[1]) * f
        lift = tr * f ** 1.5 * .55
        x = c[0] + k * (-g * (b(.05) + (.035, .100, .190)[j] + tr * f ** 1.3 + C['R' if G['near'] == 'R' else 'L'][j]) + C['x'][j])
        P.append(np.array([x, y + lift * k]))
        y2 = F0[1] + (yh - F0[1]) * f
        Q.append(np.array([c[0] + k * (g * (-.050, -.075, -.115)[j] - g * tr * f ** 1.3 * .85 + C['x'][j] * .8), y2 + lift * .8 * k]))
    bk, fr = _edge(np.array(P)), _edge(np.array(Q))
    if part == 'far':
        fr = fr + np.array([g * .075 * k, .012 * k]) * np.linspace(.2, 1, len(fr))[:, None]
        S.shape(S.poly(np.vstack([fr, _hem(fr[-1], bk[-1] + [0, .012 * k], k, .004, 2), bk[::-1]])), LINING)
        return
    m = S.poly(np.vstack([at([(.0, .46)]), fr, _hem(fr[-1], bk[-1], k, .010, 2), bk[::-1]]))
    S.shape(m, GREEN)
    i = len(fr) // 4
    for t in (.36, .68):
        S.line((fr * (1 - t) + bk * t)[i + int(8 * t):-1], .7, clip=m)


# ------------------------------------------------------------------------------------------------ tunic, plate, belt
def _tunic(S, G):
    """The dark tunic from the belt to the knees. Sat down it lies along the thighs."""
    k, g, s = G['k'], G['face'], G['s']
    sw = G['cloth']['x'][1] * .5
    sat = FL._lift(G)
    if G['side'] and sat > .4:                                             # sat: the tunic lies over the thigh to the knee
        H, K = G['hip' + G['near']], G['kn' + G['near']]
        P = np.vstack([body(G, np.array([(-FL._w(G, .03)[2], .06), (FL._w(G, .03)[1], .06)]) * [g, 1])])
        m = S.poly(np.vstack([P, [H + (K - H) * .3 + [0, .09 * k], H + [-g * .12 * k, -.09 * k]]]))
        S.tube(np.linspace(H, H + (K - H) * .92, 8), np.linspace(.100, .084, 8) * k, m)
        S.shape(FL._close(m, .10 * k * S.px), TUNIC, soft=.008 * k * S.px)
        return
    if G['side']:
        f, b = FL._w(G, .03)[1], FL._w(G, .03)[2]
        q = [((G['kn' + sd] - G['hip' + sd])[0]) * g / k for sd in 'LR']
        fr = [(f, .06), (f + .004, -.05), (f + .012, -.20), (max(f + .026, max(q) + .095), -.40)]
        bk = [(-b, .06), (-b - .006, -.05), (min(-b + .005, min(q) - .085), -.388)]
        a, z = np.array(fr[-1]), np.array(bk[-1])                             # its hem hangs in a soft wave, lower in front
        hem = np.array([a + (z - a) * q + [0, -.009 * math.sin(math.pi * q) - .004 * math.sin(3 * math.pi * q)] for q in np.linspace(0, 1, 13)[1:-1]])
        P = np.vstack([_smooth(fr, False), hem, _smooth(bk, False)[::-1]]) * [g, 1]
        Q = body(G, P) + np.array([1, 0]) * (np.clip(-P[:, 1] / .4, 0, 1) ** 1.4 * sw * k)[:, None]
    else:
        w = FL._w(G, .02)[0]
        kx = [abs((G['kn' + sd] - _on(G, 0)[0])[0]) / k for sd in 'LR']
        hw = max(w + .035, max(kx) + .100)
        low = -.44 * (1 - .82 * sat)
        r = np.array([(w - .004, .07), (w + .002, -.03), (w + .4 * (hw - w), low * .5), (hw, low)])
        r = _smooth(r, False)
        hem = np.array([(x, low - .012 * math.cos(math.pi * x / hw)) for x in np.linspace(hw, -hw, 15)[1:-1]])
        P = np.vstack([r, hem, (r * [-1, 1])[::-1]])
        Q = body(G, P)
        Q = Q + np.array([1, 0]) * (np.clip(-P[:, 1] / .44, 0, 1) ** 1.4 * sw * k)[:, None]
    m = S.poly(Q)
    S.shape(m, TUNIC)
    if G['side'] or sat > .3:
        return
    for x0, x1 in ((.052, .064), (-.052, -.064)):                       # its front panel (behind: two folds)
        S.line([body(G, [(x0 + (x1 - x0) * t, .03 - .47 * t)])[0] + [sw * k * t ** 1.4, 0] for t in np.linspace(0, 1, 9)], .7, clip=m)


def _trunk(S, G):
    """Chest and belly: the dark coat, and the panelled plate on its front."""
    k, g = G['k'], G['face']
    ys = np.linspace(.455, .02, 14)
    if G['side']:
        fr = FL._over([(FL._w(G, y)[1], y) for y in ys])
        bk = [(-FL._w(G, y)[2], y) for y in ys]
        P = np.vstack([_smooth([(.0, .462)] + fr, False), _smooth([(-.05, .47)] + bk, False)[::-1]]) * [g, 1]
    else:
        r = _smooth([(0, .50), (.08, .50), (.17 * 1.2, .465), (.225, .43)] + [(FL._w(G, y)[0] - .004, y) for y in ys[2:]], False)
        P = np.vstack([r, (r * [-1, 1])[::-1]])
    m = S.poly(body(G, P))
    S.shape(m, SLEEVE if G['view'] != 'back' else TUNIC)
    G['torso'] = m
    if G['view'] == 'front':
        _plate(S, G, m)
    elif G['side']:
        f = lambda y: float(np.interp(y, [q[1] for q in fr][::-1], [q[0] for q in fr][::-1]))
        at = lambda p: body(G, np.array(p, float) * [g, 1])
        y = np.linspace(.42, .085, 9)
        S.shape(S.poly(at([(f(q) + .02, q) for q in y] + [(f(q) - .062, q) for q in y[::-1]])), PLATE, .9, clip=m)
        for a in np.linspace(.355, .100, 5):                              # the panels, edge on
            S.shape(S.poly(at([(f(a) - .044, a + .021), (f(a) - .008, a + .021), (f(a) - .008, a - .021), (f(a) - .044, a - .021)])), PANEL, .6, clip=m)
        for e in S.edge(m):                                                # none when he is out of the picture
            S.stroke(e, 1, closed=True)
    _belt(S, G)


def _plate(S, G, m):
    """The chest plate: a raised border, five across and five down, a stud in every panel."""
    hw = lambda y: np.interp(y, [.07, .40], [.128, .158])
    t, b = .40, .066
    S.shape(S.poly(body(G, [(-hw(t), t), (hw(t), t), (hw(b), b), (-hw(b), b)])), PLATE, 1, clip=m)
    rows, cols, gap = 5, 5, .0055
    y1, y0 = .352, b + .008
    for r in range(rows):
        a, z = y1 + (y0 - y1) * r / rows - gap, y1 + (y0 - y1) * (r + 1) / rows + gap
        for c in range(cols):
            q = lambda u, y: ((-1 + 2 * u) * (hw(y) - .016), y)
            u0, u1 = c / cols + .018, (c + 1) / cols - .018
            S.shape(S.poly(body(G, [q(u0, a), q(u1, a), q(u1, z), q(u0, z)])), PANEL, .6, soft=.5 * S.ss)
            um, ym, d = (u0 + u1) / 2, (a + z) / 2, .0085
            x, y = q(um, ym)
            S.fill(S.poly(body(G, [(x - d, y), (x, y + d), (x + d, y), (x, y - d)])), STUD)


def _belt(S, G):
    g = G['face']
    if G['side']:
        a, b = FL._w(G, .04)[1] + .005, FL._w(G, .04)[2] + .004
        S.shape(S.poly(body(G, np.array([(-b, .072), (a, .072), (a + .002, .022), (-b, .022)]) * [g, 1])), BELT, 1)
        S.shape(S.poly(body(G, np.array([(a - .018, .080), (a + .010, .080), (a + .010, .014), (a - .018, .014)]) * [g, 1])), STEEL, .9)
        return
    w = FL._w(G, .045)[0] + .004
    S.shape(S.poly(body(G, [(-w, .072), (w, .072), (w + .002, .022), (-w - .002, .022)])), BELT, 1)
    if G['view'] == 'front':
        S.shape(S.poly(body(G, _smooth([(-.044, .084), (-.044, .084), (.044, .084), (.044, .084), (.036, .047), (.044, .010), (.044, .010), (-.044, .010), (-.044, .010), (-.036, .047)]))), STEEL, .95)
        S.shape(S.poly(body(G, [(-.024, .064), (.024, .064), (.024, .030), (-.024, .030)])), BELT, .8)


# ------------------------------------------------------------------------------------------------ legs
def _legs(S, G, sides):
    """Dark legs under the tunic, steel greaves, boots hanging toes down."""
    k = G['k']
    lk = .35 + .65 * G['s']['limb']
    for sd in sides:
        H, K, A = G['hip' + sd], G['kn' + sd], G['an' + sd]
        FL._shoe(S, G, sd, BOOT)
        S.shape(S.tube(np.linspace(H, K, 8), np.linspace(.084, .062, 8) * k * lk, end=True), TUNIC)
        a, z = K + (A - K) * .06, A + B.unit(A - K) * .020 * k
        q = np.linspace(a, z, 10)
        S.shape(S.tube(q, np.interp(np.linspace(0, 1, 10), [0, .12, .34, .8, 1], [.058, .064, .066, .050, .049]) * k * lk, start=False), STEEL_D)
        u = B.unit(z - a)
        n = np.array([-u[1], u[0]])
        for d in (.085, .345):
            S.line([a + u * d * k + n * x * (.064 if d < .1 else .049) * k * lk for x in (-1, 1)], .7)


# ------------------------------------------------------------------------------------------------ arms
def _sleeve(S, G, sd):
    s, k = G['s'], G['k']
    lk = .3 + .7 * s['limb']
    Sh, E, W = G['sh' + sd], G['el' + sd], G['wr' + sd]
    o = np.zeros(2)
    if not G['side']:
        c, ax, up = _on(G, B.SHY)
        o = (ax * (-1 if (Sh - c) @ ax > 0 else 1) * .004 - up * .055) * k
    path = FL._bent(G, Sh + o, E, W, .07)
    t = B.along(path)
    r = np.interp(t, [0, .15, .35, .5, .62, .85, 1], [.046, .062, .060, .056, .052, .044, .040]) * k * lk
    S.shape(S.tube(path, r), SLEEVE)


def _gauntlet(S, G, sd):
    """Steel from just below the elbow to the wrist, its cuff flaring to a point over the elbow; the hand a steel circle."""
    s, k = G['s'], G['k']
    lk = .3 + .7 * s['limb']
    Sh, E, W, H = G['sh' + sd], G['el' + sd], G['wr' + sd], G['hand' + sd]
    u = B.unit(W - E)
    n = np.array([-u[1], u[0]])
    L = np.linalg.norm(W - E)
    p = B.unit(E - Sh)                                                         # the cuff's point goes to the outside of the elbow's bend, and changes over little by little as the arm straightens
    w = float(np.clip(-math.degrees(math.atan2(p[0] * u[1] - p[1] * u[0], p @ u)) / 12., -1, 1))
    w = w * (1.5 - .5 * w * w)
    ca, cb = .09 - .11 * w, .09 + .11 * w
    S.shape(S.disc(H, B.hand_r(s) * k), STEEL)
    q = lambda a, b: E + u * a * L + n * b * k * lk
    P = [q(cb, -.061), q(cb, -.061), q(.09, 0), q(ca, .061), q(ca, .061), q(.24, .063), q(.55, .055), q(1.0, .043), q(1.0, .043), q(1.03, 0), q(1.0, -.043), q(1.0, -.043), q(.55, -.055), q(.24, -.063)]
    m = S.poly(_smooth(P))
    S.shape(m, STEEL)
    S.line(_smooth([q(cb + .13, -.08), q(.22, 0), q(ca + .13, .08)], False), .8, clip=m)          # the cuff's rim
    S.line([q(.86, -.06), q(.89, 0), q(.86, .06)], .8, clip=m)                                # the wrist band
    S.line([q(.36, 0), q(.60, 0), q(.84, 0)], .7, clip=m)                            # the ridge along it


# ------------------------------------------------------------------------------------------------ mantle, brooches, hood
def _mantle(S, G):
    """The cloak's cloth over his shoulders and the tops of his arms, wherever they are; in front it closes over the chest between the brooches."""
    k, g, v = G['k'], G['face'], G['view']
    if G['side']:
        sd = G['near']
        Sh, E = G['sh' + sd], G['el' + sd]
        u = B.unit(E - Sh)
        f, b = (lambda y: FL._w(G, y)[1]), (lambda y: FL._drape(G, y)[2])
        at = lambda p: body(G, np.array(p, float) * [g, 1])
        m = S.poly(at(_smooth([(-.06, .50), (.03, .49), (f(.42) + .006, .455), (f(.40) + .012, .405), (f(.38) - .012, .372), (.055, .350), (-.03, .33), (-b(.36) - .020, .33), (-b(.40) - .024, .40), (-b(.45) - .018, .47)])))
        S.tube(np.linspace(Sh + [0, -.01 * k], Sh + u * .150 * k, 6), np.linspace(.080, .088, 6) * k, m, start=True)
        m = FL._close(m, .16 * k * S.px)
        S.shape(m, GREEN, soft=.010 * k * S.px)
        _fold(S, G, sd, m)
        return m
    top = .52
    r = _smooth([(0, top), (.09, top), (.150, .492), (.215, .468), (.232, .425), (.205, .385), (.150, .366), (.085, .372), (0, .366 if v == 'front' else .372)], False)
    if v == 'back':
        r = _smooth([(0, top), (.09, top), (.150, .492), (.215, .468), (.232, .425), (.225, .350), (.12, .330), (0, .326)], False)
    m = S.poly(body(G, np.vstack([r, (r * [-1, 1])[::-1]])))
    for sd in 'LR':
        _cap(S, G, sd, m)
    m = FL._close(m, .34 * k * S.px)
    S.shape(m, GREEN, soft=.010 * k * S.px)
    for sd in 'LR':
        _fold(S, G, sd, m)
    return m


def _cap(S, G, sd, m=None):
    """The cloth on the top of an arm: loose round one that hangs; on one held out it lies close along the top and hangs below."""
    k = G['k']
    Sh, u = G['sh' + sd], B.unit(G['el' + sd] - G['sh' + sd])
    out = float(np.clip((u[1] + .9) / .6, 0, 1))
    end = Sh + (u * .150 + np.array([0, -.016 * abs(u[0])]) * out) * k
    return S.tube(np.linspace(Sh + [0, -.030 * k * (1 - .5 * out)], end, 6), np.linspace(.066, .088 - .012 * out, 6) * k, m, start=True)


def _raised_side(S, G, sd):
    """From the side, an arm lifted past the shoulder comes in front of the hood: its sleeve, and the cloth it carries."""
    k, Sh = G['k'], G['sh' + sd]
    _sleeve(S, G, sd)
    root = S.disc(Sh + [0, -.02 * k], .098 * k)
    m = _cap(S, G, sd)
    S.shape(m, GREEN, hide=root)


def _fold(S, G, sd, m):
    """One crease from the shoulder down the cloth on the arm."""
    k = G['k']
    Sh, u = G['sh' + sd], B.unit(G['el' + sd] - G['sh' + sd])
    n = np.array([-u[1], u[0]])
    mid = _on(G, .30)[0]
    n = n if n @ (Sh - mid) > 0 else -n
    if G['side']:
        n = np.array([-u[1], u[0]]) * G['face'] * -1
    S.line(_smooth([Sh + u * .035 * k + n * .012 * k, Sh + u * .085 * k + n * .024 * k, Sh + u * .142 * k + n * .026 * k], False), .7, clip=m)


def _brooches(S, G):
    """Two engraved silver discs at the plate's top corners and the chain between them (from the side: the near one, edge on)."""
    k, g = G['k'], G['face']
    if G['view'] == 'back':
        return
    def circ(x, y, rx, ry, n=32):
        c, ax, up = _on(G, y)
        return on(x, y, [(rx * math.cos(a), ry * math.sin(a)) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)])

    def on(x, y, q):                                                       # true to shape (the trunk's own heights are stretched), riding the chest
        c, ax, up = _on(G, y)
        return np.array([c + ax * (x + a) * k + up * b * k for a, b in q])
    if G['side']:
        f = FL._w(G, .40)[1]
        S.shape(S.poly(circ((f - .010) * g, .400, .022, .050)), STEEL, .95)
        S.shape(S.poly(circ((f - .006) * g, .400, .013, .037)), STEEL_L, .7)
        return
    X, Y, R = .148, .402, .051
    n = 12
    for i in range(n + 1):                                                 # links: one flat, one edge on
        t = i / n
        x, y = -X + 2 * X * t, Y - .010 - .020 * math.sin(math.pi * t)
        S.shape(S.poly(circ(x, y, .0165 if i % 2 else .0095, .0092 if i % 2 else .0048, 16)), STEEL, .6)
        if i % 2:
            S.fill(S.poly(circ(x, y, .0095, .0038, 12)), INSIDE)
    for sg in (-1, 1):
        x = sg * X
        S.shape(S.poly(circ(x, Y, R, R)), STEEL, 1)
        S.shape(S.poly(circ(x, Y, R * .78, R * .78)), STEEL_L, .8)
        if sg < 0:                                                          # his right: a star
            p = [((R * .66 if i % 2 == 0 else R * .24) * math.sin(math.pi * i / 8), (R * .66 if i % 2 == 0 else R * .24) * math.cos(math.pi * i / 8)) for i in range(16)]
            S.shape(S.poly(on(x, Y, p)), STEEL_D, .6, soft=.5 * S.ss)
        else:                                                               # his left: the barred cross
            bar = lambda a, b, c, d: S.fill(S.poly(on(x, Y, [(a * R, c * R), (b * R, c * R), (b * R, d * R), (a * R, d * R)])), STEEL_D)
            bar(-.07, .07, -.64, .64)
            bar(-.40, .40, .16, .30)
            bar(-.26, .26, -.32, -.18)


def _hood(S, G, hv, hg, roll, nod):
    """The hood: a tall soft point, wide at the temples, falling onto the shoulders. Its foot stays on the shoulders when the head moves."""
    k = G['k']
    h = lambda p: _hp(G, p, roll)
    if hv == 'front':
        up = [(0, .312), (.040, .300), (.092, .250), (.124, .165), (.140, .070), (.158, -.010)]
        lo = [(.185, .462), (.212, .436), (.150, .418), (.075, .404), (0, .398)]
        r = np.vstack([h(up), body(G, lo)])
        l = np.vstack([h(np.array(up) * [-1, 1]), body(G, np.array(lo) * [-1, 1])])
        S.shape(S.poly(_smooth(np.vstack([r, l[1:-1][::-1]]))), GREEN)
        for sg in (1, -1):                                                    # a fold down each side
            S.line(_smooth(np.vstack([h([(sg * .112, .080), (sg * .124, .000)]), body(G, [(sg * .150, .462)])]), False), .7)
        y = -.003 * nod / 10
        op = np.array([(0, .262), (.052, .246), (.092, .190), (.104, .100), (.100, .010), (.078, -.050), (.040, -.076), (0, -.084)])
        S.shape(S.poly(_smooth(h(np.vstack([op, (op * [-1, 1])[1:-1][::-1]]) + [0, y]))), INSIDE)
    elif hv == 'back':
        up = [(0, .314), (.042, .300), (.096, .250), (.128, .165), (.142, .070), (.158, -.010)]
        lo = [(.185, .458), (.205, .430), (.130, .385), (.060, .350), (0, .338)]
        r = np.vstack([h(up), body(G, lo)])
        l = np.vstack([h(np.array(up) * [-1, 1]), body(G, np.array(lo) * [-1, 1])])
        S.shape(S.poly(_smooth(np.vstack([r, l[1:-1][::-1]]))), GREEN)
        S.line(_smooth(np.vstack([h([(0, .300), (.004, .170), (.002, .040)]), body(G, [(0, .420)])]), False), .8)        # the seam down its middle
        for sg in (1, -1):
            S.line(_smooth(np.vstack([h([(sg * .070, .110), (sg * .088, .010)]), body(G, [(sg * .105, .430)])]), False), .7)
    else:
        q = lambda p: h(np.array(p, float) * [hg, 1])
        if G['side']:
            b, f = FL._drape(G, .42)[2], FL._w(G, .42)[1]
            foot = body(G, np.array([(-b - .034, .440), (-b - .010, .385), (-.02, .388), (f - .050, .400), (f + .006, .440), (f - .004, .478)]) * [G['face'], 1])
        else:
            foot = body(G, np.array([(-.19, .455), (-.13, .420), (0, .405), (.13, .420), (.17, .455), (.12, .49)]) * [hg, 1])
        back = q([(.092, .235), (.060, .292), (0, .314), (-.070, .290), (-.120, .215), (-.138, .110), (-.142, .010)])
        front = q([(.070, -.055), (.062, .000), (.066, .090), (.082, .180)])
        S.shape(S.poly(_smooth(np.vstack([back, foot, front]))), GREEN)
        S.line(_smooth(np.vstack([q([(-.040, .150), (-.062, .040)]), body(G, np.array([(-.070, .455)]) * [hg, 1])]), False), .7)
        S.shape(S.poly(_smooth(q([(.082, .236), (.092, .235), (.090, .180), (.080, .090), (.079, .000), (.080, -.050), (.068, -.078), (.052, -.040), (.048, .010), (.052, .090), (.066, .180)]))), INSIDE, .9)


# ------------------------------------------------------------------------------------------------ the mask
def _mask(S, G, hv, hg, roll, nod):
    """The steel mask. Front: a brow plate that dips to a hard V, deep slanted eye slots, a straight nose, cheek plates cut by a seam from each eye, a grim mouth slot and a squared
    chin; rivets. A small turn of the head slides it inside the hood; a nod drops it."""
    if hv == 'back':
        return
    k = G['k']
    grin = float(G['J']['F'].get('ex', {}).get('grin', 0))
    dip = -.0011 * nod
    if hv == 'front':
        sh = (.014 * G['p']['look'], dip)
        look = G['p']['look']
        h = lambda p: _hp(G, np.asarray(p, float), roll, sh)
        near = lambda p: h(np.asarray(p, float) + [.012 * look, 0])            # what stands out from the face slides a touch further
        half = np.array([(0, .232), (.050, .229), (.075, .212), (.084, .185), (.086, .150), (.085, .090), (.076, .038), (.058, -.006), (.040, -.034), (.040, -.034), (.022, -.044), (0, -.046)])
        face = S.poly(_smooth(h(np.vstack([half, (half * [-1, 1])[1:-1][::-1]]))))
        S.shape(face, STEEL)
        for sg in (1, -1):
            f = lambda p: near(np.array(p, float) * [sg, 1])
            S.line(_smooth(f([(.074, .118), (.066, .078), (.049, .046), (.043, .010)]), False), .85, clip=face)      # the cheek plate's edge, from the eye down to the mouth's corner
            # the eye slot
            e = [(.015, .112), (.015, .112), (.042, .129), (.075, .143), (.075, .143), (.071, .124), (.071, .124), (.050, .110), (.024, .103), (.024, .103)] if not grin else [(.014, .112), (.014, .112), (.030, .136), (.050, .138), (.070, .116), (.070, .116), (.052, .124), (.032, .120)]
            S.shape(S.poly(_smooth(f(e))), SLOT, .9)
            # the fold from the nose past the mouth to the jaw
            S.line(_smooth(f([(.019, .062), (.034, .046), (.043, .010), (.036, -.030)]), False), .85, clip=face)
        # the brow plate: a heavy band over the eyes with its V over the nose
        br = [(.086, .172), (.086, .172), (.050, .150), (.012, .124), (.012, .124), (0, .116)] if not grin else [(.086, .160), (.086, .160), (.050, .158), (.012, .142), (.012, .142), (0, .138)]
        tp = [(0, .150), (.020, .160), (.052, .184), (.084, .196), (.084, .196)] if not grin else [(0, .168), (.020, .172), (.052, .184), (.084, .186), (.084, .186)]
        r = np.array(tp + br)
        S.shape(S.poly(_smooth(near(np.vstack([r, (r * [-1, 1])[1:-1][::-1]])))), STEEL_D, .9, clip=face)
        S.line(near([(0, .24), (0, .150)]), .8, clip=face)                       # the seam up the forehead
        # the nose: one straight wedge
        S.shape(S.poly(_smooth(near([(-.007, .126), (-.007, .126), (.007, .126), (.007, .126), (.012, .084), (.020, .060), (.020, .060), (.008, .052), (-.008, .052), (-.020, .060), (-.020, .060), (-.012, .084)]))), STEEL_L, .9)
        if grin:
            t = np.linspace(math.pi, 0, 15)
            top = [(.050 * math.cos(a), .036 - .010 * math.sin(a)) for a in t]
            low = [(.050 * math.cos(a), .036 - .050 * math.sin(a)) for a in t[::-1]]
            m = S.poly(near(top + low))
            S.shape(m, SLOT, .9)
            S.shape(S.poly(near([(-.05, .05), (.05, .05), (.040, .014), (0, .008), (-.040, .014)])), STEEL_L, .7, clip=m)
        else:
            mo = [(0, .0265), (.027, .0260), (.040, .0175), (.040, .0175), (.036, .0120), (.024, .0170), (0, .0175)]
            r = np.array(mo)
            S.shape(S.poly(_smooth(near(np.vstack([r, (r * [-1, 1])[1:-1][::-1]])))), SLOT, .8)
            S.line(_smooth(near([(-.022, -.006), (0, .000), (.022, -.006)]), False), .8)      # the top of the chin plate
            S.line(near([(-.022, -.006), (-.026, -.040)]), .7, clip=face)
            S.line(near([(.022, -.006), (.026, -.040)]), .7, clip=face)
        rv = [(.062, .207), (.030, .208), (.066, .042), (.056, .016)]
        for x, y in rv:
            for sg in (1, -1):
                S.shape(S.disc(near([(x * sg * .96, y)])[0], .0036 * k), STEEL_D, .55, clip=face)
        for e in S.edge(face):                                                # none when he is out of the picture
            S.stroke(e, 1, closed=True)
        return
    h = lambda p: _hp(G, np.array(p, float) * [hg, 1], roll, (0, dip))
    prof = [(.070, .226), (.090, .222), (.104, .196), (.112, .156), (.112, .156), (.106, .140), (.106, .140), (.118, .110), (.133, .072), (.133, .072), (.114, .058), (.114, .058), (.118, .036), (.110, .026), (.116, .012), (.110, -.004), (.112, -.030), (.106, -.046), (.106, -.046), (.078, -.040), (.060, -.010), (.058, .060), (.062, .150)]
    face = S.poly(_smooth(h(prof)))
    hood = S.poly(_smooth(h([(.084, .30), (.088, .235), (.088, .180), (.076, .090), (.074, .000), (.080, -.062), (.080, -.12), (.2, -.12), (.2, .30)])))
    face = face & hood                                                            # it comes out from under the hood's rim
    S.shape(face, STEEL)
    S.shape(S.poly(_smooth(h([(.05, .190), (.090, .182), (.120, .158), (.120, .158), (.108, .134), (.108, .134), (.090, .140), (.05, .156)]))), STEEL_D, .9, clip=face)
    S.shape(S.poly(_smooth(h([(.084, .136), (.084, .136), (.103, .130), (.106, .122), (.100, .108), (.100, .108), (.086, .110)]))), SLOT, .8, clip=face)
    S.line(_smooth(h([(.112, .062), (.096, .046), (.090, .010), (.092, -.05)]), False), .8, clip=face)
    if grin:
        S.shape(S.poly(_smooth(h([(.13, .044), (.092, .054), (.092, .054), (.098, .018), (.13, .004)]))), SLOT, .8, clip=face)
    else:
        S.shape(S.poly(_smooth(h([(.13, .032), (.096, .018), (.096, .018), (.098, .011), (.13, .021)]))), SLOT, .7, clip=face)
        S.line(h([(.095, -.008), (.13, .002)]), .7, clip=face)
    for x, y in ((.094, .206), (.084, .030)):
        S.shape(S.disc(h([(x, y)])[0], .0034 * k), STEEL_D, .55, clip=face)
    for e in S.edge(face):
        S.stroke(e, 1, closed=True)


# ------------------------------------------------------------------------------------------------ all of him
def person(S, G):
    """Doom, back to front (blocks_flat.person hands him here)."""
    v = G['view']
    if 'cloth' not in G:
        cloth([G])
    hv, hg, roll, nod = _headset(G)
    B.told(G['who'], wrap(VIEWS[v] + (G['p']['head'] or 0)), VIEWS[v], solid=False)
    if G['side']:
        near, far = G['near'], 'L' if G['near'] == 'R' else 'R'
        _cloak_side(S, G, 'far')
        _sleeve(S, G, far)
        _gauntlet(S, G, far)
        _legs(S, G, (far, near))
        _tunic(S, G)
        _trunk(S, G)
        _cloak_side(S, G, 'near')
        _sleeve(S, G, near)
        _mantle(S, G)
        _brooches(S, G)
        _hood(S, G, hv, hg, roll, nod)
        _mask(S, G, hv, hg, roll, nod)
        if B.unit(G['el' + near] - G['sh' + near])[1] > .1:
            _raised_side(S, G, near)
        _gauntlet(S, G, near)
        return S
    order = 'LR' if G['J']['anL'][2] < G['J']['anR'][2] else 'RL'
    if v == 'front':
        _cloak_behind(S, G)
        _legs(S, G, order)
        _tunic(S, G)
        for sd in 'LR':
            _sleeve(S, G, sd)
        _trunk(S, G)
        for sd in 'LR':                                                 # an arm brought across him is drawn over his chest
            _sleeve(S, G, sd)
        _mantle(S, G)
        _hood(S, G, hv, hg, roll, nod)
        _brooches(S, G)
        _mask(S, G, hv, hg, roll, nod)
        for sd in 'LR':
            _gauntlet(S, G, sd)
        return S
    for sd in 'LR':
        _sleeve(S, G, sd)
        _gauntlet(S, G, sd)
    _legs(S, G, order)
    _tunic(S, G)
    _trunk(S, G)
    _cloak_back(S, G)
    _mantle(S, G)
    _hood(S, G, hv, hg, roll, nod)
    _mask(S, G, hv, hg, roll, nod)
    return S


B.CAST['dd_doom'].update(draw=person, cloth=cloth)


# ------------------------------------------------------------------------------------------------ floating
def bob(t):
    return .03 * math.sin(2 * math.pi * t / 2.4)


def floating(t=0., lift=LIFT, yaw=0.):
    """One frame: upright, LIFT off the ground, his boots hanging toes down, one leg a little behind the other."""
    f = B.frame()
    R = f['R']
    for sd, a, b in (('L', 2, 7), ('R', -3, 13)):
        R[B.B['thigh' + sd]] = B.Rx(-a) @ R[B.B['thigh' + sd]]
        R[B.B['shin' + sd]] = B.Rx(b) @ R[B.B['shin' + sd]]
        R[B.B['foot' + sd]] = B.Ry(SG[sd] * 7) @ B.Rx(44)
    f['root'] = np.array([0, .895 + lift + bob(t), 0.])
    f['t'] = t
    if yaw:
        f['R'] = np.einsum('ij,njk->nik', B.Ry(yaw), R)
    return f


# ------------------------------------------------------------------------------------------------ his arm moves
# Each arm: which way the upper arm and the forearm point (outwards from his body, up, towards us). From V2's hand places (story/dumbsday-v2-moves.txt), told in the picture's own plane
# wherever it can be, so that a flat arm never points down the lens.
POSES = dict(
    rest=((.20, -.97, .05), (.10, -.97, .20)),
    grand=((.85, -.53, .08), (.87, -.48, .15)),                # the poster pose: arms wide and a little down
    hang=((.12, -.96, .25), (-.02, -.93, .38)),                # falling past rest
    up=((.86, .42, .10), (.30, .95, .10)),                     # both arms thrown up
    slap=((.15, -.985, .04), (-.10, -.99, .06)),                 # hands flat on the outsides of his thighs
    wave_in=((.50, -.82, .28), (-.80, .52, .30)),              # the wave-off: the hand up before the chest
    wave_out=((.80, -.50, .20), (.88, .44, .20)),              # and flicked out, away
    open=((.66, -.74, .12), (.90, .36, .25)),                  # arms open, inviting
    palms=((.40, -.90, .18), (.74, .62, .28)),                 # palms up, elbows low
    chest=((.40, -.90, .16), (-.90, .42, .10)),                # a hand to the chest
    fist=((.55, -.82, .15), (.18, .95, .25)),                  # drawn back before a point
    jab=((.93, -.20, .30), (.97, .06, .25)),                   # a straight-armed point
    ride=((.55, .83, .05), (.26, .96, .05)),                   # the rollercoaster: arms in the air
)
V2_PLACE = {'grand': 'grand', 'hang fwd': 'hang', 'arms up': 'up', 'slap': 'slap', 'wave in': 'wave_in', 'wave out': 'wave_out', 'arms open': 'open', 'palms out near': 'palms', 'palm open': 'open', 'jab fist': 'fist', 'jab': 'jab',
            'g chest': 'chest', 'rest': 'rest'}                 # V2's own names for the same places


def seated(t=0., arms='ride', lift=0., wind=.5, grin=1., yaw=0.):
    """In the rollercoaster car: sat, arms in the air, the cloak and hood blown back by wind (metres at the hem), the happy mask."""
    f = B.frame()
    for sd in 'LR':
        f['R'][B.B['thigh' + sd]] = B.Rx(-84) @ B.Rz(SG[sd] * 4)
        f['R'][B.B['shin' + sd]] = B.Rx(4)
        aim(f, sd, *_dir(arms))
    f.update(root=np.array([0, .50 + lift, 0.]), t=t, wind=wind, ex=dict(grin=grin))
    if yaw:
        f['R'] = np.einsum('ij,njk->nik', B.Ry(yaw), f['R'])
    return f


def _dir(name):
    return [B.unit(d) for d in POSES[name]]


def _between(a, b, w):
    """The way from direction a to b, along the round, w 0..1 (a little past 1 is allowed)."""
    c = float(np.clip(a @ b, -1, 1))
    t = math.acos(c)
    if t < 1e-4:
        return b
    if t > math.pi - .05:
        b = B.unit(b + [0, 0, .1])
        t = math.acos(float(np.clip(a @ b, -1, 1)))
    return B.unit((math.sin((1 - w) * t) * a + math.sin(w * t) * b) / math.sin(t))


def aim(f, sd, u, w):
    """Point one arm's two bones (u, w: outwards, up, towards us) on a frame that faces the lens or is turned as a whole afterwards."""
    s = np.array([SG[sd], 1., 1.])
    for b, d in (('uarm', u), ('farm', w)):
        f['R'][B.B[b + sd]] = B.between(f['R'][B.B[b + sd]] @ np.array([SG[sd], 0, 0]), np.asarray(d) * s) @ f['R'][B.B[b + sd]]
    f['R'][B.B['hand' + sd]] = f['R'][B.B['farm' + sd]]


def pose(name, t=0., other=None, **k):
    """Doom holding a pose. other: the left arm's pose if it differs."""
    f = floating(t, **k)
    for sd, q in (('R', name), ('L', other or name)):
        aim(f, sd, *_dir(q))
    return f


def _ease(x):
    x = min(1., max(0., x))
    return x * x * x * (10 - 15 * x + 6 * x * x)


def perform(keys, n, fps=FPS, start='rest', t0=0., lift=LIFT, yaw=0., body=True):
    """His acting: keys [(time, 'L'|'R'|'both', pose), ...], where a pose is REACHED at its time (as V2's moves file: the same pose twice is a hold). Returns n frames.
    The upper arm leads and the forearm follows .07 s later; a fast arrival carries a little past and settles, but a slap stops dead on the thigh and the body gives. Both arms
    going up lift his chest, shoulders and chin; the hips and the float carry on throughout."""
    K = {}
    for sd in 'LR':
        q = sorted([(float(t), p) for t, s, p in keys if s in (sd, 'both')], key=lambda a: a[0])
        K[sd] = q if q and q[0][0] <= 0 else [(0., start)] + q
    lag = .07

    def arm(sd, t, bone):
        q = K[sd]
        t = t - (lag if bone else 0.)
        i = max([j for j in range(len(q)) if q[j][0] <= t], default=0)
        a = _dir(q[i][1])[bone]
        if i + 1 < len(q):
            (ta, _), (tb, nb) = q[i], q[i + 1]
            tb = tb - (lag if bone else 0.) if nb == 'slap' else tb          # hand and arm land together
            a = _between(a, _dir(nb)[bone], _ease((t - ta) / max(tb - ta, 1e-3)))
        if i > 0 and q[i][1] != 'slap':                                        # carried past, then settling
            (tp, pn), (tq, qn) = q[i - 1], q[i]
            fast = float(np.clip(math.acos(float(np.clip(_dir(pn)[bone] @ _dir(qn)[bone], -1, 1))) / max(tq - tp, .05) / 6., 0, 1))
            s = t - tq
            if fast > .1 and 0 <= s < 1.2:
                over = .085 * fast * math.exp(-5.5 * s) * math.sin(2 * math.pi * 1.6 * s)
                a = _between(_dir(pn)[bone], a, 1 + over) if np.linalg.norm(a - _dir(pn)[bone]) > .05 else a
        return a

    raised = lambda sd, t: float(np.clip((arm(sd, t, 0)[1] + .35) / .5, 0, 1))
    slaps = [t for t, p in {(t, p) for sd in 'LR' for i, (t, p) in enumerate(K[sd]) if p == 'slap' and (i == 0 or K[sd][i - 1][1] != 'slap')}]
    out = []
    for i in range(n):
        t = i / fps
        f = floating(t0 + t, lift)
        for sd in 'LR':
            aim(f, sd, arm(sd, t, 0), arm(sd, t, 1))
        if body:
            r = [raised(sd, t) for sd in 'LR']
            up = min(r)
            f['shrug'] = dict(L=.022 * r[0], R=.022 * r[1])
            hit = sum((1 - math.exp(-(t - a) * 40)) * math.exp(-(t - a) * 6.) for a in slaps if t >= a)
            f['root'] = f['root'] + [0, .025 * up - .030 * hit, 0]
            R = f['R']
            tilt = (r[1] - r[0]) * 1.6                                      # one arm out: the chest gives a little to the other side
            R[B.B['chest']] = B.Rz(tilt) @ B.Rx(-3. * up + 3.5 * hit)
            R[B.B['head']] = B.Rz(tilt * .4 + .8 * math.sin(2 * math.pi * t / 5.3)) @ B.Rx(-5. * up + 7. * hit + 1.2 * math.sin(2 * math.pi * t / 4.1 + 1))
        if yaw:
            f['R'] = np.einsum('ij,njk->nik', B.Ry(yaw), f['R'])
        out.append(f)
    return out
