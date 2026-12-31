"""MAP  places_auld_musk: the grounds of SpaceX in California at night, with a drone show over them (Auld Lang Syne, 31 Dec 2026; Sam: "Watching a swarm of drones spell out Happy New Year over the grounds of SpaceX in
California"); its pieces are at the foot of this file, from SPACEX on:

  spacex grounds ... `## plan`, a camera facing 0: `side 0` the way the crowd looks (the white factory, a booster standing on its black legs, hedge, palms); `side 1` what is behind them (the office block with its plain name).
                     Drawn from references/auld-musk/04 and 05. The name is in plain letters of our own, never the company's logo. `dark`: how much of the night falls on the people (film_plan.shade)
  drone show ....... 230 drones, each with its own way through the air, that swarm and spell HAPPY / NEW / YEAR: a word whole at each of `one`, `two`, `three` (seconds of the film), gold from `gold`. Flat lights, no glow

and, spare, not in the film: a hall of computers (Auld Lang Syne, "musk" group, 31 Dec 2026). Drawn from what every data hall has (tall doored cabinets in long rows, small lights, cable trays overhead, a raised
tiled floor); no maker's name or logo anywhere. Settings, so straight lines (houseline).

  server racks ..... a row of tall cabinets side by side, .6 m each (`wide` 5.4 is nine of them, 1.05 deep, 2.2 high): each a door with its units, handle and small lights; `shine` K: how strongly the row is mirrored in
                     the polished floor (0 none). `faces right` stands it along the left side of an aisle
  cable tray ....... an open ladder tray hung from the ceiling (`ceiling`: how high that is), bundles of cable lying in it (set `at X Z`: Z its height off the floor; `faces right`: it runs away from us)
  hologram projector a small round projector on the floor; `beam` H: a flat pale see-through fan of light up to H metres, hard-edged (no glow)
"""
import math

import numpy as np

from places_furniture import DT, Fr, lt, piece, tint
from setparts import dk, mix

CASE, DOOR, UNIT = (118, 130, 150), (62, 70, 90), (78, 88, 110)
LIGHTS = ((126, 226, 178), (126, 226, 178), (120, 196, 246), (120, 196, 246), (246, 196, 96))


@piece('server racks', (5.4, 1.05, 2.2), params={'shine': 'n'}, defaults={'shine': .20})
def server_racks(p, img, cam, a, t):
    F = Fr(a, p)
    c, door = a['colour'] or CASE, a['second'] or DOOR
    n = max(1, int(round(F.w / .6)))
    g, x0 = F.w / n, -F.w / 2
    b = (x0, F.w / 2, -F.d / 2, F.d / 2, 0, F.h)
    if a['shine'] > 0 and F.lens[1] < -F.d / 2 and F.lens[2] > 0:                          # mirrored in the polished floor: the same face, upside down below it
        v = -F.d / 2
        tint(img, cam, F.two([(x0, v, 0), (F.w / 2, v, 0), (F.w / 2, v, -F.h), (x0, v, -F.h)]), dk(door, .9), a['shine'])
    F.shadow(img, cam)
    F.box(b, c)
    if not F.seen(b, 'front'):
        return
    at = F.on(b, 'front')
    for i in range(n):
        s = i * g
        far = F.near(x0 + s + g / 2, -F.d / 2, 1.2)
        F.rect(at, s + .035, s + g - .035, .09, F.h - .07, door)
        rows, z0, z1 = 11, .15, F.h - .13
        h = (z1 - z0) / rows
        for k in range(rows):
            z = z0 + k * h
            kind_ = F.rnd.choice('uuuvb')                                                   # a plain unit, one with slots, or a blank plate
            if kind_ != 'b':
                F.rect(at, s + .070, s + g - .070, z + .014, z + h - .014, UNIT if kind_ == 'u' else mix(UNIT, door, .45), lw=DT * .8, line=dk(door, .72))
            if kind_ == 'v' and far < 7:
                for q in (.38, .62):
                    F.line([at(s + .11, z + h * q), at(s + g * .56, z + h * q)], dk(door, .72), .8)
            if kind_ != 'b':
                for q in range(F.rnd.choice((1, 2, 2, 3))):                                  # its small lights, on the right of it
                    u, r = s + g - .115 - q * .048, .0135
                    col = F.rnd.choice(LIGHTS)
                    F.poly([at(u - r, z + h * .5 - r), at(u + r, z + h * .5 - r), at(u + r, z + h * .5 + r), at(u - r, z + h * .5 + r)], col, None)
        F.rect(at, s + .042, s + .056, .98, 1.24, lt(c, .35), .8)                            # the door's handle
        if i:
            F.line([at(s, 0), at(s, F.h)], dk(c, .55), DT)
    F.rect(at, 0, F.w, 0, .055, dk(c, .55))


@piece('cable tray', (6., .5, .10), params={'ceiling': 'n'}, defaults={'ceiling': 3.7})
def cable_tray(p, img, cam, a, t):
    F = Fr(a, p)
    c = a['colour'] or (170, 178, 190)
    w, d = F.w / 2, F.d / 2
    for u in np.arange(-w + .6, w, 1.8):                                                    # hung from the ceiling on thin rods
        for v in (-d, d):
            F.leg((u, v, 0), (u, v, a['ceiling'] - F.z), .008, dk(c, .72), DT)
    below = F.lens[2] < 0
    F.poly([(-w, -d, 0), (w, -d, 0), (w, d, 0), (-w, d, 0)], dk(c, .70))
    for i, col in enumerate(((58, 88, 150), (206, 160, 74), (62, 66, 80), (150, 74, 70))):   # the cables, in bundles, seen between the rungs
        v = -d + .08 + i * .115
        F.poly([(-w, v, 0), (w, v, 0), (w, v + .075, 0), (-w, v + .075, 0)], col, dk(col, .6), DT * .8)
    if below:
        for u in np.arange(-w, w, .30):
            F.poly([(u, -d, 0), (u + .045, -d, 0), (u + .045, d, 0), (u, d, 0)], c, dk(c, .55), DT * .8)
    for v in ((d, -d) if F.lens[1] < 0 else (-d, d)):
        F.poly([(-w, v, 0), (w, v, 0), (w, v, F.h), (-w, v, F.h)], c)


@piece('hologram projector', (.32, .32, .06), params={'beam': 'n'}, defaults={'beam': .0})
def hologram_projector(p, img, cam, a, t):
    F = Fr(a, p)
    F.shadow(img, cam, .02, round_=True)
    c = a['colour'] or (74, 80, 96)
    F.drum(0, 0, 0, F.h * .62, F.w / 2, F.w / 2, c)
    F.drum(0, 0, F.h * .62, F.h, F.w * .38, F.w * .34, lt(c, .10), top=(178, 230, 252))
    if a['beam'] > F.h:
        s = F.lens[0], F.lens[1]
        m = math.hypot(*s) or 1.
        r = (s[1] / m, -s[0] / m)                                                          # across the line of sight, so the fan is the same width from anywhere
        q = lambda w, z: (r[0] * w, r[1] * w, z)                                            # noqa: E731
        tint(img, cam, F.two([q(-F.w * .30, F.h), q(F.w * .30, F.h), q(F.w * .84, a['beam']), q(-F.w * .84, a['beam'])]), (150, 214, 250), .34)


# ================================================================================================ SPACEX: its grounds in California, at night
import random                                                                                    # noqa: E402

from places_auld_binface import GRASS, HILL, LIT, LIT2, Pen, box                                 # noqa: E402
from places_estate import night                                                                  # noqa: E402
from places_parts import kind                                                                    # noqa: E402

NK = .46                                                                                         # how much of the daylight is gone from a wall
WALL, PAVE, HEDGE, METAL, NAVY = (232, 234, 238), (150, 154, 166), (58, 92, 66), (62, 66, 78), (40, 66, 132)

# letters as pen strokes in a box 0 to 1 across and up: for the drones and for the plain name
STROKES = dict(
    H=[[(0, 0), (0, 1)], [(1, 0), (1, 1)], [(0, .5), (1, .5)]], A=[[(0, 0), (.5, 1), (1, 0)], [(.21, .36), (.79, .36)]], P=[[(0, 0), (0, 1), (.62, 1), (.92, .90), (1, .75), (.92, .58), (.62, .48), (0, .48)]],
    Y=[[(0, 1), (.5, .48), (1, 1)], [(.5, .48), (.5, 0)]], N=[[(0, 0), (0, 1), (1, 0), (1, 1)]], E=[[(1, 1), (0, 1), (0, 0), (1, 0)], [(0, .5), (.82, .5)]], W=[[(0, 1), (.25, 0), (.5, .72), (.75, 0), (1, 1)]],
    R=[[(0, 0), (0, 1), (.62, 1), (.92, .90), (1, .75), (.92, .58), (.62, .48), (0, .48)], [(.50, .48), (1, 0)]],
    S=[[(1, .86), (.80, 1), (.20, 1), (0, .86), (0, .66), (.20, .53), (.80, .47), (1, .34), (1, .14), (.80, 0), (.20, 0), (0, .14)]], C=[[(1, .82), (.78, 1), (.22, 1), (0, .80), (0, .20), (.22, 0), (.78, 0), (1, .18)]],
    X=[[(0, 0), (1, 1)], [(0, 1), (1, 0)]])


def _letter(Y, ch, x, z, w, h, d, t, col):
    """One plain block letter, its strokes t wide, on a wall facing us at depth d."""
    for s in STROKES[ch]:
        q = [np.array((x + u * w, z + v * h)) for u, v in s]
        for i, (a, b) in enumerate(zip(q[:-1], q[1:])):
            v = (b - a) / (np.linalg.norm(b - a) + 1e-9) * t / 2
            n = np.array((-v[1], v[0]))
            a_, b_ = a - v * (i == 0), b + v * (i == len(q) - 2)                                  # square ends, round joints: no notches where two strokes meet
            Y.flat(d, [tuple(a_ + n), tuple(b_ + n), tuple(b_ - n), tuple(a_ - n)], col, None, day=False)
        for c in q[1:-1]:
            Y.flat(d, [(c[0] + t / 2 * math.cos(e), c[1] + t / 2 * math.sin(e)) for e in np.linspace(0, 2 * math.pi, 17)[:-1]], col, None, day=False)


def _palm(Y, x, d, h, seed):
    """A tall thin Californian fan palm: a trunk that leans a little, a round head of split leaves, a skirt of dead ones."""
    r = random.Random(seed)
    lean, w = r.uniform(-.05, .05) * h, .16
    c = night((128, 106, 84), NK + .12)
    Y.flat(d, [(x - w * 1.4, 0), (x + w * 1.4, 0), (x + lean + w * .8, h), (x + lean - w * .8, h)], c, day=False)
    for k in range(1, int(h / .8)):
        q = k * .8 / h
        Y.line([(x + lean * q - w, h * q, d), (x + lean * q + w, h * q + .06, d)], night((90, 74, 60), NK + .12), .6)
    top = (x + lean, h)
    Y.flat(d, [(top[0] - .42, h - .95), (top[0] - .2, h - 1.1), (top[0], h - .9), (top[0] + .22, h - 1.12), (top[0] + .42, h - .92), (top[0] + .25, h + .1), (top[0] - .25, h + .1)], night((140, 118, 84), NK + .1), INK_, .8, day=False)
    for i in sorted(range(13), key=lambda i: -abs(i - 6)):
        a = math.radians(-32 + 244 * i / 12 + r.uniform(-6, 6))
        L = 1.75 * r.uniform(.88, 1.1)
        u, n = np.array((math.cos(a), math.sin(a))), np.array((-math.sin(a), math.cos(a)))
        p = lambda k, s: tuple(np.array(top) + u * L * k + n * s - np.array((0, .42 * k * k)))    # noqa: E731,B023
        Y.flat(d, [p(0, -.05), p(.45, -.17), p(.72, -.40), p(.80, -.20), p(.94, -.24), p(.93, -.08), p(1.04, 0), p(.93, .08), p(.94, .24), p(.80, .20), p(.72, .40), p(.45, .17), p(0, .05)], HEDGE if i % 2 else dk(HEDGE, .86), INK_, .8)


def _panes(Y, d, x0, x1, z0, z1, nx, nz, seed, lit=.55):
    """A block of glazing in a white frame: some panes lit, some dark, all square."""
    r = random.Random(seed)
    f = .10
    Y.flat(d, box(x0 - f, x1 + f, z0 - f, z1 + f), dk(WALL, .84))
    gx, gz = (x1 - x0) / nx, (z1 - z0) / nz
    on = [r.random() < lit for _ in range(nz)]
    for j in range(nz):
        for i in range(nx):
            c = (LIT if (i + j) % 3 else LIT2) if on[j] and r.random() < .82 else (66, 78, 112)
            Y.flat(d, box(x0 + i * gx + .05, x0 + (i + 1) * gx - .05, z0 + j * gz + .05, z0 + (j + 1) * gz - .05), c, INK_, .7, day=False)


def _hall(Y, d, x0, x1, h, step=1.6, col=WALL, cap=.5):
    """A white steel-sided building square to us: upright seams, a parapet, a dark foot."""
    Y.flat(d, box(x0, x1, 0, h), col)
    for q in np.arange(x0 + step, x1 - .1, step):
        Y.line([(q, .5, d), (q, h - cap, d)], night(dk(col, .84), NK), .7)
    Y.flat(d, box(x0 - .15, x1 + .15, h - cap, h + .12), dk(col, .90))
    Y.flat(d, box(x0, x1, 0, .5), dk(col, .66))


def _lamp(Y, x, d, h=5.2):
    Y.flat(d, box(x - .06, x + .06, 0, h), METAL)
    Y.flat(d, box(x - .20, x + .20, 0, .30), METAL)
    Y.flat(d, [(x - .62, h), (x + .62, h), (x + .52, h + .13), (x - .52, h + .13)], METAL)
    for q in (-.36, .36):
        Y.flat(d, box(x + q - .20, x + q + .20, h - .09, h), LIT, INK_, .7, day=False)


def _hedge(Y, x0, x1, d, h, seed):
    r = random.Random(seed)
    top = [(q, h + .05 * math.sin(q * 5.1) + r.uniform(-.03, .03)) for q in np.arange(x0, x1 + .01, .22)]
    Y.flat(d, [(x0, 0)] + top + [(x1, 0)], HEDGE)
    for _ in range(int((x1 - x0) * 5)):
        q, z = r.uniform(x0 + .1, x1 - .1), r.uniform(.12, h - .12)
        Y.line([(q - .05, z, d), (q, z + .05, d), (q + .05, z, d)], night(dk(HEDGE, .72), NK), .7)


def _booster(Y, x, d):
    """A flown first stage stood up as a monument: a white tube on four black legs, its black top ring, folded fins, the name down it in plain letters."""
    w, z0, z1, top = 1.85, 3.6, 41.5, 47.5
    Y.flat(d - 4, box(x - 11, x + 11, -.02, .5), dk(PAVE, .82))
    for q in (-1.05, 0, 1.05):                                                                    # the engine bells
        Y.flat(d, [(x + q - .24, z0 + .2), (x + q + .24, z0 + .2), (x + q + .46, 2.2), (x + q - .46, 2.2)], (112, 112, 122))
    for sg in (-1, 1):                                                                           # the two far legs, then the near ones: a long strut from the foot up to the tube, a short one to its bottom
        Y.flat(d + 3, [(x + sg * 1.5, 11.), (x + sg * 1.9, 10.4), (x + sg * 5.6, .9), (x + sg * 4.8, .8)], dk(METAL, .72))
    Y.flat(d, box(x - w, x + w, z0, z1), WALL)
    Y.flat(d, box(x - w, x - w * .52, z0 + .02, z1 - .02), dk(WALL, .86), None)                    # its turned-away side: one flat strip
    Y.flat(d, box(x - w, x + w, z0, z0 + 2.6), dk(METAL, .80))
    Y.flat(d, box(x - w, x + w, z1, top), dk(METAL, .72))
    for q in (13.2, 22.8, 32.6):
        Y.line([(x - w, q, d), (x + w, q, d)], night(dk(WALL, .74), NK), .8)
    for sg in (-1, 1):
        Y.flat(d, box(x + sg * w if sg > 0 else x - w - .62, x + w + .62 if sg > 0 else x - w, z1 + .7, z1 + 3.1), (150, 146, 142))      # a grid fin, folded against the ring
        Y.flat(d - 1, [(x + sg * 1.35, 12.2), (x + sg * 2.15, 11.8), (x + sg * 9.2, 1.0), (x + sg * 8.3, .55)], METAL)
        Y.flat(d - 1, [(x + sg * 1.4, 4.3), (x + sg * 1.5, 3.5), (x + sg * 8.6, .45), (x + sg * 8.7, .95)], METAL)
        Y.flat(d - 1, box(x + sg * 8.8 - .95, x + sg * 8.8 + .95, .45, .80), dk(METAL, .8))
    for i, ch in enumerate('SPACEX'):
        _letter(Y, ch, x - .95, 35.6 - i * 3.75, 1.9, 2.5, d - .02, .50, NAVY)


INK_ = __import__('body').INK


@kind('spacex grounds', params={'side': 'n', 'dark': 'n'}, defaults={'side': 0, 'dark': .34}, plan=True, band=True)
def spacex_grounds(p, img, cam, a, t):
    """Everything on the ground, far to near."""
    Y = Pen(p, a)
    G = lambda pts, c, line=None: Y.poly([(x, 0, d) for x, d in pts], night(c, NK), line, DT, day=False)      # noqa: E731
    X = np.linspace(-230, 230, 150)
    Y.flat(260, [(-230, -5), (230, -5)] + [(x, 13 + 6 * math.sin(x / 52. + 1.1) + 2.2 * math.sin(x / 19.)) for x in X[::-1]], HILL, INK_, .8, day=False)
    r = random.Random(8)
    for _ in range(70):                                                                         # the town's far lights
        q, z = r.uniform(-120, 120), r.uniform(2.5, 9.5)
        Y.flat(255, box(q - .45, q + .45, z - .45, z + .45), LIT if r.random() < .7 else (206, 214, 232), None, day=False)
    G([(-230, -20), (230, -20), (230, 250), (-230, 250)], GRASS)
    if a['side'] < .5:                                                                          # the way they look
        G([(-230, 44), (230, 44), (230, 90), (-230, 90)], dk(PAVE, .84), INK_)
        _hall(Y, 74, -46, 12, 11.5, 2.)
        _panes(Y, 73.95, -9, 9, 2.6, 8.4, 9, 4, 3)
        _panes(Y, 73.95, -30, -14, 2.6, 8.4, 8, 4, 5, .4)
        _hall(Y, 66, -46, -17, 5.6, 1.6)
        for i in range(6):
            _panes(Y, 65.95, -27.6 + i * 1.75, -26.6 + i * 1.75, 1.3, 3.7, 1, 2, 10 + i, .7)
        _booster(Y, 20.9, 62)
        _palm(Y, -17.6, 48, 9.4, 3), _palm(Y, 9.8, 50, 8.4, 5), _palm(Y, 13.6, 47, 7.0, 6)
        _lamp(Y, -10.9, 34, 6.4)
        _hedge(Y, -60, 60, 27, 1.15, 2)
        near = 25.6
    else:                                                                                       # what is behind them
        G([(-230, 30), (230, 30), (230, 44), (-230, 44)], dk(PAVE, .84), INK_)
        _hall(Y, 48, 9, 46, 17., 2.)
        _panes(Y, 47.95, 12, 30, 3., 11., 9, 5, 7, .5)
        _hall(Y, 42, -34, 12, 11.6, 1.8)
        for i in range(9):
            _panes(Y, 41.95, -30.2 + i * 4.6, -27.0 + i * 4.6, 1.2, 3.6, 3, 2, 20 + i, .62)
        for i, ch in enumerate('SPACEX'):
            _letter(Y, ch, -6.6 + i * 2.35, 8.35, 1.6, 2.1, 41.9, .38, NAVY)
        _palm(Y, -11.2, 33, 9.8, 3), _palm(Y, 12.4, 34, 8.8, 5), _palm(Y, -7.9, 31, 7.4, 9)
        _lamp(Y, 7.3, 25, 5.6)
        _hedge(Y, -40, 40, 21, 1.05, 4)
        near = 19.8
    G([(-230, -20), (230, -20), (230, near), (-230, near)], PAVE, INK_)                          # the paved yard they stand on, in big slabs
    for d in np.arange(-2., near, 1.8):
        Y.line([(-60, 0, d), (60, 0, d)], night(dk(PAVE, .84), NK), .7)
    for q in np.arange(-41.4, 42, 1.8):
        Y.line([(q, 0, max(.3, Y.cd + .4)), (q, 0, near)], night(dk(PAVE, .84), NK), .7)


# ------------------------------------------------------------------------------------------------ the drones
def _show(gap=1.18):
    """Every drone's place in the words: [(which word, x, z)] in metres from the middle of the picture they make, a drone every `gap` metres along the strokes."""
    out = []
    H, high, lead = 7.9, 10.0, 1.65                                                              # a letter's height, line to line, between letters
    for k, word in enumerate(('HAPPY', 'NEW', 'YEAR')):
        W = [7.6 if c == 'W' else 5.9 for c in word]
        x = -(sum(W) + lead * (len(W) - 1)) / 2
        for c, w in zip(word, W):
            seen = []
            for s in STROKES[c]:
                q = np.array([(x + u * w, high * (1 - k) + (v - .5) * H) for u, v in s])
                L = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
                for e in np.linspace(0, L[-1], max(2, int(round(L[-1] / gap)) + 1)):
                    v = (float(np.interp(e, L, q[:, 0])), float(np.interp(e, L, q[:, 1])))
                    if all(math.dist(v, o) > gap * .72 for o in seen):
                        seen.append(v)
            out += [(k, *v) for v in seen]
            x += w + lead
    return out


SHOW = _show()
PALE, WHITE, GOLD = (178, 212, 250), (232, 240, 250), (250, 206, 104)


def _drone(Y, x, z, d, s):
    """A quadcopter near enough to see, from behind and a little below: four arms, four thin rotors, its light."""
    c = (78, 84, 100)
    for q in (-1, 1):
        for k, u in ((.62, .10), (1., -.02)):
            Y.flat(d, [(x, z + .05 * s), (x + q * k * s, z + (u + .10) * s), (x + q * k * s, z + (u + .02) * s), (x, z - .05 * s)], c, INK_, .8, day=False)
            Y.flat(d, [(x + (q * k - .34) * s, z + (u + .13) * s), (x + (q * k + .34) * s, z + (u + .13) * s), (x + (q * k + .30) * s, z + (u + .18) * s), (x + (q * k - .30) * s, z + (u + .18) * s)], (168, 176, 192), INK_, .7, day=False)
    Y.flat(d, [(x - .26 * s, z + .10 * s), (x + .26 * s, z + .10 * s), (x + .20 * s, z - .14 * s), (x - .20 * s, z - .14 * s)], c, INK_, .9, day=False)


@kind('drone show', params={'one': 'n', 'two': 'n', 'three': 'n', 'gold': 'n', 'up': 'n', 'left': 'n'}, defaults={'one': 1.38, 'two': 2.10, 'three': 2.82, 'gold': 3.50, 'up': 25.7, 'left': 3.2}, plan=True, band=True)
def drone_show(p, img, cam, a, t):
    """The swarm turns over the grounds; each drone leaves it for its own place, and a word is whole on its beat."""
    Y = Pen(p, a)
    D, r = a['piece'].d0, random.Random(5)
    cx, cz, whole = -a['left'], a['up'], (a['one'], a['two'], a['three'])
    todo = []
    for i, (k, x, z) in enumerate(SHOW):
        near = i % 29 == 7                                                                       # a few come up from right in front of us
        ang, rad, sp, lag, tall = r.uniform(0, 2 * math.pi), r.uniform(.25, 1.) ** .6, r.uniform(.55, .85), r.uniform(0, .34), r.uniform(-1, 1)
        end = whole[k] - .28 + lag * .8
        beg = end - r.uniform(1.15, 1.5) - .25 * k
        u = min(1., max(0., (t - beg) / (end - beg)))
        u = u * u * u * (u * (6 * u - 15) + 10)
        g = ang + sp * (t + .9)
        sx, sz, sd = cx + 17.5 * rad * math.cos(g), cz - 1. + 12.5 * rad * math.sin(g) + 2.2 * tall, D + 6 * math.sin(g + 1)      # its place in the turning swarm
        bow = math.sin(math.pi * u) * r.uniform(-2.4, 2.4)
        X, Z, Dp = sx + (cx + x - sx) * u + bow, sz + (cz + z - sz) * u + bow * .5, sd + (D - sd) * u
        if near:                                                                                 # from the yard up into the sky
            v = min(1., max(0., (t + .35 + lag) / (1.25 + lag)))
            v = v ** 1.7
            x0, z0, d0 = r.choice((-1, 1)) * r.uniform(.6, 1.9), r.uniform(2.2, 3.4), r.uniform(7.0, 8.5)
            X, Z, Dp = x0 + (X - x0) * v, z0 + (Z - z0) * v ** .8, 1 / (1 / d0 + (1 / Dp - 1 / d0) * min(1., v * 1.15))
        todo.append((Dp, X, Z, x, k))
    sweep = (t - a['gold']) / .5                                                                 # gold goes across the words from left to right
    for Dp, X, Z, x, k in sorted(todo, reverse=True):
        lit = GOLD if sweep > 0 and (x + 21) / 42 < sweep else WHITE if t > whole[k] + .02 else PALE
        if Dp < 26:
            _drone(Y, X, Z, Dp, .46)
        R = max(.36 * Dp / D, .055)
        Y.flat(Dp, [(X + R * math.cos(q), Z + R * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 13)[:-1]], lit, None, day=False)
