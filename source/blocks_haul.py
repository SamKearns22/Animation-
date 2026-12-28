#!/usr/bin/env python3
"""MAP  blocks_haul: A ROPE PULL (Christmas Preach practice, 25 Dec 2026). Flat people from the side hauling on a rope whose other end is tied to anything that moves: an animal, a car, a boat, another
team. Nothing is posed by eye: the film says where the knot is at each moment, and the weight does the rest (heels dug in and leaning back, dragged through gravel, yanked forward, staggering back when
it gives, the rope running out through the hands when the pull is more than a grip).

  haul(who, knot, x, ...) ..... one person's whole pull. knot: [(x, y)] the tied end, page metres, 24 a second; x: where they stand; they face the knot at the start.
                                floor, size: the ground line they stand on and how big they are drawn (nearer us: lower and bigger); spare: metres of rope behind the hands; slack: extra rope to start with;
                                heave: (seconds between pulls, seconds to the first); strong: 1 an ordinary man; calm: the second they stop pulling and only stand holding it (the rope then runs through their hands easily);
                                push(second) -> a wind or a suction along the ground, m/s2, + to the right; until: the second they stop being ours (lifted off, say)
                                offer(second) -> 0 to 1: the front hand lets go and is held out to the animal, palm first, the rope kept in the back hand (once nothing pulls);
                                mood(second) -> the face, as film_plan.feel gives it;
                                -> dict(F, G: the drawings; rope: [the rope from knot to front hand], tail: [the rope behind]; T: the pull, newtons; skid: [(second, x, how fast)]: where heels plough; grip: [(front, back)])
  draw(S, h, i, col) .......... picture i: the person with the rope between the arms
  Rope(L, a, b, ...) .......... a rope on its own: straight when tight, hanging when slack, lying on the ground; either end can be let go (b=None) or cut (cut(i))
  rope(S, P, col, r) .......... its drawing: one flat colour, one thin line
  marks(S, h, i), spray(S, h, i). the ruts the heels leave, and the stones they throw
In a plan: `A does: haul` (a rope to something out of the picture ahead of him, .. `haul, gives way`: it comes loose and he goes over his heels). A film with its own animal calls haul() from its extra().
    python3 source/blocks_haul.py sheet OUT.jpg [WHO,WHO]
"""
import math
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blocks_acts as AC                 # noqa: E402
import blocks_flat as FL                 # noqa: E402
import houseline                         # noqa: E402

FPS, SUB, G9 = 24, 10, 9.81
ROPE, RR = (188, 164, 122), .017
STONE = (150, 148, 144)


# ------------------------------------------------------------------------------------------------ the rope
class Rope:
    def __init__(self, L, a, b=None, floor=0., n=36):
        a = np.array(a, float)
        b = a + (.02, -L) if b is None else np.array(b, float)
        u = np.linspace(0, 1, n)[:, None]
        self.p = a + (b - a) * u
        self.p[:, 1] -= max(0., L - np.linalg.norm(b - a)) * .6 * (4 * u[:, 0] * (1 - u[:, 0]))
        self.p[:, 1] = np.maximum(self.p[:, 1], floor + RR)
        self.o, self.L, self.floor = self.p.copy(), L, floor

    def step(self, a, b=None, L=None, dt=1 / FPS, sub=8, wind=None):
        """One picture on. a, b: where its ends are held (None: free). wind(P) -> a push, m/s2, for each part."""
        self.L = self.L if L is None else L
        n = len(self.p)
        a0, b0 = self.p[0].copy(), self.p[-1].copy()
        for s in range(sub):
            h = dt / sub
            v = (self.p - self.o) * .992
            low = self.p[:, 1] <= self.floor + RR * 1.2
            v[low, 0] *= .45                                                  # it drags on the ground
            self.o = self.p.copy()
            acc = np.array([0., -G9]) + (wind(self.p) if wind else 0.)
            self.p = self.p + v + acc * h * h
            q = (s + 1) / sub
            seg = self.L / (n - 1)
            for _ in range(24):
                if a is not None:
                    self.p[0] = a0 + (np.array(a) - a0) * q
                if b is not None:
                    self.p[-1] = b0 + (np.array(b) - b0) * q
                for k in (0, 1):
                    d = self.p[k + 1::2] - self.p[k:-1:2]
                    r = np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
                    c = d * np.where(r > seg, (r - seg) / r, 0.) * .5          # a rope pulls, it never pushes
                    self.p[k:-1:2] += c[:len(self.p[k:-1:2])]
                    self.p[k + 1::2] -= c
                self.p[:, 1] = np.maximum(self.p[:, 1], self.floor + RR)
            if a is not None:
                self.p[0] = a0 + (np.array(a) - a0) * q
            if b is not None:
                self.p[-1] = b0 + (np.array(b) - b0) * q
        return self.line()

    def settle(self, a, b=None, n=60):
        """Let it come to rest where it is before the picture starts."""
        for _ in range(n):
            self.o = self.p.copy()
            self.step(a, b, sub=2)
        self.o = self.p.copy()
        return self

    def line(self):
        """Smooth, and dead straight when it is tight."""
        p = self.p.copy()
        for _ in range(2):
            p[1:-1] = (p[:-2] + 2 * p[1:-1] + p[2:]) / 4
        d = np.linalg.norm(p[-1] - p[0])
        w = np.clip((d / self.L - .985) / .012, 0, 1)
        return p * (1 - w) + (p[0] + (p[-1] - p[0]) * np.linspace(0, 1, len(p))[:, None]) * w

    def cut(self, at):
        """Cut this many parts from the start: the rest is gone."""
        self.L *= at / (len(self.p) - 1)
        self.p, self.o = self.p[:at + 1], self.o[:at + 1]


def rope(S, P, col=ROPE, r=RR):
    P = np.asarray(P, float)
    if len(P) > 1 and np.linalg.norm(np.diff(P, axis=0), axis=1).sum() > r:
        S.shape(S.tube(P, np.full(len(P), max(r, 2.2 * S.ss / S.px)), end=True), col, soft=.7 * S.ss)


# ------------------------------------------------------------------------------------------------ the pull
def haul(who, knot, x, floor=0., size=1., spare=2.2, slack=0., heave=(1.5, .3), strong=1., until=None, gives=None, calm=None, look=None, push=None, mood=None, offer=None):
    knot = np.asarray(knot, float)
    N = len(knot) if until is None else min(len(knot), int(until * FPS))
    way = 1. if knot[0][0] > x else -1.
    Kn = np.stack([(knot[:, 0] - x) * way, knot[:, 1] - floor], 1) / size        # his own metres: z ahead, y up
    q = AC.Q(who)
    k, up = q.k, q.up
    m = 78. * k ** 2.4 * (1 + .30 * q.belly)
    h, mu, grip = up * 1.06, .62, 620. * strong * (m / 78.) ** .7
    arm = q.arm
    st = .24 * k                                                                   # half his stance
    ft = [st, -st]                                                                 # front (far) foot, back (near) foot
    sw = [None, None]                                                              # a foot in the air: [from, to, how long, since]
    xc, vc, T, Tl, ar, arv = -.10, 0., 0., 0., .62 * arm, 0.
    chest = q.up + q.sh * .72
    L = None
    out, dt = dict(T=[], skid=[], grip=[], L=[]), 1 / (FPS * SUB)
    D, dirs = [], np.array([1., .1])
    lean = 0.
    warm = int(1.6 * FPS)                                                          # he has been at it a while when the picture starts
    for i in range(-warm, N):
        kn0, kn1 = Kn[max(0, i - 1)], Kn[max(0, i)]
        for s in range(SUB):
            t = (i + s / SUB) / FPS
            kn = kn0 + (kn1 - kn0) * (s / SUB)
            loose = gives is not None and t > gives
            mid = (ft[0] + ft[1]) / 2
            phi = math.atan2(mid - xc, h)
            c = np.array([mid - chest * math.sin(phi) * 1.02, chest * math.cos(phi)])
            d = kn - c
            dist = float(np.linalg.norm(d))
            u = d / dist
            if L is None:
                L = dist - ar + slack / size
            w = 2 * math.pi / heave[0] if heave else 0.
            done = loose or calm is not None and t > calm
            pull = max(0., math.sin(w * (t - heave[1]))) ** 2 if heave and not done else 0.
            want = arm * (.66 - .15 * pull) + min(T, 700) / 700 * .26 * arm
            arv += ((want - ar) * 90 - arv * 14) * dt
            ar = float(np.clip(ar + arv * dt, .30 * arm, .94 * arm))
            T0 = T
            T = 0. if loose else max(0., 5200. * (dist - L - ar))
            hold = 150. if done else grip
            if T > hold:                                                          # more than a grip: it runs out through his hands
                run = min((T - hold) / 5200., spare, 5. * dt)
                L, spare = L + run, spare - run
                T = min(T, hold * 2.2)
            T = T0 + (T - T0) * .22
            Tl += (T - Tl) * dt / .16                                             # what his body has got used to
            Th, Tv = T * u[0], T * u[1]
            Nf = max(.25 * m * G9, m * G9 - Tv)
            near = 0. if done else float(np.clip(1 + (dist - L - ar) / (.16 * k), 0, 1))              # is there a rope to lean on, or only slack?
            aim = min(max(Tl, near * (0. if done else 230 + 190 * pull) * strong * m / 78.) * u[0] * h / Nf, mu * h * .92)      # how far his weight has to be behind his feet
            back = -.55 * (1 - near) * (0 if done else 1)                         # slack: he goes back until there is something to pull on
            cop = xc + Th * h / Nf + .42 * (vc - back) + .9 * (xc - (mid - aim))
            lo, hi = min(ft) - .07 * k, max(ft) + .10 * k
            cp = float(np.clip(cop, lo, hi))
            cp = min(cp, xc + mu * h)
            vc += (Th / m - Nf / m * (cp - xc) / h) * dt
            vc += (push(t) * way if push and i >= 0 else 0.) * dt
            vc *= 1 - .25 * dt
            xc += vc * dt
            # the feet: heels plough while the rope drags him; a step when his weight has gone past them
            off = xc + aim + .16 * vc - mid
            air = [j for j in (0, 1) if sw[j]]
            if off > .02 and T > 130 and not air:
                v = min(3.2, 7.0 * off)
                ft = [f + v * dt for f in ft]
                if s == 0 and v > .12 and i >= 0:
                    out['skid'].append((i / FPS, mid, v))
            elif not air and (off < -.26 * k or off > .30 * k):
                j = int(np.argmax(ft)) if off < 0 else int(np.argmin(ft))
                to = xc + (.30 * vc) + aim + (-st * 1.05 if off < 0 else st * 1.05)
                sw[j] = [ft[j], float(np.clip(to, ft[j] - .85 * k, ft[j] + .85 * k)), .25, 0.]
            for j in (0, 1):
                if sw[j]:
                    a, b, n, e = sw[j]
                    e += dt
                    ft[j] = a + (b - a) * FL.B.np.clip(e / n, 0, 1) ** 1 * (2 - min(1, e / n)) if e < n else b
                    sw[j] = None if e >= n else [a, b, n, e]
            lean += (phi - lean) * dt / .05
        if i < 0:
            continue
        # the picture
        tight = float(np.clip(T / 160., 0, 1))
        dirs = dirs + (u * tight + np.array([.80, -.60]) * (1 - tight) - dirs) * .35
        dr = dirs / np.linalg.norm(dirs)
        mid = (ft[0] + ft[1]) / 2
        hip = np.array([mid - up * math.sin(lean) * .93, 0.])
        reach = (q.T + q.S) * .985
        spread = max(abs(ft[0] - hip[0]), abs(ft[1] - hip[0]))
        hip[1] = min(up * math.cos(lean) * (.985 - .07 * tight), q.an + math.sqrt(max(.2, reach ** 2 - max(0., spread - .02) ** 2)))
        dg = math.degrees(lean)
        feet = []
        for j in (0, 1):
            if sw[j]:
                e = sw[j][3] / sw[j][2]
                feet.append(q.foot(ft[j], 18 * math.sin(math.pi * e), .13 * k * math.sin(math.pi * e)))
            else:
                feet.append(q.foot(ft[j], (-20. if j == 0 else -13.) * tight * min(1., max(0., dg) / 12.)))
        body = (-dg * .80, -dg * .95, -dg * (.95 - .30 * tight)) if dg > 0 else (-dg * 1.2 + 2, -dg * 1.6 + 3, -dg * 1.6 + 4)
        up_ = math.degrees(math.atan2(dr[1], dr[0]))
        D.append(dict(hip=hip, spine=body, head=(-dg * .35 if dg > 0 else 6) - .25 * max(0., up_) + (look(i / FPS) if look else 0.), feet=feet, dir=dr, ar=ar, offer=offer(i / FPS) if offer else 0., to=u.copy()))
        snap = float(np.clip((T - Tl) / 330., 0, 1))                             # a sudden jerk folds him forward over it
        D[-1]['spine'] = tuple(a + snap * b for a, b in zip(body, (4, 12, 18)))
        out['T'].append(T)
        out['L'].append(L)
    F = moods(_frames(q, D), mood)
    out['keys'], out['raw'] = LAST[:], F
    view = 'right' if way > 0 else 'left'
    F = AC.face(F if way > 0 else [AC.mirrored(f) for f in F], view)            # the far hand leads on the rope, whichever way they face
    G = FL.track(who, F, view=view)
    gr = []
    for g, d in zip(G, D):
        far = 'L' if g['near'] == 'R' else 'R'
        a, b = g['hand' + far], g['hand' + g['near']]
        gr.append((a + (b - a) * d['offer'], b))                                      # a hand held out is off the rope: it runs from the other one
    page = lambda P: np.asarray(P, float) * size + (x, floor)
    front = [page(a) for a, _ in gr]
    back = [page(b) for _, b in gr]
    side = [page((way * (d['hip'][0] - .17 * k * (1 + .5 * q.belly)), d['hip'][1] + .13 * k)) for d in D]      # it runs back past his side, and hangs behind him
    lines, tails = [], []
    for i in range(len(G)):
        Li = out['L'][i] * size
        dd = np.linalg.norm(knot[i] - front[i])
        if i == 0:
            R = Rope(max(Li, dd), knot[0], front[0], floor)
            tl = Rope(spare * size + .4, side[0], None, floor, 30)
            s_ = np.linspace(0, spare * size + .4, 30)                                        # down behind him, then back along the ground in a loose curve
            hh = side[0][1] - floor - RR
            tl.p = np.stack([side[0][0] - way * (np.minimum(s_, hh) * .12 + np.maximum(0, s_ - hh) * .8), np.maximum(side[0][1] - s_, floor + RR)], 1)
            tl.settle(side[0])
            R.settle(knot[0], front[0])
        free = gives is not None and i / FPS > gives
        real = Li + (dd - Li) * (1 if out['T'][i] > 60 and not free else 0)              # with a pull on it, it is exactly as long as the way
        lines.append(R.step(None if free else knot[i], front[i], max(real, dd if not free else 0)))
        tails.append(np.vstack([back[i], tl.step(side[i], None, max(.75 * size, tl.L - (out['L'][i] - out['L'][i - 1]) * size if i else tl.L))]))
    for P in tails:                                                          # no corner where it comes round his side
        round_(P)
    out.update(ends=(R, tl), F=F, G=G, D=D, rope=lines, tail=tails, x=x, way=way, size=size, floor=floor, who=who, front=front, back=back, q=q, view=view)
    return out


def round_(P):
    for _ in range(4):
        P[1:5] = (P[:4] + 2 * P[1:5] + P[2:6]) / 4
    return P


LAST = []


def moods(F, mood):
    """The face of every drawing from mood(second); nobody blinks in step (each by his own clock)."""
    if mood:
        for i, f in enumerate(F):
            f['ex'] = dict(f.get('ex') or {}, **mood(i / FPS))
    return F


def _frames(q, D):
    k = q.k
    keys = []
    for d in D:
        far, near = d['feet']
        f0 = q.key(tuple(d['hip']), d['spine'], d['head'], far, near)
        sh = f0['hR'] - f0['oR']
        r = min(d['ar'], .93 * q.arm)
        g = sh + np.array([0., -.20 * q.arm / .56]) + d['dir'] * r                       # the front hand, on the line of the rope, below the shoulder
        n = np.linalg.norm(g - sh)
        g = sh + (g - sh) * min(1., q.arm * .95 / n)
        b = g - d['dir'] * .20 * k
        if d['offer'] > 0:
            v = np.array([1., float(np.clip(d['to'][1] / max(.2, d['to'][0]), -.1, .75))])
            g = g + (sh + v / np.linalg.norm(v) * .90 * q.arm - g) * d['offer']
        keys.append(q.key(tuple(d['hip']), d['spine'], d['head'], far, near, hL=('at', *g, -.4, -1.), hR=('at', *b, -.5, -1.)))
    LAST[:] = keys
    F, side = [], []
    for e in keys:
        F.append(q.frame(e))
        side.append([q.sides[sd] for sd in 'LR'])
    side = np.array(side)
    if len(F) > 12:
        w = np.hanning(13)[1:-1]
        side = np.stack([[np.convolve(np.pad(side[:, j, c], 5, 'edge'), w / w.sum(), 'valid') for c in (0, 1)] for j in (0, 1)])
        F = [q.frame(e, dict(L=side[0, :, i], R=side[1, :, i])) for i, e in enumerate(keys)]
    return F


# ------------------------------------------------------------------------------------------------ drawing
def window(S, x0, x1, y0, y1):
    """The same page, a part of it: much faster, and all paint lands on the page itself."""
    a, b = S.pt((x0, y1)), S.pt((x1, y0))
    X0, Y0, X1, Y1 = max(0, int(a[0])), max(0, int(a[1])), min(S.W, int(b[0]) + 1), min(S.H, int(b[1]) + 1)
    if X1 - X0 < 4 or Y1 - Y0 < 4:
        return None
    w = object.__new__(type(S))
    w.__dict__.update(S.__dict__)
    w.im, w.W, w.H, w.lab = S.im[Y0:Y1, X0:X1], X1 - X0, Y1 - Y0, None
    w.at = np.array([S.at[0] + ((X0 + X1) / 2 - S.W / 2) / S.px, S.at[1] - ((Y0 + Y1) / 2 - S.H / 2) / S.px])
    return w


def own(S, h):
    """The page in the person's own metres."""
    w = object.__new__(type(S))
    w.__dict__.update(S.__dict__)
    w.px, w.at = S.px * h['size'], (np.asarray(S.at) - (h['x'], h['floor'])) / h['size']
    w.lw = houseline.nib(w.px, S.ss)
    return w


def grey(w, was):
    """Whatever was painted since `was` loses its colour (a practice clip's people)."""
    m = (w.im != was).any(-1)
    v = w.im[m].astype(np.float32) @ np.array([.30, .59, .11], np.float32)
    w.im[m] = np.repeat(np.round(v)[:, None], 3, 1).astype(np.uint8)


def draw(S, h, i, col=ROPE, plain=False):
    G = dict(h['G'][i])
    c = np.array(h['front'][i])
    W = window(S, c[0] - 2.2 * h['size'], c[0] + 2.2 * h['size'], h['floor'] - .3, h['floor'] + 2.4 * h['size'])
    if W is None:
        return rope(S, h['rope'][i], col)
    was = W.im.copy()
    P = own(W, h)

    def line(S_, G_):
        if plain:
            grey(W, was)
        rope(W, h['tail'][i], col, RR * h['size'])
        rope(W, np.array([h['back'][i], h['front'][i]]), col, RR * h['size'])
        rope(S, h['rope'][i], col, RR * h['size'])
        W.was = W.im.copy()
    FL.shadow(P, G)
    G['before_arms'] = line
    FL.person(P, G)
    if plain:
        grey(W, W.was)


def marks(S, h, i, col=(128, 126, 122)):
    """Two ruts where the heels have ploughed so far."""
    z = [q for q in h['skid'] if q[0] <= i / FPS]
    if not z:
        return
    run, runs = [z[0]], []
    for a in z[1:]:
        if a[0] - run[-1][0] > .11:
            runs.append(run)
            run = []
        run.append(a)
    for r in runs + [run]:
        a, b = r[0][1], r[-1][1]
        if b - a < .03:
            continue
        for d, dy in ((.24, .030), (-.24, -.030)):
            q = np.array([(a + d - .10, dy), (a + d, dy + .016), (b + d - .03, dy + .013), (b + d, dy), (b + d - .03, dy - .013), (a + d, dy - .016)]) * h['size']
            S.fill(S.poly(q * (h['way'], 1) + (h['x'], h['floor'])), col)


def spray(S, h, i, col=STONE):
    """Stones thrown ahead of ploughing heels: hard little shapes that arc and land."""
    for n, (t, z, v) in enumerate(h['skid']):
        a = i / FPS - t
        if not 0 <= a < .5 or v < .35:
            continue
        rs = np.random.default_rng(n * 7 + 3)
        for _ in range(2):
            vx, vy, r, zz = rs.uniform(.2, 1.0) * min(v, 2.) * 1.1, rs.uniform(.5, 1.7) * min(1., v), rs.uniform(.010, .024), z + rs.choice([.30, -.18])
            y = vy * a - G9 / 2 * a * a
            if y > -.01:
                c = np.array([(zz + vx * a) * h['way'], y + r]) * h['size'] + (h['x'], h['floor'])
                t_ = rs.uniform(0, 6) + np.arange(5) * 1.2566
                S.shape(S.poly(c + np.stack([np.cos(t_), np.sin(t_)], 1) * r * h['size'] * np.array([1.2, .9])), col, .6, soft=.5 * S.ss)


# ------------------------------------------------------------------------------------------------ as an act (`A does: haul`)
def act(who, words=''):
    """A rope to something ahead, out of the picture, that hauls back."""
    n = int(6 * FPS)
    t = np.arange(n) / FPS
    q = AC.Q(who)
    kx = 4.2 * q.k + .10 * np.sin(t * 2.1) + np.interp(t, [1.4, 1.9, 2.6, 6], [0, .55, .60, .60])
    h = haul(who, np.stack([kx, np.full(n, 1.35 * q.k)], 1), 0., gives=3.6 if 'give' in words else None)

    def front(S, G, i):
        i = min(i, n - 1)
        AC.over(S, G, lambda: [rope(S, np.asarray(P) * (G['face'], 1)) for P in (h['tail'][i], np.array([h['back'][i], h['front'][i]]), h['rope'][i])])
    return dict(F=h['raw'], front=front, mirror=True)


TEAM = '''# hal: Hal
hair: crop
outfit: jumper 120 122 126, trousers 78 80 86, shoes 40 40 42
body: 1.80 m, man, build average

# ben: Ben
hair: receding
outfit: jumper 160 160 160, trousers 90 90 94, shoes 40 40 42
body: 1.84 m, man, build heavy

# sue: Sue
hair: bun
outfit: jumper 142 142 146, trousers 176 176 180, shoes 40 40 42
body: 1.68 m, woman, build hourglass
'''


def team():
    """Three plain invented people for a practice clip."""
    import blocks_people as P
    return list(P.cast('haul-practice', TEAM))


def sheet(out, who=None):
    who = who or ','.join(team())
    from PIL import Image
    n = int(5 * FPS)
    t = np.arange(n) / FPS
    rows = []
    for w in who.split(','):
        kx = 2.4 + .05 * np.sin(t * 4) + np.interp(t, [1.0, 1.35, 2.2, 2.5, 3.2, 3.3, 5], [0, .8, .9, .9, .9, .0, 0])
        ky = 1.6 + np.interp(t, [1.0, 1.35, 2.2, 3.2, 3.5, 5], [0, .8, .8, .8, 0, 0])
        h = haul(w, np.stack([kx, ky], 1), 0.)
        print(w, 'pull', np.round(np.array(h['T'])[::12]).astype(int), 'feet', [round(float(d['hip'][0]), 2) for d in h['D'][::12]])
        ims = []
        for i in (0, 20, 27, 31, 36, 48, 74, 80, 84, 90, 110):
            S = FL.Sheet((330, 420), (.55, 1.05), 420 / 2.7, bg=(196, 196, 194))
            S.shape(S.poly([(-9, 0), (9, 0), (9, -9), (-9, -9)]), (176, 176, 173))
            marks(S, h, i)
            draw(S, h, i, plain=True)
            spray(S, h, i)
            S.disc(knot_ := (kx[i], ky[i]), .05)
            S.shape(S.disc(knot_, .05), (90, 90, 90))
            ims.append(S.done())
        rows.append(np.hstack(ims))
    Image.fromarray(np.vstack(rows)).save(out, quality=92)


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'sheet':
        sheet(*sys.argv[2:4])
    else:
        print(__doc__)
