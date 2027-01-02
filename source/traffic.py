"""MAP  traffic: flat traffic on a straight road, for any film: cars, taxis, buses, vans and pick-ups seen from a roof, a window or the kerb, that drive, keep their distance, and brake. Nobody is seen in them.
House look: flat faces, one line, a hard-edged shadow. A function of time from a seed: the drive is worked out once, any moment can be drawn alone. Metres: x right, y up, z away (blast.py's View).

  Road(foot, angle) ............ a straight road: foot = (x, y, z) a point on its middle line, angle = degrees it heads to the right of straight away from us
     .at(s, o, up) ............. metres on it: s along (away from us), o across (right is plus), up
  Traffic(seed, road, lanes, secs) ... lanes: [(o, way, speed)], way 1 drives away from us, -1 towards us, metres a second; secs: how long the shot is
     brake: when they see it (None: they never stop); near, far: which stretch of the road has cars; mix: {kind: share}; gap: metres between them; sun: where a shadow falls, (across, along) metres
     hold: {lane number: when it starts to slow}, for one lane that brakes at another time
     .items(view, t) ........... for blast.scene: [(how far, paint(array))], one a car
  one(a, view, road, s, o, way, kind, colour, stop) ... a single vehicle, parked or placed by a film
  KINDS ........................ saloon, hatch, taxi, van, pickup, bus: long, wide, high, in metres (sizes of a Samand, a Pride, a Zamyad, a 12 m city bus)
    python3 source/traffic.py OUT.jpg      every kind from both ends, and a road that brakes
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blast as B            # noqa: E402

KINDS = {'saloon': (4.5, 1.72, 1.46), 'taxi': (4.5, 1.72, 1.46), 'hatch': (3.9, 1.62, 1.45), 'van': (4.7, 1.8, 2.0), 'pickup': (4.9, 1.75, 1.75), 'bus': (12., 2.5, 3.1)}
PAINT = [(232, 228, 218)] * 6 + [(186, 188, 188)] * 3 + [(122, 126, 130)] * 2 + [(72, 76, 84)] * 2 + [(142, 66, 56), (84, 104, 130), (196, 184, 158)]
OWN = {'taxi': [(226, 178, 62), (218, 170, 56)], 'pickup': [(78, 116, 160)], 'bus': [(196, 78, 62), (222, 220, 208), (92, 138, 112)], 'van': [(230, 226, 214), (198, 198, 192)]}
MIX = {'saloon': .44, 'hatch': .25, 'taxi': .16, 'van': .05, 'pickup': .06, 'bus': .04}
GLASS, TYRE, SHADOW = (66, 80, 92), (44, 42, 46), (88, 86, 92)
LAMP, TAIL, STOP = (246, 236, 204), (150, 52, 44), (236, 62, 44)


def shade(c, k):
    return tuple(int(min(255, max(0, v * k))) for v in c)


class Road:
    def __init__(self, foot=(0., 0., 0.), angle=0.):
        a = np.radians(angle)
        self.foot, self.ahead, self.side = np.asarray(foot, float), np.array([np.sin(a), 0, np.cos(a)]), np.array([np.cos(a), 0, -np.sin(a)])

    def at(self, s, o=0., up=0.):
        s, o, up = np.broadcast_arrays(np.asarray(s, float), np.asarray(o, float), np.asarray(up, float))
        return self.foot + s[..., None] * self.ahead + o[..., None] * self.side + up[..., None] * np.array([0., 1., 0.])


def one(a, view, road, s, o, way, kind='saloon', colour=(232, 228, 218), stop=False, sun=(-1.6, .5), line=None):
    """One vehicle, its middle at s, o."""
    L, W, H = KINDS[kind]
    eye = view.eye
    px = float(view.at(road.at(s, o))[2])
    if px < 1.2:
        return
    line = B.LINE if line is None else line
    fine = px > 13
    # the car's own corners: l along its nose, w to its own left, up
    def P(l, w, u):
        return road.at(s + way * np.asarray(l, float), o - way * np.asarray(w, float), u)

    def face(pts, fill, ln=line, out=None):
        """A flat face, left out when it looks away from us."""
        q = P(*np.asarray(pts, float).T)
        n = np.cross(q[1] - q[0], q[2] - q[0])
        mid = q.mean(0)
        if np.dot(n, mid - P(*np.asarray(out, float))) < 0:
            n = -n
        if np.dot(n, eye - mid) > 0:
            B.poly(a, view.xy(q), fill, ln)
            return True

    def box(l0, l1, w, u0, u1, c, top=None, inn=0., l2=None, l3=None):
        """A block narrowing upwards: l0..l1 at the foot, l2..l3 at the top, `inn` narrower each side."""
        l2, l3 = l0 if l2 is None else l2, l1 if l3 is None else l3
        v, m = w - inn, ((l0 + l1) / 2, 0., (u0 + u1) / 2)
        for sg in (1, -1):
            face([(l0, sg * w, u0), (l1, sg * w, u0), (l3, sg * v, u1), (l2, sg * v, u1)], shade(c, 1.02 if sg * way < 0 else .84), out=m)
        face([(l0, -w, u0), (l0, w, u0), (l2, v, u1), (l2, -v, u1)], shade(c, .9), out=m)
        face([(l1, -w, u0), (l1, w, u0), (l3, v, u1), (l3, -v, u1)], shade(c, .9), out=m)
        face([(l2, -v, u1), (l3, -v, u1), (l3, v, u1), (l2, v, u1)], top or c, out=m)
        return m
    h, w = L / 2, W / 2
    sx, sz = sun
    g = lambda l, v, q: road.at(s + way * l + sz * q, o + v + sx * q, .02)                                    # noqa: E731
    q = 1. if kind != 'bus' else 2.
    edge = np.array([g(-h, -w, 0), g(h, -w, 0), g(h, w, 0), g(-h, w, 0)] + [g(-h, -w, q), g(h, -w, q), g(h, w, q), g(-h, w, q)])
    import cv2
    hull = cv2.convexHull(np.float32(view.xy(edge)))[:, 0]
    B.poly(a, hull, SHADOW, 0)
    for l in ((-.3 * L, .31 * L)):                                                                            # wheels, half hidden by the body
        for sg in (1, -1):
            r = .33 if kind != 'bus' else .48
            th = np.linspace(0, 2 * np.pi, 14, endpoint=False)
            if fine or px > 6:
                face(np.stack([l + r * np.cos(th), np.full(14, sg * (w - .02)), r + r * np.sin(th)], 1), TYRE, 0, out=(l, 0, r))
    for l in (h - .25, -h + .25):                                                                             # the tyres seen under each end
        for sg in (1, -1):
            e = 1 if l > 0 else -1
            face([(l, sg * (w - .02), 0.), (l, sg * (w - .24), 0.), (l, sg * (w - .24), .42), (l, sg * (w - .02), .42)], TYRE, 0, out=(l - e, 0, .2))
    c = colour
    if kind == 'bus':
        m = box(-h, h, w, .38, H, c, shade(c, 1.08))
        for sg in (1, -1):
            n = 7
            for i in range(n):
                l0 = -h + .5 + i * (L - 1.) / n
                face([(l0, sg * w, 1.35), (l0 + (L - 1.) / n - .25, sg * w, 1.35), (l0 + (L - 1.) / n - .25, sg * w, 2.45), (l0, sg * w, 2.45)], GLASS, 0, out=m)
        face([(h, -w + .15, 1.2), (h, w - .15, 1.2), (h, w - .15, 2.6), (h, -w + .15, 2.6)], GLASS, 1 if fine else 0, out=m)
        face([(-h, -w + .35, 1.6), (-h, w - .35, 1.6), (-h, w - .35, 2.5), (-h, -w + .35, 2.5)], GLASS, 1 if fine else 0, out=m)
        for l in (-2.6, 2.2):                                                                                 # the boxes on its roof
            face([(l - 1., -.7, H + .01), (l + 1., -.7, H + .01), (l + 1., .7, H + .01), (l - 1., .7, H + .01)], shade(c, .88), 1, out=m)
        lo, hi = .62, .95
    else:
        belt = {'van': 1.05, 'pickup': .98}.get(kind, .9)
        m = box(-h, h, w, .26, belt, c, shade(c, 1.06))
        foot, top = {'saloon': ((-.33, .2), (-.2, .05)), 'taxi': ((-.33, .2), (-.2, .05)), 'hatch': ((-.47, .2), (-.38, .04)), 'van': ((-.495, .36), (-.47, .2)), 'pickup': ((-.06, .3), (-.03, .16))}[kind]
        l0, l1, l2, l3, inn = foot[0] * L, foot[1] * L, top[0] * L, top[1] * L, .17
        if kind == 'pickup':                                                                                  # the open bed, with a tarpaulin over its load
            box(-h + .12, l0 - .1, w - .12, belt, belt + .22, (150, 142, 122))
        k = w - .06
        mm = ((l0 + l1) / 2, 0., (belt + H) / 2)
        box(l0, l1, k, belt, H, c, shade(c, 1.06), inn, l2, l3)
        def pane(u, v, end=None, sg=1):
            """A window let into the cabin: u, v 0 to 1 inside one of its leaning faces."""
            z = belt + (H - belt) * v
            if end is None:
                f, b = l1 + (l3 - l1) * v, l0 + (l2 - l0) * v
                return (b + (f - b) * u, sg * (k - inn * v), z)
            return ((l1 + (l3 - l1) * v) if end > 0 else (l0 + (l2 - l0) * v), (2 * u - 1) * (k - inn * v), z)
        ln = 1 if fine else 0
        for sg in (1, -1):
            for u0, u1 in (((.08, .48), (.54, .93)) if kind != 'pickup' else ((.12, .9),)):
                face([pane(u0, .1, None, sg), pane(u1, .1, None, sg), pane(u1, .84, None, sg), pane(u0, .84, None, sg)], GLASS, ln, out=mm)
        for e in (1, -1):
            face([pane(.07, .1, e), pane(.93, .1, e), pane(.93, .86, e), pane(.07, .86, e)], GLASS, ln, out=mm)
        if kind == 'taxi':
            box(-.35, -.05, .3, H, H + .16, (244, 232, 190))
        lo, hi = .5, .74
    for sg in (1, -1):                                                                                        # lamps, and the number plate
        for l, col, big in ((h, LAMP, 0.), (-h, STOP if stop else TAIL, .06 if stop else 0.)):
            face([(l, sg * (w - .08), lo - big), (l, sg * (w - .48), lo - big), (l, sg * (w - .48), hi + big), (l, sg * (w - .08), hi + big)], col, 0, out=m)
    if px > 9:
        for l in (h, -h):
            face([(l, -.27, .4), (l, .27, .4), (l, .27, .56), (l, -.27, .56)], (236, 232, 222), 0, out=m)


class Traffic:
    def __init__(self, seed, road, lanes, secs=8., brake=None, near=-20., far=600., mix=None, gap=(7., 20.), sun=(-1.6, .5), hold=None, hard=6.5):
        r = np.random.default_rng([11, seed])
        mix = mix or MIX
        names, share = list(mix), np.array(list(mix.values()), float)
        self.road, self.sun, self.dt, self.cars = road, sun, 1 / 48, []
        n = int(secs / self.dt) + 50
        for k, (o, way, speed) in enumerate(lanes):
            room = speed * secs + 20                                       # so that the stretch we see never runs empty
            lo, hi = (near - room, far) if way > 0 else (near, far + room)
            kinds, place, cols = [], [], []
            x = (hi if way > 0 else -lo) - r.uniform(0, 8)                 # measured the way they drive, the leader first
            end = lo if way > 0 else -hi
            while x > end:
                kd = names[r.choice(len(names), p=share / share.sum())]
                if kinds and kd == 'bus' and 'bus' in kinds[-5:]:
                    kd = 'saloon'
                x -= KINDS[kd][0] / 2
                kinds.append(kd)
                place.append(x)
                got = OWN.get(kd, PAINT)
                cols.append(got[r.integers(len(got))])
                x -= KINDS[kd][0] / 2 + r.uniform(*gap)
            m = len(place)
            long, x = np.array([KINDS[q][0] for q in kinds]), np.array(place)
            want = speed * r.uniform(.92, 1.06, m)
            v, x0 = want.copy(), np.zeros((n, m))
            slow = np.zeros((n, m), bool)
            when = None if brake is None else (hold or {}).get(k, brake) + r.uniform(0, .75, m)
            for i in range(n):
                x0[i] = x
                t = i * self.dt
                free = np.r_[1e3, x[:-1] - x[1:] - (long[:-1] + long[1:]) / 2]                    # how far to the one in front
                ahead = np.r_[1e3, v[:-1]]
                need = 2.2 + .7 * v + v * (v - ahead) / (2 * np.sqrt(2. * 4.))                       # it keeps its distance (the intelligent driver model)
                acc = 2. * (1 - (v / want) ** 4 - (np.maximum(need, 0) / np.maximum(free, .3)) ** 2)
                if when is not None:
                    acc = np.where(t > when, np.minimum(acc, -hard), acc)
                acc = np.clip(acc, -9., 2.)
                slow[i] = (acc < -1.6) | ((v < .3) & (t > 0))
                v = np.maximum(v + acc * self.dt, 0.)
                x = x + v * self.dt
            dx = o + r.uniform(-.22, .22, m)
            for j in range(m):
                self.cars.append((kinds[j], cols[j], dx[j], way, x0[:, j] * way, slow[:, j]))
        self.near, self.far = near, far

    def items(self, view, t):
        i = int(np.clip(t / self.dt, 0, len(self.cars[0][4]) - 2)) if self.cars else 0
        q = np.clip(t / self.dt - i, 0, 1)
        out = []
        for kind, c, o, way, x, slow in self.cars:
            s = x[i] + (x[i + 1] - x[i]) * q
            p = self.road.at(s, o)
            if self.near < s < self.far and view.far(p[2]) > view.near + 2:
                out.append((view.far(p[2]), lambda a, s=s, o=o, way=way, kind=kind, c=c, b=slow[i]: one(a, view, self.road, s, o, way, kind, c, b, self.sun)))
        return out


if __name__ == '__main__':
    import practice
    V = B.View((0, 9, 0), 1500, 500)
    R = Road((0, 0, 0), 4)
    T = Traffic(3, R, [(-5.5, -1, 10), (-2, -1, 11), (2, 1, 11), (5.5, 1, 10)], 6, brake=1.5, near=12, far=300)

    def draw(im, t):
        a = np.array(im.convert('RGB'))
        a[500:] = (128, 126, 126)
        a[:500] = (206, 212, 212)
        im.paste(B.Image.fromarray(a) if hasattr(B, 'Image') else __import__('PIL.Image').Image.fromarray(a))
        if t > 90:
            a = np.array(im)
            for i, k in enumerate(KINDS):
                one(a, V, Road((0, 0, 0), 0), 62 - 8.5 * i, -5, 1, k, OWN.get(k, PAINT)[0], i % 2)
                one(a, V, Road((0, 0, 0), 0), 62 - 8.5 * i, 2.4, -1, k, OWN.get(k, PAINT)[-1])
            im.paste(__import__('PIL.Image').Image.fromarray(a))
        else:
            B.scene(im, V, t, [T])
    practice.strip(sys.argv[1], draw, (99, .5, 2.2, 4.5), tall=1200)
