"""MAP  The Iranian desert at first light and the MOAB (This Again..., shot 3, 2 Jan 2027). Flat shapes, one line, no glow and no gradient: the light is hard-edged shapes that run over the ground. Nobody in it.
A flat plain, the sun not yet up, scrub and stones; stillness; one flash far off; a white fireball climbs like a nuclear one and lights the plain; then its dust comes.

  START['desert'] .......... when the shot begins on the film's clock; the shot's own seconds count from there
  HIT ...................... when the bomb lands, the shot's own seconds (1.5); plan(hit) moves it, and all that follows moves with it
  light(t) ................. how lit the plain is, 0 to 1, in steps; front(t): how far off the edge of the light is (metres); dust(t): the same for the dust
  paint(img, t) ............ the whole picture at the shot's own second t; VIEW: the camera (blast.View)
  the places-file word: `moab desert` (one line: everything)
Photos: references/this-again/sources.tsv (theprint-011: the real cloud's shape, a cap on a neck over a wide skirt; its camera sees heat, so black is hot).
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
    for i in range(150):
        z = 15 * (34 ** r.uniform(0, 1) ** .8)
        x = r.uniform(-.5, .5) * (2 + z * .8)
        if all(abs(x - q[1]) > .5 * (s0 := q[2]) + .5 or abs(z - q[0]) > 1.6 for q in scrub):
            scrub.append([z, x, r.uniform(.45, 1.15)])
    stones = []
    for i in range(130):
        z = 6 * (22 ** r.uniform(0, 1))
        stones.append((z, r.uniform(-.48, .48) * (1 + z * .8), r.uniform(.05, .15) * (1 + z * .012), int(r.integers(len(B.CHUNK)))))
    return patch, sorted([(z, x, s, int(1e6 * r.random())) for z, x, s in scrub], reverse=True), sorted(stones, reverse=True)


@functools.lru_cache(None)
def bush(seed):
    """A dry thorn bush, 1 wide and about .7 high: (its mass, its twigs)."""
    r = np.random.default_rng([13, seed])
    tall, n = r.uniform(.42, .62), int(r.integers(5, 8))
    x = np.linspace(-.34, .34, n) + r.uniform(-.06, .06, n)
    up = tall * (.62 - 1.9 * x ** 2) * r.uniform(.55, 1.05, n)
    mass = [(B.LUMP[int(r.integers(len(B.LUMP)))], x[i], up[i] * .72, r.uniform(.13, .2), up[i] * .62 + .05) for i in range(n)]
    twig = []
    for i in range(30):
        g = r.uniform(.06, .94) * np.pi
        p = np.array([-.2 * np.cos(g) * -1 * r.uniform(0, 1), .03])
        line, far = [p], r.uniform(.3, .46)
        for k in range(3):
            g += r.uniform(-.25, .25)
            p = p + np.array([np.cos(g) * .66, np.sin(g) * .9 * tall / .5]) * far * .62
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
            p = np.array([(x - s, 0, z), (x + s, 0, z), (x + s * .7 + v[0], 0, max(z + v[1], 2.)), (x - s * .7 + v[0], 0, max(z + v[1], 2.))])
            B.poly(a, VIEW.xy(p), shadow(t), 0)
        c = tone((120, 104, 102), t) if on else (78, 66, 74)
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
            m = np.array([(-.46, 0), (-.4, .5), (-.24, .78), (-.08, .92), (.06, 1.), (.2, .8), (.36, .6), (.46, 0)]) * (1, 1 if k % 2 else .9)
            q = np.stack([x + m[:, 0] * s + v[0] * m[:, 1], 0 * m[:, 0], np.maximum(z + v[1] * m[:, 1], 2.)], 1)
            B.poly(a, VIEW.xy(q), shadow(t), 0)
        fine = px * s > 26
        ln = B.INK if on else (40, 36, 44)
        edge_c = mix(BUSH, mix(RIM, ORANGE, warm(t) * .6), .35 + .65 * light(t)) if on else BUSH
        for g in twig if fine else ():
            B.poly(a, put(g, 1.12), None, 1, mix(BUSH, RIM, light(t) * .7) if on else ln, False)
        w = B.LINE if fine else 1
        if on:                                                                # lit from behind: a hard bright edge, its near side dark
            B.heap(a, mound(1.), edge_c, w)
            B.heap(a, mound(.9, .05), mix(BUSH, (128, 104, 82), light(t)), 0.)
        else:
            B.heap(a, mound(1.), BUSH, w if fine else 0.)
        for g in (twig[::2] if fine else ()):
            B.poly(a, put(g * .85), None, 1, mix(BUSH, (20, 18, 22), .6), False)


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
    n = 46
    return dict(n=n, ph=(np.arange(n) + r.uniform(-.3, .3, n)) / n, rad=r.uniform(.8, 1.2, n), sh=r.integers(0, len(B.LUMP), n), rot=r.uniform(0, 6.3, n), off=r.uniform(-1, 1, n))


def fire(a, t):
    """A cap that rolls over on itself, a neck that feeds it, a skirt along the ground. Each colour is one flat cloud inside the last: ash, orange, yellow, cream, white. It is white longest in the middle."""
    q = t - HIT[0]
    if q < 0:
        return
    H, R, V, N = climb(t)
    L = lumps()
    cx, cy = VIEW.cx + X0 * UP, HORIZON
    heat = lambda a0, a1, lo=0.: float(np.interp(q, [a0, a1], [1., lo]))      # noqa: E731
    # how much of the cloud each colour fills: all of it white at first
    skins = [(ASH[0], 1.1 * ease((q - 1.6) / 2.2)), (ASH[1], 1.03 * ease((q - 2.4) / 2.4)), (ORANGE, 1.02 * ease((q - .5) / 1.)), (YELLOW, .93 * ease((q - .25) / .7) * heat(4., 7., .86)), (CREAM, heat(1.2, 6., .76)), (WHITE, heat(.3, 6., .58))]
    roll = .17 * q + .25 * (1 - np.exp(-q))
    wide = R * 1.0
    for c, k in skins:
        if k <= .05:
            continue
        out = []
        lives = np.random.default_rng([8, int(c[1]), int(c[2])])
        last = {WHITE: (2.6, 9.5), CREAM: (3.6, 11.), YELLOW: (5., 13.)}.get(c, (90., 99.))      # where the fire cools it cools in patches, not in rings
        stay = np.clip((lives.uniform(*last, 90) - q) / 1.1, 0, 1) ** .6 * lives.uniform(.9, 1.1, 90)
        kk = .45 + .55 * k                                                     # the inner colours fill the cloud; they don't shrink to its middle
        foot = 1. if c in (WHITE, CREAM) else 1.15
        # the skirt: low lumps running out along the ground
        reach = (120 + 520 * (1 - np.exp(-q / 1.1))) * (k if c not in (WHITE, CREAM) else k * heat(.6, 3.5, .3))
        for i in range(24):
            u = (i + .5) / 24 * 2 - 1
            s = (46 + 24 * L['rad'][i]) * (1 - .55 * abs(u)) * min(1., .35 + q) * foot * k
            out.append((B._turn(B.LUMP[L['sh'][i]], L['rot'][i] + np.sign(u) * q * .5), cx + u * reach * UP, cy - s * .35 * UP, s * 1.25 * UP * stay[i], s * .8 * UP * stay[i]))
        # the neck: lumps that climb it
        n = 20
        for i in range(n):
            v = (i / n + q * .22 + L['off'][i] * .02) % 1.
            w = N * (1.15 - .7 * np.sin(np.pi * min(1, v * 1.15)) * .6) * k ** 1.3
            s = w * .78 * L['rad'][i]
            out.append((B._turn(B.LUMP[L['sh'][i + 8]], L['rot'][i] + q * .6), cx + (L['off'][i + 5] * w * .6) * UP, cy - v * H * UP, s * UP * stay[i + 24] ** .5, s * 1.15 * UP * stay[i + 24] ** .5))
        # the cap: a ring seen from the side, turning over: up the middle, out at the top, down the sides, in underneath
        for sg in (-1, 1):
            for i in range(L['n'] // 2):
                j = i * 2 + (sg > 0)
                g = 2 * np.pi * ((L['ph'][j] + roll) % 1.)
                px, pz = wide * (.5 + .44 * np.sin(g) * 1.), V * .55 * np.cos(g) * (1. if np.cos(g) > 0 else .8)
                s = (.36 * V + 22) * L['rad'][j] * (1.12 if np.cos(g) > 0 else .9)
                out.append((B._turn(B.LUMP[L['sh'][j]], L['rot'][j] + sg * g), cx + sg * px * kk * UP, cy - (H + pz * kk) * UP, s * k * UP * stay[j + 32], s * k * UP * stay[j + 32]))
        for i in range(9):                                                     # its crown and its middle
            u = (i - 4) / 4.
            s = V * (.62 - .22 * abs(u)) * L['rad'][i + 30] ** .5
            out.append((B._turn(B.LUMP[L['sh'][i + 30]], L['rot'][i + 30] + q * .15), cx + u * wide * .6 * kk * UP, cy - (H + V * (.42 - .3 * u * u) * kk) * UP, s * k * UP * stay[i + 79], s * k * UP * stay[i + 79]))
        cloud(a, out, c)
        if c == WHITE and q > .5:                                              # its folds, turning with it: flat cream crescents
            for i in range(11):
                sg, j = (-1, 1)[i % 2], i * 4 % L['n']
                g = 2 * np.pi * ((L['ph'][j] + roll) % 1.)
                s = (.3 * V + 10) * L['rad'][j] * .8 * stay[j + 32] * min(1., q - .5)
                x, y = cx + sg * wide * (.36 + .3 * np.sin(g)) * kk * UP, cy - (H + V * (.1 + .34 * np.cos(g)) * kk) * UP
                u = B._turn(B.LUMP[L['sh'][j]], L['rot'][j] + sg * g)
                if s * UP > 9:
                    B.poly(a, u * s * UP + (x, y), CREAM, 0)
                    B.poly(a, u * s * .96 * UP + (x - s * .13 * UP, y - s * .2 * UP), WHITE, 0)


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
        tall = np.interp(z, [48, 200, FAR], [6.5, 17., 70.]) * up * px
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
            out.append((B.LUMP[i % len(B.LUMP)], x, Y - s * .55, max(s, 17. * g) * 1.1, s * .8))
        B.heap(a, out, mix(mix(c, (96, 82, 88), .55), c, k), B.LINE)


def plan(hit=1.5):
    HIT[0] = hit


def paint(img, t, view=None):
    from PIL import Image
    a = np.zeros((1920, 1080, 3), np.uint8)
    sky(a, t)
    fire(a, t)
    flash(a, t)
    ground(a, t)
    wall(a, t)
    im = Image.fromarray(a)
    img.paste(im if img.size == im.size else im.resize(img.size, Image.LANCZOS))
    return img


# ------------------------------------------------------------------------------------------------ the word for places.py
from places_parts import kind    # noqa: E402


@kind('moab desert', params={}, defaults={}, band=True)
def moab(p, img, cam, a, t):
    """The desert and the bomb in one line: the whole picture at the shot's own second."""
    paint(img, t - START['desert'])


if __name__ == '__main__':
    import practice
    practice.strip(sys.argv[1], paint, [float(v) for v in sys.argv[2:]] or (1., 1.55, 2., 2.6, 4., 7.3))
