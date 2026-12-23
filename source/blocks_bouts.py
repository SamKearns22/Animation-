"""MAP  blocks_bouts: two flat people fighting (body kit stage 6, part 3; Sam, 23 Dec). All of it flat drawings, seen from the side, any two builds, capes and robes too.

  bout(name, a, b) .............. a whole fight: dict(cast=[Fighter, Fighter], n=pictures, blows=[picture ..], top=[who is drawn last, picture by picture]). BOUTS: the names
                                  brawl (jab, a duck, a fist in the belly, a big swing, one goes down on a knee), shoving (each shoves the other), kicks (a block, a kick, a comeback)
  Fighter(who, X, view) ......... one of them: X where they stand (metres), 'right' or 'left' the way they face. Their moves are said one after another in seconds:
      guard, strike(t, foe, kind, spot) ... jab, cross, swing, upper, body, kick, shove: the fist, foot or palms arrive ON the other person's drawing (face, chin, belly, chest, arm), whatever their size
      hurt(t, how) ............... head (it snaps back), belly (he folds over it), reel (three long steps back, arms flung), duck, lean, block, knee (down on one), drop (hands down, it is over)
      mood(t, face) .............. what the face does. frames(n) -> the drawings' frames
  draw(S, d, i) ................. both of them on a Sheet, picture i, the one who strikes in front

A blow is quick in and slow out: wind up, 2 drawings to arrive, held for a beat, back. The one who is hit starts to move on the picture after. Nobody falls flat (falling is a job of its own).
"""
import numpy as np

import blocks_acts as AC
import blocks_body as B
import blocks_flat as FL
import blocks_moves as M
import blocks_poses as PO
from blocks_reel import CROSS, DAZED, EFFORT, FRIGHT, PAIN

FPS = M.FPS
CALM = {}
on2 = lambda t: round(t * FPS / 2) * 2 / FPS                            # a blow lands on a picture that is drawn (12 a second), never between two
SMUG = dict(mc=.12, skew=.8, brow=-.2, open=.8)


class Fighter:
    def __init__(self, who, X=0., view='right', gap=.21):
        self.who, self.q, self.X, self.view, self.g = who, AC.Q(who), X, view, 1 if view == 'right' else -1
        k = self.q.k
        self.f = [gap * k, -gap * k]                                    # the front foot (their left) and the back one, metres ahead of X
        self.keys, self.moods, self.held = [], [], {}
        self.t = 0.
        self.bounce = .014

    # -- saying what happens
    def add(self, t, key, ease=None):
        if self.keys and t <= self.keys[-1][0] + 1e-6:
            t = self.keys[-1][0] + .04
        self.keys.append((t, key, ease))
        return self

    def rest(self, t):
        """Stays as they are until t."""
        if t > self.keys[-1][0] + .04:
            self.add(t, self.keys[-1][1])
        return self

    def mood(self, t, face):
        self.moods.append((t, face))
        return self

    def key(self, hip, spine, head=4., front=None, back=None, hL=(46, 146), hR=(26, 146), **o):
        q = self.q
        return q.key(hip, spine, head, front or q.foot(self.f[0]), back or q.foot(self.f[1], 12), hL=hL, hR=hR, **o)

    def mid(self):
        return (self.f[0] + self.f[1]) / 2

    def ready(self, **o):
        return self.key((self.mid(), self.q.up * .945), (5, 9, 12), **o)

    def easy(self, **o):
        """Fists down, still on their feet."""
        q = self.q
        return q.key((self.mid(), q.up * .955), (1, 2, 3), 2, q.foot(self.f[0]), q.foot(self.f[1]), **dict(dict(hL=(10, 26), hR=(4, 18)), **o))

    def guard(self, t, ease=None):
        return self.add(t, self.ready(), ease)

    # -- where things are on their drawing
    def drawing(self, key=None):
        f = self.q.frame(key if key is not None else self.keys[-1][1])
        return FL.flat(self.who, self.place([f])[0], FL.plan(self.who, self.place([f]), view=self.view)[0])

    def place(self, F):
        F = AC.face(F, self.view)
        for f in F:
            f['root'] = np.asarray(f['root'], float) + [self.X, 0, 0]
        return F

    def spot(self, name, key=None):
        """A place on their front, metres in the picture."""
        G = self.drawing(key)
        if name in ('face', 'chin'):
            q = PO.spots(G)
            return q['at'](92, B.face_of(G['s']).y1 - (84 if name == 'face' else 26))
        if name == 'arm':
            sd = G['near']
            return G['el' + sd] * .40 + G['hand' + sd] * .60 + [self.g * .045 * self.q.k, 0]
        y = dict(belly=.16, chest=.34)[name]
        return FL.body(G, [(self.g * (FL._w(G, y)[1] - .012), y)])[0]

    # -- hitting
    def strike(self, t, foe, kind='jab', spot='face', wind=.20, hold=.12, back=.34, guard=True, miss=False):
        """miss: he hits air, so the arm swings on over the top. Arrives at t. The hips go as far forward as the arm needs, a foot steps with them if they go past it."""
        t = on2(t)
        q, k = self.q, self.q.k
        p = (foe.spot(spot) - [self.X, 0]) * [self.g, 1]
        if miss:
            p = p + [0, .05 * k]
        sd = dict(jab='L', cross='R', swing='R', upper='R', body='R').get(kind, 'R')
        m = self.mid()
        if kind == 'kick':
            return self._kick(t, p, wind, hold, back)
        if kind == 'shove':
            return self._shove(t, p, wind, hold, back)
        sp, hd, low, D, el = dict(jab=((8, 14, 18), 4, .945, .95, None), cross=((12, 20, 26), 2, .93, .95, None), swing=((14, 22, 28), -2, .93, .86, (-.5, 1.)), upper=((4, 8, 12), -8, .955, .74, (-.4, -1.)),
                                  body=((26, 34, 34), -14, .74, .93, None))[kind]
        # winding up: the weight goes back, the arm with it
        arm = dict(jab=(16, 132), cross=(-34, 96), swing=(-74, 10), upper=(-34, 34), body=(-40, 78))[kind]
        w = {'h' + sd: arm}
        drop = dict(upper=.90, body=.78).get(kind, .93)
        self.rest(t - wind)
        self.add(t - .085, self.key((m - .05 * k, q.up * drop), dict(upper=(14, 24, 28), body=(14, 24, 28)).get(kind, (0, 0, -2) if kind == 'swing' else (2, 5, 7)), 4, **w), 'line')
        hz, other = m, 'L' if sd == 'R' else 'R'
        far = q.arm * D
        for _ in range(8):
            f0 = [self.f[0], self.f[1]]
            if hz > f0[0] - .06 * k:
                f0[0] = hz + .13 * k                                     # a step in with the blow
            if hz - f0[1] > .40 * k:
                f0[1] = hz - .40 * k
            u = np.array([1., 0.]) if kind != 'upper' else np.array([.35, .94])
            d = q.key((hz, q.up * low), sp, hd, q.foot(f0[0]), q.foot(f0[1], 40), **{'h' + sd: ('at', *(p - u * q.r * 1.55)), 'h' + other: (6, 142) if miss else (34, 146)})
            sh = d['h' + sd] - d['o' + sd]
            u = B.unit(p - sh) if kind != 'upper' else u
            wr = p - u * q.r * 1.62
            dy = wr[1] - sh[1]
            dz = np.sqrt(max(far ** 2 - dy ** 2, (.5 * far) ** 2))
            step = float(np.clip((wr[0] - dz) - sh[0], -.3, .3))
            if hz + step < m + .03 * k:                                  # already close: the arm stays bent instead
                step = m + .03 * k - hz
            hz += step
        e = el or tuple(B.unit(np.array([-.25, -1.])))
        d = q.key((hz, q.up * low), sp, hd, q.foot(f0[0]), q.foot(f0[1], 40), **{'h' + sd: ('at', *wr, *e), 'h' + other: (6, 142) if miss else (34, 146)})
        self.f = f0
        self.add(t, d, 'in')
        if miss:
            self.add(t + .09, q.key((hz + .02 * k, q.up * low), tuple(np.array(sp) + [1, 2, 4]), hd, q.foot(f0[0]), q.foot(f0[1], 44), **{'h' + sd: ('at', wr[0] + .09 * k, wr[1] + .03 * k, *e), 'h' + other: (0, 138)}), 'out')
            hold = .10
        else:
            self.add(t + hold, d)
        if guard:
            self.guard(t + hold + back)
        return self

    def _shove(self, t, p, wind, hold, back):
        q, k = self.q, self.q.k
        m = self.mid()
        self.rest(t - wind - .06)
        self.add(t - .10, self.key((m - .09 * k, q.up * .91), (-2, -4, -4), 4, hL=(-14, 124), hR=(-18, 122)), 'line')
        hz, sp = m, (14, 24, 30)
        for _ in range(8):
            f0 = [max(self.f[0], hz + .04 * k), max(self.f[1], hz - .44 * k)]
            d = q.key((hz, q.up * .915), sp, -2, q.foot(f0[0]), q.foot(f0[1], 44), hL=('at', p[0] - q.r, p[1]), hR=('at', p[0] - q.r, p[1]))
            sh = d['hR'] - d['oR']
            wr = np.array([p[0] - q.r * 1.55, p[1]])
            hz += float(np.clip(wr[0] - np.sqrt(max((q.arm * .93) ** 2 - (wr[1] - sh[1]) ** 2, .01)) - sh[0], -.3, .3))
        at = lambda x: dict(hL=('at', wr[0] + x, wr[1] + .05 * k, -.3, -1), hR=('at', wr[0] + x, wr[1] - .02 * k, -.3, -1))
        d = q.key((hz, q.up * .915), sp, -2, q.foot(f0[0]), q.foot(f0[1], 44), **at(0))
        thru = q.key((hz + .10 * k, q.up * .90), (18, 28, 34), -4, q.foot(f0[0]), q.foot(f0[1], 50), **at(.13 * k))
        self.f = f0
        self.add(t, d, 'in')
        self.add(t + .10, thru, 'out')
        self.add(t + hold + .08, thru)
        return self.guard(t + hold + .08 + back)

    def _kick(self, t, p, wind, hold, back):
        """The front kick: the back knee comes up, the sole goes straight out. He leans back over the leg he stands on."""
        q, k = self.q, self.q.k
        hz, leg = self.mid(), (q.T + q.S) * .985
        self.rest(t - wind - .16)
        a = -64.
        an = p - [q.an * .96, 0.] + [0, -q.ball * .55]                   # the ankle, with the sole flat on him
        for _ in range(6):
            h = np.array([hz, q.up * .97])
            hz = an[0] - np.sqrt(max(leg ** 2 - (an[1] - h[1]) ** 2, .02))
        zf = hz + .02 * k                                                # the leg he stands on is under him: he steps up to it first
        lift = self.key((zf - .06 * k, q.up * .955), (2, 0, -2), 6, q.foot(zf), (zf + .22 * k, q.up * .74, 10.), hL=(40, 128), hR=(-6, 104))
        d = q.key((hz, q.up * .97), (-14, -20, -22), 12, q.foot(zf, 0), (an[0], an[1], a), hL=(54, 116), hR=(-34, 34))
        step = self.key((zf - .20 * k, q.up * .94), (8, 12, 14), 4, q.foot(zf), q.foot(self.f[1], 30))
        self.add(t - wind, step, 'line')
        self.add(t - .10, lift, 'line')
        self.add(t, d, 'in')
        self.add(t + hold, d)
        down = self.key((zf + .06 * k, q.up * .93), (6, 8, 10), 4, q.foot(zf), (zf + .26 * k, q.up * .42, 0.), hL=(40, 130), hR=(10, 110))
        self.add(t + hold + .16, down, 'line')
        self.f = [zf, zf + .40 * k]                                      # it comes down in front; the feet have changed over
        g = q.key((zf + .20 * k, q.up * .945), (5, 9, 12), 4, q.foot(zf, 12), q.foot(zf + .40 * k), hL=(46, 146), hR=(26, 146))
        self.add(t + hold + back, g)
        self.crossed = True
        return self

    # -- being hit, getting out of the way
    def hurt(self, t, how='head', power=1., back=.40, then=True):
        t = on2(t) if how in ('head', 'chin', 'belly', 'duck', 'lean', 'block') else t
        q, k, P = self.q, self.q.k, power
        m = self.mid()
        self.rest(t)
        if how == 'head':
            self.add(t + .07, self.key((m - .06 * k * P, q.up * .94), np.array([-3, -9, -15]) * P, -30 * P, hL=(30, 108), hR=(-6, 84)), 'out')
            self.add(t + .17, self.key((m - .08 * k * P, q.up * .935), np.array([-3, -8, -13]) * P, -22 * P, hL=(26, 100), hR=(-10, 78)))
        elif how == 'chin':                                              # the head is thrown right back, his heels come up
            self.add(t + .07, self.key((m - .05 * k * P, q.up * .985), np.array([-4, -12, -20]) * P, -44 * P, q.foot(self.f[0], 14), q.foot(self.f[1], 26), hL=(20, 70), hR=(-14, 40)), 'out')
            self.add(t + .17, self.key((m - .10 * k * P, q.up * .96), np.array([-4, -12, -18]) * P, -36 * P, q.foot(self.f[0], 6), q.foot(self.f[1], 16), hL=(34, 60), hR=(-8, 30)))
        elif how == 'belly':
            b = .055 * k
            z = m - .27 * k * P
            sp = np.array([24, 38, 46]) * P * (1 - .25 * q.belly)
            d = self.key((z, q.up * .89), sp, 6 * P, back=q.foot(min(self.f[1], z - .10 * k), 8), hL=(60, 60), hR=(60, 60))
            G = q.frame(d)
            J = B.joints(q.who, G)
            c = J['at'](.14)[[2, 1]] + [q.fr * .92, -.02 * k]
            d = self.key((z, q.up * .89), sp, 6 * P, back=q.foot(min(self.f[1], z - .10 * k), 8), hL=('at', c[0] + b, c[1] + .03 * k, -1, .1), hR=('at', c[0] + b, c[1] - .02 * k, -1, .1))
            self.add(t + .08, d, 'out')
            self.add(t + .30 * P, d)
            self.f = [self.f[0], min(self.f[1], z - .10 * k)]
        elif how == 'duck':                                              # t: when it goes over
            self.keys.pop() if self.keys[-1][0] > t - .20 else None
            self.rest(t - .22)
            d = self.key((m - .17 * k, q.up * .60), np.array([28, 38, 42]) * (1 - .3 * q.belly), 0, hL=(38, 140), hR=(20, 134))
            self.add(t - .03, d, 'line')
            self.add(t + .10, d)
        elif how == 'lean':
            self.keys.pop() if self.keys[-1][0] > t - .18 else None
            self.rest(t - .20)
            d = self.key((m - .10 * k, q.up * .93), (-10, -19, -24), -4, hL=(40, 120), hR=(10, 112))
            self.add(t - .02, d, 'line')
            self.add(t + .10, d)
        elif how == 'block':
            self.keys.pop() if self.keys[-1][0] > t - .16 else None
            self.rest(t - .16)
            d = self.blocking()
            self.add(t - .03, d, 'line')
            jar = self.blocking(-.05)
            self.add(t + .07, jar, 'out')
            self.add(t + .16, jar)
        elif how == 'reel':
            return self._reel(t, P)
        elif how == 'knee':
            return self._knee(t)
        elif how == 'drop':
            self.add(t + .45, self.easy())
            return self
        if then:
            self.guard(self.keys[-1][0] + back)
        return self

    def blocking(self, dx=0.):
        """Both forearms up in front of the face."""
        q, k = self.q, self.q.k
        m = self.mid() + dx * k
        d = self.key((m - .03 * k, q.up * .93), (2, 6, 8 + 60 * dx), 12)
        sh = d['hR'] - d['oR']
        return self.key((m - .03 * k, q.up * .93), (2, 6, 8 + 60 * dx), 12, hL=('at', sh[0] + .27 * k, sh[1] + .25 * k, .1, -1), hR=('at', sh[0] + .23 * k, sh[1] + .20 * k, .1, -1))

    def _reel(self, t, P):
        """Knocked back off balance: the body goes first, the feet run backwards to get under it, the arms fly."""
        q, k, up = self.q, self.q.k, self.q.up
        a, b = self.f
        lift = lambda z0, z1, h=.10, p=30: ((z0 + z1) / 2, q.an + h * k, p)
        h0 = (a + b) / 2
        s = .86 * P * k                                                  # how far he goes
        b1, a1, b2 = b - .46 * s, b - .74 * s, b - 1.22 * s
        K = q.key
        self.add(t + .07, K((h0 - .10 * s, up * .95), (-6, -16, -24), -34, q.foot(a, -14), q.foot(b, 10), hL=(50, 74), hR=(34, 50)), 'out')
        self.add(t + .19, K((h0 - .34 * s, up * .93), (-10, -20, -26), -14, q.foot(a, -24), lift(b, b1), hL=(92, 104), hR=(64, 84)), 'line')
        self.add(t + .31, K((h0 - .62 * s, up * .90), (-8, -16, -20), 0, lift(a, a1, .10, -8), q.foot(b1), hL=(118, 128), hR=(-30, -4)), 'line')
        self.add(t + .45, K((h0 - .88 * s, up * .88), (-2, -8, -12), 8, q.foot(a1, 8), q.foot(b1, -10), hL=(40, 70), hR=(-62, -40)), 'line')
        self.add(t + .60, K((h0 - 1.08 * s, up * .87), (6, 4, 0), 10, q.foot(a1), lift(b1, b2, .08), hL=(-30, 4), hR=(20, 60)), 'line')
        self.add(t + .76, K((h0 - 1.16 * s, up * .84), (16, 22, 24), 6, q.foot(a1), q.foot(b2, 8), hL=(30, 78), hR=(2, 50)), 'out')
        self.f = [a1, b2]
        self.add(t + 1.02, K((self.mid() + .02 * k, up * .86), (18, 26, 30), 4, q.foot(a1), q.foot(b2, 10), hL=(14, 74), hR=(-14, 40)))
        return self

    def _knee(self, t):
        """His legs go: down on one knee, a hand on the floor, the head hanging."""
        q, k = self.q, self.q.k
        a, b = self.f
        zk = a - q.T * (.97 + .06 * q.belly)
        bk = q.back(zk)
        hip = (zk + .02 * k, q.kn + q.T * .995)
        kn = (a - .06 * k, q.an + q.S + .062 * k + q.r)                  # both hands on the knee that is up
        end = q.key(hip, (18, 32, 40), 26, q.foot(a), bk, hL=('at', *kn, -.8, .3), hR=('at', kn[0] - .05 * k, kn[1], -.8, .3))
        low = q.key(((self.mid() + zk) / 2, q.up * .70), (20, 32, 36), 18, q.foot(a), q.foot((b + zk) / 2, 46), hL=(40, 70), hR=(24, 50))
        self.add(t + .26, low, 'line')
        self.add(t + .46, end, 'in')
        dip = {n: np.array(v, float) for n, v in end.items()}
        dip['spine'] = dip['spine'] + [2, 5, 6]
        self.add(t + .60, dip, 'out')
        self.add(t + .90, end)
        self.bounce = 0.
        return self

    # -- the drawings' frames
    def frames(self, n):
        q = self.q
        self.rest((n - 1) / FPS + .02)

        T = [x[0] for x in self.keys]

        def alive(i, d):                                                 # light on their feet in the guard, breathing hard when it is over
            on = 1. if abs(d['hip'][1] / q.up - .945) < .02 else .35
            j = int(np.clip(np.searchsorted(T, i / FPS, side='right') - 1, 0, len(T) - 2))
            for sd in 'LR':                                              # a foot that goes somewhere is picked up and put down, never dragged along the floor
                a, b = self.keys[j][1][sd], self.keys[j + 1][1][sd]
                go = abs(b[0] - a[0])
                if go > .025 * q.k:
                    d[sd][1] += min(.055 * q.k, go * .5) * np.sin(np.pi * np.clip(abs(d[sd][0] - a[0]) / go, 0, 1)) ** .7
            w = 2 * np.pi * i / FPS * 1.7 + self.X * 3
            d['hip'][1] -= self.bounce * q.k * on * (1 + np.cos(w))
            d['hip'][0] += self.bounce * q.k * on * 1.6 * np.sin(w / 2)
        F = AC.play(q, self.keys, alive)[:n]
        if self.moods:
            Z = M.Move(np.zeros((n, 3)), np.repeat(np.eye(3)[None, None], M.NB, 1).repeat(n, 0)).mood(self.moods)
            for f, z in zip(F, Z.face):
                f['face'] = dict(B.FACE, **z)
        for f in F:
            if self.held:
                f['held'] = self.held
        return self.place(F)


def apart(A, B_, kind='jab', spot='face', lunge=.13):
    """Puts B where A's blow lands with a lunge of this many metres."""
    q = A.q
    B_.X = A.X + 1.2
    p = B_.spot(spot)
    d = A.ready()
    sh = d['hL'] - d['oL']
    reach = q.arm * .95 + q.r * 1.6 + lunge * q.k + .06 * q.k
    B_.X += (A.X + sh[0] + reach) - p[0]


def _pair(a, b, **k):
    A, D = Fighter(a), Fighter(b, 1.2, 'left')
    for f in (A, D):
        f.add(0, f.ready())
    apart(A, D, **k)
    return A, D


def _done(A, D, t, blows, top):
    n = int(t * FPS) + 1
    F = [A.frames(n), D.frames(n)]
    G = [FL.track(f.who, x, view=f.view) for f, x in zip((A, D), F)]
    T = np.zeros(n, int)
    for t0, w in top:
        T[int(t0 * FPS):] = w
    return dict(cast=[A, D], F=F, G=G, n=n, blows=[int(round(on2(x) * FPS)) for x in blows], top=T)


# ------------------------------------------------------------------------------------------------ the fights
def brawl(a, b):
    """A jab to the face. A big swing: ducked. Up out of the duck into the belly. A swing to the jaw: back he reels, and down on a knee."""
    A, D = _pair(a, b)
    A.mood(0, CROSS), D.mood(0, CROSS)
    A.strike(.70, D, 'jab', 'face')
    D.hurt(.70, 'head').mood(.70, CROSS).mood(.78, PAIN).mood(1.05, PAIN).mood(1.25, EFFORT)
    A.rest(1.30)
    D.strike(1.62, A, 'swing', 'face', wind=.30, back=.26, miss=True)
    A.hurt(1.62, 'duck', then=False).mood(1.35, CROSS).mood(1.55, EFFORT)
    A.strike(2.02, D, 'body', 'belly', wind=.16, back=.30)
    D.keys = [x for x in D.keys if x[0] < 2.0]
    D.rest(2.02).hurt(2.02, 'belly', then=False).mood(2.02, EFFORT).mood(2.08, dict(FRIGHT, mo=.7)).mood(2.4, PAIN)
    A.strike(2.86, D, 'upper', 'chin', wind=.26, hold=.14, back=.50).mood(3.1, EFFORT).mood(3.6, CROSS)
    D.rest(2.86).hurt(2.86, 'chin', then=False).hurt(D.keys[-1][0], 'reel', .9).mood(2.92, PAIN).mood(3.4, DAZED)
    D.hurt(D.keys[-1][0] + .10, 'knee').mood(4.4, DAZED).mood(4.7, PAIN).mood(5.6, PAIN)
    A.hurt(3.95, 'drop').mood(4.6, CROSS).mood(5.0, SMUG)
    return _done(A, D, 5.6, (.70, 2.02, 2.86), ((0, 0), (1.3, 1), (1.85, 0)))


def shoving(a, b):
    """Nose to nose: a shove, back he goes; he comes back in and gives one too."""
    A, D = _pair(a, b, spot='chest', lunge=.10)
    for f in (A, D):
        f.keys = []
        f.bounce = .004
        f.add(0, f.easy())
        f.mood(0, CROSS)
    A.strike(.70, D, 'shove', 'chest').mood(.6, CROSS).mood(.70, EFFORT).mood(1.0, CROSS)
    A.hurt(1.35, 'drop')
    D.hurt(.72, 'reel', .62).mood(.72, CROSS).mood(.82, FRIGHT).mood(1.4, FRIGHT).mood(1.7, dict(CROSS, brow_in=-1.2, mo=.2, teeth=1.2))
    # he walks back in
    q, k = D.q, D.q.k
    a1, b1 = D.f
    t = max(D.keys[-1][0], 1.9)
    need = (A.spot('chest')[0] - D.X) * D.g                              # how far ahead of him the other one is
    go = need - q.arm * .93 - .20 * k - D.mid()
    n = max(1, int(np.ceil(go / (.42 * k))))
    z = [a1, b1]
    for j in range(n):
        i = 1 - j % 2                                                    # the back foot first
        old, z[i] = z[i], max(z) + go / n
        L = [q.foot(z[0], 0 if i == 0 else 20), q.foot(z[1], 0 if i == 1 else 20)]
        up = list(L)
        up[i] = ((old + z[i]) / 2, q.an + .06 * k, 16.)
        c = (z[0] + z[1]) / 2
        D.add(t + .13, q.key((c - go / n * .32, q.up * .95), (8, 13, 16), 2, *up, hL=(8, 40), hR=(8, 40)), 'line')
        D.add(t + .26, q.key((c, q.up * .94), (8, 13, 16), 2, *L, hL=((34, 58) if i == 1 else (-26, 6)), hR=((-26, 6) if i == 1 else (34, 58))), 'line')
        t += .26
    D.f = sorted(z, reverse=True)
    if z[0] < z[1]:                                                      # the feet have changed over: a small shuffle puts them right
        D.f = [z[0], z[1] - 2 * abs(z[1] - z[0])]
        D.add(t + .16, D.key((D.mid(), q.up * .94), (6, 10, 12), 2, back=q.foot(D.f[1], 12), hL=(10, 80), hR=(4, 74)))
        t += .16
    th = t + .42
    D.strike(th, A, 'shove', 'chest').mood(th - .1, CROSS).mood(th, EFFORT).mood(th + .3, CROSS)
    A.hurt(th + .02, 'reel', .55).mood(th, CROSS).mood(th + .1, FRIGHT).mood(th + .8, FRIGHT).mood(th + 1.2, CROSS)
    D.hurt(th + .70, 'drop')
    A.hurt(A.keys[-1][0] + .1, 'drop')
    return _done(A, D, th + 1.75, (.70, th), ((0, 0), (1.5, 1)))


def kicks(a, b):
    """A swing on the raised forearms, a kick in the belly that sends him back, a blow in answer."""
    A, D = _pair(a, b)
    A.mood(0, CROSS), D.mood(0, CROSS)
    A.hurt(.72, 'block', then=False)
    D.strike(.72, A, 'cross', 'arm', wind=.24, hold=.06).mood(.6, EFFORT).mood(1.0, CROSS)
    A.mood(.6, CROSS).mood(.75, EFFORT)
    A.guard(1.12)
    A.strike(1.62, D, 'kick', 'belly', wind=.26, hold=.14, back=.62).mood(1.4, CROSS).mood(1.6, EFFORT).mood(2.2, CROSS)
    D.hurt(1.62, 'belly', .8, then=False).hurt(D.keys[-1][0] - .12, 'reel', .8).mood(1.62, CROSS).mood(1.70, dict(FRIGHT, mo=.8)).mood(2.4, PAIN).mood(2.9, DAZED).mood(3.4, CROSS)
    D.guard(D.keys[-1][0] + .5)
    return _done(A, D, 3.9, (.72, 1.62), ((0, 1), (1.2, 0)))


BOUTS = dict(brawl=brawl, shoving=shoving, kicks=kicks)


def bout(name, a, b):
    return BOUTS[name](a, b)


def draw(S, d, i, shadow=True):
    i = min(i, d['n'] - 1)
    if shadow:
        for G in d['G']:
            FL.shadow(S, G[i])
    w = int(d['top'][i])
    for j in (1 - w, w):
        FL.person(S, dict(d['G'][j][i]))                              # a copy: the drawing's own page-sized masks are not kept
    return S
