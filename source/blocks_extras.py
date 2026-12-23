#!/usr/bin/env python3
"""MAP  blocks_extras: what goes on top of a move (building-blocks trial, job C, chat 2, Dec 2026). A trial: no film uses it.

  Warp / stretch .. STRETCHED DRAWINGS (part 6): for a drawing or two at the fastest moment an arm or leg is drawn dragged
                    back along the way it came, a falling body is drawn longer, and flattened as it lands. The drawing that
                    lands is always clean. stretch(cast, k) -> the joints with their warps, for blocks_moves.play(Js=...)
  look_at ......... the head and neck turned to look at a place, no further than a neck goes
  calm_hands ...... hands that no longer twitch between drawings
  dust ............ pale puffs where someone hits the floor
  Sounds .......... thud, slap, whoosh, scuff, laid on a track and written as a WAV
"""
import math
import os
import sys
import wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blocks_body as BB                          # noqa: E402
import blocks_moves as M                          # noqa: E402
from blocks_body import B, SG, unit               # noqa: E402
from blocks_moves import FPS                      # noqa: E402

ARM = ('sleeve', 'arm', 'cuff', 'h0', 'h1', 'h2', 'h3', 'h4', 'h5')
SOFT = {'cuff': 0.0, 'shoe': .62, 'sole': .62, 'h0': .5, 'h1': .5, 'h2': .5, 'h3': .5, 'h4': .5, 'h5': .3}
LEG = ('leg', 'skinleg', 'shoe', 'sole')


# ------------------------------------------------------------------------------------------------ stretched drawings
def _normals(P):
    """A smooth outward way at every corner of a triangle soup (n, 3, 3)."""
    N = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0])
    key = np.round(P.reshape(-1, 3) * 1e5).astype(np.int64)
    _, inv = np.unique(key, axis=0, return_inverse=True)
    inv = inv.ravel()
    S = np.zeros((inv.max() + 1, 3))
    np.add.at(S, inv, np.repeat(N, 3, 0))
    S /= np.linalg.norm(S, axis=1, keepdims=True) + 1e-12
    return S[inv].reshape(P.shape)


class Warp:
    """One drawing's stretch. limbs: {'armL': (points now, points before, how much)}; body: (3x3, about)."""
    def __init__(self, limbs, body=None):
        self.limbs, self.body = limbs, body

    def __call__(self, m):
        inv = {v: k for k, v in BB.PID.items()}
        names = np.array(m.part)
        k = 0
        for b in range(len(m.P)):
            P = m.P[b]
            n = len(P)
            nm = inv[names[k]]
            k += n
            limb = next((l + nm[-1] for l, set_ in (('arm', ARM), ('leg', LEG)) if nm[:-1] in set_ and nm[-1] in 'LR'), None)
            if limb not in self.limbs:
                continue
            now, was, w = self.limbs[limb]
            V = P.reshape(-1, 3)
            best, D = np.full(len(V), 1e9), np.zeros((len(V), 3))
            for a, c, a0, c0 in zip(now, now[1:], was, was[1:]):
                u = np.clip((V - a) @ (c - a) / ((c - a) @ (c - a) + 1e-9), 0, 1)
                d = np.linalg.norm(V - (a + u[:, None] * (c - a)), axis=1)
                q = d < best
                best = np.where(q, d, best)
                D = np.where(q[:, None], (a - a0) + u[:, None] * ((c - c0) - (a - a0)), D)
            N = _normals(P).reshape(-1, 3)
            L = np.linalg.norm(D, axis=1, keepdims=True) + 1e-9
            back = np.clip(-(N * D / L).sum(1), 0, 1) ** 1.8     # a tail that tapers, not a flag
            amt = np.minimum(L[:, 0], .42) * w * SOFT.get(nm[:-1], 1.0) * back * np.clip((L[:, 0] - .08) / .15, 0, 1)
            m.P[b] = (V - D / L * amt[:, None]).reshape(P.shape)
        if self.body:
            A, o = self.body
            f = lambda P: o + (P - o) @ A.T
            m.P = [f(P) for P in m.P]
            m.st = [(f(a), w, c) for a, w, c in m.st]


def _pts(J, limb):
    s = limb[-1]
    if limb[:3] == 'arm':
        return [J['sh' + s], J['el' + s], J['wr' + s], J['wr' + s] + (J['palm' + s] - J['wr' + s]) * 2]
    return [J['hip' + s], J['kn' + s], J['an' + s], J['ball' + s]]


def stretch(Js, step=2, k=1.0, falls=(), air=(.16, .40), clean=()):
    """The joints of one person's pictures, each with its stretch. step: pictures a drawing is held. falls: pictures where
    the body hits the floor. clean: pictures never stretched (a blow landing)."""
    n = len(Js)
    out = []
    for i, J in enumerate(Js):
        J = dict(J)
        p, q = Js[max(0, i - step)], Js[min(n - 1, i + step)]
        limbs = {}
        near = any(0 <= i - c < step for c in clean)
        for l in ('armL', 'armR', 'legL', 'legR'):
            now, was, nxt = _pts(J, l), _pts(p, l), _pts(q, l)
            sp = min(np.linalg.norm(now[-1] - was[-1]), np.linalg.norm(nxt[-1] - now[-1]) * 1.6)
            w = 0 if near else float(M.smooth((sp - air[0]) / (air[1] - air[0]))) * .85 * k
            if w > .02:
                limbs[l] = (now, was, w)
        body = None
        for f in falls:
            if 0 <= i - f < 2 * step:                      # flattened as it lands, then springs back
                a = (.24 if i - f < step else .09) * k
                S = np.diag([1 + a * .45, 1 - a, 1 + a * .45])
                body = (S, J['P'] * [1, 0, 1])
        v = J['P'] - p['P']
        nx = q['P'] - J['P']
        if body is None and v[1] < -.05 and nx[1] < -.03:  # coming down: longer the way it falls
            s = 1 + k * min(.30, (np.linalg.norm(v) - .05) * .9)
            d = unit(v)
            D = np.outer(d, d)
            body = (D * s + (np.eye(3) - D) / math.sqrt(s), J['P'])
        if limbs or body:
            J['warp'] = Warp(limbs, body)
        out.append(J)
    return out


# ------------------------------------------------------------------------------------------------ small mends
def look_at(F, who, target, w, most=55):
    """w(i) 0 to 1: how far the head turns to look at target (a point, or target(i))."""
    for i, f in enumerate(F):
        u = float(w(i))
        if u <= 0:
            continue
        J = BB.joints(who, f)
        t = target(i) if callable(target) else target
        R = f['R'][B['head']]
        v = M.logR(BB.between(R @ np.array([0, 0, 1.0]), unit(np.asarray(t) - J['H'])))
        a = np.linalg.norm(v)
        v = v * min(1, math.radians(most) / (a + 1e-9)) * u
        f['R'][B['head']] = M.expR(v) @ R
        f['R'][B['neck']] = M.expR(v * .5) @ f['R'][B['neck']]


def calm_hands(m, sigma=2.0, bones=('handL', 'handR')):
    """The hands' own turns (against the forearm) smoothed over about a tenth of a second."""
    from scipy.ndimage import gaussian_filter1d
    L = m.local()
    for b in bones:
        q = M.unroll(M.R2q(L[:, B[b]])[:, None])[:, 0]
        q = gaussian_filter1d(q, sigma, axis=0, mode='nearest')
        L[:, B[b]] = M.q2R(q / np.linalg.norm(q, axis=-1, keepdims=True))
    return m._from_local(L)


def dust(at, i0, n=7, size=.09, life=16, seed=1, col=(232, 224, 208), away=.42):
    """Puffs from the floor point `at`, starting at picture i0. -> props(i)."""
    r = np.random.default_rng(seed)
    A = np.linspace(np.pi, 2 * np.pi, n) + r.uniform(-.12, .12, n)       # behind the body, spreading to both ends of it
    S, V = r.uniform(.7, 1.25, n), r.uniform(.6, 1.1, n)
    at = np.asarray(at, float)

    def props(i):
        u = (i - i0) / life
        if not 0 <= u < 1:
            return []
        m = BB.Mesh()
        go = 1 - (1 - u) ** 2.6
        th = np.linspace(0, 2 * np.pi, 14, endpoint=False)
        for a, s, v in zip(A, S, V):
            c = at + np.array([math.cos(a) * (.40 + away * v * go), .05 + .20 * v * go * s, math.sin(a) * .5 * (.35 + away * v * go)])
            q = size * s * (.5 + .8 * go) * (1 - u) ** .7
            m.grid([[c + q * np.array([math.cos(t) * math.sin(p), math.cos(p) * .8, math.sin(t) * math.sin(p)]) for t in th] for p in np.linspace(.05, math.pi - .05, 8)], col, 'patch')
        return [m]
    return props


def both(*fs):
    """Several props(i) as one."""
    fs = [f for f in fs if f]
    return lambda i: [p for f in fs for p in f(i)]


# ------------------------------------------------------------------------------------------------ sound
class Sounds:
    SR = 44100

    def __init__(self, seconds):
        self.x = np.zeros(int((seconds + .5) * self.SR))
        self.n = int(seconds * self.SR)
        self.r = np.random.default_rng(5)

    def put(self, x, t, g=1.0):
        i = max(0, int(t * self.SR))
        x = x[:max(0, len(self.x) - i)]
        self.x[i:i + len(x)] += g * x
        return self

    def _noise(self, n, lo, hi):
        from scipy.signal import butter, sosfilt
        return sosfilt(butter(2, [lo, hi], 'band', fs=self.SR, output='sos'), self.r.standard_normal(n))

    def thud(self, t, g=1.0, f=70, d=.30):
        a = np.arange(int(d * self.SR)) / self.SR
        return self.put(np.sin(2 * np.pi * f * (a - .5 * a * a)) * np.exp(-a * 13) + .5 * self._noise(len(a), 60, 500) * np.exp(-a * 30), t, .8 * g)

    def slap(self, t, g=1.0):
        a = np.arange(int(.16 * self.SR)) / self.SR
        return self.put(self._noise(len(a), 500, 4200) * np.exp(-a * 55) * 1.6 + np.sin(2 * np.pi * 130 * a) * np.exp(-a * 28), t, .6 * g)

    def whoosh(self, t, d=.20, g=1.0):
        n = int(d * self.SR)
        return self.put(self._noise(n, 300, 1800) * np.hanning(n) ** 1.5, t, .55 * g)

    def step(self, t, g=1.0):
        a = np.arange(int(.10 * self.SR)) / self.SR
        return self.put(np.sin(2 * np.pi * 105 * a) * np.exp(-a * 38) + .25 * self._noise(len(a), 200, 2000) * np.exp(-a * 60), t, .35 * g)

    def scuff(self, t, d=.22, g=1.0):
        n = int(d * self.SR)
        return self.put(self._noise(n, 700, 3000) * np.linspace(1, 0, n) ** 1.5, t, .22 * g)

    def feet(self, contacts, idx=None, g=1.0):
        """A step wherever a foot comes down. contacts: a fitted move's; idx: the held pictures' map."""
        for sd in 'LR':
            for a, b in contacts[sd][0]:
                if a > 1 and b - a > 1:
                    self.step((idx.index(a) if idx is not None and a in idx else a) / FPS, g)
        return self

    def write(self, path):
        x = np.tanh(self.x[:self.n] * 1.1) * .8
        with wave.open(path, 'w') as w:
            w.setnchannels(1), w.setsampwidth(2), w.setframerate(self.SR)
            w.writeframes((x * 32000).astype(np.int16).tobytes())
        return path
