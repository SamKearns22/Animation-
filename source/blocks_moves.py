#!/usr/bin/env python3
"""MAP  blocks_moves: how the blocks_body people move (building-blocks trial, job C, Dec 2026). A trial: no film uses it.

A MOVE is frames at 24 a second: where the hips are and how every bone is turned. Most are LEARNED from a real person's
recorded movement (blocks_mocap); what no recording has (a trip's landing, a stagger, a shove) is POSED from key poses.
Both become the same thing, so they join, and the same steps make either ready for any build:

  learn ........... a stretch of a recording -> a move, kept in blocks_moves.npz (only its bones)
  Move ............ cut, turn, place, mirror, retime (hold the strong poses, hurry between), push (stronger poses)
  join ............ one move into the next with no jump: the difference at the join dies away over a few drawings
  posed ........... a move from key poses, eased through time
  fit ............. a move onto one person: their own bones, planted feet and hands that do not slide, nothing in the floor
  play ............ cloth and hair stepped along, then drawings: 12 a second, each held for two pictures

    python3 source/blocks_moves.py learn FOLDER [NAME ...]     from the recordings LEARNED names, in FOLDER
    python3 source/blocks_moves.py strip OUT.jpg WHO MOVE [n] [yaw]
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blocks_body as BB                          # noqa: E402
from blocks_body import B, BONES, PARENT, SG, between, frame, joints, unit   # noqa: E402

FPS = 24
STORE = os.path.join(HERE, 'blocks_moves.npz')
NB = len(BONES)


# ------------------------------------------------------------------------------------------------ turns through time
def R2q(R):
    from scipy.spatial.transform import Rotation as Ro
    return Ro.from_matrix(np.asarray(R).reshape(-1, 3, 3)).as_quat().reshape(np.shape(R)[:-2] + (4,))


def q2R(q):
    from scipy.spatial.transform import Rotation as Ro
    return Ro.from_quat(np.asarray(q).reshape(-1, 4)).as_matrix().reshape(np.shape(q)[:-1] + (3, 3))


def logR(R):
    from scipy.spatial.transform import Rotation as Ro
    return Ro.from_matrix(np.asarray(R).reshape(-1, 3, 3)).as_rotvec().reshape(np.shape(R)[:-1])


def expR(v):
    from scipy.spatial.transform import Rotation as Ro
    return Ro.from_rotvec(np.asarray(v, float).reshape(-1, 3)).as_matrix().reshape(np.shape(v) + (3,))


def unroll(q):
    """Quaternions through time with no sign flips."""
    q = q.copy()
    for i in range(1, len(q)):
        f = (q[i] * q[i - 1]).sum(-1, keepdims=True) < 0
        q[i] = np.where(f, -q[i], q[i])
    return q


def smooth(u):
    u = np.clip(u, 0, 1)
    return u * u * (3 - 2 * u)


# ------------------------------------------------------------------------------------------------ a move
def limb(m, bone):
    """The way an upper arm or a thigh points, down its length, one arrow a picture."""
    R = m.R[:, B[bone]]
    return -R[:, :, 1] if bone.startswith('thigh') else R[:, :, 0] * (1 if bone.endswith('L') else -1)


def joints_side(m, sd):
    """From the hips' middle out to this side's hip, one arrow a picture (the pelvis's own sideways axis)."""
    return m.R[:, B['pelvis']][:, :, 0] * (1 if sd == 'L' else -1)


class Move:
    def __init__(self, root, R, grip=None, face=None, src=None):
        self.root, self.R = np.asarray(root, float), np.asarray(R, float)
        n = len(self.root)
        g = np.array([BB.GRIP['loose'], BB.GRIP['loose']], float)
        self.grip = np.repeat(g[None], n, 0) if grip is None else np.asarray(grip, float)
        self.face = face or [dict() for _ in range(n)]
        self.src = src

    def __len__(self):
        return len(self.root)

    def copy(self):
        return Move(self.root.copy(), self.R.copy(), self.grip.copy(), [dict(f) for f in self.face], self.src)

    def cut(self, a, b):
        i, j = int(round(a * FPS)), int(round(b * FPS)) + 1
        return Move(self.root[i:j], self.R[i:j], self.grip[i:j], self.face[i:j], self.src)

    def yaw(self, i=0):
        z = self.R[i, B['pelvis']] @ np.array([0, 0, 1.0])
        if math.hypot(z[0], z[2]) < .35:                                  # lying: go by the spine
            y = self.R[i, B['pelvis']] @ np.array([0, 1.0, 0])
            z = y * (1 if z[1] < 0 else -1)
        return math.degrees(math.atan2(z[0], z[2]))

    def turn(self, deg, about=None):
        Y = BB.Ry(deg)
        p = self.root[0] * [1, 0, 1] if about is None else np.asarray(about, float)
        m = self.copy()
        m.root = (self.root - p) @ Y.T + p
        m.R = Y @ self.R
        return m

    def shift(self, d):
        m = self.copy()
        m.root = m.root + np.asarray(d, float)
        return m

    def place(self, x=0., z=0., yaw=None, i=0):
        """Put drawing i at (x, z) on the floor, facing yaw (0: towards us, 90: to our right)."""
        m = self if yaw is None else self.turn(yaw - self.yaw(i))
        return m.shift([x - m.root[i, 0], 0, z - m.root[i, 2]])

    def mirror(self):
        """The same move the other way round (left and right swapped)."""
        m = self.copy()
        X = np.diag([-1.0, 1, 1])
        m.root = self.root * [-1, 1, 1]
        Q = X @ self.R @ X
        for n in BONES:
            o = n[:-1] + ('R' if n[-1] == 'L' else 'L') if n[-1] in 'LR' and n[:-1] in ('clav', 'uarm', 'farm', 'hand', 'thigh', 'shin', 'foot') else n
            m.R[:, B[n]] = Q[:, B[o]]
        m.grip = self.grip[:, ::-1].copy()
        return m

    def at(self, t):
        """The move at times t (in its own pictures, fractions allowed)."""
        t = np.clip(np.asarray(t, float), 0, len(self) - 1)
        i = np.minimum(t.astype(int), len(self) - 2) if len(self) > 1 else np.zeros(len(t), int)
        u = (t - i)[:, None]
        j = np.minimum(i + 1, len(self) - 1)
        q = unroll(R2q(self.R))
        a, b = q[i], q[j]
        b = np.where((a * b).sum(-1, keepdims=True) < 0, -b, b)
        q = a * (1 - u[..., None]) + b * u[..., None]
        q /= np.linalg.norm(q, axis=-1, keepdims=True)
        return Move(self.root[i] * (1 - u) + self.root[j] * u, q2R(q), self.grip[i] * (1 - u[..., None]) + self.grip[j] * u[..., None], [dict(self.face[k]) for k in np.round(t).astype(int)], self.src)

    def retime(self, keys):
        """keys: (time in the move, time it should happen), s: smooth between, never backwards. A strong pose is held by
        giving two keys close together in the move and further apart in the result."""
        from scipy.interpolate import PchipInterpolator
        a, b = np.array(keys, float).T
        if a[-1] > (len(self) - 1) / FPS + .25:                            # handed over the wrong way round, a slower walk played faster and then stood still (29 Dec)
            raise ValueError(f'retime: asked for {a[-1]:.2f} s into a move only {(len(self) - 1) / FPS:.2f} s long: each key is (time in the move, time it should happen); to slow a whole move use slower()')
        T = np.arange(b[0], b[-1] + 1e-6, 1 / FPS)
        return self.at(PchipInterpolator(b, a)(T) * FPS)

    def slower(self, k):
        """The whole move k times as long (k under 1: quicker). The one way to pace a move: no keys to hand over the wrong way round."""
        L = (len(self) - 1) / FPS
        return self if abs(k - 1) < 1e-6 else self.retime([(0, 0), (L, L * k)])

    def local(self):
        L = self.R.copy()
        for n, p in PARENT.items():
            if p:
                L[:, B[n]] = np.swapaxes(self.R[:, B[p]], -1, -2) @ self.R[:, B[n]]
        return L

    def plain(self, body=.35, arms=.6, sway=.25, bounce=.6, apart=4.5, arm_out=9):
        """A plain, deadpan walk (Sam, 23 Dec: "a bit too jolly and swaying"): the body straight up its own path. body, arms: how much of each
        bone's swing away from its average is kept; sway, bounce: how much of the hips' side-to-side and up-and-down is kept. The legs stride as recorded,
        but each foot lands under its own hip (apart: degrees outward; no catwalk crossing) and neither arm flicks out wider than arm_out degrees."""
        L, out = self.local(), self.copy()
        q = unroll(R2q(L))
        for n, k in [(b, body) for b in ('pelvis', 'abdomen', 'chest', 'neck', 'head', 'clavL', 'clavR')] + [(b, arms) for b in ('uarmL', 'uarmR', 'farmL', 'farmR')]:
            i = B[n]
            m = q[:, i].mean(0)
            M = q2R((m / np.linalg.norm(m))[None])[0]
            L[:, i] = M @ expR(logR(M.T @ L[:, i]) * k)
        legs = [B[b + s] for b in ('thigh', 'shin', 'foot') for s in 'LR']
        keep = self.R[:, legs].copy()
        out.R = self._from_local(L).R
        out.R[:, legs] = keep
        go = (self.root[-1] - self.root[0]) * [1, 0, 1]
        if np.linalg.norm(go) > .3:
            side = np.cross([0, 1, 0], go / np.linalg.norm(go))
            s = (self.root - self.root[0]) @ side
            out.root = self.root - np.outer(s * (1 - sway), side)
            fwd = go / np.linalg.norm(go)
            for sd in 'LR':
                own = np.sign(((joints_side(out, sd)) @ side).mean()) or 1.0        # which way is outward for this limb
                w = limb(out, 'uarm' + sd) + limb(out, 'farm' + sd)      # the way the whole arm points, shoulder to wrist
                lat = np.degrees(np.arctan2(own * (w @ side), -w[:, 1]))
                roll = lambda deg: np.array([expR(fwd * np.radians(d) * own) for d in deg])
                over = -np.maximum(0, lat - arm_out) * .8
                tryR = roll(over)
                if (own * ((tryR @ w[..., None])[..., 0] @ side)).mean() > (own * (w @ side)).mean():
                    tryR = np.swapaxes(tryR, -1, -2)
                for b in ('uarm', 'farm', 'hand'):
                    out.R[:, B[b + sd]] = tryR @ out.R[:, B[b + sd]]
                v = limb(out, 'thigh' + sd)
                T = roll(np.full(len(self), apart))
                if (own * ((T @ v[..., None])[..., 0] @ side)).mean() < (own * (v @ side)).mean():
                    T = np.swapaxes(T, -1, -2)
                for b in ('thigh', 'shin'):
                    out.R[:, B[b + sd]] = T @ out.R[:, B[b + sd]]
        else:
            out.root = self.root.copy()
        y = out.root[:, 1]
        out.root[:, 1] = y.mean() + (y - y.mean()) * bounce
        return out

    def push(self, k=1.25, bones=('abdomen', 'chest', 'neck', 'head', 'clavL', 'clavR', 'uarmL', 'uarmR', 'farmL', 'farmR'), win=None):
        """Stronger poses: each bone's bend away from its own average (over win seconds, or the whole move) grows by k."""
        L = self.local()
        q = unroll(R2q(L))
        for n in bones:
            i = B[n]
            if win:
                from scipy.ndimage import gaussian_filter1d
                m = gaussian_filter1d(q[:, i], win * FPS / 2, axis=0, mode='nearest')
            else:
                m = np.repeat(q[:, i].mean(0)[None], len(q), 0)
            M = q2R(m / np.linalg.norm(m, axis=-1, keepdims=True))
            v = logR(np.swapaxes(M, -1, -2) @ L[:, i])
            L[:, i] = M @ expR(v * k)
        return self._from_local(L)

    def _from_local(self, L):
        m = self.copy()
        for n, p in PARENT.items():
            m.R[:, B[n]] = m.R[:, B[p]] @ L[:, B[n]] if p else L[:, B[n]]
        return m

    def add(self, bone, fn, kids=True):
        """Turn a bone (and all it carries) by fn(seconds) -> (x, y, z) degrees about the body's own axes."""
        L = self.local()
        for t in range(len(self)):
            x, y, z = fn(t / FPS)
            L[t, B[bone]] = L[t, B[bone]] @ (BB.Rz(z) @ BB.Ry(y) @ BB.Rx(x))
        return self._from_local(L)

    def hands(self, L=None, R=None):
        """Finger shapes: a name, or keys [(seconds, name)]."""
        m = self.copy()
        for j, v in ((0, L), (1, R)):
            if v is None:
                continue
            ks = [(0, v)] if isinstance(v, str) else v
            T = np.arange(len(self)) / FPS
            G = np.array([BB.GRIP[n] for _, n in ks], float)
            for c in range(4):
                m.grip[:, j, c] = np.interp(T, [k[0] for k in ks], G[:, c])
        return m

    def mood(self, keys):
        """The face through time: [(seconds, dict of FACE numbers)], eased between; missing numbers are the calm face's."""
        m = self.copy()
        names = sorted({n for _, d in keys for n in d})
        T = np.arange(len(self)) / FPS
        for n in names:
            v = [d.get(n, BB.FACE.get(n, BB.FACE['open'])) for _, d in keys]
            x = np.interp(T, [k[0] for k in keys], v)
            for i in range(len(self)):
                m.face[i][n] = float(x[i])
        return m

    def hold(self, seconds, drift=0.0):
        """The last pose held on (a breath's drift keeps it alive)."""
        n = int(round(seconds * FPS))
        m = self.at(np.r_[np.arange(len(self)), np.full(n, len(self) - 1)])
        if drift:
            for i in range(n):
                a = drift * math.sin(i / FPS * 2 * math.pi / 3.2)
                for b in ('chest', 'neck', 'head', 'uarmL', 'uarmR'):
                    m.R[len(self) + i, B[b]] = BB.Ry(m.yaw(-1)) @ BB.Rx(a) @ BB.Ry(-m.yaw(-1)) @ m.R[len(self) + i, B[b]]
        return m


def join(a, b, over=.35, place=True, turn=True):
    """a, then b carrying on from where a ended: b is set down there facing the same way, and what is still different at the
    join (pose and speed) dies away over `over` seconds."""
    if place:
        if turn:
            b = b.turn(a.yaw(-1) - b.yaw(0))
        b = b.shift((a.root[-1] - b.root[0]) * [1, 0, 1])
    b = b.copy()
    n = min(len(b) - 1, max(2, int(round(over * FPS))))
    d0 = logR(a.R[-1] @ np.swapaxes(b.R[0], -1, -2))
    v = lambda m, i, j: logR(m.R[j] @ np.swapaxes(m.R[i], -1, -2))
    dv = (v(a, -2, -1) - v(b, 0, 1)) if len(a) > 1 and len(b) > 1 else np.zeros_like(d0)
    p0 = a.root[-1] - b.root[0]
    pv = (a.root[-1] - a.root[-2]) - (b.root[1] - b.root[0]) if len(a) > 1 and len(b) > 1 else np.zeros(3)
    dv, pv = np.clip(dv, -.25, .25), np.clip(pv, -.12, .12)
    for i in range(n):
        u = i / n
        w = 1 - (10 * u ** 3 - 15 * u ** 4 + 6 * u ** 5)
        s = i * (1 - u) ** 3                              # the speed left over runs out
        b.R[i] = expR(d0 * w + dv * s) @ b.R[i]
        b.root[i] = b.root[i] + p0 * w + pv * s
        b.grip[i] = b.grip[i] + (a.grip[-1] - b.grip[0]) * w
    return Move(np.vstack([a.root, b.root[1:]]), np.concatenate([a.R, b.R[1:]]), np.concatenate([a.grip, b.grip[1:]]), [dict(f) for f in a.face] + [dict(f) for f in b.face[1:]], a.src)


def posed(keys):
    """A move from key poses [(seconds, frame, ease)]: ease 'in' slams into the key, 'out' leaves it slowly, None: eased."""
    from scipy.interpolate import PchipInterpolator
    T = np.array([k[0] for k in keys], float)
    q = unroll(np.array([R2q(k[1]['R']) for k in keys]))
    t = np.arange(T[0], T[-1] + 1e-6, 1 / FPS)
    u = np.zeros(len(t))
    for i in range(len(keys) - 1):
        m = (t >= T[i]) & (t <= T[i + 1])
        x = (t[m] - T[i]) / (T[i + 1] - T[i])
        e = keys[i + 1][2] if len(keys[i + 1]) > 2 else None
        u[m] = i + (x ** 2.2 if e == 'in' else 1 - (1 - x) ** 2.2 if e == 'out' else x if e == 'line' else smooth(x))
    I = np.arange(len(keys))
    f = lambda V: PchipInterpolator(I, V, axis=0)(u) if len(keys) > 1 else np.repeat(V, len(t), 0)
    Q = f(q)
    Q /= np.linalg.norm(Q, axis=-1, keepdims=True)
    G = f(np.array([[k[1]['grip'][s] for s in 'LR'] for k in keys], float))
    return Move(f(np.array([k[1]['root'] for k in keys], float)), q2R(Q), G)


def _limb(d, up):
    """A bone's turn from the way it points (x) and the way its thumb side faces (z)."""
    x = unit(d)
    z = np.asarray(up, float) - x * float(np.dot(up, x))
    if np.linalg.norm(z) < 1e-3:
        z = np.cross(x, (0, 1.0, .01))
    z = unit(z)
    return x, np.cross(z, x), z


def pose(root=(0, .945, 0), spine=0, yaw=0, twist=0, roll=0, head=None, legL=(0, 0), legR=(0, 0), armL=(5, -10), armR=(5, -10), out=(8, 8), splay=(4, 4), turnout=(8, 8), footL=None, footR=None,
         anL=None, anR=None, handL=None, handR=None, palmL=None, palmR=None, g=None, gL='loose', gR='loose', pole=None):
    """A key pose, facing +z, in degrees off the plumb line. spine: how far the hips, waist and chest tip forward (one
    number or three); yaw: the hips' turn; twist: the chest's turn against them; roll: the hips' and chest's tip to the own
    left; head: (nod, turn, tilt) or the nod; legL (thigh, shin): forward of straight down; armL (upper, fore): 0 hanging,
    90 straight out ahead, 180 up; out: arms away from the side; footL: the sole's pitch (+ heel up). anL / handL: a place to put
    the ankle / wrist (from the floor point under the pose); palmL: (the way the fingers point, the way the palm faces)."""
    F = frame()
    R = F['R']
    sp = np.broadcast_to(np.asarray(spine, float), 3) if np.ndim(spine) == 0 else np.asarray(spine, float)
    rl = np.broadcast_to(np.asarray(roll, float), 2) if np.ndim(roll) == 0 else np.asarray(roll, float)
    Y = BB.Ry
    R[B['pelvis']] = Y(yaw) @ BB.Rz(-rl[0]) @ BB.Rx(sp[0])
    R[B['abdomen']] = Y(yaw + twist * .5) @ BB.Rz(-(rl[0] + rl[1]) / 2) @ BB.Rx(sp[1])
    C = R[B['chest']] = Y(yaw + twist) @ BB.Rz(-rl[1]) @ BB.Rx(sp[2])
    h = (head, 0, 0) if head is None or np.ndim(head) == 0 else tuple(head) + (0,) * (3 - len(head))
    nod = sp[2] * .5 if h[0] is None else h[0]
    R[B['head']] = Y(yaw + twist * .6 + h[1]) @ BB.Rz(-h[2]) @ BB.Rx(nod)
    R[B['neck']] = BB.ortho(R[B['head']] + C)
    for j, s in enumerate('LR'):
        sg = SG[s]
        R[B['clav' + s]] = C
        lg, ar = (legL, legR)[j], (armL, armR)[j]
        T = Y(yaw)
        R[B['thigh' + s]] = T @ BB.Rz(sg * splay[j]) @ BB.Rx(-lg[0])
        R[B['shin' + s]] = T @ BB.Rz(sg * splay[j] * .6) @ BB.Rx(-lg[1])
        ft = (footL, footR)[j]
        R[B['foot' + s]] = T @ Y(sg * turnout[j]) @ BB.Rx(0 if ft is None else ft)
        Ca = Y(yaw + twist)
        for b, p, o in (('uarm', ar[0], out[j]), ('farm', ar[1], out[j] * (.4 if len(ar) < 3 else 1)), ('hand', ar[1], out[j] * .4)):
            if b == 'farm' and len(ar) > 2:
                o = ar[2]
            pr, oo = math.radians(p), math.radians(o)
            d = Ca @ np.array([sg * math.sin(oo), -math.cos(oo) * math.cos(pr), math.cos(oo) * math.sin(pr)])
            x, y, z = _limb(d, Ca @ np.array([0, math.sin(pr), math.cos(pr)]))
            R[B[b + s]] = np.stack([x * sg, -np.cross(x * sg, z), z], 1)
    F['root'] = np.asarray(root, float)
    F['grip'] = {'L': BB.GRIP[g or gL], 'R': BB.GRIP[g or gR]}
    for s, an, hd, pl in (('L', anL, handL, palmL), ('R', anR, handR, palmR)):
        if an is not None:
            BB.reach(F, '_rec', 'leg' + s, an)
        if hd is not None:
            BB.reach(F, '_rec', 'arm' + s, hd, pole=None if pole is None else pole[s])
        if pl is not None:
            x, y, z = _limb(pl[0], np.cross(np.asarray(pl[0], float), np.asarray(pl[1], float)) * SG[s])
            R[B['hand' + s]] = np.stack([x * SG[s], -np.cross(x * SG[s], z), z], 1)
        elif hd is not None:
            R[B['hand' + s]] = R[B['farm' + s]].copy()
    return F


def turned(F, yaw=0, x=0, z=0):
    """A key pose turned and set down elsewhere."""
    Y = BB.Ry(yaw)
    return dict(F, root=Y @ F['root'] + [x, 0, z], R=Y @ F['R'])


def key(m, i=0):
    """Drawing i of a move, as a frame."""
    return dict(root=m.root[i].copy(), R=m.R[i].copy(), grip={'L': tuple(m.grip[i, 0]), 'R': tuple(m.grip[i, 1])}, face=dict(BB.FACE, **m.face[i]))


# ------------------------------------------------------------------------------------------------ learning from a recording
def learn(name, path, t0, t1, low=None, settle=False):
    """low: the height of the ground in the recording, when it is known (a climb); else found."""
    import blocks_mocap as M
    P, R, par, fps = M.recording(path, FPS)
    bd = M.recording.bind
    mp = dict(pelvis='hip', abdomen='abdomen', chest='chest', neck='neck', head='head')
    rest = {}
    for s in 'LR':
        l = s.lower()
        mp.update({'clav' + s: l + 'Collar', 'uarm' + s: l + 'Shldr', 'farm' + s: l + 'ForeArm', 'hand' + s: l + 'Hand', 'thigh' + s: l + 'Thigh', 'shin' + s: l + 'Shin', 'foot' + s: l + 'Foot'})
        x = np.array([SG[s], 0, 0])
        d = np.array([0, -1.0, 0])
        rest.update({'uarm' + s: (x, bd[l + 'ForeArm'] - bd[l + 'Shldr']), 'farm' + s: (x, bd[l + 'Hand'] - bd[l + 'ForeArm']), 'hand' + s: (x, bd[l + 'Mid1'] - bd[l + 'Hand']),
                     'thigh' + s: (d, bd[l + 'Shin'] - bd[l + 'Thigh']), 'shin' + s: (d, bd[l + 'Foot'] - bd[l + 'Shin'])})
    a, b = max(1, int(t0 * FPS)), min(len(P['hip']), int(t1 * FPS) + 1)
    out = np.zeros((b - a, NB, 3, 3))
    for n, src in mp.items():
        C = between(*rest[n]) if n in rest else np.eye(3)
        out[:, B[n]] = R[src][a:b] @ C
    root = (P['lThigh'][a:b] + P['rThigh'][a:b]) / 2
    # the recording's own floor: as low as this person's soles (or knees, hands, back) get. settle: people recorded on a
    # raised mat: the ground is wherever the lowest part of them is, moment by moment
    pts = [P[l + 'Foot'][a:b, 1] + (R[l + 'Foot'][a:b] @ np.array([0, -.085, z]))[:, 1] for l in 'lr' for z in (.115, -.055)]
    pts += [P[l + 'Shin'][a:b, 1] - .055 for l in 'lr'] + [P[l + 'Hand'][a:b, 1] - .02 for l in 'lr'] + [root[:, 1] - .10, P['chest'][a:b, 1] - .12, P['neck'][a:b, 1] - .08, P['head'][a:b, 1] - .10]
    lowest = np.min(pts, 0)
    if settle:
        from scipy.ndimage import gaussian_filter1d, minimum_filter1d
        root[:, 1] -= gaussian_filter1d(minimum_filter1d(lowest, 5, mode='nearest'), 3, mode='nearest')
    else:
        root[:, 1] -= np.percentile(lowest, 10) if low is None else low
    # some recordings wear the head tipped back all through: that is the marker cap, not the person
    rel = np.swapaxes(out[:, B['chest']], -1, -2) @ out[:, B['head']]
    tip = np.degrees(np.arctan2(-rel[:, 2, 1], rel[:, 1, 1]))
    roll = np.degrees(np.arctan2(rel[:, 0, 1], rel[:, 1, 1]))
    ok = out[:, B['chest'], 1, 1] > .94                    # judged only while they stand upright
    t_, r_ = (float(np.median(tip[ok])), float(np.median(roll[ok]))) if ok.sum() > 8 else (0., 0.)
    if t_ > 6 or abs(r_) > 6:
        fixr = BB.Rx(max(0, t_)) @ BB.Rz(r_)
        out[:, B['head']] = out[:, B['head']] @ fixr
        out[:, B['neck']] = out[:, B['neck']] @ BB.Rx(max(0, t_) * .5)
        print('  head tipped back', round(t_), 'and to the side', round(r_), 'on average: taken out')
    print(name, b - a, 'pictures')
    return {name + '.root': root.astype(np.float32), name + '.q': R2q(out).astype(np.float32), name + '.src': np.array(f'{os.path.basename(path)[:-4]} {t0}-{t1}')}


def keep(new):
    """Put learned moves in the store: one writer at a time, and the file is swapped in whole."""
    import fcntl
    with open('/tmp/blocks_moves.lock', 'w') as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        store = dict(np.load(STORE)) if os.path.exists(STORE) else {}
        for d in new:
            store.update(d)
        tmp = STORE[:-4] + f'.{os.getpid()}.npz'
        np.savez_compressed(tmp, **store)
        os.replace(tmp, STORE)


# every move learned so far: name -> (recording, from, to, 'settle' for people recorded on a raised mat)
LEARNED = {
    'walk': ('07_01', .1, 9), 'run': ('09_01', .1, 9), 'runstop': ('143_02', .06, 1.7), 'stumble': ('104_13', .1, 4.6), 'skidstop': ('127_05', .06, 3.2), 'diveroll': ('127_23', .06, 2.9),
    'jumpover': ('127_25', .06, 1.9), 'getup_front': ('140_01', .3, 6.9, 'settle'), 'getup_side': ('139_16', .3, 5.4, 'settle'), 'getup_back': ('139_18', .2, 6, 'settle'), 'sitstand': ('113_15', .1, 20),
    'sitdown': ('143_18', .1, 20), 'lift': ('115_06', .1, 9), 'pitch': ('124_01', .1, 9), 'throw': ('113_24', .1, 12), 'spin': ('05_11', 1.0, 2.9), 'pirouette': ('05_10', .1, 20), 'over': ('143_17', .1, 6),
    'kick': ('135_07', 5.2, 7.4), 'backstep': ('143_39', .4, 4.2), 'punches': ('144_20', .5, 18), 'punches2': ('144_13', .5, 16),
    'sad': ('142_05', 1.5, 8), 'joy': ('142_09', .8, 6), 'fear': ('142_16', 26, 37), 'laugh': ('14_18', 5, 14), 'laugh2': ('13_15', 12.4, 18.6), 'sneak': ('142_22', 1, 9), 'shrug': ('141_21', .1, 2.3), 'shy': ('142_19', 1, 8)}


def learn_all(folder, names=None):
    from multiprocessing import Pool
    jobs = [(n, os.path.join(folder, v[0] + '.fbx'), v[1], v[2], None, len(v) > 3) for n, v in LEARNED.items() if not names or n in names]
    with Pool(4) as po:
        keep(po.starmap(learn, jobs))


_S = {}


def move(name):
    if not _S:
        _S.update(np.load(STORE))
    q = _S[name + '.q'].astype(float)
    return Move(_S[name + '.root'], q2R(q / np.linalg.norm(q, axis=-1, keepdims=True)), src=str(_S[name + '.src']))


LEG = .945                                                # a recorded person's hips above the floor, standing


# ------------------------------------------------------------------------------------------------ onto one person
def _runs(on, least=2, gap=1):
    """Stretches of True, short gaps closed, very short stretches dropped: [(first, last)]."""
    out, i, n = [], 0, len(on)
    while i < n:
        if on[i]:
            j = i
            while j + 1 < n and (on[j + 1] or any(on[j + 1:j + 2 + gap])):
                j += 1
            if j - i + 1 >= least:
                out.append((i, j))
            i = j + 1
        i += 1
    return out


def _spread(off, runs, n):
    """Corrections known inside the runs, eased across what lies between them."""
    out = np.zeros((n, off.shape[1]))
    known = np.zeros(n, bool)
    for a, b in runs:
        out[a:b + 1], known[a:b + 1] = off[a:b + 1], True
    if not known.any():
        return out
    K = np.nonzero(known)[0]
    for i in range(n):
        if known[i]:
            continue
        p, q = K[K < i], K[K > i]
        if len(p) and len(q):
            u = smooth((i - p[-1]) / (q[0] - p[-1]))
            out[i] = out[p[-1]] * (1 - u) + out[q[0]] * u
        else:
            e = p[-1] if len(p) else q[0]
            out[i] = out[e]
    return out


def tracks(who, F, toe=6, width=.078, droop=.72):
    """Tidy feet for a walk (Sam, 23 Dec: "Feet positioning is a bit loose and sloppy"). The frames of fit(), each foot put on its own straight line along the path:
    the same width apart at every step, the toes always turned out by toe degrees and never twisting in the air; a lifted foot hangs droop as steeply as recorded."""
    k = BB.CAST[who]['size']
    n = len(F)
    r = np.array([f['root'] for f in F])[:, [0, 2]]
    i = np.arange(n) - (n - 1) / 2
    go = (r * i[:, None]).sum(0)
    if n < 6 or np.linalg.norm(go) / (i @ i) * (n - 1) < .3:              # going nowhere: nothing to line up
        return F
    u = go / np.linalg.norm(go)
    c = r.mean(0)
    side = np.array([u[1], -u[0]])                                       # to the walker's own left
    head = math.degrees(math.atan2(u[0], u[1]))
    for f in F:
        J = joints(who, f)
        for sd, g in (('L', 1), ('R', -1)):
            b = B['foot' + sd]
            z = f['R'][b][:, 2]
            pitch = math.degrees(math.atan2(-z[1], z[0] * u[0] + z[2] * u[1]))
            old = J['ball' + sd]
            low = min(old[1], J['heel' + sd][1])
            f['R'][b] = BB.Ry(head + g * toe) @ BB.Rx(pitch * (droop if pitch > 25 else 1 - (1 - droop) * max(0, pitch) / 25))
            along = (old[[0, 2]] - c) @ u
            for nm in ('thigh', 'shin'):                                 # the knee bends straight ahead, never bowed out to the side
                y = -f['R'][B[nm + sd]][:, 1]
                f['R'][B[nm + sd]] = BB.Ry(head + g * toe * .5) @ BB.Rx(-math.degrees(math.atan2(y[0] * u[0] + y[2] * u[1], -y[1])))
            x, zz = c + u * along + side * g * width * k
            q = joints(who, f)
            a = q['an' + sd] - q['ball' + sd] + np.array([x, old[1], zz])
            a[1] += max(0, low - (a[1] + min(q['ball' + sd][1], q['heel' + sd][1]) - q['an' + sd][1]))        # no lower than it was
            BB.reach(f, who, 'leg' + sd, a)
    return F


def fit(who, m, floor=0.0, plant=True, hands=True, scale=True, keepoff=True, ground=None, speed=.55):
    """The move on one person: [frame]. Feet (and hands) that are still near the ground are nailed there; the legs follow.
    ground: a function (x, z) -> height of what is stood on (steps, a box), else the flat floor."""
    from scipy.ndimage import gaussian_filter1d
    s = BB.CAST[who]
    k = s['size']
    leg = (s['thigh'] + s['shin'] + s['ankle'] + s.get('heel', 0)) * k
    r = leg / LEG if scale else 1.0
    n = len(m)
    F = [key(m, i) for i in range(n)]
    c0 = m.root[0] * [1, 0, 1]
    for i, f in enumerate(F):
        f['root'] = (f['root'] - c0) * r + c0 if scale is True else f['root']
        f['floor'] = floor
    g = ground or (lambda x, z: floor)
    J = [joints(who, f) for f in F]
    fix = {}
    m.contacts = {}
    for sd in 'LR':
        ball, heel = np.array([j['ball' + sd] for j in J]), np.array([j['heel' + sd] for j in J])
        gb, gh = np.array([g(p[0], p[2]) for p in ball]), np.array([g(p[0], p[2]) for p in heel])
        sp = lambda P: np.linalg.norm(np.gradient(P, axis=0), axis=1) * FPS if n > 2 else np.zeros(n)
        lo = min(0.0, np.percentile(np.minimum(ball[:, 1] - gb, heel[:, 1] - gh), 8))
        cb = (ball[:, 1] - gb < .055 + max(0, lo)) & (sp(ball) < speed)
        ch = (heel[:, 1] - gh < .055 + max(0, lo)) & (sp(heel) < speed)
        runs = _runs(cb | ch) if plant else []
        off = np.zeros((n, 3))
        for a, b in runs:
            ib = [i for i in range(a, b + 1) if cb[i]] or list(range(a, b + 1))
            i0 = ib[len(ib) // 2]
            tgt = np.median(ball[ib], 0)
            tgt[1] = g(tgt[0], tgt[2])
            for i in range(a, b + 1):
                off[i] = tgt - ball[i]
                if i < ib[0]:                             # the heel lands first and the foot rolls down onto the ball
                    off[i] = heel[ib[0]] + (tgt - ball[ib[0]]) - heel[i]
                    off[i][1] = g(*heel[i][[0, 2]]) - heel[i][1]
        fix[sd] = _spread(off, runs, n)
        m.contacts[sd] = (runs, cb, ch)
        for i in range(n):                                # a foot flat on the ground is really flat
            pitch = -F[i]['R'][B['foot' + sd]][1, 2]
            if cb[i] and ch[i] and abs(pitch) < .30:
                z = F[i]['R'][B['foot' + sd]][:, 2]
                yw = math.degrees(math.atan2(z[0], z[2]))
                w = 1 - max(0, abs(pitch) - .16) / .14
                F[i]['R'][B['foot' + sd]] = BB.ortho(F[i]['R'][B['foot' + sd]] * (1 - w) + BB.Ry(yw) * w)
    # ankles go where the planted soles need them; the hips come down if a leg would have to stretch
    A = {}
    drop = np.zeros(n)
    for i in range(n):
        j = joints(who, F[i])
        for sd in 'LR':
            t = J[i]['ball' + sd] + fix[sd][i]
            a = j['an' + sd] - j['ball' + sd] + t
            lowest = min(t[1] - g(t[0], t[2]), (j['heel' + sd] - j['ball' + sd] + t)[1] - g(*(j['heel' + sd] - j['ball' + sd] + t)[[0, 2]]))
            if lowest < 0:
                a = a - [0, lowest, 0]
            A[sd, i] = a
            h = j['hip' + sd]
            L = (s['thigh'] + s['shin']) * k * .995
            dh = (L * L - (h[0] - a[0]) ** 2 - (h[2] - a[2]) ** 2)
            if on_ground(m, sd, i):
                drop[i] = max(drop[i], h[1] - (a[1] + math.sqrt(max(dh, .02))))
    if n > 5:
        d = np.maximum(drop, 0)
        drop = np.maximum(d, gaussian_filter1d(np.maximum.reduce([np.roll(d, -1), d, np.roll(d, 1)]), 1.0))
    for i in range(n):
        F[i]['root'] = F[i]['root'] - [0, max(0, drop[i]), 0]
        for sd in 'LR':
            BB.reach(F[i], who, 'leg' + sd, A[sd, i])
    if keepoff:                                           # nothing goes into the floor
        need = np.zeros(n)
        for i in range(n):
            j = joints(who, F[i])
            need[i] = max(0.0, max(g(*p[[0, 2]]) - (min(a[1], b[1]) - rr) for nm, (a, b, rr) in zip(BB.RODS, BB.rods(j)) for p in ((a + b) / 2,) if nm[0][:2] in ('hi', 'sp', 'H-', 'sh') and nm[1][:2] not in ('kn', 'el')))
        if need.max() > .002:
            up = np.maximum(need, gaussian_filter1d(need, 2.0)) if n > 5 else need
            for i in range(n):
                F[i]['root'] = F[i]['root'] + [0, up[i], 0]
                for sd in 'LR':
                    BB.reach(F[i], who, 'leg' + sd, A[sd, i])
    if hands:
        for sd in 'LR':
            J = [joints(who, f) for f in F]
            pm = np.array([j['palm' + sd] for j in J])
            gp = np.array([g(p[0], p[2]) for p in pm])
            low = (pm[:, 1] - gp < .12) & ((np.linalg.norm(np.gradient(pm, axis=0), axis=1) * FPS if n > 2 else np.zeros(n)) < speed)
            runs = _runs(low, 3)
            off = np.zeros((n, 3))
            for a, b in runs:
                t = np.median(pm[a:b + 1], 0)
                t[1] = g(t[0], t[2]) + .022 * k
                off[a:b + 1] = t - pm[a:b + 1]
            w = np.zeros(n)
            for a, b in runs:
                w[a:b + 1] = 1
            w = np.maximum(w, gaussian_filter1d(w, 1.6)) if n > 5 and runs else w
            o = _spread(off, runs, n)
            for i in range(n):
                d = o[i] * w[i]
                if pm[i][1] + d[1] < gp[i] + .02 * k:
                    d = d + [0, gp[i] + .02 * k - pm[i][1] - d[1], 0]
                if np.linalg.norm(d) > .002:
                    BB.reach(F[i], who, 'arm' + sd, J[i]['wr' + sd] + d)
    return F


def on_ground(m, sd, i):
    return any(a <= i <= b for a, b in m.contacts[sd][0])


# ------------------------------------------------------------------------------------------------ is it sound?
def check(who, F, m=None):
    """What a viewer would see as a fault, in numbers: feet that slide along the floor while planted (m/s, worst), joints that jump
    between pictures (degrees, worst, and which), anything in the floor (cm)."""
    J = [joints(who, f) for f in F]
    out = {}
    if m is not None and getattr(m, 'contacts', None):
        w = 0
        for sd in 'LR':
            v = [np.linalg.norm(np.diff(np.array([j[q + sd] for j in J])[:, [0, 2]], axis=0), axis=1) * FPS for q in ('ball', 'heel')]
            v = np.minimum(*v)                                # a planted foot may rock or pivot, but its ball or its heel stays put
            for a, b in m.contacts[sd][0]:
                w = max([w] + [v[i] for i in range(a, b)])
        out['slide'] = round(float(w), 2)
    R = np.array([f['R'] for f in F])
    d = np.degrees(np.linalg.norm(logR(R[1:] @ np.swapaxes(R[:-1], -1, -2)), axis=-1))
    dd = np.abs(np.diff(d, axis=0)) if len(d) > 1 else d
    i, b = np.unravel_index(int(np.argmax(dd)), dd.shape)
    out['jerk'] = (round(float(dd[i, b])), BONES[b], round((i + 1) / FPS, 2))
    fl = F[0].get('floor', 0)
    out['sunk_cm'] = round(100 * max(0, max(fl - min(p[1] for p in (j['ballL'], j['ballR'], j['heelL'], j['heelR'], j['palmL'], j['palmR'], j['H'] - [0, .11, 0])) for j in J)), 1)
    return out


# ------------------------------------------------------------------------------------------------ pictures
def loosen(who, F, floor=0.0, warm=True):
    """The joints of every picture with cloth and hair stepped along."""
    L = BB.Loose(who, floor)
    out = []
    for i, f in enumerate(F):
        j = joints(who, f)
        L.step(j, i / FPS)
        out.append(j)
    return out


def stage(cam, wall=(222, 214, 200), ground=(188, 178, 162), floor=0.0, marks=True, back=-2.2):
    """A plain room: a wall, a floor with boards, so travel can be seen."""
    from PIL import Image, ImageDraw
    im = Image.new('RGB', (cam.W, cam.H), wall)
    d = ImageDraw.Draw(im)
    L = 14.0
    def clipq(P):
        """Floor polygons cut where they pass behind the camera."""
        P = [np.asarray(p, float) for p in P]
        z = [float((p - cam.at) @ cam.M[2]) for p in P]
        out = []
        for i in range(len(P)):
            j = (i + 1) % len(P)
            if z[i] > .3:
                out.append(P[i])
            if (z[i] > .3) != (z[j] > .3):
                u = (.3 - z[i]) / (z[j] - z[i])
                out.append(P[i] + (P[j] - P[i]) * u)
        return [tuple(cam.pts(p)[:2]) for p in out]
    c = np.round(cam.to[0])
    q = clipq([(c - L, floor, back), (c + L, floor, back), (c + L, floor, 9), (c - L, floor, 9)])
    if len(q) > 2:
        d.polygon(q, fill=ground)
    if marks:
        ln = tuple(int(v * .88) for v in ground)
        for x in np.arange(c - L, c + L, .5):
            for z0, z1 in ((back, 9),):
                q = clipq([(x, floor, z0), (x + .012, floor, z0), (x + .012, floor, z1), (x, floor, z1)])
                if len(q) > 2:
                    d.polygon(q, fill=ln)
        q = clipq([(c - L, floor, back), (c + L, floor, back), (c + L, floor + .14, back), (c - L, floor + .14, back)])
        if len(q) > 2:
            d.polygon(q, fill=tuple(int(v * .9) for v in wall), outline=ln)
    return np.array(im)


def _one(a):
    cam, Js, props, bg, out, pap, line = a
    im = BB.small(_pic(cam, Js, props, bg, line), cam.ss)
    if pap:
        im = BB.paper(im)
    im.save(out)
    return out


def _pic(cam, Js, props, bg, line=1.0):
    b = stage(cam) if bg is None else bg.copy()
    for j in Js:
        BB._shadow(cam, j, b, (None, j['F'].get('floor', 0.0)))
    return BB.draw(cam, Js, bg=b, props=props, line=line)


def play(out, cast, cam, on=2, paper=True, props=None, line=1.0, post=None, workers=4, Js=None, sound=None):
    """A clip: cast [(who, frames)] all the same length; cam: a Cam, or cam(i) for picture i; props(i) -> [Mesh].
    on: pictures each drawing is held for (2 = 12 drawings a second). Js: the joints ready made (stretched); sound: a WAV."""
    import subprocess
    import tempfile
    from multiprocessing import get_context
    Js = Js or [loosen(w, F) for w, F in cast]
    n = min(len(j) for j in Js)
    with tempfile.TemporaryDirectory() as tmp:
        jobs = [(cam(i) if callable(cam) else cam, [j[i] for j in Js], props(i) if props else [], None, f'{tmp}/{i // on:05d}.png', paper, line) for i in range(0, n, on)]
        with get_context('fork').Pool(workers, initializer=_quiet) as po:
            po.map(_one, jobs, chunksize=4)
        if post:
            post(tmp)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', f'{FPS / on}', '-i', f'{tmp}/%05d.png', *(['-i', sound, '-c:a', 'aac', '-b:a', '128k', '-shortest'] if sound else []), '-r', '24', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-movflags', '+faststart', out], check=True)
    return n / FPS


def _quiet():
    import cv2
    cv2.setNumThreads(1)


def strip(out, who, F, n=10, yaw=90, tall=2.2, size=(200, 330), up=.10, follow=True, rows=1, times=None, props=None, paper=False):
    """n drawings of a move in a row."""
    from PIL import Image
    Js = loosen(who, F)
    idx = [int(round(t * FPS)) for t in times] if times is not None else [int(round(i)) for i in np.linspace(0, len(F) - 1, n)]
    n = len(idx)
    per = -(-n // rows)
    im = Image.new('RGB', (size[0] * per, size[1] * rows))
    for c, i in enumerate(idx):
        p = Js[i]['P']
        cam = BB.Cam.round((p[0], tall * .43, p[2]), yaw, tall, size, up=up)
        q = BB.small(_pic(cam, [Js[i]], props(i) if props else [], None))
        im.paste(BB.paper(q) if paper else q, (c % per * size[0], c // per * size[1]))
    if out:
        im.save(out, quality=90)
    return im


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['learn']:
        learn_all(a[1], a[2:])
    elif a[:1] == ['strip']:
        m = move(a[3])
        F = fit(a[2], m)
        print(check(a[2], F, m))
        strip(a[1], a[2], F, int(a[4]) if len(a) > 4 else 10, float(a[5]) if len(a) > 5 else m.yaw(len(m) // 2) - 90)
    else:
        print(__doc__)
