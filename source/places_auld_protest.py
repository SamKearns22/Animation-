"""MAP  places_auld_protest: Trafalgar Square, seen north across the square to the National Gallery (Auld Lang Syne, the protest; 31 Dec 2026). Drawn from references/power-crime-action (gallery-1, gallery-lion,
column-1, column-lion, lion-1). Pieces, each at its real size, placed as any plan piece (`at X 0, depth D`):

  square sky ........... New Year's night: deep blue, a lighter band low down, a few stars (first in the plan; then the `fireworks:` line, then the ground)
  square ground ........ the paving with its joints running away, the terrace wall and the wide steps at its far edge (the point: the foot of the terrace); `dark`: how much night falls on the people (film_plan.shade)
  national gallery ..... the long front: portico of eight columns, pediment, dome with its lantern, the wings with windows and pilasters, the two small pepper-pot domes (stands on the terrace: z 4)
  column foot .......... Nelson's Column from the ground: steps, pedestal, bronze relief, cornice, and the fluted shaft, which runs out of the top of the picture
  bronze lion .......... one of the four, lying on its granite block, facing left (faces right: `flip 1`)
  square lamp .......... an old lamp post with its glass lantern
  knee blanket ......... a tartan rug over the knees of somebody sat low, facing us: it hangs to the ground in front of him (put it .10 nearer than he is)

It is NIGHT here (Sam, 31 Dec): every colour goes through places_estate.night, by DARK for the square and by LIGHT_ON for the Gallery front, which is floodlit; windows and lamps are lit and keep their own colour.
No words or letters on any of it.
"""
import math
import random

from body import INK
from places_furniture import DT, LW, Fr, lt, piece
from places_estate import Dusk, night      # (after places_furniture: each reads the other)
from setparts import dk, mix

STONE, PALE, BRONZE, GRANITE = (214, 202, 176), (226, 218, 198), (72, 78, 74), (186, 184, 178)
SLATE, GLASS, PAVE = (126, 136, 142), (92, 108, 122), (194, 188, 176)
THIN = DT * .75
DARK, LIGHT_ON = .74, .36                # how much of the day is gone from the square, and from the floodlit Gallery
LIT, NIGHT, LOW = (240, 200, 122), (26, 34, 66), (42, 52, 92)


@piece('square sky', (900., 1., 1.), {}, {})
def square_sky(p, img, cam, a, t):
    F = Fr(a, p)
    F.poly([(-900, 0, -40), (900, 0, -40), (900, 0, 900), (-900, 0, 900)], NIGHT, None)
    q = [(-900, -.1, -40)] + [(-300 + 20 * i, -.1, 62 + 7 * math.sin(i * .7) + 4 * math.sin(i * 1.9)) for i in range(31)] + [(900, -.1, -40)]
    F.poly(q, LOW, None)
    r = random.Random(11)
    for _ in range(90):
        x, z, s = r.uniform(-230, 230), r.uniform(95, 420), r.uniform(.35, .75)
        F.poly([(x - s, -.2, z), (x, -.2, z + s), (x + s, -.2, z), (x, -.2, z - s)], mix(NIGHT, (226, 226, 214), .7), None)


@piece('square ground', (400., 1., 1.), {'dark': 'n'}, {'dark': .5})
def square_ground(p, img, cam, a, t):
    F = Fr(a, Dusk(p, DARK))
    c = a['colour'] or PAVE
    back = -a['piece'].mid[1] - 12.                                       # from the terrace's foot to behind the lens
    F.poly([(-400, 0, 0), (400, 0, 0), (400, back, 0), (-400, back, 0)], c, None)
    ln = dk(c, .84)
    for i in range(-14, 15):                                             # the joints of the big slabs
        F.line([(i * 3.2, -.2, 0), (i * 3.2, -a['piece'].mid[1] + 1.2, 0)], ln, THIN)
    for j in range(1, 34):
        v = -a['piece'].mid[1] + 1.6 + (j ** 1.45) * .62
        if v < -.5:
            F.line([(-120, v, 0), (120, v, 0)], ln, THIN)
    wall = dk(STONE, .96)                                                # the terrace: a low wall with its balustrade, the wide steps in its middle
    for u0, u1 in ((-110, -15), (15, 110)):
        F.box((u0, u1, 0, .6, 0, 4.0), wall, DT)
        at = F.on((u0, u1, 0, .6, 0, 4.0), 'front')
        F.rect(at, 0, u1 - u0, 3.1, 3.35, lt(wall, .3), THIN)
        for i in range(int((u1 - u0) / 4)):
            F.rect(at, i * 4 + .5, i * 4 + 3.4, 1.0, 2.6, dk(wall, .94), THIN)
    for i in range(8):
        F.box((-15, 15, i * .5, 5, i * .5, i * .5 + .5), lt(STONE, .1 if i % 2 else .22), THIN)


@piece('national gallery', (136., 8., 32.), {'glass': 'c'}, {'glass': GLASS})
def national_gallery(p, img, cam, a, t):
    F = Fr(a, Dusk(p, LIGHT_ON))
    c, g = a['colour'] or STONE, a['glass']
    lamp = Fr(a, p)                                                        # what is lit from inside keeps its own colour
    glow = random.Random(6)
    d1, d2 = dk(c, .9), dk(c, .8)
    R = lambda u0, u1, z0, z1, col, v=0., lw=DT, line=INK: F.poly([(u0, v, z0), (u1, v, z0), (u1, v, z1), (u0, v, z1)], col, line, lw)      # noqa: E731
    arch = lambda u, w, z0, z1, col, v=0., lw=THIN: F.poly([(u - w, v, z0), (u + w, v, z0), (u + w, v, z1)] + [(u + w * math.cos(q), v, z1 + w * math.sin(q)) for q in [math.pi * i / 8 for i in range(1, 8)]] + [(u - w, v, z1)], col, INK, lw)      # noqa: E731,E501
    # the dome behind the portico
    R(-7.4, 7.4, 17, 21.5, d1, 7.)
    for i in range(7):
        arch(-6 + 2 * i, .55, 18.0, 19.8, g, 6.99)
    R(-7.9, 7.9, 21.5, 22.3, lt(c), 6.98)
    F.poly([(7.2 * math.cos(math.pi * i / 20), 6.97, 22.3 + 6.6 * math.sin(math.pi * i / 20)) for i in range(21)], SLATE, INK, DT)
    for k in (-.62, -.22, .22, .62):
        F.line([(7.2 * k * math.cos(math.pi / 2 * i / 8), 6.96, 22.3 + 6.6 * math.sin(math.pi / 2 * i / 8)) for i in range(9)], dk(SLATE, .8), THIN)
    R(-1.3, 1.3, 28.7, 31.2, lt(c), 6.95, THIN)
    F.poly([(-1.5, 6.94, 31.2), (1.5, 6.94, 31.2), (0, 6.94, 34.0)], SLATE, INK, THIN)
    # the two pepper pots
    for u in (-46, 46):
        R(u - 3, u + 3, 14, 18.4, d1, 5.)
        F.poly([(u + 3.1 * math.cos(math.pi * i / 14), 4.99, 18.4 + 3.4 * math.sin(math.pi * i / 14)) for i in range(15)], SLATE, INK, DT)
    # the wings: a basement, a tall floor of windows between pilasters, a cornice and parapet
    for s in (-1, 1):
        u0, u1 = sorted((s * 15, s * 68))
        R(u0, u1, 0, 13.4, c)
        R(u0, u1, 0, 3.6, d1, -.02)
        R(u0, u1, 12.0, 12.7, lt(c), -.03, THIN)
        R(u0, u1, 13.4, 14.8, d1, -.02)
        for i in range(12):
            u = s * (18 + i * 4.3)
            (lambda w: w.poly([(u - .85, -.03, 5.4), (u + .85, -.03, 5.4), (u + .85, -.03, 9.6), (u - .85, -.03, 9.6)], LIT if w is lamp else g, INK, THIN))(lamp if glow.random() < .55 else F)
            F.poly([(u - 1.3, -.04, 9.9), (u + 1.3, -.04, 9.9), (u, -.04, 10.9)], lt(c), INK, THIN)
            arch(u, .75, .6, 1.9, dk(g, .9), -.03)
            q = u + s * 2.15
            R(q - .4, q + .4, 3.7, 12.0, lt(c, .2), -.04, THIN)
        for m in (30, 56):                                                 # the shallow pavilions that break the long front
            R(s * m - 6, s * m + 6, 14.8, 16.0, c, -.02)
    # the portico
    R(-15, 15, 0, 14.6, d2, -.05)
    for i in range(3):
        u = -8 + 8 * i
        lamp.poly([(u - 1.3, -.06, 4), (u + 1.3, -.06, 4), (u + 1.3, -.06, 10.2), (u - 1.3, -.06, 10.2)], LIT, INK, THIN)      # the doors stand open on a lit hall
    R(-16, 16, 0, 3.6, c, -.5)
    for i in range(6):
        F.line([(-16, -.51, .6 * i), (16, -.51, .6 * i)], d2, THIN)
    for i in range(8):
        u = -14 + 4 * i
        R(u - .95, u + .95, 3.6, 4.4, lt(c), -.6, THIN)
        F.poly([(u - .78, -.6, 4.4), (u + .78, -.6, 4.4), (u + .66, -.6, 12.4), (u - .66, -.6, 12.4)], lt(c, .34), INK, DT)
        F.line([(u + .22, -.61, 4.6), (u + .18, -.61, 12.2)], d1, THIN)
        F.poly([(u - .66, -.61, 12.4), (u + .66, -.61, 12.4), (u + 1.05, -.61, 13.9), (u - 1.05, -.61, 13.9)], lt(c), INK, THIN)
    for u in (-8, 8):                                                      # the two long yellow banners between the columns
        R(u - 1.0, u + 1.0, 6.2, 13.0, (232, 188, 48), -.58, THIN)
    R(-16, 16, 13.9, 16.2, lt(c, .2), -.65)
    F.line([(-16, -.66, 15.0), (16, -.66, 15.0)], d2, THIN)
    F.poly([(-17, -.7, 16.2), (17, -.7, 16.2), (0, -.7, 22.0)], lt(c, .2), INK, DT)
    F.poly([(-13.2, -.71, 16.9), (13.2, -.71, 16.9), (0, -.71, 21.0)], c, INK, THIN)


@piece('column foot', (9., 9., 40.), {}, {})
def column_foot(p, img, cam, a, t):
    F = Fr(a, Dusk(p, DARK - .12))
    c = a['colour'] or GRANITE
    for i in range(4):
        q = 4.5 - i * .42
        F.box((-q, q, -q, q, i * .42, i * .42 + .42), lt(c, .1 if i % 2 else .02), DT)
    z = 1.68
    F.box((-2.95, 2.95, -2.95, 2.95, z, z + 1.0), c)
    b = (-2.7, 2.7, -2.7, 2.7, z + 1.0, z + 8.0)
    F.box(b, lt(c, .08))
    at = F.on(b, 'front')
    F.rect(at, .55, 4.85, 1.1, 5.9, dk(c, .86), DT)
    F.rect(at, .75, 4.65, 1.3, 5.7, BRONZE, DT)
    r = random.Random(4)
    hi = lt(BRONZE, .14)
    F.poly([at(.75, 3.9), at(2.0, 4.7), at(2.3, 5.4), at(3.3, 5.0), at(4.65, 5.5), at(4.65, 5.7), at(.75, 5.7)], dk(BRONZE, .86), None)
    for i in range(9):                                                     # the relief: a few standing figures, flat
        u, h = 1.02 + i * .42, r.uniform(1.7, 2.5)
        F.poly([at(u - .17, 1.42), at(u + .17, 1.42), at(u + .19, 1.42 + h * .74), at(u - .19, 1.42 + h * .74)], hi, INK, THIN)
        F.oval(at, u, 1.42 + h * .87, .135, .16, hi, THIN)
    F.box((-3.05, 3.05, -3.05, 3.05, z + 8.0, z + 8.5), lt(c, .2))
    F.box((-3.4, 3.4, -3.4, 3.4, z + 8.5, z + 8.95), lt(c, .1))
    top = z + 8.95
    R = lambda w0, w1, z0, z1, col: F.poly([(-w0, 0, z0), (w0, 0, z0), (w1, 0, z1), (-w1, 0, z1)], col)      # noqa: E731
    R(2.3, 2.3, top, top + .6, lt(c, .15))
    R(2.15, 1.75, top + .6, top + 1.2, c)
    R(1.62, 1.35, top + 1.2, top + 36, lt(c, .12))
    for k in (-.72, -.42, -.12, .18, .48, .76):                            # the flutes
        F.line([(1.62 * k, -.01, top + 1.3), (1.35 * k, -.01, top + 36)], dk(c, .82), THIN)


# the lion from the side, facing left, metres (x from its middle, z above its block), read off lion-1.jpg
BODY = [(-3.0, .02), (-2.98, .22), (-2.72, .34), (-2.25, .34), (-1.66, .42), (-1.60, .74), (-1.52, 1.10), (-1.62, 1.30), (-1.80, 1.46), (-1.86, 1.62), (-1.84, 1.80), (-1.70, 1.96), (-1.52, 2.20), (-1.40, 2.46), (-1.20, 2.70),
        (-.92, 2.82), (-.60, 2.76), (-.28, 2.56), (0., 2.24), (.22, 1.88), (.46, 1.58), (.86, 1.48), (1.32, 1.50), (1.76, 1.62), (2.16, 1.82), (2.50, 1.80), (2.76, 1.54), (2.92, 1.10), (2.98, .50), (2.96, 0.)]
MANE = [(-1.52, 2.20), (-1.40, 2.46), (-1.20, 2.70), (-.92, 2.82), (-.60, 2.76), (-.28, 2.56), (0., 2.24), (.20, 1.84), (.26, 1.36), (.10, .92), (-.20, .58), (-.62, .40), (-1.10, .40), (-1.52, .46), (-1.60, .74), (-1.50, 1.06),
        (-1.20, 1.28), (-1.02, 1.62), (-1.08, 1.96), (-1.28, 2.10)]


def _smooth(P, sharp=()):
    out = []
    n = len(P)
    for i in range(n):
        a, b, c, d = P[i - 1], P[i], P[(i + 1) % n], P[(i + 2) % n]
        if i == n - 1:
            out.append(b)
            continue
        for q in range(5):
            u = q / 5
            out.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * u + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * u * u + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * u ** 3) for j in (0, 1)))
    return out


@piece('bronze lion', (6.6, 2.6, 5.6), {'flip': 'n'}, {'flip': 0})
def bronze_lion(p, img, cam, a, t):
    F = Fr(a, Dusk(p, DARK - .12))
    c, s = a['colour'] or BRONZE, -1 if a['flip'] else 1
    g = a['second'] or GRANITE
    F.box((-3.5, 3.5, -1.5, 1.5, 0, .45), dk(g, .95))
    b = (-3.3, 3.3, -1.3, 1.3, .45, 2.5)
    F.box(b, g)
    at = F.on(b, 'front')
    for i in range(3):
        F.rect(at, .25 + i * 2.1, 2.1 + i * 2.1, .30, 1.72, dk(g, .96), THIN)
    F.box((-3.45, 3.45, -1.45, 1.45, 2.5, 2.72), lt(g, .15))
    z = 2.72
    P = lambda q: [(s * x, -.4, z + y) for x, y in q]                       # noqa: E731
    F.poly(P(_smooth(BODY)), c)
    F.poly(P(_smooth(MANE)), dk(c, .80), INK, DT)
    ln = dk(c, .55)
    F.line(P([(1.46, .06), (1.40, .62), (1.62, 1.12), (2.06, 1.42), (2.44, 1.44)]), INK, DT)       # the haunch
    F.line(P([(.82, .04), (.88, .26), (1.42, .30)]), INK, DT)                                       # the hind paw
    F.line(P([(2.72, .10), (2.2, .16), (1.7, .10)]), INK, THIN)
    F.line(P([(-1.62, .42), (-1.1, .30), (-.3, .30), (.3, .12)]), INK, DT)                          # the foreleg
    F.line(P([(-1.83, 1.60), (-1.58, 1.56), (-1.42, 1.66)]), INK, DT)                               # its mouth
    F.line(P([(-1.60, 1.98), (-1.44, 2.02), (-1.32, 1.96)]), INK, DT)                               # its eye
    F.line(P([(-2.78, .10), (-2.70, .24)]), INK, THIN)
    F.line(P([(-2.62, .08), (-2.54, .24)]), INK, THIN)
    for q in ([(-1.0, 2.62), (-.78, 2.2), (-.70, 1.7), (-.80, 1.2)], [(-.62, 2.60), (-.36, 2.1), (-.30, 1.5), (-.42, .9)], [(-.24, 2.36), (.0, 1.84), (-.02, 1.2)], [(-1.24, 1.16), (-1.1, .8), (-1.18, .56)], [(-.96, 1.0), (-.8, .7), (-.84, .52)]):
        F.line(P(q), ln, DT)


@piece('square lamp', (.6, .6, 5.2), {}, {})
def square_lamp(p, img, cam, a, t):
    F, lamp = Fr(a, Dusk(p, DARK)), Fr(a, p)
    c = a['colour'] or (54, 58, 60)
    F.box((-.22, .22, -.22, .22, 0, .7), c, DT)
    F.poly([(-.07, 0, .7), (.07, 0, .7), (.05, 0, 4.2), (-.05, 0, 4.2)], c, INK, DT)
    F.poly([(-.42, 0, 3.9), (.42, 0, 3.9), (.42, 0, 3.97), (-.42, 0, 3.97)], c, INK, THIN)
    lamp.poly([(-.17, 0, 4.2), (.17, 0, 4.2), (.29, 0, 4.85), (-.29, 0, 4.85)], (250, 224, 160), INK, DT)
    F.poly([(-.33, 0, 4.85), (.33, 0, 4.85), (.08, 0, 5.15), (-.08, 0, 5.15)], c, INK, DT)
    F.line([(0, -.01, 4.2), (0, -.01, 4.85)], INK, THIN)



@piece('knee blanket', (.66, .04, .12), {}, {})
def knee_blanket(p, img, cam, a, t):
    F = Fr(a, Dusk(p, .26))                                                # as dark as the people (film_plan.PEOPLE_DARK)
    c = a['colour'] or (62, 96, 82)
    P = lambda q: [(x, 0., z) for x, z in q]                              # noqa: E731
    dark, rust, cream = dk(c, .62), (176, 96, 56), (222, 212, 184)
    r = random.Random(3)
    for i in range(30):                                                    # the fringe
        x = -.315 + i * .0217
        F.line(P([(x, .045), (x + r.uniform(-.006, .006), .006 + r.uniform(-.006, .006))]), c if i % 5 else rust, DT * 1.5)
    top = [(-.235, .36), (-.12, .385), (0, .372), (.12, .388), (.235, .355)]
    out = [(.300, .27), (.322, .16), (.322, .050), (.20, .040), (.06, .048), (-.07, .036), (-.21, .046), (-.326, .042), (-.322, .16), (-.302, .28)]
    F.poly(P(_smooth(top + out, 1)), c, INK, DT)
    down = lambda x, w: P([(x - w, .366), (x + w, .366), (x * 1.24 + w * 1.15, .047), (x * 1.24 - w * 1.15, .047)])      # noqa: E731
    wave = lambda z, h: P([(-.312, z), (-.15, z + .010), (0, z - .004), (.15, z + .010), (.312, z), (.312, z + h), (.15, z + h + .010), (0, z + h - .004), (-.15, z + h + .010), (-.312, z + h)])      # noqa: E731
    F.poly(down(.115, .046), rust, None)                                   # one wide band down over a knee, one across near the hem, as on the rug in the photo
    F.poly(wave(.092, .080), rust, None)
    F.poly(down(.115, .034), dark, None)
    F.poly(wave(.103, .058), dark, None)
    for x in (.097, .133):
        F.poly(down(x, .004), cream, None)
    for z in (.115, .142):
        F.poly(wave(z, .007), cream, None)
    F.line(P([(-.105, .37), (-.05, .30), (-.02, .20)]), INK, THIN)            # the dip between the knees
    F.line(P([(.09, .37), (.045, .31), (.02, .24)]), INK, THIN)


assert mix and LW and night
