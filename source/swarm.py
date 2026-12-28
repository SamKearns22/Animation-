"""MAP  swarm: things that fly along paths, one or hundreds: how many by when, from which sides, to which places, no two in step, each with its own trail. House look, and a function of time from a seed.

  Swarm(seed, targets, when, ...) .. targets: [(x, y, z)] in metres, taken in a shuffled order, over and over; or targets(i, r) -> (x, y, z), r its own chances
     when ...... [(seconds, how many have ARRIVED by then)], e.g. [(.6, 1), (1.4, 11), (3.3, 300)]: between two of them the rush builds evenly by multiplying
     sides ..... how often from each: dict(left=1, right=1, high=.6, over=.8). 'over' comes from beside and above the camera, big, and shrinks away from us (it needs view, to know where we stand)
     first ..... which side the very first comes from, when it must be seen
     flight .... shortest and longest seconds in the air;  weave: metres it wanders off its line (a drone; 0 = a missile);  size: its length in metres
     thing ..... what is drawn: thing(array, f) with f a Fly (below); `missile` is here, a film hands in its own (the drone)
     trail ..... None, or dict(secs, wide, colour): little lumps of smoke left hanging along its way, closest behind it, breaking up at the old end
     start ..... how far off, in metres, those from the left, right and high begin; near: drawn this much nearer than they are (so one that hits a wall is seen to)
     leave ..... True: it does not stop at the target but flies on (a pass, not a hit)
  .arrivals ................ [(seconds, (x, y, z), number)] in order: what a film hangs its blasts on, so each lands where it points
  .up(t) ................... how many are in the air
  .items(view, t) .......... for blast.scene
  Fly ...................... i, t; nose, tail (dots), at (its middle, dots), px (dots to a metre at nose and at tail), ahead (1 side on, 0 straight away from us or at us), away (True: we see its tail), turn (degrees
                             on the page, 0 to the right, anticlockwise), lean (-1 to 1: which way it is curving), size
    python3 source/swarm.py OUT.jpg     a night swarm, nothing hit
"""
import os
import sys

import numpy as np

import blast as B
from blast import INK


class Fly:
    pass


class Swarm:
    def __init__(self, seed, targets, when, sides=None, flight=(.9, 1.35), size=7., weave=0., thing=None, trail=True, leave=False, view=None, look='day', arch=1., start=(75, 115), near=0., first=None):
        self.near, self.seed, self.size, self.weave, self.thing, self.leave = near, seed, size, weave, thing or missile, leave
        self.trail = dict(secs=.36, wide=.14, colour={'day': (226, 220, 208), 'night': (98, 100, 116)}[look]) if trail is True else trail
        sides = sides or dict(left=1, right=1, high=.7, over=.7)
        n = int(when[-1][1])
        r = np.random.default_rng([21, seed])
        t = np.interp(np.log(np.arange(1, n + 1)), np.log([max(1, c) for _, c in when]), [s for s, _ in when])
        gap = np.gradient(t) if n > 1 else np.zeros(1)
        t = t + np.where(np.arange(n) == 0, 0, r.uniform(-.7, .7, n) * np.clip(gap, .01, .2))          # no two in step
        names = list(sides)
        side = r.choice(len(names), n, p=np.array([sides[k] for k in names], float) / sum(sides.values()))
        if first:                                                               # the one everybody watches
            side[0] = names.index(first)
        order = np.concatenate([r.permutation(len(targets)) for _ in range(n // len(targets) + 1)]) if not callable(targets) else None
        S, E, C, F = np.zeros((n, 3)), np.zeros((n, 3)), np.zeros((n, 3)), r.uniform(*flight, n)
        for i in range(n):
            q = np.random.default_rng([22, seed, i])
            e = np.asarray(targets(i, q) if callable(targets) else targets[order[i]], float)
            k = names[side[i]]
            if k == 'over':
                if view is None:
                    raise ValueError("swarm: sides 'over' needs view= (where the camera stands)")
                x, y, z = view.eye
                s = q.choice((-1, 1)) * q.uniform(1.5, 9), q.uniform(3, 11), q.uniform(6, 16)
                s = np.array([x + s[0], y + s[1], z + s[2]])
                lift = q.uniform(.03, .12)
            else:
                far = q.uniform(*start)
                s = e + {'left': (-far, q.uniform(8, 75), q.uniform(-50, -4)), 'right': (far, q.uniform(8, 75), q.uniform(-50, -4)), 'high': (q.uniform(-45, 45), far * 1.15, q.uniform(-30, -4))}[k]
                lift = q.uniform(.02, .14) if k != 'high' else 0.
            S[i], E[i] = s, e
            C[i] = (s + e) / 2 + np.array([0, np.linalg.norm(e - s) * lift * arch, 0]) + q.uniform(-.05, .05, 3) * np.linalg.norm(e - s) * arch
        self.S, self.E, self.C, self.secs, self.land = S, E, C, F, t
        self.pow = np.where(np.array(names)[side] == 'over', 1.75, 1.12)                # what starts beside us is seen for a moment before it is gone into the distance
        self.wob = r.uniform(0, 6.3, (n, 3)), r.uniform(3.5, 7., (n, 3))
        self.arrivals = sorted([(float(t[i]), tuple(E[i]), i) for i in range(n)])

    def up(self, t):
        return int(((t > self.land - self.secs) & (t < self.land)).sum())

    def where(self, i, t):
        """Metres, for flyers i (a list) at times t (the same shape, or one more axis)."""
        i = np.asarray(i)
        q = (t - (self.land[i] - self.secs[i])) / self.secs[i]
        q = np.clip(q, 0, None) if self.leave else np.clip(q, 0, 1)
        g = (q ** self.pow[i])[..., None]
        p = (1 - g) ** 2 * self.S[i] + 2 * g * (1 - g) * self.C[i] + g * g * self.E[i]
        if self.leave:
            p = np.where(g > 1, self.E[i] + 2 * (self.E[i] - self.C[i]) * (g - 1), p)
        if self.weave:
            a, b = self.wob
            p = p + self.weave * np.sin(a[i] + b[i] * np.asarray(t)[..., None]) * (1 if self.leave else np.clip(4 * g * (1 - g), 0, 1))
        return p

    def items(self, view, t):
        T = self.trail['secs'] if self.trail else 0.
        start = self.land - self.secs
        on = np.flatnonzero((t > start) & (t < (1e9 if self.leave else self.land) + 0 * start))
        out = []
        if self.trail:
            hang = np.flatnonzero((t > start) & (t < self.land + T))
            if len(hang):
                gap = .011                                                              # a lump every so often, each left where it was made
                k = np.floor(t / gap)[None] - np.arange(int(T / gap) + 1)
                ts = np.repeat(k * gap, len(hang), 0) if k.ndim == 2 else np.repeat(k[None] * gap, len(hang), 0)
                ts = ts + (self.wob[0][hang, :1] / 6.3) * gap * .5
                old = t - ts
                ok = (ts >= start[hang][:, None]) & (ts <= self.land[hang][:, None]) & (old > .02) & (old < T)
                x, y, s = view.at(self.where(np.repeat(hang[:, None], ts.shape[1], 1), ts))
                q = old / T
                j = (hang[:, None] * 13 + np.round(ts / gap).astype(int) * 7) % len(B.LUMP)
                r = np.minimum(self.size * self.trail['wide'] * (.62 + .7 * q) * np.clip((1 - q) / .6, 0, 1) * (.7 + .6 * ((j * 5) % 11) / 10) * s, 24 * view.k) * ok
                near = s > 1.6 * np.median(s[ok]) if ok.any() else ok
                for close in (False, True):                                             # those far off as one cloud, those close to us as another in front
                    m = np.argwhere(ok & (near == close))
                    if len(m):
                        d = view.f * view.k / float(np.median(s[ok & (near == close)]))
                        L = [(B.LUMP[j[a, b]], x[a, b], y[a, b], r[a, b], r[a, b]) for a, b in m if r[a, b] > 1.6]
                        out.append((d + (1 if close else 25) - self.near, lambda a, L=L, close=close: B.heap(a, L, self.trail['colour'], B.LINE * (.9 if close else .5))))
        if len(on):
            p, q = self.where(on, t), self.where(on, t - .02)
            v = p - q
            v = np.where(np.linalg.norm(v, axis=1, keepdims=True) > 1e-6, v, self.where(on, t + .02) - p)
            d = v / np.maximum(np.linalg.norm(v, axis=1, keepdims=True), 1e-6)
            w = self.where(on, t - .1)
            bend = np.cross(d, (p - w) / np.maximum(np.linalg.norm(p - w, axis=1, keepdims=True), 1e-6))[:, 1] * 8
            tail = p - d * self.size
            for m, i in enumerate(on):
                if min(p[m, 2], tail[m, 2]) - view.eye[2] < view.near:
                    continue
                (x0, y0, s0), (x1, y1, s1) = view.at(p[m]), view.at(tail[m])
                f = Fly()
                f.i, f.t, f.nose, f.tail, f.px, f.size = int(i), t, np.array([x0, y0]), np.array([x1, y1]), (s0, s1), self.size
                f.at, f.ahead, f.away = (f.nose + f.tail) / 2, float(np.hypot(*d[m, :2])), bool(d[m, 2] > 0)
                f.turn, f.lean = float(np.degrees(np.arctan2(y1 - y0, x0 - x1))), float(np.clip(bend[m], -1, 1))
                out.append((view.far(p[m, 2]) - self.near, lambda a, f=f: self.thing(a, f)))
        return out


MISSILE = dict(body=(214, 210, 198), nose=(148, 60, 48), fin=(120, 122, 126), jet=((240, 164, 62), (214, 92, 38)))


def missile(a, f, c=MISSILE):
    """A flat paper missile: body, painted nose, two fins, a short flame. Seen from the tail end it shortens and shows its round back."""
    ax = f.nose - f.tail
    L = max(np.hypot(*ax), 1e-3)
    u = ax / L if L > .5 else np.array([1., 0.])
    n = np.array([-u[1], u[0]])
    fat = .045 + .027 * float(np.clip((26 - f.px[1]) / 14, 0, 1))              # drawn a little fat far off, or it is a hair
    w0, w1 = f.size * fat * f.px[0], f.size * fat * f.px[1]                 # half its width at the nose and at the tail
    P = lambda q, s: f.tail + u * L * q + n * s * (w1 + (w0 - w1) * q)         # noqa: E731
    k = a.shape[1] / 1080
    beat = (f.i * .37 + f.t * 12) % 1
    jet = (1.8 + 1.4 * beat) * w1 * 2 * max(f.ahead, .25)
    tip = f.tail - u * jet
    if w1 < 2.2 * k:                                                          # far off: a dart and its flame
        B.poly(a, [f.tail + n * w1, tip, f.tail - n * w1], c['jet'][0], 0)
        B.poly(a, [P(0, 1.2), P(.8, 1.2), P(1, 0), P(.8, -1.2), P(0, -1.2)], c['body'], B.LINE * .5)
        return
    pen = B.LINE if w1 > 8 * k else B.LINE * .5
    B.poly(a, [f.tail + n * w1 * .95, f.tail - u * jet * .5 + n * w1 * .7, tip, f.tail - u * jet * .45 - n * w1 * .75, f.tail - n * w1 * .95], c['jet'][1], pen)
    if w1 > 5 * k:
        B.poly(a, [f.tail + n * w1 * .5, f.tail - u * jet * .6, f.tail - n * w1 * .5], c['jet'][0], 0)
    e = np.sqrt(max(0., 1 - f.ahead ** 2)) if f.away else 0.
    fins = [(np.cos(q), np.sin(q)) for q in (.55, 2.6, 3.69, 5.73)] if e > .35 else [(1, 0), (-1, 0)]
    for s, o in fins if e > .35 else []:                                      # four fins, seen from behind
        O = n * s * w1 + u * o * w1 * e
        B.poly(a, [f.tail + O, f.tail + O * 3, f.tail + O * 3 + u * L * .1, f.tail + O + u * L * .26], c['fin'], pen)
    for s in (1, -1) if e <= .35 else ():
        B.poly(a, [P(.02, s), P(-.03, s * 2.7), P(.1, s * 2.7), P(.24, s)], c['fin'], pen)
    B.poly(a, [P(0, 1), P(.78, 1), P(.78, -1), P(0, -1)], c['body'], pen)
    B.poly(a, [P(.78, 1), P(.88, .86), P(.96, .5), P(1, 0), P(.96, -.5), P(.88, -.86), P(.78, -1)], c['nose'], pen)
    if f.away and f.ahead < .97:                                              # its round back, as wide as we see it end on
        th = np.linspace(0, 2 * np.pi, 18, endpoint=False)
        for g, col in ((1., c['fin']), (.6, (58, 54, 56))):
            B.poly(a, f.tail + np.outer(np.cos(th), n) * w1 * g + np.outer(np.sin(th), u) * w1 * g * e, col, pen)
        lump = B.LUMP[(f.i + int(f.t * 12)) % len(B.LUMP)]                      # its fire, blown back towards us: ragged pieces, larger as they come
        for g, back, col in ((.95, 1.5, c['jet'][1]), (.6, .9, c['jet'][0])):
            B.poly(a, f.tail - u * w1 * back + lump * w1 * g * (1, .9), col, pen)


if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from PIL import Image
    import practice
    V = B.View((0, 12, 0), 3400, 1150)
    sw = Swarm(1, lambda i, r: (r.uniform(-45, 45), 3, r.uniform(345, 360)), [(.6, 1), (1.4, 11), (3.3, 300)], view=V, look='night')
    practice.strip(sys.argv[1], lambda im, t: B.scene(im, V, t, [sw]), (.2, .5, .9, 1.3, 2., 2.6, 3.1), bg=Image.new('RGB', (1080, 1920), (38, 46, 70)), tall=860)
