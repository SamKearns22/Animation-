#!/usr/bin/env python3
"""MAP  Turned heads drawn FROM a person's own front face (Ad-Vanced Notice note 42e, 8 Nov: "neither the side nor the
three-quarter view looks like him: a different draw style, the eyes different in each pose").

Why the old turned heads failed: the front head is each person's measured face (patriots4 layout: u across, v down
from the top of the forehead, in face heights), but the side and three-quarter heads were one generic drawing
(views.head_view) that only borrowed the hair colour and beard kind. Turning him swapped in a different face.

The fix: TurnFace is the same frame as patriots4's Face (f(u, v) -> screen, f.pts), but on a 3D head. Each row v of
the head is a ring: its widest points are the front outline's edges (so at 0 degrees it IS the front head), a
flattish face in front (deeper at the muzzle), the skull behind. Turned by yaw (30 three-quarter, 90 side, 135 back
three-quarter, facing our right), every front-design point is carried round the head; a point past the head's edge
on the far side is held on that edge (never drawn through the head). So the person's own eyes, brows, beard, mouth
and hair shapes are drawn by their own code, moved and foreshortened round the head; only what has no front-view
drawing (the head's outline, the nose's bridge, the ear, the back of the hair) is drawn here, from the same rings.

    f = TurnFace(hx, hy, yaw, L, PROFILE)    f(u, v), f.pts(...), f.k(u, v) (how much a feature there narrows)
    outline(p, f, view, skin)                 the head's silhouette, inked except where it sits on the neck
    ear(p, f, skin)  nose(p, f, L, skin, prof)  hair(img, p, f, front_polys, colour, prof) -> mask, clipped(...)
    inside(img, p, head_poly, draw)           draw kept inside the head (a beard held round from behind)
    neck_over(p, f, view, skin)               from behind, the neck drawn again over the jaw (standing only)
    register(Person(...)); install(views)     any person with a front design turns (built when a shot needs it)
    squashed(p, cx, k)                        a pen that narrows a screen-drawn feature (an eye, a talking mouth)
    mouth_frame(f, L) / Arch                  a turned face's CLOSED lips on the teeth's arch, no wider than TURN_MW
    mouth_seen_faults(with, without)          a turned closed mouth seen too long or running to the far cheek (Sam 29 Nov)
    cheek_swell(img, p, f, amt, skin)         a far smirk's cheek swelling out at the face's edge (acting chat 9;
                                              a Person with .cheek, draw() calls it last; CHEEK_OUT, cheek_out)

Map: rings 38 | frame 54 | outline 206 | features 271 | hair 315 | people 420 (register, draw, install, fitted)
"""
import math
from contextlib import contextmanager

import numpy as np
import cv2

from ink import INK, curve, open_curve, oval

LAST_TIPPED = [None]                        # the last tipped head drawn (views hands it to the hats)
PRIOR = [None]                              # R6: this head's hair drawn so far (full-frame mask): hair meeting it is one mass
H = 172.0                                   # patriots4's face height in person units (top of forehead to chin)
NECK = {'three': (-60, 40), 'side': (-56, 40), 'three_back': (-32, 32), 'back': (-32, 32)}   # views.torso_view's neck at its top


# ------------------------------------------------------------------------------------------------ rings
def _interp(keys, v):
    ks = sorted(keys)
    vs = [k[0] for k in ks]
    return float(np.interp(v, vs, [k[1] for k in ks]))


def half_widths(outline_uv):
    """The front outline's half width at each height (its right half), from the person's own outline_uv."""
    pts = sorted({(round(v, 4), abs(u)) for u, v in outline_uv if u >= -1e-9}, key=lambda q: q[0])
    best = {}
    for v, u in pts:
        best[v] = max(best.get(v, 0.0), u)
    return sorted(best.items())


# ------------------------------------------------------------------------------------------------ frame
class TurnFace:
    """patriots4.Face on a 3D head. PROFILE (face heights, the ear's plane at z = 0, + = towards the face):
    'front' [(v, z)]: the face's centre line from the side (forehead, brow ridge, the dip at the eyes, lips, chin);
    'back' [(v, z)]: the back of the head (skull, the nape, the jaw's back under the ear);
    'point' [(v, p)]: how pointed the face is in plan at that height (1 = round, more = a muzzle);
    'sockets': how far the eyes sit back from the face's surface; 'bottom': the lowest row (the chin with its beard);
    'hair_top' (hair): no hair above this row (a bald pate), 'hair_front' the angle the hair starts round from the face."""

    def __init__(self, hx, hy, yaw, L, prof, widths, down=0.0, turn=0.0, pitch=None):
        self.cx, self.top = hx + turn * 12, hy - 72 + 10 * down
        self.hx, self.tq, self.L, self.prof = hx, 0.0, L, prof
        self.th = math.radians(yaw)
        self.tipped = pitch is not None            # the head drawn as a solid that tips (note 32), even at 0 (no pop)
        self.pt = math.radians(pitch or 0.0)       # the head tipped in 3D (chin down: +) about the top of the neck
        self.pc, self.ps = math.cos(self.pt), math.sin(self.pt)   # (TIP_PIVOT; 0: every old head exactly as before)
        self._most = None
        if self.tipped:
            LAST_TIPPED[0] = self                  # what is worn on the head (a hat) rides this frame
        self.three = abs(yaw) < 60                 # the three-quarter front: a flat face plan (PLAN3)
        self.c, self.s = math.cos(self.th), math.sin(self.th)
        self.widths = widths
        self._vis = {}
        self.v0, self.v1 = min(widths[0][0], prof.get('crown', [(9, 0)])[0][0]), prof.get('bottom', 1.06)

    # the ring at height v ------------------------------------------------------------------------------------
    def a(self, v):
        w = self.widths
        chin = self.prof.get('chin')                # the chin's own half widths from below (rounder than the outline's)
        if chin and v >= chin[0][0]:
            c = _interp(chin, v)
            if self.three:                          # three-quarter: the face's own width eased into the chin's (a
                v0 = chin[0][0]                     # traced face, Kemi's, was wider there: the jump showed as two
                w0 = float(np.interp(v0, [q[0] for q in w], [q[1] for q in w]))   # hooks; Sam, chat 12)
                c += (w0 - _interp(chin, v0)) * max(0.0, 1 - (v - v0) / max(chin[-1][0] - v0, 1e-6)) ** 2
            return c
        crown = self.prof.get('crown')              # the top of the skull: round from behind (the front outline's
        if crown and v <= crown[-1][0]:             # crown is hidden under the hair and comes to a point)
            return max(_interp(crown, v), float(np.interp(v, [q[0] for q in w], [q[1] for q in w]))) * self._dome(v)
        return float(np.interp(v, [q[0] for q in w], [q[1] for q in w])) * self._dome(v)

    def _dome(self, v):
        """From behind, the top of the head narrowed to the measured dome (DOME_K); 1 elsewhere."""
        k = abs((math.degrees(self.th) + 180) % 360 - 180)
        if not self.prof.get('dome') or k < 100:
            return 1.0
        d = float(np.interp((v + 0.42) / 0.685, DOME_F, DOME_K))
        return 1.0 + (d - 1.0) * min(1.0, (k - 100) / 35)

    def ring(self, psi, v):
        """(x, z) of the ring at height v, angle psi (degrees: 0 the face's centre, -90 our left edge, +-180 the back)."""
        psi = np.asarray(psi, float)
        r = np.radians(psi)
        a, zf, zb = self.a(v), _interp(self.prof['front'], v), _interp(self.prof['back'], v)
        pw = _interp(PLAN3, v) if self.three else _interp(self.prof['point'], v)
        cs = np.cos(r)
        x = a * np.sin(r)
        if 'back_w' in self.prof:                  # behind the ears at jaw height it is the neck, not the jaw's width
            ab = min(a, _interp(self.prof['back_w'], v))
            x = np.where(cs >= 0, x, np.sin(r) * (ab + (a - ab) * (1 - np.abs(cs)) ** 2))
        zm = max(0.0, zb)                          # the ring's widest line: the ear's plane, or (under the jaw, where
        z = np.where(cs >= 0, zm + (zf - zm) * np.abs(cs) ** pw,  # the head ends in front of it) its own back
                     zm + (zb - zm) * np.abs(cs) ** 0.9)
        return x, z

    def view(self, x, z):
        return x * self.c + z * self.s, -x * self.s + z * self.c

    # ---- the head tipped down and up in 3D (Huang-derful note 32, Sam's Y, 5 Dec: the kit learns a head that tips;
    # learnt from photos, notes/learn/head-tip). Untipped (pt 0) these give exactly view()'s numbers.
    def screen3(self, x, v, z):
        """Head point (x across, v down, z to the face; face heights) to (X across, Y down, Z toward us): tipped
        about TIP_PIVOT, then turned by the yaw. Untipped: view(x, z) with v as it is."""
        if not self.pt:
            X, Z = self.view(x, z)
            return X, v, Z
        dv, dz = v - TIP_PIVOT[0], z - TIP_PIVOT[1]
        v2 = TIP_PIVOT[0] + dv * self.pc + dz * self.ps
        z2 = TIP_PIVOT[1] + dz * self.pc - dv * self.ps
        X, Z = self.view(x, z2)
        return X, v2, Z

    def dir3(self, x, v, z):
        """A direction (no pivot) tipped and turned as screen3 turns points."""
        v2, z2 = v * self.pc + z * self.ps, z * self.pc - v * self.ps
        X, Z = self.view(x, z2)
        return X, v2, Z

    def to_head(self, X, Y, Z):
        """A screen-space direction back into the head's own frame (a light fixed in the world, seen by a tipped head)."""
        x, z2 = X * self.c - Z * self.s, X * self.s + Z * self.c
        return x, Y * self.pc - z2 * self.ps, z2 * self.pc + Y * self.ps

    def surf(self, psi, v):
        """The skull's point and outward normal at ring angle psi, row v (head frame)."""
        e, ev = 0.5, 0.004
        def S(p_, v_):
            x, z = self.ring(p_, v_)
            return np.array([float(x), v_, float(z)])
        P0 = S(psi, v)
        dp = S(psi + e, v) - S(psi - e, v)
        dv = S(psi, min(v + ev, self.v1)) - S(psi, max(v - ev, self.v0))
        n = np.cross(dv, dp)
        if n @ np.array([P0[0], 0.0, P0[2] - 0.1]) < 0:
            n = -n
        return P0, n / (np.linalg.norm(n) or 1.0)

    def facing(self, psi, v):
        """How square-on the skull is to us at (psi, v) once tipped and turned: 1 facing us, 0 edge on, < 0 away."""
        _, n = self.surf(psi, v)
        return float(self.dir3(n[0], n[1], n[2])[2])

    def hidden_by_tip(self, u, v, least):
        """True when tipping has turned (u, v) away from us: it faces us less than `least` AND less than it did
        untipped (side on, the face's middle line is edge on either way and stays drawn)."""
        p_, vv = self.psi(u, v), min(max(v, self.v0), self.v1)
        _, n = self.surf(p_, vv)
        now = float(self.dir3(n[0], n[1], n[2])[2])
        was = float(self.view(n[0], n[2])[1])
        return now < least and now < was - 0.1

    def most(self):
        """(psi, v) of the point facing us most (the tipped head's middle as we see it)."""
        if self._most is None:
            best = (-9.0, 0.0, 0.4)
            for v in np.linspace(self.v0 + 0.03, self.v1 - 0.03, 16):
                for p_ in range(-180, 180, 10):
                    q = self.facing(p_, v)
                    if q > best[0]:
                        best = (q, float(p_), float(v))
            self._most = best[1:]
        return self._most

    def hold3(self, psi, v):
        """A tipped head's point kept on the side we see: as it is if it faces us, else moved towards the middle
        as we see it until it stands on the edge (a chin tipped under the head sits on its outline, never drawn
        through the skull: the turned head's hold, in two directions)."""
        if self.facing(psi, v) >= 0.0:
            return psi, v
        mp, mv = self.most()
        d = (psi - mp + 180) % 360 - 180
        lo, hi = 0.0, 1.0                          # hi: the point itself (away); lo: the middle (facing)
        for _ in range(18):
            m = (lo + hi) / 2
            if self.facing(mp + d * m, mv + (v - mv) * m) >= 0.0:
                lo = m
            else:
                hi = m
        return mp + d * lo, mv + (v - mv) * lo

    def local(self, u, v):
        """How a small flat design drawn at (u, v) is carried on screen by the tipped head: the screen steps (2x2,
        columns: a step across, a step down; 1 = as drawn flat) and whether that point faces us (facing)."""
        # from the head's own turn and tip alone, never the skin's relief: the socket's hollow and the brow's slope leant
        # every eye over on an upright head (Santa's and The Patriot's slanted eyes; Sam, 23 Dec, "eye alignment")
        e = 0.01
        (x0, z0), (x1, z1) = self.ring(self.psi(u - e, v), v), self.ring(self.psi(u + e, v), v)
        bx = np.array(self.dir3(float(x1 - x0) / (2 * e), 0.0, float(z1 - z0) / (2 * e))[:2])
        by = np.array(self.dir3(0.0, 1.0, 0.0)[:2])
        return np.c_[bx, by], self.facing(self.psi(u, v), v)

    def visible(self, v):
        """The arc of the ring at v that faces the camera (psi from, to; it may run past +-180 round the back)."""
        key = round(v, 3)
        if key not in self._vis:
            ps = np.linspace(-180, 180, 721)
            x, z = self.ring(ps, v)
            _, Z = self.view(x, z)
            mid = ps[int(np.argmax(Z))]                  # the point facing us most; the arc is found round it
            ps = mid + np.linspace(-180, 180, 721)
            x, z = self.ring(ps, v)
            X, Z = self.view(x, z)
            dX = np.gradient(X)
            i = 360
            lo = i
            while lo > 0 and dX[lo - 1] > 0:
                lo -= 1
            hi = i
            while hi < len(ps) - 1 and dX[hi + 1] > 0:
                hi += 1
            self._vis[key] = (ps[lo], ps[hi])
        return self._vis[key]

    def hold(self, p, v):
        """A point's angle on the ring, kept on the visible arc: as it is if seen (the arc may run past +-180, so
        the same point a turn round counts); else held at the arc's end it would reach moving round towards the
        face's centre (a far cheek stays on the face's edge, never jumps to the back of the head)."""
        lo, hi = self.visible(v)
        for q in ((p, p - 360, p + 360) if abs(p) > 150 else (p,)):   # only the back of the head is seen "a turn
            if lo <= q <= hi:                                          # round"; a far cheek or jaw never is
                return q
        return hi if p > hi else lo

    def psi(self, u, v):
        a = max(self.a(v), 1e-6)
        if abs(u) <= a:
            return math.degrees(math.asin(u / a))
        return math.copysign(90 + (abs(u) - a) / a * 90, u)     # past the edge: on round the side of the head

    def wrap(self, v, deg):
        """The u that reaches angle `deg` at height v (beyond +-90: round the side of the head)."""
        a = self.a(v)
        if abs(deg) <= 90:
            return a * math.sin(math.radians(deg))
        return math.copysign(a + (abs(deg) - 90) / 90 * a, deg)

    def recess(self, u, v):
        """Eye sockets: the eyes sit back from the face's surface (so in profile the eye is behind the bridge)."""
        L, d = self.L, self.prof.get('sockets', 0.0)
        if not d or abs(u) > self.a(v):
            return 0.0
        du = (abs(u) - L['ecx']) / 0.09
        dv = (v - L['eye_y'] - 0.01) / 0.04
        return -d * math.exp(-(du * du + dv * dv) / 2)

    def at(self, u, v, dz=0.0, clamp=True):
        """Screen point of front-design (u, v), lifted dz off the surface (a nose, a wing of the nostril)."""
        if self.tipped:
            return self._at3(u, v, dz, clamp)
        p0 = p = self.psi(u, v)
        if clamp:
            p0 = p = self.hold(p, v)
        x, z = self.ring(p, v)
        z = float(z) + (self.recess(u, v) + dz if abs(p - p0) < 3.0 else 0.0)   # held on the edge: no lift
        X, _ = self.view(float(x), z)
        return (self.cx + X * H, self.top + (v + self.jaw_dy(u, v)) * H)

    def _at3(self, u, v, dz, clamp):
        """at() on a tipped head."""
        p = self.psi(u, v)
        vv = min(max(v, self.v0), self.v1)
        if clamp and (vv != v or self.facing(p, vv) < 0.0):
            _, n = self.surf(p, vv)
            if vv != v or float(self.view(n[0], n[2])[1]) < 0.0:
                # Already away from us UPRIGHT (hair above the skull's top, a quiff past the face's edge): held as the
                # upright head holds it (on the ring's seen edge at its own height), then tipped. hold3 moved such
                # points towards the face's middle, so a swept quiff's outline folded down over the brow: Burnham's
                # hair broken in every view once every house head was drawn tipped (one kit route, 20 Dec; found
                # by Commons build chat 12). Points that tipping turned away still go to hold3 below.
                p0 = self.hold(p, v)
                x, z = self.ring(p0, v)
                z = float(z) + (self.recess(u, v) + dz if abs(p0 - p) < 3.0 else 0.0)
                X, Y, _ = self.screen3(float(x), v + self.jaw_dy(u, v), z)
                return (self.cx + X * H, self.top + Y * H)
        p2, v2 = self.hold3(p, vv) if clamp else (p, vv)
        held = abs(p2 - p) > 3.0 or abs(v2 - vv) > 0.01
        x, z = self.ring(p2, v2)
        z = float(z) + (0.0 if held else self.recess(u, v) + dz)
        X, Y, _ = self.screen3(float(x), v2 + (v - vv if not held else 0.0) + self.jaw_dy(u, v), z)
        return (self.cx + X * H, self.top + Y * H)

    def plane(self, u, v, z):
        """Screen point of a FLAT thing in front of the face (a pair of glasses' frame): across at front-design u
        (the ring's x there), down at v, at the depth z (head units) for every point, so it turns as a flat plane
        and foreshortens (Commons build chat 15, Sam's note 20: lenses laid on the skin wrapped round the cheek to the
        ear when turned: goggles)."""
        x, _ = self.ring(self.psi(max(-self.a(v), min(self.a(v), u)), v), v)
        X, Y, _ = self.screen3(float(x), v + self.jaw_dy(u, v), z)
        return (self.cx + X * H, self.top + Y * H)

    def front_z(self, u, v):
        """The face's surface depth at front-design (u, v) (head units, + towards the face)."""
        return float(self.ring(self.psi(u, v), v)[1])

    jaw = None          # acting chat 5: faces.Jaw, the dropped jaw (set by draw for a kit face that opens its mouth)

    def jaw_dy(self, u, v, psi=None):
        if not self.jaw:
            return 0.0
        if psi is not None:                          # a ring point: round the back it is the jaw's edge (the
            u = self.a(v) * (math.sin(math.radians(psi)) if abs(psi) <= 90 else math.copysign(1.0, psi))   # chin's
            #                                            underside moves with it; a notch when it did not, chat 5)
        return self.jaw.dy(u, v)

    def __call__(self, u, v):
        return self.at(u, v)

    def pts(self, uvs):
        return [self(u, v) for u, v in uvs]

    def k(self, u, v):
        """How square-on the face is to us at (u, v): 1 facing us, 0 edge on, < 0 turned away (the far side)."""
        if self.tipped:
            return self.facing(self.psi(u, v), min(max(v, self.v0), self.v1))
        p = self.psi(u, v)
        lo, hi = self.visible(v)
        p = next((q for q in (p, p - 360, p + 360) if lo - 1 <= q <= hi + 1), p)
        x0, z0 = self.ring(p - 1.0, v)
        x1, z1 = self.ring(p + 1.0, v)
        tx, tz = float(x1 - x0), float(z1 - z0)
        n = math.hypot(tx, tz) or 1.0
        return (tx * self.c + tz * self.s) / n


@contextmanager
def squashed(p, cx, k):
    """Draw a screen-space feature (an eye, a talking mouth) narrowed by k about x = cx: its pen's camera is swapped
    for the turn (the eye checker, views.Eyes, still notes it)."""
    base = p.pen if hasattr(p, 'pen') else p
    cam = base.cam

    class Sq:
        s, flip = cam.s, getattr(cam, 'flip', 1)

        def P(self, x, y):
            return cam.P(cx + (x - cx) * k, y)

        def S(self, v):
            return cam.S(v)

    base.cam = Sq()
    try:
        yield p
    finally:
        base.cam = cam


@contextmanager
def carried(p, c, J):
    """Draw a screen-space feature (an eye, an ear) at c carried by a tipped head: its pen's camera maps each
    point's offset from c through J (2x2, columns: a step across, a step down), so it foreshortens and turns with the
    head (squashed's two-way form)."""
    base = p.pen if hasattr(p, 'pen') else p
    cam = base.cam
    cx, cy = c

    class Cr:
        s, flip = cam.s, getattr(cam, 'flip', 1)

        def P(self, x, y):
            dx, dy = x - cx, y - cy
            return cam.P(cx + J[0, 0] * dx + J[0, 1] * dy, cy + J[1, 0] * dx + J[1, 1] * dy)

        def S(self, v):
            return cam.S(v)

    base.cam = Cr()
    try:
        yield p
    finally:
        base.cam = cam


# ------------------------------------------------------------------------------------------------ outline
def silhouette(f, step=0.01):
    """The head's outline from the rings: the far edge top to bottom, the bottom row, the near edge back up.
    Returns [(x, y, v, part)] in head units; part is 'far', 'bottom' or 'near'."""
    if f.tipped:
        return silhouette3(f)
    vs = np.arange(f.v0, f.v1 + 1e-9, step)
    ps = np.linspace(-180, 180, 361)
    far, near = [], []
    for v in vs:
        x, z = f.ring(ps, v)
        X, _ = f.view(x, z)
        y = f.top + v * H
        i, j = int(np.argmax(X)), int(np.argmin(X))
        far.append((f.cx + X[i] * H, y + f.jaw_dy(0, v, ps[i]) * H, v, 'far'))
        near.append((f.cx + X[j] * H, y + f.jaw_dy(0, v, ps[j]) * H, v, 'near'))
    bot = [(far[-1][0] + (near[-1][0] - far[-1][0]) * t, far[-1][1] + (near[-1][1] - far[-1][1]) * t, f.v1, 'bottom')
           for t in np.linspace(0, 1, 12)[1:-1]]
    sil = far + bot + near[::-1]
    if f.three:
        return _smoothed(sil, f)
    if 60 <= abs(math.degrees(f.th)) <= 120:          # R6 (fault 7): side on, the flat bottom row met the chin in
        return _smoothed(sil, f, CHIN_ROUND)              # a hard corner (a full beard ended in a point under the jaw)
    return sil


CHIN_ROUND = 0.03       # R6: the side-on outline smoothed this much (face heights): the chin's corner rounds


NAPE_V, JAW_ANGLE = 0.68, (0.84, 0.10)   # side on: no ink from the nape to the jaw's corner (v, z) over the neck
TIP_PIVOT = (0.85, -0.15)   # (v, z) the tipped head turns about: behind and below the ear, the top of the neck
#                             (photos, notes/learn/head-tip: tipped about 33 degrees down the ear rose about 0.2 face
#                             heights over the eyes; tipped well back, 40-50, it fell 0.3-0.45 under them; this pivot
#                             gives 0.20 at 33 down and 0.27 at 40 back)


TIP_HIDE = (0.12, 0.3)   # a tipped head's nose / mouth drawn while the face there faces us more than this


def tip_xy(yaw, pitch, x, v, z):
    """Where head point (x, v, z) lands (X, Y in face heights) on a head turned `yaw` and tipped `pitch` degrees."""
    pt, th = math.radians(pitch), math.radians(yaw)
    dv, dz = v - TIP_PIVOT[0], z - TIP_PIVOT[1]
    v2 = TIP_PIVOT[0] + dv * math.cos(pt) + dz * math.sin(pt)
    z2 = TIP_PIVOT[1] + dz * math.cos(pt) - dv * math.sin(pt)
    return x * math.cos(th) + z2 * math.sin(th), v2


def silhouette3(f, ppu=3.0):
    """A tipped head's outline: every patch of the skull (and the cap under the chin) laid on a grid, filled, and
    its outer edge traced (rows no longer run level across the picture, so the widest point row by row is not the
    outline). [(x, y, v, part)] as silhouette()."""
    ps = np.arange(-180, 181, 4.0)
    vs = np.arange(f.v0, f.v1 + 1e-9, 0.02)
    G = np.zeros((len(vs) + 1, len(ps), 3))
    for i, v in enumerate(vs):
        x, z = f.ring(ps, v)
        G[i] = np.c_[x, np.full(len(ps), v), z]
    c = G[len(vs) - 1].mean(0)                    # the cap under the chin, closed to its middle
    G[-1] = c + (G[len(vs) - 1] - c) * 0.01
    X, Y, _ = f.screen3(G[..., 0], G[..., 1], G[..., 2])
    jd = np.array([[f.jaw_dy(0, v, p_) for p_ in ps] for v in list(vs) + [vs[-1]]])
    sx, sy = f.cx + X * H, f.top + (Y + jd) * H
    x0, y0 = sx.min() - 4, sy.min() - 4
    w, h = int((sx.max() - x0 + 8) * ppu) + 1, int((sy.max() - y0 + 8) * ppu) + 1
    m = np.zeros((h, w), np.uint8)
    q = np.stack([(sx - x0) * ppu, (sy - y0) * ppu], -1)
    quads = [np.round(np.array([q[i, j], q[i, j + 1], q[i + 1, j + 1], q[i + 1, j]])).astype(np.int32)
             for i in range(q.shape[0] - 1) for j in range(q.shape[1] - 1)]
    cv2.fillPoly(m, quads, 255)
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cc = max(cs, key=cv2.contourArea)[:, 0, :].astype(float)
    xs, ys = cc[:, 0] / ppu + x0, cc[:, 1] / ppu + y0
    flat = np.c_[sx.ravel(), sy.ravel()]
    vv = np.repeat(list(vs) + [vs[-1]], len(ps))
    mid = sx.mean()
    out = []
    for x, y in zip(xs, ys):
        k = int(np.argmin((flat[:, 0] - x) ** 2 + (flat[:, 1] - y) ** 2))
        v = float(vv[k])
        out.append((float(x), float(y), v, 'bottom' if v > f.v1 - 0.03 else ('far' if x > mid else 'near')))
    return _smoothed(out, f, sigma=0.02)


CHEEK_ABOVE, CHEEK_BELOW = 0.12, 0.07   # the swell's reach above and below its peak (face heights)
CHEEK_PEAK = 0.07                         # its peak this far above the mouth's line: between the nose and the corner


def cheek_out(L, v, amt):
    """Acting learning chat 9: how far the far cheek's edge swells out at row v with a far smirk. Learnt from photos
    of turned smirks (study only): the far corner lifts and the cheek bunches up and out at the face's edge, the most
    between the nose's bottom and the corner, then the edge steps back in to the jaw just below the corner. A smooth
    hump (longer above the peak than below); amt its size at the peak."""
    vc = L['lip13'] - CHEEK_PEAK
    t = (vc - v) / CHEEK_ABOVE if v < vc else (v - vc) / CHEEK_BELOW
    return amt * (0.5 * (1 + math.cos(math.pi * t))) ** CHEEK_ROUND if t < 1 else 0.0


CHEEK_ROUND = 0.7                         # under 1: a fuller, rounder top to the swell (1 came to a point, a lump)


def cheek_swell(img, p, f, amt, skin, lw=2.6):
    """The far cheek's swell (cheek_out), drawn over the finished head: out to the swollen edge, covering the old
    edge's ink, each row in the colour already just inside the cheek there (skin, stubble, a beard's edge carry out
    with it), and the new edge inked. Drawn last so any hair behind the face's edge (a bob) stays behind it; skipped
    where hair hangs over the cheek's edge (the colour just inside the edge at the swell's peak is not skin: hair
    would hide the cheek in life too). The outline itself is unchanged, so hair shapes and masks built from it
    (bob3d, inside) see the head as before."""
    from PIL import Image, ImageDraw
    far = [(x, y) for x, y, _, part in silhouette(f, 0.005) if part == 'far']
    seg = [(x, y, cheek_out(f.L, (y - f.top) / H, amt) * H) for x, y in far]     # row from the point itself
    seg = [q for q in seg if q[2] > 0]
    if len(seg) < 3:
        return
    cam = (p.pen if hasattr(p, 'pen') else p).cam
    a = np.asarray(img.convert('RGBA')).copy()
    inset = lw * 1.2 + 4.0                                    # head units in from the edge: clear of its ink
    smp = np.array([cam.P(x - inset, y) for x, y, _ in seg])
    x, y, b = max(seg, key=lambda q: q[2])                    # the peak: is the cheek's edge seen there?
    ix, iy = (int(round(c)) for c in cam.P(x - inset, y))
    if not (0 <= iy < a.shape[0] and 0 <= ix < a.shape[1]) or np.abs(a[iy, ix, :3].astype(int) - np.array(skin[:3])).sum() > 40:
        return
    xy = np.array([(x, y) for x, y, _ in seg])               # out square to the edge, not sideways: on the jaw's
    t = np.gradient(xy, axis=0)                               # slope a sideways push left a sharp spur below it
    n = np.stack([t[:, 1], -t[:, 0]], 1) / np.maximum(np.hypot(t[:, 0], t[:, 1]), 1e-9)[:, None]
    n[n[:, 0] < 0] *= -1                                      # outwards (the far edge is the head's right)
    inner = [cam.P(x - min(b, lw * 1.2) * nx, y - min(b, lw * 1.2) * ny) for (x, y, b), (nx, ny) in zip(seg, n)]
    outer = [(x + b * nx, y + b * ny) for (x, y, b), (nx, ny) in zip(seg, n)]   # (none where the swell ends)
    m = Image.new('L', img.size, 0)
    ImageDraw.Draw(m).polygon([cam.P(*q) for q in outer] + inner[::-1], fill=255)
    mask = np.asarray(m) > 0
    rows = np.nonzero(mask.any(1))[0]
    order = np.argsort(smp[:, 1])
    sx = np.round(np.interp(rows, smp[order, 1], smp[order, 0])).astype(int)
    step = 1 if cam.P(x - inset, y)[0] > cam.P(x, y)[0] else -1      # inwards on the picture (a mirrored camera)
    reach = max(4, int(abs(cam.P(x - inset - 10.0, y)[0] - cam.P(x - inset, y)[0])))
    last = None
    for r, c in zip(rows, sx):                                # each row: the commonest colour on a short stretch
        xs = np.clip(c + step * np.arange(reach), 0, a.shape[1] - 1)   # inside, ink left out (a crease, the jaw's
        px = a[r, xs]                                         # edge or an age line made a stripe as one pixel)
        px = px[px[:, :3].astype(int).sum(1) > 150]
        if len(px):
            cols, k = np.unique(px, axis=0, return_counts=True)
            last = cols[int(np.argmax(k))]
        if last is not None:
            a[r, mask[r]] = last
    img.paste(Image.fromarray(a, 'RGBA').convert(img.mode), (0, 0))
    p.line(outer, INK, lw)


def _smoothed(sil, f, sigma=0.05):
    """Three-quarter only (face tool chat 12, Sam: "very strange bumps and shapes ... Kemi's chin"): the outline is
    the rings' widest points row by row, and the front outline's few straight pieces and the flat chin bottom show as
    corners and teeth. Smoothed along its own length (sigma in face heights), so the jaw and chin read as one curve."""
    xy = np.array([(q[0], q[1]) for q in sil], float)
    seg = np.hypot(*np.diff(np.vstack([xy, xy[:1]]), axis=0).T)
    t = np.concatenate([[0.0], np.cumsum(seg)])
    step = H * 0.004
    n = max(int(t[-1] / step), 16)
    tu = np.linspace(0, t[-1], n, endpoint=False)
    loop = np.vstack([xy, xy[:1]])
    rx, ry = np.interp(tu, t, loop[:, 0]), np.interp(tu, t, loop[:, 1])
    k = int(sigma * H / step * 3)
    g = np.exp(-0.5 * (np.arange(-k, k + 1) * step / (sigma * H)) ** 2)
    g /= g.sum()
    sm = lambda a: np.convolve(np.concatenate([a[-k:], a, a[:k]]), g, 'valid')   # noqa: E731  (a closed loop)
    sx, sy = sm(rx), sm(ry)
    idx = np.clip(np.searchsorted(t, tu, side='right') - 1, 0, len(sil) - 1)
    return [(float(sx[i]), float(sy[i]), sil[j][2], sil[j][3]) for i, j in enumerate(idx)]


def inside(img, p, poly, draw):
    """Draw `draw(pen)` kept inside the head's outline (a face seen from behind: the beard's far edge, held round
    the head, never spills over the neck)."""
    from PIL import Image, ImageDraw
    import body as B
    base = p.pen if hasattr(p, 'pen') else p
    layer = Image.new('RGBA', img.size, (0, 0, 0, 0))
    draw(B.Pen(layer, base.cam))
    m = Image.new('L', img.size, 0)
    ImageDraw.Draw(m).polygon([base.cam.P(*q) for q in poly], fill=255)
    a = np.asarray(layer)[:, :, 3].astype(np.uint16) * np.asarray(m) // 255
    layer.putalpha(Image.fromarray(a.astype(np.uint8)))
    img.alpha_composite(layer)


def outline(p, f, view, skin, lw=2.6, fill=True, ink=True):
    """Fill the head in skin and ink its edge, except where the edge only crosses the neck (from the side the neck
    carries on down from the nape and the throat; from behind it rises into the head)."""
    sil = silhouette(f)
    poly = [(x, y) for x, y, _, _ in sil]
    if f.tipped:
        f.drawn_outline = poly                     # the outline as drawn (views.tip_faults measures against it)
    if fill:
        p.poly(poly, skin, None)
    if not ink:
        return poly
    n0, n1 = NECK.get(view, (0, 0))
    hx, vj = f.hx, jaw_row(f)

    def inked(q):
        x, y, v, part = q
        if view == 'side' and NAPE_V < v < vj and hx + n0 + 2 <= x <= hx + JAW_ANGLE[1] * H:
            return False                           # side on, the skull's base flows into the neck's back with no
        #                                            line; the jaw's line starts at its corner below the ear (note 20)
        if view in ('three', 'side') or v < 0.8:      # side on, the jaw overhangs the neck and the nape meets it
            return True
        on_neck = hx + n0 + 2 <= x <= hx + n1 - 2
        if view == 'side':
            return not (on_neck and part in ('near', 'bottom'))
        return not on_neck                         # from behind: the nape runs into the neck
    run = []
    for q in sil + sil[:1]:
        if inked(q):
            run.append((q[0], q[1]))
        elif run:
            if len(run) > 1:
                p.line(run, INK, lw)
            run = []
    if len(run) > 1:
        p.line(run, INK, lw)
    if view == 'side':                             # the jaw's back edge, from under the lobe down to its corner
        p.line(open_curve(jaw_back(f), 4), INK, lw)
    return poly


JAW_BACK = ((0.66, -0.035), (0.72, -0.015), (0.78, 0.035))     # (v, z): the jaw's back edge under the ear; it joins the
#                                              outline at the corner (the template's back rows from there on)


def side_lips(p, f, L, sp, lip_c):
    """The closed lips side on: the two lips on the profile's own edge, tapering back to the corner, one soft line between
    (Patriot Christmas note 6: the front's lips squashed there came out as a torn wedge). False: not a plain closed mouth."""
    import faces as FA
    if sp.get('jaw', 0.0) > 0 or sp.get('smirk'):
        return False
    l0, l13, l17 = L['lip0'], L['lip13'], L['lip17']
    k = sp.get('lip_scale') or 1.0
    l0, l17 = l13 - (l13 - l0) * k, l13 + (l17 - l13) * k
    cn = max(-FA.CORNERS_TOP, min(FA.CORNERS_TOP, sp.get('corners', 0.0))) * FA.CORNERS_UP
    e = lambda v, dz=0.0: f.at(0.0, v, dz)                                              # noqa: E731
    X, Y, _ = f.screen3(0.0, l13, f.front_z(0.0, l13) - 0.105 - 0.02 * max(0.0, sp.get('corners', 0.0)))
    c = (f.cx + X * H, f.top + (Y - 0.004 * sp.get('smile', 0.0) - cn) * H)
    m = e(l13, -0.012)
    line = open_curve([c, ((c[0] + m[0]) / 2, (c[1] + m[1]) / 2 + (1.0 + cn * 30)), m], 5)
    up = open_curve([m, e(l13 - (l13 - l0) * 0.35, 0.004), e(l0 + 0.004, -0.006)], 4)
    lo = open_curve([m, e(l13 + (l17 - l13) * 0.45, 0.006), e(l17 - 0.008, -0.012)], 4)
    p.poly(line + up + [((c[0] + up[-1][0]) / 2, (c[1] + up[-1][1]) / 2 + 1.0)], FA.dk(lip_c, 0.86), INK, 1.3)
    p.poly(line + lo + [((c[0] + lo[-1][0]) / 2, (c[1] + lo[-1][1]) / 2 + 1.5)], lip_c, INK, 1.3)
    p.line(line, INK, 2.4)
    return True


def jaw_row(f):
    """The row of this face's jaw corner: where the back's line reaches JAW_ANGLE's depth."""
    return next((v for v, z in sorted(f.prof['back']) if v > NAPE_V - 0.1 and z >= JAW_ANGLE[1] - 0.005), JAW_ANGLE[0])


def jaw_back(f):
    """The near jaw's back edge on screen: from the ear's lobe down to its corner, on into the underside's first bit
    (Patriot Christmas notes 6 and 8: the jaw ran on into the neck with no corner under the ear)."""
    vj = jaw_row(f)                                # the corner's own row on this face (fitted moves the rows)
    rows = [(vj + v - JAW_ANGLE[0], z) for v, z in JAW_BACK] + [(v, max(0.0, _interp(f.prof['back'], v))) for v in (vj, vj + 0.05)]
    out = []
    for v, z in rows:
        X, Y, _ = f.screen3(-f.a(v), v + f.jaw_dy(0, v, -90.0), z)
        out.append((f.cx + X * H, f.top + Y * H))
    return out


# ------------------------------------------------------------------------------------------------ features
def ear(p, f, skin, v=0.42, deg=-91, point=0.0):
    """The near ear, on the side of the head (the far ear is hidden from 30 degrees round)."""
    x, z = f.ring(deg, v)
    if f.tipped:                                       # tipped: the ear rides the side of the head, turned with it
        X, Y, Z = f.screen3(float(x), v, float(z))
        if Z < -0.05:
            return
        ex, ey = f.cx + X * H, f.top + Y * H
        _, Y2, _ = f.screen3(float(x), v + 0.1, float(z))
        X2 = f.screen3(float(x), v + 0.1, float(z))[0]
        a = math.atan2(-(X2 - X), Y2 - Y)
        J = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
        with carried(p, (ex, ey), J):
            return _ear_at(p, f, skin, ex, ey, deg, point)
    X, Z = f.view(float(x), float(z))
    if Z < -0.05:
        return
    ex, ey = f.cx + X * H, f.top + v * H
    return _ear_at(p, f, skin, ex, ey, deg, point)


def _ear_at(p, f, skin, ex, ey, deg, point=0.0):
    face = max(0.45, abs(math.sin(math.radians(deg)) * f.s - math.cos(math.radians(deg)) * 0))   # side on: full
    rx, ry = 11 + 8 * face, 24
    if point:                                              # Dumbsday: the tip up and back, away from the face
        import facehouse as FHo
        p.poly(FHo.ear_shape(ex, ey, rx, ry, -1 if f.s > 0 else 1, float(point)), skin, INK, 2.4)
    else:
        p.poly(oval(ex, ey, rx, ry, 20), skin, INK, 2.4)
    __import__('fixtrace').part(p, 'ear', oval(ex, ey, rx * 1.15, ry * 1.1, 20))   # fixcheck: the ear is skin by rights
    p.line(open_curve([(ex + rx * 0.35, ey - ry * 0.6), (ex - rx * 0.35, ey - ry * 0.45), (ex - rx * 0.45, ey + ry * 0.1),
                  (ex - rx * 0.1, ey + ry * 0.55)], 3), INK, 1.4)
    p.line([(ex + rx * 0.05, ey - ry * 0.1), (ex + rx * 0.3, ey + ry * 0.12)], tuple(int(c * 0.7) for c in skin), 1.6)
    return ex, ey


def nose(p, f, L, skin, prof):
    """The nose from the side and three-quarter: the bridge from between the eyes out to the tip and back under to the
    nostril (its far edge is the bridge's silhouette), the near nostril's wing, a nostril."""
    ny, ey, nw = L['nose_y'], L['eye_y'], L['nw']
    tip, length = prof.get('nose_tip', 0.2), prof.get('nose_v', 0.03)
    sd = tuple(int(c * 0.72) for c in skin)
    ball = prof.get('nose_ball', 0.0)                      # a rounder nose: the bridge fuller, the tip a bigger
    nas = f.at(0.0, ey + 0.01, 0.0)                         # ball that turns back under more gently (the driver)
    mid = f.at(0.0, (ey + ny) / 2, tip * (0.55 + 0.17 * ball))
    top = f.at(0.0, ny - length - 0.06 - 0.02 * ball, tip * (0.9 - 0.04 * ball))   # the tip is a ball, not a point
    tp = f.at(0.0, ny - length - 0.015, tip)
    low = f.at(0.0, ny - length + 0.025 + 0.012 * ball, tip * (0.9 - 0.04 * ball))
    und = f.at(0.0, ny + 0.002, tip * (0.5 + 0.2 * ball))
    base = f.at(0.0, ny + 0.01, 0.02)
    back = [f.at(-0.06, ny + 0.01, 0.0), f.at(-0.06, ey + 0.04, 0.0)]
    bridge = open_curve([nas, mid, top, tp], 4)            # open: the closed one ran back up the nose (R17)
    under = open_curve([tp, low, und, base], 4)
    p.poly(bridge + under + back, skin, None)
    p.line(bridge + under[1:], INK, 2.0)
    wing = [f.at(-nw * 0.26, ny - 0.075, 0.05), f.at(-nw * 0.42, ny - 0.05, 0.05), f.at(-nw * 0.42, ny - 0.012, 0.04),
            f.at(-nw * 0.24, ny + 0.002, 0.04)]
    p.line(open_curve(wing, 3), INK, 1.8)
    if f.s < 0.95:                                 # three-quarter: the near nostril shows under the tip
        nx, nyy = f.at(-nw * 0.12, ny - 0.01, tip * 0.45)
        p.poly(oval(nx, nyy, 5 * max(0.5, f.c + 0.3), 3, 10), tuple(int(c * 0.5) for c in skin), None)
    p.line([f.at(-0.025, ey + 0.04, 0.0), f.at(-0.04, ny - 0.09, tip * 0.2)], sd, 1.6)


# ------------------------------------------------------------------------------------------------ hair
def hair_top(prof, ap, psi):
    """The highest row with hair at angle psi (ap: its distance from the face, degrees): none set, no limit. A bald
    pate's horseshoe: 'hair_top' at the temples falling to 'hair_top_back' behind, its edge uneven by 'hair_ragged'."""
    top = prof.get('hair_top')
    if top is None:
        return -9.0
    back = prof.get('hair_top_back', top)
    top = top + (back - top) * min(1.0, max(0.0, (ap - 90) / 90))
    rag = prof.get('hair_ragged', 0.0)
    return top + rag * (math.sin(math.radians(psi) * 11) + 0.5 * math.sin(math.radians(psi) * 23 + 1.0))


def hair_point(f, prof, psi, v):
    """Screen point of the hair's outer surface at angle psi, row v: the skull's ring puffed by 'volume'; with a
    'shell' (the front piece's half widths by row) the ring is scaled to the shell's width, above the skull a ring
    lower down shrunk to it (a dome as tall as the front's), easing back to the skull's own width 0.15 under vref."""
    shell = prof.get('shell')
    vref = prof.get('shell_ref', -0.25)
    vr = max(v, vref) if shell else v
    x, z = f.ring(psi, vr)
    puff = 1.0 + prof.get('volume', 0.03) * (1 - max(0.0, v) / 0.7)
    x, z = float(x) * puff, float(z) * puff
    if shell and v <= shell[-1][0]:
        sa = _interp(shell, v)
        a = f.a(vr) * puff
        if v < vref:
            k = sa / a
        else:
            k = 1.0 + (max(1.0, sa / a) - 1.0) * max(0.0, 1 - (v - vref) / 0.15)
        _, zf = f.ring(0.0, vr)
        _, zb = f.ring(180.0, vr)
        zc = (float(zf) + float(zb)) / 2 * puff
        kz = k
        if (z - zc) * (float(zf) - zc) > 0:          # the front half: 'shell_front' of the swell only (Open Wounds
            kz = 1.0 + (k - 1.0) * prof.get('shell_front', 1.0)   # chat 35: May's full width pushed forward of the
        x, z = x * k, zc + (z - zc) * kz             # brow read as a quiff, Sam's fault 1)
    vy = v - 0.012 * min(1.0, max(0.0, -v / 0.3))
    if f.tipped and f.pt:                            # a nodding head: the hair tips with it (Commons note 20, Sam's
        X, Y, _ = f.screen3(x, vy, z)                # "not correct hair" side on, 21 Dec: the face, ears and front
        return (f.cx + X * H, f.top + Y * H)         # hair tipped, this shell stayed upright: a strip of scalp)
    X, _ = f.view(x, z)
    return (f.cx + X * H, f.top + vy * H)


# The head's dome from behind, measured (references/huangderful/hair-back/01, a short-haired head, widths row by row
# from the crown to the top of the ears): at fraction F of that height the drawn width is K times what the front
# design's widths gave (photo width / drawn width, both as a share of the widest row). Used by TurnFace.a when the
# profile says 'dome' and the head is seen from behind (100 degrees or more): Huang-derful (5 Dec, cast critique
# hunt 1: every back view "a flat helmet block", the front's boxy hair cap carried round to the back).
DOME_F = (0.0, 0.064, 0.15, 0.23, 0.32, 0.40, 0.49, 0.57)
DOME_K = (0.55, 0.62, 0.71, 0.83, 0.89, 0.92, 0.96, 1.0)


# R6 (notes/learn/back-head: 12 photos, men and women, crop, balding, bob, long, from behind, three-quarter behind
# and side on). From behind the hair's foot is never a level cut with square corners: it is lowest at the middle of
# the nape and rises in a curve to behind the ears (by 0.06-0.10 of the head's height in the photos), so the hair
# tucks IN towards the neck (its foot 0.55-0.65 of the head's widest), the way the skull narrows into it. The
# sides over the ears keep 'hair_low'; the back's middle keeps 'nape'. NAPE_CURVE shapes the rise between.
NAPE_CURVE = 2.2
SAME_TOL = 3        # R6 (fault 6): ink is left off only where the hair meets this SAME colour (a fall drawn behind
#                     it, drawn exactly in it); the old 14 took pale paper or snow for white hair and left it unlined


def nape_row(prof, ap):
    """R6: the lowest row of hair at ap degrees from the face: 'hair_low' to 90, curving down to 'nape' at 180."""
    low, nape = prof.get('hair_low', 0.36), prof.get('nape', 0.64)
    if ap <= 90:
        return low
    t = (ap - 90) / 90.0
    return low + (nape - low) * (1 - (1 - t) ** NAPE_CURVE)


TEMPLE_EASE_YAW = 100


def temple_row(prof, ap, f):
    """R6 (fault 2): seen from behind, the hair over the temple reaches the far edge: the front skip (no hair below
    the forehead's line, -0.2, nearer the face than 'hair_front') eases down to 'hair_low' at the temple, so the far
    edge above the brow is hair, not a strip of skin up to the crown. Looking from the front it is as before."""
    yaw = abs((math.degrees(f.th) + 180) % 360 - 180)
    if yaw < TEMPLE_EASE_YAW:
        return -0.2
    hf = prof.get('hair_front', 84)
    k = min(1.0, max(0.0, (ap - 50) / max(hf - 50, 1)))
    return -0.2 + (min(prof.get('hair_low', 0.36), 0.1) + 0.2) * k


BAND = (0.3, 0.34, 0.46, 0.62, 0.01)  # R6: a bald band's top at the temples, top behind, foot over the ears, foot behind,
#   its top edge's wobble. Fix chat 3 (Sam's Y, 17 Dec: from behind the old (0.3, 0.24, 0.6, 0.72) "still reads as a
#   band or blindfold": too thick, too solid, darker than a fringe): over the ears it now ends where the front's own
#   side patch ends (people_parts._bare_side, 0.44), so the ring is as deep as the patches seen from the front.
CLOSE_CUT = 0.3     # R6 fix chat 3: close-cut hair is this share of the way from the hair's colour to the skin's (the
#                     skin shows through hair cut that short); the front's side patches take the same (close_cut)
CLOSE_LW = 1.6      # its outline: as thin as the front's side patches (2.4 drew a strap)
STUBBLE = 150       # short strokes over the band (the long strands made it a wrapped scarf or beard)


def close_cut(colour, skin):
    """R6 fix chat 3: a bald man's close-cut hair (the ring round the back, the side patches from the front)."""
    return tuple(int(round(c + (s - c) * CLOSE_CUT)) for c, s in zip(colour[:3], skin[:3]))


def stubble(pen, f, prof, colour, seed=7, lw=1.0):
    """R6 fix chat 3: close-cut hair's texture: many short strokes ON the hair's surface (hair_point), each a little
    way down the skull, so they turn with the head; the caller clips them to the band."""
    rng = np.random.default_rng(seed)
    col = strand_colour(colour)
    for _ in range(STUBBLE):
        psi = rng.uniform(0, 360)
        ap = abs((psi + 180) % 360 - 180)
        v_hi, v_lo = hair_top(prof, ap, psi), nape_row(prof, ap)
        if ap < prof.get('hair_front', 84) or v_lo - v_hi < 0.04:
            continue
        v = rng.uniform(v_hi + 0.01, v_lo - 0.03)
        lo, hi = f.visible(v)
        if not any(lo + 3 <= q <= hi - 3 for q in (psi, psi - 360, psi + 360)):
            continue
        pen.line([hair_point(f, prof, psi, v), hair_point(f, prof, psi + rng.uniform(-2, 2), v + 0.03)], col, lw)
STRANDS = 11        # R6 (fault 5): strand lines on the hair's own surface, from the crown down round the skull to the
#                     nape and back from the temples, so they turn with the head; a shade darker on fair hair, lighter
#                     on dark (dark strands on black hair did not show)


def strand_colour(colour):
    lum = 0.3 * colour[0] + 0.59 * colour[1] + 0.11 * colour[2]
    if lum < 80:
        return tuple(int(min(255, c + 40 + 0.25 * (255 - c) * 0.3)) for c in colour[:3])
    return tuple(int(c * 0.72) for c in colour[:3])


def strands_round(pen, f, prof, colour, seed=7, lw=1.4):
    """R6: the hair's strands as curves ON the hair (hair_point), so every view shows the same strands turned:
    from the crown's whorl fanning down to the nape (the back's middle), and from the temples back and down over the
    sides. Only the parts on the visible arc are drawn; the caller clips them to the hair's shape."""
    rng = np.random.default_rng(seed)
    col = strand_colour(colour)
    top = max(f.v0, prof.get('hair_top', -9.0)) + 0.04
    paths = []
    for k in range(STRANDS):                       # the crown's fan
        d = (k + 0.5) / STRANDS * 2 - 1
        end = 180 + d * 100 + rng.uniform(-6, 6)
        start = 180 + d * 18
        v0 = max(top, -0.36 + 0.06 * abs(d))
        ap_end = abs((end + 180) % 360 - 180)
        v1 = nape_row(prof, ap_end) - 0.04
        t0 = rng.uniform(0.08, 0.42)               # each a lock: part of the way down, never crown to nape (a
        t1 = min(1.0, t0 + rng.uniform(0.3, 0.55))  # full set of meridians read as a melon's stripes)
        paths.append([(start + (end - start) * math.sin(math.pi / 2 * t), v0 + (v1 - v0) * t)
                      for t in np.linspace(t0, t1, 10)])
    for sg in (-1, 1):                             # back from the temples over the sides
        for k in range(3):
            a0, a1 = sg * (62 + 10 * k), sg * (124 + 14 * k)
            v0 = max(top, -0.22 + 0.06 * k)
            v1 = min(prof.get('hair_low', 0.36), 0.3) + 0.05 * k
            t0 = rng.uniform(0.0, 0.25)
            t1 = min(1.0, t0 + rng.uniform(0.45, 0.7))
            paths.append([(a0 + (a1 - a0) * t, v0 + (v1 - v0) * t ** 1.3) for t in np.linspace(t0, t1, 10)])
    for path in paths:
        run = []
        for psi, v in path:
            lo, hi = f.visible(v)
            seen = any(lo + 4 <= q <= hi - 4 for q in (psi, psi - 360, psi + 360))
            if seen and v >= hair_top(prof, abs((psi + 180) % 360 - 180), psi):
                run.append(hair_point(f, prof, psi, v))
            elif run:
                if len(run) > 2:
                    pen.line(open_curve(run, 2), col, lw)
                run = []
        if len(run) > 2:
            pen.line(open_curve(run, 2), col, lw)


def hair(img, p, f, fronts, colour, prof, lw=2.4, skin=None):
    """The hair as one mass: the person's own front hair shapes (carried round by f) and the back of the head
    (sampled over the rings behind the front hair, down to the nape), filled and inked round as one shape (no line
    where they meet). fronts: polygons already in head units (f.pts of the front design)."""
    base = p.pen if hasattr(p, 'pen') else p
    cam = base.cam
    W, Hh = img.size
    pts = []
    close = prof.get('hair_top') is not None
    if close:                                      # R6 (fault 3): a bald man's band of hair, measured (05, 04 and
        prof = dict(prof, hair_top=BAND[0], hair_top_back=BAND[1],   # references/huangderful/hair-back/01): its top
                    hair_low=BAND[2], nape=BAND[3], hair_ragged=BAND[4])   # level with the ear's top; fix chat 3:
        if skin is not None:                       # thinner, a shade toward the skin, thin ink, short strokes
            colour = close_cut(colour, skin)
        lw = min(lw, CLOSE_LW) if lw else lw
        #   ear's top, rising a little behind, its foot at the nape: a low band (0.4 to 0.86) read as a blindfold
    shell = prof.get('shell')                      # the front's own hair outline [(v, half width)]: the turned mass
    vref = prof.get('shell_ref', -0.25)            # takes its height and width from it (Brexit chat 2, Sam's n2:
    v_start = min(f.v0, shell[0][0]) if shell else f.v0   # "not the same person and haircut" as the front)
    vs = np.arange(v_start, prof.get('nape', 0.64) + 1e-9, 0.008)
    for v in vs:
        vr = max(v, vref) if shell else v          # above the skull: the ring at vref scaled to the shell's width
        lo, hi = f.visible(vr)
        for psi in np.arange(lo, hi + 1e-9, 1.5):
            ap = abs((psi + 180) % 360 - 180)
            vb = nape_row(prof, ap)
            if v > vb or (ap < prof.get('hair_front', 84) and v > temple_row(prof, ap, f)):
                continue
            if v < hair_top(prof, ap, psi):        # a bald pate: hair only in a band round the sides and back
                continue
            pts.append(cam.P(*hair_point(f, prof, psi, v)))
    xs = [q[0] for q in pts] + [q[0] for poly in fronts for q in (cam.P(*r) for r in poly)]
    ys = [q[1] for q in pts] + [q[1] for poly in fronts for q in (cam.P(*r) for r in poly)]
    if not xs:
        return None
    pad = 12
    x0, y0 = int(max(0, min(xs) - pad)), int(max(0, min(ys) - pad))
    x1, y1 = int(min(W, max(xs) + pad)), int(min(Hh, max(ys) + pad))
    if x1 <= x0 or y1 <= y0:
        return None
    m = np.zeros((y1 - y0, x1 - x0), np.uint8)
    if pts:                                        # the back of the head: dense samples joined into one shape
        q = np.round(np.array(pts) - (x0, y0)).astype(int)
        ok = (q[:, 0] >= 0) & (q[:, 0] < m.shape[1]) & (q[:, 1] >= 0) & (q[:, 1] < m.shape[0])
        m[q[ok, 1], q[ok, 0]] = 255
        r = max(2, int(round(cam.S(2.6))))
        m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 3, 2 * r + 3)))
        m = cv2.erode(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r + 1, r + 1)))
    for poly in fronts:                            # the front design's own hair, exactly
        q = np.array([cam.P(*r) for r in poly], float) - (x0, y0)
        cv2.fillPoly(m, [np.round(q).astype(np.int32)], 255)
    o = max(2, int(round(cam.S(2.2))))             # no slivers: hair carried past the far edge piles up there as a
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * o + 1, 2 * o + 1)))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)   # thread along the profile: opened away
    from PIL import ImageDraw
    d = ImageDraw.Draw(img)
    big = max((cv2.contourArea(c) for c in cs), default=0)
    for c in cs:
        if cv2.contourArea(c) < max(30, 0.03 * big):     # a crumb left on the far edge: not hair
            continue
        c = c[:, 0, :].astype(float)
        k = max(3, len(c) // 60)
        c = np.array([c[np.arange(i - k, i + k + 1) % len(c)].mean(0) for i in range(len(c))])[::2]
        q = [(x + x0, y + y0) for x, y in c]
        on = _on_same_hair(img, m, x0, y0, q, colour, tol=SAME_TOL,   # sampled before the fill
                           prior=PRIOR[0])
        d.polygon(q, fill=colour)
        for run in _runs(q, [not k for k in on]):
            d.line(run, fill=INK, width=base.w(lw), joint='curve')
    if PRIOR[0] is None or PRIOR[0].shape != (Hh, W):
        PRIOR[0] = np.zeros((Hh, W), bool)
    PRIOR[0][y0:y0 + m.shape[0], x0:x0 + m.shape[1]] |= m > 0
    if close and lw:
        clipped(img, p, (m, x0, y0), lambda pen: stubble(pen, f, prof, colour))
    elif prof.get('strands', True) and lw:
        clipped(img, p, (m, x0, y0), lambda pen: strands_round(pen, f, prof, colour))
    return m, x0, y0


def poly_on_hair(img, p, pts, colour, lw=2.2):
    """A filled hair shape (a ponytail) laid over hair already drawn: inked only where it meets something that is not
    this same hair, so no line sits inside the hair (onepart; Huang-derful's Yan, 5 Dec). pts are pen units."""
    from PIL import ImageDraw
    base = p.pen if hasattr(p, 'pen') else p
    q = [tuple(base.cam.P(*pt)) for pt in pts]
    m = np.zeros((img.size[1], img.size[0]), np.uint8)
    cv2.fillPoly(m, [np.round(np.array(q)).astype(np.int32)], 255)
    on = _on_same_hair(img, m, 0, 0, q, colour)
    d = ImageDraw.Draw(img)
    d.polygon(q, fill=colour)
    for run in _runs(q, [not k for k in on]):
        d.line(run, fill=INK, width=base.w(lw), joint='curve')


def line_off_hair(p, pts, colour, lw=2.4, r=4, tol=SAME_TOL, share=0.92):
    """R6 check chat: an open hairline (pen units) inked only where it meets something that is not this hair: a point
    whose dots all round (within r) are already the hair's own colour lies INSIDE the hair (turned, the long cap's
    near edge down the temple lay over the fall: Mei's ink hook at the temple, side on). The fill is drawn first."""
    from PIL import ImageDraw
    base = p.pen if hasattr(p, 'pen') else p
    a = np.asarray(base.img.convert('RGB')).astype(int)
    Hh, W = a.shape[:2]
    col = np.array(colour[:3])
    q = [tuple(base.cam.P(*pt)) for pt in pts]
    ink = []
    for x, y in q:
        xi, yi = int(round(x)), int(round(y))
        y0, y1, x0, x1 = max(0, yi - r), min(Hh, yi + r + 1), max(0, xi - r), min(W, xi + r + 1)
        blk = a[y0:y1, x0:x1].reshape(-1, 3)
        ink.append(not len(blk) or np.mean(np.all(np.abs(blk - col) <= tol, axis=1)) < share)
    d = ImageDraw.Draw(base.img)
    run = []
    for pt, k in zip(q, ink):
        if k:
            run.append(pt)
        else:
            if len(run) > 1:
                d.line(run, fill=INK, width=base.w(lw), joint='curve')
            run = []
    if len(run) > 1:
        d.line(run, fill=INK, width=base.w(lw), joint='curve')


def _on_same_hair(img, m, x0, y0, q, colour, r=4, tol=14, prior=None):
    """For each outline point, True when the dots just outside the top's shape are already this hair's own colour
    (a long fall drawn behind it): ink there is a line inside one part (onepart check; Huang-derful's Jing and Yan,
    5 Dec). Outside = not in the mask m, within r dots. prior (R6): this head's hair drawn before (a clipped layer
    under a top): hair too, whatever its shade."""
    a = np.asarray(img.convert('RGB')).astype(int)
    Hh, W = a.shape[:2]
    col = np.array(colour[:3])
    out = []
    for x, y in q:
        xi, yi = int(round(x)), int(round(y))
        same = tot = 0
        for dy in range(-r, r + 1, 2):
            for dx in range(-r, r + 1, 2):
                X, Y = xi + dx, yi + dy
                mx, my = X - x0, Y - y0
                if not (0 <= X < W and 0 <= Y < Hh):
                    continue
                if 0 <= my < m.shape[0] and 0 <= mx < m.shape[1] and m[my, mx]:
                    continue
                tot += 1
                same += int(np.abs(a[Y, X] - col).max() <= tol or (prior is not None and prior[Y, X]))
        out.append(tot > 0 and same >= 0.6 * tot)
    return out


def _runs(q, ink):
    """The closed outline q split into the open runs where ink is True (all of it, closed, when every point is)."""
    if all(ink):
        return [list(q) + [q[0]]]
    n, runs, cur = len(q), [], []
    k0 = next(i for i in range(n) if not ink[i])
    for j in range(1, n + 1):
        i = (k0 + j) % n
        if ink[i]:
            cur.append(q[i])
        elif cur:
            runs.append(cur); cur = []
    if cur:
        runs.append(cur)
    return [r for r in runs if len(r) >= 2]


def clipped(img, p, mask, draw):
    """Draw `draw(pen)` (hair strokes, a parting) kept inside the hair's shape (mask from hair()), clear of its ink."""
    from PIL import Image
    if mask is None:
        return
    m, x0, y0 = mask
    base = p.pen if hasattr(p, 'pen') else p
    layer = Image.new('RGBA', img.size, (0, 0, 0, 0))
    import body as B
    draw(B.Pen(layer, base.cam))
    keep = cv2.erode(m, np.ones((5, 5), np.uint8))
    full = np.zeros((img.size[1], img.size[0]), np.uint8)
    full[y0:y0 + m.shape[0], x0:x0 + m.shape[1]] = keep
    a = np.asarray(layer)[:, :, 3].astype(np.uint16) * full // 255
    layer.putalpha(Image.fromarray(a.astype(np.uint8)))
    img.alpha_composite(layer)


def collar_ends(view, nw=1.0):
    """R6 check chat: where the back collar's line (views.back_rise) meets the neck's two edges, body units: from
    three-quarter behind it falls towards the front (the far, right side), so the neck's right edge runs on down to it
    (stopped level at the chin, it left a gap where the jaw's edge showed as a step: the critique, 11 people)."""
    import views as V
    c = V.BACK_COLLAR_Y
    if view == 'three_back':
        return c - 3 + V.BACK_COLLAR_SAG * 0.65 ** 2, c + 6 + V.BACK_COLLAR_SAG * 1.35 ** 2
    return c + V.BACK_COLLAR_SAG, c + V.BACK_COLLAR_SAG


def neck_over(p, f, view, skin, v_top=0.7, lw=2.6, nw=1.0, v_end=None, ends=None):
    """From behind, the neck is nearer than the jaw: its top drawn again over the head's lower half (up to the nape),
    so only the near cheek shows beside it. v_end: where it stops (R6: just above the back collar, at the chin)."""
    import views as V
    y0, y1 = f.top + v_top * H, f.top + ((f.v1 + 0.04) if v_end is None else v_end) * H   # past the head's lowest row
    hx = f.hx
    # chat 9: the body's own neck from behind (views.back_neck: thick, flaring into the shoulders), the same edge
    ys = [y0 + (y1 - y0) * k / 8 for k in range(9)]
    left = [(hx - V.back_neck(y, nw), y) for y in ys]
    if view == 'three_back':                          # the skull's base flows into the neck in one hollow curve (Patriot
        near = [(q[1], q[0]) for q in silhouette(f, 0.02) if q[3] == 'near']   # Christmas note 6: it ended in a nub beside it)
        gap = max(0.0, left[0][0] - min(near, key=lambda q: abs(q[0] - y0))[1])
        left = [(x - gap * max(0.0, 1 - (y - y0) / (0.7 * (y1 - y0))) ** 2, y) for x, y in left]
    right = [(hx + V.back_neck(y, nw), y) for y in ys]
    p.poly(left + right[::-1], skin, None)
    if ends:                                          # R6: each edge on down to the collar's line at its side
        left += [(hx - V.back_neck(y, nw), y) for y in np.linspace(y1, max(y1, ends[0]), 4)[1:]]
        right += [(hx + V.back_neck(y, nw), y) for y in np.linspace(y1, max(y1, ends[1]), 4)[1:]]
    for edge in (left, right):
        p.line(edge, INK, lw)


def dense(uv, step=0.01):
    """A shape's points every `step` (face fractions), so that held on the far edge it follows the edge's curve."""
    out = []
    for (u0, v0), (u1, v1) in zip(uv, uv[1:] + uv[:1]):
        n = max(1, int(math.hypot(u1 - u0, v1 - v0) / step))
        out += [(u0 + (u1 - u0) * i / n, v0 + (v1 - v0) * i / n) for i in range(n)]
    return out


# ------------------------------------------------------------------------------------------------ people
# (Job I faces, Sam 11 Nov: "a turned head for ANY character, but built only when a shot needs it".) Any person whose
# front head is a measured patriots4 layout can turn: their cast file registers a Person (the few pieces only they
# have: hair, beard, mood) and install(views) sends views.head_view's turned views to it. A person's head is built (its
# layout, rings and measures) the first time a shot draws it turned, never before; every (person, view) drawn is
# recorded in SEEN, and one a shot asks for that has no Person yet in MISSING, so pre-flight lists both and puts the
# turnaround of exactly those on the check sheet.
# Three-quarter (face tool chat 12, Sam: "our 3/4 front poses simply don't work and look gaunt and weird"). Why: at
# 45 degrees on a pointed, muzzle-like face plan (point 1.2-1.6) the far half of the face fell behind the nose: the far
# eye and brow hidden (k < 0.3), the far cheek a hollow line under the cheekbone. Now the cartoon three-quarter: 30
# degrees, a flat face plan (PLAN3, not the muzzle's point: full cheeks), the far eye and brow shown while they face us at all (KFAR),
# narrowed but never under half (KMIN). Side and behind keep their old plan and pixels (kittest turned_heads_for_anyone).
KFAR, KMIN = 0.05, 0.74   # three-quarter only: far eye shown from, narrowed to, the face's plan
# Patriot Christmas note 8 (23 Dec): the plan by rows, so the far side reads brow, eye hollow, cheekbone, then in to
# the chin (it was one straight line), and the skull turned 35 degrees so it rounds out behind the near ear.
PLAN3 = [(-0.42, 0.9), (0.0, 0.75), (0.24, 0.62), (0.36, 0.85), (0.50, 0.58), (0.64, 0.52), (0.80, 0.68), (1.06, 1.0)]
YAW = {'three': 35, 'side': 90, 'three_back': 135, 'back': 180}

# The standard head (Vance's, measured for Ad-Vanced Notice note 44: 1.15 face heights deep, brow to the back of the
# skull, the ear at its middle), at the rows of his own front layout. fitted() moves it to anyone else's rows.
TEMPLATE = dict(
    front=[(-0.42, -0.02), (-0.415, 0.08), (-0.40, 0.165), (-0.36, 0.285), (-0.3, 0.385), (-0.2, 0.485), (-0.1, 0.545), (0.0, 0.58),
           (0.12, 0.605), (0.2, 0.62), (0.265, 0.63), (0.34, 0.565), (0.45, 0.575), (0.552, 0.59), (0.62, 0.615),
           (0.65, 0.60), (0.70, 0.61), (0.76, 0.56), (0.84, 0.575), (0.92, 0.585), (0.97, 0.56), (1.0, 0.525),
           (1.06, 0.42)],
    back=[(-0.42, -0.02), (-0.415, -0.11), (-0.40, -0.195), (-0.36, -0.31), (-0.3, -0.41), (-0.2, -0.505), (-0.1, -0.56), (0.0, -0.59),
          (0.12, -0.60), (0.24, -0.59), (0.36, -0.555), (0.46, -0.50), (0.55, -0.43), (0.63, -0.365), (0.70, -0.32),
          (0.74, -0.27), (0.78, -0.10), (0.81, 0.02), (0.84, 0.10), (0.90, 0.195), (0.96, 0.285), (1.01, 0.355),
          (1.06, 0.42)],
    # (Patriot Christmas notes 6 and 8, Sam 23 Dec, every turned head; measured on two men photographed side on AND
    # front on, notes/learn/back-head/refs 06 and 07: brow to the back of the skull 1.25 face heights, the ear at its
    # middle; the forehead leans back 10 to 15 degrees; the skull is fullest at brow height and rounds in to the nape
    # at the ear lobe; the jaw's corner sits under and just in front of the lobe, its underside running up to the chin)
    crown=[(-0.43, 0.000), (-0.425, 0.088), (-0.415, 0.138), (-0.4, 0.182), (-0.38, 0.222), (-0.36, 0.252),
           (-0.32, 0.296), (-0.28, 0.326), (-0.24, 0.348), (-0.2, 0.365), (-0.15, 0.379), (-0.1, 0.387),
           (-0.05, 0.391), (0.0, 0.392)],   # a round dome to the temples' width
    back_w=[(0.5, 0.5), (0.62, 0.36), (0.72, 0.2), (1.06, 0.18)],
    point=[(-0.42, 0.8), (0.2, 0.9), (0.34, 1.2), (0.5, 1.5), (0.7, 1.6), (0.9, 1.4), (1.06, 1.2)],
    chin=[(0.965, 0.193), (1.0, 0.15), (1.035, 0.09), (1.06, 0.0)],
    sockets=0.07, nose_tip=0.15, nose_v=0.03, bottom=1.06, nape=0.7, hair_low=0.36, volume=0.03)
TEMPLATE_ROWS = dict(crown=-0.42, brow_y=0.265, eye_y=0.32, nose_y=0.552, lip13=0.646, bottom=1.06, nw=0.332)


def fitted(L, crown_v, bottom, **own):
    """The standard head moved to a person's own front layout L: its rows (crown, brow, eyes, nose, mouth, chin) slid
    to theirs, the nose's reach scaled by their nose's width; `own` overrides any measure (a bald dome, their chin)."""
    T = TEMPLATE_ROWS
    a = (T['crown'], 0.0, T['brow_y'], T['eye_y'], T['nose_y'], T['lip13'], T['bottom'])
    b = (crown_v, 0.0, L['brow_y'], L['eye_y'], L['nose_y'], L['lip13'], bottom)
    rows = lambda pts: [(float(np.interp(v, a, b)), z) for v, z in pts]
    prof = dict(TEMPLATE, bottom=bottom, nose_tip=TEMPLATE['nose_tip'] * L['nw'] / T['nw'])
    for key in ('front', 'back', 'point', 'back_w', 'chin'):
        prof[key] = rows(TEMPLATE[key])
    prof['crown'] = [(float(np.interp(v, a, b)), z) for v, z in TEMPLATE['crown']]
    prof.update(own)
    return prof


class Person:
    """What one person's turned head needs from their cast file (front design pieces only they have).
    layout(sp) -> L; crown: the outline's crown (patriots4.outline_uv); widths_pad: outline_uv's padding;
    profile(L) -> PROFILE (usually fitted(L, ...)); skin, iris, brow and lip colours; mood(sp, f) -> (eye state, brow
    raise, frown);
    face(pen, f, L, sp): drawn on the skin inside the head (a beard); over(img, p, f, L, sp, view): after the outline
    (a shine, a goatee that stands off the chin); mouth(p, f, L, sp, fx, my): the resting lips; hair(img, p, f, L, sp);
    hood: hooded outer eye corners; brow_thick; sheet: the cast entry the turnaround draws."""

    def __init__(self, who, layout, crown, pad, profile, skin, iris, brow_c, lip_c, mood, mouth, hair, face=None,
                 over=None, hood=False, brow_thick=0.05, sheet=None, widths=None):
        self.who, self.layout, self.crown, self.pad, self.profile = who, layout, crown, pad, profile
        self.lip_c = lip_c
        self.skin, self.iris, self.brow_c, self.mood, self.mouth, self.hair = skin, iris, brow_c, mood, mouth, hair
        self.face, self.over, self.hood, self.brow_thick, self.sheet = face, over, hood, brow_thick, sheet
        self.widths = widths                   # widths(L) -> [(v, half width)]: a face measured off photos (the
        self.built = {}                        # face tool's whole head, chat 17), else the house outline's

    def build(self, sp):
        """(L, profile, widths): made the first time a shot needs this person turned, then kept."""
        key = bool(sp.get('average', False))
        if key not in self.built:
            import faces as FA
            L = self.layout(sp)
            w = self.widths(L) if self.widths else half_widths(FA.outline_uv(L, self.pad, crown=self.crown))
            self.built[key] = (L, self.profile(L), w)
        return self.built[key]


PEOPLE = {}
SEEN, MISSING = [], []          # (who, view) drawn turned; (who, view) asked for with no Person (pre-flight reads)
GENERIC = []                    # (name, view) drawn turned on views.py's generic head (pre-flight: a head keeps its design)


def register(person):
    PEOPLE[person.who] = person
    return person


def draw(img, p, sp, t, view, hx, hy):
    """draw_head with this head's hair so far (PRIOR) cleared before and after, even if the drawing stops on a fault."""
    PRIOR[0] = None
    try:
        return draw_head(img, p, sp, t, view, hx, hy)
    finally:
        PRIOR[0] = None


def draw_head(img, p, sp, t, view, hx, hy):
    """A registered person's head from three-quarter (45), the side (90), three-quarter behind (135) or behind,
    facing our right: their own front face carried round the head."""
    P = PEOPLE[sp['who']]
    L, prof, widths = P.build(sp)
    SEEN.append((P.who, view))
    f = TurnFace(hx, hy, YAW.get(view, 0), L, prof, widths, sp.get('down', 0.0) - sp.get('down_tip', 0.0),
                 sp.get('turn', 0.0), sp.get('pitch3d'))
    sp['_tf'] = f                                             # what is worn on the head (a hat) rides this frame
    if sp.get('jaw', 0.0) > 0 and getattr(P, 'open_jaw', False) and view not in ('three_back', 'back'):
        import faces as FA                                    # acting chat 5: the dropped jaw (a kit face's own mouth
        f.jaw = FA.Jaw(L, sp, max(mouth_frame(f, L, sp.get('corners', 0.0))[1]['mw'], OPEN_MW * L['mw']))   # draws
        #                                                       the opening; wider than the narrow closed lips)
    skin = P.skin
    st, raise_, frown = P.mood(sp, f)
    head = outline(p, f, view, skin, ink=False)
    if P.face and view != 'back':                             # from straight behind a beard is hidden
        inside(img, p, head, lambda pen: P.face(pen, f, L, sp))
    outline(p, f, view, skin, fill=False)
    if view in ('three_back', 'back') and not sp.get('nape_in_head'):   # lying (lying_flat): its own neck bends up
        neck_over(p, f, view, sp.get('neck_c', skin), nw=sp.get('neck_w', 1.0),
                  v_end=0.99,
                  ends=collar_ends(view, sp.get('neck_w', 1.0)))   # R6: the back collar rises to the chin                 # from the collar; drawn again over a tipped head it was a
        #                                               square block, a blindfold with his hair band (Sam, 11 Nov, 18)
    if P.over:
        P.over(img, p, f, L, sp, view)
    fx, my = f(0.0, L['lip13'])
    if view not in ('three_back', 'back'):
        eyes(p, f, L, st, P.iris, skin, hood=P.hood and not sp.get('blink'))
        if view == 'three':                              # the far brow ends at the face's own edge, never past it
            inside(img, p, head, lambda pen: brows(pen, f, L, P.brow_c, raise_, frown, P.brow_thick, getattr(P, 'acting', False)))
        else:
            brows(p, f, L, P.brow_c, raise_, frown, P.brow_thick, getattr(P, 'acting', False))
        if not f.tipped or not f.hidden_by_tip(0.0, L['nose_y'], TIP_HIDE[0]):   # tipped far down, the nose and mouth go under the
            nose(p, f, L, skin, prof)                        # head (seen edge on, they folded: note 32)
    if view not in ('three_back', 'back') and (not f.tipped or not f.hidden_by_tip(0.0, L['lip13'], TIP_HIDE[1])):
        fm, Lm = mouth_frame(f, L, sp.get('corners', 0.0))   # the CLOSED lips on the teeth's arch (Sam 29 Nov, note 1: "specifically
        rest = lambda: P.mouth(p, fm, Lm, sp, fx, my)        # noqa: E731    the mouths when they're closed";
        m = sp.get('mouth', 'rest')
        if view == 'side':   # 22 Dec (commons v2):
            inside(img, p, head, lambda pen: mouth(pen, f, L, sp, P.lip_c, rest))   # side on, a talking shape stops at
        else:                                                 # the lips' own edge (half of it hung in the air)
            mouth(p, f, L, sp, P.lip_c, rest)
        #                                       the talking shapes "look fine, you don't need to change that")
    P.hair(img, p, f, L, sp)
    far_k = sp.get('smirk', 0.0) * (1 if f.s > 0 else -1)     # acting chat 9: a far smirk (+ is our right corner: the
    if getattr(P, 'cheek', False) and view == 'three' and far_k > 0:   # far one here) swells the far cheek's edge
        import faces as FA
        cheek_swell(img, p, f, CHEEK_OUT * min(far_k, FA.SMIRK_TOP), skin)
    if not sp.get('ears_hidden'):                             # long hair falls over them (Sam, 11 Nov: ears
        pt = (sp.get('kit_house') or {}).get('ear_point', 0.0)   # Dumbsday: pointed ears (Nightcrawler, Beast)
        ear(p, f, skin, point=pt)                             # drawn on top of the hair)
        if view == 'back':                                    # straight from behind: both ears
            ear(p, f, skin, deg=91, point=pt)
    return fx


def install(V):
    """views.head_view's turned views go to the person's own turned head when they have one; a person with a measured
    front design but no Person yet is recorded (pre-flight: build it) and drawn the old way. Installed once."""
    if 'turnhead' in V.TURNED_HEADS:
        return

    def head_view(img, p, sp, t, view, hx=0.0, hy=-150.0):
        who = sp.get('who')
        if (view in YAW or (view == 'front' and sp.get('pitch3d') is not None)) and who in PEOPLE:   # a tipped head is the
            return draw(img, p, sp, t, view, hx, hy)                                       # 3D head from the front too
        if view in YAW and who:
            import faces as FA
            if who in FA.MEASURED:
                MISSING.append((who, view))
        if view in YAW:
            GENERIC.append((sp.get('name', who or 'someone'), view))
        return V.NOT_MINE
    V.TURNED_HEADS['turnhead'] = head_view     # one list of turned heads in views.py, newest tried first


def eyes(p, f, L, st, iris, skin, hood=False):
    """A turned face's eyes (traitors_cast.eye, as the front design draws them), each narrowed as it turns; the far one
    hidden behind the bridge of the nose once it turns away. hood: hooded outer corners (Vance)."""
    import faces as FA
    import faces as FA
    dk = lambda c, k: tuple(int(x * k) for x in c)
    wide = st.get('wide', 0.0)            # acting chat 3: the front's stare (faces.eyes): the lids open, the coloured
    kw = 1 + 0.55 * wide                  # part keeps its size, so white shows round it (0: every old head as before)
    sc = st.get('scale', 1.0)             # a person's own eye size (the house front's eye_scale; acting chat 6)
    w, h = L['ew'] * FA.H / 2 * sc, L['eh'] * FA.H / 1.8 * kw * sc
    if wide:
        st = dict(st, lid=st.get('lid', 0.0) * (1 - wide))
    for sgn in (-1, 1):
        u = sgn * L['ecx']
        k = f.k(u, L['eye_y'])
        if k < (KFAR if f.three else 0.3):                                        # turned away: hidden behind the bridge of the nose
            continue
        k = max(k, 0.55) if sgn < 0 else max(k, KMIN if f.three else 0.0)  # an eye is a ball: from the side it still shows
        ex, ey = f(u, L['eye_y'])
        if f.tipped:                                    # tipped: carried across AND down (foreshortened as it tips)
            J, _ = f.local(u, L['eye_y'])
            n0 = float(np.hypot(*J[:, 0])) or 1.0
            J = np.c_[J[:, 0] * max(1.0, k / n0) if n0 < k else J[:, 0], J[:, 1]]
            J = np.c_[J[:, 0], J[:, 1] * max(1.0, 0.35 / max(float(np.hypot(*J[:, 1])), 1e-6))]   # never a slit
        side_on = not f.three and abs(abs((math.degrees(f.th) + 180) % 360 - 180) - 90) < 1
        if side_on:                                     # Sam, 17 Dec ("like a fish or a reptile"): side on, the eye is
            fx0 = f(0.0, L['eye_y'])[0]                 # a profile eye (faces.profile_eye), facing the way the nose
            fwd = 1 if fx0 > ex else -1                 # does, never the front almond squashed
            up = np.array(f.dir3(0.0, 1.0, 0.0)[:2]) if f.tipped else np.array([0.0, 1.0])
            with carried(p, (ex, ey), np.array([[up[1], up[0]], [-up[0], up[1]]])):    # it nods with the head
                FA.profile_eye(p, ex, ey, fwd, w, h, iris, st, dk(skin, 0.82), liner=st.get('liner', 2.6),
                               iris_r=st.get('iris_r', 0.95) / kw, pupil_r=st.get('pupil_r', 0.42) / kw)
            continue
        ctx = carried(p, (ex, ey), J) if f.tipped else squashed(p, ex, k)
        with ctx:
            FA.eye(p, ex, ey, sgn, w, h, iris, st, dk(skin, 0.82), liner=st.get('liner', 2.6), iris_r=st.get('iris_r', 0.95) / kw,
                   pupil_r=st.get('pupil_r', 0.42) / kw)      # a person's own eye (st iris_r: acting chat 6)
            if hood:
                hd = [(ex + sgn * w * 0.05, ey - h * 1.25), (ex + sgn * w * 1.2, ey - h * 1.0),
                      (ex + sgn * w * 1.12, ey + h * 0.15), (ex + sgn * w * 0.6, ey - h * 0.55),
                      (ex + sgn * w * 0.05, ey - h * 0.92)]
                p.poly(hd, skin, None)
                p.line(open_curve([(ex + sgn * w * 0.05, ey - h * 0.92), (ex + sgn * w * 0.6, ey - h * 0.55),
                              (ex + sgn * w * 1.12, ey + h * 0.15)], 3), INK, 2.4)


def brows(p, f, L, col, raise_, frown, thick=0.05, acting=False):
    """patriots4.brows on a turned face: the far brow only while it is seen. acting: a shared-kit face (Person
    .acting), whose side-on frown slants along the brow (acting chat 9); old films' own people drawn as before."""
    side_on = acting and not f.three and abs(math.degrees(f.th) - 90) < 1
    for sgn in (-1, 1):
        if f.k(sgn * L['ecx'], L['brow_y']) < (KFAR if f.three else 0.3):
            continue
        ecx, ew = L['ecx'], L['ew']
        xi, xo, xm = ecx - 0.69 * ew, ecx + 0.98 * ew, ecx + 0.21 * ew
        if side_on:                                # acting chat 10: side on, a wide-set face's brow ran round the head
            xo = min(xo, f.a(L['brow_y']) * math.sin(math.radians(SIDE_END)))   # to its back edge (Lucia, 90 degrees
            xm = min(xm, 0.5 * (xi + xo) + 0.3 * (xo - xi))                  # round: a hairline-long brow); capped
        up_ = raise_[0 if sgn < 0 else 1] if isinstance(raise_, (tuple, list)) else raise_
        y_m = L['brow_y'] - thick * 0.35 - up_
        yi, yo, ym = y_m + L['slope'] * (xm - xi) + frown, y_m - L['slope'] * (xo - xm), y_m - 0.008
        if side_on and frown:                      # acting chat 9: side on the inner end sits where the face turns
            yi -= frown * (1 - SIDE_TIP)           # away, so the frown all in it bent the tip into a hook (6 frame
            ym += frown * (SIDE_MID if frown > 0 else SIDE_MID_UP)   # dots for worried at a medium shot). Learnt from photos: the brow
            yo += frown * SIDE_OUT                 # slants along the part we see (worried up, cross down to the nose)
        uv = [(xi, yi - thick * 0.45), (xm, ym - thick * 0.6), (xo, yo - thick * 0.2), (xo + 0.01, yo + thick * 0.15),
              (xm, ym + thick * 0.45), (xi, yi + thick * 0.55)]
        p.poly(curve(f.pts([(sgn * u, v) for u, v in uv]), 3), col, None)


SIDE_TIP, SIDE_MID, SIDE_OUT = 0.8, 0.5, 0.0    # acting chat 9: a side-on frown's share at the brow's inner end,
SIDE_END = 58.0                  # acting chat 10: the most a side-on brow's outer end goes round the head (degrees round
#                                  the ring; the woman's passed 68, the man's 57: only Lucia's 90 is cut)
SIDE_MID_UP = 0.8                # middle and outer end (front and turned: 1, 0, 0 as before); worried (inner ends
#                                  up, FACS 1) lifts the inner half more: its middle's share

ARCH = 0.10                      # the mouth's corners sit this far behind its middle (face heights): the lips wrap
#                                  the teeth's arch, so on a turned face the far corner tucks in behind the cheek
TURN_MW = 0.185                  # a turned face's CLOSED lips no wider than this (face heights; Huw measured 0.38):
#                                  Sam 29 Nov, on the closed mouths: "the lips just seem a bit long". 0.27, 0.23 and
#                                  0.20 tried side by side on both men; the front keeps the measured width


class Arch:
    """The face's frame for the mouth: f, with each point set back by the teeth's arch (ARCH at the corners, none
    in the middle), so the lips turn with the head as a real mouth does; everything else passes through to f."""

    def __init__(self, f, half_w, depth=ARCH):
        self.f, self.hw, self.depth = f, max(half_w, 1e-3), depth

    def __getattr__(self, k):
        return getattr(self.f, k)

    def at(self, u, v, dz=0.0, clamp=True):
        r = min(1.4, abs(u) / self.hw)
        return self.f.at(u, v, dz - self.depth * r * r, clamp)

    def __call__(self, u, v):
        return self.at(u, v)

    def pts(self, uvs):
        return [self(u, v) for u, v in uvs]


CHEEK_OUT = 0.04                 # acting chat 9: the far cheek's swell at smirk 1 (face heights)

OPEN_MW = 0.8                    # acting chat 5: a turned open mouth's width, a share of the front's (TURN_MW's
#                                  0.2 made a shout a slot at phone size)
SMILE_WIDEN = 0.2                # acting chat 3: a turned smile widens this much a unit of corners (none at rest or down)


def mouth_frame(f, L, corners=0.0):
    """(frame, layout) for a turned face's mouth: the arch frame and the lips no wider than TURN_MW. A smile
    (corners above 0) pulls the corners out as well as up (FACS: the lip corner puller draws them back towards the
    ears); on the narrow turned mouth the lift alone made a steep wedge that read as a pout (acting chat 3)."""
    Lm = dict(L, mw=min(L['mw'], TURN_MW) * (1 + SMILE_WIDEN * max(0.0, min(1.8, corners))), turned=True,
              mw_full=L['mw'])   # the measured width, for an OPEN grin (Huang chat 6: the cap is for closed lips)
    depth = ARCH
    depth *= 1 - SIDE_FLAT * math.sin(f.th) ** 4   # R6 (fault 7): side on, the full arch set the near corner so far back
    #                                                that the closed lips opened into a beak at the profile
    return Arch(f, Lm['mw'] / 2, depth), Lm    # turned: faces.lips draws corners DOWN as an arch (acting chat 8)


SIDE_FLAT = 0.6                  # R6: the lips' arch this much flatter side on (none at three-quarter: 0.06 of it)


def grin_frame(f, L):
    """(frame, layout) for an OPEN grin on a turned face, the project's standard (Sam, 4 Dec, Huang chat 6: "It's out
    of proportion on the 3/4 image -- too small", then "Much better, please make that standard"): the grin keeps the
    measured mouth width the front uses, on its own arch; only the turn foreshortens it. The closed lips' cap
    (TURN_MW) squeezed it to a third of the front's share of the face. Front or untouched layouts pass through."""
    if 'mw_full' not in L:
        return f, L
    L = dict(L, mw=L['mw_full'])
    return Arch(getattr(f, 'f', f), L['mw'] / 2), L


def mouth(p, f, L, sp, lip_c, rest):
    """A turned face's mouth: a talking shape (mouths.draw) narrowed round the head, else rest() (its own closed lips,
    drawn on the arch frame: mouth_frame)."""
    m = sp.get('mouth', 'rest')
    if isinstance(m, str) and m.startswith('v:') and m != 'v:rest':
        import mouths
        u = -L['mw'] * 0.22 * f.s                             # the mouth's middle, nearer the corner we see
        cx, my2 = f(u, L['lip13'])
        if f.tipped:                                              # tipped: carried across and down (note 32)
            J, _ = f.local(u, L['lip13'])
            J = np.c_[J[:, 0] * max(1.0, 0.4 / max(float(np.hypot(*J[:, 0])), 1e-6)), J[:, 1]]
        with (carried(p, (cx, my2), J) if f.tipped else squashed(p, cx, max(0.4, f.k(u, L['lip13'])))):
            mouths.draw(p, dict(sp, lips=True, lip_c=lip_c), cx, my2 - 6, m[2:])
        return True
    rest()
    return False


def mouth_seen_faults(with_mouth, without, facing_right=None):
    """Rule 30 (Sam's repeat note, 29 Nov: "the static lips on our 3/4 animation figures ... long and weird", May in
    Open Wounds, then Huw and the journalist): a turned face's mouth measured as a viewer sees it, from two pictures
    of the same head (RGB arrays) drawn with and without its mouth (the mouth is what differs) and the face's skin
    across the mouth's row. Faults: the mouth longer than LONG_MAX of the face across there, or its far corner within
    FAR_GAP of the face's width of the far cheek's edge (the lips running round to the silhouette: a front mouth's
    width carried onto a turned face). Measured on the old drawing: Huw's resting lips 42% of the face, the far
    corner 7% from the edge; fixed (Arch, TURN_MW): 30% and 17%. -> (faults, numbers)."""
    a, b = np.asarray(with_mouth, int)[..., :3], np.asarray(without, int)[..., :3]
    m = np.abs(a - b).sum(2) > 40
    ys, xs = np.where(m)
    if len(xs) < 20:
        return [], {}
    x0, x1 = int(xs.min()), int(xs.max())
    row, mid = int(np.median(ys)), (x0 + x1) // 2
    skin = np.where(np.abs(b[row] - b[row, mid]).sum(1) < 30)[0]
    skin = skin[np.abs(skin - mid) < 400]
    if not len(skin):
        return [], {}
    face = float(skin.max() - skin.min())
    gaps = (float(skin.max() - x1), float(x0 - skin.min()))     # the near corner is always well in from its edge,
    gap = gaps[0] if facing_right is True else gaps[1] if facing_right is False else min(gaps)   # so the nearer one is the far
    nums = dict(long=(x1 - x0) / face, far_gap=gap / face)
    out = []
    if nums['long'] > LONG_MAX:
        out.append(f'turned mouth too long: {nums["long"]:.0%} of the face across (over {LONG_MAX:.0%})')
    if nums['far_gap'] < FAR_GAP:
        out.append(f'turned mouth runs round to the far cheek: its far corner {nums["far_gap"]:.0%} of the face '
                   f'from the edge (under {FAR_GAP:.0%})')
    return out, nums


LONG_MAX = 0.36                  # a turned mouth no longer than this of the face across at its row
FAR_GAP = 0.12                   # and its far corner at least this of the face in from the far cheek's edge


NAMES = {'front': 'front', 'three': 'three-quarter', 'side': 'side', 'three_back': 'three-quarter behind',
         'back': 'behind'}


def turnaround(pairs, moods=None, first=None):
    """The turnaround of exactly these (who, view) pairs: each person's front beside the views a shot needs (pre-flight
    puts it on the check sheet; Sam's faces sheet). moods: {who: [sp overrides per row]}; a person with no Person
    (MISSING) shows the old drawing, labelled. -> PIL image, or None for no pairs."""
    from PIL import Image, ImageDraw, ImageFont
    import body as B
    import views as V
    who_views = {}
    for who, view in pairs:
        who_views.setdefault(who, set()).add(view)
    if not who_views:
        return None
    order = ('front', 'three', 'side', 'three_back', 'back')
    yaw = dict(YAW, front=0)
    tw, th = 330, 400
    rows = [(who, m) for who in who_views for m in (moods or {}).get(who, [{}])]
    cols = max(1 + len(v - {'front'}) for v in who_views.values())
    img = Image.new('RGB', (tw * cols, (th + 40) * len(rows)), (232, 228, 222))
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype(B.SANS, 22)
    ss = B.SS
    B.SS = 1
    try:
        for r, (who, extra) in enumerate(rows):
            P = PEOPLE.get(who)
            sp = dict(P.sheet() if P and P.sheet else {'who': who}, **extra)
            views = ['front'] + [v for v in order if v in who_views[who] and v != 'front']
            for c, view in enumerate(views):
                im = Image.new('RGBA', (1080, 1920), (232, 228, 222, 255))
                V.person(im, B.Cam(1.0, 540, 960), 540, 1060, 1.25, sp, 0.0, yaw[view])
                img.paste(im.crop((375, 620, 705, 1020)).convert('RGB'), (tw * c, (th + 40) * r + 40))
                n = f'{first + r * cols + c}: ' if first else ''   # numbered on from another sheet (Sam answers by number)
                lab = f"{n}{sp.get('name', who)}, {NAMES[view]}" + ('' if P or view == 'front' else ' (OLD: no turned head)')
                d.text((tw * c + 8, (th + 40) * r + 10), lab + (f" {extra.get('label', '')}" if extra else ''),
                       font=font, fill=(40, 40, 40))
    finally:
        B.SS = ss
    return img


if __name__ == '__main__':
    # python3 source/turnhead.py sheet OUT.jpg CAST_MODULE WHO [VIEW ...] [--from N]   a person all the way round
    # (or these views), the panels numbered from N
    import importlib
    import sys
    a = sys.argv[1:]
    if a and a[0] == 'sheet':
        importlib.import_module(a[2])               # the cast registers its people on the module 'turnhead'
        T = importlib.import_module('turnhead')       # (run as a script this file is also '__main__')
        first = int(a[a.index('--from') + 1]) if '--from' in a else None
        vs = [v for v in a[4:] if v in YAW] or list(YAW)
        T.turnaround([(a[3], v) for v in vs], first=first).save(a[1], quality=90)
        print(a[1])
