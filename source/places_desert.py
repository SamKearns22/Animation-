"""MAP  The Iranian desert at first light and the MOAB (This Again..., shot 3, 2 Jan 2027). Flat shapes, one line, no glow and no gradient: the light is hard-edged shapes that run over the ground. Nobody in it.
A flat plain, the sun not yet up, scrub and stones; stillness; one flash far off; a white fireball climbs like a nuclear one and lights the plain; then its dust comes.

  START['desert'] .......... when the shot begins on the film's clock; the shot's own seconds count from there
  HIT ...................... when the bomb lands, the shot's own seconds (1.5); plan(hit) moves it, and all that follows moves with it
  light(t) ................. how lit the plain is, 0 to 1, in steps; front(t): how far off the edge of the light is (metres); dust(t): the same for the dust
  paint(img, t) ............ the whole picture at the shot's own second t; VIEW: the camera (blast.View)
  the places-file word: `moab desert` (one line: everything)
Photos: Sam's own (2 Jan, "Explosion over desert", a 1950s test: notes/this-again.md, References as checklists); references/this-again/sources.tsv (theprint-011: the real cloud's shape, a cap on a neck over a wide skirt; its camera sees heat, so black is hot).
"""
import functools
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blast as B                # noqa: E402

START = {'desert': 0.}
HIT = [1.5]
EYE, LENS, HORIZON = 2.3, 1500., 1290.
VIEW = B.View((0., EYE, 0.), LENS, HORIZON, near=1.5)
FAR = 2200.                      # metres to where it lands
X0 = -40.                        # and how far to the side
UP = LENS / FAR                  # dots to a metre there

# the sky from the top down: (row, before the sun, lit by the fire, when the fire has cooled to orange)
SKY = [(0, (58, 66, 90), (126, 132, 146), (76, 76, 96)), (330, (74, 78, 102), (154, 156, 164), (94, 88, 106)), (620, (98, 92, 114), (184, 180, 180), (122, 104, 114)),
       (860, (130, 108, 120), (212, 204, 194), (154, 122, 120)), (1040, (168, 130, 122), (232, 222, 206), (188, 144, 126)), (1170, (206, 158, 124), (244, 234, 212), (216, 168, 128)), (1246, (232, 188, 136), (250, 242, 220), (236, 192, 138))]
SAND, LIT, WARM = (96, 82, 86), (236, 222, 192), (196, 146, 108)
BUSH, RIM = (62, 56, 62), (252, 242, 212)
WHITE, CREAM, YELLOW, ORANGE, RED = (253, 250, 240), (250, 236, 196), (246, 206, 118), (226, 138, 66), (150, 82, 62)
ASH = [(92, 80, 84), (120, 104, 102), (150, 130, 120)]


def mix(a, b, q):
    return tuple(int(round(u + (v - u) * q)) for u, v in zip(a, b))


def ease(q):
    q = float(np.clip(q, 0, 1))
    return q * q * (3 - 2 * q)


def light(t):
    """In steps, so each light is a flat colour held for a few drawings: full white, then down."""
    q = t - HIT[0]
    if q < 0:
        return 0.
    return float(np.interp(round(q * 4) / 4, [0, 2.2, 3.5, 5., 6.5], [1., 1., .78, .55, .42]))


def warm(t):
    return float(np.interp(round((t - HIT[0]) * 4) / 4, [0, 1.6, 4., 6.], [0., 0., .7, 1.]))


def front(t):
    """The edge of the light, metres from us: it crosses the page evenly, a second from the fire to our feet."""
    q = (t - HIT[0] - .04) / 1.
    return 1e9 if q <= 0 else min(FAR, EYE * LENS / (660. * min(1., q) ** 1.45 + 1e-6))


def dust(t):
    """The wall of dust, metres from us. It starts when the light has passed and is nearly on us at the end."""
    q = (t - HIT[0] - .7) / 5.3
    return 1e9 if q <= 0 else FAR * (48. / FAR) ** min(1.1, q ** 1.35)


def tone(dark, t):
    """One colour of the ground, lit as the plain is now."""
    return mix(dark, mix(LIT, WARM, warm(t)), light(t) * .86)


# ------------------------------------------------------------------------------------------------ the ground
def sky(a, t):
    k, w = light(t), warm(t)
    blink = (.62, .5, .36, .2)[min(3, int((t - HIT[0]) * 12 + .01))] if 0 <= t - HIT[0] < .33 else 0.      # the flash itself: the whole sky a step paler for four drawings
    for y, c0, c1, c2 in SKY:
        a[y:] = mix(mix(c0, mix(c1, c2, w), k), (250, 242, 220), blink)
    for x0, x1, h, sd in ((-60, 420, 34, 1), (700, 1160, 30, 2), (250, 820, 14, 3)):                                                                  # low far hills either side, barely there
        r = np.random.default_rng([6, sd])
        u = np.linspace(0, 1, 30)
        up = (np.sin(np.pi * u) ** .7) * h * (.8 + .2 * np.convolve(r.uniform(-1, 1, 30), np.ones(4) / 2, 'same'))
        B.poly(a, np.r_[np.stack([x0 + u * (x1 - x0), HORIZON - up], 1), [(x1, HORIZON + 5), (x0, HORIZON + 5)]], mix(mix((176, 134, 122), mix((212, 202, 192), (190, 148, 130), w), k), (250, 242, 220), blink), 0)
    r = np.random.default_rng(5)
    for y, x0, x1, h in ((215, 380, 1180, 16), (480, -120, 560, 15), (760, 610, 1200, 11), (965, -80, 400, 9), (1105, 300, 1180, 7)):      # long thin cloud
        u = np.linspace(0, 1, 25)
        up = np.convolve(r.uniform(.3, 1., 25), np.ones(3) / 3, 'same') * np.sin(np.pi * u) ** .6 * h
        i = [j for j, s in enumerate(SKY) if s[0] <= y][-1]
        c0, c1, c2 = SKY[min(i + 1, 6)][1:]
        B.poly(a, np.r_[np.stack([x0 + u * (x1 - x0), y - up], 1), np.stack([x0 + u * (x1 - x0), y + up * .4], 1)[::-1]], mix(mix(c0, mix(c1, c2, w), k), (250, 242, 220), blink), 0)


@functools.lru_cache(None)
def plain():
    """What lies on it: patches, cracks, stones, scrub; all in metres, far to near."""
    r = np.random.default_rng(77)
    patch = []
    for i in range(150):
        z = 5.2 * (260 ** (i / 150.)) + r.uniform(0, 1)
        x = r.uniform(-.48, .48) * (3 + z * .85)
        th = np.linspace(0, 2 * np.pi, 16, endpoint=False)
        w, l = r.uniform(.3, 1.3) * (.6 + z * .07), r.uniform(.15, .5) * (.5 + z * .13)
        k = 1 + .2 * np.sin(3 * th + i) + .1 * np.sin(5 * th + 2 * i)
        patch.append((z, np.stack([x + w * k * np.cos(th), 0 * th, z + l * k * np.sin(th)], 1), int(r.integers(3))))
    scrub = []
    for z, x, s in ((8.4, -2.05, 1.05), (10.5, 1.75, .8), (13.8, -.75, .62), (17., 3.9, 1.2), (19.5, -4.6, 1.1)):
        scrub.append([z, x, s])
    for i in range(300):
        z = 12 * (42 ** r.uniform(0, 1) ** .8)
        x = r.uniform(-.5, .5) * (1.5 + z * .8)
        if all(abs(x - q[1]) > .5 * (s0 := q[2]) + .5 or abs(z - q[0]) > 1.6 for q in scrub):
            scrub.append([z, x, r.uniform(.3, 1.1) ** 1.3])
    stones = []
    for i in range(300):
        z = 5 * (22 ** r.uniform(0, 1))
        stones.append((z, r.uniform(-.48, .48) * (1 + z * .8), r.uniform(.035, .12) ** 1.15 * 1.3 * (1 + z * .012), int(r.integers(len(B.CHUNK)))))
    return patch, sorted([(z, x, s, int(1e6 * r.random())) for z, x, s in scrub], reverse=True), sorted(stones, reverse=True)


@functools.lru_cache(None)
def bush(seed):
    """A dry thorn bush, 1 wide and about .7 high: (its mass, its twigs)."""
    r = np.random.default_rng([13, seed])
    tall, n = r.uniform(.42, .62), int(r.integers(5, 8))
    x = np.linspace(-.34, .34, n) + r.uniform(-.06, .06, n)
    up = tall * (.62 - 1.9 * x ** 2) * r.uniform(.55, 1.05, n)
    mass = [(B.LUMP[int(r.integers(len(B.LUMP)))], x[i], up[i] * .72, r.uniform(.13, .2), up[i] * .62 + .05) for i in range(n)]
    twig = []                                                               # every twig starts in the sand, along the whole foot, and fans out
    for i in range(34):
        x0 = r.uniform(-.34, .34)
        g, far = np.pi / 2 - x0 * 2. + r.uniform(-.22, .22), tall * r.uniform(.8, 1.3) * (1 - .9 * x0 ** 2)
        p = np.array([x0, 0.])
        line = [p]
        for k in range(3):
            p = p + np.array([np.cos(g), np.sin(g)]) * far / 3
            g += r.uniform(-.24, .24)
            line.append(p)
        twig.append(np.array(line))
    return mass, twig, tall


def ground(a, t):
    edge, r = front(t), np.random.default_rng(3)
    a[int(HORIZON):] = SAND
    Y = lambda z: HORIZON + EYE * LENS / z                                  # noqa: E731
    patch, scrub, stones = plain()

    def cover(c0, c1, far):
        for z, p, k in patch:
            if z < far:
                B.poly(a, VIEW.xy(p), (c0, c1, c1)[k], 0)
    cover((88, 74, 80), (106, 90, 92), 1e9)
    if edge < FAR * .97:                                                    # the lit ground, from the fire to its edge: a hard, uneven edge with long fingers
        y = float(Y(max(edge, 2.)))
        x = np.linspace(-20, 1100, 57)
        from scipy.interpolate import CubicSpline
        rough = CubicSpline(np.linspace(-20, 1100, 20), r.uniform(-1, 1, 20))(x) * min(34., (y - HORIZON) * .16)
        lit = np.zeros(a.shape[:2], np.uint8)
        import cv2
        cv2.fillPoly(lit, [B._i(np.r_[np.stack([x, y + rough], 1), [(1100, HORIZON), (-20, HORIZON)]])], 255, cv2.LINE_8, B.SH)
        b = a.copy()
        b[int(HORIZON):] = tone(SAND, t)
        keep, a0 = lit > 0, a.copy()
        a[:] = b
        cover(tone((88, 74, 80), t), tone((106, 90, 92), t), 1e9)
        a[~keep] = a0[~keep]
    B.poly(a, [(-20, HORIZON), (1100, HORIZON)], None, B.LINE, mix((88, 72, 82), (150, 118, 108), light(t)), False)
    foot = np.array([X0, FAR])
    up = climb(t)[0] if t > HIT[0] else 0.                                   # how high the fire is: the higher, the shorter the shadows
    wall = dust(t)
    for z, x, s, k in stones:
        if z > wall:
            continue
        on = z > edge
        X, Yy, px = VIEW.at((x, 0, z))
        if on:
            v = np.array([x, z]) - foot
            v = v / np.hypot(*v) * s * min(9., 900. / max(up, 60.))
            p = np.array([(x - s, 0, z), (x + s, 0, z), (x + s * .7 + v[0], 0, max(z + v[1], min(edge, z), 2.)), (x - s * .7 + v[0], 0, max(z + v[1], min(edge, z), 2.))])
            B.poly(a, VIEW.xy(p), shadow(t), 0)
        c = mix(tone((120, 104, 102), t), (104, 86, 80), .42) if on else (78, 66, 74)
        B.poly(a, B.CHUNK[k] * (s * px, s * .62 * px) + (X, Yy - s * .3 * px), c, 1 if px * s > 4 else 0)
    for z, x, s, k in scrub:
        if z > wall:
            continue
        on = z > edge
        mass, twig, tall = bush(k)
        X, Yy, px = VIEW.at((x, 0, z))
        # the wind of the blast goes over it as the dust comes near
        lean = .5 * ease((120. * z / 20. - wall) / (90. * z / 20.)) * (1 + .25 * np.sin(t * 23 + k)) * np.sign(x + .01)
        put = lambda p, g=1.: np.stack([X + (p[:, 0] * g + lean * np.maximum(p[:, 1], 0) ** 1.4) * s * px, Yy - p[:, 1] * g * (1 - .3 * abs(lean)) * s * px], 1)      # noqa: E731
        mound = lambda g, dy=0.: [(u, X + (mx * g + lean * my ** 1.4) * s * px, Yy - (my * g - dy) * (1 - .3 * abs(lean)) * s * px, rx * g * s * px, ry * g * s * px) for u, mx, my, rx, ry in mass]      # noqa: E731
        if on:
            v = np.array([x, z]) - foot
            v = v / np.hypot(*v) * s * tall * min(7., 1300. / max(up, 60.))
            m = np.array([(-.47, 0), (-.44, .5), (-.3, .8), (-.1, .92), (.06, 1.), (.24, .84), (.42, .55), (.47, 0)]) * (1, 1 if k % 2 else .9)
            q = np.stack([x + m[:, 0] * s + v[0] * m[:, 1], 0 * m[:, 0], np.maximum(z + v[1] * m[:, 1], max(min(edge, z), 2.))], 1)
            B.poly(a, VIEW.xy(q), shadow(t), 0)
        fine = px * s > 26
        ln = B.INK if on else (40, 36, 44)
        k_on = light(t) if on else 0.
        bright = mix(BUSH, mix(RIM, ORANGE, warm(t) * .6), .35 + .65 * k_on) if on else BUSH
        body = mix(BUSH, (116, 98, 78), k_on)
        w = B.LINE if fine else 1
        for g in twig if fine else ():                                        # the tips that stand clear of it, lit
            B.poly(a, put(g, 1.06), None, 1, mix(BUSH, RIM, k_on * .7) if on else ln, False)
        x0, x1, y1 = int(max(0, X - 1.2 * s * px)), int(min(a.shape[1], X + 1.2 * s * px + 2)), int(round(Yy - .03 * s * px))
        under = a[y1:, x0:x1].copy()                                          # it stands ON the sand: nothing of it goes below its foot
        if on:                                                                # the blast is behind it: only its top edge is bright, all that faces us is dark, right down to the sand
            B.heap(a, mound(1.), bright, w)
            B.heap(a, mound(1., .07), body, 0.)
            B.heap(a, [(u, X + mx * .8 * s * px, Yy - .02 * s * px, rx * 1.25 * s * px, .16 * s * px) for u, mx, my, rx, ry in mass], body, 0.)
        else:
            B.heap(a, mound(1.), BUSH, w if fine else 0.)
        if x1 > x0:                                                           # its foot: rounded towards us, with a few uneven tufts, never a ruled line
            u = (np.arange(x0, x1) - X) / (s * px)
            foot_y = Yy + s * px * (.055 * np.sqrt(np.clip(1 - (u / .5) ** 2, 0, 1)) + .014 * np.sin(u * 31 + k) + .01 * np.sin(u * 67 + 2 * k) - .02)
            bare = np.arange(y1, a.shape[0])[:, None] > foot_y[None]
            a[y1:, x0:x1][bare] = under[bare]
        for g in (twig[::2] if fine else ()):
            B.poly(a, put(g * (1, .9)), None, 1, mix(BUSH, (20, 18, 22), .6), False)


def shadow(t):
    return mix((58, 50, 62), (176, 146, 128), .25 + .6 * light(t))


# ------------------------------------------------------------------------------------------------ the fire
def climb(t):
    """(how high the cap's middle is, half its width, half its height, half the neck's width), metres."""
    q = max(0., t - HIT[0])
    return 70 + 1010 * (1 - np.exp(-q / 2.9)) , 95 + 330 * (1 - np.exp(-q / 1.7)), 90 + 205 * (1 - np.exp(-q / 1.9)), 50 + 62 * (1 - np.exp(-q / 1.5))


@functools.lru_cache(None)
def lumps():
    r = np.random.default_rng(64)
    n = 130
    th, d = r.uniform(0, 2 * np.pi, n), np.sqrt(r.uniform(.03, 1, n))
    return dict(n=n, x=np.cos(th) * d, y=np.sin(th) * d, d=d, lobe=np.arange(n) % 9, s=r.uniform(.2, .34, n), sh=r.integers(0, len(B.LUMP), n), rot=r.uniform(0, 6.3, n), off=r.uniform(-1, 1, n), spin=r.uniform(-.2, .2, n))


LOBES = ((-.5, .1, .56, .92), (.48, .2, .6, 1.02), (0., -.2, .62, .62))        # the cap: a round lobe on the left, a taller one on the right, a saddle between: middle across and up, half its width and height (shares of the cap's)


def fire(a, t):
    """Sam's own photo (2 Jan): a cauliflower cap in two lobes, ragged streaks hanging under it that draw in to a neck, a white-hot fire at its foot, low dust either side. White all through at first; then its folds
    warm to amber and cool to a soft grey, while the crowns and the foot stay white."""
    q = t - HIT[0]
    if q < 0:
        return
    H, R, V, N = climb(t)
    L = lumps()
    cx, cy = VIEW.cx + X0 * UP, HORIZON
    step = round(q * 6) / 6
    way = lambda *c: tuple(int(round(np.interp(step, [0, .7, 1.8, 3.6, 6.], [k[m] for k in c]))) for m in range(3))      # noqa: E731
    deep = way(WHITE, (250, 226, 170), (238, 180, 106), (196, 148, 122), (150, 128, 130))
    fold = way(WHITE, (252, 238, 204), (248, 212, 146), (226, 188, 152), (192, 168, 158))
    pale = way(WHITE, WHITE, (252, 238, 204), (246, 228, 196), (232, 214, 190))
    turn = .1 * q

    def part(take, grow, dx=0., dy=0., size=1.):
        out = []
        for i in range(L['n']):
            if take is not None and i % 11 not in take:
                continue
            k = 0 if L['lobe'][i] < 4 else 1 if L['lobe'][i] < 8 else 2
            mx, my, w, h = LOBES[k]
            g = (turn, -turn, 0.)[k]
            x, y = L['x'][i] * np.cos(g) - L['y'][i] * np.sin(g), L['x'][i] * np.sin(g) + L['y'][i] * np.cos(g)
            sz = R * .6 * L['s'][i] * size * (1.12 - .3 * L['d'][i])
            out.append((B._turn(B.LUMP[L['sh'][i]], L['rot'][i] + q * L['spin'][i]), cx + (mx + (x * grow + dx) * w) * R * UP, cy - (H + (my + (y * grow + dy) * h) * V) * UP, sz * UP, sz * .95 * UP))
        return out
    # the streaks: torn strips from the cap's underside, drawing in towards the neck, longer in the middle
    def streaks(n, seed, c, wide, long):
        r = np.random.default_rng([9, seed])
        for i in range(n):
            u = (i + r.uniform(.1, .9)) / n * 2 - 1
            x0, x1 = u * R * wide, u * R * wide * r.uniform(.36, .56) + r.uniform(-8, 8)
            top, low = H - V * .3, H - V * .3 - (H * long) * r.uniform(.6, 1.) * (1 - .45 * abs(u)) * min(1., q / 1.5)
            w = R * wide / n * r.uniform(1.1, 2.)
            v = np.linspace(0, 1, 7)
            mid = x0 + (x1 - x0) * v ** .8
            half = w * (1 - v) ** .7 * (1 + r.uniform(-.25, .25, 7))
            z = top + (low - top) * v
            B.poly(a, np.r_[np.stack([cx + (mid - half) * UP, cy - z * UP], 1), np.stack([cx + (mid + half) * UP, cy - z * UP], 1)[::-1]], c, 1)
    neck = []
    for i in range(26):
        v = i / 25.
        w = N * (.62 + .8 * (1 - v) ** 2.2 + .3 * v ** 2)
        neck.append((i, v, w))
    col = lambda take, c, g: cloud(a, [(B._turn(B.LUMP[L['sh'][i]], L['rot'][i] + q * .4), cx + L['off'][i] * w * .5 * UP, cy - ((v + .25 * q / 25) * (H - V * .3)) * UP, w * .62 * g * UP, w * .7 * g * UP) for i, v, w in neck if i % take == 0], c)      # noqa: E731
    reach = 90 + 330 * (1 - np.exp(-q / 1.2))

    def foot(n, c, wide, tall, seed):
        r = np.random.default_rng([10, seed])
        out = []
        for i in range(n):
            u = (i + .5) / n * 2 - 1
            z = tall * (1 - abs(u) ** 1.3) * r.uniform(.3, 1.)
            e = tall * r.uniform(.3, .5) * (1.15 - .6 * abs(u)) * min(1., .5 + q)
            out.append((B._turn(B.LUMP[int(r.integers(len(B.LUMP)))], r.uniform(0, 6.3) + q * .3 * np.sign(u)), cx + u * wide * UP, cy - z * .7 * UP, e * 1.15 * UP, e * UP))
        cloud(a, out, c)
    if q > .5:
        streaks(15, 1, deep, .84, .62)
        streaks(12, 2, fold, .68, .7)
    col(1, fold, 1.15)
    col(1, pale, .9)
    if q > .5:
        streaks(13, 4, fold, .8, .46)
        streaks(9, 3, pale, .62, .6)
    foot(26, deep, reach, 78, 1)
    foot(18, pale, reach * .62, 120, 2)
    foot(12, WHITE, reach * .44, 165, 3)                                         # the fire at its foot stays white
    col(2, WHITE, .62)
    cloud(a, part(None, 1.) , deep)                                             # the cap, its folds one over another
    for take, c, g, dx, dy, z in (((0, 1, 2), fold, 1., 0, 0, 1.), ((3, 4), pale, .92, -.02, .03, .98), ((5,), deep, .8, 0, -.1, .8), ((6, 7), fold, .84, .05, -.02, .95), ((8, 9), pale, .8, 0, .08, .95), ((10, 2), WHITE, .78, -.06, .2, 1.05), ((4, 7), WHITE, .6, .08, .26, .9), ((1,), pale, .55, .05, -.12, .8)):
        for k in take:                                                          # each a small cloud of its own, with its own line
            cloud(a, part((k,), g, dx, dy, z), c)


PARTS = [   # the installation, in dots round where the bomb lands (x, then up), bigger than life so a phone shows it: [name, its middle, outline, 0 dark or 1 a shade lighter]
    ('tower', -236, [(-246, 0), (-240, 44), (-250, 44), (-250, 62), (-254, 62), (-236, 72), (-218, 62), (-222, 62), (-222, 44), (-232, 44), (-226, 0)], 0),
    ('hall', -168, [(-210, 0), (-210, 27), (-196, 35), (-182, 27), (-168, 35), (-154, 27), (-140, 35), (-126, 27), (-126, 0)], 1),
    ('block', -98, [(-122, 0), (-122, 48), (-106, 48), (-106, 56), (-84, 56), (-84, 48), (-76, 48), (-76, 0)], 0),
    ('dome', -18, [(-74, 0), (-74, 50)] + [(-18 + 54 * np.cos(q), 50 + 50 * np.sin(q)) for q in np.linspace(np.pi, 0, 19)] + [(38, 50), (38, 0)], 0),
    ('stack', 58, [(50, 0), (53, 148), (51, 148), (51, 154), (65, 154), (65, 148), (63, 148), (66, 0)], 1),
    ('annex', 96, [(40, 0), (40, 34), (72, 34), (72, 42), (140, 42), (140, 0)], 1),
    ('small dome', 172, [(140, 0), (140, 26)] + [(168 + 27 * np.cos(q), 26 + 26 * np.sin(q)) for q in np.linspace(np.pi, 0, 15)] + [(196, 26), (196, 0)], 0),
    ('radar', 228, [(221, 0), (225, 66), (203, 66), (197, 77), (203, 90), (253, 90), (259, 77), (253, 66), (231, 66), (235, 0)], 0)]
DARK, DARK2 = (40, 36, 48), (62, 54, 66)
LAMPS = ((-236, 53, 4), (-98, 30, 4), (58, 145, 4), (110, 24, 3), (122, 24, 3))


def installation(a, t):
    """A shadowy site on the horizon, our own design: a big dome and a small one, halls, a stack, a watchtower, a radar mast, a fence. Before the flash: near-silhouette on the first light, a few small lamps. At the flash:
    a black cut-out. Then the fire runs out through it from the middle: each part is thrown outwards, breaks and is gone; nothing of it is seen whole again."""
    q = t - HIT[0]
    cx, cy = VIEW.cx + X0 * UP, HORIZON + 1
    if q > .95:
        return
    black = q >= 0
    gone = lambda x: .2 + .42 * abs(x) / 240.                                  # when the fire reaches it   # noqa: E731
    fence = [x for x in range(-330, 331, 15) if q < gone(x)]
    for x in fence:
        B.poly(a, [(cx + x, cy), (cx + x, cy - 13)], None, 1, (20, 18, 24) if black else DARK2, False)
    for u in (6, 12):
        for sg in (-1, 1):
            near = [x for x in fence if x * sg >= 0]
            if near:
                B.poly(a, [(cx + min(near), cy - u), (cx + max(near), cy - u)], None, 1, (20, 18, 24) if black else DARK2, False)
    for name, mid, pts, tone_ in PARTS:
        p, late = np.array(pts, float), q - gone(mid)
        c = (22, 20, 26) if black else (DARK, DARK2)[tone_]
        if late <= 0:
            B.poly(a, np.stack([cx + p[:, 0], cy - p[:, 1]], 1), c, 0 if black else 1, (26, 24, 32))
            if name == 'dome' and not black:                                     # its seam and its door, so it is a building and not a hill
                B.poly(a, [(cx - 74, cy - 50), (cx + 38, cy - 50)], None, 1, (84, 72, 82), False)
                B.poly(a, [(cx - 26, cy), (cx - 26, cy - 20), (cx - 10, cy - 20), (cx - 10, cy)], (26, 24, 32), 0)
            continue
        if late < .32:                                                          # blown out and broken: its two halves turn and shrink
            sg, k = np.sign(mid) or 1, 1 - late / .32
            for half in (-1, 1):
                w = p[(p[:, 0] - mid) * half >= -2]
                if len(w) < 3:
                    continue
                o = w.mean(0)
                g = sg * late * (3.2 + half)
                m = (w - o) @ np.array([[np.cos(g), -np.sin(g)], [np.sin(g), np.cos(g)]]) * k ** .6 * .9
                B.poly(a, np.stack([cx + o[0] + sg * late * 190 + m[:, 0], cy - o[1] - late * (90 + 60 * half) - m[:, 1]], 1), c, 0)
    if not black:
        for x, u, w in LAMPS:
            B.poly(a, [(cx + x - w, cy - u - w), (cx + x + w, cy - u - w), (cx + x + w, cy - u + w), (cx + x - w, cy - u + w)], (246, 206, 118) if x != 58 else (214, 84, 62), 0)


def cloud(a, shapes, c):
    """Lumps as one shape with one line; pinholes between them filled, crumbs left out."""
    import cv2
    m = np.zeros(a.shape[:2], np.uint8)
    for u, x, y, rx, ry in shapes:
        if rx > 1.2:
            cv2.fillPoly(m, [B._i(u * (rx, ry) + (x, y))], 255, cv2.LINE_8, B.SH)
    got, tree = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    keep = []
    for g, h in zip(got, tree[0] if tree is not None else ()):
        if abs(cv2.contourArea(g)) > (700 if h[3] < 0 else 1100):
            p = g[:, 0].astype(float)
            n = min(5, len(p))
            p = sum(np.roll(p, k, 0) for k in range(-(n // 2), n // 2 + 1)) / (n // 2 * 2 + 1)      # the dots' own steps smoothed off
            keep.append(B._i(p[::2]))
    if keep:
        cv2.fillPoly(a, keep, c, cv2.LINE_AA, B.SH)
        for p in keep:
            B.poly(a, p / (1 << B.SH), None, B.LINE)


def flash(a, t):
    """The first two drawings: a hard white dome on the horizon with a second, cream one round it. Shapes, not a white page."""
    q = t - HIT[0]
    if not 0 <= q < .24:
        return
    k = (1.25, 2., 1.2)[min(2, int(q * 12 + .01))]
    for c, r in (((244, 232, 200), 520.), ((250, 242, 220), 380.), ((255, 254, 248), 250.)):
        th = np.linspace(0, np.pi, 40)
        j = 1 + .035 * np.sin(7 * th + r) + .02 * np.sin(13 * th)
        B.poly(a, np.stack([VIEW.cx + X0 * UP + r * k * 1.25 * j * np.cos(th), HORIZON - r * k * .92 * j * np.sin(th)], 1), c, 0)


def wall(a, t):
    """The dust: a low wall of lumps from side to side, coming on; its ragged feet run ahead of it."""
    z = dust(t)
    if z > FAR:
        return
    r = np.random.default_rng(17)
    px = LENS / z
    Y = HORIZON + EYE * px
    k, w = light(t), warm(t)
    wide = 90 + 1500 * ease((t - HIT[0] - .7) / 2.2)                            # dots either side of the fire's foot: it spreads, then is from side to side
    cx = VIEW.cx + X0 * UP
    for row, (c, up, big) in enumerate((((196, 176, 152), 1., 1.), ((170, 146, 126), .66, .9), ((212, 192, 164), .34, .75))):
        n = 46
        tall = np.interp(z, [48, 200, FAR], [5., 11., 46.]) * up * px
        out = []
        for i in range(n):
            u = (i + r.uniform(0, 1)) / n * 2 - 1
            x = 540 + u * 680
            size, rise, spin, lump, th = r.uniform(.3, .62), r.uniform(.05, .62), r.uniform(-.7, .7), int(r.integers(len(B.LUMP))), r.uniform(0, 6.3)
            g = float(np.clip((wide - abs(x - cx)) / 160., 0, 1))
            s = tall * big * size * g
            out.append((B._turn(B.LUMP[lump], th + t * spin), x + 8 * np.sin(t * 2 + i), Y - tall * rise * g * (1.1 - .35 * abs(u)) - s * .3, s * 1.15, s))
        for i in range(60):                                                    # its foot, closed from end to end
            x = 540 + ((i + .5) / 60 * 2 - 1) * 680
            g = float(np.clip((wide - abs(x - cx)) / 160., 0, 1))
            s = tall * .3 * r.uniform(.75, 1.2) * g + 7 * (g > 0)
            out.append((B.LUMP[i % len(B.LUMP)], x, Y - s * .55, max(s, 12.5 * g) * 1.1, s * .55))
        B.heap(a, out, mix(mix(c, (96, 82, 88), .55), c, k), B.LINE)


def plan(hit=1.5):
    HIT[0] = hit


def paint(img, t, view=None):
    from PIL import Image
    a = np.zeros((1920, 1080, 3), np.uint8)
    sky(a, t)
    if t - HIT[0] < 0 or t - HIT[0] >= .24:
        installation(a, t)                                                   # the fire swallows it
    fire(a, t)
    flash(a, t)
    if 0 <= t - HIT[0] < .24:
        installation(a, t)                                                   # for the flash itself it is a black cut-out
    ground(a, t)
    wall(a, t)
    im = Image.fromarray(a)
    img.paste(im if img.size == im.size else im.resize(img.size, Image.LANCZOS))
    return img


# ------------------------------------------------------------------------------------------------ the word for places.py
from places_parts import kind    # noqa: E402


@kind('moab desert', params={'start': 'n'}, defaults={'start': None}, band=True)
def moab(p, img, cam, a, t):
    """The desert and the bomb in one line: the whole picture at the shot's own second."""
    from places_telaviv import zoomed
    cam = getattr(cam, 'cam', cam)
    zoomed(img, t - (START['desert'] if a['start'] is None else a['start']), (cam.z, cam.cx, cam.cy), paint)


if __name__ == '__main__':
    import practice
    practice.strip(sys.argv[1], paint, [float(v) for v in sys.argv[2:]] or (1., 1.55, 2., 2.6, 4., 7.3))
