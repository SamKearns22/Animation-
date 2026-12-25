"""MAP  blocks_acts: the flat people off their feet and on the move (body kit stage 6, part 2; Sam, 23 Dec). All of it flat drawings, any build, seen from the side.

  act(name, who, view='right') .. everything for one act: dict(F=the frames, 24 a second, behind(S, G, i), front(S, G, i)=what is drawn behind and in front of the person). ACTS: the names
  still poses ................... crouch, squat, kneel, kneel2 (both knees), sit_floor, fours, lie_back, lie_trolley (half sat up; the plan's `rides`), lie_front, prop (on the elbows), lean_wall, lean_table
  moves ......................... run, kneel_down, crouch_down, lie_down, get_up (off the front), rise (off the back), stumble, climb_wall, ladder, pick_up, carry, carry_heavy
  falls ......................... blocks_falls: slip, trip, faint, shoved, off_chair, down_steps ... ACTS knows them by their words
  a rope pull ................... blocks_haul: `haul`, or `haul, gives way` (it comes loose and he goes back over his heels); against a moving animal or car: blocks_haul.haul()
  Q(who) ........................ the measures of one build, and its key poses: Q.key(hip, spine, head, feet, hands). A key says where hip, ankles and hands ARE (metres on the floor), so a
                                  knee, sole or palm stays where it is put, on a heavy man, an older one or a child alike
  play(q, keys) ................. [(seconds, key, ease)] into frames: the places are eased, then the limbs are bent to reach them in every picture (nothing slides)
  drawn(who, F, view) ........... the drawings (blocks_flat.track), each held square to us however far the body tips

People face +z here and are turned to the view at the end. Heights and lengths come from the build (thigh, shin, how thick the body is lying down), never from a picture.
"""
import math

import numpy as np

import blocks_body as B
import blocks_flat as FL
import blocks_moves as M
import blocks_poses as PO

FPS = M.FPS
cos, sin = (lambda a: math.cos(math.radians(a))), (lambda a: math.sin(math.radians(a)))
WOOD, WALL, STEEL, CARD = (158, 116, 78), (176, 122, 98), (128, 134, 142), (196, 156, 106)


class Q:
    """One build's measures, metres, and its key poses."""

    def __init__(self, who):
        self.who = who
        f = PO.stand(who)
        G = drawn(who, [dict(PO.turn(f, 'right'), sq=90)], 'right')[0]
        J, s = G['J'], G['s']
        k = self.k = s['size']
        self.s, self.r = s, B.hand_r(s) * k
        self.T, self.S, self.an = s['thigh'] * k, s['shin'] * k, float(J['anR'][1])
        self.ball, self.heel = float(J['ballR'][0] - J['anR'][0]), float(J['anR'][0] - J['heelR'][0])
        self.arm = (s['uarm'] + s['farm']) * k
        lk = .35 + .65 * s['limb']
        self.kn = .060 * k * lk * (.6 + .4 * s.get('thighs', 1.))                 # a knee's half thickness: how high the bone is when the knee is on the floor
        ys = np.linspace(-.03, .45, 25)
        w = np.array([FL._w(G, y) for y in ys]) * k
        self.fr, self.bk = float(w[:, 1].max()), float(w[:, 2].max())              # how deep the body is in front and behind
        self.seat = FL._under(s) * k
        self.belly = max(0., (self.fr - .150 * k) / (.10 * k))                    # 0: flat, 1: a big middle that is in the way of the thighs
        self.old = s.get('build') == 'older'
        self.sh = float(J['at'](B.SHY)[1] - J['P'][1])                             # hip to shoulder, along the back
        self.up = float(J['P'][1])

    # -- where things are
    def foot(self, z=0., pitch=0., y=0.):
        """An ankle whose foot stands at z (its ankle's place when flat): pitch + the heel lifted, the ball where it was; - on the heel, toes up."""
        a, b, h = self.an, self.ball, self.heel
        if pitch >= 0:
            return z + b - (b * cos(pitch) - a * sin(pitch)), y + a * cos(pitch) + b * sin(pitch), pitch
        return z - h + h * cos(pitch) - a * sin(-pitch) * -1 * 0, y + a * cos(pitch) + h * sin(-pitch), pitch

    def back(self, z=0., y=0.):
        """An ankle behind a knee on the floor at z: the shin lies back, the toes tucked under."""
        a = 62.
        d = self.an * cos(a) + self.ball * sin(a) + y
        return z - math.sqrt(max(0., self.S ** 2 - (d - self.kn) ** 2)), d, a

    def key(self, hip, spine=0., head=0., L=None, R=None, hL=(8, 20), hR=(8, 20), knee=0., kup=0.):
        """hip: (z, height). L, R: ankles as foot() or back() give them. hL, hR: ('at', z, y) a place for the hand, or (upper arm, forearm) degrees ahead of hanging straight down.
        knee: which way the knees point, 0 ahead, 1 the way the hips face; kup: 1 up in the air (sat on the floor)."""
        sp = np.broadcast_to(np.asarray(spine, float), 3).astype(float)
        st = self.s.get('stoop', 0.) * max(0., 1 - abs(sp[2]) / 60)             # an older back stoops while it is upright; bent over or lying down there is nothing left to stoop
        sp, head = sp + [0, -.15 * st, st], head + .1 * st
        f = M.pose(root=(0, hip[1], hip[0]), spine=tuple(sp), head=head, armL=(0, 0) if hL[0] == 'at' else hL, armR=(0, 0) if hR[0] == 'at' else hR)
        J = B.joints(self.who, f)
        d = dict(hip=np.array(hip, float), spine=sp, head=np.array([float(head)]), knee=np.array([float(knee)]), kup=np.array([float(kup)]), L=np.array(L, float), R=np.array(R, float))
        for sd, h in (('L', hL), ('R', hR)):
            sh = J['sh' + sd][[2, 1]]
            p = np.array(h[1:3], float) if h[0] == 'at' else J['wr' + sd][[2, 1]]
            d['h' + sd], d['o' + sd], d['on' + sd] = p, p - sh, np.array([1. if h[0] == 'at' else 0.])
            e = J['el' + sd][[2, 1]] - (sh + p) / 2 if h[0] != 'at' else np.array(h[3:5], float) if len(h) > 3 else np.array([-1., -.35])
            d['e' + sd] = e / (np.linalg.norm(e) + 1e-9)
        return d

    def frame(self, d, side=None):
        """side: {'L': (z, y), 'R': ..} which way the elbow points, length 0 to 1; the shorter, the more it swings out past the body, so it crosses over in several pictures, never in one."""
        f = M.pose(root=(0, d['hip'][1], d['hip'][0]), spine=tuple(d['spine']), head=float(d['head'][0]), footL=float(d['L'][2]), footR=float(d['R'][2]), turnout=(4, 4))
        J, sides = B.joints(self.who, f), {}
        for sd in 'LR':
            w = float(d['knee'][0])
            pole = np.array([0, .12, 1.]) * (1 - w) + f['R'][B.B['pelvis']][:, 2] * w + [0, 2.5 * float(d['kup'][0]), 0]
            B.reach(f, self.who, 'leg' + sd, np.array([J['an' + sd][0], d[sd][1], d[sd][0]]), pole=pole)
            on, sh = float(d['on' + sd][0]), J['sh' + sd]
            p = d['h' + sd] * on + (sh[[2, 1]] + d['o' + sd]) * (1 - on)
            v = B.unit(p - sh[[2, 1]])
            n = np.array([-v[1], v[0]])
            c = float(d['e' + sd] @ n)
            sides[sd] = n * (1. if c > 0 else -1.)
            q = sides[sd] if side is None else side[sd]
            w0 = f['R'][[B.B['uarm' + sd], B.B['farm' + sd]]].copy()
            for m in ((1., .6, .3, 0., -.4, -1.) if side is None else (1.,)):   # an elbow rests on the floor, it never goes into it: it turns out, then over
                f['R'][[B.B['uarm' + sd], B.B['farm' + sd]]] = w0
                B.reach(f, self.who, 'arm' + sd, np.array([sh[0] * .9, p[1], p[0]]), pole=np.array([B.SG[sd] * (.12 + math.sqrt(max(0., 1 - q @ q * m * m))), q[1] * m, q[0] * m]))
                if (sh + f['R'][B.B['uarm' + sd]] @ [B.SG[sd] * self.s['uarm'] * self.k, 0, 0])[1] > self.r * .8:
                    break
            sides[sd] = q * m
            f['R'][B.B['hand' + sd]] = f['R'][B.B['farm' + sd]].copy()
        f['sq'] = 0.
        self.sides = sides
        return f

    # -- the poses everything is made of (z: where the feet are)
    def stand(self, z=0., gap=.03, lean=0., **q):
        k = self.k
        return self.key((z, self.up), lean, q.pop('head', lean * .5), self.foot(z + gap * k), self.foot(z - gap * k), **q)

    def crouch(self, z=0., deep=1., **q):
        """Down on the haunches, the front foot flat, the back heel up. deep: 1 right down, .5 half way."""
        k, b = self.k, self.belly
        hy = self.up + (self.an + self.seat * 1.15 + (.045 + .05 * b) * k - self.up) * deep
        L, R = self.foot(z + .10 * k), self.foot(z - .14 * k, 34 * deep)
        q = dict(dict(hL=(46, 70), hR=(40, 66)), **q)
        return self.key((z - (.17 + .02 * b) * k * deep, hy), np.array([16, 30, 38]) * deep * (1 - .3 * b), q.pop('head', 6 * deep), L, R, **q)

    def squat(self, z=0., **q):
        """Half down on both flat feet, to pick something up or look under a table."""
        k = self.k
        return self.key((z - .30 * k, self.an + self.S * .80), (28, 40, 46), q.pop('head', 12), self.foot(z + .02 * k), self.foot(z - .05 * k), **dict(dict(hL=(38, 62), hR=(34, 58)), **q))

    def kneel(self, z=0., lean=0., **q):
        """On one knee: the far leg's knee on the floor under the hip, the near foot planted in front."""
        hip = (z, self.kn + self.T * .995)
        fr = self.foot(z + self.T * (.97 + .06 * self.belly))
        q = dict(dict(hL=('at', z + self.T * .72, hip[1] + self.kn * 1.55 + self.r), hR=(6, 20)), **q)
        return self.key(hip, (lean * .3, lean * .7, lean), q.pop('head', lean * .4), fr, self.back(z), **q)

    def kneel2(self, z=0., lean=0., low=0., **q):
        """On both knees, upright; low: 1 sat back on the heels."""
        a = 64 * low
        hip = (z - self.T * sin(a), self.kn + self.T * cos(a) + .5 * self.seat * low)
        return self.key(hip, (lean * .3, lean * .7, lean), q.pop('head', lean * .4), self.back(z + .02 * self.k), self.back(z - .02 * self.k), **dict(dict(hL=(10, 24), hR=(6, 20)), **q))

    def fours(self, z=0., **q):
        """Hands and knees. z: the knees."""
        k, hy = self.k, self.kn + self.T * .985
        ty = self.r * 1.70
        a = 90 - math.degrees(math.asin(np.clip((self.arm * .93 + ty - hy) / self.sh, -.5, .6)))
        x = z + self.sh * sin(a)
        return self.key((z, hy), (a - 6, a, a + 2), q.pop('head', 34), self.back(z + .03 * k), self.back(z - .03 * k),
                        **dict(dict(hL=('at', x + .05 * k, ty), hR=('at', x - .01 * k, ty)), **q))

    def sit_floor(self, z=0., lean=-14, up=1., **q):
        """Sat on the floor, knees up (up: 0 legs straight), a hand on the floor behind."""
        k = self.k
        hy = self.seat
        reach = (self.T + self.S) * (.985 - .30 * up)
        L, R = self.foot(z + reach - .02 * k, -2), self.foot(z + reach + .10 * k * up, -4)
        if up < .5:
            L, R = (z + reach, self.heel + .026, -78.), (z + reach + .01 * k, self.heel + .026, -74.)
        sx = z + self.sh * sin(lean)
        return self.key((z, hy), (lean * 1.2, lean, lean * .6), q.pop('head', 2), L, R, kup=1., **dict(dict(hL=('at', z + reach * .55, hy + .30 * k), hR=('at', sx - .20 * k, self.r * 1.6)), **q))

    def lie_back(self, z=0., bent=1., **q):
        """Flat on the back, head on the floor, one knee up (bent) or both legs out. z: the hips; the head lies behind them (-z)."""
        k = self.k
        hy = self.bk + .004
        far = z + (self.T + self.S) * .985
        out = (far, self.heel + .030 * k, -80.)
        L = self.foot(z + (self.T + self.S) * .60) if bent else out
        return self.key((z, hy), (-90, -90, -86), q.pop('head', -70), L, (far + .02 * k, self.heel + .030 * k, -76.), knee=1.,
                        **dict(dict(hL=('at', z - self.sh * .28, hy + self.fr + self.r * .7, .4, 1.), hR=('at', z - self.sh + self.arm * .97, self.r * 1.02, 0, 1)), **q))

    def lie_trolley(self, up=42., z=0.):
        """On a trolley with its back up `up` degrees: hips on the mattress (y 0), head on the pillow, legs out, both hands by the sides (the far one on the stomach showed as a lone ball behind him: Patriots 2, 25 Dec)."""
        k = self.k
        hy, sp = self.seat * .82, up - 90.                                      # he sinks a little into the mattress
        far = z + (self.T + self.S) * .985
        return self.key((z, hy), (sp * .82, sp, sp), sp + 14, (far, self.heel + .03 * k, -80.), (far - .02 * k, self.heel + .03 * k, -76.), knee=1.,
                        hL=('at', z + .13 * k, hy + self.r * .9, -1., -.35), hR=('at', z + .10 * k, hy + self.r * .9, -1., -.35))

    def lie_front(self, z=0., prop=0., **q):
        """Flat on the front, forearms on the floor ahead; prop: 1 up on the elbows. z: the hips; the head lies ahead (+z)."""
        k = self.k
        hy = self.fr * .97 + .004
        far = z - (self.T + self.S) * .985
        a = self.an + .046 * k                                       # the toes point back along the floor, clear of it
        ua = self.s['uarm'] * k

        def go(w, **h):
            return self.key((z, hy), (90 - 6 * w, 88 - 34 * w, 86 - 52 * w), q.get('head', 22 - 16 * prop), (far, a, 130.), (far - .02 * k, a, 125.), knee=1., **h)
        w = 0.
        if prop:                                                   # the chest comes up until the upper arm stands on its elbow
            for w in np.linspace(0, 1.5, 31):
                d = go(w)
                if (d['hR'] - d['oR'])[1] > self.r * .8 + ua * .97:
                    break
        d = go(w * prop)
        sh = d['hR'] - d['oR']
        lo = go(0.)['hR'] - go(0.)['oR']
        flat_, up_ = np.array([lo[0] + self.arm * .91, self.r]), np.array([sh[0] + self.s['farm'] * k * .97, self.r])
        h = flat_ * (1 - prop) + up_ * prop
        e = (-.3, -1.)
        return go(w * prop, **dict(dict(hL=('at', h[0] + .03 * k, h[1], *e), hR=('at', h[0], h[1], *e)), **{n: v for n, v in q.items() if n in ('hL', 'hR')}))


# ------------------------------------------------------------------------------------------------ keys into frames, frames into drawings
def play(q, keys, tweak=None):
    """[(seconds, key, ease)]: ease 'in' slams into the key, 'out' leaves it slowly, 'line', None eased. tweak(i, d): a last word on picture i's places (a bounce, a breath)."""
    from scipy.interpolate import PchipInterpolator
    T = [k[0] for k in keys]
    t = np.arange(T[0], T[-1] + 1e-6, 1 / FPS)
    u = np.zeros(len(t))
    for i in range(len(keys) - 1):
        m = (t >= T[i]) & (t <= T[i + 1])
        x = (t[m] - T[i]) / (T[i + 1] - T[i])
        e = keys[i + 1][2] if len(keys[i + 1]) > 2 else None
        u[m] = i + (x ** 2.2 if e == 'in' else 1 - (1 - x) ** 2.2 if e == 'out' else x if e == 'line' else M.smooth(x))
    V = {n: PchipInterpolator(np.arange(len(keys)), np.array([k[1][n] for k in keys]), axis=0)(u) if len(keys) > 1 else np.repeat([keys[0][1][n]], len(t), 0) for n in keys[0][1]}
    D = [{n: np.array(v[i], float) for n, v in V.items()} for i in range(len(t))]
    if tweak:
        for i, d in enumerate(D):
            tweak(i, d)
    F, side = [], []
    for d in D:
        F.append(q.frame(d))
        side.append([q.sides[sd] for sd in 'LR'])
    side = np.array(side)                                                # pictures x arms x (z, y)
    if len(F) < 2:
        return F
    w = np.hanning(13)[1:-1]
    side = np.stack([[np.convolve(np.pad(side[:, j, c], 5, 'edge'), w / w.sum(), 'valid') for c in (0, 1)] for j in (0, 1)])
    return [q.frame(d, dict(L=side[0, :, i], R=side[1, :, i])) for i, d in enumerate(D)]


def still(q, key, seconds=0.):
    return play(q, [(0, key)]) * max(1, int(seconds * FPS))


def face(F, view):
    """Frames facing +z, turned to the view and held square to us."""
    return [dict(PO.turn(f, view), sq=FL.VIEWS[view]) for f in F]


def drawn(who, F, view):
    return FL.track(who, F, view=view)


# ------------------------------------------------------------------------------------------------ things leant on, climbed and carried (picture metres: x the way they face when seen from the right)
def _bar(S, a, b, r, col):
    S.shape(S.tube(np.array([a, b], float), np.array([r, r], float), end=True), col)


def _block(S, x0, x1, y0, y1, col):
    S.shape(S.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), col)


def wall_behind(x, h=2.6, w=.16):
    return lambda S, G, i: _block(S, x - w * G['face'], x, 0, h, WALL)


def table(x, h, w=1.1):
    def fn(S, G, i):
        g = G['face']
        for q in (.07, w - .10):
            _block(S, x + g * q, x + g * (q + .06), 0, h - .02, tuple(int(c * .84) for c in WOOD))
        _block(S, x, x + g * w, h - .055, h, WOOD)
    return fn


def low_wall(x, h, w=.24):
    def fn(S, G, i):
        g = G['face']
        _block(S, x, x + g * w, 0, h - .06, WALL)
        _block(S, x - g * .03, x + g * (w + .03), h - .07, h, tuple(int(c * 1.12) for c in WALL))
    return fn


def rungs(x, step, top, lean=0.):
    """A ladder seen from the side: one rail, the rungs' ends as dots on it."""
    def fn(S, G, i):
        a, b = np.array([x, -.01]), np.array([x + G['face'] * lean * top, top])
        _bar(S, a, b, .022, STEEL)
        for y in np.arange(step, top - .02, step):
            S.shape(S.disc(a + (b - a) * y / top, .017), tuple(int(c * .72) for c in STEEL))
    return fn


def box_at(S, c, w, h, col=CARD, lean=0.):
    """A cardboard box, its flap line and tape, its middle at c."""
    R = np.array([[cos(lean), sin(lean)], [-sin(lean), cos(lean)]])
    P = lambda q: np.asarray(c) + np.asarray(q, float) @ R
    S.shape(S.poly(P([(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)])), col)
    S.shape(S.poly(P([(-.03, h / 2 - .10), (.03, h / 2 - .10), (.03, h / 2), (-.03, h / 2)])), tuple(int(v * .86) for v in col))


def over(S, G, draw):
    """Draw something in front of the person but behind the near forearm and hand (a box held in both hands): the arm is drawn again on top, nothing else."""
    draw()
    was, sd, k = S.im.copy(), G['near'], G['k']
    FL._arm(S, G, sd)
    E, H = G['el' + sd], G['hand' + sd]
    m = S.tube(np.linspace(E, H, 14), np.full(14, .075 * k * (.35 + .65 * G['s']['limb']))) | S.disc(H, B.hand_r(G['s']) * k + .02)
    S.im[m <= 127] = was[m <= 127]


# ------------------------------------------------------------------------------------------------ the acts
def _slow(q):
    """How long this build takes over it: a heavy or older body is slower, a child quicker."""
    return 1 + .30 * q.belly + (.35 if q.old else 0) - (.12 if q.k < .85 else 0)


def _timed(q, keys):
    a = _slow(q)
    return play(q, [(k[0] * a, *k[1:]) for k in keys])


def _step(q, a, b, up=.09, pitch=26):
    """An ankle on its way from a to b, lifted clear of the floor."""
    return (a[0] + b[0]) / 2, max(a[1], b[1]) + up * q.k, pitch


def walls(who):
    """Back against a wall, arms folded, one foot a little ahead."""
    q = Q(who)
    k = q.k
    d = q.key((0, q.up - .022 * k), (-5, -7, -7), 0, q.foot(.21 * k), q.foot(.14 * k))
    F = still(q, d)
    for f in F:
        f['arms'] = 'folded'
    x = min(-q.bk, q.sh * sin(-7) - q.bk * .97) - .004
    return dict(F=F, front=wall_behind(x))                                  # drawn last: a ponytail or a full head of hair is pressed flat against it


def tables(who):
    """Both hands on a table, weight on them."""
    q = Q(who)
    k, h = q.k, .76
    x = .30 * k
    ty = h + q.r * 1.60
    for _ in range(4):                                                       # the hands as drawn lie on the top, however the forearm slopes
        F = still(q, q.key((-.10 * k, q.up - .016 * k), (12, 24, 28), 6, q.foot(-.18 * k), q.foot(-.25 * k), hL=('at', x + .13 * k, ty, -.4, .1), hR=('at', x + .07 * k, ty, -.4, .1)))
        ty -= drawn(who, face(F, 'right'), 'right')[0]['handR'][1] - (h + q.r * .97)
    return dict(F=F, behind=table(x, h))


def kneel_down(who):
    q = Q(who)
    k = q.k
    zk = -q.T * (.97 + .06 * q.belly)
    a, L = q.stand(0, gap=0), q.foot(0)
    bk = q.back(zk)
    end = q.kneel(zk)
    mid = q.key((-.16 * k, q.up * .90), (8, 14, 18), 14, L, q.foot(zk * .72, 48), hL=(26, 44), hR=(10, 30))
    low = q.key((zk * .86, end['hip'][1] + .06 * k), (10, 16, 20), 16, L, (bk[0] + .02 * k, bk[1] + .02 * k, 60.), hL=('at', end['hL'][0], end['hL'][1]), hR=(8, 26))
    lift = q.key((-.05 * k, q.up * .975), (3, 6, 8), 10, L, _step(q, q.foot(0), q.foot(zk * .72, 48), .05), hL=(14, 34), hR=(8, 24))
    return dict(F=_timed(q, [(0, a), (.25, a), (.50, lift, 'line'), (.72, mid, 'line'), (1.10, low, 'line'), (1.30, end, 'out'), (2.2, end)]))


def crouch_down(who):
    q = Q(who)
    k = q.k
    L, R = q.foot(.10 * k), q.foot(-.14 * k)
    a = q.key((0, q.up - .012 * k), 0, 0, L, R)
    h = q.crouch(0, .5, hL=(20, 50), hR=(16, 46))
    c = q.crouch(0)
    return dict(F=_timed(q, [(0, a), (.25, a), (.62, h, 'line'), (.95, c, 'out'), (2.0, c)]))


def _floor_keys(q):
    """Standing, crouched with a hand down behind, sat, on his back: one foot never leaves its place."""
    k = q.k
    c0 = q.crouch(0, hL=(40, 64), hR=(20, 40))
    reach = (q.T + q.S) * .685
    zs = .12 * k - reach
    sit = q.sit_floor(zs)
    c = q.key((-.30 * k, q.an + q.seat * 1.2 + .04 * k), (0, 8, 14), 10, q.foot(.10 * k), q.foot(-.14 * k, 26), hL=(50, 66), hR=('at', -.30 * k - .30 * k, q.r * 1.6))
    zl = .10 * k - (q.T + q.S) * .60
    lie = q.lie_back(zl)
    roll = q.key((zl + .5 * (zs - zl), q.seat * .5 + q.bk * .5), (-58, -46, -34), 0, q.foot(.10 * k), (sit['R'][0] * .5 + lie['R'][0] * .5, q.an * 1.0, -20.), hL=(30, 60), hR=('at', zl - q.sh * .80, q.r * 1.3, -.6, .8), knee=.5, kup=1.)
    a = q.key((0, q.up - .012 * k), 0, 0, q.foot(.10 * k), q.foot(-.14 * k))
    return a, c0, c, sit, roll, lie


def lie_down(who):
    q = Q(who)
    a, c0, c, sit, roll, lie = _floor_keys(q)
    return dict(F=_timed(q, [(0, a), (.2, a), (.75, c0), (1.15, c), (1.60, sit), (2.0, sit), (2.5, roll, 'line'), (2.95, lie, 'out'), (3.8, lie)]))


def rise(who):
    """Up off his back: he rocks up to sit, a hand pushes behind him, feet under him, and up."""
    q = Q(who)
    a, c0, c, sit, roll, lie = _floor_keys(q)
    return dict(F=_timed(q, [(0, lie), (.4, lie), (.80, roll, 'line'), (1.15, sit, 'out'), (1.5, sit), (1.95, c), (2.30, c0), (2.55, c0), (3.10, a), (3.8, a)]))


def get_up(who):
    """Up off his front: hands in under the chest, on to hands and knees, a foot forward, a push on the knee, up."""
    q = Q(who)
    k = q.k
    lie = q.lie_front(0)
    zk = -q.T * .97
    fo = q.fours(zk)
    hx = fo['hR'][0]
    push = q.lie_front(0, hL=('at', hx + .06 * k, q.r * 1.7, -1, .8), hR=('at', hx, q.r * 1.7, -1, .8))
    up = q.key((zk * .45, q.fr * .3 + fo['hip'][1] * .7), (76, 68, 58), 26, fo['L'], fo['R'], hL=('at', hx + .06 * k, q.r * 1.7), hR=('at', hx, q.r * 1.7), knee=.6)
    kn = q.kneel(zk, lean=16)
    ft = kn['L']
    sw = q.key((zk - .02 * k, fo['hip'][1] + .02 * k), (52, 56, 58), 20, _step(q, fo['L'], ft, .06, 40), fo['R'], hL=('at', hx + .06 * k, q.r * 1.7), hR=('at', hx, q.r * 1.7))
    kn1 = q.key(tuple(kn['hip']), (24, 40, 46), 16, ft, fo['R'], hL=('at', kn['hL'][0], kn['hL'][1]), hR=('at', hx, q.r * 1.7))
    z1 = ft[0]
    half = q.key((zk * .20 + z1 * .55 - .05 * k, q.up * .80), (26, 36, 40), 14, tuple(ft), _step(q, q.back(zk), q.foot(z1 - .05 * k), .0, 48), hL=('at', kn['hL'][0] + .03 * k, kn['hL'][1] + .06 * k), hR=(20, 44))
    on = q.key((z1 - .04 * k, q.up * .955), (10, 16, 20), 8, tuple(ft), _step(q, q.back(zk * .6), q.foot(z1 - .05 * k), .0, 20), hL=(16, 30), hR=(12, 28))
    end = q.stand(z1 - .02 * k, gap=.02)
    end['L'] = np.array(ft, float)
    return dict(F=_timed(q, [(0, lie), (.2, lie), (.88, push), (1.0, push), (1.45, up, 'line'), (1.75, fo, 'out'), (1.95, fo), (2.25, sw, 'line'), (2.5, kn1, 'line'), (2.85, kn), (3.0, kn), (3.40, half, 'line'), (3.70, on, 'line'), (3.95, end, 'out'), (4.7, end)]))


def climb_wall(who):
    """Over a wall a little higher than his hips: hands on top, a push, a leg across, down the other side."""
    q = Q(who)
    k, up = q.k, q.up
    h, w = up * 1.12, .24
    ty = h + q.r * 1.60
    F0, F1 = q.foot(-.40 * k), q.foot(-.47 * k)
    a = q.key((-.43 * k, up - .008 * k), 0, 0, F0, F1)
    hold = dict(hL=('at', .07, ty, -.6, .5), hR=('at', .05, ty, -.6, .5))
    b = q.key((-.40 * k, up * .97), (8, 14, 18), -4, F0, F1, **hold)
    c = q.key((-.46 * k, up * .82), (14, 24, 28), -10, q.foot(-.40 * k, 22), q.foot(-.47 * k, 24), **hold)
    d = q.key((-.20 * k, h + .05 * k), (22, 22, 20), 0, (-.30 * k, h - .60 * k, 50.), (-.36 * k, h - .62 * k, 54.), **hold)
    top = h + q.an
    e = q.key((-.14 * k, h + .26 * k), (44, 48, 48), 12, (.02, top, 8.), (-.36 * k, h - .30 * k, 60.), **hold)
    f = q.key((.16, h + .30 * k), (40, 46, 46), 14, (.05 + .16, top, 14.), (-.02, h + .10 * k, 58.), **hold)
    g = q.key((.28 + .06 * k, h + .16 * k), (18, 24, 28), 16, (w + .30 * k, h - .34 * k, 24.), (w - .02, top, 26.), hL=('at', .16, ty, -.8, .5), hR=('at', .10, ty, -.8, .5))
    X = w + .42 * k
    fl = q.key((X - .06 * k, up * .99), (8, 12, 16), 16, (X + .04 * k, q.an + .13 * k, 22.), (X - .12 * k, q.an + .20 * k, 30.), hL=(34, 60), hR=(-30, -6))
    ld = q.key((X - .16 * k, up * .60), (26, 36, 42), 10, q.foot(X + .06 * k), q.foot(X - .06 * k, 10), hL=(44, 70), hR=(30, 60))
    z = q.key((X, up - .006 * k), 2, 0, q.foot(X + .06 * k), q.foot(X - .06 * k))
    return dict(F=_timed(q, [(0, a), (.2, a), (.55, b), (.80, c), (1.08, d, 'in'), (1.22, d), (1.60, e, 'line'), (1.95, f, 'line'), (2.30, g, 'line'), (2.55, fl, 'in'), (2.68, ld, 'line'), (2.88, ld), (3.35, z), (4.0, z)]), behind=low_wall(0., h, w))


def ladder(who, n=6):
    """Up a ladder, hand over hand: a hand and the other foot go up together, a rung at a time."""
    q = Q(who)
    k, st, lean = q.k, .28, .16
    at = lambda i: np.array([lean * i * st, i * st])                      # rung i
    foot = lambda i, p=10: q.foot(at(i)[0] - q.ball - .012 * k, p, at(i)[1] + .017) if i else q.foot(-.30 * k)
    hand = lambda i: ('at', at(i)[0] - .5 * q.r, at(i)[1] - .2 * q.r, -.5, -1)
    hr = int(round((q.up + q.sh * .98) / st))                             # the rung at his chin
    fL, fR, hL, hR = 0, 0, hr - 1, hr
    leg = (q.T + q.S)

    def pose(fL, fR, hL, hR, lift=None):
        lo, hi = min(fL, fR), max(fL, fR)
        y = (at(lo)[1] * .62 + at(hi)[1] * .38) + q.an + leg * (.985 if hi == 0 else .87)
        x = lean * y - (.30 + .05 * q.belly) * k
        L, R = foot(fL), foot(fR)
        if lift == 'L':
            L = (L[0] - .10 * k, L[1] + .03 * k, 34.)
        if lift == 'R':
            R = (R[0] - .10 * k, R[1] + .03 * k, 34.)
        return q.key((x, y), (6, 9, 9), -14, L, R, hL=hand(hL), hR=hand(hR))
    K, t = [(0, pose(0, 0, hL, hR)), (.3, pose(0, 0, hL, hR))], .3
    for i in range(n):
        if i % 2 == 0:
            fL = max(fL, fR) + 1
            mid = pose(fL - .4, fR, hL, hR, 'L')
            hR = max(hL, hR) + (1 if i else 0)
        else:
            fR = max(fL, fR) + 1
            mid = pose(fL, fR - .4, hL, hR, 'R')
            hL = max(hL, hR) + 1
        K += [(t + .24, mid, 'line'), (t + .46, pose(fL, fR, hL, hR), 'out'), (t + .54, pose(fL, fR, hL, hR))]
        t += .54
    K.append((t + .5, K[-1][1]))
    return dict(F=_timed(q, K), behind=rungs(0., st, (max(hL, hR) + 2.6) * st, lean))


def _size(q, big=1.):
    s = float(np.clip(q.k, .72, 1.02))
    return .40 * s * big, .30 * s * big                                  # how long and how high the box is


def pick_up(who, big=1., tail=.7):
    """A box off the floor: down on bent knees, hands round it, up with it against the body."""
    q = Q(who)
    k = q.k
    w, h = _size(q, big)
    L, R = q.foot(.03 * k), q.foot(-.06 * k)
    bx = .03 * k + q.ball + .10 * k + w / 2                              # in front of his toes
    a = q.key((-.01 * k, q.up - .008 * k), 0, 0, L, R)
    grip = lambda c, s=1.: dict(hL=('at', c[0] - w * .10, c[1] - h * .24, -.9, .3), hR=('at', c[0] - w * .16, c[1] - h * .22, -.9, .3))
    c0 = np.array([bx, h / 2])
    dn = q.key((-.36 * k, q.an + q.S * .84), (38, 54, 58), 0, L, R, **grip(c0))
    c1 = np.array([(.10 + .02 * q.belly) * k + q.fr * .7 + w / 2, q.up * .74])
    md = q.key((-.24 * k, q.up * .80), (22, 32, 34), 2, L, R, **grip(c1))
    c2 = np.array([q.fr + w / 2 + .006, q.up + .16 * k + h * .25])
    en = q.key((-.03 * k, q.up - .010 * k), (-2, -4, -5), 0, L, R, **grip(c2 + [-.03 * k, 0]))
    c2 = c2 + [-.03 * k, 0]
    T = [0, .25, .95, 1.20, 1.60, 2.05, 2.05 + tail]
    K = [a, a, dn, dn, md, en, en]
    C = [c0, c0, c0, c0, c1, c2, c2]
    F = _timed(q, [(t, key) for t, key in zip(T, K)])
    from scipy.interpolate import PchipInterpolator
    n = len(F)
    u = np.zeros(n)
    tt = np.arange(n) / FPS / _slow(q)
    for i in range(len(T) - 1):
        m = (tt >= T[i]) & (tt <= T[i + 1])
        u[m] = i + M.smooth((tt[m] - T[i]) / (T[i + 1] - T[i]))
    u[tt > T[-1]] = len(T) - 1
    P = PchipInterpolator(np.arange(len(C)), np.array(C))(u)

    def front(S, G, i):
        c = P[i] * [G['face'], 1]
        over(S, G, lambda: box_at(S, c, w, h))
    return dict(F=F, front=front, box=(w, h, c2, en))


def _recorded(who, name, t0=None, t1=None, slow=1.):
    import blocks_reel as RL
    m = RL.ahead(M.move(name))
    if t0 is not None:
        m = m.cut(t0, t1)
    if slow != 1:
        m = m.retime([(0, 0), ((len(m) - 1) / FPS * slow, (len(m) - 1) / FPS)])
    return m


def looped(m, seconds, lo=.45, hi=1.4):
    """A recorded walk or run going on for as long as wanted: its best repeating stretch, joined to itself with the small difference spread over the stretch."""
    n, L = len(m), M.logR
    best = None
    for P in range(int(lo * FPS), min(int(hi * FPS), n - 2) + 1):
        for a in range(0, n - P):
            d = np.abs(m.R[a + P] - m.R[a]).mean() + abs(m.root[a + P][1] - m.root[a][1])
            if best is None or d < best[0]:
                best = d, a, P
    _, a, P = best
    w = np.arange(P) / P
    dR = L(np.einsum('bij,bkj->bik', m.R[a], m.R[a + P]))                  # from the end of the stretch back to its beginning
    go = m.root[a + P] - m.root[a]
    R, X = [], []
    for i in range(int(seconds * FPS) + 1):
        c, q = divmod(i, P)
        R.append(np.einsum('bij,bjk->bik', M.expR(dR * w[q]), m.R[a + q]))
        X.append(m.root[a + q] + go * [1, 0, 1] * c - [0, go[1] * w[q], 0])
    return M.Move(np.array(X), np.array(R), src=m.src)


def run(who, seconds=2.):
    """A run (recorded): an older or heavy runner is slower, with a shorter flight."""
    q = Q(who)
    a = 1 + .5 * (_slow(q) - 1)
    m = looped(_recorded(who, 'run'), seconds / a)
    return dict(F=M.fit(who, m.retime([(0, 0), ((len(m) - 1) / FPS * a, (len(m) - 1) / FPS)])))


def read(q, f):
    """A recorded picture as a key, so a posed move can go on from it."""
    J, R = B.joints(q.who, f), f['R']
    tip = lambda n: math.degrees(math.atan2(R[B.B[n]][2, 1], R[B.B[n]][1, 1]))
    ft = lambda sd: (J['an' + sd][2], J['an' + sd][1], math.degrees(math.atan2(-R[B.B['foot' + sd]][1, 2], R[B.B['foot' + sd]][2, 2])))
    hands = {}
    for sd in 'LR':
        sh, w, e = J['sh' + sd][[2, 1]], J['wr' + sd][[2, 1]], J['el' + sd][[2, 1]]
        hands['h' + sd] = ('at', *w, *(e - (sh + w) / 2))
    st = q.s.get('stoop', 0.)
    d = q.key(J['P'][[2, 1]], (tip('pelvis'), tip('abdomen') + .15 * st, tip('chest') - st), tip('head') - .1 * st, ft('L'), ft('R'), **hands)
    d['onL'] = d['onR'] = np.array([0.])
    return d


def stumble(who):
    """Walking, his toe catches a raised slab: the body goes on without the foot, two long lurching steps to get under it, arms thrown out, and he is upright again."""
    q = Q(who)
    k = q.k
    m = looped(_recorded(who, 'walk').plain(), 2.4)
    W = M.tracks(who, M.fit(who, m))
    J = [B.joints(who, f) for f in W]
    an = np.array([[j['an' + sd][2] for sd in 'LR'] for j in J])
    i0 = next(i for i in range(int(.9 * FPS), len(W)) if an[i - 1, 1] <= an[i - 1, 0] + .02 * k and an[i, 1] > an[i, 0] + .02 * k)     # the near foot is just swinging past the other
    W = W[:i0 + 1]
    a = read(q, W[-1])
    zL, zt = a['L'][0], a['R'][0] + .05 * k
    zL -= q.foot(0, max(a['L'][2], 0))[0]
    up = q.up
    caught = (zt, q.an + .035 * k, 24.)
    A, Bz, Cz = zt + .78 * k, zt + 1.42 * k, zt + 1.80 * k
    fwd = lambda f, u: dict(hL=f, hR=u)
    K = [(0, a),
         (.10, q.key((zt + .10 * k, up * .985), (12, 18, 22), 10, q.foot(zL, 16), caught, **fwd((26, 50), (-24, 10))), 'line'),
         (.24, q.key((zt + .36 * k, up * .93), (26, 38, 44), 6, q.foot(zL, 48), _step(q, caught, q.foot(A), .12, 30), **fwd((84, 104), (58, 84))), 'line'),
         (.38, q.key((zt + .62 * k, up * .84), (34, 48, 54), -4, _step(q, q.foot(zL, 52), q.foot(zL + .2 * k), .10, 58), q.foot(A), **fwd((112, 118), (30, 62))), 'line'),
         (.52, q.key((zt + .92 * k, up * .82), (32, 44, 50), -6, _step(q, q.foot(zL), q.foot(Bz), .16, 34), q.foot(A, 14), **fwd((86, 110), (-46, -20))), 'line'),
         (.68, q.key((zt + 1.24 * k, up * .84), (24, 34, 38), -2, q.foot(Bz), q.foot(A, 44), **fwd((20, 66), (70, 100))), 'line'),
         (.86, q.key((zt + 1.50 * k, up * .92), (12, 18, 20), 4, q.foot(Bz, 4), _step(q, q.foot(A, 40), q.foot(Cz), .10, 22), **fwd((-26, 4), (84, 96))), 'line'),
         (1.06, q.key((zt + 1.66 * k, up * .955), (-2, -4, -2), 10, q.foot(Bz, 10), q.foot(Cz), **fwd((44, 74), (40, 72)))),
         (1.36, q.key((zt + 1.66 * k, up * .965), (2, 2, 4), 14, q.foot(Bz, 6), q.foot(Cz), **fwd((26, 52), (22, 48)))),
         (1.90, q.key((zt + 1.67 * k, up * .975), 0, 0, q.foot(Bz, 2), q.foot(Cz), **fwd((8, 20), (6, 18)))),
         (2.5, q.key((zt + 1.67 * k, up * .975), 0, 0, q.foot(Bz, 2), q.foot(Cz), **fwd((8, 20), (6, 18))))]
    P = play(q, K)
    d0 = M.logR(np.einsum('bij,bkj->bik', W[-1]['R'], P[0]['R']))         # the walk's own small twist fades out as he goes
    for i, f in enumerate(P[:9]):
        f['R'] = np.einsum('bij,bjk->bik', M.expR(d0 * (1 - i / 9)), f['R'])
    x = zt + q.ball + .045 * k

    def slab(S, G, i):
        FL.shadow(S, G)
        g = G['face']
        S.shape(S.poly([(g * x, -.02), (g * x, .045 * k + .012), (g * (x + .62), .004), (g * (x + .62), -.02)]), (168, 160, 148))
    return dict(F=W[:-1] + P, behind=slab, trip=(len(W) - 1) / FPS)


def carry(who, big=1., lean=-5., slow=1.):
    """Walking with a box held in both hands against the body."""
    q = Q(who)
    k = q.k
    w, h = _size(q, big)
    F = M.fit(who, _recorded(who, 'walk', slow=slow * (1 + .5 * (_slow(q) - 1))).plain())
    F = M.tracks(who, F)
    from scipy.ndimage import gaussian_filter1d
    hip = np.array([B.joints(who, f)['P'][[2, 1]] for f in F])
    st = q.s.get('stoop', 0.)
    for f in F:                                                            # the trunk leans back against the weight and does not twist
        T = [B.B[n] for n in ('pelvis', 'abdomen', 'chest')]
        old = f['R'][B.B['chest']].copy()
        for j, a in zip(T, (.3, .7, 1.)):
            f['R'][j] = B.Rx(lean * a + (st if j == T[2] else 0))
        for n in ('clavL', 'clavR'):
            f['R'][B.B[n]] = f['R'][B.B['chest']]
        f['R'][B.B['head']] = B.Rx(2.)
        f['R'][B.B['neck']] = B.ortho(f['R'][B.B['head']] + f['R'][B.B['chest']])
    y = gaussian_filter1d(hip[:, 1], 1.5, mode='nearest')
    C = np.stack([hip[:, 0] + q.sh * .45 * sin(lean) + q.fr + w / 2 + .010, y + .16 * k + h * .25 - (.10 * k if big > 1.2 else 0)], 1)
    for f, c in zip(F, C):
        J = B.joints(who, f)
        for sd, dx in (('L', -.10), ('R', -.16)):
            B.reach(f, who, 'arm' + sd, np.array([J['sh' + sd][0] * .9, c[1] - h * (.42 if big > 1.2 else .24), c[0] + w * dx]), pole=np.array([B.SG[sd] * .12, -.2, -1.]))
            f['R'][B.B['hand' + sd]] = f['R'][B.B['farm' + sd]].copy()

    def front(S, G, i):
        over(S, G, lambda: box_at(S, C[i] * [G['face'], 1], w, h))
    return dict(F=F, front=front)


def carry_heavy(who):
    return carry(who, 1.42, -11., 1.35)


def _pose(name, **k):
    return lambda who: (lambda q: dict(F=still(q, getattr(q, name)(**k))))(Q(who))


class _Acts(dict):
    """The acts by name; a fall (blocks_falls) by its words: 'trip', 'slip, bounce and gets up'."""

    def _fall(self, name):
        if name.split(',')[0].split()[:1] == ['haul']:                   # a rope pull: blocks_haul ('haul', 'haul, gives way')
            import blocks_haul as BH
            return lambda who: BH.act(who, name)
        import blocks_falls as BF
        return BF.words(name) and (lambda who: BF.fall(name, who))

    def __contains__(self, name):
        return dict.__contains__(self, name) or bool(self._fall(name))

    def __missing__(self, name):
        fn = self._fall(name)
        if not fn:
            raise KeyError(name)
        return fn


ACTS = _Acts({n: _pose(n) for n in ('lie_trolley', 'crouch', 'squat', 'kneel', 'fours', 'sit_floor', 'lie_back', 'lie_front')}, kneel2=_pose('kneel2', low=1.), prop=_pose('lie_front', prop=1.), lean_wall=walls, lean_table=tables,
            run=run, stumble=stumble, kneel_down=kneel_down, crouch_down=crouch_down, lie_down=lie_down, get_up=get_up, rise=rise, climb_wall=climb_wall, ladder=ladder, pick_up=pick_up, carry=carry, carry_heavy=carry_heavy)


def mirrored(f):
    """A frame with left and right changed over."""
    M_ = np.diag([-1., 1., 1.])
    R = np.array(f['R'], float)
    out = np.array(R)
    for n, i in B.B.items():
        o = n[:-1] + {'L': 'R', 'R': 'L'}[n[-1]] if n[-1] in 'LR' and n[:-1] + 'L' in B.B else n
        out[i] = M_ @ R[B.B[o]] @ M_
    g = dict(f, R=out, root=np.asarray(f['root'], float) * [-1, 1, 1])
    if f.get('held'):
        g['held'] = {{'L': 'R', 'R': 'L'}[sd]: v for sd, v in f['held'].items()}
    return g


def act(name, who, view='right'):
    d = ACTS[name](who)
    if view == 'left' and d.get('mirror'):                             # a fall is made for the side we see: seen from the other, his left does what his right did
        d = dict(d, F=[mirrored(f) for f in d['F']])
    return dict(d, F=face(d['F'], view), view=view, who=who)
