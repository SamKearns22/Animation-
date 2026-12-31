#!/usr/bin/env python3
"""MAP  The places kit's palace room of Andrew the Hutt (Auld Lang Syne, 31 Dec 2026; copied in idea from our film Andrew the Hutt, drawn new, flat, in metres).

  palace pattern: at X Z, depth D, wide W, high H        rows of small diamonds on a wall (colour: the diamonds)
  palace curtain: at X 0, depth D, wide W, high H        a red curtain in folds from a gilt pole, held in to one side by a gold cord (tied left | right)
  palace painting: at X Z, depth D, wide W, high H       a big gilt frame with the palace front, its flag, railings, two guardsmen
  hutt platform: at X 0, depth D, wide W, deep, high     the velvet platform he lies on: buttoned red front, gold edge and foot, a step. blocks_auld_hutt.extra() lays him on it
  palace runner: at X 0, depth D, wide W, deep           a carpet border of gold diamonds along the floor
"""
import math

import numpy as np

from body import INK
from places_furniture import DT, LW, Fr, lt, piece
from setparts import dk

GILT, VELVET, WALL = (206, 164, 74), (150, 36, 46), (62, 98, 82)
STONE = (232, 222, 194)


@piece('palace pattern', (8., .01, 4.), {'step': 'n'}, {'step': .62}, wall=True, band=True)
def palace_pattern(p, img, cam, a, t):
    F = Fr(a, p)
    if F.lens[1] > 0:
        return
    c, e = a['colour'] or lt(WALL, .16), a['step']
    for j in range(int(F.h / (e * .62)) + 1):
        for i in range(-int(F.w / e / 2) - 1, int(F.w / e / 2) + 2):
            u, z = (i + (j % 2) / 2) * e, .22 + j * e * .62
            if abs(u) > F.w / 2 - .05 or z > F.h - .1:
                continue
            F.poly([(u, 0, z - .10), (u + .062, 0, z), (u, 0, z + .10), (u - .062, 0, z)], c, None)
            F.poly([(u, 0, z - .038), (u + .022, 0, z), (u, 0, z + .038), (u - .022, 0, z)], dk(WALL, .84), None)


@piece('palace curtain', (1.35, .1, 6.7), {'tied': 's', 'folds': 'n'}, {'tied': 'left', 'folds': 7})
def palace_curtain(p, img, cam, a, t):
    F = Fr(a, p)
    w, h, n = F.w, F.h, int(a['folds'])
    c, sg = a['colour'] or VELVET, -1 if a['tied'] == 'left' else 1
    zt = h * .30                                                                                 # where the cord holds it

    def edge(k, z):
        """How far across fold line k (0 to 1) is at height z: gathered at the cord, falling straight below it."""
        g = math.exp(-((z - zt) / (h * .20)) ** 2) if z > zt else .55 + .45 * math.exp(-((z - zt) / (h * .16)) ** 2)
        q = (k - .5) * w
        return q * (1 - .50 * g) + sg * w * .25 * g
    Z = np.linspace(.02, h, 30)
    F.poly([(edge(0, z), 0, z) for z in Z] + [(edge(1, z), 0, z) for z in Z[::-1]], c)
    for i in range(1, n):
        k = i / n
        if i % 2:
            F.poly([(edge(k, z), 0, z) for z in Z] + [(edge(k + .5 / n, z), 0, z) for z in Z[::-1]], dk(c, .82), None)
        F.line([(edge(k, z), 0, z) for z in Z], dk(c, .55), DT)
    F.poly([(edge(-.02, zt - .07), -.01, zt - .07), (edge(1.02, zt - .07), -.01, zt - .02), (edge(1.02, zt + .07), -.01, zt + .10), (edge(-.02, zt + .07), -.01, zt + .05)], GILT)
    F.box((-w / 2 - .12, w / 2 + .12, -.06, .02, h - .02, h + .10), GILT)


@piece('palace painting', (3.2, .08, 2.), wall=True)
def palace_painting(p, img, cam, a, t):
    F = Fr(a, p)
    if F.lens[1] > 0:
        return
    w, h, g = F.w, F.h, a['colour'] or GILT
    b = (-w / 2, w / 2, -.08, 0, 0, h)
    F.box(b, g)
    f = F.on(b, 'front')
    F.rect(f, .06, w - .06, .06, h - .06, dk(g, .74))
    F.rect(f, .10, w - .10, .10, h - .10, lt(g, .18))
    for x, y in ((.05, .05), (w - .05, .05), (.05, h - .05), (w - .05, h - .05)):
        F.oval(f, x, y, .05, .05, lt(g, .1), DT, n=14)
    e = .15
    W, H = w - 2 * e, h - 2 * e
    at = lambda x, y: f(e + x * W, e + y * H)                                                    # noqa: E731  0 to 1 across and up the picture
    R = lambda x0, x1, y0, y1, c, lw=DT, line=INK: F.poly([at(x0, y0), at(x1, y0), at(x1, y1), at(x0, y1)], c, line, lw)      # noqa: E731
    R(0, 1, 0, 1, (150, 186, 206), LW)
    for x, y, r in ((.16, .84, .07), (.24, .88, .055), (.78, .80, .06), (.86, .83, .07)):
        F.oval(at, x, y, r, r * .62 * W / H * .5, (226, 230, 226), 0, None)
    R(0, 1, 0, .16, (196, 178, 142))
    for x, r in ((.045, .075), (.955, .075)):
        F.poly([at(min(1, max(0, x + r * math.cos(k))), .16 + .34 * max(0, math.sin(k)) * (1 + .06 * math.sin(5 * k))) for k in np.linspace(0, math.pi, 24)], (92, 124, 82), INK, DT)
    R(.09, .91, .16, .58, STONE)                                                                 # the long front, its cornice, three rows of windows
    R(.085, .915, .575, .605, dk(STONE, .9))
    for i in range(17):
        x = .115 + i * .0482
        if abs(x - .5) < .105:
            continue
        for y0, y1 in ((.19, .255), (.31, .40), (.46, .53)):
            R(x - .010, x + .010, y0, y1, (84, 96, 112), .8)
    R(.39, .61, .16, .66, lt(STONE, .25))                                                        # the middle: columns, a pediment, the balcony with its red drape
    F.poly([at(.38, .66), at(.62, .66), at(.5, .76)], lt(STONE, .3), INK, DT)
    for i in range(6):
        x = .407 + i * .0372
        R(x - .006, x + .006, .33, .64, STONE, .8)
    for x in (.4455, .5, .5545):
        R(x - .014, x + .014, .36, .56, (84, 96, 112), .8)
        R(x - .014, x + .014, .17, .27, (84, 96, 112), .8)
    R(.42, .58, .30, .345, dk(STONE, .88))
    F.poly([at(.445, .33), at(.555, .33), at(.545, .27), at(.5, .255), at(.455, .27)], VELVET, INK, DT)
    F.line([at(.5, .76), at(.5, .94)], INK, 1.4)
    R(.5, .585, .85, .93, (52, 68, 116), .8)                                                     # the flag, no bigger than it would be: a cross on blue
    F.line([at(.5, .85), at(.585, .93)], (236, 234, 226), 1.3)
    F.line([at(.5, .93), at(.585, .85)], (236, 234, 226), 1.3)
    R(.536, .549, .85, .93, (178, 48, 54), 0, None)
    R(.5, .585, .882, .898, (178, 48, 54), 0, None)
    for i in range(41):                                                                          # the railings
        x = .02 + i * .024
        F.line([at(x, .02), at(x, .125)], (44, 44, 50), .9)
    F.line([at(0, .11), at(1, .11)], (44, 44, 50), 1.3)
    F.line([at(0, .035), at(1, .035)], (44, 44, 50), 1.3)
    for x in (.27, .73):                                                                         # two guardsmen
        R(x - .009, x + .009, .13, .19, (44, 46, 58), .7)
        R(x - .011, x + .011, .19, .26, (178, 48, 54), .7)
        F.oval(at, x, .295, .011, .036, (36, 34, 38), .7)


@piece('hutt platform', (5.4, 2.2, 1.3), {'step': 'n'}, {'step': 1}, solid=True)
def hutt_platform(p, img, cam, a, t):
    F = Fr(a, p)
    w, d, h, c = F.w, F.d, F.h, a['colour'] or VELVET
    b = (-w / 2, w / 2, -d / 2, d / 2, 0, h)
    F.shadow(img, cam)
    F.box(b, c)
    f = F.on(b, 'front')
    F.rect(f, 0, w, h - .10, h, GILT)                                                            # a gold edge, then a fringe of tassels
    n = int(w / .11)
    for i in range(n):
        x = (i + .5) * w / n
        F.poly([f(x - .035, h - .10), f(x + .035, h - .10), f(x + .022, h - .22), f(x - .022, h - .22)], dk(GILT, .9 if i % 2 else 1.), INK, .8)
    m = max(3, int(w / .9))
    for i in range(m):                                                                           # panels of buttoned velvet
        x0, x1 = i * w / m + .06, (i + 1) * w / m - .06
        F.rect(f, x0, x1, .20, h - .28, dk(c, .88), DT)
        for y in np.linspace(.20, h - .28, 5)[1:-1:2]:
            for k in (.25, .5, .75):
                F.oval(f, x0 + (x1 - x0) * k, y, .018, .018, GILT, .8, n=12)
    F.rect(f, 0, w, 0, .12, dk(GILT, .92))


@piece('palace runner', (10.4, .42, .01), flat=True)
def palace_runner(p, img, cam, a, t):
    F = Fr(a, p)
    w, d, c = F.w / 2, F.d / 2, a['colour'] or (110, 26, 36)
    Q = lambda x0, x1, y0, y1, col, lw=DT, line=INK: F.poly([(x0, y0, .008), (x1, y0, .008), (x1, y1, .008), (x0, y1, .008)], col, line, lw)      # noqa: E731
    Q(-w, w, -d, d, c)
    Q(-w, w, -d * .86, -d * .72, GILT, .8)
    Q(-w, w, d * .72, d * .86, GILT, .8)
    n = int(F.w / .42)
    for i in range(n):
        x = -w + (i + .5) * F.w / n
        F.poly([(x - .10, 0, .008), (x, -d * .48, .008), (x + .10, 0, .008), (x, d * .48, .008)], GILT, INK, .8)
