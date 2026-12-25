#!/usr/bin/env python3
"""MAP  The places kit's toy superstore (Christmas Preach, 25 Dec), drawn from photos of real ones (references/places/christmas-preach/shop-*): royal blue counters and floor, tall shelves with
red and yellow edges and white price tickets, hanging signs. No shop's name or logo, no real toy: every toy and box is invented. Each piece at its real size, true from any camera
(the Fr of places_furniture.py). The room itself is `dressed room` (blue lino, tiled ceiling with its lights).

  toy shelves: at X 0, depth D, faces us, holds mixed | boxes | soft | cars | packs      a tall unit (wide 2.4, high 2.3), `shelves 6`; colour: its back; `seed` its own stock
  shop counter: at X 0, depth D, faces away       the till counter (wide 3.4): its front is the customers' side, with carrier bags in open boxes; the staff side has shelves and drawers
  shop till: at X Z, depth D                      a flat screen on an arm, a keyboard, a card reader; faces: who works it
  tent sign: at X Z, depth D                      a card folded like a tent, the same words on both sides: `words POKÉMON / SOLD OUT` (/ starts a new line)
  picture band: at X Z, depth D                   coloured panels with one big picture each, along the wall above the shelves
  counter notice: at X Z, depth D                 the real thing, and what the film uses: a plain white A4 sheet, plain dark print, in a clear stand: `words`
  queue rail: at X 0, depth D, to X D             chrome posts with a blue belt between, from one point to another
  hanging sign: at X Z, depth D, words GAMES      a red strip and a yellow hexagon on two wires, read from both sides
  blue fascia: at X Z, depth WALL, wide 6, words PAY HERE      the blue band along a wall above the shelves
  ball cage: at X 0, depth D                      a wire cage of bright balls

Map: pictures on the boxes 35 | toys 95 | shelves 170 | counter 235 | till, sign 285 | rail, signs, cage 335
"""
import math
import random

import numpy as np

from body import INK
from places_furniture import DT, LW, WHITE, Fr, _words, lt, piece
from setparts import dk, mix

BLUE = (38, 62, 158)
RED, YEL = (206, 44, 46), (250, 204, 48)
BRIGHT = ((214, 60, 58), (248, 196, 56), (64, 134, 200), (96, 168, 92), (232, 120, 52), (150, 92, 176), (240, 140, 172), (60, 170, 170), (44, 60, 120))


# ================================================================================================ pictures for the boxes
def icon(F, at, what, x, y, q, r):
    """A small flat picture on a box, about 2q across at (x, y) of the sheet `at` (metres)."""
    P = lambda pts, c, lw=.8: F.poly([at(x + s * q, y + u * q) for s, u in pts], c, INK, lw)      # noqa: E731
    O = lambda s, u, a, b, c, lw=.8, n=16: F.poly([at(x + (s + a * math.cos(k)) * q, y + (u + b * math.sin(k)) * q) for k in np.linspace(0, 6.283, n)], c, INK, lw)       # noqa: E731,E741
    c1, c2 = r.sample(BRIGHT, 2)
    if what == 'rocket':
        P([(-.55, -.7), (-.25, -.2), (-.25, -.6)], RED)
        P([(.55, -.7), (.25, -.2), (.25, -.6)], RED)
        P([(-.28, -.6), (.28, -.6), (.3, .2), (0, .95), (-.3, .2)], (244, 242, 236))
        O(0, .15, .15, .15, (90, 160, 210))
        P([(-.16, -.6), (.16, -.6), (0, -1.)], YEL)
    elif what == 'robot':
        P([(-.5, -.8), (.5, -.8), (.5, .1), (-.5, .1)], c1)
        P([(-.38, .16), (.38, .16), (.38, .74), (-.38, .74)], lt(c1, .3))
        O(-.17, .48, .1, .1, YEL)
        O(.17, .48, .1, .1, YEL)
        P([(-.2, -.55), (.2, -.55), (.2, -.2), (-.2, -.2)], c2)
    elif what == 'dino':
        P([(-.95, -.3), (-.4, -.25), (-.2, .1), (.1, .3), (.25, .8), (.75, .8), (.85, .5), (.5, .4), (.5, .0), (.3, -.35), (.35, -.8), (.1, -.8), (0, -.45), (-.2, -.45), (-.25, -.8), (-.5, -.8), (-.45, -.5)], (96, 168, 92))
        O(.52, .66, .06, .06, WHITE)
    elif what == 'car':
        P([(-.95, -.35), (.95, -.35), (.95, .05), (.5, .1), (.25, .5), (-.4, .5), (-.6, .1), (-.95, .05)], c1)
        P([(-.42, .12), (.36, .12), (.16, .4), (-.32, .4)], (186, 214, 226))
        O(-.5, -.35, .22, .22, (50, 50, 56))
        O(.5, -.35, .22, .22, (50, 50, 56))
    elif what == 'bear':
        O(-.45, .5, .24, .24, (166, 112, 70))
        O(.45, .5, .24, .24, (166, 112, 70))
        O(0, 0, .72, .66, (186, 130, 84), n=22)
        O(0, -.2, .3, .24, (232, 204, 166))
        O(-.26, .14, .07, .08, INK)
        O(.26, .14, .07, .08, INK)
        O(0, -.1, .09, .06, INK)
    elif what == 'flower':
        for k in range(6):
            O(.48 * math.cos(1.047 * k), .48 * math.sin(1.047 * k), .3, .3, c1)
        O(0, 0, .28, .28, YEL)
    elif what == 'castle':
        P([(-.8, -.7), (.8, -.7), (.8, .3), (.5, .3), (.5, .1), (.2, .1), (.2, .3), (-.2, .3), (-.2, .1), (-.5, .1), (-.5, .3), (-.8, .3)], (240, 160, 186))
        P([(-.9, .3), (-.4, .3), (-.65, .95)], (150, 92, 176))
        P([(.9, .3), (.4, .3), (.65, .95)], (150, 92, 176))
        O(0, -.45, .18, .28, (110, 60, 120))
    elif what == 'bricks':
        for s, u, c in ((-.45, -.45, RED), (.45, -.45, (64, 134, 200)), (0, .2, YEL)):
            P([(s - .42, u - .3), (s + .42, u - .3), (s + .42, u + .25), (s - .42, u + .25)], c)
            P([(s - .28, u + .25), (s - .06, u + .25), (s - .06, u + .4), (s - .28, u + .4)], c)
            P([(s + .06, u + .25), (s + .28, u + .25), (s + .28, u + .4), (s + .06, u + .4)], c)
    elif what == 'duck':
        P([(-.9, .15), (-.7, -.45), (-.2, -.7), (.4, -.65), (.7, -.2), (.45, .1), (-.2, .05)], YEL)
        O(.4, .35, .36, .36, YEL)
        P([(.7, .4), (1.05, .28), (.72, .18)], (236, 130, 40))
        O(.48, .45, .06, .06, INK)
    else:                                                                                        # a ball with a band
        O(0, 0, .75, .75, c1, n=22)
        P([(-.73, -.16), (.73, -.16), (.73, .16), (-.73, .16)], c2)


PICS = ('rocket', 'robot', 'dino', 'car', 'bear', 'flower', 'castle', 'bricks', 'duck', 'ball')


def toy_box(F, u0, w, v0, d, z, h, r, dark=False):
    """One boxed toy: its colour, a paler panel with a picture, a stripe across it, two lines where words would be."""
    c, c2 = r.sample(BRIGHT, 2)
    if dark:
        c = r.choice(((36, 34, 44), (44, 40, 60), (30, 40, 52)))
    b = (u0, u0 + w, v0, v0 + d, z, z + h)
    F.box(b, c, DT, ('front', 'top', 'left', 'right'))
    if not F.seen(b, 'front') or F.near((u0 + w / 2), v0, z) > 13.5:
        return
    at = F.on(b, 'front')
    m = min(w, h) * .09
    if w > 1.5 * h:                                                                              # a long box: the picture at one end, the stripe at the other
        F.rect(at, m, w * .56, m, h - m, lt(c2, .62), .9)
        icon(F, at, r.choice(PICS), w * .3, h * .5, min(w * .2, h * .36), r)
        F.rect(at, w * .64, w - m, h * .52, h * .74, WHITE if dark else lt(c, .55), .8)
        F.rect(at, w * .64, w * .86, h * .26, h * .38, c2, .8)
    else:
        F.rect(at, m, w - m, h * .12, h * .72, lt(c2, .62), .9)
        icon(F, at, r.choice(PICS), w * .5, h * .42, min(w * .34, h * .25), r)
        F.rect(at, w * .16, w * .84, h * .8, h * .91, WHITE if dark else lt(c, .55), .8)


# ================================================================================================ soft toys, cars, packs
def soft_toy(F, u, v, z, h, r, what=None):
    """A soft toy sat on a shelf: bear, rabbit, cat, penguin or owl (nobody's own character)."""
    what = what or r.choice(('bear', 'rabbit', 'cat', 'penguin', 'owl'))
    c = r.choice(((178, 124, 80), (222, 196, 158), (238, 160, 186), (150, 130, 196), (120, 178, 196), (232, 230, 224), (112, 108, 116))) if what != 'penguin' else (52, 60, 82)
    pale = lt(c, .5)
    at = lambda s, y: (u + s * h, v, z + y * h)                                               # noqa: E731
    O = lambda s, y, a, b, col, lw=DT, n=20: F.poly([at(s + a * math.cos(k), y + b * math.sin(k)) for k in np.linspace(0, 6.283, n)], col, INK, lw)       # noqa: E731,E741
    for q in (-1, 1):
        O(q * .24, .08, .13, .085, c)
    O(0, .27, .25, .25, c)
    O(0, .25, .15, .16, pale if what != 'penguin' else (244, 242, 236), .8)
    for q in (-1, 1):
        if what == 'rabbit':
            O(q * .1, 1.0, .055, .19, c)
        elif what in ('cat', 'owl'):
            F.poly([at(q * .24, .72), at(q * .22, .97), at(q * .06, .86)], c, INK, DT)
        elif what == 'bear':
            O(q * .2, .86, .09, .09, c)
        O(q * .26, .33, .07, .13, c)
    O(0, .65, .27, .235, c)
    if what in ('bear', 'rabbit', 'cat'):
        O(0, .57, .12, .09, pale, .8)
        O(0, .6, .035, .025, INK, .8, 10)
    else:
        F.poly([at(-.06, .62), at(.06, .62), at(0, .53)], (238, 150, 50), INK, .8)
    for q in (-1, 1):
        if what == 'owl':
            O(q * .11, .7, .09, .09, WHITE, .8)
        O(q * .11, .7, .03, .035, INK, .8, 10)


GOODS = dict(ball=.95, globe=.8, helmet=1.25, doll=.6, train=1.7, blaster=1.6, tub=.72, games=1.35, drum=1.05, guitar=.46, bucket=.85, cube=.95, robot=.8, dino=1.25, car=1.7, rocket=.75, castle=1.1,
             duck=1.15, bricks=1.1, bear=.72, rabbit=.66, penguin=.66, owl=.66, truck=1.75, puzzle=.78, teaset=1.3, skittles=1.0, unicorn=1.1)      # what a toy shop sells loose or in a clear pack: how wide each is, of its height


def goods(F, what, u, v, z, h, r, c, c2):
    """One thing on a shelf, h tall, its middle at u: a toy itself, not a box with a picture on it."""
    P = lambda pts, col, lw=DT: F.poly([(u + s * h, v, z + y * h) for s, y in pts], col, INK, lw)                                                   # noqa: E731
    O = lambda s, y, a, b, col, lw=DT, n=20, k0=0., k1=6.283: P([(s + a * math.cos(k), y + b * math.sin(k)) for k in np.linspace(k0, k1, n)], col, lw)       # noqa: E731,E741
    B = lambda x0, x1, y0, y1, col, lw=DT: P([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], col, lw)                                                       # noqa: E731
    dark, tin = (52, 52, 60), (206, 210, 216)
    if what in ('bear', 'rabbit', 'penguin', 'owl'):
        return soft_toy(F, u, v, z, h * .92, r, what)
    if what == 'ball':
        O(0, .46, .46, .46, c, n=28)
        P([(-.45, .36), (.45, .36), (.45, .56), (-.45, .56)], c2, .9)
        O(0, .46, .13, .13, WHITE, .9)
    elif what == 'globe':
        B(-.2, .2, 0, .07, dark)
        O(0, .53, .39, .41, (92, 160, 214), n=26)
        P([(-.25, .7), (-.02, .8), (.06, .6), (-.1, .5), (-.28, .52)], (96, 168, 92), .9)
        P([(.08, .45), (.28, .5), (.24, .28), (.1, .26)], (96, 168, 92), .9)
    elif what == 'helmet':
        P([(-.55, .12)] + [(.05 - .6 * math.cos(k), .16 + .72 * math.sin(k)) for k in np.linspace(0, 3.1416, 18)] + [(.65, .12)], c)
        for q in (-.24, .06, .36):
            P([(q - .06, .42), (q + .05, .42), (q + .02, .72), (q - .05, .7)], c2, .9)
        P([(-.62, .06), (.1, .06), (.1, .18), (-.62, .18)], c2)
    elif what == 'doll':
        B(-.29, .29, 0, .97, c)
        B(-.23, .23, .08, .8, lt(c, .72), .9)
        P([(-.15, .12), (.15, .12), (.06, .44), (-.06, .44)], c2, .9)
        O(0, .56, .1, .11, r.choice(((236, 190, 160), (150, 100, 70), (206, 150, 112))), .9)
        P([(-.12, .5), (-.13, .64), (0, .72), (.13, .64), (.12, .5), (.08, .62), (-.08, .62)], r.choice(((84, 54, 40), (232, 190, 90), (40, 34, 36), (180, 84, 48))), .9)
        B(-.2, .2, .84, .92, WHITE, .8)
    elif what == 'train':
        B(-.62, .3, .2, .52, c)
        B(.26, .72, .2, .86, c2)
        B(.36, .62, .52, .74, (190, 220, 232), .9)
        B(-.5, -.32, .52, .8, dark)
        for q in (-.44, -.06, .46):
            O(q, .18, .17, .17, dark)
            O(q, .18, .07, .07, YEL, .8, 12)
    elif what == 'blaster':
        P([(-.78, .5), (.35, .46), (.4, .1), (.62, .1), (.62, .5), (.76, .58), (.7, .78), (-.3, .78), (-.36, .66), (-.78, .64)], c)
        B(-.2, .36, .76, .97, c2)
        B(-.3, -.1, .3, .5, c2)
    elif what == 'tub':
        B(-.33, .33, 0, .78, c)
        B(-.37, .37, .78, .94, c2)
        O(0, .4, .2, .2, WHITE, .9)
        P([(.17 * math.sin(k * math.pi / 5) * (1 if k % 2 == 0 else .45), .4 + .17 * math.cos(k * math.pi / 5) * (1 if k % 2 == 0 else .45)) for k in range(10)], c2, .8)
    elif what == 'games':
        y = 0.
        for k, q in enumerate((.26, .2, .25, .2)):
            e = r.uniform(-.05, .05)
            B(-.62 + e, .62 + e, y, y + q, BRIGHT[(BRIGHT.index(c) + 2 * k) % len(BRIGHT)])
            B(-.4 + e, .3 + e, y + q * .25, y + q * .75, WHITE, .8)
            y += q
    elif what == 'drum':
        B(-.46, .46, .08, .74, c)
        for k in range(5):
            P([(-.44 + k * .18, .1), (-.36 + k * .18, .72), (-.32 + k * .18, .72), (-.4 + k * .18, .1)], WHITE, .8)
        B(-.5, .5, .7, .84, c2)
        B(-.5, .5, 0, .12, c2)
    elif what == 'guitar':
        O(0, .22, .22, .22, c)
        O(0, .42, .16, .15, c)
        O(0, .33, .07, .07, dark, .9)
        B(-.035, .035, .4, .9, (120, 80, 52), .9)
        B(-.07, .07, .88, 1., c2, .9)
    elif what == 'bucket':
        P([(-.28, 0), (.28, 0), (.38, .62), (-.38, .62)], c)
        B(-.42, .42, .58, .68, c2)
        P([(.1, .66), (.16, .66), (.16, .88), (.26, .9), (.24, 1.05), (.02, 1.05), (0, .9), (.1, .88)], c2)
    elif what == 'cube':
        for i in range(3):
            for k in range(3):
                B(-.45 + .3 * i, -.15 + .3 * i, .02 + .3 * k, .32 + .3 * k, BRIGHT[(i * 2 + k * 3 + BRIGHT.index(c)) % 7], .9)
    elif what == 'truck':
        B(-.8, .2, .24, .8, c)
        P([(.24, .24), (.82, .24), (.82, .5), (.66, .74), (.24, .74)], c2)
        P([(.4, .48), (.72, .48), (.62, .66), (.4, .66)], (190, 220, 232), .9)
        for q in (-.5, -.1, .55):
            O(q, .18, .18, .18, dark)
            O(q, .18, .07, .07, tin, .8, 12)
    elif what == 'puzzle':
        B(-.37, .37, 0, .96, c)
        B(-.3, .3, .1, .7, c2, .9)
        for q in (-.1, .1):
            P([(q, .1), (q + .012, .1), (q + .012, .7), (q, .7)], WHITE, .6)
        P([(-.3, .39), (.3, .39), (.3, .405), (-.3, .405)], WHITE, .6)
        B(-.26, .26, .77, .89, WHITE, .8)
    elif what == 'teaset':
        O(-.22, .32, .3, .29, c)
        P([(.04, .28), (.24, .5), (.18, .54), (0, .42)], c)
        O(-.22, .64, .07, .06, c2, .9)
        B(-.36, -.08, .56, .62, c2, .9)
        P([(.3, .04), (.52, .04), (.58, .32), (.24, .32)], c2)
        B(-.6, .64, 0, .05, tin, .9)
    elif what == 'skittles':
        for q in (-.34, 0, .34):
            P([(q - .1, 0), (q + .1, 0), (q + .13, .3), (q + .05, .58), (q - .05, .58), (q - .13, .3)], WHITE)
            O(q, .7, .1, .12, WHITE)
            B(q - .08, q + .08, .5, .57, c, .8)
    elif what == 'unicorn':
        P([(-.42, 0), (-.28, 0), (-.26, .26), (.12, .26), (.14, 0), (.28, 0), (.3, .5), (.5, .62), (.46, .78), (.26, .86), (.12, .56), (-.36, .54), (-.44, .4)], (246, 240, 244))
        P([(.3, .84), (.38, .82), (.42, 1.06)], YEL, .9)
        P([(.24, .86), (.06, .8), (.02, .5), (.12, .54), (.2, .7)], c)
        P([(-.42, .5), (-.58, .4), (-.56, .14), (-.46, .3)], c)
        O(.36, .73, .025, .03, INK, .8, 8)
    else:                                                                                    # the pictures' own things, stood on the shelf
        icon(F, lambda x, y: (u + x, v, z + y), what, 0., h * .5, h * .54, r)


def stock(F, w, d, z, room, r, last):
    """A shelf as a shop fills it: one or two of a thing, then something quite different. last: what lies on the shelf below, not used again on this one."""
    u, used, turn = -w + .02, [], r.randrange(3)
    big = [k for k in GOODS if k not in last]
    r.shuffle(big)
    while u < w - .1 and big:
        turn += 1
        if turn % 4 == 0:                                                                    # now and then a run of boxed toys, one or two
            s, q = r.uniform(.2, .34), room * r.uniform(.8, .98)
            for _ in range(r.choice((1, 2))):
                if u + s > w - .01:
                    break
                toy_box(F, u, s, -d + .05, .36, z, q, r)
                u += s + .008
            continue
        what = big.pop()
        used.append(what)
        q = room * r.uniform(.88, 1.) * (.74 if GOODS[what] > 1.5 else 1.)
        wide = GOODS[what] * q
        cols = r.sample(BRIGHT, 4)
        same = r.random() < .4
        for k in range(r.choice((1, 2, 2)) if wide < .3 else 1):
            if u + wide > w - .01:
                break
            c, c2 = (cols[0], cols[1]) if same else (cols[k % 4], cols[(k + 1) % 4])
            goods(F, what, u + wide / 2, -d + .1, z, q, r, c, c2)
            u += wide * 1.01
        u += .008
    return used


@piece('picture band', (9., .06, .75), {'every': 'n'}, {'every': .95})
def picture_band(p, img, cam, a, t):
    """Coloured panels along the wall above the shelves, a big simple picture on each (references/places/christmas-preach/shop-05-baby-room-swindon-adver.jpg): what a shop has where the shelves stop."""
    F = Fr(a, p)
    w, d, h = F.w / 2, F.d / 2, F.h
    if F.lens[1] > -d:
        return
    n = max(1, int(round(2 * w / a['every'])))
    s = 2 * w / n
    r = random.Random(int(a.get('seed', 0)) * 7 + 2)
    cols = ((250, 204, 48), (206, 60, 58), (60, 150, 190), (236, 130, 60), (104, 172, 96), (52, 84, 176))
    for i in range(n):
        u = -w + i * s
        F.poly([(u, -d, 0), (u + s, -d, 0), (u + s, -d, h), (u, -d, h)], cols[i % len(cols)], INK, DT)
        icon(F, lambda x, z, u=u: (u + x, -d - .004, z), PICS[(i * 3 + 1 + int(a.get('seed', 0))) % len(PICS)], s / 2, h * .5, h * .33, r)
    F.poly([(-w, -d - .006, -.05), (w, -d - .006, -.05), (w, -d - .006, .03), (-w, -d - .006, .03)], RED, INK, DT)


@piece('toy shelves', (2.4, .5, 2.3), {'shelves': 'n', 'holds': 's', 'gone': 'nums'}, {'shelves': 6, 'holds': 'mixed', 'gone': ()})
def toy_shelves(p, img, cam, a, t):
    """A tall shop unit, every shelf stocked its own way, red and yellow shelf edges with white tickets. gone: shelves (from 1, the bottom) that stand empty."""
    F = Fr(a, p)
    w, d, h = F.w / 2, F.d / 2, F.h
    c = a['colour'] or (48, 70, 150)
    whole = (-w, w, -d, d, 0, h)
    if not F.seen(whole, 'front'):
        F.box(whole, c)
        return
    F.shadow(img, cam)
    F.box((-w, w, d - .03, d, 0, h), dk(c, .8))
    F.box((-w, w, -d, d, 0, .14), dk(c, .55))
    n = int(a['shelves'])
    gap = (h - .16) / n
    r = random.Random(int(a.get('seed', 0)) * 17 + 3)
    empty, last = {int(q) for q in a['gone']}, []
    for q in (-1, 1):                                                                            # the two sides
        if F.lens[0] * q < w:
            F.poly([(q * w, -d, .14), (q * w, d - .03, .14), (q * w, d - .03, h), (q * w, -d, h)], dk(c, .72), INK, DT)
    order = range(n) if F.lens[2] > h / 2 else range(n)
    for j in order:
        z = .16 + j * gap
        F.box((-w, w, -d, d - .03, z - .025, z), (226, 228, 230), DT)
        room, u = gap - .06, -w + .03
        how = a['holds'] if a['holds'] != 'mixed' else r.choice(('boxes', 'boxes', 'soft', 'cars', 'boxes'))
        if how == 'variety' and j + 1 not in empty:
            last = stock(F, w, d, z, room, r, last)
        elif j + 1 not in empty:
            while u < w - .1:
                if how == 'soft':
                    q = room * r.uniform(.78, .95)
                    s = q * .62
                    if u + s > w:
                        break
                    soft_toy(F, u + s / 2, -d + .1, z, q, r)
                    u += s * r.uniform(.98, 1.1)
                elif how == 'cars':
                    s, q = r.uniform(.24, .34), min(room * .6, .17)
                    if u + s > w:
                        break
                    toy_box(F, u, s, -d + .05, .2, z, q, r)
                    if room > 2.05 * q:
                        toy_box(F, u + .01, s - .02, -d + .06, .19, z + q, q, r)
                    u += s + .02
                elif how == 'packs':                                                             # carded packs hung in rows on the dark board behind a till
                    s, q = .15, room * .84
                    if u + s > w:
                        break
                    b = (u, u + s, -d + .16, -d + .19, z + .03, z + .03 + q)
                    k = r.choice(BRIGHT)
                    F.box(b, r.choice(((30, 32, 44), (44, 48, 70), k)), DT, ('front', 'top', 'left', 'right'))
                    at = F.on(b, 'front')
                    F.rect(at, .02, s - .02, q * .12, q * .6, lt(k, .6), .8)
                    icon(F, at, r.choice(PICS), s / 2, q * .36, min(s * .34, q * .2), r)
                    F.rect(at, .02, s - .02, q * .7, q * .9, k, .8)
                    u += s + .02
                else:
                    s, q = r.uniform(.2, .44), room * r.uniform(.72, .97)
                    if u + s > w:
                        s = w - .01 - u
                        if s < .14:
                            break
                    toy_box(F, u, s, -d + .05, .36, z, q, r)
                    u += s + r.uniform(.008, .03)
        edge = RED if (j + int(a.get('seed', 0))) % 2 else YEL
        F.poly([(-w, -d - .005, z - .05), (w, -d - .005, z - .05), (w, -d - .005, z + .012), (-w, -d - .005, z + .012)], edge, INK, DT)
        for i in range(int(2 * w / .3)):
            s = -w + .1 + i * .3 + r.uniform(-.03, .03)
            F.poly([(s, -d - .008, z - .043), (s + .085, -d - .008, z - .043), (s + .085, -d - .008, z + .005), (s, -d - .008, z + .005)], WHITE, INK, .8)
    F.poly([(-w, -d - .005, h - .03), (w, -d - .005, h - .03), (w, -d - .005, h + .07), (-w, -d - .005, h + .07)], c, INK, DT)


# ================================================================================================ the counter
def _bag(F, u, v, z, w, h):
    """A blue carrier bag with red handles and a yellow star (nobody's mark)."""
    for q in (-.22, .22):
        F.line([(u + q * w * .4 - .05, v, z + h), (u + q * w * .4 - .04, v, z + h + .08), (u + q * w * .4 + .04, v, z + h + .08), (u + q * w * .4 + .05, v, z + h)], RED, 3)
    F.poly([(u - w / 2, v, z), (u + w / 2, v, z), (u + w / 2 + .01, v, z + h), (u - w / 2 - .01, v, z + h)], (58, 108, 200), INK, DT)
    F.poly([(u - w / 2 - .01, v, z + h - .03), (u + w / 2 + .01, v, z + h - .03), (u + w / 2 + .01, v, z + h), (u - w / 2 - .01, v, z + h)], RED, INK, .9)
    F.poly([(u + (.3 if i % 2 == 0 else .13) * w * math.sin(i * math.pi / 5), v - .002, z + h * .46 + (.3 if i % 2 == 0 else .13) * w * math.cos(i * math.pi / 5)) for i in range(10)], YEL, INK, .9)


@piece('shop counter', (3.4, .78, .96))
def shop_counter(p, img, cam, a, t):
    """The till counter: a thick blue top, open boxes with carrier bags on the customers' side, a dark kick board; behind it drawers, a shelf of rolls and boxes."""
    F = Fr(a, p)
    F.shadow(img, cam)
    w, d, h = F.w / 2, F.d / 2, F.h
    c = a['colour'] or BLUE
    F.box((-w + .04, w - .04, -d + .04, d - .04, 0, .11), (34, 34, 44))
    body = (-w, w, -d, d, .11, h - .05)
    F.box(body, c)
    n = max(2, int(round(F.w / .85)))
    if F.seen(body, 'front'):
        for i in range(n):
            u0, u1 = -w + 2 * w * i / n + .05, -w + 2 * w * (i + 1) / n - .05
            F.poly([(u0, -d - .002, .2), (u1, -d - .002, .2), (u1, -d - .002, h - .13), (u0, -d - .002, h - .13)], dk(c, .5), INK, DT)
            for k in range(1, 6):
                F.line([(u0, -d - .003, .2 + k * (h - .33) / 6), (u1, -d - .003, .2 + k * (h - .33) / 6)], dk(c, .38), .9)
            for k in range(2):
                _bag(F, u0 + (u1 - u0) * (.27 + .46 * k), -d - .006, .21, .3, .4 + .05 * ((i + k) % 2))
    if F.seen(body, 'back'):
        r = random.Random(9)
        for i in range(n):
            u0, u1 = -w + 2 * w * i / n + .05, -w + 2 * w * (i + 1) / n - .05
            v = d + .002
            if i % 2:                                                                            # three drawers
                for k in range(3):
                    z0, z1 = .2 + k * (h - .33) / 3, .2 + (k + 1) * (h - .33) / 3 - .025
                    F.poly([(u0, v, z0), (u1, v, z0), (u1, v, z1), (u0, v, z1)], lt(c, .1), INK, DT)
                    F.poly([((u0 + u1) / 2 - .09, v + .003, (z0 + z1) / 2 - .012), ((u0 + u1) / 2 + .09, v + .003, (z0 + z1) / 2 - .012), ((u0 + u1) / 2 + .09, v + .003, (z0 + z1) / 2 + .012), ((u0 + u1) / 2 - .09, v + .003, (z0 + z1) / 2 + .012)], (206, 210, 214), INK, .9)
            else:                                                                                # an open shelf: folded bags, till rolls, a box
                F.poly([(u0, v, .2), (u1, v, .2), (u1, v, h - .13), (u0, v, h - .13)], dk(c, .45), INK, DT)
                m = .2 + (h - .33) * .5
                F.poly([(u0, v + .003, m - .015), (u1, v + .003, m - .015), (u1, v + .003, m + .015), (u0, v + .003, m + .015)], c, INK, DT)
                for k in range(5):
                    F.poly([(u0 + .05, v + .003, .205 + k * .035), (u1 - .12, v + .003, .205 + k * .035), (u1 - .12, v + .003, .236 + k * .035), (u0 + .05, v + .003, .236 + k * .035)], (58, 108, 200) if k % 2 else (74, 124, 212), INK, .9)
                for k in range(4):
                    F.oval(lambda s, y: (s, v + .004, y), u0 + .1 + k * .105, m + .065, .047, None, (246, 244, 238), .9, n=16)
                    F.oval(lambda s, y: (s, v + .005, y), u0 + .1 + k * .105, m + .065, .015, None, (120, 116, 112), .8, n=10)
                F.poly([(u1 - .24, v + .004, m + .017), (u1 - .05, v + .004, m + .017), (u1 - .05, v + .004, m + .017 + r.uniform(.13, .2)), (u1 - .24, v + .004, m + .017 + .16)], (206, 172, 122), INK, DT)
    F.box((-w - .03, w + .03, -d - .03, d + .03, h - .05, h), lt(c, .1))
    if F.lens[2] > h:
        F.poly([(-w + .06, -d + .06, h + .001), (w - .06, -d + .06, h + .001), (w - .06, d - .06, h + .001), (-w + .06, d - .06, h + .001)], lt(c, .17), None)


# ================================================================================================ till, tent sign
@piece('shop till', (.52, .46, .42))
def shop_till(p, img, cam, a, t):
    """A flat black screen on an arm, tilted to whoever works it (its front), a keyboard, a card reader on the customers' side."""
    F = Fr(a, p)
    blk = (46, 46, 54)
    b = (-.17, .17, -.02, .02, .13, .4)

    def screen():
        F.box(b, blk)
        if F.seen(b, 'front'):
            at = F.on(b, 'front')
            F.rect(at, .015, .325, .015, .255, (196, 216, 230), .9)
            for i in range(4):
                for j in range(3):
                    F.rect(at, .03 + i * .072, .092 + i * .072, .03 + j * .058, .078 + j * .058, ((250, 204, 48), (110, 170, 220), (120, 184, 120), (236, 236, 232))[(i + j) % 4], .8)
            F.rect(at, .03, .31, .21, .243, WHITE, .8)
        else:
            at = F.on(b, 'back')
            F.rect(at, .1, .24, .08, .18, lt(blk, .14), .9)
    F.parts([((-.1, .1, -.06, .1, 0, .02), lambda: F.box((-.1, .1, -.06, .1, 0, .02), blk)),
             ((-.02, .02, .025, .055, .02, .3), lambda: F.box((-.02, .02, .025, .055, .02, .3), lt(blk, .15))),
             (b, screen),
             ((-.2, .14, -.23, -.09, 0, .025), lambda: F.box((-.2, .14, -.23, -.09, 0, .025), lt(blk, .2))),
             ((.19, .27, .12, .23, 0, .09), lambda: (F.box((.19, .27, .12, .23, 0, .09), blk), F.poly([(.2, .13, .091), (.26, .13, .091), (.26, .18, .091), (.2, .18, .091)], (190, 214, 196), INK, .8)))])


@piece('tent sign', (.56, .24, .4), {'words': 's', 'ink': 'c'}, {'words': 'POKÉMON / SOLD OUT', 'ink': RED})
def tent_sign(p, img, cam, a, t):
    """A white card folded like a tent, a yellow edge, the same words printed on both sides."""
    F = Fr(a, p)
    w, d, h = F.w / 2, F.d / 2, F.h
    rows = [q.strip() for q in a['words'].split('/')]
    tilt = d / h

    def side(q):
        """The board leaning to the ridge from v = q d; s runs left to right for whoever reads it."""
        at = lambda s, z: (-q * s, q * (d - tilt * z), z)                                     # noqa: E731
        up = (F.lens[1] * q - d) * h + d * (F.lens[2])                                           # which side of the board's plane the lens is on
        out = up > 0
        F.poly([at(-w, 0), at(w, 0), at(w, h), at(-w, h)], (255, 255, 252) if out else (222, 220, 214), INK, LW)
        if not out:
            return
        e = .022
        F.poly([at(-w + e, e), at(w - e, e), at(w - e, h - e), at(-w + e, h - e)], a['second'] or YEL, INK, .9)
        e = .042
        F.poly([at(-w + e, e), at(w - e, e), at(w - e, h - e), at(-w + e, h - e)], (255, 255, 252), INK, .9)
        n = len(rows)
        for i, word in enumerate(rows):
            z1 = h - .058 - i * (h - .116) / n
            z0 = z1 - (h - .116) / n + .012
            _words(F, img, word, [at(-w + .06, z0), at(w - .06, z0), at(w - .06, z1), at(-w + .06, z1)], a['ink'] if i else (34, 56, 140), 'Montserrat-Black.ttf')
    near = -1 if F.lens[1] < 0 else 1
    side(-near)
    side(near)


@piece('counter notice', (.297, .09, .225), {'words': 's', 'ink': 'c'}, {'words': 'POKÉMON / SOLD OUT', 'ink': (46, 46, 50)})
def counter_notice(p, img, cam, a, t):
    """What a shop really puts on its counter (references/christmas-preach/shop-notice-target-2021.jpg): one plain white A4 sheet, plain dark printed words, in a clear plastic stand. Sam, 25 Dec: the first sign was "too big and not authentic looking"."""
    F = Fr(a, p)
    w, d, h = F.w / 2, F.d / 2, F.h
    F.poly([(-w, -d, 0), (w, -d, 0), (w, d, 0), (-w, d, 0)], (214, 226, 232), (120, 130, 138), .8)      # the stand's clear foot
    q = 1 if F.lens[1] > 0 else -1
    at = lambda s, z: (-q * s, q * (d * .3 - .05 * z), z)                                    # noqa: E731
    F.poly([at(-w, .004), at(w, .004), at(w, h), at(-w, h)], (226, 236, 240), (120, 130, 138), .8)     # its clear front, a hair wider than the sheet
    e = .009
    F.poly([at(-w + e, e), at(w - e, e), at(w - e, h - e), at(-w + e, h - e)], (253, 253, 250), INK, .9)
    rows = [r.strip() for r in a['words'].split('/')]
    n, m = len(rows), .017
    for i, word in enumerate(rows):
        z1 = h - m - i * (h - 2 * m) / n
        z0 = z1 - (h - 2 * m) / n + .016
        _words(F, img, word, [at(-w + m, z0), at(w - m, z0), at(w - m, z1), at(-w + m, z1)], a['ink'], 'LiberationSans-Bold.ttf')


# ================================================================================================ rail, signs, cage
@piece('queue rail', (.3, .3, .98), {'to': 'nums'}, {'to': ()})
def queue_rail(p, img, cam, a, t):
    """Chrome posts on round feet with a blue belt pulled between them, from the piece's own point to `to`."""
    F = Fr(a, p)
    x0, d0, z = F.pc.mid
    x1, d1 = a['to'] if a['to'] else (x0, d0)
    L = math.hypot(x1 - x0, d1 - d0)
    n = max(1, int(round(L / 1.6)))
    posts = [(x0 + (x1 - x0) * i / n, d0 + (d1 - d0) * i / n) for i in range(n + 1)] if L > .1 else [(x0, d0)]
    loc = lambda x, d: ((x - x0) * F.rt[0] + (d - d0) * F.rt[1], (x - x0) * F.fw[0] + (d - d0) * F.fw[1])        # noqa: E731
    far = sorted(range(len(posts)), key=lambda i: -F.pc.cam_d(*posts[i]))
    for i in far:
        if F.pc.cam_d(*posts[i]) < .15:
            continue
        u, v = loc(*posts[i])
        F.drum(u, v, 0, .035, .16, .15, (150, 154, 162))
        F.drum(u, v, .035, .9, .026, .026, (206, 210, 216))
        F.drum(u, v, .88, .97, .036, .036, (44, 44, 54))
    for i in range(len(posts) - 1):
        (u0, v0), (u1, v1) = loc(*posts[i]), loc(*posts[i + 1])
        F.poly([(u0, v0, .885), (u1, v1, .885), (u1, v1, .935), (u0, v0, .935)], a['colour'] or (52, 92, 196), INK, DT)


@piece('hanging sign', (1.3, .03, .34), {'words': 's', 'drop': 'n'}, {'words': 'GAMES', 'drop': .7})
def hanging_sign(p, img, cam, a, t):
    """A section sign on two wires: a red strip, a yellow hexagon at its left, the word in white on both sides."""
    F = Fr(a, p)
    w, h = F.w / 2, F.h
    for s in (-.7 * w, .7 * w):
        F.line([(s, 0, h * .85), (s, 0, h + a['drop'])], (96, 96, 104), 1.2)
    b = (-w, w, -.015, .015, .04, h - .04)
    F.box(b, a['colour'] or RED)
    f = 'front' if F.seen(b, 'front') else 'back'
    at = F.on(b, f)
    o = -.004
    R = h * .5
    F.poly([at(R * 1.0 + R * math.cos(k), (h - .08) / 2 + R * math.sin(k)) for k in np.linspace(0, 2 * math.pi, 7)[:-1]], a['second'] or YEL, INK, DT)
    F.poly([at(R + o + (.5 if i % 2 == 0 else .22) * R * math.sin(i * math.pi / 5), (h - .08) / 2 + (.5 if i % 2 == 0 else .22) * R * math.cos(i * math.pi / 5)) for i in range(10)], WHITE, INK, .9)
    _words(F, img, a['words'], [at(R * 2.15, .045), at(2 * w - .06, .045), at(2 * w - .06, h - .125), at(R * 2.15, h - .125)], WHITE, 'Montserrat-Black.ttf')


@piece('blue fascia', (6., .06, .42), {'words': 's', 'every': 'n'}, {'words': '', 'every': 3.}, wall=True)
def blue_fascia(p, img, cam, a, t):
    """The band along a wall above the shelves: blue with a red line under it; its words, if any, again and again along it."""
    F = Fr(a, p)
    w, h = F.w / 2, F.h
    b = (-w, w, -F.d, 0, 0, h)
    c = a['colour'] or (52, 118, 206)
    F.box(b, c)
    if not F.seen(b, 'front'):
        return
    at = F.on(b, 'front')
    F.rect(at, 0, 2 * w, 0, .05, a['second'] or RED)
    if a['words']:
        n = max(1, int(2 * w / a['every']))
        L = .2 * len(a['words'])
        for i in range(n):
            m = 2 * w * (i + .5) / n
            _words(F, img, a['words'], [at(m - L / 2, .1), at(m + L / 2, .1), at(m + L / 2, h - .06), at(m - L / 2, h - .06)], WHITE, 'Montserrat-Black.ttf')


@piece('ball cage', (.8, .8, 1.15))
def ball_cage(p, img, cam, a, t):
    """A wire cage on the floor, full of bright balls, a few heaped over its rim."""
    F = Fr(a, p)
    F.shadow(img, cam)
    w, d, h = F.w / 2, F.d / 2, F.h * .82
    r = random.Random(int(a.get('seed', 0)) + 4)
    wire = (170, 174, 182)
    F.box((-w, w, -d, d, 0, .08), (60, 62, 72))
    R = .115
    balls = []
    for j in range(int((F.h - .12) / (R * 1.6))):
        z = .1 + R + j * R * 1.6
        for i in range(4):
            for v in (0, 1, 2):
                q = 1. if z < h else .62
                balls.append(((-w + R + (2 * w - 2 * R) * (i + .5 * (j % 2) * .6) / 3.4) * q, (-d + R + (2 * d - 2 * R) * v / 2) * q, z))
    for u, v, z in sorted(balls, key=lambda b: (-F.near(*b), b[2])):
        x, zz, dd = F.W(u, v, z)
        if F.pc.cam_d(x, dd) < .2:
            continue
        P = F.pc.P(x, zz, dd)
        s = F.pc.L.ppm(F.pc.cam_d(x, dd)) / F.pc.k * R
        c = r.choice(BRIGHT)
        p.ell(P[0], P[1], s, s, c, INK, DT, n=20)
        k = r.uniform(0, 3.1)
        for q in (-.35, .35):
            p.poly([(P[0] + s * (e * math.cos(k) - (q + .12 * (1 - e * e) * (1 if q > 0 else -1)) * math.sin(k)), P[1] + s * (e * math.sin(k) + (q + .12 * (1 - e * e) * (1 if q > 0 else -1)) * math.cos(k))) for e in np.linspace(-.9, .9, 7)] +
                   [(P[0] + s * (e * math.cos(k) - q * .5 * math.sin(k)), P[1] + s * (e * math.sin(k) + q * .5 * math.cos(k))) for e in np.linspace(.9, -.9, 5)], lt(c, .6), INK, .8)
    b = (-w, w, -d, d, .08, h)
    for f in ('front', 'left', 'right', 'back'):
        if F.seen(b, f) and f != 'back' or (f == 'back' and F.seen(b, 'back')):
            at = F.on(b, f)
            L = 2 * (w if f in ('front', 'back') else d)
            for i in range(7):
                F.line([at(L * i / 6, 0), at(L * i / 6, h - .08)], wire, 1.8)
            for j in range(5):
                F.line([at(0, (h - .08) * j / 4), at(L, (h - .08) * j / 4)], wire, 1.8 if j < 4 else 3.4)
