#!/usr/bin/env python3
"""MAP  cloth: capes, cloaks, hoods and wind-blown hair that hang and swing with weight, for ANY kit person (Dumbsday
practice chat, 18 Dec; Sam's Y to Q7 option 1: "capes and a cloak that hang and swing with weight"; rule 86 learn
first, rule 102 moves by numbers, Right first time 5: physical things behave physically, built into the tool).

Before this, moveplan said plainly: "things that fall, pile up or bend (cloth, liquid) have no solids here". This is
that missing solid. The cloth is worked out in NUMBERS first and only then drawn:

  1 the cloth ...... a grid of weighted points (rows top to hem, columns across) joined by threads that keep their
                     length (Gauss-Seidel position solving, ITER rounds a step, numba): along, across, diagonals (shear)
                     and every second point (bending: a heavy cloth folds in wide soft folds, a light one crumples).
                     The top row is pinned to the body (the shoulders, the neck, the scalp); the hem is wider than the
                     top (FLARE), so the spare cloth falls in folds by itself, never drawn on.
  2 the forces ..... gravity; the air: each triangle pushed along its own normal by the wind it meets (relative to its
                     own speed: a running man makes his own wind, a coaster at 20 m/s makes a gale), plus a light drag;
                     a little turbulence so it flutters, never a held shape. Everything in the WORLD's frame, so a stop,
                     a turn, a bump or a drop (near weightless at the crest: the cape floats up) all come for free.
  3 the body ....... the person as solids in his own frame (head ball, neck, torso, arms, legs as rounded tubes;
                     body_solids(j)); a seat back or anything else as boxes (Frame.boxes). Every point pushed out of
                     every solid each step, so cloth never passes through the person or the seat.
  4 the picture .... each point seen through the kit's own view (views.project at the drawn view, the same as the
                     joints), filled with the outer colour or the lining's (by which side faces us), inked where the
                     cloth meets the background, where the side flips (a fold's edge) and where one layer passes over
                     another (depth jumps). The part behind the body is drawn BEFORE the person (j['pre']), the part in
                     front AFTER, so the flat body hides exactly what it should.
  5 the checks ..... faults(): a thread stretched over STRETCH_MAX (the cloth tearing or rubber), a point left inside
                     the body or seat, a point that jumped further in one drawing than the motion allows (an explosion)

  Frame(pos, R) ............ the person's (or car's) frame in the world: neck base in metres, axes as columns
  Frame.facing(x, y, z, yaw) a person standing at world (x, y, z), facing yaw degrees (the kit's yaw: 0 = at us)
  body_solids(j) ........... the person as rounded tubes and a ball, kit units, from the pose
  Cloth ..................... grid, threads, pins; step(dt, frame, j, wind, gravity); run(frame_fn, t0, t1)
  cape(j, ...) ............. a cape from the shoulders (clasps at the front of the shoulders, down the back)
  cloak(j, ...) ............ a cloak: wrapped round the shoulders and neck, open at the front, longer and heavier
  hood(j, ...) ............. a hood: a small cloth pinned round the face's edge and the back of the neck
  locks(j, sp, ...) ........ hair locks: short chains from the scalp (wind-blown hair), drawn in the hair's colour
  layer(cloths, frame, L, view_deg, part) . the picture: 'behind' (before the person) or 'front' (after)
  person(img, cam, x, y, s, sp, t, yaw, j, frame, cloths) . views.person with the cloth drawn in both layers
  faults(cloth, frame, j) ... the checks

What it cannot do yet (said plainly, Statement Two): the cloth does not collide with ITSELF (a cape wrapped tight
round a spinning body can pass through its own fold); a hand gripping the cloth (pulling a cape round him) is not
built; the flat kit draws only five views, so the cloth turns with the body in steps, as the body does.

    python3 source/cloth.py test            the stretch, inside and settle checks on a standing cape (no picture)
"""
import math
import os
import sys

import numpy as np
from numba import njit

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

K = 0.00152                 # metres per kit unit (views.M_PER_UNIT)
G = 9.81
RHO = 1.2                   # air, kg/m3
ITER = 24                   # thread solving rounds per step
SUB = 10                    # steps per drawing at 24 a second (1/240 s): stiff threads, no explosions
STRAIN_CAP = 0.035          # no thread solved past 3.5% over its length (_limit), under STRETCH_MAX's fault line
STRETCH_MAX = 0.06          # a thread drawn more than 6% over its length is a fault (rubber or tearing)
CONTACT_KEEP = 0.3          # the share of a body's push on the cloth kept as the cloth's own speed
SQUEEZE = 0.3               # a thread squeezed pushes back this share as hard as one stretched (cloth bunches)
JUMP_MAX = 0.6              # a point moving more than this (m) further in one drawing than its pin did: exploded
SKIN = 0.012                # cloth lies this far off the body's solids (m): its own thickness and a little air

# Weights and stiffness (kg per square metre; bending as a share of a full thread). From real cloth: a heavy wool
# cape about 0.45 kg/m2 (melton), a cloak's double wool about 0.7, a hood the same, hair as a light lock.
CLOTHS = {
    'cape': dict(density=0.45, bend=0.55, drag=0.9, damp=0.8),
    'cloak': dict(density=0.70, bend=0.65, drag=0.8, damp=0.9),
    'hood': dict(density=0.70, bend=0.9, drag=0.6, damp=0.8),
    'hair': dict(density=0.25, bend=0.35, drag=1.2, damp=0.6),
    'gown': dict(density=0.30, bend=0.45, drag=0.9, damp=0.85),   # a Speaker's or barrister's gown: light wool crepe
}


# ------------------------------------------------------------------------------------------------ the frame
class Frame:
    """A body's (or a car's) frame in the world: `pos` the neck base (metres, world y up), `R` columns = the world
    directions of the kit's x (across), y (DOWN) and z (forward). `boxes`: solids in kit units in this frame
    (centre, half sizes) the cloth must stay out of (a seat back)."""

    def __init__(self, pos, R, boxes=()):
        self.pos = np.asarray(pos, float)
        self.R = np.asarray(R, float)
        self.boxes = list(boxes)

    @staticmethod
    def facing(x, y, z, yaw, boxes=()):
        """A person whose neck base is at world (x, y, z) facing `yaw` degrees as the kit means it (0: at a camera
        looking north, 90: facing screen right). views.project: screen x = x cos a + z sin a, nearer = -x sin a +
        z cos a; the camera looks north, so world X = screen right, world Z = away from the lens."""
        a = math.radians(yaw)
        c, s = math.cos(a), math.sin(a)
        R = np.array([[c, 0.0, s], [0.0, -1.0, 0.0], [s, 0.0, -c]])
        return Frame((x, y, z), R, boxes)

    def to_world(self, u):
        return self.pos + (np.asarray(u, float) * K) @ self.R.T

    def to_body(self, w):
        return ((np.asarray(w, float) - self.pos) @ self.R) / K


# ------------------------------------------------------------------------------------------------ the body
def body_solids(j, head=(0.0, -165.0, 0.0), head_r=140.0, torso_r=82.0, arm_r=44.0, leg_r=62.0):
    """The person as rounded tubes (a, b, r) in kit units from the pose (leaned like the drawing). The house figure's
    torso is about 310 units across at the shoulders and 170 deep (two tubes side by side); the head a ball."""
    import views as V
    lean = j.get('lean', 0.0)

    def up(p):
        return np.array(V.leaned(tuple(p), lean), float)
    caps = []
    for sx in (-1, 1):
        caps.append((up((sx * 72, 95, -8)), np.array((sx * 60, 420, -6.0)), torso_r))      # torso halves (top at
        #                                                         the drawn shoulder line, 13 units under the neck base)
    caps.append((up((0, -20, -4)), up((0, 60, -4)), 70.0))                               # neck
    hc = up(head) if not j.get('head_off') else None
    if hc is not None:
        caps.append((hc, hc, head_r))
    for sd in 'LR':
        sh, el, wr = up(j['sh' + sd]), up(j['el' + sd]), up(j['wr' + sd])
        caps.append((sh, el, arm_r))
        caps.append((el, wr, arm_r * 0.9))
        hip, foot = np.array(j['hip' + sd], float), np.array(j['foot' + sd], float)
        knee = np.array(j.get('knee' + sd) or _knee(j, sd, V), float)
        caps.append((hip, knee, leg_r))
        caps.append((knee, foot, leg_r * 0.8))
    return caps


def _knee(j, sd, V):
    """The knee for the solids: always bent forward, moving smoothly (the kit's knee_of flips its bend mid-stride,
    jumping 14 cm in a 240th of a second: invisible front on, but the cloth felt a leg teleport through the cape)."""
    k, _ = V.ik3(j['hip' + sd], j['foot' + sd], V.THIGH, V.SHIN, (0.0, 0.0, 1.0))
    return k


@njit(cache=True)
def _push_caps(P, A, B, Rr, skin):
    """Every point (kit units, body frame) out of every rounded tube; returns how many were moved."""
    n = 0
    for i in range(P.shape[0]):
        for c in range(A.shape[0]):
            ax, ay, az = A[c, 0], A[c, 1], A[c, 2]
            dx, dy, dz = B[c, 0] - ax, B[c, 1] - ay, B[c, 2] - az
            px, py, pz = P[i, 0] - ax, P[i, 1] - ay, P[i, 2] - az
            ll = dx * dx + dy * dy + dz * dz
            u = 0.0
            if ll > 1e-9:
                u = (px * dx + py * dy + pz * dz) / ll
                u = min(1.0, max(0.0, u))
            qx, qy, qz = px - u * dx, py - u * dy, pz - u * dz
            d = math.sqrt(qx * qx + qy * qy + qz * qz)
            r = Rr[c] + skin
            if d < r:
                if d < 1e-6:
                    qx, qy, qz, d = 0.0, 0.0, -1.0, 1.0       # dead centre: out the back
                k = r / d
                P[i, 0] = ax + u * dx + qx * k
                P[i, 1] = ay + u * dy + qy * k
                P[i, 2] = az + u * dz + qz * k
                n += 1
    return n


@njit(cache=True)
def _push_threads(P, I, J, A, B, Rr, skin):
    """Threads kept out of the body too: a thread whose middle lies inside a solid moves both its ends out by
    that much (two hem points slipping either side of a lifted heel stretched the thread between them 37%)."""
    for k in range(I.shape[0]):
        a, b = I[k], J[k]
        mx, my, mz = (P[a, 0] + P[b, 0]) * 0.5, (P[a, 1] + P[b, 1]) * 0.5, (P[a, 2] + P[b, 2]) * 0.5
        for c in range(A.shape[0]):
            ax, ay, az = A[c, 0], A[c, 1], A[c, 2]
            dx, dy, dz = B[c, 0] - ax, B[c, 1] - ay, B[c, 2] - az
            px, py, pz = mx - ax, my - ay, mz - az
            ll = dx * dx + dy * dy + dz * dz
            u = 0.0
            if ll > 1e-9:
                u = min(1.0, max(0.0, (px * dx + py * dy + pz * dz) / ll))
            qx, qy, qz = px - u * dx, py - u * dy, pz - u * dz
            d = math.sqrt(qx * qx + qy * qy + qz * qz)
            r = Rr[c] + skin
            if 1e-6 < d < r:
                k2 = (r - d) / d
                for e in (a, b):
                    P[e, 0] += qx * k2
                    P[e, 1] += qy * k2
                    P[e, 2] += qz * k2
                mx, my, mz = mx + qx * k2, my + qy * k2, mz + qz * k2


@njit(cache=True)
def _push_boxes_mem(P, C, H, skin, M):
    """As _push_boxes, but a point that got inside goes back out through the face it came in by (M: per point and
    box, bit k set for each face it was outside of last step, k = axis*2 + (0 on the + side, 1 on the - side); -1 not
    yet seen). Pushed out by
    the NEAREST face, a sleeve coming down onto a chair's arm was split round both sides of it and stretched 160%
    (Commons chair test, 20 Dec)."""
    n = 0
    for i in range(P.shape[0]):
        for b in range(C.shape[0]):
            ox, oy, oz = P[i, 0] - C[b, 0], P[i, 1] - C[b, 1], P[i, 2] - C[b, 2]
            hx, hy, hz = H[b, 0] + skin, H[b, 1] + skin, H[b, 2] + skin
            dx, dy, dz = abs(ox) - hx, abs(oy) - hy, abs(oz) - hz
            if dx < 0 and dy < 0 and dz < 0:
                m = M[i, b]
                # the faces it was outside of last step; of those, out through the one it is least deep behind
                best, f = 1e18, -1
                for k in range(6):
                    if m >= 0 and not (m >> k) & 1:
                        continue
                    ax = k // 2
                    o = ox if ax == 0 else (oy if ax == 1 else oz)
                    hh = hx if ax == 0 else (hy if ax == 1 else hz)
                    pen = hh - o if k % 2 == 0 else hh + o
                    if pen < best:
                        best, f = pen, k
                ax = f // 2
                sg = 1.0 if f % 2 == 0 else -1.0
                hh = hx if ax == 0 else (hy if ax == 1 else hz)
                P[i, ax] = C[b, ax] + sg * hh
                n += 1
            else:
                m = 0
                if dx >= 0:
                    m |= 1 if ox >= 0 else 2
                if dy >= 0:
                    m |= 4 if oy >= 0 else 8
                if dz >= 0:
                    m |= 16 if oz >= 0 else 32
                M[i, b] = m
    return n


@njit(cache=True)
def _push_boxes(P, C, H, skin):
    n = 0
    for i in range(P.shape[0]):
        for b in range(C.shape[0]):
            ox, oy, oz = P[i, 0] - C[b, 0], P[i, 1] - C[b, 1], P[i, 2] - C[b, 2]
            hx, hy, hz = H[b, 0] + skin, H[b, 1] + skin, H[b, 2] + skin
            if abs(ox) < hx and abs(oy) < hy and abs(oz) < hz:
                ex, ey, ez = hx - abs(ox), hy - abs(oy), hz - abs(oz)     # out by the nearest face
                if ex <= ey and ex <= ez:
                    P[i, 0] = C[b, 0] + (hx if ox >= 0 else -hx)
                elif ey <= ez:
                    P[i, 1] = C[b, 1] + (hy if oy >= 0 else -hy)
                else:
                    P[i, 2] = C[b, 2] + (hz if oz >= 0 else -hz)
                n += 1
    return n


@njit(cache=True)
def _solve(X, W, I, J, L, S, C, iters):
    """Gauss-Seidel thread solving: each thread pulls its two ends back to its length, by their inverse masses,
    with stiffness S when stretched and C when squeezed: cloth barely stretches but bunches and folds easily (the
    first gathered cape stretched 10% at the top: threads that pushed apart as hard as they pulled held it open)."""
    for _ in range(iters):
        for c in range(I.shape[0]):
            a, b = I[c], J[c]
            wa, wb = W[a], W[b]
            ws = wa + wb
            if ws <= 0.0:
                continue
            dx, dy, dz = X[b, 0] - X[a, 0], X[b, 1] - X[a, 1], X[b, 2] - X[a, 2]
            d = math.sqrt(dx * dx + dy * dy + dz * dz)
            if d < 1e-9:
                continue
            k = (S[c] if d > L[c] else C[c]) * (d - L[c]) / (d * ws)
            X[a, 0] += wa * k * dx
            X[a, 1] += wa * k * dy
            X[a, 2] += wa * k * dz
            X[b, 0] -= wb * k * dx
            X[b, 1] -= wb * k * dy
            X[b, 2] -= wb * k * dz


@njit(cache=True)
def _limit(X, W, I, J, L, cap, iters):
    """The strain limit (Dumbsday animatic chat 1: Doom's hood stretched 9-10% in the coaster's 18 m/s wind; the
    solving rounds share out a strong pull rather than refuse it): any thread still over `cap` of its length is put
    straight back to that length, by the two ends' inverse masses, so cloth never reads as rubber however hard the
    wind. Acts only on threads already over the cap: cloth that never stretched is untouched."""
    for _ in range(iters):
        for c in range(I.shape[0]):
            a, b = I[c], J[c]
            wa, wb = W[a], W[b]
            ws = wa + wb
            if ws <= 0.0:
                continue
            dx, dy, dz = X[b, 0] - X[a, 0], X[b, 1] - X[a, 1], X[b, 2] - X[a, 2]
            d = math.sqrt(dx * dx + dy * dy + dz * dz)
            lim = L[c] * (1.0 + cap)
            if d <= lim:
                continue
            k = (d - lim) / (d * ws)
            X[a, 0] += wa * k * dx
            X[a, 1] += wa * k * dy
            X[a, 2] += wa * k * dz
            X[b, 0] -= wb * k * dx
            X[b, 1] -= wb * k * dy
            X[b, 2] -= wb * k * dz


@njit(cache=True)
def _tether(X, TI, TP, TL):
    """Long-range tethers: no point further from its pin than the cloth between them allows (a heavy cape never
    stretches like rubber under its own weight, however few solving rounds)."""
    for k in range(TI.shape[0]):
        i, p = TI[k], TP[k]
        dx, dy, dz = X[i, 0] - X[p, 0], X[i, 1] - X[p, 1], X[i, 2] - X[p, 2]
        d = math.sqrt(dx * dx + dy * dy + dz * dz)
        if d > TL[k]:
            f = TL[k] / d
            X[i, 0] = X[p, 0] + dx * f
            X[i, 1] = X[p, 1] + dy * f
            X[i, 2] = X[p, 2] + dz * f


# ------------------------------------------------------------------------------------------------ the cloth
class Cloth:
    """A grid (rows top to hem, cols across) of points. `rest(r, c)` gives each point's place in kit units, body frame,
    as cut (before hanging); `pins` the (r, c) held to the body; `pin_at(j)` their kit-unit places on the pose now.
    `kind` picks the weight and stiffness (CLOTHS). `colour`, `lining`: outer and inner colours."""

    def __init__(self, rest_units, pins, pin_at, kind='cape', colour=(170, 40, 40), lining=None, name='cape',
                 area=None, front_ok=True, ink_w=4, cut=None, wrap=False):
        self.name, self.kind = name, kind
        self.wrap = wrap                                # True: the last column sewn to the first (a sleeve's tube)
        self.solids = None                              # j -> the solids this cloth feels (None: the whole body;
        #                                                 a sleeve feels only its own arm: the kit's arm lies half inside
        #                                                 the torso's solid, whose top pushed a sleeve up off the arm)
        self.colour = tuple(colour)
        self.lining = tuple(lining or tuple(int(v * 0.72) for v in colour))
        self.rows, self.cols = rest_units.shape[:2]
        self.rest_u = rest_units.reshape(-1, 3).copy()
        self.pins = [r * self.cols + c for r, c in pins]
        self.pin_at = pin_at
        self.front_ok = front_ok
        self.body_last = False                          # True: pushed out of its solids after the threads each step
        self.grip = 0.0                                 # friction where it rests on a solid, per step (0: none, as
        #                                                 every film before the Commons gown was made)
        self.ink_w = ink_w
        p = CLOTHS[kind]
        self.bend_k, self.drag, self.damp = p['bend'], p['drag'], p['damp']
        n = self.rows * self.cols
        I, J, S, Cq = [], [], [], []
        idx = lambda r, c: r * self.cols + c   # noqa: E731
        for r in range(self.rows):
            for c in range(self.cols):
                for dr, dc, k, kc in ((0, 1, 1.0, SQUEEZE), (1, 0, 1.0, SQUEEZE), (1, 1, 0.9, 0.08),
                                      (1, -1, 0.9, 0.08), (0, 2, self.bend_k, self.bend_k * 0.12),
                                      (2, 0, self.bend_k, self.bend_k * 0.12)):
                    r2, c2 = r + dr, c + dc
                    if wrap and dc:
                        c2 %= self.cols
                    if 0 <= r2 < self.rows and 0 <= c2 < self.cols:
                        I.append(idx(r, c))
                        J.append(idx(r2, c2))
                        S.append(k)
                        Cq.append(kc)
        self.I, self.J = np.array(I, np.int64), np.array(J, np.int64)
        self.S = np.array(S, float)
        self.C = np.array(Cq, float)
        if cut is None:                                 # metres, as cut: from the flat pattern when given (a cape
            self.L = np.linalg.norm(self.rest_u[self.J] - self.rest_u[self.I], axis=1) * K   # gathered at the top is
        else:                                           # longer across than its pins are apart: it falls in folds)
            cf = np.asarray(cut, float).reshape(-1, 2)
            self.L = np.linalg.norm(cf[self.J] - cf[self.I], axis=1)
        order = np.argsort(np.minimum(self.I, self.J) // self.cols, kind='stable')   # top rows first: the weight
        self.I, self.J, self.S, self.L = self.I[order], self.J[order], self.S[order], self.L[order]   # passes down
        self.C = self.C[order]
        self.main = self.S >= 0.9                       # threads (not bending) for the stretch check
        pinned = np.isin(self.I, self.pins) & np.isin(self.J, self.pins)   # pin to pin: the body's own shape (a
        self.main &= ~pinned                            # cloak's collar lifted by a raised arm), not the cloth stretching
        st = self.S >= 0.99                             # along and across: kept out of the body (_push_threads)
        self.TI2, self.TJ2 = self.I[st].copy(), self.J[st].copy()
        self.tether()
        tri = []
        for r in range(self.rows - 1):
            for c in range(self.cols if wrap else self.cols - 1):
                c1 = (c + 1) % self.cols
                a, b, d, e = idx(r, c), idx(r, c1), idx(r + 1, c), idx(r + 1, c1)
                tri += [(a, b, e), (a, e, d)]
        self.T = np.array(tri, np.int64)
        if area is None and cut is not None:
            q2 = np.asarray(cut, float)
            area = float(np.sum(np.abs(np.diff(q2[:, :, 0], axis=1)).sum(axis=1)[:-1] * np.diff(q2[:, 0, 1])))   # whole
            #   rows (was one strip's width: every cape weighed a fourteenth and blew about like tissue)
        if area is None:
            q = self.rest_u.reshape(self.rows, self.cols, 3)
            area = float(sum(np.linalg.norm(np.cross(q[r + 1, c] - q[r, c], q[r, c + 1] - q[r, c]))
                             for r in range(self.rows - 1) for c in range(self.cols - 1))) * K * K
        self.mass = CLOTHS[kind]['density'] * area / n          # kg per point
        self.W = np.full(n, 1.0 / self.mass)
        self.W[self.pins] = 0.0
        self.X = None
        self.V = None
        self.t = 0.0
        self.log = []                                           # per drawing: (t, worst stretch, inside, jump)
        self.still_log = []                                     # (t, pins' most movement, cloth's most), when grip

    def tether(self):
        """Each free point tied to the pin at the top of its own column: no further than the cloth's length down it."""
        pins = set(self.pins)
        TI, TP, TL = [], [], []
        for i in range(self.rows * self.cols):
            if i in pins:
                continue
            c = i % self.cols
            p = c                                       # the top of its column (pinned for capes, cloaks, hair)
            if p not in pins:
                continue
            down = [k for k in range(len(self.I)) if self.I[k] % self.cols == c and self.J[k] % self.cols == c
                    and abs(self.J[k] - self.I[k]) == self.cols and max(self.I[k], self.J[k]) <= i]
            TI.append(i)
            TP.append(p)
            TL.append(float(sum(self.L[k] for k in down)) * 1.01)
        self.TI, self.TP, self.TL = np.array(TI, np.int64), np.array(TP, np.int64), np.array(TL, float)

    # -- set up and step
    def start(self, frame, j):
        self.X = frame.to_world(self.rest_u)
        self.X[self.pins] = frame.to_world(self.pin_at(j))
        self.Xp = self.X.copy()

    def _forces(self, wind, gravity, dt):
        X, Xp = self.X, self.Xp
        V = (X - Xp) / dt
        a = np.zeros_like(X)
        a += gravity
        A, B, C = X[self.T[:, 0]], X[self.T[:, 1]], X[self.T[:, 2]]
        nrm = np.cross(B - A, C - A) * 0.5                     # area-weighted normal (m2)
        area = np.linalg.norm(nrm, axis=1) + 1e-12
        n = nrm / area[:, None]
        vt = (V[self.T[:, 0]] + V[self.T[:, 1]] + V[self.T[:, 2]]) / 3.0
        rel = wind - vt
        vn = np.einsum('ij,ij->i', rel, n)
        sp = np.linalg.norm(rel, axis=1)
        f = (0.5 * RHO * self.drag * area * vn * np.abs(vn))[:, None] * n      # pressure on the face
        f += (0.5 * RHO * 0.04 * area * sp)[:, None] * rel                      # light skin drag along it
        F = np.zeros_like(X)
        for k in range(3):
            np.add.at(F, self.T[:, k], f / 3.0)
        a += F / self.mass
        vb = getattr(self, '_vbody', np.zeros(3))               # the cloth's own give works against the BODY's
        a -= self.damp * (V - vb)                               # motion, not the ground's (damping against the
        return a                                                # ground dragged a walking man's cape 40 cm back)

    def step(self, dt, frame, j, wind, gravity):
        """One step: forces, move (Verlet), pins to the body, threads, out of the body and the seat."""
        X = self.X
        pins_now = frame.to_world(self.pin_at(j))
        if getattr(self, '_pins_prev', None) is not None and len(self.pins):
            self._vbody = (pins_now - self._pins_prev).mean(axis=0) / dt
        self._pins_prev = pins_now
        a = self._forces(np.asarray(wind, float), np.asarray(gravity, float), dt)
        Xn = X + (X - self.Xp) + a * dt * dt
        self.Xp = X
        Xn[self.pins] = frame.to_world(self.pin_at(j))
        self.Xp[self.pins] = Xn[self.pins]                      # pins carry no speed of their own into the cloth
        caps = (self.solids or body_solids)(j)
        A = np.array([c[0] for c in caps], float)
        B = np.array([c[1] for c in caps], float)
        Rr = np.array([c[2] for c in caps], float)
        Cb = np.array([b[0] for b in frame.boxes], float).reshape(-1, 3)
        Hb = np.array([b[1] for b in frame.boxes], float).reshape(-1, 3)
        free = self.W > 0
        for _ in range(2):
            _solve(Xn, self.W, self.I, self.J, self.L, self.S, self.C, ITER // 2)
            _limit(Xn, self.W, self.I, self.J, self.L, STRAIN_CAP, 6)
            if len(self.TI):
                _tether(Xn, self.TI, self.TP, self.TL)
            U = frame.to_body(Xn)
            Uf = np.ascontiguousarray(U[free])
            U0 = Uf.copy()
            U[free] = Uf
            _push_threads(U, self.TI2, self.TJ2, A, B, Rr, SKIN / K)
            U[~free] = frame.to_body(Xn[~free])
            Uf = np.ascontiguousarray(U[free])
            _push_caps(Uf, A, B, Rr, SKIN / K)
            Uc = Uf.copy() if self.grip else None
            if len(Cb):
                if self.grip:                           # (the Commons gown on: films before keep their push)
                    mem = getattr(self, '_boxmem', None)
                    if mem is None or mem.shape != (len(Uf), len(Cb)):
                        mem = self._boxmem = np.full((len(Uf), len(Cb)), -1, np.int64)
                    _push_boxes_mem(Uf, Cb, Hb, SKIN / K, mem)
                else:
                    _push_boxes(Uf, Cb, Hb, SKIN / K)
            U[free] = Uf
            X0 = Xn
            Xn = frame.to_world(U)
            moved = np.zeros(len(Xn), bool)
            moved[np.flatnonzero(free)[np.any(np.abs(Uf - U0) > 1e-6, axis=1)]] = True
            # contact soaks up most of a push (cloth is carried by a moving leg, never kicked off it: the first
            # walk flung the cape 75 cm back and stretched it 18%); CONTACT_KEEP of it stays as speed
            self.Xp[moved] += (1.0 - CONTACT_KEEP) * (Xn[moved] - X0[moved])
            if self.grip:                               # friction: cloth resting on something slides only when
                fi = np.flatnonzero(free)               # pulled (no grip: a gown on a seat crept and fanned out
                on_box = np.zeros(len(Xn), bool)        # sideways while he sat still: Commons chair test v1)
                on_box[fi[np.any(np.abs(Uf - Uc) > 1e-6, axis=1)]] = True
                self.Xp[on_box] = Xn[on_box] - (Xn[on_box] - self.Xp[on_box]) * (1.0 - self.grip)   # the chair
                #   stands still (on the body no grip: held to the pins' speed, a sleeve on a swinging forearm
                #   was dragged back and stretched 220%)
            Xn[self.pins] = frame.to_world(self.pin_at(j))
            _limit(Xn, self.W, self.I, self.J, self.L, STRAIN_CAP, 6)   # after the body's push too
        if self.body_last:                              # the body has the last word: a point the seam pulls into the
            U = frame.to_body(Xn)                       # arm and the arm pushes out, each winning in turn, flickered
            Uf = np.ascontiguousarray(U[free])          # 10 units a drawing while he sat still (chair test, 20 Dec)
            _push_caps(Uf, A, B, Rr, SKIN / K)
            U[free] = Uf
            Xn = frame.to_world(U)
            Xn[self.pins] = frame.to_world(self.pin_at(j))
        self.X = Xn

    def run(self, frame_at, t0, t1, wind=(0, 0, 0), gravity=(0, -G, 0), fps=24, sub=SUB, keep=True):
        """Step from t0 to t1. frame_at(t) -> (frame, j, wind, gravity) or (frame, j). Keeps the body-frame points
        of each drawing (self.frames[i]) when keep."""
        dt = 1.0 / (fps * sub)
        n = int(round((t1 - t0) * fps))
        out = []
        for i in range(n):
            for k in range(sub):
                t = t0 + (i + (k + 1) / sub) / fps
                got = frame_at(t)
                fr, j = got[0], got[1]
                w = got[2] if len(got) > 2 else wind
                g = got[3] if len(got) > 3 else gravity
                self.step(dt, fr, j, w, g)
            self.t = t0 + (i + 1) / fps
            if keep:
                out.append((self.t, fr.to_body(self.X), j))
            self.log.append(self._measure(fr, j))
        return out

    def body_points(self, frame):
        return frame.to_body(self.X)

    # -- the checks
    def _measure(self, frame, j):
        d = np.linalg.norm(self.X[self.J] - self.X[self.I], axis=1)
        st = float(np.max((d / self.L - 1.0)[self.main]))
        U = frame.to_body(self.X)
        caps = (self.solids or body_solids)(j)
        A = np.array([c[0] for c in caps], float)
        B = np.array([c[1] for c in caps], float)
        Rr = np.array([c[2] for c in caps], float)
        free = self.W > 0
        Uf = np.ascontiguousarray(U[free]).copy()
        inside = _push_caps(Uf, A, B, Rr - 6.0, 0.0)             # 9 mm deep or more: really inside
        prev = getattr(self, '_last', None)
        jump = 0.0
        if prev is not None and prev.shape == self.X.shape:
            mv = np.linalg.norm(self.X - prev, axis=1)
            pin_mv = float(np.max(mv[self.pins])) if self.pins else 0.0
            jump = float(np.max(mv)) - pin_mv
            if self.grip:                               # still body, moving cloth (Sam, 20 Dec, the Speaker sat
                vb = np.linalg.norm(self.X[self.pins].mean(axis=0) - prev[self.pins].mean(axis=0))   # still:
                ends = frame.to_world(np.concatenate([A, B]))                                     # "moving
                pc = getattr(self, '_last_caps', None)                                           # without
                body_mv = pin_mv if pc is None or pc.shape != ends.shape else max(               # reason"); the
                    pin_mv, float(np.max(np.linalg.norm(ends - pc, axis=1))))                    # body still: its
                self.still_log.append((self.t, body_mv, float(np.max(mv[self.W > 0])) - vb))     # pins and solids
        if self.grip:
            self._last_caps = frame.to_world(np.concatenate([A, B]))
        self._last = self.X.copy()
        return (self.t, st, int(inside), jump)


def faults(cloth, where=''):
    """Plain lines for every drawing whose cloth stretched, sank into the body or exploded."""
    out = []
    for t, st, inside, jump in cloth.log:
        bad = []
        if st > STRETCH_MAX:
            bad.append('stretched %d%%' % round(st * 100))
        if inside:
            bad.append('%d points inside the body' % inside)
        if jump > JUMP_MAX:
            bad.append('jumped %.2f m' % jump)
        if bad:
            out.append('%s%s %.2f s: %s' % (where, cloth.name, t, ', '.join(bad)))
    still_since = None
    for t, pin_mv, mv in getattr(cloth, 'still_log', ()):
        if pin_mv >= STILL_PIN:
            still_since = None
            continue
        still_since = t if still_since is None else still_since
        if mv > CREEP_MAX and t - still_since >= STILL_FOR:
            out.append('%s%s %.2f s: moved %.1f cm while the body held still' % (where, cloth.name, t, mv * 100))
    return out


STILL_PIN = 0.001           # m a pin moves in one drawing (1/24 s) for the body to count as still
STILL_FOR = 0.5             # s the body has held still before the cloth must have stopped (a swing settling after
#                             a move has a cause; still moving half a second later it has none)
CREEP_MAX = 0.006           # m any cloth point may then move in a drawing (15 cm a second): more is the cloth
#                             moving by itself (checked on cloths with grip: the Commons gown on, 20 Dec)


def on_body(U, j):
    """Pins put ON the body's surface (pushed out of its solids, plus the cloth's thickness): a pin inside the body
    makes the cloth fight the body every step (the first cape stretched 13% at the neck)."""
    caps = body_solids(j)
    A = np.array([c[0] for c in caps], float)
    B = np.array([c[1] for c in caps], float)
    Rr = np.array([c[2] for c in caps], float)
    U = np.ascontiguousarray(U, float).copy()
    for _ in range(3):
        _push_caps(U, A, B, Rr, SKIN / K * 1.5)
    return U


# ------------------------------------------------------------------------------------------------ the pieces
def _flare(top_w, hem_w, r, rows):
    u = r / max(1, rows - 1)
    return top_w + (hem_w - top_w) * u ** 0.8


def cape(j, length=1.04, top_w=0.62, hem_w=1.30, rows=16, cols=15, colour=(176, 46, 44), lining=None,
         name='cape', span=0.78, back=92.0, folds=4, rise=0.0):
    """A cape hanging from the shoulders: pinned along the shoulder tops (span: the share of the shoulder width the
    pins reach out to) and round behind the neck, down the back to the calves (length m). The cut (the flat pattern)
    is top_w across at the top and hem_w at the hem (m): wider than the pins are apart, so it is GATHERED at the
    shoulders and falls in folds by its own weight, as a real cape does (Lost: a cape that hung as a flat stiff cone,
    the first try). `folds` seeds how many folds the hang starts with; the cloth settles them itself."""
    def pin_at(jj):
        import views as V
        lean = jj.get('lean', 0.0)
        shL, shR = np.array(jj['shL'], float), np.array(jj['shR'], float)
        out = []
        for c in range(cols):
            u = c / (cols - 1)                                    # 0 = left end, 1 = right end
            x = (shL[0] + (shR[0] - shL[0]) * u) * span
            yb = (shL[1] + (shR[1] - shL[1]) * u) - 40.0 - rise   # the shoulder's top (rise: a collar standing above it)
            k = math.sin(math.pi * u) ** 0.5                      # round the back of the neck
            z = -55.0 - (back - 55.0) * k
            out.append(V.leaned((x, yb + 6.0 * k - rise * 0.6 * k, z), lean))
        return on_body(np.array(out, float), jj)

    top = pin_at(j)
    cut = np.zeros((rows, cols, 2))
    rest = np.zeros((rows, cols, 3))
    dy = length / (rows - 1)
    for r in range(rows):
        v = r / (rows - 1)
        w = top_w + (hem_w - top_w) * v ** 0.9
        hang_w = (abs(top[-1][0] - top[0][0]) * K) * (1 - v) + 0.62 * v      # how wide it hangs (a guess to start)
        for c in range(cols):
            u = c / (cols - 1)
            cut[r, c] = ((u - 0.5) * w, r * dy)
            x = (u - 0.5) * hang_w / K
            z = top[c][2] - (35.0 + 70.0 * math.sin(math.pi * u)) * v - 14.0 * v * math.cos(2 * math.pi * folds * u)
            rest[r, c] = (x, top[c][1] + r * dy / K, z)
    rest[0] = top
    return Cloth(rest, [(0, c) for c in range(cols)], pin_at, 'cape', colour, lining, name, cut=cut)


def cloak(j, length=1.36, rows=18, cols=19, colour=(54, 78, 58), lining=None, name='cloak', front_deg=52.0,
          flare=0.75, split=-70.0, kind='cloak', over_sh=66.0):
    """A cloak: pinned round the shoulders from the front of the left shoulder, round the back of the neck, to the
    front of the right one (front_deg past the side: the shoulder's front, never across the chest), so it hangs OVER
    the arms and is OPEN down the front, the chest showing between its edges. Longer and heavier than a cape (to the
    ankles). The cut flares out at the back and sides (flare: the hem this much wider than the shoulders' ring);
    the front edges fall straight."""
    def ring(jj):
        import views as V
        lean = jj.get('lean', 0.0)
        shx = abs(jj["shR"][0]) + over_sh       # round the outside of the shoulder and the top of the arm
        out = []
        top = math.radians(90.0 + front_deg)
        for c in range(cols):
            ang = -top + 2 * top * c / (cols - 1)               # 0 = straight behind the neck
            x = shx * math.sin(ang)
            z = -100.0 * math.cos(ang) if math.cos(ang) > 0 else -60.0 * math.cos(ang)
            y = 4.0 + 12.0 * abs(math.sin(ang))                 # over the top of the shoulder's slope
            out.append(V.leaned((x, y, z), lean))
        return on_body(np.array(out, float), jj)

    top = ring(j)
    rest = np.zeros((rows, cols, 3))
    dy = length / K / (rows - 1)
    for r in range(rows):
        f = 1.08 + flare * (r / (rows - 1)) ** 0.9     # a little ease even at the top (over the shoulders)
        for c in range(cols):
            x, y, z = top[c]
            rest[r, c] = (x * f, y + r * dy, z * f if z < 0 else z)
    cl = Cloth(rest, [(0, c) for c in range(cols)], ring, kind, colour, lining, name)
    cl.split = split            # over the shoulders it is in front of the drawn body: all but the back is drawn after
    return cl


def hood(j, rows=9, cols=17, colour=(54, 78, 58), lining=None, name='hood', head=(0.0, -165.0, 0.0), r=140.0,
         open_w=104.0, brow=-282.0, jaw=-66.0, split=-40.0):
    """A hood: its face edge pinned round the FACE (an oval open_w half-wide, from above the brow to the jaw: the
    hair and ears are under the hood), then the shell bulging out round the head and swept back to the nape, roomier
    at the back (a deep hood). From the front its front surface covers the hair (drawn after the person: split) and
    the rest frames the head. Heavy and stiff: it moves only a little."""
    top_y, cy = brow, (brow + jaw) / 2
    hy = (jaw - brow) / 2

    def rim(ang):                                           # ang 0 = top of the face, +-pi = the chin (open below)
        return (head[0] + open_w * math.sin(ang), cy - hy * math.cos(ang), head[2] + 104.0)

    def shell(k, ang):
        if k <= 0:
            return rim(ang)
        phi = math.radians(55.0 + 115.0 * k)                  # round the head, front to behind the nape
        R = r + 30.0 + 50.0 * k
        far = (head[0] + R * math.sin(ang) * math.sin(phi), head[1] - R * math.cos(ang) * math.sin(phi) + 40 * k,
               head[2] + R * math.cos(phi))
        w = min(1.0, k * 3.0)                                 # from the rim out to the shell over the first third
        rr = rim(ang)
        return tuple(rr[i] + (far[i] - rr[i]) * w for i in range(3))
    ends = math.radians(150.0)                                # the face edge reaches down to the jaw each side

    def angs():
        return [-ends + 2 * ends * c / (cols - 1) for c in range(cols)]

    def edge(jj):
        import views as V
        lean = jj.get('lean', 0.0)
        return np.array([V.leaned(rim(a), lean) for a in angs()], float)

    rest = np.zeros((rows, cols, 3))
    for rr in range(rows):
        for c, a in enumerate(angs()):
            rest[rr, c] = shell(rr / (rows - 1), a)
    cl = Cloth(rest, [(0, c) for c in range(cols)], edge, 'hood', colour, lining, name)
    cl.split = split
    return cl


def locks(j, colour, n=9, length=0.16, segs=5, name='hair', head=(0.0, -165.0, 0.0), r=138.0, spread=0.85, width=0.06):
    """Wind-blown hair: n short locks (two points wide, segs long) rooted round the top of the scalp from temple to
    temple, light and floppy. Seen from the front, blown back they stream behind the head and flick out past it."""
    def roots(jj):
        import views as V
        lean = jj.get('lean', 0.0)
        out = []
        for i in range(n):
            u = i / (n - 1)
            ang = -math.pi / 2 * spread + math.pi * spread * u
            for side in (-1, 1):
                a2 = ang + side * width                 # width: half a lock's angle (wider: a mass of hair)
                out.append(V.leaned((head[0] + r * math.sin(a2), head[1] - r * math.cos(a2) * 0.98, head[2] - 30.0),
                                    lean))
        return np.array(out, float)

    rt = roots(j)
    # a lock is a two-point-wide strip: the grid's columns are the lock's two edges, rows along the lock; n locks side
    # by side make one grid of 2n columns with every second gap cut (no threads across between locks)
    cols = 2 * n
    rest = np.zeros((segs, cols, 3))
    dy = length / K / (segs - 1)
    for s in range(segs):
        for c in range(cols):
            x, y, z = rt[c]
            rest[s, c] = (x * (1 + 0.1 * s / segs), y, z - s * dy)
    cl = Cloth(rest, [(0, c) for c in range(cols)], roots, 'hair', colour, tuple(int(v * 0.8) for v in colour), name,
               ink_w=3)
    keep = np.array([not (cl.I[k] % cols // 2 != cl.J[k] % cols // 2) for k in range(len(cl.I))])
    cl.I, cl.J, cl.S, cl.L, cl.main = cl.I[keep], cl.J[keep], cl.S[keep], cl.L[keep], cl.main[keep]
    cl.C = cl.C[keep]
    st = cl.S >= 0.99
    cl.TI2, cl.TJ2 = cl.I[st].copy(), cl.J[st].copy()
    tk = np.array([len({a % cols // 2 for a in t}) == 1 for t in cl.T])
    cl.T = cl.T[tk]
    cl.taper = True
    return cl


# ------------------------------------------------------------------------------------------------ the picture
INK = (24, 20, 22)


def _smooth_grid(U, rows, cols, k=3):
    """The grid made finer (k between each pair) by Catmull-Rom across and along: smooth curves, no polygon corners."""
    G0 = U.reshape(rows, cols, -1)

    def cr(a, axis):
        n = a.shape[axis]
        out = []
        for i in range(n - 1):
            p0 = np.take(a, max(0, i - 1), axis=axis)
            p1 = np.take(a, i, axis=axis)
            p2 = np.take(a, i + 1, axis=axis)
            p3 = np.take(a, min(n - 1, i + 2), axis=axis)
            for s in range(k):
                t = s / k
                t2, t3 = t * t, t * t * t
                out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 +
                                  (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
        out.append(np.take(a, n - 1, axis=axis))
        return np.stack(out, axis=axis)
    return cr(cr(G0, 0), 1)


def layer(cloths, L, view_deg, size, part='behind', ss=2, split=0.0, pw=None, hide=()):
    """The part of the cloths' picture behind the body's middle ('behind': drawn before the person) or in front of it
    ('front': after). The whole cloth is painted and inked ONCE (paint), then split by which faces each pixel came
    from, so the cut between the two layers carries no line of its own (the first cape: stair steps there)."""
    from PIL import Image
    key = (id(L), view_deg, size, split, pw, tuple(id(c) for c, _ in cloths),
           tuple(float(U.sum()) for _, U in cloths), repr(hide),
           tuple(getattr(c, 'lean', 0.0) for c, _ in cloths))
    if _PAINTED.get('key') != key:
        _PAINTED.clear()
        _PAINTED['key'] = key
        _PAINTED['pic'] = paint(cloths, L, view_deg, size, ss, split, pw, hide)
    rgba, lay = _PAINTED['pic']
    out = rgba.copy()
    out[lay != (1 if part == 'behind' else 2)] = 0
    return Image.fromarray(out)


_PAINTED = {}


def hidden_by(P, hide, view_deg):
    """Which body-frame points (kit units) are hidden from the camera behind one of the solid boxes `hide` ((centre,
    half sizes), body frame): the ray from the point towards the lens (views.project: screen x and y kept, depth
    rising) passes through a box. A chair's arm, seat or back drawn by the set: cloth behind it is not drawn over it."""
    if not len(hide):
        return np.zeros(len(np.asarray(P).reshape(-1, 3)), bool)
    return hidden_depth(P, hide, view_deg) > 0


def hidden_depth(P, hide, view_deg):
    """How far (kit units along the ray to the lens) each point's ray runs inside the nearest-hiding box: + hidden,
    - clear (so the hidden edge can be found BETWEEN points, not on whole faces: stair steps otherwise)."""
    import views as V
    P = np.asarray(P, float).reshape(-1, 3)
    best = np.full(len(P), -1e9)
    a = math.radians(view_deg)
    n = np.array([-math.sin(a), -V._E[0], math.cos(a)])
    for c, h in hide:
        c, h = np.asarray(c, float), np.asarray(h, float)
        t0 = np.full(len(P), 1e-6)
        t1 = np.full(len(P), 1e9)
        ok = np.ones(len(P), bool)
        for k in range(3):
            lo, hi = c[k] - h[k] - P[:, k], c[k] + h[k] - P[:, k]
            if abs(n[k]) < 1e-9:
                ok &= (lo <= 0) & (hi >= 0)
                continue
            ta, tb = lo / n[k], hi / n[k]
            t0 = np.maximum(t0, np.minimum(ta, tb))
            t1 = np.minimum(t1, np.maximum(ta, tb))
        best = np.maximum(best, np.where(ok, np.clip(t1, -1e6, 1e6) - t0, -1e9))
    return best


def _hull(pts):
    pts = sorted(set(pts))
    if len(pts) < 3:
        return pts
    def half(seq):
        h = []
        for q in seq:
            while len(h) >= 2 and ((h[-1][0] - h[-2][0]) * (q[1] - h[-2][1]) -
                                   (h[-1][1] - h[-2][1]) * (q[0] - h[-2][0])) <= 0:
                h.pop()
            h.append(q)
        return h
    lo, hi = half(pts), half(reversed(pts))
    return lo[:-1] + hi[:-1]


def paint(cloths, L, view_deg, size, ss=2, split=0.0, pw=None, hide=()):
    """The cloths as one RGBA picture and a layer map (1 behind the body's middle, 2 in front, 0 none): each point
    through views.project at the drawn view (with the kit's ELEV), then the person's own Local L (scale, place,
    mirror). Fills: outer colour where the face looks at us, lining where it looks away (each patch cut exactly along
    the turn-over line and along the layer split, never patch by patch); ink round the outline, along the cloth's
    own edges, its turn-over curves and its folds, where that part is the one seen."""
    from PIL import Image, ImageDraw
    import views as V
    W, H = size
    lab = Image.new('I', (W * ss, H * ss), 0)          # which cloth and side: 1 + 2*i (+1 for lining)
    dep = Image.new('I', (W * ss, H * ss), 0)          # depth (for which part is seen)
    lyr = Image.new('L', (W * ss, H * ss), 0)          # 1 behind, 2 in front
    dl, dd, dy_ = ImageDraw.Draw(lab), ImageDraw.Draw(dep), ImageDraw.Draw(lyr)
    faces, folds = [], []
    for ci, (cl, U) in enumerate(cloths):
        rows, cols = cl.rows, cl.cols
        taper = getattr(cl, 'taper', False)
        wrap = getattr(cl, 'wrap', False)
        if wrap:                                       # a tube: painted with its first column again at the end
            U = np.concatenate([U.reshape(rows, cols, 3), U.reshape(rows, cols, 3)[:, :1]], axis=1).reshape(-1, 3)
            cols += 1
        Gs = _smooth_grid(U, rows, cols, 4) if not taper else U.reshape(rows, cols, 3)
        R2, C2 = Gs.shape[:2]
        S = np.zeros((R2, C2, 2))
        D = np.zeros((R2, C2))
        for r in range(R2):
            for c in range(C2):
                (sx, sy), d = V.project(tuple(Gs[r, c]), view_deg)
                S[r, c] = L.P(sx, sy)
                D[r, c] = d
        Sh = _lean_shift(Gs, getattr(cl, 'lean', 0.0), view_deg)
        mir = L.P(1.0, 0.0)[0] < L.P(0.0, 0.0)[0]
        Hd = hidden_depth(Gs.reshape(-1, 3), hide, view_deg).reshape(R2, C2) if len(hide) else np.full((R2, C2), -1.0)
        if not taper:
            F = _facing(S, Gs, mir, L)
            for r in range(R2 - 1):
                for c in range(C2 - 1):
                    vs = [(r, c), (r, c + 1), (r + 1, c + 1), (r + 1, c)]
                    for outer in (True, False):
                        poly = _clip_sign([(S[v], F[v], D[v], Hd[v], D[v] - Sh[v]) for v in vs], outer, 1)
                        for front in (False, True):
                            q = _clip_sign(poly, front, 4, getattr(cl, 'split', split))
                            if len(q) >= 3:
                                dmean = sum(pt[2] for pt in q) / len(q)
                                hq = _clip_sign(q, True, 3) if len(hide) else []
                                hd = [tuple(pt[0] * ss) for pt in hq] if len(hq) >= 3 else None
                                faces.append((dmean, ci, outer, front, [tuple(pt[0] * ss) for pt in q], hd))
            folds.append((ci, _fold_lines(S, D, F) + _edge_lines(S, D, F, sides=not wrap), cl))
            continue
        for r in range(R2 - 1):
            for c in range(C2 - 1):
                if c % 2 == 1:
                    continue                                       # the cut between two locks
                tw = 1.0 - 0.85 * (r + 1) / (R2 - 1)
                tw0 = 1.0 - 0.85 * r / (R2 - 1)
                m0, m1 = (S[r, c] + S[r, c + 1]) / 2, (S[r + 1, c] + S[r + 1, c + 1]) / 2
                quad = [m0 + (S[r, c] - m0) * tw0, m0 + (S[r, c + 1] - m0) * tw0,
                        m1 + (S[r + 1, c + 1] - m1) * tw, m1 + (S[r + 1, c] - m1) * tw]
                dmean = (D[r, c] + D[r, c + 1] + D[r + 1, c] + D[r + 1, c + 1]) / 4
                faces.append((dmean, ci, True, dmean >= getattr(cl, 'split', split), [tuple(q * ss) for q in quad],
                              False))
    order = [getattr(cl, 'over', 0) for cl, _ in cloths]     # a cloth that passes through another (a sleeve through
    faces.sort(key=lambda f: (order[f[1]], f[0]))               # its gown: no cloth-on-cloth contact) drawn wholly over
    #                                                             (over 1) or under (-1) it; far first within each
    hid = Image.new('L', (W * ss, H * ss), 0) if len(hide) else None
    dh = ImageDraw.Draw(hid) if hid is not None else None
    for dmean, ci, outer, front, q, hd in faces:
        dl.polygon(q, fill=1 + 2 * ci + (0 if outer else 1))
        dd.polygon(q, fill=int(dmean + 10000))
        dy_.polygon(q, fill=2 if front else 1)
        if dh is not None:
            dh.polygon(q, fill=0)                    # a nearer face covers what was hidden under it
            if hd:
                dh.polygon(hd, fill=255)
    labs = np.array(lab)
    deps = np.array(dep)
    lays = np.array(lyr)
    img = np.zeros((H * ss, W * ss, 4), np.uint8)
    for ci, (cl, U) in enumerate(cloths):
        img[labs == 1 + 2 * ci] = cl.colour + (255,)
        img[labs == 2 + 2 * ci] = cl.lining + (255,)
    lw = max(1, int(round((pw or 3) * ss / 2)))
    apart = np.zeros(2 + 2 * len(cloths), bool)       # cloths inked where they meet another flagged cloth (ink_apart)
    for ci, (cl, U) in enumerate(cloths):
        apart[1 + 2 * ci] = apart[2 + 2 * ci] = bool(getattr(cl, 'ink_apart', False))
    if faces:
        from scipy.ndimage import binary_dilation, grey_dilation
        edge = np.zeros(labs.shape, bool)
        for dy, dx in ((0, 1), (1, 0)):
            a, b = labs[:labs.shape[0] - dy, :labs.shape[1] - dx], labs[dy:, dx:]
            da, db = deps[:deps.shape[0] - dy, :deps.shape[1] - dx], deps[dy:, dx:]
            e = (a != b) & ((a == 0) | (b == 0) | (np.abs(da - db) > 400) |   # the outline (and one cloth far
                             (apart[a] & apart[b] & ((a - 1) // 2 != (b - 1) // 2)))   # (a sleeve over its gown)
            edge[:edge.shape[0] - dy, :edge.shape[1] - dx] |= e              # over another); its own edges and
            edge[dy:, dx:] |= e                                              # turn lines are traced below
        if lw > 1:
            edge = binary_dilation(edge, iterations=lw - 1)
        edge &= binary_dilation(labs > 0, iterations=lw)
        img[edge] = INK + (255,)
        lays = np.where(lays > 0, lays, grey_dilation(lays, size=(2 * lw + 1, 2 * lw + 1)))
    out = Image.fromarray(img)
    g = ImageDraw.Draw(out)
    fw = max(1, int(round(lw * 1.2)))
    for ci, lines, cl in folds:                      # lines, only where that cloth is the one seen there
        for line in lines:
            keep = []
            for (x, y), d in line:
                xi, yi = int(x * ss), int(y * ss)
                y0, y1, x0, x1 = max(0, yi - 2), min(H * ss, yi + 3), max(0, xi - 2), min(W * ss, xi + 3)
                seen = y1 > y0 and x1 > x0 and bool(np.any(
                    np.isin(labs[y0:y1, x0:x1], (1 + 2 * ci, 2 + 2 * ci)) &
                    (np.abs(deps[y0:y1, x0:x1] - (d + 10000)) < 30)))
                if seen:
                    keep.append((x * ss, y * ss))
                elif len(keep) >= 2:
                    g.line(keep, fill=INK + (255,), width=fw, joint='curve')
                    keep = []
                else:
                    keep = []
            if len(keep) >= 2:
                g.line(keep, fill=INK + (255,), width=fw, joint='curve')
    if hid is not None:                              # cloth behind a solid the set draws (a chair's near arm):
        from scipy.ndimage import binary_dilation    # cut away inside that solid's outline (widened by half a pen,
        sil = Image.new('L', (W * ss, H * ss), 0)     # so the solid's own ink edge shows), where the cloth seen is
        ds = ImageDraw.Draw(sil)                      # behind it
        for c, h in hide:
            corners = [tuple(L.P(*V.project((c[0] + sx * h[0], c[1] + sy * h[1], c[2] + sz * h[2]), view_deg)[0]))
                       for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
            hl = _hull([(x * ss, y * ss) for x, y in corners])
            if len(hl) >= 3:
                ds.polygon(hl, fill=255)
        hm, sm = np.array(hid) > 0, binary_dilation(np.array(sil) > 0, iterations=max(1, lw))
        seen = (labs > 0) & ~hm                       # cloth in front of the solid: kept, with its ink
        cut = sm & binary_dilation(hm, iterations=lw + 1) & ~seen   # the hidden cloth's own outline ink too
        a = np.array(out)
        a[cut] = 0
        out = Image.fromarray(a)
    rgba = np.array(out.resize((W, H), Image.LANCZOS))
    lay_small = np.array(Image.fromarray(lays).resize((W, H), Image.NEAREST))
    return rgba, lay_small


def _facing(S, G, mir, L):
    """Per point of the fine grid: which way its surface faces us and how squarely (screen area of a small patch over
    its true area, both in kit units: +1 square on, 0 edge on, below 0 the other side)."""
    du = np.gradient(S, axis=1)
    dv = np.gradient(S, axis=0)
    cr = du[..., 0] * dv[..., 1] - du[..., 1] * dv[..., 0]
    if mir:
        cr = -cr
    k = abs(L.P(1.0, 0.0)[0] - L.P(0.0, 0.0)[0])            # pixels per kit unit
    n = np.linalg.norm(np.gradient(G, axis=1), axis=2) * np.linalg.norm(np.gradient(G, axis=0), axis=2) * k * k
    return -cr / (n + 1e-9)


def _lean_shift(Gs, lean, view_deg):
    """How much nearer the lens a leaning body's own middle is at each cloth point, against the body upright (kit
    units; 0 upright). What lies behind the body is judged from its leaning middle: judged from the upright one, the
    Speaker leaning forward to get up had the back of his gown drawn across his throat (Commons, 21 Dec; kittest
    leaning_gown_stays_behind)."""
    import views as V
    out = np.zeros(Gs.shape[:2])
    if abs(lean) < 0.05:
        return out
    for v in np.ndindex(out.shape):
        x, y0, _ = V.leaned(tuple(Gs[v]), -lean)
        mid = (x, y0, 0.0)
        out[v] = V.project(V.leaned(mid, lean), view_deg)[1] - V.project(mid, view_deg)[1]
    return out


def _clip_sign(pts, keep_pos, slot, at=0.0):
    """The part of a polygon of (screen point, facing, depth) where value[slot] - at >= 0 (keep_pos) or < 0."""
    out = []
    n = len(pts)
    sg = 1.0 if keep_pos else -1.0
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        fa, fb = a[slot] - at, b[slot] - at
        ia, ib = sg * fa >= 0, sg * fb >= 0
        if ia:
            out.append(a)
        if ia != ib:
            u = fa / (fa - fb)
            out.append(tuple(a[k] + (b[k] - a[k]) * u for k in range(len(a))))
    return out


def _edge_lines(S, D, F, sides=True):
    """The cloth's own edges (both sides and the hem; the top is on the body) and its turn-over curves (where it
    turns from facing us to facing away: facing = 0, found between grid points), as lines of (screen point, depth)."""
    R2, C2 = F.shape
    top = int(R2 * 0.04)
    lines = [[(tuple(S[R2 - 1, c]), D[R2 - 1, c]) for c in range(C2)]]
    if sides:                                        # a tube (sleeve) has no side edges: its seam is sewn
        lines += [[(tuple(S[r, 0]), D[r, 0]) for r in range(top, R2)],
                  [(tuple(S[r, C2 - 1]), D[r, C2 - 1]) for r in range(top, R2)]]
    for r in range(top, R2 - 1):                     # marching squares on the facing: short pieces of the turn line
        for c in range(C2 - 1):
            vs = [(r, c), (r, c + 1), (r + 1, c + 1), (r + 1, c)]
            cut = []
            for i in range(4):
                a, b = vs[i], vs[(i + 1) % 4]
                fa, fb = F[a], F[b]
                if (fa >= 0) != (fb >= 0):
                    u = fa / (fa - fb)
                    cut.append((tuple(S[a] + (S[b] - S[a]) * u), D[a] + (D[b] - D[a]) * u))
            if len(cut) == 2:
                (p0, d0), (p1, d1) = cut
                mid = (((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2), (d0 + d1) / 2)
                lines.append([cut[0], mid, cut[1]])
    return lines


FOLD_DEEP = 0.55        # a fold line where the cloth turns this far from square on (and less than its neighbours)
FOLD_FROM = 0.3         # fold lines only on the lower 70% (the gathered top is busy enough)


def _fold_lines(S, D, F):
    """Fold lines: along each row, where the cloth turns furthest from us (a valley or a ridge seen edge-on), joined
    row to row into lines running up from the hem, as a cartoonist draws drapery. Only the outer side's folds."""
    R2, C2 = F.shape
    lines, open_ = [], {}
    for r in range(int(R2 * FOLD_FROM), R2):
        mins = [c for c in range(1, C2 - 1) if 0.05 < F[r, c] < FOLD_DEEP and F[r, c] <= F[r, c - 1]
                and F[r, c] <= F[r, c + 1]]
        nxt = {}
        for c in mins:
            prev = next((c0 for c0 in open_ if abs(c0 - c) <= 2), None)
            ln = open_.pop(prev) if prev is not None else []
            ln.append((tuple(S[r, c]), D[r, c]))
            nxt[c] = ln
        lines += [ln for ln in open_.values() if len(ln) >= 4]
        open_ = nxt
    lines += [ln for ln in open_.values() if len(ln) >= 4]
    return lines


def binary_near(m, r):
    from scipy.ndimage import binary_dilation
    return binary_dilation(m, iterations=max(1, r))


def person(img, cam, x, y, s, sp, t, yaw, j, cloths, split=0.0, hide=(), **kw):
    """views.person with cloths (a list of (Cloth, kit-unit points in this body's frame)): the part behind the body's
    middle drawn first (j['pre']), the rest over the finished person. Returns what views.person returns."""
    import body as B
    import views as V
    from PIL import Image
    view_deg, mirror = V.drawn_snap(yaw)
    j = dict(j)
    box = {}

    def pre(p, j2, view):
        box['L'] = p.cam
        lw = p.w(4)
        lay = layer(cloths, p.cam, view_deg, img.size, 'behind', split=split, pw=lw, hide=hide)
        img.alpha_composite(lay)
    j['pre'] = list(j.get('pre', [])) + [pre]
    out = V.person(img, cam, x, y, s, sp, t, yaw, j, **kw)
    if 'L' in box and any(c.front_ok for c, _ in cloths):
        lay = layer([(c, U) for c, U in cloths if c.front_ok], box['L'], view_deg, img.size, 'front', split=split,
                    pw=B.Pen(img, box['L']).w(4), hide=hide)
        img.alpha_composite(lay)
    del Image
    return out


# ------------------------------------------------------------------------------------------------ test
def _test():
    import people_parts as PPt
    V = PPt.V
    sp = dict(name='grey')
    j = V.standing(sp) if False else {'shL': (-141, 60.0, 0.0), 'shR': (141, 60.0, 0.0),
                                      'elL': (-166, 264, -8), 'elR': (166, 264, -8), 'wrL': (-159, 429, 13),
                                      'wrR': (159, 429, 13), 'hipL': (-55, 450, 0), 'hipR': (55, 450, 0),
                                      'footL': (-60, 890, 6), 'footR': (60, 890, 6), 'lean': 0.0}
    fr = Frame.facing(0.0, 1.35, 0.0, 0.0)
    c = cape(j)
    c.start(fr, j)
    c.run(lambda t: (fr, j), 0.0, 3.0)
    print('\n'.join(faults(c)) or 'cape settles: no faults')
    U = c.body_points(fr)
    print('hem lowest %.2f m below the neck, deepest behind %.2f m' % (U[:, 1].max() * K, -U[:, 2].min() * K))


if __name__ == '__main__':
    if sys.argv[1:2] == ['test']:
        _test()
