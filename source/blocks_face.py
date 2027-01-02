"""MAP  blocks_face (the building-blocks trial, job B, faces: notes/blocks-faces.md). A TRIAL, apart from the kit: nothing
imports it, it edits no shared tool.

Each person is TRACED off their own photos onto a grid (100 units between the eyes, y down, 0,0 midway between the eyes):
their own head outline, brows, eyes, nose, mouth, lines, ears, hair (front and side), glasses, beard. The four things a
stranger knows them by are then pushed (`push`). The traced curves lie on a head built from the same person's own face
points and side view, so one drawing turns: front, three-quarter and side are the same head, flat colour and house ink.

    trace file   references/faces/NAME/trace.py  (P = dict(...)), the face points beside it (points.npy)
    Face(P).render(yaw, pitch, roll, ex, scale)  -> RGBA picture; ex: jaw, smile, wide, pucker, brow, frown, worry, lids, squint, look, lip_up, lip_down, clench (teeth shut on each other)
    python3 source/blocks_face.py grid PHOTO OUT.png [x0,y0,x1,y1] [SCALE]   the photo on the tracing grid
    python3 source/blocks_face.py points PHOTO NAME                          saves the person's face points
"""
import hashlib
import os
import tempfile
import sys

import cv2
import numpy as np
import rustic
from scipy.interpolate import CubicSpline, PchipInterpolator, RBFInterpolator

HERE = os.path.dirname(os.path.abspath(__file__))
REFS = os.path.join(HERE, '..', 'references', 'faces')
INK = (24, 20, 22)
SKIN, HAIRIN, HAIR, BEARD, EARL, EARR, NECK, CLOTH = range(1, 9)
JAWCUT = 16
BATCH = 32768                                      # points worked out at a time
RES = 1.6                                         # raster pixels per unit when finding what hides what


# ------------------------------------------------------------------------------------------------ curves
_SMOOTH = {}


def smooth(pts, n=60, closed=False):
    """A smooth curve through pts; a point given twice is a corner. The same traced points give the same curve, so it is kept."""
    p = np.asarray(pts, float)
    key = p.tobytes(), p.shape, n, closed
    if key not in _SMOOTH:
        if len(_SMOOTH) > 4000:
            _SMOOTH.clear()
        _SMOOTH[key] = _through(p, n, closed)
    return _SMOOTH[key].copy()


def _through(p, n, closed):
    if closed:
        p = np.vstack([p, p[:1]])
    cut = [i for i in range(1, len(p)) if np.allclose(p[i], p[i - 1])]
    runs, a = [], 0
    for c in cut:
        runs.append(p[a:c]); a = c
    runs.append(p[a:])
    out = []
    one = closed and not cut
    for r in runs:
        if len(r) < 2:
            continue
        t = np.r_[0, np.cumsum(np.maximum(np.hypot(*np.diff(r[:, :2], axis=0).T), 1e-6) ** 0.5)]
        m = max(8, int(round(n * len(r) / len(p))) + 6)
        u = np.linspace(0, t[-1], m)
        if len(r) == 2:
            out.append(np.stack([np.interp(u, t, r[:, k]) for k in range(r.shape[1])], 1))
        else:
            out.append(CubicSpline(t, r, bc_type='periodic' if one else 'natural')(u))
    return np.vstack(out)


def kn_(k):
    return np.bool_(k is not None)


def ss(x, a, b):
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def mir(pts):
    return [(-x, y) for x, y in pts]


def ring(n):
    """Angles all the way round, closer together where a squared-off ring runs flat."""
    f = np.geomspace(2e-4, .06, 26); a = [np.linspace(-np.pi, np.pi, n)]
    for c in (-np.pi, -np.pi / 2, 0, np.pi / 2, np.pi):
        a += [c + f, c - f]
    a = np.unique(np.concatenate(a))
    return a[(a >= -np.pi) & (a <= np.pi)]


class Sdf:
    """Signed distance to a polygon (inside positive), sampled anywhere."""

    def __init__(self, polys, box=(-420, -420, 420, 620), k=1.0):
        self.b, self.k = box, k
        m = np.zeros((int((box[3] - box[1]) * k), int((box[2] - box[0]) * k)), np.uint8)
        for p in polys:
            q = smooth(p, 200, True)
            cv2.fillPoly(m, [np.round((q - [box[0], box[1]]) * k * 16).astype(np.int32)], 1, cv2.LINE_8, 4)
        self.f = (cv2.distanceTransform(m, 2, 5) - cv2.distanceTransform(1 - m, 2, 5)).astype(np.float32) / k
        self.m = m

    def __call__(self, x, y):
        s = np.shape(x)
        X = ((np.ravel(x) - self.b[0]) * self.k).astype(np.float32).reshape(-1, 1)
        Y = ((np.ravel(y) - self.b[1]) * self.k).astype(np.float32).reshape(-1, 1)
        n = 30000
        o = [cv2.remap(self.f, X[i:i + n], Y[i:i + n], 1, borderValue=-999) for i in range(0, len(X), n)]
        return np.concatenate(o).reshape(s)

    def rows(self, ys):
        """First and last x inside, per row."""
        lo, hi = np.full(len(ys), np.nan), np.full(len(ys), np.nan)
        for i, y in enumerate(ys):
            r = int(round((y - self.b[1]) * self.k))
            if 0 <= r < len(self.m):
                w = np.flatnonzero(self.m[r])
                if len(w):
                    lo[i], hi[i] = w[0] / self.k + self.b[0], (w[-1] + 1) / self.k + self.b[0]
        return lo, hi


def pushed(X, pushes):
    """The exaggeration: each push scales/moves a soft patch round its middle. X is (n,3)."""
    X = np.asarray(X, float)
    D = np.zeros_like(X)
    for p in pushes:
        cs = [p['at']] + ([(-p['at'][0], p['at'][1])] if p.get('both') else [])
        for i, (cx, cy) in enumerate(cs):
            sg = -1 if i else 1
            w = np.exp(-0.5 * (((X[:, 0] - cx) / p['r'][0]) ** 2 + ((X[:, 1] - cy) / p['r'][1]) ** 2))
            if 'zmin' in p:
                w = w * ss(X[:, 2], p['zmin'] - 25, p['zmin'] + 25)
            sx, sy = p.get('s', (1, 1))
            tx, ty = p.get('t', (0, 0))
            D[:, 0] += w * ((sx - 1) * (X[:, 0] - cx) + sg * tx)
            D[:, 1] += w * ((sy - 1) * (X[:, 1] - cy) + ty)
            D[:, 2] += w * p.get('z', 0)
    return X + D


def _sheet(N, gx, gy):
    """The skin through the points N, on the grid. More than a second a face, so it is worked out once a session and kept in the machine's own scratch folder under a name made of every number that goes into it."""
    d = os.path.join(tempfile.gettempdir(), 'house-faces')
    f = os.path.join(d, hashlib.sha1(b'1' + np.ascontiguousarray(N).tobytes() + gx.tobytes() + gy.tobytes()).hexdigest() + '.npy')
    if os.path.exists(f):
        return np.load(f)
    r = RBFInterpolator(N[:, :2], N[:, 2], kernel='thin_plate_spline', smoothing=25.0, neighbors=90)
    G = r(np.stack(np.meshgrid(gx, gy), -1).reshape(-1, 2)).reshape(len(gy), len(gx)).astype(np.float32)
    os.makedirs(d, exist_ok=True)
    t = f'{f}.{os.getpid()}.npy'
    np.save(t, G)
    os.replace(t, f)
    return G


# ------------------------------------------------------------------------------------------------ the head
class Face:
    def __init__(self, P):
        P = self.P = house(P) if P.get('house') is True else P
        self.U = np.asarray(P['points'], float)[:468]
        self._surface()
        self._parts()

    # -- the skin's front sheet: z over (x, y)
    def _surface(self):
        P, U = self.P, self.U
        h = np.asarray(P['head'], float)                      # (y, half width) crown to chin
        self.y0, self.y1 = h[0, 0], h[-1, 0]
        self.hw = lambda y: np.maximum(np.interp(y, self._hy, self._hx), 0.5)
        t = np.linspace(0, 1, 400)
        q = smooth(np.c_[h[:, 1], h[:, 0]], 400)
        o = np.argsort(q[:, 1]); self._hy, self._hx = q[o, 1], np.maximum(q[o, 0], 0.5)
        pf = np.asarray(P['profile'], float)                  # (y, z) down the middle, crown to chin
        self.zf = PchipInterpolator(pf[:, 0], pf[:, 1])
        ed = np.asarray(P.get('edge', [(self.y0, -95), (-60, -98), (35, -92), (90, -92), (.62 * self.y1, -80), (.77 * self.y1, -58), (.9 * self.y1, -26), (self.y1, 5)]), float)
        self.ze = PchipInterpolator(ed[:, 0], ed[:, 1])
        bk = np.asarray(P['back'], float)
        self.zb = PchipInterpolator(bk[:, 0], bk[:, 1])
        # the face points' own relief, laid on the traced profile
        A = []
        for y in np.linspace(self.y0 + 2, self.y1 - 1, 36):
            w, a, b = self.hw(y), self.ze(y), self.zf(y)
            top = y < U[10, 1] - 8
            for s in (np.linspace(-1, 1, 13) if top else (-1, -.97, .97, 1)):
                A.append((s * w, y, a + (b - a) * max(0, 1 - abs(s) ** 2.3) ** (1 / 2.3)))
        A = np.array(A)
        M = U[(U[:, 1] > U[10, 1] - 6) & (np.abs(U[:, 0]) < 0.93 * self.hw(U[:, 1]))].copy()
        mid = [10, 151, 9, 8, 168, 6, 197, 195, 5, 4, 1, 19, 94, 2, 164, 0, 11, 13, 14, 17, 18, 200, 199, 175, 152]
        my = U[mid, 1]; mz = U[mid, 2]; o = np.argsort(my)
        dz = self.zf(np.clip(M[:, 1], self.y0, self.y1)) - np.interp(M[:, 1], my[o], mz[o])
        sig = 16 + 40 * ss(np.abs(M[:, 1] - 45), 20, 70)      # narrow at the nose, broad at brow and chin
        M[:, 2] += dz * np.exp(-0.5 * (M[:, 0] / sig) ** 2)
        N = np.vstack([A, M])
        gx, gy = np.arange(-200, 201, 5.0), np.arange(self.y0 - 10, self.y1 + 12, 4.0)
        G = _sheet(N, gx, gy)
        if P.get('house'):                                        # cheeks and brow as one plain curve, so a turned face has a clean far edge
            h_ = np.maximum(self.hw(np.clip(gy, self.y0, self.y1)), 1)[:, None]; w = (ss(np.abs(gx), 26, 50)[None] * (1 - ss(np.abs(gx)[None] / h_, 1.0, 1.15))).astype(np.float32)
            G = G * (1 - w) + cv2.GaussianBlur(G, (0, 0), 1.2, sigmaY=6) * w
        if P.get('masked'):                                       # wool pulls straight over the temples: the hole keeps a clean edge on a turned head
            h_ = np.maximum(self.hw(np.clip(gy, self.y0, self.y1)), 1)[:, None]; w = ss(np.abs(gx)[None] / h_, .45, .68).astype(np.float32)
            G = G * (1 - w) + cv2.GaussianBlur(G, (0, 0), 1.6, sigmaY=11) * w
        self._g = (gx[0], gy[0], G)

    def _look(self, A, x, y, how=1):
        x0, y0, _ = self._g; n = 30000
        X = ((np.ravel(x) - x0) / 5).astype(np.float32).reshape(-1, 1); Y = ((np.ravel(y) - y0) / 4).astype(np.float32).reshape(-1, 1)
        return np.concatenate([cv2.remap(A, X[i:i + n], Y[i:i + n], how, borderMode=cv2.BORDER_REPLICATE) for i in range(0, len(X), n)]).reshape(np.shape(x))

    def Z(self, x, y):
        z = self._look(self._g[2], x, y, cv2.INTER_CUBIC); yc = np.clip(y, self.y0, self.y1)
        w = ss(np.abs(x) / self.hw(yc), .9, 1.0)
        return z * (1 - w) + self.ze(yc) * w

    # -- every solid piece as a cloud of points with its name
    def _parts(self):
        P = self.P
        C, I = [], []

        def add(x, y, z, i, pushes):
            X = pushed(np.c_[np.ravel(x), np.ravel(y), np.ravel(z)], pushes)
            C.append(X); I.append(np.full(len(X), i, np.uint8))
        push = P.get('push', [])
        hp = P.get('hair_push', [])
        self.shells = []
        for h in P.get('hair', []):
            self._hair(h, add, push + hp)
        ys = np.arange(self.y0, self.y1, 0.5)
        u = np.linspace(-1, 1, 520); u = np.unique(np.r_[u, np.sign(u) * (1 - (1 - np.abs(u)) ** 2)])
        Y, S = np.meshgrid(ys, u, indexing='ij')
        X = S * self.hw(ys)[:, None]
        Zs = self.Z(X, Y)
        self.beard = None
        ids = np.where(self.under_hair(X, Y, Zs), HAIR, SKIN).astype(np.uint8)
        kn = self.knit = P.get('knit') if P.get('masked') else None
        if kn:                                                    # a balaclava: everything outside its hole is wool, a little thicker than the face
            d = -Sdf([kn['slot']])(X, Y); ids[d > 0] = HAIR
            q = self.on_knit(X, Y, np.clip(d / 7, 0, 1)); X, Y, Zs = q[..., 0], q[..., 1], q[..., 2]
        if 'beard' in P and not kn:
            b = P['beard']; d = self._beard(X, Y, Zs)
            ids[(d > 0) & (ids == SKIN)] = BEARD
            grow = b.get('thick', 6) * ss(d, 0, 14)
            cx = X / np.maximum(self.hw(ys)[:, None], 20)
            X = X + grow * cx * 0.8; Zs = Zs + grow * (1 - np.abs(cx)) * 0.8
            Y = Y + grow * b.get('down', 1.0) * ss(Y, self.y1 - 60, self.y1) if 'foot' not in b else Y
        for k in (SKIN, BEARD, HAIR):
            m = ids == k
            if m.any():
                add(X[m], Y[m], Zs[m], k, push)
        yb = np.arange(self.y0, min(P.get('skull_to', 112), self.y1), 0.7)
        t = np.linspace(0, np.pi, 260)
        Y, T = np.meshgrid(yb, t, indexing='ij')
        ze, zb, w = self.ze(yb)[:, None], self.zb(yb)[:, None], self.hw(yb)[:, None]
        if P.get('house') and not (P.get('masked') and P.get('knit')):    # the nape runs into the neck: no step of skin behind it
            zb = np.maximum(zb, np.where(Y[:, :1] > 84, -128, -999))   # (the neck turns half as far as the head)
        X, Zk = np.cos(T) * w * (1 - .30 * ss(Y, 5, 100) * np.sin(T)), ze - (ze - zb) * np.sin(T)
        nk = (Y > 62) & (Zk < ze - 80 * np.clip(1 - (Y - 62) / 50, 0, 1) ** .6)
        ids = np.where(self.under_hair(X, Y, Zk) if not kn else True, HAIR, SKIN)
        if kn:
            g_ = 1 + kn['thick'] / np.maximum(w, 30); X = X * g_; Zk = ze + (Zk - ze) * (1 + kn['thick'] / 150); Y = Y - kn['thick'] * ss(-Y, -self.y0 - 40, -self.y0); nk = nk & False
        self.jawcut = ((~kn_(kn)) & (ids == SKIN) & (Y > np.interp(Zk, *(P.get('jaw') or ([-400, -128, -112, -92], [24, 24, 66, 100] if P.get('hair') else [70, 60, 66, 100])))) | ((~kn_(kn)) & (ids == HAIR) & (Y > 82)))        # behind the jaw the head ends and the neck begins (solo heads)
        if 'beard' in P and not kn:
            ids[(self._beard(X, Y, Zk) > 0) & (ids == SKIN)] = BEARD
        for k in (SKIN, BEARD, HAIR):
            m = (ids == k) & ~nk & ~self.jawcut
            if m.any():
                add(X[m], Y[m], Zk[m], k, push)
        for k in (SKIN, HAIR):
            m = self.jawcut & ~nk & (ids == k)
            if m.any():
                add(X[m], Y[m], Zk[m], k, push); I[-1] = I[-1] + JAWCUT
        add(X[nk], Y[nk], Zk[nk], NECK, push)
        # neck
        n = P['neck']                                         # half width, front z, back z, top y, foot y, lean
        yn = np.arange(n['top'], n['foot'], 0.7); t = np.linspace(0, 2 * np.pi, 460)
        Y, T = np.meshgrid(yn, t, indexing='ij')
        k = (Y - n['top']) / (n['foot'] - n['top'])
        hw = n['w'] * (1 + n.get('flare', .12) * ss(k, .55, 1.0) + .05 * (1 - k))
        zm, zr = (n['front'] + n['back']) / 2, (n['front'] - n['back']) / 2
        add(np.sin(T) * hw, Y, zm + zr * np.cos(T) - 0 * k, NECK, [])
        # bust
        b = np.asarray(P['bust'], float)                      # (y, half width, half depth)
        yb = np.arange(b[0, 0], b[-1, 0], 0.8); t = ring(900)
        bw, bd = PchipInterpolator(b[:, 0], b[:, 1])(yb), PchipInterpolator(b[:, 0], b[:, 2])(yb)
        Y, T = np.meshgrid(yb, t, indexing='ij'); s, c = np.sin(T), np.cos(T)
        zc = P.get('bust_z', -95)
        add(np.sign(s) * np.abs(s) ** .8 * bw[:, None], Y, zc + np.sign(c) * np.abs(c) ** .8 * bd[:, None], CLOTH, [])
        self._bust = (b, zc)
        # ears
        self.ear = {}
        if 'ear' in P and kn:                                     # the ears are lumps under the wool
            e = P['ear']; t, v = np.meshgrid(np.linspace(-np.pi, np.pi, 200), np.linspace(-np.pi / 2, np.pi / 2, 160))
            for sg in (-1, 1):
                add(sg * (float(self.hw(e['y'])) - 6 + 21 * np.cos(v) * np.cos(t)), e['y'] + 5 + 44 * np.sin(v), e['z'] - 8 + 32 * np.cos(v) * np.sin(t), HAIR, push)
        elif 'ear' in P:
            e = P['ear']; pol = smooth(e['shape'], 120, True)
            lo, hi = pol.min(0), pol.max(0)
            A, B = np.meshgrid(np.arange(lo[0], hi[0], .5), np.arange(lo[1], hi[1], .5))
            ins = Sdf([e['shape']], (-150, -150, 250, 250), 2)(A, B) > 0
            for sg, i in ((-1, EARL), (1, EARR)):
                f = self._earmap(sg)
                add(*f(A[ins], B[ins]).T, i, push)
        self.C = np.vstack(C).astype(np.float32); self.I = np.concatenate(I)
        self.solo = (self.I != NECK) & (self.I != CLOTH) & (self.I < JAWCUT); self.I = self.I % JAWCUT       # what a head joined to a body draws
        self.mid = ((np.abs(self.C[:, 0]) < 62) & (self.C[:, 2] > -10) & (self.C[:, 1] > -50) & (self.C[:, 1] < P['mouth_y'] + (30 if not P.get('house') else -14)) & (self.I == SKIN)).astype(np.uint8)

    def batches(self):
        """The points of a head joined to a body, in their own order, a batch at a time (a batch fits the processor's own memory, so four heads at once do not wait for each other):
        (start, points, names, midface, which of them the jaw can move, which are hair)."""
        if not hasattr(self, '_batches'):
            C, I, mid = self.C[self.solo], self.I[self.solo], self.mid[self.solo]; ym = self.P['mouth_y']; self._batches = []
            for a in range(0, len(C), BATCH):
                c, i = C[a:a + BATCH], I[a:a + BATCH]
                self._batches.append((a, c, i, mid[a:a + BATCH], np.flatnonzero((c[:, 1] > ym - 2) & (c[:, 2] > -101)), np.flatnonzero(((i == HAIR) | (i == HAIRIN)) & (c[:, 1] > 39))))
        return self._batches

    def on_knit(self, X, Y, w=1.0, up=0.0):
        """The wool over the face at (x, y): stretched from nose to cheek, `thick` clear of the skin. w: 0 at the hole's edge, 1 away from it."""
        th = self.knit['thick']; G = self._g[2]
        if not hasattr(self, '_gk'):
            self._gk = np.maximum(cv2.GaussianBlur(cv2.dilate(G, np.ones((3, 5), np.uint8)), (0, 0), 3.2, sigmaY=3.4), G - 1)
        q = lambda A: self._look(A, X, Y)
        h = np.maximum(self.hw(np.clip(Y, self.y0, self.y1)), 1); s = np.clip(np.abs(X) / h, 0, 1); e = ss(s, .8, 1.0)
        z0 = self.Z(X, Y); z = z0 + (np.maximum(q(self._gk), z0) * (1 - e) + self.ze(np.clip(Y, self.y0, self.y1)) * e - z0) * w + (th * np.sqrt(1 - s ** 3 * .999) + up) * w
        return np.stack([X + np.sign(X) * th * s * w, Y + w * th * (ss(Y, self.y1 - 50, self.y1) - ss(-Y, -self.y0 - 40, -self.y0)), z], -1)

    def _beard(self, X, Y, Z):
        """How far inside the beard: its top edge is drawn as (angle round the face, height), 0 at the nose, 90 the sideburn."""
        b = self.P['beard']; e = np.array(b['edge'], float)
        ph = np.clip(np.degrees(np.arctan2(np.abs(X), Z + 60)), 0, e[-1, 0])
        d = Y - PchipInterpolator(e[:, 0], e[:, 1])(ph)
        if 'foot' in b:                                           # a moustache or whiskers stop here
            f = np.array(b['foot'], float); d = np.minimum(d, PchipInterpolator(f[:, 0], f[:, 1])(np.clip(ph, 0, f[-1, 0])) - Y)
        return d

    def _earmap(self, sg):
        e = self.P['ear']; al = np.radians(e.get('flare', 32))
        zc = e['z']; x0 = float(self.hw(e['y'])) - e.get('in', 3)

        def f(a, b):
            a, b = np.asarray(a, float), np.asarray(b, float)
            return np.stack([sg * (x0 + a * np.sin(al)), e['y'] + b + 0 * a, zc - a * np.cos(al) + e.get('tilt', .12) * -b], -1)
        return f

    def _hair(self, h, add, push):
        """One piece of hair as a shell round the head. h['behind']: a piece that hangs behind it (a ponytail), its own 'front' width and 'side' outline, never laid on the face or skull."""
        fr = Sdf([h['front']], k=3.0); fr.f = cv2.GaussianBlur(fr.f, (0, 0), 3.0)      # fine and smooth: on the steep side of a head one step here is many there
        of = Sdf([h['outer']]) if 'outer' in h else fr
        fy = np.flatnonzero(of.m.any(1)) / of.k + of.b[1]; q = smooth(h['side'], 200, True)[:, 1]
        fit = lambda p: [(z, float(np.interp(y, [q.min(), -100, 50, q.max()], [fy[0], -100, 50, fy[-1]]))) for z, y in p]   # one height front and side
        side = fit(h['side']); sd = Sdf([side]); self.side_fit = fit
        ys = np.arange(-330, 560, 0.6)
        xl, xr = of.rows(ys); zb, zf = sd.rows(ys)
        ok = ~(np.isnan(xl) | np.isnan(zb)); ys, xl, xr, zb, zf = [a[ok] for a in (ys, xl, xr, zb, zf)]
        g = lambda v: cv2.GaussianBlur(v.astype(np.float32).reshape(-1, 1), (1, 13), 3).ravel() if len(v) > 20 else v
        zb, zf = g(zb), g(zf)
        zm = np.minimum(np.interp(ys, *np.array(h.get('mid', [(-200, -110), (300, -110)])).T), zf - 6)
        zm = np.maximum(zm, zb + 6)
        t = ring(1100); q = h.get('square', .85)
        Y, T = np.meshgrid(ys, t, indexing='ij'); s, c = np.sin(T), np.cos(T)
        S_, C_ = np.sign(s) * np.abs(s) ** q, np.sign(c) * np.abs(c) ** q
        X = ((xl + xr) / 2)[:, None] + ((xr - xl) / 2)[:, None] * S_
        Z = zm[:, None] + np.where(c > 0, (zf - zm)[:, None], (zm - zb)[:, None]) * C_
        inface = (not h.get('behind')) & (Y > self.y0) & (Y < self.y1) & (np.abs(X) < self.hw(np.clip(Y, self.y0, self.y1))) & (c > 0)
        li = h.get('lift', 6)
        Z = np.where(inface, np.maximum(Z, self.Z(X, Y) + li * .7), Z)
        X = np.where(inface, X + np.sign(X) * li * ss(np.abs(X) / self.hw(np.clip(Y, self.y0, self.y1)), .4, .95), X)
        yc = np.clip(Y, self.y0, self.y1); ze, zb_, w_ = self.ze(yc), self.zb(yc), self.hw(yc)
        r = np.hypot(X / w_, np.minimum(Z - ze, 0) / np.maximum(ze - zb_, 1)); k = np.where((not h.get('behind')) & (r < 1.05) & (r > .05) & (Z < ze + 2) & (Y < self.P.get('skull_to', 112) + 8), 1.05 / np.maximum(r, .05), 1)
        X = X * k; Z = np.where(Z < ze, ze + (Z - ze) * k, Z)                # the hair never sinks into the skull
        if ys[-1] < self.y1 and not h.get('behind'):                                      # short hair narrows to the nape with the head under it (it stood out as a square corner)
            X = X * (1 - .30 * ss(Y, 5, 100) * np.clip((ze - Z) / np.maximum(ze - zb_, 1), 0, 1) ** .7)
        a, b = h.get('turn', (50, 78))
        H = dict(ys=ys, xl=xl, xr=xr, zf=zf, zb=zb, zm=zm, q=q, push=push, lift=h.get('lift', 5), fr=fr, sd=sd, turn=(a, b), behind=h.get('behind'))
        d = self._there(H, X, Y, Z)
        on = d > 0
        add(X[on], Y[on], Z[on], HAIR, push)
        inn = on & (Y > h.get('inner_from', 70))
        k = h.get('inner', .93)                               # the shell's dark inside
        xc = ((xl + xr) / 2)[:, None]
        add((xc + (X - xc) * k)[inn], Y[inn], (zm[:, None] + (Z - zm[:, None]) * k)[inn], HAIRIN, push)
        self.shells.append(H)

    @staticmethod
    def _there(H, X, Y, Z):
        """How far inside the hair a place is: the front outline decides in front, the side outline at the sides."""
        I = lambda k: np.interp(Y, H['ys'], H[k])
        xl, xr, zf, zm = I('xl'), I('xr'), I('zf'), I('zm')
        an = np.degrees(np.arctan2(np.abs(X - (xl + xr) / 2) / np.maximum((xr - xl) / 2, 1), (Z - zm) / np.maximum(zf - zm, 1)))
        w = ss(an, *H['turn'])
        xc = (xl + xr) / 2; d = H['fr'](xc + (X - xc) * .955, Y) * (1 - w) + H['sd'](zm + (Z - zm) * .97, Y) * w
        return np.where((Y < H['ys'][0]) | (Y > H['ys'][-1]), -9, d)

    def under_hair(self, X, Y, Z):
        o = np.zeros(X.shape, bool)
        for H in self.shells:
            if H.get('behind'):
                continue
            o |= self._there(H, X, Y, Z) > 1.2
        return o

    # -- lifting drawn curves
    def on_skin(self, p, up=1.0):
        p = np.asarray(p, float)
        return pushed(np.c_[p, self.Z(p[:, 0], p[:, 1]) + up], self.P.get('push', []))

    def on_hair(self, p, n=0, side=0, up=2.0):
        """side 0: a front-view curve (x, y); side -1/1: a side-view curve (z, y) on that side; side 2: across the back (x, y)."""
        H = self.shells[n]; p = np.asarray(p, float)
        y = p[:, 1]; I = lambda v: np.interp(y, H['ys'], v)
        xl, xr, zf, zb, zm = [I(H[k]) for k in ('xl', 'xr', 'zf', 'zb', 'zm')]
        xc, hw, e = (xl + xr) / 2, (xr - xl) / 2, 2 / H['q']
        if side == 2:
            s = np.clip(np.abs(p[:, 0] - xc) / np.maximum(hw, 1), 0, 1)
            X = np.c_[p[:, 0], y, zm - (zm - zb) * (1 - s ** e) ** (1 / e) - up]
        elif side == 0:
            s = np.clip(np.abs(p[:, 0] - xc) / np.maximum(hw, 1), 0, 1)
            z = zm + (zf - zm) * (1 - s ** e) ** (1 / e)
            i = (y > self.y0) & (y < self.y1) & (np.abs(p[:, 0]) < self.hw(np.clip(y, self.y0, self.y1)))
            z = np.where(i, np.maximum(z, self.Z(p[:, 0], y) + H['lift']), z)
            X = np.c_[p[:, 0], y, z + up]
        else:
            s = np.where(p[:, 0] > zm, (p[:, 0] - zm) / np.maximum(zf - zm, 1), (zm - p[:, 0]) / np.maximum(zm - zb, 1))
            X = np.c_[xc + side * (hw * (1 - np.clip(s, 0, 1) ** e) ** (1 / e) + up), y, p[:, 0]]
        nx = (X[:, 0] - xc) / np.maximum(hw, 1) ** 2; dz = np.where(X[:, 2] > zm, zf - zm, zm - zb); nz = (X[:, 2] - zm) / np.maximum(dz, 1) ** 2
        self.normal = np.c_[nx, 0 * nx, nz] / np.hypot(nx, nz)[:, None]
        return pushed(X, H['push'])

    def on_bust(self, p, up=2):
        p = np.asarray(p, float); b, zc = self._bust
        w = np.interp(p[:, 1], b[:, 0], b[:, 1]); d = np.interp(p[:, 1], b[:, 0], b[:, 2])
        s = np.clip(np.abs(p[:, 0]) / np.maximum(w, 1), 0, 1); e = 2 / .8
        return np.c_[p, zc + d * (1 - s ** e) ** (1 / e) + up]

    # ------------------------------------------------------------------------------------------ drawing
    def render(self, yaw=0, pitch=0, roll=0, ex=None, scale=1.5, box=None, body=0, bg=None):
        box = box or (-260, -270 - self.P.get('tall', 0), 260, 420)
        return Draw(self, yaw, pitch, roll, ex or {}, scale, box, body, bg).run()

    def layer(self, R, scale, ex=None, hang=None, line=None, snap=(0., 0.), neck=None):
        """The head alone, to be laid on a body: no neck, no shoulders. R: the head's turn as seen (x right, y down, z to us). hang: the shoulders'
        turn, which hair below the chin follows. line: how wide the pen line is, in picture dots. -> (RGBA picture, nearness of each dot in the head's
        units, -9999 where empty, box in the head's units). snap: where PIVOT falls in the picture, so the head lands on whole dots. neck: rings (n, m, 3), already turned, from inside the jaw down into the collar."""
        d = Draw(self, 0, 0, 0, ex or {}, scale, None, 0, None, R=np.asarray(R, float), hang=hang, line=line, snap=snap, neck=neck)
        im = d.run(); D = np.where(d.N > 0, d.D, -9999).astype(np.float32); el = np.ones((7, 7), np.uint8); out = D < -9000
        far = cv2.erode(np.where(out, 9999, D).astype(np.float32), el); side = out & (far < 9000) & (cv2.dilate((d.N == NECK).astype(np.uint8), el) > 0)
        D = np.where(side, far, np.where(out, cv2.dilate(D, el), D))        # the line down a neck's side lies as deep as that side, never on the shirt in front of it
        X, Y = np.meshgrid((np.arange(im.shape[1], dtype=np.float32) + .5) / scale * RES - .5, (np.arange(im.shape[0], dtype=np.float32) + .5) / scale * RES - .5)
        near = cv2.remap(D, X.astype(np.float32), Y.astype(np.float32), cv2.INTER_NEAREST, borderValue=-9999)
        H_ = (d.N == HAIR).astype(np.uint8); self.hairy = np.zeros(near.shape, bool)
        if hang_long(self) and H_.any():                          # long hair, its outline with it: one clean edge at one depth over whatever it hangs on
            grow = cv2.GaussianBlur(cv2.dilate(H_, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.2)
            self.hairy = cv2.remap(grow, X.astype(np.float32), Y.astype(np.float32), cv2.INTER_LINEAR) > .5
            own = np.where(H_ > 0, D, -9999).astype(np.float32); own = np.where(H_ > 0, own, cv2.dilate(own, np.ones((9, 9), np.uint8)))
            near = np.where(self.hairy, cv2.remap(own, X.astype(np.float32), Y.astype(np.float32), cv2.INTER_NEAREST, borderValue=-9999), near)
        return im, near, d.box


# six expressions and the mouth shapes for speech; each is added to the person's own resting face
EXPRESSIONS = dict(
    happy=dict(smile=1, wide=.8, jaw=.55, lip_down=.4, squint=.9, brow=.35), angry=dict(close=1, frown=1.1, smile=-.7, lids=.85, squint=.5, wide=.3, low_teeth=0), sad=dict(close=1, worry=1.1, smile=-.9, lids=.72, look=(0, .5), brow=.1),
    surprised=dict(brow=1.2, lids=1.45, jaw=.95, pucker=.35), sly=dict(close=.9, smile=.7, browL=1.1, browR=-.4, lids=.62, look=(.75, 0)), disgusted=dict(close=.6, frown=.6, lids=.6, lip_up=.8, smile=-.75, browL=.3, squint=.7))
SPEECH = dict(rest={}, M=dict(pucker=.1, lip_down=-.2, close=1), A=dict(jaw=1.0, wide=.1), E=dict(jaw=.3, wide=.9, smile=.15), O=dict(jaw=.75, pucker=.8), U=dict(jaw=.25, pucker=1.0), F=dict(jaw=.12, lip_up=.5, wide=.1), L=dict(jaw=.5, wide=.2))

# The house finish (Sam, 23 Dec: the first trial heads looked "a lot more 'AI generated' in terms of some of the detailing"; keep
# the FilmCow-like look: "more deadpan, a little flatter, but still detailed enough to identify individuals"). Measured on the heads
# Sam passed (Burnham C, Badenoch C, Farage C): one thin even line, small plain eyes, one flat colour a shape. The LIKENESS stays in
# the traced shapes; only the finish changes. P['house'] = True turns it on: no blush, shine, lashes, lid shadow, brow hairs, lip
# rims, sparkle or ring in the eye, no line that swells; exaggeration halved; the resting face is deadpan.
HOUSE = dict(lw=1.9, pen=.6, ends=.65, push=.5, iris=.92, open=.86, smile=.3, strands=.8)


def house(P, **over):
    """The same traced person in the house finish."""
    H = {**HOUSE, **P.get('house_set', {}), **over}; Q = dict(P); c = Q['col'] = dict(P['col'])
    soft = lambda p: {**p, **({'s': tuple(1 + (v - 1) * H['push'] for v in p['s'])} if 's' in p else {}), **({'t': tuple(v * H['push'] for v in p['t'])} if 't' in p else {}), **({'z': p['z'] * H['push']} if 'z' in p else {})}
    for k in ('push', 'hair_push'):
        Q[k] = [soft(p) for p in P.get(k, [])]
    Q.update(house=H, lw=H['lw'], blush=[], shine=[], wisps=[], shades=[s for s in P.get('shades', []) if not s.get('soft')])
    r = dict(P.get('rest', {})); Q['rest'] = {**{k: v * H['smile'] for k, v in r.items() if k in ('smile', 'wide', 'brow')}, **{k: v for k, v in r.items() if k not in ('smile', 'wide', 'brow')}}
    Q['rest']['lids'] = r.get('lids', 1) * H['open']
    Q['eyes'] = {k: {**e, 'lashes': [], 'lidshade': 0, 'crease': e.get('crease', [])[:2]} for k, e in P['eyes'].items()}
    for e in Q['eyes'].values():
        e.pop('shadow', None); e['iris'] = (*e['iris'][:2], e['iris'][2] * H['iris'])
    Q['brows'] = {k: {**b, 'hairs': [], 'ink': 0} for k, b in P['brows'].items()}
    Q['mouth'] = {**P['mouth'], 'rim': 0}
    c['shade'] = c.get('neck', tuple(int(v * .93) for v in c['skin'])); c['lip_low'] = c['lip']; c['ear'] = c['skin']
    return Q


def said_as(ex):
    """(which cut-out mouth, how big, how damp the wool of a balaclava gets over it) from a face's values, front or side; what used to stretch the mouth and drop the jaw is taken out of them."""
    import blocks_speech as BS
    say, jaw, pk, wd = int(round(ex.pop('say', 0))), ex.pop('jaw', 0), ex.get('pucker', 0), ex.get('wide', 0)
    if say < 2 and not ex.get('close', 0) > .5:
        say = BS.opened(jaw, pk, wd)                             # a gasp, a laugh, a shout between two words
    n = BS.CUT[say - 1] if say else 'rest'
    if ex.get('clench') and n not in ('rest', 'M'):              # said through shut teeth: only the mouths that show them
        n = 'E' if n in ('E', 'a', 'A', 'L') else 'etc'; say = BS.CUT.index(n) + 1
    if say > 1:
        ex.update(wide=0, pucker=0, close=0, lip_up=0, lip_down=0)
    return say, 1.4 if jaw > 1.02 else 1., jaw + .5 * pk


PIVOT = np.array([0, 130, -90.0])                 # the head turns on the top of the neck

TURNED = 27.                                      # a head turned a little towards us: how far round, degrees. ONE number for every part of the face; where each part goes is measured (_measured), never set by eye
EAR_IN, JAW_RUN = 3., 70.                         # turned in: how far inside the edge of the head the near ear sits (the hair shows behind it); how far below its lobe the jaw joins its own line
SHAKE_EDGE = .7                                   # how much less than the middle of the face its outline, hair and ears move in a head shake


def hang_long(F):
    return bool(F.shells) and F.shells[0]['ys'][-1] > F.y1 + 20


class Draw:
    def __init__(self, F, yaw, pitch, roll, ex, scale, box, body, bg, R=None, hang=None, line=None, snap=(0., 0.), neck=None, slide=0., shake=0., turned=0.):
        self.F, self.P, self.box, self.bg = F, F.P, box, bg
        self.turned = float(np.sign(turned)) if R is not None else 0.      # turned a little towards us: +1 the face goes to the right of the picture, -1 to the left (_inward; Sam, 25 Dec, the shop queue)
        self.three = F.P.get('three') if self.turned and TURNED >= 12. and not F.knit else None      # his own three-quarter drawing, measured from a photo (_own_three); less than half way round the front drawing still does
        self.tin = self.turned                                 # the same, kept while _ln works back from the picture
        self.shake = shake                                     # a flat head shake: the drawn face slides sideways, the outline, hair and ears a little the same way (Sam, 24 Dec)
        self.slide = slide                                     # a flat nod: the drawn face slides down (or up) between the hair and the neck, nothing is tipped (Sam, 24 Dec)
        rest = F.P.get('rest', {})                             # their own resting look, under whatever they feel now
        k = 1 - min(1, sum(abs(v) for n, v in ex.items() if n in ('brow', 'frown', 'worry', 'browL', 'browR', 'smile') and not isinstance(v, tuple)))
        self.ex = dict(ex)
        for n, v in rest.items():
            if n == 'look':
                self.ex.setdefault('look', tuple(q * k for q in v))
            elif n not in ex:
                self.ex[n] = v * k if n != 'lids' else 1 + (v - 1) * k
        self.say, self.big, self.damp = said_as(self.ex)           # the flat cut-out his mouth is now (blocks_speech.CUT), 0 or 1: his own, shut. No jaw ever drops, no chin slides (Sam, 25 Dec)
        self.k = 1 if R is not None else 1.5 if scale > 1 else 2; self.S = scale * self.k           # drawn bigger, then shrunk
        self.scale = scale; self.hs = F.P.get('house')
        self.solo, self.hang, self.hairline = R is not None, hang, None
        if self.solo:
            yaw = float(np.degrees(np.arctan2(R[0, 2], R[2, 2])))
        self.R = R if self.solo else self._rot(yaw, pitch, roll); self.Rb = self._rot(body, 0, 0); self.Rn = self._rot((yaw + body) / 2, pitch * .3, roll * .4)
        self.yaw = yaw; self.ink = float(np.clip(1.35 / (2.6 * scale), 1, 2.3))      # small heads keep a line that can be seen
        if line:
            self.ink = float(line / (F.P.get('lw', 2.6) * scale))
        if self.solo and (abs(np.sin(np.radians(yaw))) > .03 or abs(self.R[1, 2]) > .03):      # square on (front or back) it is the flat tracing; anything else is a solid, turned
            __import__('flat2d').solid('a head turned or tipped in 3D: ' + str(getattr(F, 'who', '') or 'blocks_face'))
        self.nk = None
        if neck is not None:                                     # filled in between its rings
            if shake or self.turned:                             # the top of the neck goes with the jaw, or its corner shows beside the cheek; at the collar it stands still
                n_ = np.asarray(neck, float); q = n_.reshape(-1, 3); w = 1 - ss(q[:, 1], F.P['mouth_y'] + 10, max(F.y1 + 30, F.P['mouth_y'] + 60))
                o_ = q; q = q + (self._slid(q) - q) * w[:, None] * (1 if self.R[0, 0] > 0 else -1)
                if self.turned:                                  # a neck is round: turned, its far side stands as far out as it did
                    q[:, 0] = np.where(o_[:, 0] * self.turned > 0, self.turned * np.maximum(q[:, 0] * self.turned, o_[:, 0] * self.turned), q[:, 0])
                neck = q.reshape(n_.shape)
            v = np.concatenate([neck, neck[:, :1]], 1).astype(np.float32); step = .55 if scale > .4 else .8
            nr, nc = int(np.linalg.norm(np.diff(v, axis=0), axis=2).max(1).sum() / step) + 2, int(np.linalg.norm(np.diff(v, axis=1), axis=2).sum(1).max() / step) + 2
            a, b = np.meshgrid(np.linspace(0, v.shape[1] - 1, nc, dtype=np.float32), np.linspace(0, len(v) - 1, nr, dtype=np.float32))
            self.nk = cv2.remap(v, a, b, cv2.INTER_LINEAR).reshape(-1, 3); self.rings = neck
        if self.solo:                                            # just big enough for this head at this turn
            q = self.turn(F.C[F.solo][::23]); q = q if self.nk is None else np.vstack([q, self.nk[::9]]); m = 14 + 3 / scale; lo, hi = q[:, :2].min(0) - m, q[:, :2].max(0) + m; self.rear = self._behind() if self.turned and not self.three else []
            if self.three:                                       # room for all of his own drawing (cut at the box's edge, its outline was missing there)
                z = np.vstack([np.asarray(v, float) for v in (self.three['face'], *self.three['hair'], *self.three.get('rear', ()))]) * [self.turned, 1.]; z = (np.c_[z, np.zeros(len(z))] - PIVOT) @ self.R.T + PIVOT
                lo, hi = np.minimum(lo, z[:, :2].min(0) - m), np.maximum(hi, z[:, :2].max(0) + m)
            if self.rear:
                z = np.vstack([T[:, :2] for T, _ in self.rear]); lo, hi = np.minimum(lo, z.min(0) - m), np.maximum(hi, [z[:, 0].max() + m, hi[1]])
            hi[1] += 95 if F.P.get('beard', {}).get('kind') == 'long' else 0; j = self.ex.get('jaw', 0) * F.P.get('jaw_drop', 30)
            a = [PIVOT[i] - (np.ceil((PIVOT[i] - lo[i]) * scale) + snap[i] % 1) / scale for i in (0, 1)]      # whole picture dots
            self.box = (a[0], a[1], a[0] + np.ceil((hi[0] - a[0]) * scale + 1e-6) / scale, a[1] + np.ceil((hi[1] - a[1]) * scale + 1e-6) / scale)
        box = self.box
        self.W, self.H = int(round((box[2] - box[0]) * self.S)) if self.solo else int((box[2] - box[0]) * self.S), int(round((box[3] - box[1]) * self.S)) if self.solo else int((box[3] - box[1]) * self.S)

    @staticmethod
    def _rot(yaw, pitch, roll):
        a, b, c = np.radians([yaw, pitch, roll])
        Ry = np.array([[np.cos(a), 0, np.sin(a)], [0, 1, 0], [-np.sin(a), 0, np.cos(a)]])
        Rx = np.array([[1, 0, 0], [0, np.cos(b), np.sin(b)], [0, -np.sin(b), np.cos(b)]])
        Rz = np.array([[np.cos(c), -np.sin(c), 0], [np.sin(c), np.cos(c), 0], [0, 0, 1]])
        return Rz @ Rx @ Ry

    # the jaw drops: everything under the mouth line goes down
    def jaw(self, X):
        j = self.ex.get('jaw', 0) * self.P.get('jaw_drop', 30)
        if not j:
            return X
        ym = self.P['mouth_y']; X = X.copy()
        side = ss(np.abs(X[:, 0]), 15, 75)
        w = ss(X[:, 1], ym - 1, ym + 5 + 85 * side) * ss(X[:, 2], -100, -40)
        X[:, 1] += j * w
        return X

    def turn(self, X, R=None, hair=None):
        hair = self.hairline if hair is None else hair
        X = np.asarray(X, float)
        if R is None:
            X = self.jaw(X); R = self.R
            T = (self._slid(X) - PIVOT) @ R.T + PIVOT
            if self.hang is not None:                            # hair below the chin lies on the shoulders and turns with them, not with the head
                w = ss(X[:, 1], self.F.y1 + 4, self.F.y1 + 100) if hair is None else np.where(hair, ss(X[:, 1], 40, self.F.y1 + 110), 0)
                w = w[:, None]
                if w.any():
                    T = T * (1 - w) + ((X - PIVOT) @ self.hang.T + PIVOT) * w
            return T
        return (X - PIVOT) @ R.T + PIVOT

    def _slid(self, X):
        """A nod on a flat drawing: most in the middle of the face, less at its edge, the crown and the chin; the neck stays. A head shake is the same sideways, and its edge, hair and ears come along a little."""
        if not self.slide and not self.shake and not self.turned:
            return X
        if getattr(self, 'raw', False):                          # a point of his own three-quarter drawing is where it is
            return X
        X = np.array(X, float)
        if self.three and self.turned:                           # (_ln works back from the picture with the turn taken off: his shut mouth's line was thrown off his face whenever he nodded as well, 2 Jan)
            X[:, 0] = self._inward(X[:, 0], X[:, 1])
        elif self.turned:                                          # the face slides; what stands behind it (the hair over the ears, the back of the skull) goes where its own depth puts it at the same turn. Until 29 Dec it was slid like the face,
            t, g = np.radians(TURNED), np.maximum(ss(-X[:, 2], 78, 112), ss(-X[:, 1], 70, 130)) * (not self.F.knit)     # (and the crown, whose hair stands further forward than the brow) and the back of the head came out up to a tenth of its width short, with hair hanging down beside the far eye (Sam: "It's also the shape of the skull that seems slightly off")
            X[:, 0] = self._inward(X[:, 0], X[:, 1]) * (1 - g) + (X[:, 0] * np.cos(t) + self.turned * (X[:, 2] - PIVOT[2]) * np.sin(t)) * g
        x, y = X[:, 0].copy(), X[:, 1].copy()
        if self.slide:
            X[:, 1] = y + 2.0 * self.slide * (1 - .55 * ss(np.abs(x), 35, 125)) * (.45 + .55 * ss(y, self.F.y0, self.F.y0 + 110)) * (1 - .10 * ss(y, self.P['mouth_y'], self.F.y1))      # the chin goes with the mouth: at .35 it closed up and stretched under his lip as he nodded (Sam, 30 Dec: "chin movements")
        if self.shake:
            X[:, 0] = x + 2.0 * self.shake * (1 - SHAKE_EDGE * ss(self._from_middle(x, y), 30, 125)) * (.45 + .55 * ss(y, self.F.y0, self.F.y0 + 110))
        return X

    def _from_middle(self, x, y):
        """How far from the middle of the FACE, 125 at its edge. Turned in, the middle is not the middle of the head: counted from there, the eyes and nose were taken for the edge and a head shake
        moved them 5 dots (Christmas Preach shot 5, 25 Dec)."""
        if not self.tin:
            return np.abs(x)
        was, self.turned = self.turned, self.tin
        c, a, b = (self._inward(np.full(len(y), q), y) for q in (0., -125., 125.))
        self.turned = was
        return np.abs(x - c) / np.maximum(np.where(x > c, b - c, c - a), 25.) * 125

    def _nose_tip(self):
        """How low the tip of the nose is: where the face's own profile stands furthest out."""
        q = [(z, y) for y, z in self.P.get('profile', []) if -5 < y < self.P['mouth_y'] - 12]
        return max(q)[1] if q else .62 * self.P['mouth_y']

    def _at_this_turn(self):
        """What a face remembers of its turned self is for ONE angle: at another it is measured again. Kept, a face turning by degrees stayed at the first angle it was drawn at while its hair went on round (1 Jan)."""
        if getattr(self.F, '_angle', TURNED) != TURNED:
            self.F.__dict__.pop('_turned', None); self.F.__dict__.pop('_dome', None)
        self.F._angle = TURNED

    def _measured(self):
        """Where everything on the front drawing goes when the head is turned in, from this person's own measures: how far out it is (the front drawing) and how far forward (their face points and side
        drawing), all at one angle (Sam, 25 Dec: "It must be a measurement issue": set by eye, the eyes had gone 20 degrees round and the nose and chin 15). A flat slide all the same: along each row
        nothing changes places or goes behind, what would is pressed up to the far edge. (rows, u: share of the half width, x: + the way he faces, head units), kept with the face."""
        F = self.F
        self._at_this_turn()
        if not hasattr(F, '_turned'):
            from scipy.ndimage import gaussian_filter
            c, s_ = np.cos(np.radians(TURNED)), np.sin(np.radians(TURNED)); ys = np.arange(F.y0, F.y1 + 1, 4.); u = np.linspace(-1, 1, 161); hw = np.maximum(F.hw(ys), 24.)[:, None]; h = float(hw.max())
            w = np.maximum(hw, h * np.where(ys < 20, .92, .60)[:, None]); w = gaussian_filter(w, (3, 0), mode='nearest')      # (hair stands out past the skull at the crown and beside the chin: it goes with it, no kink where the skull ends)
            X = u[None] * w; Z = F.Z(np.clip(X, -.96 * hw, .96 * hw).ravel(), np.repeat(ys, len(u))).reshape(X.shape); Z = np.maximum(Z, -96.); q = X * c + (Z - PIVOT[2]) * s_
            lobe = self.P['ear']['y'] + max(p[1] for p in self.P['ear']['shape']) if 'ear' in self.P else 60.
            q -= self._past_cheek() * s_ * ss(-X / hw, .55, 1.) * (1 - ss(ys, lobe - 30, lobe + 25) * (not F.knit))[:, None]      # the near cheek runs on back to the ear; under the lobe the jaw goes straight down to the chin, as the person's own does (run back all the way down, a narrow jaw came out square and 14 in 100 too wide: Sam, 29 Dec, "something is still off")
            m = len(u) // 2; least = .05 * np.abs(np.diff(X, axis=1))      # (.14 pushed the far cheek out a tenth past where it is)
            for k in range(m + 1, len(u)):
                q[:, k] = np.maximum(q[:, k], q[:, k - 1] + least[:, k - 1])
            for k in range(m - 1, -1, -1):
                q[:, k] = np.minimum(q[:, k], q[:, k + 1] - least[:, k])
            F._turned = ys, u, w[:, 0], gaussian_filter(q, (2.2, 1.2), mode='nearest')
        return F._turned

    def _past_cheek(self):
        """How far behind the edge of the front drawing the ear stands."""
        return max(0., -88. - self.P['ear']['z']) if 'ear' in self.P else 20.

    def _inward(self, x, y):
        """A head turned a little towards us is the front drawing slid the way he faces, each part as far as it is measured to go (_measured). Hair and ears beyond the face follow its edge."""
        if self.three and self.turned:                           # measured on a photo of this person: where each place across the front drawing is at each height (`at`)
            d = self.turned; x, y = np.broadcast_arrays(np.asarray(x, float) * d, np.asarray(y, float)); k = self.three['at']; X_ = np.asarray(k['x'], float); rows = sorted(v for v in k if v != 'x')
            V = np.stack([np.interp(x, X_, k[v]) + np.minimum(x - X_[0], 0) * .5 + np.maximum(x - X_[-1], 0) * .5 for v in rows]); i = np.interp(y, rows, np.arange(len(rows))); a = np.minimum(i.astype(int), len(rows) - 2); f = i - a
            return d * (np.take_along_axis(V, a[None], 0)[0] * (1 - f) + np.take_along_axis(V, a[None] + 1, 0)[0] * f)
        ys, u, w, q = self._measured(); d = self.turned; x, y = np.broadcast_arrays(np.asarray(x, float) * d, np.asarray(y, float))
        i = np.clip((y - ys[0]) / 4., 0, len(ys) - 1.001); a = i.astype(int); f = i - a; hw = w[a] * (1 - f) + w[a + 1] * f
        v = np.clip(x / hw, -1, 1); k = (v + 1) * (len(u) - 1) / 2; b = np.minimum(k.astype(int), len(u) - 2); g = k - b
        at = lambda a_: q[a_, b] * (1 - g) + q[a_, b + 1] * g    # noqa: E731
        past = x - v * hw
        return d * (at(a) * (1 - f) + at(a + 1) * f + past * np.where(past > 0, .45 if not self._locks() else .8, 1.))

    def _outward(self, x, y):
        """_inward undone, for a few points."""
        t = np.linspace(-1.3, 1.3, 521) * float(self._measured()[2].max())
        return np.array([np.interp(p * self.turned, self._inward(t * self.turned, np.full(len(t), q)) * self.turned, t) * self.turned for p, q in zip(np.ravel(x), np.ravel(y))])

    def _locks(self):
        """Does the hair hang beside the face, below the ears?"""
        return any(not h.get('behind') and max(q[1] for q in h['front']) > 90 for h in self.P.get('hair', []))

    def _nose_w(self):
        return max([abs(q[0]) for n in self.P['nose']['lines'] for q in n['p']] or [22.])

    def _front_crown(self):
        """The top of the hair as the front drawing has it, without a bun standing up behind: turned in, that is drawn from the side drawing."""
        q = [min(p[1] for p in h['front']) for h in self.P.get('hair', []) if not h.get('behind')]
        return min(q) - 2 if q and any(h.get('behind') for h in self.P['hair']) else -9e3

    def _near_ear(self, a, b):
        """Where a point of the ear on our side lands in the picture, turned in: a back from its front edge, b down from its middle, as the person's own `ear` shape has them. The ear is drawn flat, its own whole shape
        seen a little from the front, standing EAR_IN inside the edge of the head, so that the hair shows behind it. (Its points used to be slid with the cheek, which pulled them into a pointed leaf stuck on the
        edge of the face: Sam, 29 Dec, "looks very weird".)"""
        e = self.P['ear']; sg, al, t = -self.turned, np.radians(e.get('flare', 32)), np.radians(TURNED); a, b = np.broadcast_arrays(np.asarray(a, float), np.asarray(b, float))
        if self.three:
            x0, y0, kx, ky = self.three['ear']; return (np.stack([self.turned * (x0 - a * kx - .10 * b), y0 + b * ky, np.full(a.shape, -40.)], -1) - PIVOT) @ self.R.T + PIVOT
        o = self._slid(np.array([[sg * float(self.F.hw(e['y'])), float(e['y']), -60.]]))[0]
        x = o[0] + sg * (a * .88 * np.sin(min(al + t, np.pi / 2)) - EAR_IN - .10 * b)
        return (np.stack([x, o[1] + b, np.full(x.shape, -40.)], -1) - PIVOT) @ self.R.T + PIVOT

    def _own_three(self):
        """A head turned towards us as THIS person is, not as anybody would be (Sam, 2 Jan, Trump: "our current 3/4 kit doesn't adapt to the individual"). Until then every turned head was the front drawing slid by one rule,
        so what changes shape as a head turns (hair that leans out over the brow, the temple it bares, the far side going out of sight, a heavy jaw) could not. `three` in a person's trace, drawn facing the right, head units,
        measured on a three-quarter photo: face, hair [outlines], ear (front edge x, middle y, how wide, how tall), at (where the front drawing's places go, by height: the eyes, brows, nose and mouths all act on it), and its own
        patches, strands and lines. Laid on in the same colours, line and paper."""
        W, h, r = self.three, self.N.shape, RES; N = np.zeros(h, np.uint8)
        dots = lambda q: [np.round((((np.c_[np.asarray(q, float)[:, 0] * self.turned, np.asarray(q, float)[:, 1], np.zeros(len(q))] - PIVOT) @ self.R.T + PIVOT)[:, :2] - [self.box[0], self.box[1]]) * r * 16).astype(np.int32)]      # noqa: E731

        def lay(q, i, smoothed=True):
            m = np.zeros(h, np.uint8); cv2.fillPoly(m, dots(smooth(q, 260, True) if smoothed else q), 1, cv2.LINE_8, 4); N[m > 0] = i
        if self.nk is not None:
            q = np.round((self.nk[:, :2] - [self.box[0], self.box[1]]) * r).astype(int); q = q[(q >= 0).all(1) & (q[:, 0] < h[1]) & (q[:, 1] < h[0])]; m = np.zeros(h, np.uint8); m[q[:, 1], q[:, 0]] = 1
            N[cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)) > 0] = NECK
        if W.get('neck'):                                        # the back of his neck, from the nape down into the collar
            lay(W['neck'], NECK, False)
        for q in W.get('rear', ()):
            lay(q, HAIR)
        lay(W['face'], SKIN)
        for q in W['hair']:
            lay(q, HAIR)
        e = smooth(self.P['ear']['shape'], 160, True); m = np.zeros(h, np.uint8); T = self._near_ear(e[:, 0], e[:, 1])
        cv2.fillPoly(m, [np.round((T[:, :2] - [self.box[0], self.box[1]]) * r * 16).astype(np.int32)], 1, cv2.LINE_8, 4); N[m > 0] = EARL if self.turned > 0 else EARR
        self.N = N; self.D = np.full(h, -9999., np.float32); self.midface = np.zeros(h, bool)

    def _own_hair(self, hair, face):
        """The patches, strands and lines of his own three-quarter drawing."""
        self.raw = True
        put = lambda q, n, shut=False: (lambda v: np.c_[v * [self.turned, 1.], np.zeros(len(v))])(smooth(q, n, shut))      # noqa: E731
        for s in self.three.get('patches', ()):
            self.poly(put(s['p'], 120, True), s['c'], hair)
        for s in self.three.get('strands', ()):
            self.stroke(put(s['p'], 60), s.get('w', 1.7), s.get('c', self.P['col']['strand']), clip=hair, a=s.get('a', 1), seen=False)
        for s in rustic.swept(self.F) if rustic.ON[0] else ():      # the pencil every other head has, along the way the hair is swept
            self.stroke(put(s['p'], 30), s['w'], rustic.tone(self.P['col']['hair']), clip=hair, a=s['a'], seen=False)
        for s in self.three.get('lines', ()):
            self.stroke(put(s['p'], 40), s.get('w', 1.6), s.get('c', self.P['col'].get('line', INK)), s.get('ends', (.2, .2)), clip=face, seen=False)
        self.raw = False

    def _ear_on(self):
        """Turned in: the near ear laid on the side of the head, and the jaw run up to its lobe (behind the lobe is hair and neck, never cheek)."""
        if 'ear' not in self.P or not self.turned or self._locks() or self.F.knit:
            return
        r, e, sg = RES, self.P['ear'], -self.turned; q = smooth(e['shape'], 160, True); lo = float(q[:, 1].max()); la = float(q[q[:, 1] > lo - 6][:, 0].mean())
        dots = lambda T: [np.round((T[:, :2] - [self.box[0], self.box[1]]) * r * 16).astype(np.int32)]    # noqa: E731
        ys = np.linspace(lo - 40, lo + JAW_RUN, 30); y = e['y'] + ys; hw = self.F.hw(y)
        edge = self._slid(np.c_[sg * hw, y, np.full(len(y), -60.)]); edge = (edge - PIVOT) @ self.R.T + PIVOT
        lobe = self._near_ear(np.full(len(ys), la), ys); w = ss(ys, lo - 6, lo + JAW_RUN)[:, None]; jaw = lobe * (1 - w) + edge * w      # from the lobe down into the jaw's own line
        cut = np.zeros(self.N.shape, np.uint8); cv2.fillPoly(cut, dots(np.vstack([jaw, edge[::-1] + [sg * 60, 0, 0]])), 1, cv2.LINE_8, 4)
        m = (cut > 0) & np.isin(self.N, (SKIN, BEARD)); self.N[m] = 0; self.D[m] = -200
        self.near_ear = np.zeros(self.N.shape, np.uint8); cv2.fillPoly(self.near_ear, dots(self._near_ear(q[:, 0], q[:, 1])), 1, cv2.LINE_8, 4)

    def _ear_over(self):
        m = getattr(self, 'near_ear', None)
        if m is not None:
            self.N[m > 0] = EARL if self.turned > 0 else EARR; self.D[m > 0] = 200; self.near_ear = None
            j, k = np.nonzero(m); lo = j.max(); r = RES; at = k[j > lo - 5 * r].mean(); X = np.arange(self.N.shape[1])[None]; Y = np.arange(self.N.shape[0])[:, None]      # the lobe runs into the cheek: no notch of hair shut in between them
            f = np.flatnonzero(np.isin(self.N[min(int(lo + 30 * r), len(self.N) - 1)], (SKIN, BEARD))); f = (f.min() if self.turned > 0 else f.max()) if len(f) else at
            q = (self.N == HAIR) & (Y > lo - 22 * r) & (Y < lo + 30 * r) & ((X - at - (f - at) * np.clip((Y - lo) / (30 * r), 0, 1)) * self.turned > 0); e = self.N[(cv2.dilate(q.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) & np.isin(self.N, (SKIN, BEARD))]
            if len(e):
                self.N[q] = np.bincount(e).argmax(); self.D[q] = -90

    def _ear_front(self):
        """The stretch down the front of the near ear with no line, between where the rim curls in and the lobe: there the ear grows out of the cheek."""
        e = self.P['ear']; q = smooth(e['shape'], 160, True); lo, hi = q.min(0), q.max(0); h = hi[1] - lo[1]
        q = q[(q[:, 0] < lo[0] + .28 * (hi[0] - lo[0])) & (q[:, 1] > lo[1] + .30 * h) & (q[:, 1] < lo[1] + .86 * h)]
        return q[np.argsort(q[:, 1])]

    def _behind(self):
        """The side drawing's back half as outlines about the pivot: [(points, what it is)]."""
        import blocks_side as SD
        if self.F.knit or SD.can(self.F):
            return []
        d = SD.Draw(self.F, self.turned, 0., {}, 1., 1.); t = np.radians(TURNED)
        a = max([float(self.F.hw(np.arange(self.F.y0 + 30, 90., 5.)).max())] + [abs(float(q[0])) for h in self.P.get('hair', []) if not h.get('behind') for q in h['front']])
        side = np.vstack([np.asarray(q, float)[:, :2] for q in [d.skull] + [q for _, q, _ in d.hair]]); lo, hi = side[:, 0].min(), side[:, 0].max()
        k = (np.hypot(a * np.cos(t), (hi - lo) / 2 * np.sin(t)) - ((lo + hi) / 2 - PIVOT[2]) * np.sin(t)) / max(60., PIVOT[2] - lo)      # an oval as wide as from the front and as deep as from the side, turned: how far back it reaches
        bald = np.asarray(d.skull, float)[:, :2]; bald = bald[bald[:, 1] < 100]
        return [((np.c_[self.turned * (np.minimum(q[:, 0], -78.) + 90) * k, q[:, 1] + .9 * self.slide, np.full(len(q), -140.)] - PIVOT) @ self.R.T + PIVOT, i) for q, i in ([(np.asarray(d.hair[0][1], float)[:, :2] if d.hair else bald, HAIR if d.hair else SKIN)]) + [(np.asarray(q, float)[:, :2], HAIR) for _, q, _ in d.hair[1:] + [h for h in d.tail if not h[0].get('top')]]]

    def _crown(self, on):
        """The top of the head as round as this person's own front drawing has it, over what is drawn so far (on): row by row, as wide beside the width at the brow as it is there."""
        F = self.F; C, I = F.C[F.solo], F.I[F.solo]; top = -40.
        self._at_this_turn()
        if not hasattr(F, '_dome'):
            C = C[np.isin(I, (SKIN, HAIR)) & (C[:, 1] > self._front_crown()) & (C[:, 1] < top + 6)]; ys = np.arange(np.floor(C[:, 1].min()), top + 6, 3.)
            k = np.clip(((C[:, 1] - ys[0]) / 3).astype(int), 0, len(ys) - 1); lo, hi = np.zeros(len(ys)), np.zeros(len(ys)); np.minimum.at(lo, k, C[:, 0]); np.maximum.at(hi, k, C[:, 0])
            lo, hi = lo / lo[-3], hi / hi[-3]; g = np.exp(-.5 * (np.arange(-3, 4) / 1.4) ** 2); g /= g.sum(); f = lambda v: np.convolve(np.pad(v, 3, mode='edge'), g, 'valid')    # noqa: E731
            F._dome = np.r_[ys[0] - 3.5, ys[0] - 2.5, ys], np.r_[.12 * lo[0], .55 * lo[0], f(lo)], np.r_[.12 * hi[0], .55 * hi[0], f(hi)]
            import blocks_side as SD
            d = SD.Draw(F, 1., 0., {}, 1., 1.); q = np.vstack([np.asarray(p, float)[:, :2] for p in [d.skull] + [p for _, p, _ in d.hair]]); mid = []
            for v in F._dome[0]:                                 # and its middle stands as far forward at each height as the side drawing has it
                z = q[np.abs(q[:, 1] - max(v, q[:, 1].min() + 8)) < 14, 0]; mid.append((z.min() + z.max()) / 2 if len(z) > 1 else np.nan)
            mid = np.array(mid); ok = np.isfinite(mid); mid = np.interp(F._dome[0], F._dome[0][ok], mid[ok]) if ok.any() else np.zeros(len(mid)); F._dome += ((mid - mid[-1]) * np.sin(np.radians(TURNED)),)
        ys, lo, hi, fwd = F._dome; r = RES; fwd = fwd * self.turned * r; row = int((top - self.box[1]) * r); x = np.flatnonzero(on[min(row, len(on) - 1)]); q = np.zeros(on.shape, np.uint8)
        if not len(x):
            return q > 0
        a, b = x[0], x[-1] + 1; m = (a + b) / 2; t = np.stack([(np.r_[ys, ys[::-1]] + .9 * self.slide - self.box[1]) * r], 1)      # (it goes down in a nod with the rest of the skull, as in _behind: left up there, its top was cut off flat by the edge of the head's own picture, 1 Jan)
        e = np.r_[m + fwd + (a - m) * lo, (m + fwd + (b - m) * hi)[::-1]]; cv2.fillPoly(q, [np.round(np.c_[e, t] * 16).astype(np.int32)], 1, cv2.LINE_8, 4)
        return q > 0

    def _backhead(self):
        """Turned in, what is behind the near ear comes into sight: the back half of the person's own SIDE drawing, drawn narrower and laid behind the face, so hair, bun and ponytail are the same ones."""
        r = RES
        if 'ear' in self.P and self.rear:                        # a beard ends at the ear on our side; behind it is the back of the head
            e = self.P['ear']; x = float(self._inward(np.array([-self.turned * float(self.F.hw(e['y']))]), np.array([float(e['y'])]))[0]) * self.turned
            X = (np.arange(self.N.shape[1]) / r + self.box[0])[None] - PIVOT[0]; Y = (np.arange(self.N.shape[0]) / r + self.box[1])[:, None] - PIVOT[1]
            m = ((X * self.R[0, 0] + Y * self.R[1, 0]) * self.turned < x + 3) & (Y < e['y'] + 34 - PIVOT[1]); self.N[m & (self.N == BEARD)] = 0
            self.past = 1 - cv2.resize(m.astype(np.float32), (self.W, self.H), interpolation=cv2.INTER_LINEAR)
        for n, (T, i) in enumerate(self.rear):
            m = np.zeros(self.N.shape, np.uint8); cv2.fillPoly(m, [np.round((T[:, :2] - [self.box[0], self.box[1]]) * r * 16).astype(np.int32)], 1, cv2.LINE_8, 4)
            if not n:                                            # crown, back and nape run into one another in one easy curve
                on = np.isin(self.N, (HAIR, HAIRIN, SKIN)) | (m > 0); q = cv2.copyMakeBorder(on.astype(np.uint8), 80, 80, 80, 80, cv2.BORDER_CONSTANT, value=0)
                q = self._crown(q[80:-80, 80:-80] > 0)
                yy = np.arange(self.N.shape[0])[:, None] / r + self.box[1] < -40; m = (m > 0) | (q & yy & (self.N == 0))
            if not n:
                yy = np.arange(self.N.shape[0])[:, None] / r + self.box[1] < (-20 if i == HAIR else 95); m = m * yy      # (lower down the hair behind the ear is there already, where its own depth puts it)
            on = (m > 0) & np.isin(self.N, (0, SKIN, NECK) if i == HAIR and not self._locks() else (0,))      # hair that hangs beside the face is there already: its back lies behind the neck, not over it as a black slab
            on &= ~((self.N == SKIN) & (self.D > -100)); self.N[on] = i; m = (m > 0) & (self.N == i); self.D[m] = np.maximum(self.D[m], -140)
            if not n and i == HAIR and self._locks():             # hair hanging beside the face is one curtain: no slit where the front drawing's strand and the back of the hair part
                w = int(15 * r) | 1; q = np.pad((self.N == HAIR).astype(np.uint8), w); q = cv2.morphologyEx(q, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (w, w)))[w:-w, w:-w]
                X = (np.arange(self.N.shape[1]) / r + self.box[0])[None] * self.turned; Y = (np.arange(self.N.shape[0]) / r + self.box[1])[:, None]
                q = (q > 0) & (self.N != HAIR) & (X < -70) & (Y > 20); self.N[q] = HAIR; self.D[q] = -90
            if not n and not self._locks() and 'ear' in self.P:      # behind the ear the back of the hair runs down to the nape in one easy line (it stepped in and out again there)
                X = (np.arange(self.N.shape[1]) / r + self.box[0])[None] * self.turned; Y = (np.arange(self.N.shape[0]) / r + self.box[1])[:, None]
                j, k = np.nonzero((self.N == i) & (X < -60) & (Y > -70) & (Y < (150 if i == HAIR else 90)) & ((i == HAIR) | (self.D < -100)))
                if len(j) > 9:
                    q = np.zeros(self.N.shape, np.uint8); cv2.fillConvexPoly(q, cv2.convexHull(np.c_[k, j].astype(np.int32)), 1); q = (q > 0) & (self.N == 0); self.N[q] = i; self.D[q] = -140

        if 'ear' in self.P and not self.F.knit:                  # on our side nothing is left open between the neck and the jaw, and no scrap of cheek is shut in between beard and hair
            N = self.N if self.turned > 0 else self.N[:, ::-1]; mid = int((0 - self.box[0]) * r) if self.turned > 0 else N.shape[1] - int((0 - self.box[0]) * r)
            q = (N[:, :mid] == 0) & (np.maximum.accumulate(N[:, :mid] == NECK, 1)); N[:, :mid][q] = NECK
            for ids in ((SKIN,), (0, NECK, EARL, EARR)) if self._locks() else ((SKIN,), (NECK,)):
                k, lab, st, _ = cv2.connectedComponentsWithStats(np.isin(self.N, ids).astype(np.uint8), connectivity=4)
                for j in np.flatnonzero(st[:, 4] < 500):
                    if not j:
                        continue
                    q = lab == j; e = self.N[(cv2.dilate(q.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) & ~q]; e = e[np.isin(e, (HAIR, BEARD, SKIN))]
                    if len(e):
                        self.N[q] = np.bincount(e).argmax()
            self._neck_up(mid)

    def _neck_up(self, mid, slope=.12):
        """Turned in, the neck on our side runs up under the jaw in one line and ends there. It flared out along the jaw in a thin sliver whose round end stood past the face, a nub below the ear on everyone (30 Dec)."""
        N = self.N if self.turned > 0 else self.N[:, ::-1]
        m = N[:, :mid] == NECK; rows = np.flatnonzero(m.any(1))
        if len(rows) < 9:
            return
        e = m[rows].argmax(1).astype(float); n = max(3, int(9 * RES))                          # how far out it reaches on each row
        flat = np.flatnonzero((e[n:] - e[:-n] <= .30 * n) & (np.arange(len(e) - n) > n))          # the first place down it where the flare is over: from there down the neck keeps its whole width
        if not len(flat):
            return
        w = int(flat[0])
        for y, x in zip(rows[:w], e[:w]):
            to = int(e[w] - slope * (rows[w] - y))
            if x < to:
                q = np.flatnonzero(m[y, :to]); N[y, q] = HAIR if x > 0 and N[y, int(x) - 1] == HAIR else 0      # hair behind it is seen where the sliver was

    def px(self, X):
        return (X[:, :2] - [self.box[0], self.box[1]]) * self.S

    # -- what hides what
    def _turned(self, C, jaw, hair):
        """turn() for one batch of a head joined to a body: only the points the jaw or the shoulders really move are worked out twice."""
        X = C.astype(float)
        if self.ex.get('jaw', 0) * self.P.get('jaw_drop', 30) and len(jaw):
            X[jaw] = self.jaw(X[jaw])
        T = (self._slid(X) - PIVOT) @ self.R.T + PIVOT
        if self.hang is not None and len(hair):
            q = X[hair]; w = ss(q[:, 1], 40, self.F.y1 + 110); on = w > 0
            if on.any():
                hair, q, w = hair[on], q[on], w[on][:, None]
                T[hair] = T[hair] * (1 - w) + ((q - PIVOT) @ self.hang.T + PIVOT) * w
        return T.astype(np.float32)

    def _nearest(self, T, I, mid_, D, N, mid, w, h):
        """Lay a batch of points into the raster: the nearest to us wins, and of two just as near the later one."""
        ix = np.floor((T[:, 0] - self.box[0]) * RES).astype(np.int32); iy = np.floor((T[:, 1] - self.box[1]) * RES).astype(np.int32)
        ok = np.flatnonzero((ix >= 0) & (iy >= 0) & (ix < w) & (iy < h))
        at = (iy[ok] * w + ix[ok]).astype(np.intp); z = T[ok, 2]
        far = z >= D[at]; at, z, ok = at[far], z[far], ok[far]     # already hidden by an earlier batch
        np.maximum.at(D, at, z)
        win = z == D[at]; at, ok = at[win], ok[win]
        N[at] = I[ok]; mid[at] = mid_[ok]

    def solids(self):
        F = self.F; r = RES
        w, h = int((self.box[2] - self.box[0]) * r), int((self.box[3] - self.box[1]) * r)
        D = np.full(w * h, -9999, np.float32); N = np.zeros(w * h, np.uint8); mid = np.zeros(w * h, np.uint8)
        if self.solo:
            far = {1.: EARR, -1.: EARL}.get(self.turned)
            for a, C_, I_, mid_, jaw_, hair_ in F.batches():
                if far and (I_ == far).any():                    # turned in, the far ear is behind the face
                    C_ = C_.copy(); C_[I_ == far] = [0, 0, -300]      # (squeezed up to the edge it left specks at the temple)
                if self.turned and self._front_crown() > -9e3 and not any(h.get('top') for h in self.P['hair']):      # (a bun tied on the crown turns with the front drawing it belongs to)
                    C_ = C_.copy(); q = ((C_[:, 1] < self._front_crown()) | (C_[:, 1] < self._front_crown() + 50) & (C_[:, 2] < -165) & (np.abs(C_[:, 0]) < 50)) & (I_ == HAIR); C_[q] = [0, 0, -300]
                if far and self._locks():                        # long hair lies over it, as from the front
                    C_ = C_.copy(); e = I_ == EARL + EARR - far; C_[e] = [0, 0, -300]
                elif far and (I_ == EARL + EARR - far).any():      # and the near one is laid on flat afterwards (_ear_on)
                    C_ = C_.copy(); e = I_ == EARL + EARR - far; C_[e] = [0, 0, -300]
                self._nearest(self._turned(C_, jaw_, hair_), I_, mid_, D, N, mid, w, h)
            if self.nk is not None:
                for a in range(0, len(self.nk), BATCH):
                    q = self.nk[a:a + BATCH]; self._nearest(q, np.full(len(q), HAIR if F.knit else NECK, np.uint8), np.zeros(len(q), np.uint8), D, N, mid, w, h)
        else:
            T = np.empty((len(F.C), 3), np.float32)
            for grp, R in (((SKIN, BEARD, HAIR, HAIRIN, EARL, EARR), None), ((NECK,), self.Rn), ((CLOTH,), self.Rb)):
                m = np.isin(F.I, grp)
                T[m] = self.turn(F.C[m], R)
            self._nearest(T, F.I, F.mid, D, N, mid, w, h)
        self.midface = cv2.dilate(mid.reshape(h, w), np.ones((3, 3), np.uint8)) > 0
        D, N = D.reshape(h, w), N.reshape(h, w)
        full = cv2.copyMakeBorder(D, 3, 3, 3, 3, cv2.BORDER_REPLICATE)
        el = np.ones((5, 5), np.uint8)
        clo = cv2.morphologyEx(full, cv2.MORPH_CLOSE, el)[3:-3, 3:-3]     # gaps between points: a pit under 5 pixels wide
        hy, hx = np.nonzero(clo - D > 3.5)
        best, who = np.full(len(hy), -9998, np.float32), np.zeros(len(hy), np.uint8)
        for dy in (-2, -1, 0, 1, 2):
            for dx in (-2, -1, 0, 1, 2):
                q, x = np.clip(hy + dy, 0, h - 1), np.clip(hx + dx, 0, w - 1)
                b = D[q, x]; m = (b > best) & (b < clo[hy, hx] + 12); best[m] = b[m]; who[m] = N[q, x][m]
        g = who > 0
        N[hy[g], hx[g]] = who[g]; D[hy[g], hx[g]] = np.minimum(clo[hy, hx], best)[g]
        N = cv2.medianBlur(N, 3)
        N0, big = N.copy(), None                               # specks left where two pieces lie close go to their surroundings
        for i in range(0, CLOTH + 1):
            on = (N == i).astype(np.uint8); bx, by, bw, bh = cv2.boundingRect(on)
            if not bw:
                continue
            on = on[by:by + bh, bx:bx + bw]; n_, lab, st, _ = cv2.connectedComponentsWithStats(on, connectivity=4)
            small = np.flatnonzero(st[:, 4] < (60 if i in (EARL, EARR) else 500 if i in (HAIR, HAIRIN) else 900 if self.hs and i == SKIN else 150)); small = small[small > 0]
            if len(small):
                big = cv2.medianBlur(N0, 13) if big is None else big
                m = np.zeros(n_, bool); m[small] = True; m = m[lab]; c_ = slice(by, by + bh), slice(bx, bx + bw); N[c_][m] = big[c_][m]
        if self.hs:                                              # a speck of skin shut in by hair is hair
            n_, lab, st, _ = cv2.connectedComponentsWithStats((N == SKIN).astype(np.uint8), connectivity=4)
            for j in np.flatnonzero(st[:, 4] < 900):
                m = lab == j; rim = (cv2.dilate(m.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0) & ~m
                if j and (N[rim] == HAIR).mean() > .6:
                    N[m] = HAIR
        if self.hs and self.solo and self.nk is not None and not F.knit:       # behind the ear the head IS the neck: no patch of its own, no gap between
            n_, lab, st, ce = cv2.connectedComponentsWithStats((N == SKIN).astype(np.uint8), connectivity=4); back = self.P['ear']['z'] - 4 if 'ear' in self.P else -100
            for j in range(1, n_):
                m = lab == j; yy, xx = np.nonzero(m); q = np.array([xx.mean() / r + self.box[0], yy.mean() / r + self.box[1], float(np.median(D[m]))])
                if ((q - PIVOT) @ self.R + PIVOT)[2] < back:
                    rim = (cv2.dilate(m.astype(np.uint8), el) > 0) & ~m
                    N[m] = HAIR if not (N[rim] == NECK).any() and st[j, 4] < 1500 and (N[rim] == HAIR).any() and not (N[cv2.dilate(m.astype(np.uint8), np.ones((3, 31), np.uint8)) > 0] == 0).any() else NECK
            n_, lab, st, _ = cv2.connectedComponentsWithStats((N == 0).astype(np.uint8), connectivity=4)
            for j in range(1, n_):
                if st[j, 4] < 1500 and st[j, 0] > 0 and st[j, 1] > 0 and st[j, 0] + st[j, 2] < w and st[j, 1] + st[j, 3] < h:
                    m = lab == j; rim = (cv2.dilate(m.astype(np.uint8), el) > 0) & ~m; N[m] = NECK; D[m] = np.median(D[rim])
        for i in (HAIR, HAIRIN):
            n_, lab, st, _ = cv2.connectedComponentsWithStats((N == i).astype(np.uint8), connectivity=8)
            small = np.flatnonzero(st[:, 4] < 500); small = small[small > 0]
            if len(small):
                m = np.isin(lab, small); N[m] = cv2.medianBlur(np.where(m, 0, N).astype(np.uint8), 31)[m]
        hm = (N == HAIR).astype(np.uint8); hs = (N == HAIR) | (N == SKIN)          # no slits or slivers along the hairline
        disc = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))
        c_ = cv2.morphologyEx(cv2.morphologyEx(hm, cv2.MORPH_CLOSE, disc), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
        touch = cv2.dilate((N == SKIN).astype(np.uint8), disc) > 0
        N[hs & touch] = np.where(c_[hs & touch] > 0, HAIR, SKIN)
        if self.solo and not hang_long(F) and not F.knit:         # the hair at the nape is one curve, with no nick where its two pieces meet
            yy = (np.arange(h) / r + self.box[1])[:, None] > 25; c_ = cv2.morphologyEx((N == HAIR).astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (37, 37))) > 0
            m = (N == 0) & c_ & yy; N[m] = HAIR; D[m] = cv2.dilate(D, np.ones((25, 25), np.uint8))[m] if m.any() else 0
        g = lambda m: cv2.GaussianBlur(m.astype(np.float32), (0, 0), 2.2)
        for a_, b_ in ((HAIR, SKIN), (HAIR, BEARD), (BEARD, SKIN), (HAIR, NECK), (HAIR, EARL), (HAIR, EARR)):
            both = (N == a_) | (N == b_)
            if (N == a_).any() and (N == b_).any():
                k = g(N == a_) - g(N == b_); near = both & (cv2.dilate((N == a_).astype(np.uint8), el) > 0) & (cv2.dilate((N == b_).astype(np.uint8), el) > 0)
                N[near] = np.where(k[near] > 0, a_, b_)
        if self.solo and self.hs and self.nk is not None and not F.knit:          # the jaw is one curve down to the chin, with no nick where front meets side
            for f_ in (SKIN, BEARD):
                a, b = N == f_, N == NECK; e_ = np.ones((13, 13), np.uint8)
                if a.any() and b.any():
                    k = cv2.GaussianBlur(a.astype(np.float32), (0, 0), 5) - cv2.GaussianBlur(b.astype(np.float32), (0, 0), 5)
                    near = (a | b) & (cv2.dilate(a.astype(np.uint8), e_) > 0) & (cv2.dilate(b.astype(np.uint8), e_) > 0) & (cv2.dilate((~(a | b)).astype(np.uint8), e_) == 0)
                    N[near] = np.where(k[near] > 0, f_, NECK)
        if self.hs and self.solo and not F.knit:                 # seen from above, the crown is all hair: no scrap of scalp or hole shut in by it
            n_, lab, st, _ = cv2.connectedComponentsWithStats((N != HAIR).astype(np.uint8), connectivity=4)
            for j in range(1, n_):
                x_, y_, w_, h_, sz = st[j]
                if sz < 2500 and x_ > 0 and y_ > 0 and x_ + w_ < w and y_ + h_ < h:
                    m = lab == j; N[m] = HAIR; D[m] = np.maximum(D[m], np.median(D[(cv2.dilate(m.astype(np.uint8), el) > 0) & ~m]))
        if self.ex.get('jaw', 0) > .05 and self.R[2, 2] > 0:     # (never from behind: the mouth came out on the back of the head) the stretch the dropped jaw opens is mouth, not a hole
            ym, w_ = self.P['mouth_y'], .75 * abs(self.P['mouth']['ot'][-1][0]); x_ = np.linspace(-w_, w_, 24)
            q = np.vstack([F.on_skin(np.c_[x_, 0 * x_ + ym - 6]), F.on_skin(np.c_[x_[::-1], 0 * x_ + ym + 10])])
            t_ = self.turn(q); m = np.zeros(N.shape, np.uint8)
            cv2.fillPoly(m, [np.round((t_[:, :2] - [self.box[0], self.box[1]]) * r).astype(np.int32)], 1)
            m = (m > 0) & (cv2.erode(((N == SKIN) | (N == BEARD)).astype(np.uint8), np.ones((1, 1), np.uint8)) == 0) & (N != HAIR)
            N[m] = BEARD if 'beard' in self.P and 'foot' not in self.P['beard'] else SKIN; D[m] = t_[:, 2].mean()
        self.D, self.N = D, N

    def field(self, mask, sig=1.5):
        f = cv2.GaussianBlur(mask.astype(np.float32), (0, 0), sig * (1.8 if self.hs else 1))      # the house outline is one smooth pen line
        return cv2.resize(f, (self.W, self.H), interpolation=cv2.INTER_CUBIC)

    def mask(self, ids, sig=1.2):
        f = self.field(np.isin(self.N, ids), sig)
        return np.clip((f - .5) * 6 + .5, 0, 1)

    def edge(self, f, lw):
        """The ink line round a field: a little heavier underneath and to the right, as a hand draws it."""
        gx, gy = cv2.Sobel(f, 5, 1, 0) / 8, cv2.Sobel(f, 5, 0, 1) / 8
        g = np.hypot(gx, gy) + 1e-5
        d = np.abs(f - .5) / g
        lw = lw * self.ink * self.S * (1 - (.22 if not self.hs else 0) * (gx + gy) / g)
        return np.clip(lw / 2 - d + .5, 0, 1) * (g > 2e-3), np.clip((f - .5) / g + .5, 0, 1) * (f > .02)

    def paint(self, a, col, at=None):
        if at is not None:
            y0, y1, x0, x1 = at
            im = self.im[y0:y1, x0:x1]
        else:
            ys, xs = np.flatnonzero(a.any(1)), np.flatnonzero(a.any(0))      # only where there is paint
            if not len(ys):
                return
            c_ = slice(ys[0], ys[-1] + 1), slice(xs[0], xs[-1] + 1); im, a = self.im[c_], a[c_]
        a = a[..., None]
        im[..., :3] = im[..., :3] * (1 - a) + np.array(col, np.float32) * a
        im[..., 3:] = np.maximum(im[..., 3:], a * 255)

    def shape(self, polys, clip=None, soft=0, dots=()):
        """Filled outlines as a soft-edged mask, worked only inside their own box: (mask, box)."""
        q = np.vstack(polys); pad = 3 + int(3 * soft)
        x0, y0 = np.floor(q.min(0)).astype(int) - pad; x1, y1 = np.ceil(q.max(0)).astype(int) + pad
        x0, y0, x1, y1 = max(0, x0), max(0, y0), min(self.W, x1), min(self.H, y1)
        if x1 - x0 < 2 or y1 - y0 < 2:
            return None, None
        m = np.zeros((y1 - y0, x1 - x0), np.uint8)
        for g in polys:
            cv2.fillPoly(m, [np.round((g - [x0, y0]) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
        for e, r in dots:
            cv2.circle(m, tuple(int(c) for c in np.round((e - [x0, y0]) * 16)), int(r * 16), 255, -1, cv2.LINE_AA, 4)
        m = m.astype(np.float32) / 255
        if soft:
            m = cv2.GaussianBlur(m, (0, 0), soft)
        at = (y0, y1, x0, x1)
        if clip is not None:
            m = m * self.cut(clip, at)
        return m, at

    @staticmethod
    def cut(clip, at):
        """A clip is a whole-picture mask, or (mask, box) from shape()."""
        y0, y1, x0, x1 = at
        if not isinstance(clip, tuple):
            return clip[y0:y1, x0:x1]
        c, (Y0, Y1, X0, X1) = clip; o = np.zeros((y1 - y0, x1 - x0), np.float32)
        a, b, d, e = max(y0, Y0), min(y1, Y1), max(x0, X0), min(x1, X1)
        if b > a and e > d:
            o[a - y0:b - y0, d - x0:e - x0] = c[a - Y0:b - Y0, d - X0:e - X0]
        return o

    # -- drawn curves
    def lay(self, q, up=1.0):
        """A wrinkle or crease laid on the skin. Traced from the front, a line near the edge of the face runs down the steep side of the cheek, so
        on a turned head it stretched back towards the ear and wobbled (Sam, 23 Dec: "Farage's lines look strange when his head is turned"). In
        the house finish the side nearest us keeps the line's own drawn length, and every line rides a smooth curve, not each bump of the skin."""
        F = self.F; q = np.asarray(q, float)
        if not self.hs or not self.yaw:
            return F.on_skin(q, up)
        x, y = q[:, 0], q[:, 1]; z = F.Z(x, y)
        lim = .56 * F.hw(np.clip(y, F.y0, F.y1)); over = np.maximum(np.abs(x) - lim, 0); near = x * self.yaw < 0
        flat = F.Z(np.sign(x) * lim, y) - .45 * over
        z = np.where(near & (over > 0), np.maximum(z, flat), z)
        n = len(z); k = np.exp(-.5 * (np.arange(-n, n + 1) / max(2., n / 6)) ** 2)
        a, b = np.polyfit(np.arange(n), z, 1); r = z - (a * np.arange(n) + b); r = np.convolve(r, k)[n:2 * n] / np.convolve(np.ones(n), k)[n:2 * n]
        return pushed(np.c_[q, np.maximum(a * np.arange(n) + b + r, z - 1.5) + up + 1.5], self.P.get('push', []))

    def seen(self, T, tol=9, ids=None):
        """Which points of a turned curve are not hidden."""
        r = RES; h, w = self.D.shape
        ix = np.clip(((T[:, 0] - self.box[0]) * r).astype(int), 0, w - 1); iy = np.clip(((T[:, 1] - self.box[1]) * r).astype(int), 0, h - 1)
        k = T[:, 2] > self.D[iy, ix] - tol
        return k

    def poly(self, X, col, clip=None, R=None, a=1.0, seen=True, soft=0):
        T = self.turn(X, R)
        if seen:
            k = self.seen(T)
            if k.sum() < 4:
                return None
            T = T[k]
        m, at = self.shape([self.px(T)], clip, soft * self.S)
        if m is None:
            return None
        if col is not None:
            self.paint(m * a, col, at)
        return m, at

    def stroke(self, X, w=2.2, col=INK, ends=(.25, .25), R=None, clip=None, a=1.0, seen=True, tol=9, belly=0, facing=None, flat=False):
        """A pen line: w wide, thinning to `ends` of that at each tip; hidden stretches are left out."""
        if self.hs:                                              # the house line: thin and even
            w, belly = w * self.hs['pen'], 0; ends = tuple(max(v, self.hs['ends']) for v in ends)
        T = np.asarray(X, float) if flat else self.turn(X, R); k = self.seen(T, tol) if seen and not flat else np.ones(len(T), bool)      # flat: X is already where it lies in the picture
        if facing is not None:
            k = k & ((facing[0] @ self.R.T)[:, 2] > facing[1])
        if self.ink > 1.5 and w < (1.7 if not self.hs else .85):
            return
        n = len(T); u = np.linspace(0, 1, n)
        wd = w * (1 + (self.ink - 1) * .7) * np.minimum(1, np.minimum(ends[0] + (1 - ends[0]) * u / .22, ends[1] + (1 - ends[1]) * (1 - u) / .22)) * (1 + belly * np.sin(np.pi * u))
        p = self.px(T); i = 0; pgs, dots = [], []
        while i < n:
            if not k[i]:
                i += 1; continue
            j = i
            while j + 1 < n and k[j + 1]:
                j += 1
            if j - i >= 2:
                q, v = p[i:j + 1], wd[i:j + 1] * self.S / 2
                d = np.gradient(q, axis=0); L = np.hypot(*d.T) + 1e-6; nr = np.c_[-d[:, 1], d[:, 0]] / L[:, None]
                pg = np.vstack([q + nr * v[:, None], (q - nr * v[:, None])[::-1]])
                pgs.append(pg); dots += [(q[0], v[0]), (q[-1], v[-1])]
            i = j + 1
        if pgs:
            m, at = self.shape(pgs, clip, 0, dots)
            if m is not None:
                self.paint(m * a, col, at)

    # ---------------------------------------------------------------------------------------- the picture
    def run(self):
        import blocks_beard as BD
        self.P = BD.lips(self.P)
        self.im = np.zeros((self.H, self.W, 4), np.float32)
        self.im[..., :3] = INK
        if self.bg is not None:
            self.im[...] = (*self.bg, 255)
        self.solids(); self.three and self._own_three(); rustic.ON[0] and not self.F.knit and rustic.snip(self); BD.front_shape(self); self.turned and not self.three and (self._ear_on(), self._backhead(), self._ear_over())                        # a full beard is hair (blocks_beard; Sam's Y, 24 Dec)
        P = self.P; c = P['col']
        lw = P.get('lw', 2.6)
        # flat fills with ink, back to front; each lies under those after it, so no gap shows
        order = [HAIRIN, CLOTH, NECK, EARL, EARR, SKIN, BEARD, HAIR]
        cols = {HAIRIN: c['hair_in'], CLOTH: c['cloth'], NECK: c['shade'], EARL: c.get('ear', c['skin']), EARR: c.get('ear', c['skin']),
                SKIN: c['skin'], BEARD: c.get('beard', c['hair']), HAIR: c['hair']}
        inks = []
        for i, k in enumerate(order):
            m = self.N == k
            if not m.any():
                continue
            e, f = self.edge(self.field(np.isin(self.N, order[i:])), lw)
            self.paint(f, cols[k])
        skin = self.mask([SKIN]); self.face = face = self.mask([SKIN, BEARD])
        neck = self.mask([NECK]); cloth = self.mask([CLOTH]); hair = self.mask([HAIR])
        # inside each piece
        if not self.solo:
            self.neckwork(neck, cloth)
        for x, y, a, b, t in P.get('spots', []):                   # scales or markings: each a little lumpy disc lying flat on the skin, so it keeps its shape from any side
            self.poly(self.spot(x, y, a, b, t), c.get('spot', c['shade']), skin)
        for sh in P.get('shades', []):
            self.poly(self.F.on_skin(smooth(sh['p'], 60, True)), sh.get('c', c['shade']), face if sh.get('over') else skin, a=sh.get('a', 1), soft=sh.get('soft', 0))
        if self.F.knit:
            self.wool(hair)
        if self.on:
            past = getattr(self, 'past', 1.); BD.front(self, skin * past, face * past)
        self.features(skin, face)
        if self.on:
            BD.front_over(self, face)
        self._cut()
        for sg, i in ((-1, EARL), (1, EARR)):
            if 'ear' in P and (self.N == i).any():
                f = self.F._earmap(sg); cl = self.mask([i])
                if sg * self.turned < 0 and not P.get('hair') and not self.F.knit:      # on a bald head the skull shows behind the ear: the ear's own rim is drawn on it
                    q = smooth(P['ear']['shape'], 160, True); lo_, hi_ = q.min(0), q.max(0); a_ = np.arctan2(q[:, 1] - (lo_[1] + hi_[1]) / 2, q[:, 0] - (lo_[0] + hi_[0]) / 2); q = q[np.argsort(a_)]; self.stroke(self._near_ear(*q.T), P.get('lw', 2.6), INK, clip=self.mask([i, SKIN]), flat=True)
                if sg * self.turned < 0:
                    self.stroke(self._near_ear(*self._ear_front().T), 7, c.get('ear', c['skin']), ends=(1, 1), clip=self.mask([i, SKIN]), flat=True)
                for ln in P['ear'].get('lines', []):
                    q = smooth(ln, 40)
                    if sg * self.turned < 0:
                        self.stroke(self._near_ear(*q.T), 1.7, c.get('line', INK), clip=cl, flat=True)
                        continue
                    self.stroke(pushed(f(q[:, 0], q[:, 1]) + [sg * 1.0, 0, .5], P.get('push', [])), 1.7, c.get('line', INK), clip=cl, tol=14)
        if self.three:
            self._own_hair(hair, face)
        for sh in P.get('patches', []) if not self.three else ():                            # a flat patch of another colour in the hair (dark roots)
            self.poly(self.F.on_hair(smooth(sh['p'], 120, True), 0, 0, 4), sh['c'], hair)
        for sh in P.get('shine', []):
            self.poly(self.F.on_hair(smooth(sh['p'], 80, True), 0, 0, 8), sh['c'], hair, a=sh.get('a', .5), soft=sh.get('soft', 4))
        self.hairlines = {}
        self.hairline = np.True_ if self.solo and hang_long(self.F) else None
        for n, st in enumerate(list(P.get('strands', [])) + (rustic.pencil(self.F) if rustic.ON[0] else []) if not self.three else ()):
            sides = (-1, 1) if st.get('side') else (2,) if st.get('back') else (0,)
            for sd in sides:
                if st.get('only') and sd != st['only']:
                    continue
                X = self.F.on_hair(smooth(st['p'], 60), st.get('n', 0), sd)
                if self.hs and st.get('face') != rustic.PENCIL and self.crosses(X, (self.F.normal, st.get('face', .42 if not sd else .74)), plait=('plait', sd != 0) if 'face' in st else None):
                    continue
                self.stroke(X, st.get('w', 1.7), st.get('c', c['strand']), clip=hair, a=st.get('a', 1), tol=12, facing=(self.F.normal, st.get('face', .42 if not self.hs or not sd else .74)))
        self.hairline = None
        if P.get('beard_strokes'):
            bm = self.mask([BEARD])
            for q in P['beard_strokes']:
                X = self.F.on_skin(smooth(q, 30), P['beard'].get('thick', 6) + 2)
                self.stroke(X, 1.8, c.get('beard_line', c['strand']), clip=bm, tol=30)
        # ink round every piece
        for i, k in enumerate(order):
            m = self.N == k
            if not m.any() or k == HAIRIN and False:
                continue
            e, f = self.edge(self.field(m), lw * (.85 if k in (BEARD,) else 1))
            if k == NECK and self.nk is not None:                 # its foot is inside the chest: a cut end, not an edge, so no line
                e = e * self.footless()
            self.paint(e * (.0 if k == BEARD and P['beard'].get('noink') else 1), INK if k != BEARD else c.get('beard_ink', INK))
        if not self.solo and any(g.get('over') for g in P.get('clothes', [])):         # a bare neck runs into the chest with no line across
            nc = self.mask([NECK, CLOTH]); self.neckwork(nc, nc, True)
        if self.F.knit:
            self.stroke(self.hole, 9.5, self.F.knit['c'], (1, 1), tol=20); self.stroke(self.hole, 3.2, INK, (1, 1), tol=20)
        else:
            self.nose_edge(skin, lw)
        if self.on:
            BD.front_join(self, lw)
        for st in P.get('wisps', []):
            for sd in ((-1, 1) if st.get('side') else (0,)):
                X = self.F.on_hair(smooth(st['p'], 40), 0, sd)
                self.stroke(X, st.get('w', 2), st.get('c', INK), seen=True, tol=30)
        self.glasses()
        for fn in P.get('worn', []):                               # a visor, a headband ...: drawn by the film's own file, fn(this Draw)
            fn(self)
        im = cv2.resize(np.clip(self.im, 0, 255), (int(round(self.W / self.k)), int(round(self.H / self.k))), interpolation=cv2.INTER_AREA)
        return im.astype(np.uint8)

    def spot(self, x, y, a, b, t):
        F = self.F; e = 4.; z = lambda u, v: float(F.Z(np.array([u]), np.array([v]))[0])
        dx, dy = np.array([2 * e, 0, z(x + e, y) - z(x - e, y)]), np.array([0, 2 * e, z(x, y + e) - z(x, y - e)])
        u = dx / np.linalg.norm(dx); v = dy - u * (dy @ u); v = v / np.linalg.norm(v); q = np.linspace(0, 2 * np.pi, 40)[:-1]
        r = 1 + .10 * np.sin(2 * q + x) + .07 * np.sin(3 * q + y); c, s = np.cos(np.radians(t)), np.sin(np.radians(t)); p, w = a * r * np.cos(q), b * r * np.sin(q)
        return pushed(np.array([x, y, z(x, y) + 1.5]) + np.outer(p * c - w * s, u) + np.outer(p * s + w * c, v), self.P.get('push', []))

    def footless(self):
        m = np.ones((self.H, self.W), np.float32); q = cv2.convexHull(self.px(self.rings[-2:].reshape(-1, 3)).astype(np.float32))
        cv2.fillConvexPoly(m, np.round(q * 16).astype(np.int32), 0, cv2.LINE_AA, 4)
        n = 2 * int(round(1.5 * self.S * self.ink)) + 1
        return cv2.erode(m, np.ones((n, n), np.uint8))

    def wool(self, clip):
        """The balaclava's ribs, its hole's hem, and the wool sucked dark where he talks."""
        F, k = self.F, self.F.knit; ys = np.linspace(F.y0 + 5, F.y1 - 2, 90)
        for s in np.linspace(-1, 1, 17):
            q = F.on_knit(np.clip(np.sin(s * np.pi / 2), -.99, .99) * F.hw(ys) * np.interp(ys, [F.y0, F.y0 + 20], [.8, 1]), ys, 1.0, 1.0); m = Sdf([k['slot']])(q[:, 0], q[:, 1]) < -5
            for a, b in ((0, 55), (35, 90)):
                p = q[a:b][m[a:b] & ((ys[a:b] < -20) if a == 0 else (ys[a:b] > -20))]
                if len(p) > 4:
                    self.stroke(p, 1.5, k['rib'], (1, 1), clip=clip, tol=14)
        yb = np.linspace(F.y0 + 6, F.P.get('skull_to', 112) - 2, 60); ze, zb, w = F.ze(yb), F.zb(yb), F.hw(yb)
        for t in np.linspace(.12, np.pi - .12, 15):
            self.stroke(np.c_[np.cos(t) * (w + k['thick'] + 1) * (1 - .30 * ss(yb, 5, 100) * np.sin(t)), yb, ze - (ze - zb) * np.sin(t) * (1 + (k['thick'] + 1) / 150)], 1.5, k['rib'], (1, 1), clip=clip, tol=12)
        if self.nk is not None:                                  # and on down the neck
            n = self.rings.shape[1]; back = (np.pi * 1.5 + np.linspace(.12, np.pi - .12, 15)) / (2 * np.pi) * n      # behind, each rib carries on from the head's
            for i in np.r_[np.arange(n / 4 + 3, 3 * n / 4 - 1, 3), back]:
                a = int(i) % n; T = self.rings[2:, a] * (1 - i % 1) + self.rings[2:, (a + 1) % n] * (i % 1); self.stroke((T - PIVOT) @ self.R + PIVOT, 1.5, k['rib'], (1, 1), clip=clip, tol=9)
        j = self.damp
        if j > .1:
            t = np.linspace(0, 2 * np.pi, 40); w_ = 24 - 7 * self.ex.get('pucker', 0) + 5 * self.ex.get('wide', 0)
            X, Y = w_ * np.cos(t), F.P['mouth_y'] + 4 + (3 + 9 * min(1.2, j)) * np.sin(t); q = F.on_knit(X, Y, 1.0, 1.5); jw = self.ex.pop('jaw', 0); self.poly(q, k.get('damp', (14, 13, 16)), clip); self.ex['jaw'] = jw
        s = smooth(k['slot'], 160, True); q = F.on_knit(s[:, 0], s[:, 1], .35, 1.0); q = np.vstack([q, q[:3]])
        self.hole = q

    def nose_edge(self, skin, lw):
        """The nose (or lips, brow) standing out against what is behind it."""
        if self.hs:
            X = self.nose_line() if not self.turned else None
            if self.turned:                                      # the far edge of the nose, one pen line from beside the eye to under the tip
                t, d, w = self._nose_tip(), self.turned, self._nose_w(); X = self.F.on_skin(smooth([(.45 * w, -6), (.32 * w, 8), (.36 * w, t - .75 * w), (.6 * w, t - .22 * w), (.6 * w, t + .14 * w), (.32 * w, t + .4 * w)] * np.array([d, 1.]), 60), .5)
            if X is not None:
                self.stroke(X, 2.3, INK, (.4, .9), clip=skin, seen=False)
            return
        s = np.isin(self.N, (SKIN,)); D = np.where(s, self.D, 9999).astype(np.float32)
        far = cv2.erode(D, np.ones((3, 3), np.uint8))
        inn = cv2.erode(s.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=3) > 0
        j = s & inn & self.midface & (D - far > 9) & (D < 9000)
        lab, l, st, _ = cv2.connectedComponentsWithStats(j.astype(np.uint8), connectivity=8)
        for i in range(1, lab):
            if st[i, 4] < 14:
                j[l == i] = False
        f = self.field(j, 1.1)
        self.paint(np.clip((f - .22) * 5, 0, 1), INK)

    def nose_line(self):
        """House finish: the far edge of a turned nose as ONE pen line (found on the head itself, height by height; before, it was picked out of the
        depth picture and broke into dashes). None when the nose hides nothing: facing us, or so far round that its edge is the face's own."""
        if abs(self.yaw) < 8:
            return None
        F, sg = self.F, np.sign(self.yaw); mid = F.P['mouth_y']; ys = np.linspace(-14, mid - 18, 70); xs = np.linspace(-60, 104, 165) * sg
        Y, X = np.meshgrid(ys, xs, indexing='ij'); S = F.on_skin(np.c_[X.ravel(), Y.ravel()], .5); T = self.turn(S); px = (T[:, 0] * sg).reshape(X.shape)
        i = np.argmax(np.where(np.abs(X) <= 34, px, -999), 1); r = np.arange(len(ys)); top = px[r, i]
        cheek = np.where((X * sg > 36) & (np.abs(X) < .97 * F.hw(Y)), px, -999).max(1)                     # how far the cheek beyond it reaches
        behind = np.array([top[j] - px[j, i[j]:i[j] + 40].min() for j in r]); ok = (behind > 1.2) & (cheek > top + 2.0)
        run, best, a = 0, (0, 0), 0
        for j in range(len(ok) + 1):
            if j < len(ok) and ok[j]:
                run += 1
            else:
                best = max(best, (run, j - run)); run = 0
        n, a = best
        if n < 12:
            return None
        C = S.reshape(*X.shape, 3)[r, i][a:a + n]; k = np.exp(-.5 * (np.arange(-9, 10) / 3.5) ** 2); k /= k.sum()
        return np.stack([np.convolve(np.pad(C[:, c], 9, mode='reflect', reflect_type='odd'), k, 'valid') for c in range(3)], 1)

    def crosses(self, X, facing, tol=12, plait=None):
        """House finish: would this hair line run over one already drawn? (Front and side lines crossed in little Xs on a turned head.)"""
        T = self.turn(X); k = self.seen(T, tol) & ((facing[0] @ self.R.T)[:, 2] > facing[1])
        if k.sum() < 3:
            return False
        q = np.round((T[k][:, :2] - [self.box[0], self.box[1]])).astype(np.int32); m = np.zeros((int(self.box[3] - self.box[1]), int(self.box[2] - self.box[0])), np.uint8)
        cv2.polylines(m, [q], False, 1, 5 if not plait else 2)
        if any((m & v).any() for g, v in self.hairlines.items() if g != plait or not plait):      # a plait's own stitches lie close; another plait's never run over them
            return True
        self.hairlines[plait] = self.hairlines.get(plait, 0) | m
        return False

    # -- the face's own drawing
    def features(self, skin, face):
        P, c, F, ex = self.P, self.P['col'], self.F, self.ex
        line = c.get('line', INK)
        for b in P.get('blush', []):
            t = np.linspace(0, 2 * np.pi, 40)
            self.poly(F.on_skin(np.c_[b[0] + b[2] * np.cos(t), b[1] + b[3] * np.sin(t)]), c['blush'], skin, a=b[4], soft=7)
        for ln in P.get('lines', []):
            q = smooth(ln['p'], 40)
            if self.three and q[:, 0].mean() * self.turned > 25:
                continue                                          # (his own three-quarter drawing has the far cheek in its outline)
            if self.turned and q[:, 0].mean() * self.turned > .70 * float(self.F.hw(np.array([q[:, 1].mean()]))[0]):
                continue                                          # a line on the far side of the cheek is round the edge
            if ln.get('smile'):
                q = q + np.c_[np.sign(q[:, 0]) * ex.get('smile', 0) * 5, -ex.get('smile', 0) * 3 * np.ones(len(q))]
            if ln.get('brow'):
                one = ss(q[:, 0], -75, 75)                               # one brow up lifts the forehead over it, not the other half
                q[:, 1] -= (ex.get('brow', 0) + ex.get('browL', 0) * one + ex.get('browR', 0) * (1 - one)) * 8
            self.stroke(self.lay(q), ln.get('w', 1.8), ln.get('c', line), ln.get('ends', (.2, .2)), clip=face, a=ln.get('a', 1), belly=ln.get('belly', 0))
        for x, y, r in P.get('dots', []):                         # freckles, a mole: flat
            t = np.linspace(0, 2 * np.pi, 14); self.poly(F.on_skin(np.c_[x + r * np.cos(t), y + r * np.sin(t)]), c.get('dot', c['shade']), skin)
        for s, sg in (('R', -1), ('L', 1)):
            self.eye(P['eyes'][s], sg, skin)
        for n in P['nose'].get('fill', []):
            self.poly(F.on_skin(smooth(n, 40, True)), c.get('nostril', (70, 35, 35)), skin)
        for n in P['nose']['lines']:
            if self.turned and np.mean([q[0] for q in n['p']]) * self.turned > 5:
                continue                                          # the far wing of the nose is behind its tip
            if self.hs and abs(self.yaw) >= 8 and n['p'][0][1] < 20 and n['p'][0][0] * self.yaw > 0:
                continue                                          # the bridge line of the far side: the nose's own edge is drawn instead
            X = F.on_skin(smooth(n['p'], 44)); see = True
            if self.hs and X[:, 0].mean() * self.yaw > 0 and abs(X[:, 0].mean()) > 14:      # the far nostril's wing: whole or not at all, never dashes
                if self.seen(self.turn(X)).mean() < .7:
                    continue
                see = False
            self.stroke(X, n.get('w', 2.3), n.get('c', INK), n.get('ends', (.25, .25)), clip=skin, a=n.get('a', 1), belly=n.get('belly', 0), seen=see)
        self.mouth(skin if P.get('beard', {}).get('foot') else face)
        for s, sg in (('R', -1), ('L', 1)):
            self.brow(P['brows'][s], sg, skin)

    def side_eye(self, e, sg):
        """Where the near eye's points lie: a traced eye is almost flat, so side on it closed to a sliver. In the house finish it opens towards the
        side as the head turns, and keeps half its drawn width at a full side view."""
        F = self.F; w = float(ss(abs(self.yaw), 48, 82) * (1 - ss(abs(self.yaw), 96, 108))) if self.hs and sg * self.yaw < 0 else 0.
        if not w:
            return F.on_skin
        x = np.sort(np.abs([e["up"][0][0], e["up"][-1][0]])); zc = float(F.Z(sg * np.linspace(*x, 9), np.full(9, (e['up'][0][1] + e['up'][-1][1]) / 2)).mean())

        def f(q, up=1.0):
            X = F.on_skin(q, up); X[:, 2] += w * (zc - .46 * (np.abs(np.asarray(q, float)[:, 0]) - x.mean()) + up - X[:, 2])
            return X
        return f

    def eye(self, e, sg, clip):
        P, c, F, ex = self.P, self.P['col'], self.F, self.ex
        on = self.side_eye(e, sg); sn = on == F.on_skin or abs(self.yaw) > 101           # an eye opened towards the side is drawn whole
        up, lo = smooth(e['up'], 40), smooth(e['lo'], 40)
        op = ex.get('lids', 1.0)
        if rustic.ON[0]:                                            # calmer eyes (rustic.calm)
            op, small = rustic.calm(op, e['iris'][2], float(np.max(lo[:, 1] - up[:, 1])))
            e = {**e, 'low': 2.4, 'lash': 4.6 if small < .958 else 4.0, 'iris': (*e['iris'][:2], e['iris'][2] * small)}
            c = {**c, 'white': c.get('own_white', rustic.WHITE)}      # own_white: the hologram's
        op *= 1 - ex.get('blink', 0)                               # both inner corner to outer corner, or left to right
        q = np.linspace(0, 1, 40)
        base = lo.copy()
        lift = (up - lo)
        U = base + lift * op
        L = lo + (up - lo) * max(0, .22 * ex.get('squint', 0))
        X = np.vstack([U, L[::-1]])
        m = self.poly(on(X), c.get('white', (246, 244, 240)), clip, seen=sn) if op > .06 else None
        if m is not None:
            gx, gy = ex.get('look', (0, 0)); t = np.linspace(0, 2 * np.pi, 44)
            ix, iy = e['iris'][0] + gx * e.get('far', 15), e['iris'][1] + gy * 8; r = e['iris'][2]      # far: how far a glance goes; less in a very small eye, whose pupil slid out of it (The Patriot, 31 Dec)
            ix -= sg * ex.get('cross', 0.) * 10.5                      # crossed eyes: each iris in towards the nose
            ring = lambda k, dx=0, dy=0: on(np.c_[ix + dx + k * r * np.cos(t), iy + dy + k * r * np.sin(t)])
            if self.hs:                                          # one flat colour and a plain pupil
                self.poly(ring(1), c['iris'], m, seen=sn); self.poly(ring(e.get('pupil', .52)), (22, 17, 18), m, seen=sn)
            else:
                self.poly(ring(1), c['iris_edge'], m, seen=sn); self.poly(ring(.82), c['iris'], m, seen=sn); self.poly(ring(.45), (16, 12, 14), m, seen=sn)
                self.poly(ring(.17, -.32 * r, -.36 * r), (255, 255, 255), m, seen=sn)
            sh = np.vstack([U, (U + [0, e.get('lidshade', 3.2)])[::-1]])
            if e.get('lidshade', 3.2):
                self.poly(on(sh), (120, 100, 105), m, a=.45, seen=sn)
        if 'shadow' in e:                                         # make-up or a deep socket, over the lid
            s = smooth(e['shadow'], 60, True); k = np.clip((lo[:, 1].mean() - s[:, 1]) / 30, 0, 1)
            s = s + np.c_[0 * k, (1 - op) * 6 * k]
            mm = self.poly(on(s), c.get('lid', c['shade']), self._less(clip, m), a=e.get('shadow_a', .7), soft=e.get('shadow_soft', 1.2))
        self.stroke(on(U), e.get('lash', 3.4), INK, e.get('ends', (.35, .8)), clip=clip, seen=sn, belly=.25)
        self.stroke(on(L), e.get('low', 1.4), c.get('line', INK), (.2, .5), clip=clip, seen=sn, a=.9)
        for ln in e.get('lashes', []):
            q = np.asarray(ln, float); d = (1 - op) * np.interp(q[:1, 0], np.sort(U[:, 0]), (U - up)[np.argsort(U[:, 0]), 1] / max(1e-3, 1 - op) if op < 1 else 0 * U[:, 1])
            self.stroke(on(smooth(q + [0, float(d[0])], 12)), 2.0, INK, (1, .2), clip=clip, seen=sn)
        for ln in e.get('crease', []):
            k = smooth(ln['p'], 40)
            self.stroke(self.lay(k + [0, (1 - min(op, 1.3)) * ln.get('go', 4)]), ln.get('w', 1.6), ln.get('c', c.get('line', INK)), clip=clip, a=ln.get('a', 1))

    @staticmethod
    def _less(clip, m):
        if m is None:
            return clip
        c = clip.copy(); a, (y0, y1, x0, x1) = m; c[y0:y1, x0:x1] *= 1 - a
        return c

    def brow(self, b, sg, clip):
        ex = self.ex; q = smooth(b['p'], 80, True).copy()
        inner = np.exp(-0.5 * ((np.abs(q[:, 0]) - 18) / 26) ** 2)
        up = ex.get('brow', 0) + ex.get('browL' if sg > 0 else 'browR', 0)
        q[:, 1] += -up * 11 + inner * (ex.get('frown', 0) * 9 - ex.get('worry', 0) * 11)
        q[:, 0] -= sg * inner * ex.get('frown', 0) * 4
        one = max(0., ex.get('browL' if sg > 0 else 'browR', 0) - 1.3)                    # ONE brow raised high ('sceptical') arches: its middle goes up more than its ends, as a real one does
        q[:, 1] -= one * 9 * np.exp(-0.5 * ((np.abs(q[:, 0]) - 52) / 20) ** 2)
        slot = (self.P.get('knit') or {}).get('slot') if self.F.knit else None
        if slot:                                                                          # raised under a balaclava they went up behind the wool and a glad face was left with none (Auld Lang Syne, 31 Dec): they stop at the rim
            q[:, 1] += max(0., min(y for _, y in slot) + 5 - q[:, 1].min())
        X = self.F.on_skin(q, 2)
        self.poly(X, b.get('c', self.P['col']['brow']), clip)
        if b.get('ink'):
            self.stroke(np.vstack([X, X[:1]]), b['ink'], b.get('inkc', INK), (1, 1), clip=clip)
        for h in b.get('hairs', []):
            k = smooth(h, 14); j = np.argmin(np.hypot(*(smooth(b['p'], 80, True) - k[0]).T)); k = k + (q - smooth(b['p'], 80, True))[j]
            self.stroke(self.F.on_skin(k, 2), b.get('hw', 1.5), b.get('hc', INK), (1, .2), clip=clip)

    # the ten cut-outs made again for the traced heads: half width, up, down (in the old cut-outs' own units), how square, how much of it is teeth, tongue
    FITTED = dict(etc=(15, 2, 8, 1, .58, 0), E=(22, 3, 10, .72, .45, 0), a=(17, 3.5, 14, .72, .34, 0), A=(19, 4.5, 21, .66, .27, 1), O=(11.5, 5, 20, 0, 0, 1), U=(7.5, 2, 14, 0, 0, 0), W=(5.5, 1, 10.5, 0, 0, 0), F=(15, 2, 7.5, 1, .78, 0), L=(15, 3, 16, .72, .26, 2))

    def full_lips(self):
        q = {k: np.asarray(self.P['mouth'][k], float)[:, 1] for k in ('ot', 'ob')}
        return bool(self.P['mouth'].get('full', q['ob'].max() - q['ot'].min() > 24))

    # Milburn's own mouths, point for point (mouths.draw): the opening (True: drawn as a curve; a tuple of four: an oval), the row of teeth set INSIDE it with the dark showing all round, the tongue. `a` is a smaller A
    MILBURN = dict(etc=([(-15, -1), (15, -2), (12, 7), (-12, 7)], False, [(-12, 0), (12, -1), (11, 3), (-11, 4)], None), E=([(-22, -1), (0, -4), (22, -1), (14, 9), (-14, 9)], True, [(-17, -1), (17, -1), (14, 3), (-14, 3)], None),
                   a=([(-16, -2), (0, -4), (16, -2), (11, 11), (0, 14), (-11, 11)], True, [(-12.5, -1.5), (12.5, -1.5), (11, 2.5), (-11, 2.5)], None),
                   A=([(-19, -3), (0, -5), (19, -3), (12, 19), (0, 23), (-12, 19)], True, [(-15, -2), (15, -2), (13, 3), (-13, 3)], (0, 17, 9, 4)), O=((0, 7, 11, 13), True, None, (0, 14, 6, 3)),
                   U=((0, 5, 7, 8), True, None, None), W=((0, 4, 5, 6), True, None, None), F=([(-15, -1), (15, -2), (12, 6), (-12, 6)], False, [(-12, -1), (12, -2), (11, 4), (-11, 4)], None),
                   L=([(-15, -2), (15, -3), (10, 15), (-10, 15)], True, [(-12, -1), (12, -2), (11, 2), (-11, 2)], (0, 5, 6, 5)))

    def fitted(self, clip, name):
        """One of the ten talking mouths: Milburn's own drawings (Sam, 30 Dec: "don't look as good as they did in Milburn. Weird shape, too wide"), in the head's own thin line, laid on the turned or nodding face. Flat, swapped
        one for the next, the face under them still. Never wider than Milburn's, whoever talks. The feeling only tips the corners: a smile a little, a frown hardly. From 25 to 30 Dec they were made again from a formula: the
        teeth filled the whole opening edge to edge and a worried or cross face bent it into a bean. Their own lips go round it as one flat shape when they are full ones."""
        from ink import curve
        P, c, F, ex, M = self.P, self.P['col'], self.F, self.ex, self.P['mouth']; it = np.asarray(M['it'], float)
        cx = (it[0, 0] + it[-1, 0]) / 2; ym = float(np.interp(cx, it[:, 0], it[:, 1])); own = (it[-1, 0] - it[0, 0]) / 2; k = .86 * float(F.hw(np.array([0.]))[0]) / 68.
        wide = float(np.clip(.6 + .4 * own / (24 * k), .8, 1.)); line = M.get('w', 2.6) * 1.05
        put = lambda A: (self._slid(F.on_skin(np.asarray(A, float), 1.5)) - PIVOT) @ self.R.T + PIVOT                                # noqa: E731
        sm = ex.get('smile', 0); sm = 1. if sm > .25 else -1. if sm < -.15 or ex.get('frown', 0) > .8 else 0.
        tip = 2.4 * k * (sm > 0) - (2.4 if name == 'M' else 1.) * k * (sm < 0)
        lift = lambda x, w: -tip * (np.minimum(1.2, np.abs(np.asarray(x) - cx) / max(w, 1.)) ** 2 - .3)                               # noqa: E731
        if name == 'M':                                          # pressed thin lips: one firm line, a short one under it
            w = .62 * own; x = np.linspace(-w, w, 40)
            if M.get('cut'):
                q = put(np.array([[cx + (2 * M['cut'] - 1) * w * .8, ym + 2 * k]] * 2))[0]; self.cut_at = q, q + [0, 5, 0], clip
            self._ln(put(np.c_[cx + x, ym + 1.5 * k + lift(cx + x, w)]), line * 1.35, clip, (.6, .6)); x = np.linspace(-.42 * w, .42 * w, 20)
            self._ln(put(np.c_[cx + x, 0 * x + ym + 7 * k]), line * .8, clip, (.5, .5), c.get('line', INK))
            return
        gob, bent, teeth, tongue = self.MILBURN[name]; round_, big = name in 'OUW', self.big if name in 'aAOL' else 1.; kx = k * (1. if round_ else wide) * (1.06 if self.big > 1 else 1.)

        def oval(o, n=60):
            r = np.linspace(0, 2 * np.pi, n, endpoint=False); return np.c_[o[0] + o[2] * np.cos(r), o[1] + o[3] * np.sin(r)]

        def on(Q, tips=True):                                     # their points -> this face, every edge in short steps so that it lies on the turned head
            Q = np.asarray(Q, float); Q = np.vstack([Q, Q[:1]]); Q = np.vstack([a + (b - a) * np.linspace(0, 1, 9)[:-1, None] for a, b in zip(Q, Q[1:])]) if len(Q) < 24 else Q[:-1]
            X = np.c_[cx + Q[:, 0] * kx, ym + Q[:, 1] * k * np.where(Q[:, 1] > 0, big, 1.)]
            if tips and not round_:
                X[:, 1] += lift(X[:, 0], 20 * kx)
            return X
        X = on(oval(gob) if isinstance(gob, tuple) else curve(gob, 9) if bent else gob); lo, hi = X.min(0), X.max(0); n_ = (X - (lo + hi) / 2) / np.maximum((hi - lo) / 2, 1e-6)
        if self.full_lips():
            full = lambda i, j: float(np.clip(np.max(np.abs(np.asarray(M[i], float)[:, 1] - np.interp(np.asarray(M[i], float)[:, 0], *np.asarray(M[j], float).T))), 3, 18)) * (.55 if round_ else .8)   # noqa: E731   their own lips, one flat
            out = np.where(n_[:, 1] > 0, full('ob', 'ib'), full('ot', 'it')) * np.minimum(1, np.abs(n_[:, 1])) ** .7
            self._pg(put(X + np.c_[n_[:, 0] * (.35 * out if not round_ else out * .6), np.sign(n_[:, 1]) * out]), c['lip'], clip)
        T = put(X)
        if M.get('cut'):                                          # the split lower lip, on this mouth's own lower edge
            i_ = int(np.argmin(np.abs(n_[:, 0] - (2 * M['cut'] - 1)) + 9 * (n_[:, 1] < 0))); self.cut_at = T[i_], T[i_] + [0, 5, 0], clip
        m = self._pg(T, c.get('gob', (74, 22, 28)), clip)
        if m is None:
            return
        white = c.get('teeth', (244, 240, 230))
        if ex.get('clench') and not round_:                       # said through shut teeth: they fill it, one line where they meet
            self._pg(put((X - (lo + hi) / 2) * [.86, .72] + (lo + hi) / 2), white, m); x = np.linspace(-.8, .8, 20) * (hi[0] - lo[0]) / 2 + cx
            self._ln(put(np.c_[x, np.full(20, (lo[1] + hi[1]) / 2) + lift(x, 20 * kx)]), 1.6, m)
        else:
            if tongue and name != 'L':
                self._pg(put(on(oval(tongue), False)), c.get('tongue', (158, 66, 72)), m)
            if teeth:
                self._pg(put(on(teeth)), white, m)
            if name == 'L':                                       # the tongue up behind the top teeth, in front of them
                self._pg(put(on(oval(tongue), False)), c.get('tongue', (158, 66, 72)), m)
        self._ln(np.vstack([T, T[:3]]), line * 1.15, clip, (1, 1))
        if name == 'F':                                           # the lower lip tucked up under the top teeth
            x = np.linspace(-10, 10, 20) * kx; self._ln(put(np.c_[cx + x, 0 * x + ym + 8.6 * k]), line * .8, clip, (.5, .5), c.get('line', INK))

    def mouth(self, clip):
        P, c, F, ex = self.P, self.P['col'], self.F, self.ex
        if self.say > 1:
            name = __import__('blocks_speech').CUT[self.say - 1]
            if name != 'M' or not self.full_lips():
                return self.fitted(clip, name)
            ex['close'] = 1.                                     # m, b, p with full lips: their own mouth, shut
        M = P['mouth']; n = 50
        def res(p):
            q = smooth(p, 90); t = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; u = np.linspace(0, t[-1], n)
            return np.stack([np.interp(u, t, q[:, 0]), np.interp(u, t, q[:, 1])], 1)
        OT, IT, IB, OB = [res(M[k]) for k in ('ot', 'it', 'ib', 'ob')]
        cx = (IT[0, 0] + IT[-1, 0]) / 2; hw = (IT[-1, 0] - IT[0, 0]) / 2; ym = P['mouth_y']
        sm, wd, pk = ex.get('smile', 0), ex.get('wide', 0), ex.get('pucker', 0)
        up, dn = ex.get('lip_up', 0), ex.get('lip_down', 0)
        jaw = ex.get('jaw', 0)

        def bend(A, top):
            A = A.copy(); s = (A[:, 0] - cx) / hw; e = np.clip(np.abs(s), 0, 1.1)
            A[:, 0] = cx + (A[:, 0] - cx) * (1 + .16 * wd + .10 * max(sm, 0) - .34 * pk - .10 * jaw)
            A[:, 1] += -sm * (13 * e ** 2 - 2) + (2.5 * jaw * (e ** 2) * P.get('jaw_drop', 30) / 9)
            mid = 1 - e ** 2
            if top:
                A[:, 1] -= up * 7 * mid + 3 * jaw * mid
            else:
                A[:, 1] += dn * 8 * mid
            if pk:
                A[:, 1] = ym + (A[:, 1] - ym) * (1 + .35 * pk)
            return A
        OT, IT = bend(OT, True), bend(IT, True); IB, OB = bend(IB, False), bend(OB, False)
        cl = min(1, ex.get('close', 0))
        if cl:
            mid_ = (IT + IB) / 2; sh = mid_ - IB; IT, IB, OB = IT + (mid_ - IT) * cl, IB + sh * cl, OB + sh * cl * .8; OT = OT + (mid_ - (IT * 1 - 0)) * 0
        # the jaw carries the lower lip down but its ends stay with the corners
        s = np.clip(np.abs(IB[:, 0] - cx) / (np.abs(IB[-1, 0] - IB[0, 0]) / 2), 0, 1)
        gap = np.max(IB[:, 1] - IT[:, 1]) + jaw * 20
        j = jaw * P.get('jaw_drop', 30)
        o = float(np.clip(jaw, 0, 1))                            # an open mouth is a rounded opening between two lips: the upper one lifts, the lower one thins as it is drawn down (Sam, 24 Dec: Rayner's "looked really weird when she spoke")
        if o and not cl:
            e = np.clip(np.abs(np.linspace(-1, 1, n)), 0, 1); arch = o * (5 + 4 * pk) * (1 - e ** 3)
            OT[:, 1] -= arch * .8; IT[:, 1] -= arch; OB[:, 1] = IB[:, 1] + (OB[:, 1] - IB[:, 1]) * (1 - .3 * o)
        lift = lambda A, low: self._lip(A, low, j, cx, IT)
        T_ot, T_it, T_ib, T_ob = lift(OT, 0), lift(IT, 0), lift(IB, 1), lift(OB, 1)
        if gap > 2.5:
            inside = np.vstack([T_it, T_ib[::-1]])
            m = self._pg(inside, c.get('gob', (74, 22, 28)), clip)
            if m is not None:
                deep = float(np.max(T_ib[:, 1] - T_it[:, 1])); th = min(M.get('teeth', 8), (.34 if up < .3 or jaw > .3 else 1.) * deep)      # teeth, then the dark, then a low tongue: never lip-red from the teeth down
                k = 1 - np.linspace(-1, 1, n) ** 4
                tt = np.vstack([T_it, (T_it + np.c_[0 * k, th * k, 0 * k])[::-1]])
                self._pg(tt, c.get('teeth', (244, 240, 230)), m)
                if j > 8 and deep > 14 and ex.get('tongue', 1):
                    k = 1 - np.linspace(-1, 1, n) ** 2
                    tg = np.vstack([T_ib, (T_ib - np.c_[0 * k, .28 * deep * k, 0 * k])[::-1]])
                    self._pg(tg, c.get('tongue', (158, 66, 72)), m)
                if ex.get('clench'):                                   # teeth shut on each other: both rows, the line where they meet, a few gaps
                    self._pg(inside, c.get('teeth', (244, 240, 230)), m)
                    self._ln((T_it + T_ib) / 2, 1.5, m)
                    for q in (.16, .30, .43, .57, .70, .84):
                        i_ = int(q * (n - 1)); self._ln(np.linspace(T_it[i_], T_ib[i_], 6), 1.0, m, (.8, .8), (150, 140, 134))
                elif ex.get('low_teeth'):
                    k = 1 - np.linspace(-1, 1, n) ** 4
                    self._pg(np.vstack([T_ib, (T_ib - np.c_[0 * k, 6 * k, 0 * k])[::-1]]), c.get('teeth', (244, 240, 230)), m)
        self._pg(np.vstack([T_ot, T_it[::-1]]), c['lip'], clip); self._pg(np.vstack([T_ib, T_ob[::-1]]), c.get('lip_low', c['lip']), clip)
        w = M.get('w', 2.6)
        if gap > 2.5:
            self._ln(T_it, w * .8, clip); self._ln(T_ib, w * .8, clip)
        else:
            self._ln(T_it, w, clip, M.get('ends', (.5, .5)))
        if M.get('rim', 1.3):
            self._ln(T_ot, M.get('rim', 1.3), clip, (.2, .2), c.get('lip_line', c.get('line', INK)))
            self._ln(T_ob[int(n * .15):int(n * .85)], M.get('rim_low', M.get('rim', 1.3)), clip, (.2, .2), c.get('lip_line', c.get('line', INK)))
        for ln in M.get('corner', []):
            q = smooth(ln, 20); q[:, 1] -= sm * 11; q[:, 0] += np.sign(q[:, 0] - cx) * hw * (.16 * wd + .1 * max(sm, 0) - .34 * pk - .1 * jaw); q[:, 1] += 8 * jaw
            self.stroke(F.on_skin(q), 1.9, c.get('line', INK), (.8, .2), clip=clip)
        if M.get('cut'):                                         # a split lower lip: cut=(how far along it, 0 to 1): the lip swollen there, the split and a short run of blood below it, carried by the lip as it moves
            i_ = int(M['cut'] * (n - 1)); self.cut_at = T_ib[i_], T_ob[i_], clip      # painted by _cut, once the beard is on

    def _cut(self):
        if getattr(self, 'cut_at', None) is not None:
            (a_, b_, clip), c = self.cut_at, self.P['col']
            at = lambda P_: np.array([a_ + [x, 0, 0] if y is None else b_ + [x, y, 0] for x, y in P_])      # noqa: E731
            self._pg(at([(-13, None), (0, None), (13, None), (14, 3), (8, 9), (0, 11), (-8, 9), (-14, 3)]), tuple(int(v * .86) for v in c['lip']), clip)
            self._pg(at([(-6, None), (6, None), (6, 4), (5, 13), (4, 19), (1, 22), (-3, 19), (-3, 12), (-6, 4)]), c.get('cut', (186, 24, 30)), clip)

    def _lip(self, A, low, j, cx, IT):
        X = self.F.on_skin(A, 1.5)
        if low and j:
            s = np.linspace(-1, 1, len(A)); X[:, 1] += j * (1 - np.abs(s) ** 3.4)
        return (self._slid(X) - PIVOT) @ self.R.T + PIVOT

    def _pg(self, T, col, clip):
        k = self.seen(T, 16)
        if k.sum() < 5:
            return None
        m, at = self.shape([self.px(T[k])], clip)
        if m is None:
            return None
        self.paint(m, col, at)
        return m, at

    def _ln(self, T, w, clip, ends=(.4, .4), col=INK):
        inv = (T - PIVOT) @ self.R + PIVOT
        if self.slide or self.shake or self.turned:            # back to where it was before the nod, the shake or the turn slid it
            y, was, self.turned = inv.copy(), self.turned, 0.
            for _ in range(4 if not self.shake else 8):
                y = inv - (self._slid(y) - y)
            self.turned = was
            if was:
                y[:, 0] = self._outward(y[:, 0], y[:, 1])
            inv = y
        jaw = self.ex.pop('jaw', 0)
        self.stroke(inv, w, col, ends, clip=clip, tol=16)
        self.ex['jaw'] = jaw

    def neckwork(self, neck, cloth, over=False):
        P, c = self.P, self.P['col']
        for ln in P.get('neck_lines', []) if not over else []:
            q = smooth(ln['p'], 40); n = P['neck']
            s = np.clip(np.abs(q[:, 0]) / n['w'], 0, .99); zm, zr = (n['front'] + n['back']) / 2, (n['front'] - n['back']) / 2
            self.stroke(np.c_[q, zm + zr * np.sqrt(1 - s ** 2) + 1], ln.get('w', 1.6), c.get('line', INK), R=self.Rn, clip=neck, a=ln.get('a', 1))
        for g in P.get('clothes', []):
            if g.get('over') and not over or over and not g.get('over'):
                continue
            X = self.F.on_bust(smooth(g['p'], 80, g.get('closed', True)))
            if 'c' in g:
                self.poly(X, g['c'], np.maximum(cloth, 0) if g.get('on', 1) else None, R=self.Rb, seen=not self.hs)
            if g.get('w', 2):
                if g.get('closed', True):
                    X = np.vstack([X, X[:1]])
                self.stroke(X, g.get('w', 2), INK, g.get('ends', (1, 1)), R=self.Rb, clip=cloth)

    def glasses(self):
        P = self.P
        if 'glasses' not in P:
            return
        g = P['glasses']; F = self.F
        zr = g['z']; bow = g.get('bow', .0012)
        up = lambda p: pushed(np.c_[p, zr - bow * p[:, 0] ** 2], P.get('push', []))
        for sg in (-1, 1):
            rim = smooth([(sg * x, y) for x, y in g['rim']], 120, True)
            X = up(rim); R = np.vstack([X, X[:3]])
            if g.get('glint', .1):
                T = self.turn(X); vis = self.seen(T, 40)
                if vis.sum() > 30:
                    self.poly(X, g.get('lens', (255, 255, 255)), a=g.get('glint', .1), seen=False, clip=self.mask([SKIN, BEARD, HAIR, EARL, EARR]))
            self.stroke(R, g['w'], g['c'], (1, 1), tol=14)
            if g.get('edge'):
                self.stroke(R, g['edge'], INK, (1, 1), tol=14)
            a = up(np.array([[sg * g['arm'][0], g['arm'][1]]]))[0]
            e = P.get('ear', dict(y=30, z=-118)); b = pushed(np.array([[sg * (float(F.hw(e['y'])) + 3), g['arm'][2], e['z'] - 6]]), P.get('push', []))[0]
            t = np.linspace(0, 1, 50)[:, None]; mid = (a + b) / 2 + [sg * 7, 0, 0]
            arm = (1 - t) ** 2 * a + 2 * t * (1 - t) * mid + t ** 2 * b
            self.stroke(arm, g.get('arm_w', g['w']), g['c'], (1, 1), tol=7)
            if g.get('edge'):
                self.stroke(arm, g['edge'], INK, (1, 1), tol=7)
        br = up(smooth(g['bridge'], 30)); self.stroke(br, g.get('bar', g['w']), g['c'], (1, 1), tol=20)      # bar: half-rim glasses, the top bar thicker than the rim
        if g.get('edge'):
            self.stroke(br, g['edge'], INK, (1, 1), tol=20)


# ------------------------------------------------------------------------------------------------ people
def suit(shirt=(236, 238, 242), tie=(130, 36, 44), jacket_dark=(30, 33, 46), top=214, v=345, w=70):
    """A shirt, tie and lapels for the shoulders: a list for P['clothes']."""
    m = lambda p: [(-x, y) for x, y in p]
    col = [(w, top - 4), (w + 14, top + 12), (w + 6, top + 44), (w - 28, top + 72), (6, top + 42), (24, top + 26), (w - 14, top + 14)]
    lap = [(w + 12, top + 6), (w + 30, top + 30), (w + 40, top + 74), (w + 18, top + 78), (w + 24, top + 92), (10, v + 60), (0, v), (w - 14, top + 60), (w + 4, top + 34)]
    C = [dict(p=[(-w - 6, top - 8), (-w - 6, top - 8), (0, top + 6), (w + 6, top - 8), (w + 6, top - 8), (w + 14, top + 50), (0, v + 10), (0, v + 10), (-w - 14, top + 50)], c=shirt, w=0)]
    if tie:
        C += [dict(p=[(-11, top + 60), (-11, top + 60), (11, top + 60), (11, top + 60), (21, v + 20), (0, v + 40), (-21, v + 20)], c=tie, w=1.8),
              dict(p=[(-15, top + 40), (-15, top + 40), (15, top + 40), (15, top + 40), (10, top + 62), (10, top + 62), (-10, top + 62), (-10, top + 62)], c=tie, w=1.8)]
    C += [dict(p=q, c=shirt, w=2) for q in (col, m(col))]
    C += [dict(p=q, c=jacket_dark, w=2.2) for q in (m(lap), lap)]
    return C


def profile(crown, chin, tip=70, tipz=80, base=86, mouth=108, brow=48, jut=40):
    """The side view down the middle, from the heights read off the grid and how far the nose, brow and chin stand out."""
    p = [(crown, -90), (crown + 12, -30), (crown + 40, 8), (crown + 88, 30), (-62, 42), (-32, brow), (-8, brow - 10), (tip - 50, 52), (tip - 18, tipz - 10), (tip, tipz), (tip + 9, tipz - 9), (max(base, tip + 13), 53), (mouth - 7, 54), (mouth, 50), (mouth + 10, 51),
         (mouth + 22, 44), (chin - 26, jut + 3), (chin - 14, jut), (chin - 6, jut - 13), (chin, 5)]
    return [q for i, q in enumerate(p) if i == 0 or q[0] > p[i - 1][0]]


def both(d):
    """The other side of a face's brow or eye, mirrored: returns dict(L=, R=)."""
    m = lambda p: [(-x, y) for x, y in p]
    r = {k: (m(v) if k in ('p', 'up', 'lo') else [{**q, 'p': m(q['p'])} for q in v] if k == 'crease' else (-v[0], *v[1:]) if k == 'iris' else v) for k, v in d.items()}
    return dict(L=d, R=r)


def skull(crown):
    """The back of the head for a crown at this height."""
    return [(crown, -100), (crown + 35, -195), (crown + 85, -245), (-50, -262), (10, -250), (50, -228), (90, -192), (114, -174), (230, -146)]


def uniform(top=212, w=58, v=372, jumper=(50, 36, 48), robe=(30, 28, 33), trim=((122, 34, 42), (206, 158, 62)), tie=(122, 34, 42), stripe=(206, 158, 62)):
    """School uniform (Gryffindor by default): white collar, striped tie, V-neck jumper with its two trim bands, open robe."""
    m = lambda p: [(-x, y) for x, y in p]; Q = lambda *p: [q for q in p for _ in (0, 1)]
    vee = lambda d: [(w + 14 + d, top - 2), (w + 14 + d, top - 2), (w + 4 + d, top + 60), (0, v + d * 1.6), (0, v + d * 1.6), (-w - 4 - d, top + 60), (-w - 14 - d, top - 2), (-w - 14 - d, top - 2)]
    C = [dict(p=vee(17), c=trim[0], w=1.8), dict(p=vee(11), c=trim[1], w=0), dict(p=vee(5), c=trim[0], w=0), dict(p=vee(0), c=(238, 238, 236), w=1.8),
         dict(p=Q((-10, top + 62), (10, top + 62), (19, v + 30), (-19, v + 30)), c=tie, w=1.8)]
    C += [dict(p=Q((-a, y + 10), (a, y - 2), (a, y + 4), (-a, y + 16)), c=stripe, w=0) for y, a in ((top + 78, 11), (top + 108, 13), (top + 138, 15))]
    C += [dict(p=Q((-14, top + 42), (14, top + 42), (10, top + 63), (-10, top + 63)), c=tie, w=1.8)]
    col = [(w, top - 4), (w + 12, top + 10), (w + 8, top + 40), (w - 22, top + 78), (w - 22, top + 78), (6, top + 42), (24, top + 26), (w - 14, top + 14)]
    C += [dict(p=q, c=(238, 238, 236), w=2) for q in (col, m(col))]
    rb = [(w + 40, top + 6), (w + 40, top + 6), (w + 66, top + 40), (w + 74, top + 120), (w + 70, v + 80), (w + 70, v + 80), (300, v + 80), (300, v + 80), (300, top), (300, top)]
    return C + [dict(p=q, c=robe, w=2.2) for q in (rb, m(rb))]


def load(name, house=None, masked=False):
    if name.startswith('made-'):                              # an invented head put together by blocks_folk
        import blocks_folk
        return blocks_folk.made(name)
    d = os.path.join(REFS, name); ns = {}
    ns.update(os=os, REFS=REFS, suit=suit, uniform=uniform, profile=profile, both=both, skull=skull); exec(open(os.path.join(d, 'trace.py'), encoding='utf-8').read(), ns)
    P = ns['P']
    P.setdefault('house', True)                               # every head is in the finish Sam passed (23 Dec): eight early traces never asked for it, and drew blush, lashes and rimmed lips (Sam, 24 Dec, Mamdani: "drawn from a style I did not approve")
    if house is not None:
        P['house'] = house
    if masked:
        P['masked'] = True; P['col'] = {**P['col'], 'hair': P['knit']['c']}
    f = os.path.join(d, 'points.npy')
    P['points'] = np.load(f) if 'points' not in P else P['points']
    return P


def points(photo):
    """The person's own face points, turned straight, 100 units between the eyes."""
    import likeness as LK
    _, fs = LK.find_faces(photo); f = max(fs, key=lambda f: f['size'])
    A, yaw = LK.frontal(f['P'])
    r, l = (A[33] + A[133]) / 2, (A[362] + A[263]) / 2
    U = (A - (r + l) / 2) * 100 / np.linalg.norm(r - l); U[:, 1] *= -1
    return U, yaw


def align(path, S=3.0, box=(-220, -240, 220, 300)):
    import likeness as LK
    im = cv2.imread(path); _, fs = LK.find_faces(path); P = max(fs, key=lambda f: f['size'])['P']
    r, l = (P[33, :2] + P[133, :2]) / 2, (P[362, :2] + P[263, :2]) / 2
    m, d = (r + l) / 2, l - r; k = 100 / np.hypot(*d); a = np.arctan2(d[1], d[0])
    A = np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]) * k; t = -A @ m
    M = np.hstack([A * S, ((t - np.array(box[:2])) * S)[:, None]])
    return cv2.warpAffine(im, M, (int((box[2] - box[0]) * S), int((box[3] - box[1]) * S)), flags=cv2.INTER_CUBIC)


def grid(img, box, S, step=10):
    o = img.copy()
    for ax in (0, 1):
        for v in range(int(np.ceil(box[ax] / step) * step), int(box[ax + 2]) + 1, step):
            q = int((v - box[ax]) * S); big = v % (5 * step) == 0; ov = o.copy()
            p = ((q, 0), (q, o.shape[0])) if ax == 0 else ((0, q), (o.shape[1], q))
            cv2.line(ov, *p, (0, 255, 255) if big else (150, 200, 200), 1); o = cv2.addWeighted(ov, .7 if big else .3, o, .3 if big else .7, 0)
            if big:
                cv2.putText(o, str(v), (q + 2, 12) if ax == 0 else (2, q - 2), 0, .42, (0, 255, 0), 1)
    return o


if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'grid':
        box = tuple(float(v) for v in a[3].split(',')) if len(a) > 3 else (-220, -240, 220, 300); S = float(a[4]) if len(a) > 4 else 3
        cv2.imwrite(a[2], grid(align(a[1], S, box), box, S, 10 if S < 8 else 5))
    elif a and a[0] == 'points':
        U, yaw = points(a[1]); os.makedirs(os.path.join(REFS, a[2]), exist_ok=True); np.save(os.path.join(REFS, a[2], 'points.npy'), U.astype(np.float32)); print('points saved; the photo is turned', round(yaw, 1), 'degrees')
    else:
        print(__doc__)
