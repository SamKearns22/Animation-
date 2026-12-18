"""R1 step 1 (learn), on the trial only: source/ is untouched; everything here is patched in while the sheet draws.

What it practises (notes/plans/r1-body-shapes.md, step 1):
  1. turned outline from width AND depth: each height of the body is two half ovals (front depth, back depth, one
     half width); turned, each edge is that oval's own reach at the angle, over the house body's (was: the front's
     width alone, new films set turned_curves 0).
  2. the arms go round the body: any pose (standing, seated), each arm checked along its length against the body's
     oval at that height (inflated by the arm's own half width); an elbow or hand inside is swung out round the
     shoulder-hand line (lengths kept). Replaces the trial's fixed splay (0.95 of the arm's width outside the
     widest point, which made the heavy man's stiff box).
  3. men's legs from the description: the hip joints (and feet) move out so the thigh's outer edge sits where the
     house man's does under his hem (0.81 of the hem's half width); the thigh's own width from 'legs'.
  4. seated: the solid seated body's legs and seat from the description (route T, the written table), or from the
     3D body's own weight and muscle numbers (route M); LEARN_SEAT picks.
"""
import math
import numpy as np

LEARN_SEAT = ['T']          # 'T' written table, 'M' the 3D body's own weight (route 1 tests both)
ARM_IN = 0.55               # an arm's centre may come this share of its half width inside the body's edge (it rests
#                             on the body: the house man's elbow sits 0.6 of the arm's half width out from his side)
ARMPIT = 150.0              # the arm meets the body down to here (the shoulder joint at 60)
LEG_OUT = 0.81              # the house man's thigh's outer edge over his hem's half width (103 / 127.5)


def _unit(v):
    n = math.sqrt(sum(c * c for c in v))
    return tuple(c / n for c in v) if n > 1e-9 else (0.0, 0.0, 0.0)


def _section(sp, V, B):
    """The body's half width, front depth and back depth at every 10 units of height (the description's)."""
    fig, sw = sp.get('figure'), sp.get('shoulders', 150)
    bottom = sp.get('bottom', V.JACKET)
    key = (fig, sw, bottom)
    if key in _SEC:
        return _SEC[key]
    fr, bk, ys = V._side_depths(dict(sp, figure=fig), fig, bottom)
    a = np.array([B.fig_half(fig, y, sw, bottom, B.seat_hem(sp)) for y in ys])
    _SEC[key] = (ys, a, fr, bk)
    return _SEC[key]


_SEC = {}


def _inside(p, r, sec):
    """How far point p (x, y, z) with radius r is inside the body's oval at its height: > 0 inside."""
    ys, a, fr, bk = sec
    if p[1] < ARMPIT or p[1] > ys[-1] + 40:          # above the armpit the arm joins the body
        return -1.0
    y = min(p[1], ys[-1])
    A = float(np.interp(y, ys, a)) + r
    D = float(np.interp(y, ys, fr if p[2] > 0 else bk)) + r
    return 1.0 - math.sqrt((p[0] / A) ** 2 + (p[2] / D) ** 2)


def _arm_hits(S, E, W, aw, sec):
    """The worst overlap along the upper arm and forearm (half widths tapering 1.0 to 0.7 of aw)."""
    worst = -9.0
    for (P, Q, r0, r1) in ((S, E, 1.0, 0.85), (E, W, 0.85, 0.7)):
        for t in np.linspace(0.15 if P is S else 0.0, 1.0, 8):
            pt = tuple(P[i] + (Q[i] - P[i]) * t for i in range(3))
            worst = max(worst, _inside(pt, (r0 + (r1 - r0) * t) * aw * (1 - ARM_IN), sec))
    return worst


def clear_arms(j, sp, V, B):
    """Each arm swung out round its shoulder-hand line until no part of it is inside the body (lengths kept); a hand
    inside the body (standing: at the hips) is first moved straight out to the body's side."""
    sec = _section(sp, V, B)
    aw = float(sp.get('arm_w', 30.0))
    for sd in 'LR':
        S, E, W = j['sh' + sd], j['el' + sd], j['wr' + sd]
        sg = 1.0 if S[0] > 0 else -1.0
        if _arm_hits(S, E, W, aw, sec) <= 0:
            continue
        ax = _unit(tuple(W[i] - S[i] for i in range(3)))      # 1. a bent arm (a hand placed: in the lap): the
        found = None                                           # elbow swung round the shoulder-hand line, outward
        for deg in range(3, 120, 3):
            for s in (1, -1):
                Er = _rot(E, S, ax, s * math.radians(deg))
                if Er[0] * sg > E[0] * sg and _arm_hits(S, Er, W, aw, sec) <= 0:
                    found = Er
                    break
            if found:
                break
        if found and not j.get('_hang'):
            j['el' + sd] = found
            continue
        if not j.get('_hang'):                                 # a hand placed (seated, on the thigh) that the body
            j['el' + sd], j['wr' + sd] = _lap_hand(j, sd, S, E, W, aw, sec, V)   # covers: along the thigh to the knee
            continue
        for deg in range(1, 60):                               # 2. a hanging arm: the whole arm out from the
            a = -sg * math.radians(deg)                        # shoulder (round the front-back axis) until it rests
            Er, Wr = _rot(E, S, (0.0, 0.0, 1.0), a), _rot(W, S, (0.0, 0.0, 1.0), a)   # on the body, not in it
            if _arm_hits(S, Er, Wr, aw, sec) <= 0:
                j['el' + sd], j['wr' + sd] = Er, Wr
                break
    return j


def _lap_hand(j, sd, S, E, W, aw, sec, V):
    """Seated: a hand on the thigh that the belly covers slides along the thigh toward the knee (and over to its
    outer side) until the arm is clear; the elbow swung out with it. The least overlap if none is clear."""
    K = V.knee_of(j, sd)
    H = j['hip' + sd]
    sg = 1.0 if S[0] > 0 else -1.0
    L1, L2 = math.dist(S, E), math.dist(E, W)
    best, score = (E, W), _arm_hits(S, E, W, aw, sec)
    for t in np.linspace(0.05, 0.6, 12):
        for out in (0.0, 12.0, 24.0):
            Wt = tuple(W[i] + (K[i] - H[i]) * t for i in range(3))
            Wt = (Wt[0] + sg * out, Wt[1], Wt[2])
            if math.dist(S, Wt) > L1 + L2 - 1:
                continue
            Et = _elbow(S, Wt, L1, L2, (E[0] + sg * 40.0, E[1], E[2]))
            h = _arm_hits(S, Et, Wt, aw, sec)
            if h < score:
                best, score = (Et, Wt), h
            if h <= 0:
                return best
    return best


def _rot(P, O, k, a):
    """P rotated by a about the axis through O along unit k (Rodrigues)."""
    v = tuple(P[i] - O[i] for i in range(3))
    c, s = math.cos(a), math.sin(a)
    kv = sum(k[i] * v[i] for i in range(3))
    kx = (k[1] * v[2] - k[2] * v[1], k[2] * v[0] - k[0] * v[2], k[0] * v[1] - k[1] * v[0])
    return tuple(O[i] + v[i] * c + kx[i] * s + k[i] * kv * (1 - c) for i in range(3))


def _elbow(S, W, L1, L2, E0):
    """Two-bone reach: the elbow for shoulder S and hand W, bent the way the old elbow E0 was."""
    d = min(math.dist(S, W), L1 + L2 - 0.5)
    u = _unit(tuple(W[i] - S[i] for i in range(3)))
    a = (L1 * L1 - L2 * L2 + d * d) / (2 * d)
    h = math.sqrt(max(0.0, L1 * L1 - a * a))
    off = tuple(E0[i] - S[i] for i in range(3))
    perp = tuple(off[i] - u[i] * sum(off[k] * u[k] for k in range(3)) for i in range(3))
    pu = _unit(perp) if math.sqrt(sum(c * c for c in perp)) > 1e-6 else (0.0, 0.0, -1.0)
    return tuple(S[i] + u[i] * a + pu[i] * h for i in range(3))


def legs_out(j, sp, V, B):
    """Men's standing legs: the hip joints and feet out so the thigh's outer edge sits under the hem as the house
    man's does (never in)."""
    if sp.get('figure') in V.WOMAN_LEGS or j.get('lap'):
        return j
    sw, bottom = sp.get('shoulders', 150), sp.get('bottom', V.JACKET)
    hem = B.fig_half(sp.get('figure'), bottom, sw, bottom)
    k = float(sp.get('leg_k', 1.0))
    dx = max(0.0, LEG_OUT * hem - (55.0 + 48.0 * k))
    if dx < 1:
        return j
    for sd, sg in (('L', -1), ('R', 1)):
        for part in ('hip', 'foot'):
            p = j[part + sd]
            j[part + sd] = (p[0] + sg * dx, p[1], p[2])
    j['_legs_out'] = dx
    return j


def turned_outline(V, B, ALL):
    """Turned (three, three_back): each edge of the house turned body scaled by the description's oval reach at
    that edge over the house body's (front edge: half width and front depth; back edge: half width and back depth)."""
    real = V._built_outline

    def built(sp, view, bottom, o, fig):
        if view not in ('three', 'three_back') or fig not in ALL or 'front' not in ALL[fig]:
            return real(sp, view, bottom, o, fig)
        sw = sp.get('shoulders', 150)
        base = V.torso_outline(dict(sp, figure=None), view, bottom, o)
        dense = []
        for (x0, y0), (x1, y1) in zip(base, base[1:] + base[:1]):
            n = max(1, int(math.hypot(x1 - x0, y1 - y0) / 18))
            dense += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n) for k in range(n)]
        hem = B.seat_hem(sp)
        sd, hs = V._side_depths(sp, fig, bottom), V._side_depths(sp, None, bottom)
        lead = 1 if view == 'three' else -1
        c2 = s2 = 0.5                                      # 45 degrees
        tb = float(sp.get('turned_bust', 1.0))
        out = []
        for x, y in dense:
            i = 0 if x * lead > 0 else 1
            a_s, a_h = B.fig_half(fig, y, sw, bottom, hem), B.fig_half(None, y, sw, bottom)
            d_s, d_h = float(np.interp(y, sd[2], sd[i])), float(np.interp(y, hs[2], hs[i]))
            r = math.sqrt(a_s * a_s * c2 + d_s * d_s * s2) / max(1.0, math.sqrt(a_h * a_h * c2 + d_h * d_h * s2))
            u = min(1.0, max(0.0, (y - 70.0) / 50.0))      # over the shoulders: the house's (the arms hang there)
            x = x * (1.0 + (r - 1.0) * u)
            if i == 0 and fig in V.TURNED_BUST:
                x += tb * lead * V.TURNED_BUST[fig] * math.exp(-((y - V.TURNED_BUST_Y[fig]) / V.TURNED_BUST_SD[fig]) ** 2)
            out.append((x, y))
        V.LAST_TURNED[:] = [(view, out, sp)]
        if hem:
            out = V._seat_into_thighs(sp, out, view, bottom)
        return out
    V._built_outline = built


def seat_from_table(SS, ALL):
    """Route T: the solid seated body's legs thickened about their own bones by 'legs', its hips and seat widened by
    the description's hem width and seat depth over the average man's or woman's (the 3D body's weight left at its
    house value). Route M: the 3D body's own weight and muscle (the description's 'mh'), nothing scaled."""
    real_rest, real_build = SS.rest, SS.build
    cache = {}

    def build(sp):
        b = real_build(sp)                                 # (the trial's own build already sets 'mh')
        if LEARN_SEAT[0] != 'M':                           # route T: the 3D body at the kit's own weight
            b['weight'], b['muscle'] = (0.5 if b['gender'] > 0.5 else 0.55), 0.5
        return b

    def rest(sp):
        R = real_rest(sp)
        d = ALL.get(sp.get('figure')) or ALL.get(sp.get('who'))
        if LEARN_SEAT[0] != 'T' or not d:
            return R
        ref = ALL['m_average'] if d['sex'] == 'man' else ALL['w_slim']
        lk = float(sp.get('leg_k', 1.0)) / (1.0 if d['sex'] == 'man' else 0.9)
        hk = (d.get('hem', 0.92) * d['sw']) / (ref.get('hem', 0.92) * ref['sw']) if 'hem' in d else 1.0
        sk = d.get('side', {}).get('seat', 0.94) / ref['side']['seat'] * (d['sw'] / ref['sw'])
        key = (id(R), round(lk, 3), round(hk, 3), round(sk, 3))
        if key in cache:
            return cache[key]
        v, G, J = R['v'].copy(), R['G'], R['J']
        for s, cols in (('R', (1, 2)), ('L', (4, 5))):
            for col, a, b in ((cols[0], J['hip' + s], J['knee' + s]), (cols[1], J['knee' + s], J['ankle' + s])):
                w = G[:, col]
                m = w > 0.02
                ab = b - a
                t = np.clip(((v[m] - a) @ ab) / (ab @ ab), 0, 1)
                on = a + t[:, None] * ab
                f = 1.0 + (lk - 1.0) * w[m]
                v[m] = on + (v[m] - on) * f[:, None]
        hip_y = 0.5 * (J['hipL'][1] + J['hipR'][1])
        tr = G[:, 0] > 0.5
        y = v[:, 1]
        u = np.clip((hip_y + 2.0 - y) / 2.0, 0, 1) * tr     # the trunk from the waist down: full at the hips
        v[:, 0] = v[:, 0] * (1.0 + (min(hk, 1.6) - 1.0) * u)
        back = v[:, 2] < 0
        v[back, 2] = v[back, 2] * (1.0 + (min(sk, 1.6) - 1.0) * u[back])
        R2 = dict(R, v=v)
        R2['vc'] = SS._cloth(R2)
        cache[key] = R2
        return R2
    SS.rest, SS.build = rest, build


def install(ALL):
    import views as V, body as B, solid_seat as SS
    turned_outline(V, B, ALL)
    seat_from_table(SS, ALL)
    real = V.person

    def person(img, cam, x, y, s, sp, t, yaw, joints=None, *a, **k):
        if sp.get('figure') in ALL or sp.get('who') in ALL:
            j = dict(joints) if joints is not None else dict(V.standing(sp), _hang=True)
            j = legs_out(j, sp, V, B)
            j = clear_arms(j, sp, V, B)
            joints = j
        return real(img, cam, x, y, s, sp, t, yaw, joints, *a, **k)
    V.person = person
