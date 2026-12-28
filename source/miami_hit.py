"""MAP  miami_hit: Miami's towers and streets destroyed (First Strike, shot 2). It joins places_miami's city to the shared falls and fires (towers.py, blast.py): a tower keeps its own drawing until it is hit, its stump is that
same drawing cut along a ragged line, and what falls off it falls by towers.py.

  attack(view, first, tallest, last) .. the whole raid, worked out once: every tower and the streets, few hits at first, then more and more; `tallest` is when the tallest tower goes. Times are the shot's own seconds
     .targets ........ [(when, (x, up, away), name)] in the order they are hit, in blast.py's and swarm.py's metres: where a drone's laser or missile must point, and when it arrives
     .items(L, t) .... what to paint at t: [(metres away, paint(array))]
     .gone(name, t) .. whether the tower has been hit (then its own drawing is left out: items() has it)
  Hit(T, t, up, how, fall, full) ...... one tower of city(): struck at t, `up` of its height; how 'tip' (leans, slides off, falls) or 'blown'; full False: a far one, which only loses its top in a burst
  places_miami.RAID[view] = attack(...) turns it on.
"""
import functools
import math
import os
import sys

import cv2
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blast as B                # noqa: E402
import places_miami as M         # noqa: E402
import towers                    # noqa: E402
from setparts import dk, mix     # noqa: E402


class Rec:
    """A pen that only writes down what it is asked to paint on a wall: [(u0, v0, u1, v1, colour, corners)], metres."""
    k = 1.

    def __init__(self):
        self.got = []

    def many(self, polys, col):
        for q in polys:
            q = np.asarray(q, float)
            self.got.append((*q.min(0), *q.max(0), tuple(int(v) for v in col[:3]), q))

    def poly(self, q, col=None, line=None, lw=1):
        if col is not None:
            self.many([q], col)

    def lines(self, *a, **k):
        pass


def flat(u, z):
    return np.stack(np.broadcast_arrays(np.asarray(u, float), np.asarray(z, float)), -1)


class Hit(towers.Tower):
    def __init__(self, T, view):
        a = math.radians(T['turn'])
        fx, fz = T['x'] + math.sin(a) * T['deep'] / 2, T['d'] - math.cos(a) * T['deep'] / 2          # the middle of its front foot
        super().__init__(T['seed'] % 99991, fx, fz, T['w'], T['deep'], T['h'], 'bands', turn=-T['turn'])
        self.T, self.where_ = T, view
        light = M.haze(T, view)
        ppm = M.LENS[view][2] / T['d']
        n = {'front': (math.sin(a), -math.cos(a)), 'right': (math.cos(a), math.sin(a)), 'left': (-math.cos(a), -math.sin(a))}
        self.faces = {}
        for k, w in (('front', T['w']), ('right', T['deep']), ('left', T['deep'])):
            r = Rec()
            M.face(r, flat, w, T['h'], T, ppm, 'frl'.index(k[0]), n[k], light, 1. if k == 'front' else .5)
            if k == 'front' and T['mark']:
                M.marks(r, flat, w, T['h'], T, light, n[k])
            self.faces[k] = mix(M.tone(T['col'], n[k]), *light), r.got
        self.wall, self.front = self.faces['front']
        self.roof, self.slab = mix(T['roofcol'], *light), mix((226, 214, 200), *light)
        self.inside = mix(towers.INSIDE, light[0], light[1] * .7)
        self.top = []
        self.hat = {'step': [(.70, 0., T['h'] * .10 + 3), (.25, T['h'] * .10 + 3, T['h'] * .035 + 3)], 'crown': [(.97, 0., 9.)], 'plain': []}.get(T['top'], [(.45, 0., min(7., 3 + T['h'] * .025))])
        self.line = mix(M.INK, light[0], light[1] * .8)
        self.L, self.full = None, True

    def strike(self, t, up=.6, how='tip', fall=1, full=True, fire=True, smoke=True, quick=2.2, blast=None):
        T = self.T
        self.full = full
        if full:
            self.hit(t, up, how, fall, quick, parts=(3, 3) if T['h'] > 60 else (2, 3), blast=blast, burn=True)
            dust = [q for q in self.things if isinstance(q, B.Dust)]
            for j, q in enumerate(dust):                                               # a whole city falls here: fewer clouds, sooner gone, or they hide the ruins
                if j % 3:
                    self.things.remove(q)
                q.l, q.life, q.r = q.l * .62, q.life * .62, q.r * .85
            for q in self.back:                                                        # a wide low block smokes from many small places, not in one giant puff
                if isinstance(q, B.Smoke):
                    q.r = q.r * min(1., 7.5 / (self.w * .26))
            if not smoke:
                self.back = self.back[1:]
            if not fire:
                self.back = [b for b in self.back if not isinstance(b, B.Fire)]
            return self
        r = np.random.default_rng([12, self.seed])                                    # a far or a low one: the top is gone when the burst clears
        w, h = self.w, self.h
        self.t_hit, self.quick, self.fall, self.how, self.lands, self.pieces = t + .12, quick, fall, how, [], []
        n = max(5, int(w / 4))
        u = np.linspace(0, w, n + 1)
        v = h * up + (np.linspace(.5, -.5, n + 1) * fall * .5 + r.uniform(-.22, .22, n + 1)) * min(h * .5, w)
        self.cut = np.stack([u, np.clip(v, h * .12, h * .92)], -1)
        self.stump = np.r_[[[w, 0], [0, 0]], self.cut]
        self.cut_low = float(self.cut[:, 1].min())
        at = self.point(.5, up)
        self.struck = at
        mid = self.world(np.array([w / 2, float(np.median(self.cut[:, 1]))]), self.d * .3)
        low = h < 36
        self.back = []
        if smoke:
            self.back.append(B.Smoke(self.seed + 1, mid, w * .6, t + .1, rise=17., wind=5., life=4., every=.13 if low else .2, big=min(5., w * .2) if low else min(11., w * .34)))
        if fire:
            self.back.append(B.Fire(self.seed + 2, mid - (0, h * .03, 0), w * .8, t + .1, tall=min(w * .5, 5. + h * .14)))
        if fire and low and self.d > 24:                                               # a deep roof burns in more than one place
            for j, (u, n, k) in enumerate(((.24, .68, .30), (.76, .55, .34), (.56, .06, .30))):
                self.back.insert(j, B.Fire(self.seed + 7 + j, self.world(np.array([w * u, float(np.median(self.cut[:, 1])) - 1.]), self.d * n), w * k, t + .2 + .4 * j, tall=5.))
        big = max(w * .7, h * .28) * (.85 if low else 1.)
        self.things = [B.Burst(self.seed + 3, at - self.N * 2, t, min(big, 13. if low else 34.))]
        if low and T['d'] < 260:                                                       # a wide near roof goes behind a row of bursts, never from whole to burnt in one bare drawing
            across, back = max(2, round(w / 15)), max(1, round(self.d / 17))
            for j in range(across * back):
                spot = self.world(np.array([w * (j % across + .5) / across, h * .96]), self.d * (j // across + .5) / back)
                self.things.append(B.Burst(self.seed + 20 + j, spot, t + .1 * M.rnd('rb', self.seed, j), 9.5 + 3. * M.rnd('rs', self.seed, j), slow=1.15))
        if T['d'] < 720:
            self.things += [B.Debris(self.seed + 4, at - self.N * 3, t, 14, w * .05, throw=16., quick=quick, colours=[self.wall, self.inside]), B.Dust(self.seed + 5, self.foot + self.U * w / 2 - self.N * 3, t + .25, reach=min(w, 30.) * 1.1, size=min(w * .2, 4.5), life=2.)]
        return self

    # ------------------------------------------------------------------------------------------ drawing
    def paint_at(self, L, view, t):
        self.L = L
        side = 'right' if (np.array([L.x, 0.]) - np.array([self.T['x'], self.T['d']])) @ np.array([self.U[0], self.U[2]]) > 0 else 'left'
        self.side, self.flank = self.faces[side]
        return self.items(view, t)

    def _whole(self, A, view):
        M.tower(M.Pen(A, self.L.k), self.L, self.T)

    def _face(self, A, view, shape, quads, wall, place, burnt=None, clip=True):
        """One paper face with the windows the tower had when it stood (no line round each: they had none)."""
        P = place(shape)
        x0, y0 = np.maximum(np.floor(P.min(0)).astype(int) - 3, 0)
        x1, y1 = np.minimum(np.ceil(P.max(0)).astype(int) + 4, (A.shape[1], A.shape[0]))
        if x1 <= x0 or y1 <= y0:
            return
        S = A[y0:y1, x0:x1].copy()
        S[:] = wall
        lo, hi = shape.min(0), shape.max(0)
        for q in quads:
            if q[2] > lo[0] and q[0] < hi[0] and q[3] > lo[1] and q[1] < hi[1]:
                cv2.fillPoly(S, [B._i(place(q[5]) - (x0, y0))], q[4], cv2.LINE_AA, B.SH)
        m = np.zeros(S.shape[:2], np.uint8)
        cv2.fillPoly(m, [B._i(P - (x0, y0))], 255, cv2.LINE_AA, B.SH)
        m = m[..., None].astype(np.uint16)
        A[y0:y1, x0:x1] = ((S * m + A[y0:y1, x0:x1] * (255 - m)) // 255).astype(np.uint8)
        B.poly(A, P, None, M.LW, self.line)

    def _hat(self, A, view, p, x, a):
        """The box or steps on the roof go with the pieces they stand on, each piece taking its own slice."""
        lo, hi = p['shape'][:, 0].min(), p['shape'][:, 0].max()
        for wide, z0, tall in self.hat:
            u0, u1 = max(lo, self.w * (.5 - wide / 2)), min(hi, self.w * (.5 + wide / 2))
            if u1 - u0 > .5:
                q = np.array([[u0, self.h + z0], [u1, self.h + z0], [u1, self.h + z0 + tall], [u0, self.h + z0 + tall]])
                B.poly(A, view.xy(self.world(towers._spin(q - p['mid'], a) + x, self.d * .2)), (56, 74, 104) if self.T['top'] == 'crown' else self.wall, M.LW, self.line)

    def _piece(self, A, view, p, x, a, only):
        if only == 1 and p['shape'][:, 1].max() > self.h - .01 and (towers._spin(p['local'], a) + x)[:, 1].min() > 0:
            self._hat(A, view, p, x, a)
        super()._piece(A, view, p, x, a, only)

    def _stump(self, A, view, t):
        """The tower's own drawing, cut along the break; behind it the broken floors, the fire and the smoke."""
        L = self.L
        S = self.stump[::-1]
        kinds = ['break'] * (len(S) - 3) + ['side', 'foot', 'side']
        was, towers.INSIDE = towers.INSIDE, self.inside
        try:
            self._solid(A, view, S, kinds, None, None, lambda: [fn(A) for b in self.back for _, fn in b.items(view, t)], only=0)
        finally:
            towers.INSIDE = was
        c, d = self.cut, self.d
        q = np.concatenate([view.xy(self.world(c[:1], d)), view.xy(self.world(c)), view.xy(self.world(c[-1:], d))])
        f = np.array([L.P(a, b, 0.) for a, b in M.foot(self.T)] + list(view.xy(self.world(np.array([[0., 0.], [self.w, 0.]])))))
        x0, x1 = int(max(0, min(f[:, 0].min(), q[:, 0].min()) - 5)), int(min(A.shape[1], max(f[:, 0].max(), q[:, 0].max()) + 6))
        y0, y1 = int(max(0, q[:, 1].min() - 5)), int(min(A.shape[0], f[:, 1].max() + 6))
        if x1 <= x0 or y1 <= y0:
            return
        if q[0, 0] > q[-1, 0]:
            q = q[::-1]
        keep = np.concatenate([[(x0 - 9., A.shape[0] + 9.), (x0 - 9., q[0, 1])], q, [(x1 + 9., q[-1, 1]), (x1 + 9., A.shape[0] + 9.)]])
        C = A[:y1, :x1].copy()
        M.tower(M.Pen(C, L.k), L, dict(self.T, top='plain', roof=()))
        r, deep = self.cut_low, min(self.h * .12, 14.)
        for i, w in enumerate(self.front):                                             # windows near the break: burnt out
            if w[3] - w[1] < 9 and w[2] - w[0] < 9 and w[3] > r - deep * (.35 + .65 * ((i * 7919) % 97) / 97):
                cv2.fillPoly(C, [B._i(view.xy(self.world(w[5])))], mix(towers.BURNT[i % 3], self.line, .3), cv2.LINE_AA, B.SH)
        m = np.zeros((y1 - y0, x1 - x0), np.uint8)
        cv2.fillPoly(m, [B._i(keep - (x0, y0))], 255, cv2.LINE_AA, B.SH)
        m = m[..., None].astype(np.uint16)
        A[y0:y1, x0:x1] = ((C[y0:y1, x0:x1] * m + A[y0:y1, x0:x1] * (255 - m)) // 255).astype(np.uint8)
        side = view.xy(self.world(np.array([[0., 0.], [self.w, 0.]]), 0.)), view.xy(self.world(np.array([[0., 0.], [self.w, 0.]]), d))
        cut = view.xy(self.world(c))
        B.poly(A, cut, None, M.LW, self.line, False)
        if side[1][1, 0] > side[0][1, 0]:                                              # the break runs on along the side we see
            B.poly(A, view.xy(np.stack([self.world(c[-1]), self.world(c[-1], d)])), None, M.LW, self.line, False)
        if side[1][0, 0] < side[0][0, 0]:
            B.poly(A, view.xy(np.stack([self.world(c[0]), self.world(c[0], d)])), None, M.LW, self.line, False)


class Scorch:
    """A burnt patch on the road, with a ragged edge."""
    def __init__(self, seed, x, d, wide, t0):
        self.x, self.d, self.wide, self.t0, self.seed = x, d, wide, t0, seed

    def paint(self, A, L, t):
        g = min(1., (t - self.t0) / .3)
        q = M.lump(0, 0, self.wide * g, self.wide * .55 * g, ('scorch', self.seed), 9, .3)
        cv2.fillPoly(A, [B._i(L.P(self.x + q[:, 0], self.d + q[:, 1], 0.))], (66, 58, 64), cv2.LINE_AA, B.SH)


class Attack:
    def __init__(self, view, hits, fires, scorch):
        self.view, self.hits, self.fires, self.scorch, self.char = view, hits, fires, scorch, {}
        self.targets = sorted([(h.T_when, tuple(float(v) for v in h.struck), n) for n, h in hits.items()] + [(s.t0, (s.x, 0., s.d), f'street {i}') for i, s in enumerate(scorch)])

    def burnt(self, x, d, t):
        """Whether a palm or a tree here has been burnt black by a fire beside it."""
        if (x, d) not in self.char:
            self.char[x, d] = min([s.t0 + .5 for s in self.scorch if abs(s.x - x) < s.wide + 5 and abs(s.d - d) < s.wide * .6 + 7], default=1e9)
        return t > self.char[x, d]

    def gone(self, name, t):
        h = self.hits.get(name)
        return h is not None and t >= h.t_hit

    def items(self, L, t):
        view = M.view_of(L)
        out = []
        for name, h in self.hits.items():
            if t < h.T_when or not L.seen(h.T['x'], h.T['d'], h.T['w'] + (h.T['h'] if h.full else 30.) + 25.):
                continue
            got = h.paint_at(L, view, t)
            out += got if t >= h.t_hit else got[1:]                                    # until the top goes it is drawn with the rest of the city
        for s in self.scorch:
            if t > s.t0 and L.seen(s.x, s.d, 40):
                out.append((s.d + 9., lambda A, s=s: s.paint(A, L, t)))
        for x, d, th in self.fires:
            if L.seen(x, d, 70):
                out += th.items(view, t)
        return out


@functools.lru_cache(4)
def attack(view='air', first=.9, tallest=2.5, last=7.1, end=9.6):
    """The raid. One hit, then a few, then too many to follow; by `last` every tower we can see has been struck."""
    city = [q for q in M.city(view) if not q['name'].startswith(('beach', 'island'))]
    lens = lambda t: M.lens(view, t + M.START[view])                                   # noqa: E731
    order = sorted((q for q in city), key=lambda q: M.rnd('raid', q['name']))
    see = [q for q in order if any(lens(t).seen(q['x'], q['d'], q['w']) for t in (0., end * .5, end))]
    opening = ['navy tower', 'stepped cream', 'white round']                           # the first ones are big, clear and in the open
    names = [n for n in opening if n in {q['name'] for q in see}] + [q['name'] for q in see if q['name'] not in opening + ['panorama']]
    by = {q['name']: q for q in see}
    hits = {}
    n = len(names)
    for i, name in enumerate(names):
        T = by[name]
        when = first + (last - first) * ((i / (n - 1)) ** .52 if i else 0.)
        hits[name] = when, T
    for i, T in enumerate(sorted((by[k] for k in names if by[k]['d'] < 240), key=lambda q: q['x'])):      # the near roofs go while they are in the middle of the picture
        mid = (T['x'] - 58.) / M.SPEED
        hits[T['name']] = min(last, max(first + 1.6 + .5 * i, mid - .4)), T
    if 'panorama' in by:
        hits['panorama'] = tallest, by['panorama']
    done = {}
    for name, (when, T) in sorted(hits.items(), key=lambda q: q[1][0]):
        key = M.rnd('r', name)
        near = [q for q in see if q['name'] != name and abs(q['d'] - T['d']) < (q['deep'] + T['deep']) / 2 + 4]
        gap = {1: 1e3, -1: 1e3}
        for q in near:                                                                 # the freer side, so it does not fall through a neighbour that still stands
            s = 1 if q['x'] > T['x'] else -1
            free = abs(q['x'] - T['x']) - (q['w'] + T['w']) / 2
            if q['name'] in done and hits[q['name']][0] < when - .8:
                free += 40
            gap[s] = min(gap[s], free)
        fall = 1 if gap[1] >= gap[-1] else -1
        shown = lens(when).seen(T['x'], T['d'], T['w'])
        full = T['d'] < 730 and T['h'] > 44 and shown and T['top'] != 'round' and 'foot' not in T
        up = .24 + .30 * key if T['h'] > 90 else .32 + .28 * key
        if name == 'panorama':
            up, fall = .46, -1
        if T['h'] < 36:
            up = .5
        h = Hit(T, view)
        h.strike(when, up, 'tip', fall, full, fire=T['d'] < 950 and key < .8, smoke=(T['d'] < 720 and M.rnd('sm', name) < .55) or M.rnd('sm', name) < .3 or name in opening + ['panorama'],
                 blast=None if name != 'panorama' else 40.)
        h.T_when = when
        done[name] = h
    # the streets
    fires, scorch = [], []
    spots = []
    for j, (d0, d1) in enumerate(M.ROADS[:5]):
        for i in range(-14, 26):
            x = i * 26. + 20 * M.rnd('fx', j, i)
            if x < M.coast((d0 + d1) / 2) - 12 and M.rnd('fk', j, i) < (.62 if j else .5):
                spots.append((x, (d0 + d1) / 2 + 3 * (M.rnd('fd', j, i) - .5)))
    for c, x in enumerate(M.CROSS):
        for i in range(9):
            d = 170 + 46 * i + 24 * M.rnd('fcd', c, i)
            if x < M.coast(d) - 12 and M.rnd('fck', c, i) < .5:
                spots.append((x, d))
    spots = [q for q in spots if any(lens(t).seen(q[0], q[1], 10) for t in (0., 3., 6., end))]
    for i in range(150):                                                              # parks, courts, car parks: nothing is spared
        x, d = -40 + 420 * M.rnd('gx', i), 160 + 270 * M.rnd('gd', i)
        c = max(k for k, v in enumerate(M.CROSS) if v < x)
        row = next((k for k, (a, b) in enumerate(M.ROWS) if a + 4 < d < b - 4), None)
        if row is not None and M.plot(row, c) and x < M.coast(d) - 12 and any(lens(t).seen(x, d, 10) for t in (0., 3., 6., end)):
            spots.append((x, d))
    spots.sort(key=lambda q: M.rnd('fo', *q))
    for i, (x, d) in enumerate(spots):
        when = first + 1.2 + (last - first - 1.) * (i / len(spots)) ** .6
        s = 900 + i
        wide = 9 + 9 * M.rnd('fw', i)
        scorch.append(Scorch(s, x, d, wide * .8, when))
        fires += [(x, d, B.Burst(s, (x, 3., d), when, 5. + 5 * M.rnd('fs', i))), (x, d, B.Fire(s, (x, 0., d), wide, when + .1, tall=5. + 5 * M.rnd('ft', i))),
                  (x, d, B.Debris(s, (x, 1., d), when, 9, .9, throw=11., quick=1.6))]
        if i % 3 == 0:
            fires.append((x, d, B.Smoke(s, (x, 4., d), wide * .6, when + .2, rise=11., wind=4., life=3.2, every=.16, big=wide * .3)))
    for i in range(9):                                                                 # and across the bay, the far beach
        x, when = -500 + 330 * i + 200 * M.rnd('bx', i), first + 2.6 + (last - first - 2.6) * M.rnd('bw', i)
        p = (x, 40., 3850.)
        fires += [(x, 3850., B.Burst(700 + i, p, when, 95., slow=1.6)), (x, 3850., B.Fire(700 + i, (x, 0., 3850.), 170., when + .2, tall=75.)),
                  (x, 3850., B.Smoke(700 + i, p, 90., when + .2, rise=62., wind=16., life=6., every=.4, big=52.))]
    return Attack(view, done, fires, scorch)


if __name__ == '__main__':
    r = attack()
    for q in r.targets:
        print('%.2f  %s  (x %.0f, up %.0f, away %.0f)' % (q[0], q[2], *q[1]))
