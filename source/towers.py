"""MAP  towers: a building from a few numbers, that can be hit, break along a ragged line, fall by its own weight in pieces that keep their windows, and leave a burning stump. House look: flat paper
faces, one line, no 3D. A function of time from a seed: hit() works the fall out once, items(view, t) draws any moment alone.

  Tower(seed, x, z, w, d, h, style, wall, turn) .. metres; x, z the middle of its front foot; turn: degrees it is turned (negative: its left side comes into view, positive: its right)
     style: 'flats' (cream walls, windows, balconies), 'glass' (blue sheets and floor lines), 'bands' (rows of glass), 'shed' (a low hall with a big door)
     base: how high the ground under it is (a quay)
  .hit(t, up, how, fall, quick) .. struck at time t, `up` of its height. how 'tip': the top leans, slides off the way `fall` points (1 right, -1 left) and comes down in pieces;
                                  'blown': flung apart where it stands. quick: how much faster than life it plays (a real 120 m tower takes 6 s). Fire, smoke, dust and rubble come with it by themselves
  .point(u, v) ................. a place on its front, u 0 to 1 across, v 0 to 1 up, in metres: where a missile is sent
  .lands ....................... after hit(): when and where each piece reaches the ground
Nothing passes through anything: a falling piece is pushed clear of its own stump, and is ground away where it meets the ground. It does not know the neighbours: leave the falling side free by about the height of the part that falls.
    python3 source/towers.py OUT.jpg     each style, and one falling
"""
import os
import sys

import cv2
import numpy as np

import blast as B
import houseline
import rustic
from blast import G, INK

LOOKS = {   # wall, the side's wall, roof, glass, balcony or slab
    'flats': ((222, 210, 186), (188, 172, 148), (164, 154, 138), [(96, 132, 150), (120, 156, 170), (78, 110, 130), (150, 172, 174)], (240, 232, 214)),
    'glass': ((104, 146, 166), (74, 112, 134), (150, 150, 144), [(122, 164, 180), (88, 130, 152), (140, 178, 188)], (206, 212, 206)),
    'bands': ((206, 196, 178), (170, 158, 140), (156, 148, 134), [(92, 122, 138), (112, 144, 156)], (228, 220, 202)),
    'shed': ((112, 116, 116), (86, 90, 92), (74, 76, 80), [(196, 160, 88), (60, 66, 74)], (92, 78, 68)),
}
INSIDE, BURNT = (92, 82, 76), [(46, 40, 40), (62, 52, 50), (34, 30, 32)]
STEP = 1 / 60


def _dim(c, k):
    return tuple(int(v * m) for v, m in zip(c, k))


class Tower:
    def __init__(self, seed, x, z, w=26., d=20., h=120., style='flats', wall=None, turn=0., floor=3.6, bay=4.4, tint=(1., 1., 1.), look='day', near=0., base=0.):
        self.seed, self.x, self.z, self.w, self.d, self.h, self.style, self.look, self.near = seed, x, z, w, d, h, style, look, near
        W, S, R, gl, sl = LOOKS[style]
        if wall:
            S = _dim(wall, (.83,) * 3)
            W = wall
        self.wall, self.side, self.roof, self.slab = (_dim(c, tint) for c in (W, S, R, sl))
        self.glass = [_dim(c, tint) for c in gl]
        c, s = np.cos(np.radians(turn)), np.sin(np.radians(turn))
        self.U, self.N = np.array([c, 0, -s]), np.array([s, 0, c])                  # along the front; into the building
        self.base, self.foot = base, np.array([x, base, z]) - self.U * w / 2
        r = np.random.default_rng([11, seed])
        self.front, self.flank = self._windows(r, w, floor, bay), self._windows(r, d, floor, bay * 1.1)
        self.top = [(r.uniform(.12, .5) * w, r.uniform(.25, .4) * w, r.uniform(.03, .05) * h + 1.)] if style != 'shed' else []
        self.t_hit, self.pieces, self.things, self.lands = 1e9, [], [], []

    # -------------------------------------------------------------------------------------------- the windows
    def _windows(self, r, w, floor, bay):
        """Rectangles on a face w wide: [(u0, v0, u1, v1, colour)], metres."""
        out, h, gl = [], self.h, self.glass
        pick = lambda: gl[int(r.integers(len(gl)))]                                 # noqa: E731
        if self.style == 'shed':
            out.append((w * .36, 0, w * .64, h * .72, gl[0]))
            n = max(2, int(w / 5))
            return out + [(w * (i + .22) / n, h * .78, w * (i + .78) / n, h * .9, gl[1]) for i in range(n)]
        rows = np.arange(6., h - floor * .9, floor)
        n = max(1, int(round(w / bay)))
        b = w / n
        out += [(b * i + .4, .2, b * (i + 1) - .4, 4.6, gl[2 % len(gl)]) for i in range(n)]
        if self.style == 'flats':
            deck = r.permutation(n)[:max(1, n // 2)]
            for v in rows:
                for i in range(n):
                    if i in deck:
                        out += [(b * i + .25, v + .1, b * (i + 1) - .25, v + floor * .8, pick()), (b * i + .02, v - .25, b * (i + 1) - .02, v + floor * .27, self.slab)]
                    else:
                        out.append((b * i + b * .2, v + floor * .2, b * (i + 1) - b * .2, v + floor * .72, pick()))
        elif self.style == 'glass':
            for j, v in enumerate(rows):
                k = 0
                while k < n:                                                          # sheets one, two or three panes wide
                    m = min(n - k, int(r.integers(1, 4)))
                    out.append((b * k + .05, v, b * (k + m) - .05, v + floor * .84, pick()))
                    k += m
        else:
            for v in rows:
                k = int(r.integers(1, n)) if n > 1 else 0
                out += [(q0 + .5, v + floor * .25, q1 - .5, v + floor * .78, pick()) for q0, q1 in ((0, b * k), (b * k, w)) if q1 - q0 > 1.5]
        return out

    # -------------------------------------------------------------------------------------------- places
    def world(self, uv, n=0.):
        uv = np.asarray(uv, float)
        return self.foot + uv[..., :1] * self.U + uv[..., 1:2] * np.array([0, 1., 0]) + np.asarray(n)[..., None] * self.N

    def point(self, u, v):
        return self.world(np.array([u * self.w, v * self.h]))

    # -------------------------------------------------------------------------------------------- the fall
    def hit(self, t, up=.66, how='tip', fall=1, quick=2.2, parts=(3, 3), blast=None, burn=True):
        r = np.random.default_rng([12, self.seed])
        w, h, L = self.w, self.h, self.look
        self.t_hit, self.quick, self.fall, self.how = t + .1, quick, fall, how              # it stands a moment longer than the burst's first drawing, which covers the break
        rows, cols = parts
        low = h * (up if how == 'tip' else .22)
        # corners where the pieces meet, then ragged lines between them
        U = np.linspace(0, w, cols + 1)[None] + np.pad(r.uniform(-.27, .27, (rows + 1, cols - 1)) * w / cols, ((0, 0), (1, 1)))
        V = np.linspace(low, h, rows + 1)[:, None] + np.pad(r.uniform(-.3, .3, (rows - 1, cols + 1)) * (h - low) / rows, ((1, 1), (0, 0)))
        V[0] += (np.linspace(.5, -.5, cols + 1) * fall * .12 + r.uniform(-.05, .05, cols + 1)) * min(h - low, w)       # it goes lower on the side it leaves by

        def rag(a, b, amp=1.):
            m = max(3, int(np.hypot(*(b - a)) / (w * .045)))
            q = np.linspace(0, 1, m + 1)
            off = r.uniform(-1, 1, m + 1) * w * .035 * amp
            off[[0, -1]] = 0
            e = (b - a) / max(np.hypot(*(b - a)), 1e-6)
            return a + q[:, None] * (b - a) + off[:, None] * np.array([-e[1], e[0]])
        N = np.stack([U, V + 0 * U], -1)
        across = [[rag(N[j, i], N[j, i + 1], 1.6 if j == 0 else 1) if j < rows else N[j, i:i + 2] for i in range(cols)] for j in range(rows + 1)]
        upright = [[rag(N[j, i], N[j + 1, i]) if 0 < i < cols else N[j:j + 2, i] for i in range(cols + 1)] for j in range(rows)]
        cut = np.concatenate([across[0][i][:-1] for i in range(cols)] + [N[0, -1:]])
        self.cut = cut
        self.stump = np.r_[[[w, 0], [0, 0]], cut]
        self.cut_low = float(cut[:, 1].min())
        for j in range(rows):
            for i in range(cols):
                a, b, c, e = across[j][i], upright[j][i + 1], across[j + 1][i][::-1], upright[j][i][::-1]
                self.pieces.append(dict(shape=np.concatenate([a[:-1], b[:-1], c[:-1], e[:-1]]), row=j, col=i, roof=next((b for b in self.top if j == rows - 1 and across[j + 1][i][0, 0] <= b[0] + b[1] / 2 < across[j + 1][i][-1, 0]), None)))
        S = np.concatenate([cut, [[w, h], [0, h]]])                                    # the top while it is still in one piece
        self.pieces.append(dict(shape=S, row=0, col=0, roof=(self.top or [None])[0], whole=True))
        self._fall(r, N, low)
        # what comes with it
        at = self.point(.5 + .28 * fall * (how == 'tip') * -1, up)
        self.struck = at
        f, big = self.foot, min(1.6, h / 90) if how == 'tip' else h / 24
        mid = self.world(np.array([w / 2, float(np.median(cut[:, 1]))]), self.d * .3)
        self.back = [B.Smoke(self.seed + 1, mid, w * .7, t + .12, rise=17., wind=5., life=4.2, every=.09, big=w * .26, look=L), B.Fire(self.seed + 2, mid - (0, h * .03, 0), w * .86, t + .1, tall=min(h * .16, w * .75), look=L)] if burn else []
        self.things = [B.Burst(self.seed + 3, at - self.N * 2, t, blast or w * .8, look=L), B.Debris(self.seed + 4, at - self.N * 3, t, 22, w * .045, throw=w * .9, ground=self.base, quick=quick, look=L, colours=[self.wall, self.side, INSIDE])]
        for k, (tl, p, wide, hard) in enumerate(self.lands):
            if how == 'tip':
                p = p - self.N * 4
                self.things += [B.Dust(self.seed + 20 + k, p, tl, reach=wide * 3.6, size=wide * .72, look=L, life=5., tall=1.5), B.Debris(self.seed + 40 + k, p, tl, 9, w * .06, throw=11. * hard, ground=self.base, look=L, quick=quick, colours=[self.wall, self.side, INSIDE])]
            elif k % 3 == 0:
                self.things.append(B.Dust(self.seed + 20 + k, p - self.N * 2, tl, reach=wide * 2, size=wide * .4, look=L, life=3.))
        return self

    def _fall(self, r, N, low):
        """Step by step in real seconds on the front's own plane: x along it, y up. The top leans over the cut's end as a whole; past 44 degrees it slides free; cracks then part it."""
        w, h, f = self.w, self.h, self.fall
        for p in self.pieces:
            p['mid'] = p['shape'].mean(0)
            p['local'] = p['shape'] - p['mid']
            p['pos'], p['th'] = [p['mid'].copy()], [0.]
            p['down'] = None
        n = int(14 / STEP)
        if self.how == 'blown':
            for p in self.pieces:
                out = (p['mid'] - (w / 2, low)) / (w / 2)
                p['v'], p['om'], p['free'] = np.array([out[0] * 9 + r.uniform(-3, 3), r.uniform(7, 14) + 3 * out[1]]) * np.sqrt(h / 12), r.uniform(-2.5, 2.5), 0.
        else:
            hinge = N[0, -1] if f > 0 else N[0, 0]
            hinge = hinge + np.array([-f * w * .06, 0.])
            tall = h - low
            th, om, state, tm, body = 0., .2, 'lean', 0., np.array([w / 2, (low + h) / 2])
            arm0 = body - hinge
            for p in self.pieces:                                                    # far ends part first
                p['free'] = 1e9
                p['lag'] = r.uniform(.05, 1.1) + (.45 if p['row'] == 1 else 0.)
            self.parts_at = 0.
        for i in range(n):
            tm = i * STEP
            if self.how == 'tip':
                if state == 'lean':
                    if tm > .15:
                        om += 1.5 * G / tall * np.sin(th + .10) * STEP
                        th += om * STEP
                    if th > np.radians(44):
                        state, self.parts_at = 'free', tm
                        for p in self.pieces:
                            p['free'] = tm + p['lag'] * 1.1
                        a = _spin(arm0, -f * th)
                        body, v = hinge + a, om * np.array([a[1], -a[0]]) * f + np.array([f * 2.5, 0.])
                        ref = body.copy()
                else:
                    v = v + np.array([0, -G]) * STEP
                    body = body + v * STEP
                    th += om * STEP
            for p in self.pieces:
                if p.get('whole') and (self.how == 'blown' or state == 'free'):
                    continue
                x, a = p['pos'][-1], p['th'][-1]
                if self.how == 'tip' and tm < p['free']:
                    a = -f * th
                    x = (hinge if state == 'lean' else body - _spin(arm0, -f * th)) + _spin(p['mid'] - hinge, a)
                    if state == 'free':
                        x = x + _clear(self, p, x, a)
                    p['v'], p['om'] = (x - p['pos'][-1]) / STEP if i else np.zeros(2), -f * om
                    if tm + STEP >= p['free']:                                       # it comes away: a little push outwards from the middle, a turn of its own
                        out = _spin(p['mid'] - (w / 2, (low + h) / 2), a)
                        p['v'] = p['v'] + out / w * r.uniform(2., 8.)
                        p['om'] = p['om'] + r.uniform(-.8, .8)
                elif p['down'] is None:
                    p['v'] = p['v'] + np.array([0, -G]) * STEP
                    x, a = x + p['v'] * STEP, a + p['om'] * STEP
                    if self.how == 'tip':
                        push = _clear(self, p, x, a)
                        if push.any():
                            x, p['v'] = x + push, np.where(push != 0, np.sign(push) * np.maximum(np.abs(p['v']) * .3, 3.), p['v'])
                    if (_spin(p['local'], a) + x)[:, 1].min() < 0 and p['v'][1] < 0:
                        q = _spin(p['local'], a) + x
                        p['down'] = tm
                        self.lands.append((self.t_hit + tm / self.quick, self.world(np.array([q[q[:, 1].argmin(), 0], 0.])), float(np.ptp(q[:, 0])), 1.))
                else:                                                                # on the ground it is crushed from below: it sinks slower and slower, and turns no more
                    x, a = x + p['v'] * STEP, a + p['om'] * STEP
                    p['v'], p['om'] = p['v'] * .985, p['om'] * .95
                p['pos'].append(np.array(x))
                p['th'].append(a)
        for p in self.pieces:
            p['pos'], p['th'] = np.array(p['pos']), np.array(p['th'])
        self.lands.sort(key=lambda e: e[0])

    # -------------------------------------------------------------------------------------------- drawing
    def items(self, view, t):
        far = view.far(self.z) - self.near
        if t < self.t_hit:
            return [(far, lambda a: self._whole(a, view))] + [(min(d, far - 1.), fn) for th in self.things for d, fn in th.items(view, t)]
        out = [(far, lambda a: self._stump(a, view, t))]
        i = (t - self.t_hit) * self.quick / STEP
        k, q = int(i), i - int(i)
        up = []
        for p in sorted(self.pieces, key=lambda p: p['row']):
            if k + 1 >= len(p['th']) or (not p.get('whole') and self.how == 'tip' and k * STEP < self.parts_at - STEP):
                continue
            x, a = p['pos'][k] * (1 - q) + p['pos'][k + 1] * q, p['th'][k] * (1 - q) + p['th'][k + 1] * q
            if (_spin(p['local'], a) + x)[:, 1].max() > .3:
                up.append((p, x, a))
        if up:
            out.append((far - .5, lambda A: [self._piece(A, view, p, x, a, only) for only in (0, 1, 2) for p, x, a in up]))
        for th in self.things:
            out += [(min(d, far - .5) - 1. - .001 * j, fn) for j, (d, fn) in enumerate(th.items(view, t))]
        return out

    def _face(self, A, view, shape, quads, wall, place, burnt=None, clip=True):
        """One paper face: its colour, its windows, cut to its shape, one line round it. place: metres on the face to dots."""
        P = place(shape)
        k = A.shape[1] / 1080
        x0, y0 = np.maximum(np.floor(P.min(0)).astype(int) - 3, 0)
        x1, y1 = np.minimum(np.ceil(P.max(0)).astype(int) + 4, (A.shape[1], A.shape[0]))
        if x1 <= x0 or y1 <= y0:
            return
        T = A[y0:y1, x0:x1].copy()
        T[:] = wall
        lo, hi = shape.min(0), shape.max(0)
        Q = [q for q in quads if q[2] > lo[0] and q[0] < hi[0] and q[3] > lo[1] and q[1] < hi[1]]
        if Q:
            c = np.array([[[q[0], q[1]], [q[2], q[1]], [q[2], q[3]], [q[0], q[3]]] for q in Q])
            c = place(c.reshape(-1, 2)).reshape(-1, 4, 2) - (x0, y0)
            tall = np.abs(c[:, 2, 1] - c[:, 1, 1]).mean() / k
            pen = 0 if tall < 5 else max(1, int(houseline.line(1.2 if tall < 26 else 2., 2., k) + .49)) if rustic.fine() else max(1, int(round((1.2 if tall < 26 else 2.) * k)))
            for i, q in enumerate(Q):
                col = q[4] if burnt is None else burnt(i, q)
                cv2.fillPoly(T, [B._i(c[i])], col, cv2.LINE_AA, B.SH)
                if pen:
                    cv2.polylines(T, [B._i(c[i])], True, INK, pen, cv2.LINE_AA, B.SH)
        m = np.zeros(T.shape[:2], np.uint8)
        cv2.fillPoly(m, [B._i(P - (x0, y0))], 255, cv2.LINE_AA, B.SH)
        m = m[..., None].astype(np.uint16)
        A[y0:y1, x0:x1] = ((T * m + A[y0:y1, x0:x1] * (255 - m)) // 255).astype(np.uint8)
        B.poly(A, P)

    def _solid(self, A, view, shape, kinds, at=None, burnt=None, between=None, only=None):
        """A front shape (metres on the front, anticlockwise from its foot) with the sides, roof and broken edges that show behind it. at: (where its own middle went, its turn, its middle); only: 0 the broken insides, 1 sides and roof, 2 the front (pieces still lying together are painted all 0, then 1, then 2)."""
        go = (lambda q: q) if at is None else (lambda q: _spin(q - at[2], at[1]) + at[0])
        place = lambda q, n=0.: view.xy(self.world(go(np.asarray(q, float)), n))                  # noqa: E731
        F, K = place(shape), place(shape, self.d)
        area = np.sum(F[:, 0] * np.roll(F[:, 1], -1) - np.roll(F[:, 0], -1) * F[:, 1])
        n = len(shape)
        late, broken, slabs = [], [], []
        for i in range(n):
            j, kind = (i + 1) % n, kinds[i]
            quad = np.array([F[i], F[j], K[j], K[i]])
            shows = np.sum(quad[:, 0] * np.roll(quad[:, 1], -1) - np.roll(quad[:, 0], -1) * quad[:, 1]) * np.sign(area) < 0
            if kind == 'side' and shows:
                a, b = shape[i], shape[j]
                on = lambda q, a=a, b=b: view.xy(self.world(go(np.stack([np.full(len(q), a[0]), q[:, 1]], 1)), q[:, 0]))                                      # noqa: E731
                lo, hi = sorted((a[1], b[1]))
                if only in (None, 1):
                    late.append(lambda on=on, lo=lo, hi=hi: self._face(A, view, np.array([[0, lo], [self.d, lo], [self.d, hi], [0, hi]]), self.flank, self.side, on, burnt))
            elif kind == 'break' and (only is None or only == 0 and shows):
                m = 2 * 3.6 * np.ceil(min(shape[i][1], shape[j][1]) / 7.2)
                if shows and at is not None and m < max(shape[i][1], shape[j][1]):
                    e = (m - shape[i][1]) / (shape[j][1] - shape[i][1])
                    slabs.append(np.array([F[i] + (F[j] - F[i]) * e, K[i] + (K[j] - K[i]) * e]))
                broken.append((quad, INSIDE if shows else _dim(INSIDE, (.72,) * 3)))
            elif shows and kind == 'roof' and only in (None, 1):
                B.poly(A, quad, self.roof)
        for quad, _ in broken:                                                       # one line round the broken inside, not one for every tooth
            B.poly(A, quad, INK, B.LINE * 2)
        for quad, c in broken:
            B.poly(A, quad, c, 0)
        for q in slabs:                                                              # the ends of the floors, seen in the break
            B.poly(A, q, self.slab, B.LINE * 1.6, self.slab, False)
        if between:
            between()
        for fn in late:
            fn()
        if only in (None, 2):
            self._face(A, view, shape, self.front, self.wall, lambda q: place(q), burnt)

    def _box(self, u, wide, tall):
        h = self.h
        return np.array([[u, h], [u + wide, h], [u + wide, h + tall], [u, h + tall]])

    def _whole(self, A, view):
        w, h = self.w, self.h
        for u, wide, tall in self.top:                                               # the box on the roof
            B.poly(A, view.xy(self.world(self._box(u, wide, tall), self.d * .35)), self.side)
        self._solid(A, view, np.array([[0, 0], [w, 0], [w, h], [0, h]], float), ('foot', 'side', 'roof', 'side'))

    def _stump(self, A, view, t):
        S = self.stump[::-1]                                                          # anticlockwise: along the cut from the right, down the left, the foot
        n = len(S)
        kinds = ['break'] * (n - 3) + ['side', 'foot', 'side']
        low, deep = self.cut_low, min(self.h * .12, 14.)

        def burnt(i, q):
            return BURNT[i % 3] if q[3] > low - deep * (.35 + .65 * ((i * 7919) % 97) / 97) else q[4]

        def fire():
            for b in self.back:
                for _, fn in b.items(view, t):
                    fn(A)
        self._solid(A, view, S, kinds, None, burnt, fire)

    def _piece(self, A, view, p, x, a, only):
        """One falling piece; what is below the ground is gone."""
        S, w, h = p['shape'], self.w, self.h
        n = len(S)
        kinds = []
        for i in range(n):
            q, s = S[i], S[(i + 1) % n]
            kinds.append('roof' if q[1] > h - .01 and s[1] > h - .01 else 'side' if (q[0] < .01 and s[0] < .01) or (q[0] > w - .01 and s[0] > w - .01) else 'break')
        def paint():
            if only == 1 and p['roof']:                                              # the box on the roof goes with the piece it stands on
                B.poly(A, view.xy(self.world(_spin(self._box(*p['roof']) - p['mid'], a) + x, self.d * .35)), self.side)
            self._solid(A, view, S, kinds, (x, a, p['mid']), only=only)
        if (_spin(p['local'], a) + x)[:, 1].min() >= 0:
            return paint()
        y = view.at(self.world(np.array([x[0], 0.])))[1]                                                    # ground away: only the part above the ground line is laid on the picture
        y = int(np.clip(round(float(y)), 0, A.shape[0]))
        keep = A[y:].copy()
        paint()
        A[y:] = keep


def _spin(p, th):
    c, s = np.cos(th), np.sin(th)
    return np.asarray(p) @ np.array([[c, s], [-s, c]])


def _clear(tw, p, x, a):
    """How far a piece must be moved to be out of its own stump."""
    q = _spin(p['local'], a) + x
    f, w = tw.fall, tw.w
    edge = q[:, 0] if f > 0 else w - q[:, 0]
    top = np.interp(q[:, 0], tw.cut[:, 0], tw.cut[:, 1])
    deep = np.where((edge > 0) & (edge < w), top - q[:, 1], 0)
    if deep.max() <= 0.02:
        return np.zeros(2)
    side = (w - edge[deep > 0.02]).max()
    return np.array([side * f, 0.]) if side < deep.max() else np.array([0., deep.max()])


if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import practice
    V = B.View((0, 150, 0), 4700, 260)
    row = [Tower(1, -38, 500, 24, 20, 120, 'flats', turn=-24), Tower(2, 0, 500, 24, 20, 100, 'glass', turn=-24), Tower(3, 38, 500, 26, 20, 70, 'bands', turn=24), Tower(4, 30, 460, 40, 14, 12, 'shed', turn=0)]
    one = Tower(1, -20, 500, 26, 22, 122, 'flats', turn=-24).hit(0.4)
    sky = lambda t: __import__('PIL.Image', fromlist=['x']).new('RGB', (1080, 1920), (176, 204, 208))          # noqa: E731
    practice.strip(sys.argv[1], lambda im, t: B.scene(im, V, max(t, 0), row if t < 0 else [one]), (-1, .45, 1., 1.4, 1.8, 2.2, 2.6, 3., 3.8), bg=sky, tall=860)
