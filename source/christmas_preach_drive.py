#!/usr/bin/env python3
"""MAP  christmas_preach_drive: SHOT 5 of Christmas Preach, the showstopper on the drive: Arceus, three servants on ropes, the magic and the black hole. christmas_preach.extra() asks layers(F, t) for it.
Everything is laid out in page metres at Arceus's own distance (8.5 m): (0, 0) is the ground straight ahead of the camera there. Somebody nearer or further stands lower and bigger, higher and smaller (near()).
Times are hung on the WORDS of line 5 (when()), so Sam's recording moves the whole thing; from the hole on it runs to its own clock, as in the practice clip notes/learn/arceus/clip.py, whose moves these are.
  when(F) ...... the moments, seconds from the shot's start: rear, float, open (the hole), lift, free, shut, day, land
  act(F) ....... everything worked out once: the creature's poses, the three pulls (blocks_haul), the way in (cosmic)
  layers(F, t) . [(metres from the camera, draw(img), what tells one drawing from the next)]
    python3 source/christmas_preach_drive.py OUT.jpg SECOND [SECOND ...]     a strip, seconds of the SHOT, whole pictures side by side
"""
import hashlib
import math
import os
import sys
from functools import lru_cache

import cv2
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import arceus as A               # noqa: E402
import blocks_acts as AC         # noqa: E402
import blocks_flat as FL         # noqa: E402
import blocks_haul as H          # noqa: E402
import cosmic as C               # noqa: E402
import kit                       # noqa: E402
import houseline                 # noqa: E402
import rustic                    # noqa: E402

FPS, D0 = 24, 8.5
X0 = .30                                                     # where Arceus stands
HOLE, STAR, RING = np.array([2.0, 4.62]), np.array([-.55, 6.75]), (.25, -.10)
# who, the knot his rope is on, page x, metres from the camera
MEN = dict(F=('neck', -1.50, 8.2), G=('wheel_low', 2.62, 9.5), H=('wheel_back', 1.98, 8.5))


def sm(a, b, t):
    u = float(np.clip((t - a) / (b - a), 0, 1))
    return u * u * (3 - 2 * u)


CLOSE = .5                                                   # the close (the hole shut, down to the ground, daylight) at this share of the practice clip's time


@lru_cache(4)
def when(F):
    n = next(i for i, s in enumerate(F.D['shots']) if s['view'] == 'drive')
    s = F.D['shots'][n]
    w = lambda q: F.when(q, 0, s) - s['t0']                                       # noqa: E731
    # Sam, 27 Dec: "I want the Arceus-servant scene to better fit the dialogue line so shave a bit off the opening and close of its animation cycle to make it fit": less stamping before the magic, which comes on
    # "real Arceus"; the hole opens on "modification" and has shut by the line's end; down and daylight in one second, not two and a half. The rearing, the magic and the man's flight keep their own speed.
    g, o = w('"real"') + .1, w('"modification"') + .15
    return dict(t0=s['t0'], end=s['t1'] - s['t0'], rear=g - 1.5, up=g, open=o, lift=o + .5, free=o + 1.6, shut=o + 2.75, day=o + 2.75 + 1.15 * CLOSE, land=o + 2.75 + 1.85 * CLOSE)


@lru_cache(4)
def act(F):
    W = when(F)
    N = int(math.ceil(W['end'] * FPS)) + 2
    T = np.arange(N) / FPS
    r, g, o = W['rear'], W['up'], W['open']

    # ---------------------------------------------------- Arceus: stamps till the word, up on its hind legs, and from there into the air
    K = {n: [] for n in ('x', 'y', 'pitch', 'neck', 'head', 'jaw', 'turn')}

    def put(t, **v):
        for n, q in v.items():
            K[n].append((t, q))
    beats, t, j = [], .62, 0
    rs = np.random.default_rng(11)
    gaps = (.72, .95, .62, 1.12)
    while t < r - .55:
        beats.append((t, 'nf' if j % 2 == 0 else 'ff', rs.uniform(.8, 1.15), j))
        t += gaps[j % 4]
        j += 1
    put(0, x=X0, y=0, pitch=0, neck=6, head=-4, jaw=0, turn=1)
    for t, _, z, j in beats:
        side = .09 if j % 3 == 1 else -.05 if j % 3 == 2 else .02                 # every pull on the ropes shifts it: it hauls back
        put(t - .28, y=.02, pitch=4.5 * z, neck=14 * z, head=7, x=X0 + side * .4)
        put(t, y=-.06, pitch=-3 * z, neck=-12 * z, head=-14, x=X0 + side)
        put(t + .24, y=0)
        if j % 3 == 1:                                                           # and cries out on some
            put(t - .20, jaw=0)
            put(t + .06, jaw=16)
            put(t + .36, jaw=13)
            put(t + .56, jaw=0)
    put(r, x=X0, y=-.20, pitch=-7, neck=-26, head=-20, jaw=0)
    put(r + .42, y=-.02)
    put(r + .55, x=X0 + .10, pitch=47, neck=-26, head=6, jaw=20)
    m = r + .55
    n = max(1, int(round((g - .05 - m) / .38)))
    for k in range(1, n + 1):                                                    # it holds there, and shakes at the ropes
        put(m + (g - .05 - m) * k / n, x=X0 + .10 + (.05 if k % 2 else 0), pitch=43 if k % 2 else 49, neck=-35 if k % 2 else -23, head=1 if k % 2 else 5, jaw=20, y=-.06)
    f = lambda c: g + (c - 6.25) / 2.3 * (o - g) if c < 8.55 else o + c - 8.55 if c < 11.3 else o + 2.75 + (c - 11.3) * CLOSE     # noqa: E731  the practice clip's seconds from the float on
    for c, v in ((6.9, .62), (7.6, 1.22), (8.6, 1.27), (9.6, 1.20), (10.6, 1.27), (11.7, 1.24), (12.6, .45), (13.15, .03), (13.35, -.05), (13.8, 0)):
        put(f(c), y=v)
    for c, v in ((7.0, 24), (7.6, 9), (8.6, 7), (11.5, 8), (12.6, 4), (13.2, 0)):
        put(f(c), pitch=v)
    for c, v in ((7.0, -14), (7.6, 4), (8.0, 8), (8.4, 14), (11.5, 12), (12.1, 0), (13.3, -5)):
        put(f(c), neck=v)
    for c, v in ((7.0, -2), (8.4, -10), (11.4, -10), (12.1, -4)):
        put(f(c), head=v)
    for c, v in ((7.6, .22), (12, .22), (13.2, X0)):
        put(f(c), x=v)
    put(g + .5, jaw=0)
    for c, v in ((7.95, 1), (8.3, -1), (11.75, -1), (12.1, 1)):                   # it looks back over its shoulder at the man, and away again when it is done
        put(f(c), turn=v)
    ch = {}
    for n, q in K.items():
        q = sorted(dict(q).items())
        ch[n] = PchipInterpolator([a for a, _ in q], [b for _, b in q])(np.clip(T, q[0][0], q[-1][0]))

    def lag(a, w, z, gain):                                                       # the crest and the tail trail behind the body, a soft spring
        s = v = 0.
        out = []
        for q in np.gradient(a) * FPS:
            v += (-w * w * s - 2 * z * w * v - gain * w * w * q) / FPS
            s += v / FPS
            out.append(s)
        return np.clip(out, -34, 34)
    fly = np.array([sm(f(6.4), f(7.6), t) * (1 - sm(f(12), f(13), t)) for t in T])
    rear = np.array([sm(r, r + .55, t) * (1 - sm(g, g + .6, t)) for t in T])
    crest = lag(ch['pitch'] + ch['neck'] + ch['head'] + ch['y'] * 40, 9., .45, .11) + 3 * np.sin(T * 2.1) + 9 * fly
    tail = lag(ch['pitch'] + ch['y'] * 50 + ch['x'] * 60, 8., .4, .10) + 4 * np.sin(T * 1.7 + 1) + 10 * fly - 26 * rear
    stand = A.stand_at(X0)
    AIR = dict(nf=lambda t: (92 + 16 * math.sin(t * 8.5), 14 + 24 * math.sin(t * 8.5 - .7)), ff=lambda t: (74 - 18 * math.sin(t * 8.5), -14 - 26 * math.sin(t * 8.5 - .7)))
    FLOAT = dict(nf=lambda t: (66 + 4 * math.sin(t * 1.6), -4), ff=lambda t: (44 + 4 * math.sin(t * 1.6 + 1), -30), nh=lambda t: (-10 + 3 * math.sin(t * 1.6), 22), fh=lambda t: (8, 34 + 3 * math.sin(t * 1.5)))

    def pose(i):
        t = T[i]
        p = {n: float(v[i]) for n, v in ch.items()}
        p.update(crest=float(crest[i]), tail=float(tail[i]), face='left')
        fl = sm(g, g + .75, t) * (1 - sm(f(12.4), f(13.12), t))
        up = sm(r + .03, r + .45, t) * (1 - sm(g + .1, g + .8, t))
        hoof = {}
        for n in ('nf', 'ff', 'nh', 'fh'):
            at = np.array(stand[n][1:3])
            for b, which, z, _ in beats:
                if which == n and b - .33 <= t < b:
                    u = (t - b + .33) / .33
                    at = at + np.array([-.10 * math.sin(math.pi * u), .44 * z * (math.sin(math.pi * u ** .8) if u < .8 else math.sin(math.pi * .8 ** .8) * (1 - (u - .8) / .2))])
            hoof[n] = at
        for s, tab in ((up, AIR), (fl, FLOAT)):
            if s > 0:
                R = A.Rig(A.pose(**p, **{n: ('air', *tab[n](t)) if n in tab else ('on', float(hoof[n][0]), float(max(0., hoof[n][1]))) for n in hoof}))
                for n in tab:
                    hoof[n] = hoof[n] * (1 - s) + np.array(R.world(R.leg[n][2])) * s
        return A.pose(**p, **{n: ('on', float(v[0]), float(max(0., v[1]))) for n, v in hoof.items()})
    P = [pose(i) for i in range(N)]
    del A.LATE[:]
    spots = [A.spots(p) for p in P]
    knot = lambda n: np.array([s[n] for s in spots])                               # noqa: E731

    # ---------------------------------------------------- the three on the ropes: they pull till it floats, then stand and stare
    from film_plan import feel
    suck = lambda q: lambda t: q * sm(o, o + .5, t) * (1 - sm(W['shut'] - .1, W['shut'] + .05, t))                     # noqa: E731
    stare = lambda a: lambda t: -a * sm(g + .2, g + 1.1, t) * (1 - .55 * sm(W['day'] - .3, W['land'] + .3, t))         # noqa: E731

    def mood(*steps):
        """((second, feeling), ...): each comes on over a third of a second."""
        ex = [(t, feel(q)) for t, q in steps]
        rest = lambda q: 1. if q in ('lids', 'voice') else 0.                                                           # noqa: E731

        def at(t):
            out = dict(ex[0][1])
            for a, e in ex[1:]:
                u = sm(a, a + .33, t)
                if u > 0:
                    out = {q: out.get(q, rest(q)) * (1 - u) + e.get(q, rest(q)) * u for q in {*out, *e}}
            return {q: v for q, v in out.items() if q not in ('voice', 'gaze')}
        return at
    how = dict(
        F=dict(heave=(1.7, .5), strong=.8, offer=lambda t: sm(g, g + .5, t) * (1 - sm(o + .15, o + .6, t)), look=stare(9), push=suck(1.0), mood=mood((0, 'pleading'), (g + .3, 'curious'), (o + .1, 'startled'), (W['land'], 'startled slight'))),
        G=dict(heave=(1.15, .2), strong=.62, look=stare(8), push=suck(-.8), mood=mood((0, 'startled big'), (g + .3, 'curious'), (o + .1, 'startled big'), (W['land'], 'startled'))),
        H=dict(heave=(1.45, .55), strong=1.45, look=stare(12), push=suck(-1.0), until=W['lift'], mood=mood((0, 'furious big'), (g + .3, 'curious'), (o + .1, 'startled big'))))
    men = {}
    for w, (tied, x, d) in MEN.items():
        size, floor = D0 / d, near(F, d)
        men[w] = H.haul(w, knot(tied), x, floor=floor, size=size, calm=g - .1, spare=2.4, **how[w])
    return dict(W=W, N=N, T=T, P=P, spots=spots, men=men, beats=beats, stand=stand, gone=taken(men['H'], knot('wheel_back'), W, N, T, how['H']['mood']))


def near(F, d):
    """The page height of the ground at another distance: the camera is 1.5 m up."""
    cam = F.level('drive')[0]
    y = lambda q: cam.foot(0., q, 0.)[1]                                           # noqa: E731
    return (y(D0) - y(d)) / cam.ppm(D0, 0.)


def taken(V, kn, W, N, T, mood):
    """Off his feet: he streams out from the rope towards the hole, holds on, comes free with it, and goes round and in, whole."""
    q, way, i0 = V['q'], V['way'], len(V['G'])
    a, h0 = C.level(q, V['keys'][-1])
    P0 = np.array([V['x'] + way * h0[0], h0[1]])
    R, tl = V['ends']
    n1, n2 = int(W['free'] * FPS), int(W['shut'] * FPS)
    Fr, at = [], []
    ang = lambda v: math.degrees(math.atan2(-v[0], v[1]))                          # noqa: E731
    reach = q.sh + q.arm * .85
    for i in range(i0, n1):
        t, u = T[i] - W['lift'], (i - i0) / (n1 - i0)
        w = sm(0, .42, t)
        d = HOLE - kn[i]
        d = d / np.linalg.norm(d)
        d = np.array([d[0], d[1] - .28 * (1 - sm(.3, 1.0, t))])
        d /= np.linalg.norm(d)                                                    # at the end of the rope, blown towards the hole
        far = kn[i] + d * (.66 + .26 * sm(.2, 1.1, t) + reach) + np.array([-d[1], d[0]]) * .07 * math.sin(t * 13) * w
        s = sm(0, .62, t)
        p = P0 * (1 - s) + far * s + np.array([.10, .22]) * math.sin(math.pi * s)
        g = (ang(kn[i] - p) - C.held_at(q, way)) * sm(.05, .55, t)
        Fr.append(q.frame(C.between(a, C.hanging(q, t), w)))
        at.append((*p, g, 1.))
    for j, z in enumerate(C.drawn_in(at[-1][:2], HOLE, n2 - n1 + 1, turns=1.2, deg=at[-1][2], spins=1.6, way=-1, keep=1.25)[1:]):
        Fr.append(q.frame(C.hanging(q, T[n1 + j] - W['lift'], 1.3)))
        at.append(z)
    H.moods(Fr, lambda t: mood(t + i0 / FPS))
    G = FL.track(V['who'], AC.face([AC.mirrored(f) for f in Fr], V['view']), view=V['view'])
    hands, lines, tails, cut = [], [], [], []
    for g, z in zip(G, at):
        far = 'L' if g['near'] == 'R' else 'R'
        c, s = math.cos(math.radians(z[2])), math.sin(math.radians(z[2]))
        for sd in (far, g['near']):
            v = (np.array(g['hand' + sd]) - (0, 2.)) * z[3]
            hands.append(np.array(z[:2]) + (v[0] * c - v[1] * s, v[0] * s + v[1] * c))
    hands = np.array(hands).reshape(-1, 2, 2)
    wind = lambda P: 16. * (HOLE - P) / (np.linalg.norm(HOLE - P, axis=1, keepdims=True) + .3)                          # noqa: E731
    L = R.L
    for j, (f, b) in enumerate(hands):
        i = i0 + j
        d = float(np.linalg.norm(f - kn[i]))
        L = max(L, d) if i >= n1 else d + (R.L - d) * .6 if d < R.L else d
        L = L if i < n1 else max(L, min(2.9, L + .10))
        lines.append(R.step(kn[i], f, L, wind=wind))
        tails.append(tl.step(b, None, max(.5 * at[j][3] ** 2, tl.L * (.93 if i >= n1 else .992)), wind=lambda P: 2.2 * wind(P)))
    for j, P in enumerate(tails):                                                 # it streams like a ribbon, never a stick
        s = np.linspace(0, 1, len(P))[:, None]
        d = np.gradient(P, axis=0)
        d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
        P += np.stack([-d[:, 1], d[:, 0]], 1) * .085 * s * np.sin(s * 9 - j * .75) * min(1, j / 8) * at[j][3]
    R.cut(27)
    for i in range(i0 + len(G), N):
        cut.append(R.step(kn[i], None))
    return dict(i0=i0, G=G, at=at, rope=lines, tail=tails, cut=cut)


# ------------------------------------------------------------------------------------------------ laid on the film's picture
def on(img, cam, box, fn, dark=0.):
    """fn(S) paints on a sheet that is this piece of the picture, box = (x0, x1, y0, y1) in page metres; whatever it painted goes dark with the drive by `dark`."""
    import places_estate as PE
    cv, st = cam
    X, Y = cv.P(*st['zero'])
    ppm = cv.S(1.) * st['ppm']
    b = (max(0, int(X + box[0] * ppm)), max(0, int(Y - box[3] * ppm)), min(img.size[0], int(X + box[1] * ppm) + 1), min(img.size[1], int(Y - box[2] * ppm) + 1))
    w, h = b[2] - b[0], b[3] - b[1]
    if w < 4 or h < 4:
        return
    ss = 3 if img.size[0] <= 1100 else 2
    S = FL.Sheet((w, h), ((b[0] + w / 2 - X) / ppm, (Y - b[1] - h / 2) / ppm), ppm, ss=ss)
    was = np.array(img.crop(b).convert('RGB'))
    S.im[:] = big = np.repeat(np.repeat(was, ss, 0), ss, 1)
    S.lw = houseline.nib(S.px, ss, img.size[0] / 1080)
    fn(S)
    a = cv2.resize((S.im != big).any(-1).astype(np.float32), (w, h), interpolation=cv2.INTER_AREA)
    c = cv2.resize(S.im, (w, h), interpolation=cv2.INTER_AREA)
    if dark > 0:
        c = np.array(PE.nightfall(Image.fromarray(c), dark).convert('RGB'))
    img.paste(Image.fromarray(np.where(a[..., None] > 0, c, was).astype(np.uint8)).convert(img.mode), b[:2])


def dust(S, x, y, a, big=1.):
    """A slam in gravel: irregular flat puffs that spread, thin out and are gone."""
    if not 0 <= a < .6:
        return
    u = a / .6
    m = S.mask()
    for j in range(15):
        rs = np.random.default_rng(j * 3 + int(x * 50) + 90)
        d, z = rs.uniform(-1, 1), rs.uniform(.35, 1.25)
        c = (x + d * (.10 + .75 * u ** .5) * big, y + .03 + rs.uniform(0, .42) * (1 - abs(d) * .6) * big * u ** .6)
        S.poly(C._lump((0, 0), .115 * big * z * (1 - u) ** .9 + .004, a=.05, seed=j) * (1.2, .9) + c, m)
    S.shape(m, (232, 222, 198), .7, soft=.7 * S.ss)


from film_plan import Film        # noqa: E402
PEOPLE_DARK = Film.PEOPLE_DARK


@lru_cache(1)
def _print():
    """This file and the kit it draws with: a change to any of them draws the shot again."""
    h = hashlib.sha1()
    for n in ('christmas_preach_drive', 'arceus', 'cosmic', 'blocks_haul'):
        h.update(open(os.path.join(HERE, n + '.py'), 'rb').read())
    return h.hexdigest()


def layers(F, t):
    s = F.shot(t)
    if s['view'] != 'drive':
        return []
    Z = act(F)
    W, i = Z['W'], int(np.clip(round((t - s['t0']) * FPS), 0, Z['N'] - 1))
    now = i / FPS
    st = F.state(t)
    dark = next((float(v) for _, word, v in st['changed'] if word == 'dark'), 0.)
    level = F.level('drive')[0]
    zero = level.foot(0., D0, 0.)
    tell = (_print(), i, round(dark, 4), W['open'], W['up'], W['rear'])
    import body as B

    def lay(box, fn, k=0.):
        return lambda img: on(img, (B.Cam(*st['cam']), dict(zero=zero, ppm=level.ppm(D0, 0.))), box, fn, dark * k)
    out = []
    add = lambda d, *a: out.append((d, lay(*a), *tell))                            # noqa: E731
    o, shut = W['open'], W['shut']
    mg = lambda a, b: sm(W['up'] + a, W['up'] + b, now) * (1 - sm(W['day'] - .85, W['day'] - .1, now))                  # noqa: E731
    ring, star = mg(.05, 1.0), mg(.45, 1.4)
    if star > .01:
        def sky(S):
            C.star(S, STAR, star, now, .82)
        add(12.2, (-4, 4, 3.3, 9.2), sky)
        glow = lay((-4, 4, 3.3, 9.2), lambda S: None)

        def glowing(img, glow=glow):
            cv = B.Cam(*st['cam'])
            X, Y = cv.P(*zero)
            m = cv.S(1.) * level.ppm(D0, 0.)
            c = (X + STAR[0] * m, Y - STAR[1] * m)
            kit.glow(img, [(c, (c[0] + .01, c[1] + .01))], 1.5 * m * star, colour=C.PALE, level=.8 * star)
        out.append((12.1, glowing, *tell))
    if ring > .01:
        add(12.0, (-3.2, 3.6, -1, .8), lambda S: C.circle(S, RING, 2.55, ring, now, tilt=.19))
    men = Z['men']
    for w in 'FGH':                                                                # the ruts their heels leave: on the ground, under everybody
        h = men[w]
        add(11.9, (h['x'] - 1.6, h['x'] + 1.6, h['floor'] - .2, h['floor'] + .2), lambda S, h=h: H.marks(S, h, i, (168, 154, 122)), 1.)
    p = Z['P'][i]
    air = max(0., p['y'])
    if dark < .6:                                                                  # its shadow: one flat shape, smaller as it rises
        xs = [Z['spots'][i][n][0] for n in ('nf', 'ff', 'nh', 'fh') if Z['spots'][i][n][1] < .25 + air * 9]
        c, r = (min(xs) + max(xs)) / 2, (max(xs) - min(xs)) / 2 + .16
        e = np.linspace(0, 6.28, 40)
        add(11.8, (-2, 3, -.3, .3), lambda S: S.fill(S.poly(np.stack([c + r * (1 - .3 * min(1, air)) * np.cos(e), -.01 + .055 * np.sin(e)], 1)), (182, 170, 142)), 1.)

    def man(w):
        h = men[w]
        d = MEN[w][2]
        lo = min(h['x'], X0) - 2.4
        add(d, (lo, max(h['x'], X0) + 2.4, h['floor'] - .3, 4.2), lambda S: (H.draw(S, h, i), H.spray(S, h, i, (196, 180, 146))), PEOPLE_DARK)
    man('F')
    man('G')

    def beast(S):
        bare = S.im.copy()
        A.draw(S, p, dict(neck=A.noose, wheel=lambda s_, R: (A.hitch(s_, R, 'wheel_low'), A.hitch(s_, R, 'wheel_back'))))
        rustic.thing(S, bare, (p['x'], p['y'] + 1.4), p.get('pitch', 0.))      # the rough paper look's line goes with it
        for t0, n, z, _ in Z['beats']:
            dust(S, Z['stand'][n][1], 0., now - t0, .75 * z)
        for n in ('nf', 'nh'):
            dust(S, Z['stand'][n][1], 0., now - W['land'], .45)
    add(D0 + .01, (-2.2, 3.1, -.3, 5.2), beast)
    r = .62 * (sm(o, o + .30, now) * (1 + .22 * math.sin(math.pi * sm(o + .05, o + .5, now))) if now < shut - .12 else max(0., (shut - now) / .12) ** .7) if o < now < shut else 0.
    r *= 1 + .03 * math.sin(now * 17)
    if o < now < shut + .4:
        add(D0 + .3, (.2, 3.8, 2.6, 6.6), lambda S: (C.hole(S, HOLE, r, now), C.snap(S, HOLE, now - shut, .62)))
        add(8.45, (-3.4, 3.5, -.2, 6.6), lambda S: C.loose(S, HOLE, now, o + .1, shut - .75, ground=0.), .4)
    g = Z['gone']
    j = i - g['i0']
    if j < 0:
        man('H')
    elif j < len(g['G']):
        x, y, turn, z = g['at'][j]

        def flying(S):
            H.rope(S, g['tail'][j], r=H.RR * max(.4, z))
            H.rope(S, g['rope'][j])
            if z > .06:
                C.spin(S, lambda Q: FL.person(Q, dict(g['G'][j])), (0., 2.), (x, y), turn, z)
        add(8.48, (-.6, 3.6, -.2, 6.6), flying, PEOPLE_DARK * .7)
    else:
        add(8.48, (-.6, 3.6, -.2, 4.4), lambda S: H.rope(S, g['cut'][min(j - len(g['G']), len(g['cut']) - 1)]), PEOPLE_DARK)
    return out


def strip(out, times):
    cv2.setNumThreads(0)                                                          # (or helpers started after cv2's own threads hang)
    import christmas_preach as M
    from concurrent.futures import ProcessPoolExecutor
    t0 = next(s for s in M.FROM_PLAN.D['shots'] if s['view'] == 'drive')['t0']
    act(M.FROM_PLAN)                                                              # worked out once, before the helpers start
    with ProcessPoolExecutor(4) as X:
        ims = list(X.map(_shot, [(float(q), t0) for q in times]))
    Image.fromarray(np.hstack(ims)).save(out, quality=92)


def _shot(a):
    import christmas_preach as M
    t, t0 = a
    im = M.picture(t0 + t).convert('RGB')
    return np.array(im.resize((540, 960), Image.LANCZOS))


if __name__ == '__main__':
    if len(sys.argv) > 2:
        strip(sys.argv[1], sys.argv[2:])
    else:
        print(__doc__)
