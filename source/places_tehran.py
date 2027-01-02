"""MAP  Tehran in the morning, from a roof, under air strikes (This Again..., shot 2, 2 Jan 2027). Flat shapes, one line. Nobody is seen: no people anywhere, and nobody in the cars.
Looking north up a wide avenue: traffic low down, flat roofs and tower blocks, the Milad Tower, the snowy Alborz, the sun low on the right.

  START['tehran'] .......... when the shot begins on the film's clock; the shot's own seconds count from there
  STRIKES .................. when each bomb lands, the shot's own seconds (1.5, 3, 4.5, 5.25, 6, 6.75). Change them before the first drawing, or call plan(strikes, brake)
  BRAKE .................... when the traffic starts to brake (a second after the first bomb; each driver a little later); None: it never does
  TARGETS .................. where each one lands and how big: (x, z, up, size, 'tower' falls / 'roof' blown)
  paint(img, t) ............ the whole picture at the shot's own second t; VIEW: the camera (blast.View)
  the places-file word: `tehran` (one line: everything)
Photos: references/this-again/sources.tsv (euro-059 roofs and mountains, tehran-march smoke, tehran-sunrise the gold light, tehran-bus, tehran-street the white saloons).
Map: colours | the boxes | the city's plan | sky, mountains, ground | trees, lamps | strikes | paint | the word
"""
import functools
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blast as B                # noqa: E402
import towers                    # noqa: E402
import traffic                   # noqa: E402

START = {'tehran': 0.}
STRIKES = [1.5, 3., 4.5, 5.25, 6., 6.75]
BRAKE = [2.5]
SECS = [9.]
#            x     z    up  size  kind
TARGETS = [(66., 480., 32., 27., 'tower'), (-34., 900., 26., 42., 'roof'), (146., 700., 24., 31., 'roof'), (-84., 760., 26., 34., 'tower'), (14., 1050., 26., 46., 'roof'), (-38., 285., 15., 16., 'roof')]
EYE, LENS, HORIZON = 25., 1750., 900.
VIEW = B.View((0., EYE, 0.), LENS, HORIZON)
ROAD = traffic.Road((-7.2, 0., 0.), 4.2)
HALF = 11.2                      # from the road's middle to its kerb; the pavement is 5 m more

# the light of Sam's first photo (2 Jan): a pale cream-yellow sky, everything under it cool blue-grey, the far town lost in haze
SKY = [(0, (222, 214, 188)), (300, (230, 220, 188)), (520, (238, 224, 186)), (690, (243, 226, 180))]
HAZE = (196, 200, 206)
COOL = (132, 146, 168)
WALLS = [(224, 212, 188), (208, 194, 168), (196, 190, 178), (232, 226, 210), (182, 162, 136), (158, 118, 100), (204, 204, 198), (214, 200, 168), (172, 168, 160)]
GLASSES = [(92, 108, 120), (106, 120, 128), (78, 92, 106)]
_F, _D, _C = [(158, 56, 36), (222, 100, 42), (246, 176, 74)], [(172, 156, 138), (194, 178, 156), (212, 200, 180)], [(150, 142, 132), (190, 182, 168), (108, 106, 110)]
B.PAL['tehran'] = dict(fire=_F, smoke=[(70, 79, 98), (92, 101, 120), (120, 128, 144)], dust=_D, chunk=_C, water=B.PAL['day']['water'])      # the slate-blue bank of his first photo
BROWN = [(88, 82, 82), (116, 107, 103), (146, 136, 128)]                                                                                      # the mushroom of his second


def mix(a, b, q):
    return tuple(int(round(u + (v - u) * q)) for u, v in zip(a, b))


def shade(c, k):
    return tuple(int(min(255, max(0, v * k))) for v in c)


def far(c, z):
    """Paler and golder the further off it stands."""
    return mix(mix(c, COOL, .2), HAZE, float(np.clip((z - 110) / 1250, 0, .8)))


def ink(z):
    return mix(B.INK, far((84, 84, 92), z), float(np.clip((z - 150) / 900, 0, .9)))


# ------------------------------------------------------------------------------------------------ boxes, on the road's own grid
def quad(a, s, o, u, fill, line, z, view=VIEW):
    B.poly(a, view.xy(ROAD.at(np.asarray(s, float), np.asarray(o, float), np.asarray(u, float))), fill, line, ink(z))


class Box:
    """A building: s, o the middle of its foot on the road's grid, long (away from us), wide, high."""

    def __init__(self, r, s, o, long, wide, high, wall=None, style=None):
        self.s, self.o, self.l, self.w, self.h = s, o, long, wide, high
        self.z = float(ROAD.at(s - long / 2, o)[2])
        self.wall = wall or WALLS[r.integers(len(WALLS))]
        self.style = style or ('flats', 'flats', 'plain', 'bands', 'balcony')[r.integers(5)]
        self.glass = GLASSES[r.integers(3)]
        self.seed = int(r.integers(1 << 30))
        self.gone = None                                 # when it is hit: it is a broken stump from a breath after

    def items(self, view, t):
        return [(view.far(self.z), lambda a: self.paint(a, t))]

    def face(self, a, side, h, hit):
        """One wall with its windows. side 0: the front (towards us), -1 or 1: the wall on our left or right of it."""
        z, c, r = self.z, far(self.wall, self.z), np.random.default_rng([self.seed, side + 5])
        s0, s1, o0, o1 = self.s - self.l / 2, self.s + self.l / 2, self.o - self.w / 2, self.o + self.w / 2
        long = self.w if side == 0 else self.l
        at = (lambda u, v: (np.full(np.shape(u), s0), o0 + np.asarray(u) * long, v)) if side == 0 else (lambda u, v: (s0 + np.asarray(u) * long, np.full(np.shape(u), o1 if side > 0 else o0), v))
        lit = {0: .92, 1: 1.14, -1: .76}[side]
        if hit:
            c = mix(c, (88, 78, 76), .5)
        c = shade(c, lit)
        if hit:                                                                                  # the top torn off along a ragged edge
            n = 11
            u = np.linspace(0, 1, n)
            top = h * np.random.default_rng([self.seed, 9 + side]).uniform(.72, 1.04, n)
            quad(a, *at(np.r_[u, 1, 0], np.r_[top, 0, 0]), c, B.LINE, z)
        else:
            quad(a, *at(np.array([0, 1, 1, 0]), np.array([0, 0, h, h])), c, B.LINE, z)
        px = LENS / z
        if self.style == 'slab':                                                                 # pale and windowless, a few tall dark slots
            for u in ((.3, .36), (.47, .53), (.64, .7)) if side == 0 else ():
                quad(a, *at(np.array([u[0], u[1], u[1], u[0]]), np.array([h * .3, h * .3, h * .86, h * .86])), shade(c, .5), 1, z)
            return
        if self.style == 'stripes':                                                              # a pale tower, its windows in dark upright stripes
            n = max(4, int(long / 3.2))
            for i in range(n):
                quad(a, *at(np.array([(i + .3) / n, (i + .72) / n, (i + .72) / n, (i + .3) / n]), np.array([4, 4, h - 3, h - 3])), mix(far((74, 84, 100), z), c, .15), 0, z)
            for v in np.arange(7, h - 3, 3.3):
                quad(a, *at(np.array([0, 1]), np.array([v, v])), None, 1, z)
            return
        if self.style == 'dark glass':                                                           # blue-black glass: floor lines, a few paler panes, a blank sign band at the top
            n = max(5, int(long / 3.4))
            for v in np.arange(3.6, h - 8, 3.6):
                for i in range(n):
                    if r.random() < .2:
                        quad(a, *at(np.array([i, i + 1, i + 1, i]) / n, np.array([v, v, v + 3.6, v + 3.6])), shade(c, (1.2, 1.32, .84)[r.integers(3)]), 0, z)
            for v in np.arange(3.6, h - 6, 3.6):
                B.poly(a, VIEW.xy(ROAD.at(*[np.asarray(q, float) for q in at(np.array([0, 1]), np.array([v, v]))])), None, 1, shade(c, .66), False)
            for i in range(1, n):
                B.poly(a, VIEW.xy(ROAD.at(*[np.asarray(q, float) for q in at(np.array([i / n, i / n]), np.array([0, h - 7]))])), None, 1, shade(c, .66), False)
            quad(a, *at(np.array([0, 1, 1, 0]), np.array([h - 6.5, h - 6.5, h - 1.2, h - 1.2])), shade(c, .6), 1, z)
            return
        floors, bays = max(1, int((self.h - 1.) / 3.1)), max(1, int(long / (3.4 if self.style != 'bands' else long)))
        if px * 1.2 < 2.2 or (side and abs(float(VIEW.xy(ROAD.at(s0, o0 if side < 0 else o1))[0] - VIEW.xy(ROAD.at(s1, o0 if side < 0 else o1))[0])) < 7):
            return
        g, dark = mix(far(self.glass, z), c, .1 if z < 300 else .35), shade(c, .8)
        gold = far((246, 206, 130), z)
        blank = self.style == 'plain' and side != 0                                             # Tehran's bare party walls
        if blank:
            return
        for f in range(floors):
            v0 = 1.1 + f * 3.1
            if v0 + 1.7 > h * (.7 if hit else 1.):
                break
            if self.style == 'bands':
                quad(a, *at(np.array([.04, .96, .96, .04]), np.array([v0, v0, v0 + 1.6, v0 + 1.6])), g, 1 if px > 5 else 0, z)
                continue
            for b in range(bays):
                u0, u1 = (b + .24) / bays, (b + .76) / bays
                sun = side > 0 and r.random() < .3
                if f == 0 and z < 190 and side == 0:
                    continue
                quad(a, *at(np.array([u0, u1, u1, u0]), np.array([v0, v0, v0 + 1.55, v0 + 1.55])), (gold if sun else g) if not hit else (52, 46, 48), 1 if px > 7 else 0, z)
                if self.style == 'balcony' and b % 2 and px > 3.5:
                    quad(a, *at(np.array([(b + .08) / bays, (b + .92) / bays, (b + .92) / bays, (b + .08) / bays]), np.array([v0 - .5, v0 - .5, v0 + .45, v0 + .45])), dark, 1 if px > 7 else 0, z)
        if side and self.l > 9 and z < 260 and not hit:                                          # the shops along the street: plain boards, no words
            r2 = np.random.default_rng([self.seed, 3])
            n = max(2, int(self.l / 5))
            for i in range(n):
                u0, u1 = (i + .06) / n, (i + .94) / n
                quad(a, *at(np.array([u0, u1, u1, u0]), np.array([.1, .1, 2.5, 2.5])), shade((84, 86, 92), lit), 1, z)
                quad(a, *at(np.array([u0, u1, u1, u0]), np.array([2.55, 2.55, 3.4, 3.4])), shade([(150, 74, 62), (88, 120, 110), (212, 186, 120), (92, 108, 140), (206, 200, 186)][r2.integers(5)], lit), 1, z)

    def paint(self, a, t=-9., part=None):
        hit = self.gone is not None and t > self.gone + .12
        h, z = self.h * (.62 if hit else 1.), self.z
        s0, s1, o0, o1 = self.s - self.l / 2, self.s + self.l / 2, self.o - self.w / 2, self.o + self.w / 2
        q = VIEW.xy(ROAD.at([s0, s0, s1, s1], [o0, o1, o1, o0]))
        if q[:, 0].max() < -30 or q[:, 0].min() > 1110:
            return
        eye = np.dot(VIEW.eye - ROAD.foot, ROAD.side)
        if EYE > h and not hit:
            roof = far(mix((200, 190, 172), self.wall, .25), z)
            quad(a, [s0, s0, s1, s1], [o0, o1, o1, o0], [h] * 4, roof, B.LINE, z)
            if z < 420:
                i = min(.5, self.w * .05)
                quad(a, [s0 + i, s0 + i, s1 - i, s1 - i], [o0 + i, o1 - i, o1 - i, o0 + i], [h] * 4, shade(roof, .9), 1, z)
        if EYE <= h and not hit and z < 700 and self.style not in ('dark glass', 'stripes'):
            self.top(a, h)                                       # a roof over our eye: its walls hide the feet of what stands there
        if eye > o1:
            self.face(a, 1, h, hit)
        if eye < o0:
            self.face(a, -1, h, hit)
        self.face(a, 0, h, hit)
        if self.style in ('dark glass', 'stripes'):                                             # masts: three on the glass tower, one thin one on the pale one
            for u, tall in ((-.3, 17), (-.05, 24), (.25, 14)) if self.style == 'dark glass' else ((.1, 30),):
                o = self.o + u * self.w
                B.poly(a, VIEW.xy(ROAD.at([self.s] * 4, [o - .35, o + .35, o + .1, o - .1], [h, h, h + tall, h + tall])), far((80, 82, 92), z), 1, ink(z))
        elif not hit and z < 700 and EYE > h:
            self.top(a, h)

    def top(self, a, h):
        """What stands on the roof: real things from photos of Tehran's own roofs, each on its own patch, far to near."""
        r, z = np.random.default_rng([self.seed, 77]), self.z
        R = Roof(a, h, z)
        m, n = max(1, int((self.l - 2) / 4.6)), max(1, int((self.w - 2) / 4.6))
        spots = [(self.s - self.l / 2 + 1 + (i + .5) * (self.l - 2) / m, self.o - self.w / 2 + 1 + (k + .5) * (self.w - 2) / n) for i in range(m) for k in range(n)]
        back = [q for q in spots if q[0] > self.s - .1] or spots
        hut = back[int(r.integers(len(back)))]
        rest = [spots[i] for i in r.permutation(len(spots)) if spots[i] != hut]
        many = int(r.integers(3, 6)) if z < 170 else int(r.integers(2, 4)) if z < 330 else int(r.integers(1, 3))
        kinds = ['cooler', 'cooler', 'dish', 'tank', 'pipes', 'lying', 'fans', 'washing', 'cowl', 'dishes'] if z < 330 else ['cooler', 'dish', 'tank', 'pipes', 'lying']
        pick = [kinds[i] for i in r.permutation(len(kinds))][:many]
        todo = [(q, k) for q, k in zip(rest, pick)] + ([(hut, 'hut')] if r.random() < (.8 if z < 330 else .55) else [(hut, 'cooler')])
        if r.random() < .5 and z < 520:
            todo.append(((self.s + .3, self.o + r.uniform(-.3, .3) * self.w), 'aerial'))
        for (s, o), k in sorted(todo, key=lambda q: -q[0][0]):
            getattr(R, k)(s + r.uniform(-.4, .4), o + r.uniform(-.4, .4), np.random.default_rng([self.seed, int(s * 7), int(abs(o) * 7)]), self.wall)
        if z < 200 and self.seed % 3 == 0:                                                       # a railing along the front edge
            s, o0, o1 = self.s - self.l / 2 + .2, self.o - self.w / 2 + .2, self.o + self.w / 2 - .2
            for u in (.55, 1.05):
                R.rod([(s, o0, u), (s, o1, u)], .03)
            for o in np.linspace(o0, o1, max(3, int((o1 - o0) / 1.6))):
                R.rod([(s, o, 0), (s, o, 1.05)], .03)


class Roof:
    """Everything a Tehran roof carries (photos: tehran-roofs in references/this-again/sources.tsv). s, o: where on the road's grid; heights from the roof up; near ones with their detail, far ones plain but still the thing itself."""
    METAL, BLUE, STEEL = (176, 182, 184), [(142, 184, 192), (158, 190, 190), (214, 212, 198)], (118, 120, 126)

    def __init__(self, a, h, z):
        self.a, self.h, self.z, self.px = a, h, z, LENS / z
        self.eye = float(np.dot(VIEW.eye - ROAD.foot, ROAD.side))
        self.fine, self.ln = self.px > 9, B.LINE if self.px > 13 else 1

    def c(self, c, k=1.):
        return shade(far(c, self.z), k)

    def Q(self, pts, c, line=1, k=1.):
        s, o, u = np.asarray(pts, float).T
        B.poly(self.a, VIEW.xy(ROAD.at(s, o, u + self.h)), self.c(c, k), line, ink(self.z))

    def rod(self, pts, half, c=(96, 98, 104)):
        """A pipe or a post, its width never under a line's."""
        q = VIEW.xy(ROAD.at(*(np.asarray(v, float) for v in zip(*[(s, o, u + self.h) for s, o, u in pts]))))
        d = np.gradient(q, axis=0)
        n = np.stack([-d[:, 1], d[:, 0]], 1) / np.maximum(np.hypot(*d.T), 1e-6)[:, None] * max(half * self.px, .6)
        B.poly(self.a, np.r_[q + n, (q - n)[::-1]], self.c(c), 1 if half * self.px > 2.2 else 0, ink(self.z))

    def block(self, s, o, u, l, w, d, c, line=None):
        line = self.ln if line is None else line
        s0, s1, o0, o1 = s - l / 2, s + l / 2, o - w / 2, o + w / 2
        if EYE > self.h + u + d:
            self.Q([(s0, o0, u + d), (s0, o1, u + d), (s1, o1, u + d), (s1, o0, u + d)], c, line, 1.07)
        for oo, seen, k in ((o1, self.eye > o1, 1.1), (o0, self.eye < o0, .8)):
            if seen:
                self.Q([(s0, oo, u), (s1, oo, u), (s1, oo, u + d), (s0, oo, u + d)], c, line, k)
        self.Q([(s0, o0, u), (s0, o1, u), (s0, o1, u + d), (s0, o0, u + d)], c, line, .94)

    def disc(self, s, o, u, rad, c, line=1, tilt=.25, k=1., turn=0., n=20):
        """A round thing facing us, leaning back by tilt, turned a little."""
        th = np.linspace(0, 2 * np.pi, n, endpoint=False)
        self.Q(np.stack([s + rad * np.sin(th) * tilt + rad * np.cos(th) * turn, o + rad * np.cos(th) * np.sqrt(1 - turn ** 2), u + rad * np.sin(th) * np.sqrt(1 - tilt ** 2)], 1), c, line, k)

    def drum(self, s, o, u, rad, d, c, line=None):
        """An upright cylinder."""
        th = np.linspace(0, 2 * np.pi, 20, endpoint=False)
        line = self.ln if line is None else line
        self.Q([(s, o - rad, u), (s, o + rad, u), (s, o + rad, u + d), (s, o - rad, u + d)], c, line)
        if EYE > self.h + u + d:
            self.Q(np.stack([s + rad * np.sin(th), o + rad * np.cos(th), 0 * th + u + d], 1), c, line, 1.08)

    # ---- the things
    def hut(self, s, o, r, wall):
        """The stair's head: a door, and a little sloping tin roof that overhangs."""
        l, w, d = 3., r.uniform(2.8, 3.6), 2.3
        self.block(s, o, 0, l, w, d, mix(wall, (226, 220, 206), .35))
        f = s - l / 2
        self.Q([(f, o - .5, 0), (f, o + .45, 0), (f, o + .45, 1.85), (f, o - .5, 1.85)], [(92, 112, 120), (126, 84, 66), (104, 110, 104)][r.integers(3)], 1)
        if self.fine:
            self.Q([(f, o - .36, 1.15), (f, o + .3, 1.15), (f, o + .3, 1.65), (f, o - .36, 1.65)], (62, 72, 84), 1)
        e, tin = .38, (168, 160, 150) if r.random() < .6 else (150, 92, 72)
        hi, lo = d + .75, d + .1                                             # it falls towards us
        for oo, seen in ((o + w / 2, self.eye > o + w / 2), (o - w / 2, self.eye < o - w / 2)):
            if seen:
                self.Q([(f, oo, d), (s + l / 2, oo, d), (s + l / 2, oo, hi)], mix(wall, (226, 220, 206), .35), 1, .9)
        self.Q([(f - e, o - w / 2 - e, lo - .1), (f - e, o + w / 2 + e, lo - .1), (s + l / 2 + e, o + w / 2 + e, hi), (s + l / 2 + e, o - w / 2 - e, hi)], tin, self.ln)
        if self.fine:
            for q in np.linspace(-1, 1, 9)[1:-1]:
                oo = o + q * (w / 2 + e)
                B.poly(self.a, VIEW.xy(ROAD.at([f - e, s + l / 2 + e], [oo, oo], [self.h + lo - .1, self.h + hi])), None, 1, self.c(tin, .74), False)

    def cooler(self, s, o, r, wall):
        """An evaporative cooler: a louvred tin box on four legs, its fat duct bending over and down into the roof."""
        c, w, d, leg = self.BLUE[r.integers(3)], 1.55, 1.5, .5
        way = 1 if r.random() < .5 else -1
        n = 9                                                                # the duct: out of its side, over, and down
        th = np.linspace(np.pi / 2, 0, n)
        x0, big, small, mid = o + way * w / 2, 1.5, .55, .25
        out = [(s + mid, x0 - way * .1, leg + d * .93)] + [(s + mid, x0 + way * (.35 + (big - .2) * np.cos(q)), leg + d * .93 - big + .05 + (big - .05) * np.sin(q)) for q in th] + [(s + mid, x0 + way * (.35 + big - .2), 0)]
        inn = [(s + mid, x0 + way * (.35 + small - .2), 0)] + [(s + mid, x0 + way * (.35 + (small - .2) * np.cos(q)), leg + d * .93 - big + .05 + (small - .05) * np.sin(q)) for q in th[::-1]] + [(s + mid, x0 - way * .1, leg + d * .93 - big + small)]
        self.Q(out + inn, self.METAL, self.ln, .92)
        if self.fine:
            for i in (2, 5, 8):
                p, q = out[i], inn[len(inn) - 1 - i]
                B.poly(self.a, VIEW.xy(ROAD.at([p[0], q[0]], [p[1], q[1]], [self.h + p[2], self.h + q[2]])), None, 1, ink(self.z), False)
        for ds in (w / 2 - .1, -w / 2 + .05):
            for do in (-w / 2 + .1, w / 2 - .1):
                self.rod([(s + ds, o + do, 0), (s + ds, o + do, leg + .1)], .05, self.STEEL)
        self.block(s, o, leg, w, w, d, c)
        f, e, slat = s - w / 2, .2, (70, 74, 78)
        self.Q([(f, o - w / 2 + e, leg + .2), (f, o + w / 2 - e, leg + .2), (f, o + w / 2 - e, leg + d - .25), (f, o - w / 2 + e, leg + d - .25)], slat, 1)
        side = o + w / 2 if self.eye > o + w / 2 else o - w / 2 if self.eye < o - w / 2 else None
        if side is not None and self.px > 5:
            self.Q([(f + e, side, leg + .2), (f + w - e, side, leg + .2), (f + w - e, side, leg + d - .25), (f + e, side, leg + d - .25)], slat, 1)
        if self.fine:
            for u in np.linspace(leg + .2, leg + d - .25, 7)[1:-1]:
                B.poly(self.a, VIEW.xy(ROAD.at([f, f], [o - w / 2 + e, o + w / 2 - e], [self.h + u] * 2)), None, 1, self.c(c, .85), False)

    def tank(self, s, o, r, wall):
        """An upright water tank with a lid, on a low stand, a pipe down its side."""
        c, rad, d = [(214, 172, 74), (226, 224, 214), (104, 146, 172), (226, 224, 214)][r.integers(4)], r.uniform(.8, 1.), r.uniform(1.8, 2.3)
        for do in (-.6, .6):
            self.rod([(s, o + do * rad, 0), (s, o + do * rad, .4)], .09, self.STEEL)
        self.drum(s, o, .35, rad, d, c)
        if self.px > 6:
            for v in (.33, .66):
                self.Q([(s, o - rad, .35 + d * v), (s, o + rad, .35 + d * v), (s, o + rad, .42 + d * v), (s, o - rad, .42 + d * v)], c, 0, .8)
        self.drum(s, o, .35 + d, rad * .42, .22, c, 1)
        self.rod([(s - .1, o + rad * .7, 0), (s - .1, o + rad * .7, .35 + d * .5)], .05, self.STEEL)

    def lying(self, s, o, r, wall):
        """A water tank lying on its side on four legs."""
        c, rad, half = [(196, 200, 200), (224, 222, 212), (120, 154, 174)][r.integers(3)], .72, 1.35
        for do in (-half * .7, half * .7):
            self.rod([(s, o + do - .25, 0), (s, o + do, .7)], .06, self.STEEL)
            self.rod([(s, o + do + .25, 0), (s, o + do, .7)], .06, self.STEEL)
        th = np.linspace(-np.pi / 2, np.pi / 2, 9)
        u = .6 + rad
        self.Q([(s, o + half + .3 * np.cos(q), u + rad * np.sin(q)) for q in th] + [(s, o - half - .3 * np.cos(q), u + rad * np.sin(q)) for q in th[::-1]], c, self.ln)
        if self.px > 6:
            for q in (-half, 0, half):
                self.Q([(s, o + q - .04, u - rad), (s, o + q + .04, u - rad), (s, o + q + .04, u + rad), (s, o + q - .04, u + rad)], c, 0, .74)
        self.rod([(s, o + .5, u + rad), (s, o + .5, u + rad + .3)], .12, self.STEEL)

    def dish(self, s, o, r, wall, rad=None):
        """A satellite dish on its foot, looking south and up."""
        rad, turn = rad or r.uniform(.95, 1.25), r.uniform(-.45, .45)
        self.rod([(s + .1, o - .35, 0), (s + .1, o, .8)], .05, self.STEEL)
        self.rod([(s + .1, o + .35, 0), (s + .1, o, .8)], .05, self.STEEL)
        c = [(216, 216, 208), (190, 200, 200), (206, 186, 164)][r.integers(3)]
        u = .45 + rad
        self.disc(s, o, u, rad, c, self.ln, .45, 1., turn)
        if self.px > 5:
            self.disc(s + .03, o, u, rad * .72, c, 0, .45, .93, turn)
        arm = (s - .75, o + .1, u + .05)
        self.rod([(s - .1, o - .1, u - rad * .8), arm], .03, (84, 84, 90))
        if self.px > 5:
            self.disc(*arm, .13, (238, 234, 222), 1, 0)

    def dishes(self, s, o, r, wall):
        self.dish(s + .5, o - 1.1, r, wall, .95)
        self.dish(s - .3, o + 1.1, r, wall, .8)

    def pipes(self, s, o, r, wall):
        """Flue pipes in a row, each with its cap, and a gooseneck."""
        for i, q in enumerate((-.75, -.2, .35)):
            d, c = r.uniform(1.2, 2.), [(160, 166, 170), (142, 146, 152), (164, 126, 102)][i]
            self.drum(s, o + q, 0, .17, d, c, 1)
            self.Q([(s, o + q - .33, d + .08), (s, o + q + .33, d + .08), (s, o + q, d + .42)], c, 1, .8)
        x, d = o + 1.05, 1.7
        th = np.linspace(np.pi, 0, 7)
        self.rod([(s, x, 0), (s, x, d)] + [(s, x + .32 + .32 * np.cos(q), d + .34 * np.sin(q)) for q in th[1:]] + [(s, x + .64, d - .25)], .13, (112, 116, 124))

    def cowl(self, s, o, r, wall):
        """A square flue with the tin T-shaped cowl Tehran puts on it."""
        c = (134, 142, 150)
        self.block(s, o, 0, .9, .9, 1.1, mix(wall, c, .5))
        f = s - .3
        self.Q([(f, o - .36, 1.1), (f, o + .36, 1.1), (f, o + .36, 1.7), (f, o + .95, 1.45), (f, o + .95, 2.45), (f, o + .6, 2.5), (f, o, 2.15), (f, o - .6, 2.5), (f, o - .95, 2.45), (f, o - .95, 1.45), (f, o - .36, 1.7)], c, self.ln)

    def fans(self, s, o, r, wall):
        """Two air-conditioning units with round fans, in a rusty frame under a strip of wavy tin. No maker's name."""
        f = s - .4
        for do, w in ((-.95, 1.7), (.95, 1.5)):
            self.block(s, o + do, .25, .8, w, 1.3, (226, 222, 208))
            self.disc(f - .02, o + do - .15, .9, .5, (96, 100, 104), 1, 0)
            if self.fine:
                self.disc(f - .03, o + do - .15, .9, .33, (126, 130, 132), 0, 0)
            self.disc(f - .04, o + do - .15, .9, .13, (214, 210, 198), 1 if self.fine else 0, 0)
        for do in (-1.95, 0, 1.85):
            self.rod([(f - .1, o + do, 0), (f - .1, o + do, 1.75)], .05, (142, 76, 60))
        u = np.linspace(-2.2, 2.1, 19)
        wave = .07 * np.where(np.arange(19) % 2, 1, -1)
        self.Q([(f - .35, o + q, 1.78 + v) for q, v in zip(u, wave)] + [(s + .6, o + q, 1.95 + v) for q, v in zip(u[::-1], wave[::-1])], (206, 206, 200), 1)

    def washing(self, s, o, r, wall):
        """A washing line between two posts: a few plain cloths."""
        for q in (-1.9, 1.9):
            self.rod([(s, o + q, 0), (s, o + q, 2.)], .05, self.STEEL)
        u = np.linspace(-1.9, 1.9, 9)
        sag = 1.9 - .18 * (1 - (u / 1.9) ** 2)
        x = -1.6
        while x < 1.3:
            w, d = r.uniform(.5, .9), r.uniform(.8, 1.25)
            v = 1.9 - .18 * (1 - (x / 1.9) ** 2)
            self.Q([(s, o + x, v), (s, o + x + w, v), (s, o + x + w - .04, v - d), (s, o + x + .05, v - d * .97)], [(232, 228, 216), (176, 96, 84), (112, 138, 164), (222, 200, 150), (232, 228, 216), (132, 150, 128)][r.integers(6)], 1)
            x += w + r.uniform(.1, .25)
        B.poly(self.a, VIEW.xy(ROAD.at([s] * 9, o + u, self.h + sag)), None, 1, ink(self.z), False)

    def aerial(self, s, o, r, wall):
        u, k = r.uniform(3.5, 6.), self.c((84, 84, 90))
        for p in ([(o, 0), (o, u)], [(o - 1., u * .9), (o + 1., u * .9)], [(o - .7, u * .78), (o + .7, u * .78)], [(o - .45, u * .66), (o + .45, u * .66)]):
            B.poly(self.a, VIEW.xy(ROAD.at([s, s], [q[0] for q in p], [self.h + q[1] for q in p])), None, 1, k, False)


#             x     z    wide long high  wall             style
LANDMARKS = [(-77., 330., 37., 30., 74., (56, 68, 88), 'dark glass'), (112., 400., 24., 24., 72., (226, 222, 210), 'stripes'),
             (66., 250., 17., 18., 31., (214, 214, 210), 'slab'), (88., 262., 19., 18., 34., (206, 207, 206), 'slab'),
             (150., 880., 24., 18., 66., (198, 190, 174), 'flats'), (186., 890., 24., 18., 66., (198, 190, 174), 'flats'), (222., 900., 24., 18., 66., (198, 190, 174), 'flats'), (-190., 840., 24., 18., 62., (198, 190, 174), 'flats')]


@functools.lru_cache(None)
def city():
    """Everything that stands, the same every time."""
    r = np.random.default_rng(20270102)
    out, hits = [], np.array([(x, z) for x, z, *_ in TARGETS])
    edge = HALF + 5.5
    for side in (-1, 1):                                                     # the two fronts along the avenue: near ones low, so the city shows behind
        s = 46.
        while s < 900:
            l = r.uniform(11, 21)
            h = r.uniform(9, 15.5) if s < 130 else r.uniform(11, 22) if s < 300 else r.uniform(14, 34)
            w = r.uniform(14, 20)
            out.append(Box(r, s + l / 2, side * (edge + w / 2), l, w, h))
            s += l + (r.uniform(7, 10) if r.random() < .3 else .15)
    for o, w, h in ((-34, 24, 21), (-10, 22, 15), (13, 23, 18), (37, 24, 24)):    # the avenue bends away at its far end: blocks close the view
        out.append(Box(r, 960 + r.uniform(0, 12), o, 20, w, h))
    for side in (-1, 1):                                                     # the streets behind, row after row
        row = 0
        o = edge + 27.
        while o < 620:
            s = max(60., o * 1.9) + r.uniform(0, 20)
            while s < 1500:
                l, w = r.uniform(12, 24), r.uniform(13, 22)
                h = r.uniform(8, 19) if s < 260 else (r.uniform(10, 24) if r.random() < .8 else r.uniform(30, 62))
                out.append(Box(r, s + l / 2, side * (o + w / 2), l, w, h))
                s += l + r.uniform(1, 13) * (1 + s / 500)
            row += 1
            o += r.uniform(25, 33) * (1 + o / 420)
    # room round what is going to fall; a tower that is hit is towers.py's own, so its foot is kept clear
    keep, marks = [], []
    for b in out:
        x, _, z = ROAD.at(b.s, b.o)
        d = np.hypot(hits[:, 0] - x, (hits[:, 1] - z) * .6)
        k = int(d.argmin())
        if TARGETS[k][4] == 'tower' and (d[k] < 24 or (-46 < (x - TARGETS[k][0]) * (-1 if k == 0 else 1) < 0 and abs(z - TARGETS[k][1]) < 18)):
            continue
        keep.append(b)
    for b in keep:                                                           # nothing tall stands between us and a place that is hit
        x, _, z = ROAD.at(b.s, b.o)
        for tx, tz, up, size, kind in TARGETS:
            if z < tz and abs(x / z - tx / tz) < (b.w / 2 + 11) / z + size * .5 / tz:
                b.h = min(b.h, 9. + b.h % 7)
    for x, z, w, l, h, wall, style in LANDMARKS:                            # the buildings of the centre, from his photos
        v = np.array([x, 0, z]) - ROAD.foot
        b = Box(r, float(v @ ROAD.ahead) + l / 2, float(v @ ROAD.side), l, w, h, wall, style)
        keep = [q for q in keep if abs(q.s - b.s) > (q.l + b.l) / 2 or abs(q.o - b.o) > (q.w + b.w) / 2]
        for q in keep:                                                      # and what stands before them is low
            zq, xq = q.z, float(ROAD.at(q.s, q.o)[0])
            if zq < z and abs(xq / zq - x / z) < (q.w / 2) / zq + w / 2 / z:
                q.h = min(q.h, 11. + q.h % 8)
        marks.append(b)
    keep += marks
    for k, (x, z, up, size, kind) in enumerate(TARGETS):
        if kind == 'roof':                                                   # the block it lands on
            v = np.array([x, 0, z]) - ROAD.foot
            b = Box(r, float(v @ ROAD.ahead) + 9, float(v @ ROAD.side), 18, 27, up, style='flats', wall=WALLS[k % 4])
            keep = [q for q in keep if abs(q.s - b.s) > (q.l + b.l) / 2 or abs(q.o - b.o) > (q.w + b.w) / 2] + [b]
            b.target = k
    return keep


# ------------------------------------------------------------------------------------------------ sky, mountains, ground
def _ridge(seed, pts, rough):
    """A mountain's edge: the peaks given, broken up by smaller ones."""
    r = np.random.default_rng([31, seed])
    x = np.arange(-20, 1101, 14)
    y = np.interp(x, *np.array(pts, float).T)
    for k, n in ((5, 1.), (11, .6), (29, .35)):
        y = y + np.interp(np.linspace(0, 1, len(x)), np.linspace(0, 1, k * 3), r.uniform(-1, 1, k * 3)) * rough * n
    return np.stack([x, y], 1)


BACK = _ridge(1, [(-20, 690), (110, 640), (260, 598), (400, 560), (520, 512), (600, 478), (680, 508), (800, 560), (900, 548), (1000, 590), (1100, 628)], 13)
FRONT = _ridge(2, [(-20, 756), (150, 742), (330, 700), (460, 690), (640, 716), (800, 682), (960, 704), (1100, 742)], 11)


def sky(a):
    for y, c in SKY:
        a[y:] = c
    for k, (y, x0, x1, h) in enumerate(((330, -60, 420, 15), (392, 560, 1140, 18), (250, 690, 1000, 11), (505, -60, 260, 12))):        # long flat morning cloud
        u = np.linspace(0, 1, 23)
        r = np.random.default_rng([41, k])
        up = np.convolve(r.uniform(.3, 1., 23), np.ones(3) / 3, 'same') * np.sin(np.pi * u) ** .5 * h
        B.poly(a, np.r_[np.stack([x0 + u * (x1 - x0), y - up], 1), np.stack([x0 + u * (x1 - x0), y + up * .35], 1)[::-1]], (248, 236, 204), 0)
    line = (158, 162, 172)
    B.poly(a, np.r_[BACK, [(1110, 960), (-30, 960)]], (190, 196, 206), B.LINE, line)
    r = np.random.default_rng(8)                                                                                                        # its snow: down from the crest to a broken edge, with bare ribs and a blue side to each fold
    x, y = BACK.T
    deep = np.clip((650 - y) * .62, 6, 96) * r.uniform(.45, 1.25, len(x))
    deep[1::2] *= .5
    B.poly(a, np.r_[BACK, np.stack([x, y + deep], 1)[::-1]], (238, 234, 224), 1, line)
    for i in range(2, len(x) - 3, 3):
        w = r.uniform(12, 24)
        B.poly(a, [(x[i], y[i] + 2), (x[i] - w * .25, y[i] + deep[i] * .55), (x[i] - w, y[i] + deep[i] * r.uniform(.8, 1.)), (x[i] - w * 1.3, y[i] + deep[i] * .45)], (206, 210, 218), 0)
    B.poly(a, np.r_[FRONT, [(1110, 960), (-30, 960)]], (178, 186, 198), B.LINE, (150, 156, 168))
    for i in range(3, len(FRONT) - 3, 4):
        x0, y0 = FRONT[i]
        w = r.uniform(16, 34)
        B.poly(a, [(x0, y0 + 3), (x0 - w * .3, y0 + 30), (x0 - w * 1.5, y0 + r.uniform(50, 90)), (x0 - w * 1.2, y0 + 26)], (167, 175, 188), 0)
    B.poly(a, [(-30, 838), (200, 826), (420, 842), (700, 824), (900, 838), (1110, 828), (1110, 980), (-30, 980)], (200, 204, 210), 0)     # the town's own haze along their feet
    milad(a)


def milad(a):
    """The Milad Tower, 435 m, far off on the left: a thin shaft, the round pod near its top, the mast."""
    x, y0, k = 322., 905., LENS / 2500.
    c, d, ln = (186, 190, 198), (166, 172, 184), (130, 136, 150)
    Y = lambda u: y0 - u * k                                               # noqa: E731
    X = lambda m: x + m * k                                                # noqa: E731
    B.poly(a, [(X(-13), Y(0)), (X(13), Y(0)), (X(7.5), Y(260)), (X(-7.5), Y(260))], c, B.LINE, ln)
    B.poly(a, [(X(-13), Y(0)), (X(-3), Y(0)), (X(-2), Y(260)), (X(-7.5), Y(260))], d, 0)
    B.poly(a, [(X(-9), Y(246)), (X(9), Y(246)), (X(29), Y(272)), (X(30), Y(284)), (X(25), Y(300)), (X(13), Y(315)), (X(-13), Y(315)), (X(-25), Y(300)), (X(-30), Y(284)), (X(-29), Y(272))], c, B.LINE, ln)
    for u, w in ((272, 29), (285, 30), (299, 25)):
        B.poly(a, [(X(-w), Y(u)), (X(w), Y(u))], None, 1, ln, False)
    B.poly(a, [(X(-3.4), Y(315)), (X(3.4), Y(315)), (X(2.4), Y(372)), (X(.8), Y(435)), (X(-.8), Y(435)), (X(-2.4), Y(372))], d, 1, ln)


def ground(a):
    def lay(s0, s1, o0, o1, c, line=0, z=0, u=0.):
        quad(a, [s0, s0, s1, s1], [o0, o1, o1, o0], [u] * 4, c, line, z)
    a[int(HORIZON) + 4:] = (178, 178, 176)
    lay(24, 2500, -HALF - 5.5, HALF + 5.5, (188, 188, 184), 1, 200)                     # the pavements
    for i in range(70):                                                                 # their joints
        s = 30 + i * 4.5
        for sg in (-1, 1):
            quad(a, [s, s], [sg * HALF, sg * (HALF + 5.5)], [0, 0], None, 1, 300 + s)
    lay(24, 2500, -HALF, HALF, (122, 124, 132), B.LINE, 120)
    for s0, s1 in ((62, 74), (118, 121.5), (186, 205)):                                 # old mends in the tarmac
        lay(s0, s1, 4.6, 7.6, (112, 114, 122), 0)
        lay(s0 + 31, s1 + 31, -10.4, -7.6, (130, 132, 139), 0)
    for o in (-7.8, -4.5, 4.5, 7.8):                                                    # lane lines, and the yellow edge beside the middle
        for i in range(90):
            s = 30 + i * 7.5
            lay(s, s + 3, o - .08, o + .08, (226, 220, 206))
    for o in (-1.45, 1.45):
        lay(24, 900, o - .09, o + .09, (222, 180, 84))
    lay(24, 1200, -1.1, 1.1, (196, 184, 162), 1, 120, .2)                               # the strip down the middle, planted
    lay(24, 1200, -.8, .8, (134, 138, 104), 0, 0, .25)
    r = np.random.default_rng(12)                                                       # the long morning shade of the right-hand fronts: one flat shape over the pavement and the near lane, stepped as their roofs are
    edge, q = [], 24.
    while q < 900:
        n, w = r.uniform(11, 24), HALF - r.uniform(-1.5, 3.6)
        edge += [(q, w), (q + n, w)]
        q += n
    edge = np.array(edge + [(900, HALF + 5.5), (24, HALF + 5.5)])
    kerb = np.maximum(edge[:, 1], HALF)
    B.poly(a, VIEW.xy(ROAD.at(edge[:, 0], np.minimum(edge[:, 1], HALF))), (100, 103, 113), 0)
    B.poly(a, VIEW.xy(ROAD.at(edge[:, 0], kerb)), (150, 152, 156), 0)


class Tree:
    def __init__(self, r, s, o, tall, pine):
        self.s, self.o, self.h, self.pine, self.r = s, o, tall, pine, r.integers(1 << 30)
        self.z = float(ROAD.at(s, o)[2])

    def items(self, view, t):
        return [(view.far(self.z), self.paint)]

    def paint(self, a):
        r = np.random.default_rng(self.r)
        x, y, k = VIEW.at(ROAD.at(self.s, self.o))
        if not -60 < x < 1140:
            return
        z, h = self.z, self.h
        bark = far((112, 92, 80), z)
        if self.pine:
            B.poly(a, [(x - .14 * k, y), (x + .14 * k, y), (x + .1 * k, y - h * .4 * k), (x - .1 * k, y - h * .4 * k)], bark, 1, ink(z))
            n = 5
            B.heap(a, [(B.LUMP[int(r.integers(len(B.LUMP)))], x + r.uniform(-.12, .12) * k, y - h * (.34 + .6 * i / n) * k, h * .26 * (1.05 - .75 * i / n) * k, h * .17 * k) for i in range(n)], far((88, 108, 84), z), B.LINE)
            B.heap(a, [(B.LUMP[int(r.integers(len(B.LUMP)))], x + h * .07 * k, y - h * (.42 + .5 * i / n) * k, h * .11 * (1 - .7 * i / n) * k, h * .08 * k) for i in range(n)], far((128, 138, 96), z), 0)
        else:                                                                # a plane tree, bare in January
            def limb(x, y, th, l, w, deep):
                x1, y1 = x + np.cos(th) * l, y - np.sin(th) * l
                n = np.array([np.sin(th), np.cos(th)]) * w / 2
                B.poly(a, [(x - n[0], y - n[1]), (x + n[0], y + n[1]), (x1 + n[0] * .6, y1 + n[1] * .6), (x1 - n[0] * .6, y1 - n[1] * .6)], bark, 0)
                if deep:
                    for sg in (-1, 1):
                        limb(x1, y1, th + sg * r.uniform(.25, .6), l * r.uniform(.6, .8), w * .62, deep - 1)
            limb(x, y, np.pi / 2 + r.uniform(-.05, .05), h * .36 * k, .34 * k, 4 if z < 160 else 3 if z < 320 else 2)


class Lamp:
    def __init__(self, s):
        self.s, self.z = s, float(ROAD.at(s, 0)[2])

    def items(self, view, t):
        return [(view.far(self.z) + .1, self.paint)]

    def paint(self, a):
        c, k = far((120, 120, 122), self.z), 1.
        pole = lambda p, w: [B.poly(a, VIEW.xy(ROAD.at([self.s] * 4, [p[0][0] - w, p[0][0] + w, p[1][0] + w, p[1][0] - w], [p[0][1], p[0][1], p[1][1], p[1][1]])), c, 1 if self.z < 170 else 0, ink(self.z))]  # noqa: E731
        pole(((0, .2), (0, 9.5)), .09 * k)
        for sg in (-1, 1):
            o = [0, sg * 2.1, sg * 2.1, 0]
            B.poly(a, VIEW.xy(ROAD.at([self.s] * 4, o, [9.3, 9.75, 9.9, 9.5])), c, 0)
            B.poly(a, VIEW.xy(ROAD.at([self.s] * 4, [sg * 1.7, sg * 2.9, sg * 2.9, sg * 1.7], [9.68, 9.78, 9.98, 9.94])), far((232, 228, 214), self.z), 1 if self.z < 170 else 0, ink(self.z))


@functools.lru_cache(None)
def street():
    r = np.random.default_rng(99)
    out = []
    for side in (-1, 1):
        s = 44.
        while s < 700:
            out.append(Tree(r, s, side * (HALF + 1.5), r.uniform(6, 8.5), False))
            s += r.uniform(9, 13)
    s = 50.
    while s < 700:
        out.append(Tree(r, s, 0, r.uniform(2.6, 4.2), True))
        s += r.uniform(9, 14)
    return out + [Lamp(58. + 34 * i) for i in range(18)]


# ------------------------------------------------------------------------------------------------ the strikes
FALL = .8                        # seconds each missile is seen coming down, from the top of the page
STAY = .9                        # and how long its trail hangs after it has landed


class Bomb:
    """A missile seen coming down out of the sky at a slant, dark on the pale sky and bigger than life so a phone shows it, its thin trail behind it. Its nose is on the target on the drawing its time names."""

    def __init__(self, p, t, lean=.34):
        self.p, self.t, self.lean = np.asarray(p, float), t, lean

    def items(self, view, t):
        q = self.t - t
        return [(view.far(self.p[2]) - 30, lambda a: self.paint(a, view, q))] if -STAY < q < FALL else []

    def paint(self, a, view, q):
        v = np.array([self.lean, 1.]) / np.hypot(self.lean, 1)
        x, y, k = view.at(self.p)
        end = np.array([x, y])
        whole = (y + 70) / v[1]                                            # dots from above the page to where it lands
        L, W = float(np.clip(13 * k, 52, 66)), float(np.clip(2.2 * k, 9, 11)) / 2
        nose = end - v * whole * max(q, 0.) / FALL
        n = np.array([-v[1], v[0]])
        gone = max(0., -q) / STAY                                          # the trail thins and goes from its top
        u = np.linspace(min(1., gone * 1.15), 1, 14)
        top = end - v * whole
        line = top + (nose - v * L * .9 - top) * u[:, None] + n * (np.sin(u * 9) * 5 * gone)[:, None]
        half = (1.2 + 2.1 * u) * (1 - gone) ** .6
        if gone < .97:
            B.poly(a, np.r_[line + n * half[:, None], (line - n * half[:, None])[::-1]], (150, 148, 152), 0)
        if q <= 0:
            return
        P = lambda f, w: nose - v * L * f + n * W * w                      # noqa: E731
        dark = (54, 56, 66)
        for sg in (1, -1):                                                 # fins, then the body, then a pale band round it
            B.poly(a, [P(.72, sg), P(1., sg * 2.7), P(1.04, sg * 2.7), P(1., sg * .6)], dark, 1)
        B.poly(a, [P(0, 0), P(.1, .75), P(.24, 1), P(1, 1), P(1, -1), P(.24, -1), P(.1, -.75)], dark, B.LINE)
        B.poly(a, [P(.3, 1), P(.38, 1), P(.38, -1), P(.3, -1)], (214, 208, 190), 0)


class Mushroom:
    """The cloud of Sam's second photo: hard lumpy brown-grey balls in two lobes, the left one higher, on a narrower neck, with a paler tan cloud at its foot (the dust does that)."""

    def __init__(self, seed, p, t, tall=118., wide=31., near=0.):
        r = np.random.default_rng([61, seed])
        self.p, self.t, self.tall, self.wide, self.near = np.asarray(p, float), t, tall, wide, near
        n = self.n = 44
        th, d = r.uniform(0, 2 * np.pi, n), np.sqrt(r.uniform(.05, 1, n))
        self.lobe = np.where(np.arange(n) % 5 < 3, 0, 1)
        self.x, self.y, self.s, self.sh, self.rot = np.cos(th) * d, np.sin(th) * d, r.uniform(.34, .52, n), r.integers(0, len(B.LUMP), n), r.uniform(0, 6.3, n)
        self.spin, self.q = r.uniform(-.25, .25, n), r.uniform(-1, 1, n)

    def items(self, view, t):
        return [(view.far(self.p[2]) - self.near, lambda a: self.paint(a, view, t - self.t))] if t > self.t + .1 else []

    def paint(self, a, view, q):
        X, Y, k = view.at(self.p)
        H, W = self.tall * (1 - np.exp(-q / 2.1)), self.wide * (.3 + .7 * (1 - np.exp(-q / 1.5)))
        lean = -2.2 * q
        for c, (take, grow, dx, dy) in enumerate(((1, 1.12, 0, 0), (2, .98, .1, .1), (3, .74, .24, .26))):      # dark behind, paler in front and towards the sun
            out = []
            for i in range(0, 20):                                                                            # the neck
                v = i / 19.
                w = W * (.5 - .2 * np.sin(np.pi * v)) * (1.15 if c == 0 else 1.)
                if i % take == 0:
                    out.append((B._turn(B.LUMP[self.sh[i]], self.rot[i] + q * self.spin[i] * 2), X + (lean * v + self.q[i] * w * .55 + dx * w) * k, Y - v * H * .92 * k, w * .62 * grow * k, w * .7 * grow * k))
            for i in range(self.n):
                if (i // 5 + i) % take:
                    continue
                L = self.lobe[i]
                rad = W * (1., .8)[L]
                cx, cy = (-.5 * W, W * .58)[L] + lean, H + (.34 * W, -.2 * W)[L]
                s = rad * self.s[i] * grow
                out.append((B._turn(B.LUMP[self.sh[i]], self.rot[i] + q * self.spin[i]), X + (cx + (self.x[i] * .8 + dx) * rad) * k, Y - (cy + (self.y[i] * .72 + dy) * rad) * k, s * k, s * .95 * k))
            hot = max(0., 1 - q / (.55 + .2 * c))
            B.heap(a, out, mix(BROWN[c], ((120, 50, 40), (200, 88, 42), (240, 160, 70))[c], hot), B.LINE)


class Crane:
    """A red and white builder's crane, far right."""
    def items(self, view, t):
        return [(560., self.paint)]

    def paint(self, a):
        k, x, y = LENS / 560., 985., 905.
        def bar(p, q, w, n):
            p, q = np.asarray(p, float), np.asarray(q, float)
            u = (q - p) / np.hypot(*(q - p))
            v = np.array([-u[1], u[0]]) * w
            for i in range(n):
                a0, a1 = p + (q - p) * i / n, p + (q - p) * (i + 1) / n
                B.poly(a, [a0 + v, a1 + v, a1 - v, a0 - v], far(((176, 74, 60), (232, 228, 216))[i % 2], 560), 1, ink(560))
        bar((x, y), (x, y - 88 * k), 3.2, 15)
        bar((x + 15 * k, y - 84 * k), (x - 44 * k, y - 96 * k), 2.6, 11)
        for e in (x - 30 * k, x + 13 * k):
            B.poly(a, [(x, y - 97 * k), (e, y - (92.5 if e < x else 84.5) * k)], None, 1, ink(560), False)


def smoke(seed, p, wide, t, rise, wind, big, near):
    """One thick column, as in the March photo: its lumps climb together, so none floats off alone."""
    s = B.Smoke(seed, p, wide, t, rise=rise, wind=wind, life=8., every=.075, big=big, look='tehran', near=near)
    s.v = 1 + (s.v - 1) * .35
    return s


@functools.lru_cache(None)
def raid(strikes, secs):
    """Everything the bombs do. Each: the bomb, a fireball, the block thrown about, smoke that stays."""
    out = []
    for k, (t, (x, z, up, size, kind)) in enumerate(zip(strikes, TARGETS)):
        top = np.array([x, up, z])
        if kind == 'tower':
            h = 62. if k == 0 else 74.
            T = towers.Tower(50 + k, x, z, 25, 17, h, 'flats' if k == 0 else 'bands', far((222, 212, 192), z), 7 if k == 0 else -9)
            T.hit(t, .45, 'tip', 1 if k == 0 else -1, 1.5)              # away from the avenue: nothing comes down on the cars
            out.append(T)
            top = np.asarray(T.point(.5, .45), float)
        near = 14.
        out += [Bomb(top, t, (.34, .3, -.2, .28, .36, .33)[k % 6]),
                B.Burst(900 + k, top + (0, size * .3, 0), t, size, look='tehran', slow=1.25, near=near + 2),
                B.Burst(930 + k, top + (size * .5, size * .1, 0), t + .1, size * .6, look='tehran', slow=1.2, near=near + 3),
                B.Burst(960 + k, top + (-size * .6, 0, 0), t + .16, size * .55, look='tehran', slow=1.2, near=near + 3),
                B.Debris(900 + k, top, t, 26, size * .085, size * 1.5, ground=6., look='tehran', quick=1.5, near=near + 1),
                B.Dust(900 + k, (x, 5., z), t + .08, size * 2.3, size * .36, look='tehran', life=6.5, near=near),
                B.Fire(900 + k, (x, up * .5, z), size * .9, t + .25, size * .62, look='tehran', near=near + .5),
                Mushroom(900, (x, up, z), t, near=near - .5) if k == 0 else
                smoke(900 + k, (x, up * .7, z), size * (1.15 if z > 750 else .7), t + .06, z * .05, -z * .0125, size * (.66 if z > 750 else .56), near - .5)]
    return out


@functools.lru_cache(None)
def cars(brake, secs):
    lanes = [(-9.4, -1, 9.5), (-6.1, -1, 11.), (-2.9, -1, 12.5), (2.9, 1, 12.5), (6.1, 1, 11.), (9.4, 1, 9.)]
    return traffic.Traffic(21, ROAD, lanes, secs, brake, near=30., far=620., gap=(5.5, 19.), sun=(-2.2, .4))


@functools.lru_cache(None)
def still(w):
    a = np.zeros((1920, 1080, 3), np.uint8)
    sky(a)
    ground(a)
    return a


def plan(strikes=None, brake=BRAKE[0]):
    """Move the strikes or the braking: strikes: the seconds each lands, in TARGETS' order (fewer is fine); brake: when drivers start to brake, None never."""
    if strikes is not None:
        STRIKES[:] = list(strikes)
    BRAKE[0] = brake


def things(t):
    b = city()
    for q in b:
        k = getattr(q, 'target', None)
        q.gone = STRIKES[k] if k is not None and k < len(STRIKES) else None
    return b + street() + raid(tuple(STRIKES), SECS[0]) + [cars(BRAKE[0], SECS[0]), Crane()]


def paint(img, t, view=None):
    from PIL import Image
    im = Image.fromarray(still(1080).copy())
    B.scene(im, VIEW, t, things(t))
    img.paste(im if img.size == im.size else im.resize(img.size, Image.LANCZOS))
    return img


# ------------------------------------------------------------------------------------------------ the word for places.py
from places_parts import kind    # noqa: E402


@kind('tehran', params={'start': 'n'}, defaults={'start': None}, band=True)
def tehran(p, img, cam, a, t):
    """Tehran in one line: the whole picture at the shot's own second."""
    from places_telaviv import zoomed
    cam = getattr(cam, 'cam', cam)
    zoomed(img, t - (START['tehran'] if a['start'] is None else a['start']), (cam.z, cam.cx, cam.cy), paint)


if __name__ == '__main__':
    import practice
    practice.strip(sys.argv[1], paint, [float(v) for v in sys.argv[2:]] or (0., 1.6, 3.3, 7.4))
