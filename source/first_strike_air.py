#!/usr/bin/env python3
"""MAP  first_strike_air: the drones of shots 1 and 2 of First Strike, their tiny blue lasers and their missiles, and when the city falls. Places: places_miami.py; the drone: drone.py; the fall: miami_hit.py.

  begin(F) ............. once, from first_strike.py: hangs everything on the plan's own times (F: film_plan.Film), so Sam's recordings move it all by themselves
  In(...) .............. shot 1: drones pour in past us from beside the camera and race for the towers. .entries: when each comes by (the sound's times)
  Fleet(...) ........... shot 2: drones from the sea on the right, near ones flashing by, far ones many; at(i, t) is where one is
  Fire(fleet, raid) .... each hit of the raid gets a drone that fired it: a laser (two of three) or a missile, landing exactly when and where the raid's burst is drawn
Everything is metres on Miami's own plan (x right, up, z away) and true size: a drone is 2.4 m across. Times here are seconds of the shot.
"""
import math

import numpy as np

import blast as B
import drone
import miami_hit
import places_miami as M
import swarm

BLUE, PALE = (46, 124, 232), (196, 230, 252)


class In:
    """Each flies a straight line on the plan, from just outside the picture beside our eye to its own place over the city, getting further away at a steady rate; so it sweeps in huge and shrinks to a dash."""
    FAR = 3.0                                                                             # seconds from beside us to the towers

    def __init__(self, secs, first=.0, n=235, seed=4):                          # in from the first picture (Sam, 28 Dec: "make the drones come in quicker"; it was 1.1 s of calm, then slower)
        r = np.random.default_rng([33, seed])
        k = np.arange(n)
        self.t0 = first + (secs - first - .1) * (k / n) ** 1.15 + np.where(k < 1, 0, r.uniform(-.06, .06, n))
        self.z0, self.z1 = r.uniform(3.2, 6.5, n), r.uniform(560, 830, n)
        side = np.where(k == 0, -1, np.where(k == 1, 1, r.choice((-1, 1), n)))            # the first from the left, the next from the right
        u, v = r.random(n), r.random(n)
        high = r.random(n) < .76
        self.tx = 30 + 1020 * u
        self.ty = np.where(high, 40 + 500 * v ** .9, 540 + 520 * v)                       # its place on the page when it is far: the sky, or before the towers
        self.sx = 540 + side * (540 + 2376 * 1.5 / self.z0)                               # wholly outside the picture as it comes level with us
        self.sy = r.uniform(-250, 1500, n)
        over = r.random(n) < .3                                                           # three in ten come from above our heads instead
        over[:4] = False
        self.sx[over], self.sy[over] = r.uniform(-300, 1380, over.sum()), -2376 * .9 / self.z0[over]
        self.sy[:2] = 700, 1050
        self.tx[:2], self.ty[:2] = 610, 330
        self.wob, self.w = r.uniform(0, 6.3, (n, 2)), r.uniform(1.6, 3.2, (n, 2))
        self.n, self.entries = n, sorted(float(q) for q in self.t0)

    def at(self, i, t):
        """(page x, page y, metres away) as a flight in metres would show it."""
        z = self.z0[i] * (self.z1[i] / self.z0[i]) ** ((t - self.t0[i]) / self.FAR)
        k = self.z0[i] / z
        sway = 2376 * .5 / z * min(1., (t - self.t0[i]) / .6)
        return (self.tx[i] + (self.sx[i] - self.tx[i]) * k + sway * math.sin(self.wob[i, 0] + self.w[i, 0] * t), self.ty[i] + (self.sy[i] - self.ty[i]) * k + .6 * sway * math.sin(self.wob[i, 1] + self.w[i, 1] * t), z)

    def items(self, view, t):
        out = []
        for i in np.flatnonzero(self.t0 <= t):
            x, y, z = self.at(i, t)
            ppm = view.f * view.k / z
            if ppm * drone.SPAN < 3 * view.k or not -1.5 * ppm < x * view.k < 1080 * view.k + 1.5 * ppm:
                continue
            k = (self.tx[i] - 540) / 2376                                                 # how far across it goes for each metre away
            bank = 15 * math.cos(self.wob[i, 0] + self.w[i, 0] * t) + (self.tx[i] - self.sx[i]) / 45 * self.z0[i] / z
            x, y = view.k * x, view.k * y
            out.append((z, lambda a, i=i, x=x, y=y, ppm=ppm, k=k, bank=bank, z=z: drone.draw(a, float(x), float(y), float(ppm), side=(math.degrees(math.atan(k)) * 1.5, 19 if y < 1236 * view.k else 4),
                                                                                              bank=max(-38., min(38., bank)), seed=int(i), t=t)))
        return out


class Fleet:
    def __init__(self, secs, n=300, seed=8):
        r = np.random.default_rng([31, seed])
        near = r.random(n) < .07
        self.z = np.where(near, r.uniform(8.5, 15, n), np.exp(r.uniform(math.log(19), math.log(125), n)))
        self.vx = -r.uniform(4, 13, n)
        half = 540 / 1200 * self.z + 2
        cross = 2 * half / (M.SPEED - self.vx)
        k = np.arange(n) / n
        self.t0 = -1.2 + (secs + 1.4) * k ** .62                                          # when it is in the middle of the page: a few at the cut, then more and more
        self.t0[near] = np.clip(self.t0[near], .7, None)
        self.cross, self.half = cross, half
        self.x0 = 58 + M.SPEED * self.t0 + r.uniform(-.25, .25, n) * half
        self.up = 150 + self.z * np.where(r.random(n) < .72, r.uniform(.06, .47, n), r.uniform(-.2, .06, n))
        self.wob, self.w = r.uniform(0, 6.3, (n, 2)), r.uniform(1.1, 2.4, (n, 2))
        self.n = n

    def at(self, i, t):
        s = t - self.t0[i]
        a = .012 * self.z[i]
        return np.array([self.x0[i] + self.vx[i] * s + a * math.sin(self.wob[i, 0] + self.w[i, 0] * t), self.up[i] + a * math.sin(self.wob[i, 1] + self.w[i, 1] * t), self.z[i]])

    def lean(self, i, t):
        return 16 * math.cos(self.wob[i, 1] + self.w[i, 1] * t)

    def seen(self, t, pad=0.):
        """Which are on the page at t (a hand's width of the edge left out with pad, dots)."""
        eye = 58 + M.SPEED * t
        x = self.x0 + self.vx * (t - self.t0)
        return np.flatnonzero(np.abs(x - eye) * 1200 / self.z < 560 + 1200 * 1.4 / self.z - pad)

    def items(self, view, t):
        out = []
        for i in self.seen(t):
            p = self.at(i, t)
            x, y, ppm = view.at(p)
            if -90 < y < 2000:
                out.append((view.far(p[2]), lambda a, i=i, x=x, y=y, ppm=ppm: drone.draw(a, float(x), float(y), float(ppm), side=(286, -9 if self.up[i] < 150 else 9), bank=self.lean(i, t), seed=int(i), t=t)))
        return out


def capsule(a, p, q, w, col):
    d = np.subtract(q, p)
    L = max(float(np.hypot(*d)), 1e-6)
    u, n = d / L, np.array([-d[1], d[0]]) / L
    pts = [np.asarray(e) + w / 2 * (s * u * math.sin(b) + n * math.cos(b)) for e, s in ((q, 1), (p, -1)) for b in (np.linspace(0, math.pi, 5) if s == 1 else np.linspace(math.pi, 0, 5)[::1])]
    B.poly(a, [tuple(v) for v in pts], col, line=0)


class Fire:
    LASER, SHOT = .24, .62                                                                # seconds from the drone to the wall

    def __init__(self, fleet, raid, end, seed=6):
        r = np.random.default_rng([32, seed])
        self.fleet, self.bolts = fleet, []
        for k, (when, p, _) in enumerate(raid.targets):
            if p[2] > 1700:                                                               # the far beach: too far for anything of theirs to be seen
                continue
            rocket = k % 3 == 1
            go = self.SHOT if rocket else self.LASER
            t0 = when - go
            on = [i for i in fleet.seen(t0, 60) if fleet.z[i] < p[2] - 25 and 40 < self._row(i, t0) < 1000]
            if t0 < 0 or not on:
                continue
            here = M.lens('air', M.START['air'] + t0).p(*[p[0], p[2], p[1]])[0]
            on.sort(key=lambda i: abs(self._col(i, t0) - here) + 260 * r.random())        # one that is over that part of the city
            self.bolts.append((t0, go, on[0], np.asarray(p, float), rocket, k))
            if not rocket and r.random() < .6:                                            # and a second bolt right behind the first
                self.bolts.append((t0 + .11, go, on[0], np.asarray(p, float), False, k))
        self.times = sorted((q[0], q[4]) for q in self.bolts)                             # (when, is it a missile): for the sounds

    def _row(self, i, t):
        p = self.fleet.at(i, t)
        return M.lens('air', M.START['air'] + t).p(p[0], p[2], p[1])[1]

    def _col(self, i, t):
        p = self.fleet.at(i, t)
        return M.lens('air', M.START['air'] + t).p(p[0], p[2], p[1])[0]

    def items(self, view, t):
        out = []
        for t0, go, i, e, rocket, k in self.bolts:
            u = (t - t0) / go
            if not 0 <= u < 1:
                continue
            s = self.fleet.at(i, t0) + np.array([-.45, -.12, 0])
            L = np.linalg.norm(e - s)
            if rocket:
                v = u ** 1.5                                                              # it drops off the drone, then goes
                p, q = s + (e - s) * v - [0, 1.1 * math.sin(math.pi * u), 0], s + (e - s) * max(0, v - 2.4 / L) - [0, 1.1 * math.sin(math.pi * u), 0]
                (x0, y0, s0), (x1, y1, s1) = view.at(p), view.at(q)
                f = swarm.Fly()
                f.i, f.t, f.nose, f.tail, f.px, f.size = k, t, np.array([x0, y0]), np.array([x1, y1]), (s0, s1), 2.4
                d = (e - s) / L
                f.at, f.ahead, f.away, f.lean = (f.nose + f.tail) / 2, float(np.hypot(*d[:2])), True, 0.
                f.turn = math.degrees(math.atan2(y1 - y0, x0 - x1))
                if max(s0, s1) * 2.4 > 5:
                    out.append((view.far(p[2]), lambda a, f=f: swarm.missile(a, f)))
                else:
                    out.append((view.far(p[2]), lambda a, f=f: capsule(a, f.tail, f.nose + (f.nose - f.tail) * .5, 3., (226, 220, 206))))
            else:
                p, q = s + (e - s) * u ** 1.25, s + (e - s) * min(1., (u + .1) ** 1.25)
                (x0, y0, s0), (x1, y1, s1) = view.at(p), view.at(q)
                w = max(6., min(12., .17 * (s0 + s1) / 2)) * view.k
                out.append((view.far(p[2]), lambda a, p=(x0, y0), q=(x1, y1), w=w: (capsule(a, p, q, w + 3, (24, 48, 96)), capsule(a, p, q, w, BLUE), capsule(a, p, q, w * .36, PALE))))
        return out


NOW = {}


def begin(F):
    """Both shots hung on the plan: when they start, how long they last, and the word the tallest tower goes on."""
    shots = F.D['shots']
    a, b, c = shots[:3]
    M.START['bay'], M.START['air'] = a['t0'], b['t0']
    came = In(b['t0'] - a['t0'], first=0.)
    M.THINGS['bay'] = [came]
    end = c['t0'] - b['t0']
    tall = F.when('"entire"', b['n'], b) - b['t0']
    M.RAID['air'] = miami_hit.attack('air', first=.55, tallest=tall, last=end - 1.9, end=end)
    fleet = Fleet(end)
    M.THINGS['air'] = [fleet, Fire(fleet, M.RAID['air'], end)]
    NOW.update(came=came, fleet=fleet, fire=M.THINGS['air'][1], raid=M.RAID['air'], bay=(a['t0'], b['t0']), air=(b['t0'], c['t0']))
