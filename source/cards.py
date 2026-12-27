#!/usr/bin/env python3
"""MAP  cards: rare collector's cards and the binder they live in, flat 2D (Sam, 26 Dec; notes/royal-library-cards-job.md).

Two families. Our own monsters (names, shapes and colours invented here, 26 Dec), below. And five of Pokemon's characters for the King's collection, in our own poses, pictures and card design (Sam, 27 Dec): cards_poke.py:
  charizard | blastoise | pikachu | kangaskhan | arceus (the shiny one). No real card's picture, layout, back or emblem is drawn anywhere.
  RARE ....... each rare in its own way (Sam, 26 Dec: "very rare"), all with a foil border of hard-edged slants: cindermoth a first printing (a star stamp with a 1), tidebell a picture that fills the card,
               lampowl black and gold, goldhorn the gold trophy (laurels, No 1), mosshog silver foil
  ORDINARY ... n0 to n11: quieter ones for the pockets of a binder

A drawing is a LIST of flat shapes in metres of its own sheet (x across from the left, y up from the bottom): [(points, colour or None, line weight 0 = none, open?)].
One list serves a hand (blocks_poses: held), a table and a glass case (places_library), at any angle, so a card is the same card everywhere.
  face(which, px) | back(px) | slab(which, px, turned) | cover(px) | spread(px, first) | page(px, first)      px: dots to a metre there; what would be too small to read is left out
"""
import functools
import math
import os
import random

CARD, SLAB, BINDER = (.063, .088), (.080, .135), (.26, .35)
SPINE = .04
PAGE = (.222, .310)              # nine pockets, 6.8 x 9.7 cm each, and their seams
RARE = ('cindermoth', 'tidebell', 'lampowl', 'goldhorn', 'mosshog')
ORDINARY = tuple(f'n{i}' for i in range(12))
INK = (24, 20, 22)
GOLD, GOLD_D, YELLOW = (214, 172, 78), (150, 112, 44), (238, 200, 78)
LEATHER, LEATHER_D = (126, 34, 40), (92, 24, 32)
PAPER = (246, 238, 214)


def _mix(a, b, u):
    return tuple(int(p + (q - p) * u) for p, q in zip(a, b))


def ell(x, y, rx, ry=None, rot=0., n=22, a0=0., a1=360., lump=0.):
    ry = rx if ry is None else ry
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    out = []
    for i in range(n if a1 - a0 >= 360 else n + 1):
        t = math.radians(a0 + (a1 - a0) * i / n)
        k = 1 + lump * math.sin(5 * t + 1)
        u, v = rx * k * math.cos(t), ry * k * math.sin(t)
        out.append((x + u * c - v * s, y + u * s + v * c))
    return out


def rect(x0, x1, y0, y1, r=0.):
    if not r:
        return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    out = []
    for cx, cy, a in ((x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180), (x1 - r, y0 + r, 270)):
        out += [(cx + r * math.cos(math.radians(a + k)), cy + r * math.sin(math.radians(a + k))) for k in (0, 30, 60, 90)]
    return out


def flip(p, x=.7):
    return [(2 * x - a, b) for a, b in p]


@functools.lru_cache(None)
def _word(text, font):
    """The outlines of a word: [(points, hole?)], one unit tall, drawn once and scaled."""
    from matplotlib.font_manager import FontProperties
    from matplotlib.textpath import TextPath
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', font)
    P = TextPath((0, 0), text, size=1., prop=FontProperties(fname=f) if os.path.exists(f) else FontProperties(weight='bold')).to_polygons()
    area = lambda q: sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(q, q[1:]))      # noqa: E731
    big = max(P, key=lambda q: abs(area(q)))
    sg = area(big) > 0
    x1 = max(a[0] for q in P for a in q)
    return x1, [([tuple(a) for a in q[:-1]], (area(q) > 0) != sg) for q in P]


def word(text, x, y, h, wide, col, ground):
    x1, P = _word(text, 'Anton-Regular.ttf')
    k = min(h, wide / x1)
    return [([(x + a * k, y + b * k) for a, b in q], ground if hole else col, 0, False) for q, hole in sorted(P, key=lambda q: q[1])]


# ------------------------------------------------------------------------------------------------ the monsters: a picture 1.4 wide and 1 tall
def _shine(a, b):
    """The card's shine: two hard-edged slanting bands behind the creature."""
    return [([(.12, 0), (.36, 0), (.76, 1), (.52, 1)], _mix(a, b, .55), 0), ([(.48, 0), (.56, 0), (.96, 1), (.88, 1)], _mix(a, b, .8), 0), ([(1.0, 0), (1.14, 0), (1.4, .65), (1.4, 1), (1.4, 1)], _mix(a, b, .4), 0)]


def _eyes(x, y, d, r, white=(250, 246, 232)):
    out = []
    for q in (-1, 1):                                                                # deadpan: a flat lid cuts the top of each eye
        out += [(ell(x + q * d, y, r, r * .86, a0=-200, a1=20), white, .6), (ell(x + q * d, y - r * .1, r * .42), INK, 0)]
    return out


def cindermoth():
    bg = (66, 42, 84)
    o = [(rect(0, 1.4, 0, 1), bg, 0)] + _shine(bg, (206, 110, 96)) + [([(0, 0), (1.4, 0), (1.4, .16), (1.05, .24), (.7, .14), (.3, .23), (0, .15)], (40, 28, 52), 0)]
    up = [(.66, .58), (.50, .82), (.24, .95), (.07, .90), (.10, .68), (.20, .50), (.42, .44)]
    low = [(.66, .50), (.40, .46), (.22, .34), (.26, .16), (.44, .12), (.60, .28)]
    for f in (lambda p: p, flip):
        o += [(f(low), (172, 58, 40), 1), (f([(.56, .42), (.40, .38), (.34, .26), (.46, .22)]), (238, 158, 62), 0),
              (f(up), (226, 92, 44), 1), (f([(.24, .95), (.07, .90), (.10, .68), (.18, .76)]), (58, 40, 46), 0), (f(ell(.33, .70, .085)), (248, 214, 120), .7), (f(ell(.33, .70, .036)), (58, 40, 46), 0)]
    o += [([(.63, .84), (.56, .95), (.45, .99), (.55, .90), (.62, .80)], (58, 40, 46), 0), (flip([(.63, .84), (.56, .95), (.45, .99), (.55, .90), (.62, .80)]), (58, 40, 46), 0),
          (ell(.7, .38, .085, .24), (74, 58, 62), 1), (rect(.625, .775, .38, .42), (238, 158, 62), 0), (rect(.64, .76, .27, .31), (238, 158, 62), 0), (ell(.7, .69, .12, .11, lump=.04), (92, 74, 76), 1)]
    return o + _eyes(.7, .70, .052, .042)


def tidebell():
    bg = (38, 104, 128)
    o = [(rect(0, 1.4, 0, 1), bg, 0)] + _shine(bg, (150, 220, 212)) + [([(0, 0), (1.4, 0), (1.4, .10), (.9, .17), (.4, .08), (0, .16)], (24, 66, 90), 0)]
    for i, (x, c) in enumerate(((.42, 0), (.56, 1), (.70, 0), (.84, 1), (.98, 0))):
        L = [(x + .035 * math.sin(k * 1.25 + i), .46 - k * .05) for k in range(8 - i % 2)]
        o.append(([(a - .030 * (1 - k * .10), b) for k, (a, b) in enumerate(L)] + [(a + .030 * (1 - k * .10), b) for k, (a, b) in enumerate(L)][::-1], ((244, 176, 150), (226, 128, 126))[c], .8))
    o.append((ell(.7, .48, .37, .44, a0=0, a1=180) + [(.33, .42), (.42, .47), (.52, .40), (.61, .47), (.70, .40), (.79, .47), (.88, .40), (.98, .47), (1.07, .42)], (240, 142, 122), 1))
    o += [([(.42, .68), (.52, .82), (.60, .86), (.55, .74), (.47, .62)], (250, 200, 176), 0), (ell(.92, .74, .045), (206, 92, 96), 0), (ell(.82, .84, .03), (206, 92, 96), 0)]
    return o + _eyes(.7, .58, .10, .052) + [(rect(.65, .75, .485, .497), INK, 0)]


def lampowl():
    bg = (30, 44, 78)
    o = [(rect(0, 1.4, 0, 1), bg, 0)] + _shine(bg, (120, 132, 190)) + [(ell(1.14, .78, .12), (232, 226, 190), 0), ([(0, .10), (1.4, .16), (1.4, .24), (0, .19)], (92, 66, 52), .8)]
    w = [(.46, .66), (.32, .48), (.34, .24), (.50, .30)]
    o += [([(.44, .62), (.42, .92), (.58, .84), (.82, .84), (.98, .92), (.96, .62), (.98, .36), (.84, .19), (.56, .19), (.42, .36)], (128, 100, 160), 1), (w, (92, 68, 126), 1), (flip(w), (92, 68, 126), 1)]
    for q in (-1, 1):
        o += [(ell(.7 + q * .125, .66, .125), (246, 204, 92), .8)]
    o += _eyes(.7, .66, .125, .075) + [([(.665, .60), (.735, .60), (.70, .52)], (232, 142, 62), .7)]
    return o + [(rect(.60, .80, .42, .45, .01), (84, 70, 60), .6), (rect(.62, .78, .22, .42, .02), (250, 226, 132), .8), ([(.66, .24), (.74, .24), (.74, .32), (.70, .38), (.66, .32)], (236, 138, 54), 0), (rect(.60, .80, .19, .22, .01), (84, 70, 60), .6)]


def goldhorn():
    bg = (122, 84, 30)
    o = [(rect(0, 1.4, 0, 1), bg, 0)] + _shine(bg, (252, 226, 140))
    for y, a in ((.44, .10), (.32, 0), (.20, -.10)):
        L = [(.52, y), (.34, y + a + .05), (.22, y + a - .08), (.25, y + a - .10), (.36, y + a), (.54, y - .05)]
        o += [(L, (96, 62, 24), .7), (flip(L), (96, 62, 24), .7)]
    h = [(.62, .62), (.48, .70), (.40, .84), (.46, .97), (.50, .97), (.47, .86), (.52, .80), (.58, .86), (.61, .84), (.57, .76), (.68, .70)]
    o += [(h, (250, 214, 104), 1), (flip(h), (250, 214, 104), 1), (ell(.7, .30, .22, .27), (226, 176, 62), 1), ([(.695, .04), (.705, .04), (.705, .54), (.695, .54)], INK, 0)]
    o += [([(.56, .20), (.60, .14), (.60, .44), (.55, .40)], (252, 230, 150), 0), (rect(.52, .88, .48, .60, .05), (198, 146, 44), 1), (ell(.7, .64, .12, .075), (226, 176, 62), 1)]
    return o + _eyes(.7, .65, .062, .036)


def mosshog():
    bg = (146, 176, 120)
    o = [(rect(0, 1.4, 0, 1), bg, 0)] + _shine(bg, (232, 238, 190)) + [([(0, 0), (1.4, 0), (1.4, .20), (0, .24)], (92, 122, 74), 0)]
    for x in (.36, .52, .84, .97):
        o.append((rect(x, x + .10, .12, .36), (92, 66, 52), .9))
    o += [([(.24, .40), (.30, .28), (.60, .24), (1.02, .27), (1.12, .42), (1.08, .62), (.80, .72), (.46, .70), (.28, .58)], (132, 96, 72), 1),
          ([(.24, .52), (.22, .64), (.32, .72), (.36, .82), (.50, .80), (.58, .90), (.70, .82), (.82, .86), (.88, .74), (.84, .62), (.72, .64), (.62, .56), (.50, .62), (.40, .54), (.32, .58)], (74, 132, 70), 1)]
    for x, y in ((.42, .80), (.66, .86)):
        o += [(rect(x - .018, x + .018, y, y + .06), PAPER, .6), (ell(x, y + .055, .055, .05, a0=0, a1=180), (206, 70, 58), .7)]
    o += [([(.90, .66), (.94, .80), (1.02, .68)], (110, 78, 60), .8), (ell(1.06, .48, .17, .18, lump=.03), (150, 110, 84), 1), (ell(1.17, .42, .09, .08), (214, 154, 136), .8), (ell(1.15, .42, .014, .022), INK, 0), (ell(1.20, .42, .014, .022), INK, 0),
          ([(1.05, .34), (1.08, .48), (1.11, .34)], PAPER, .7)]
    return o + _eyes(1.05, .565, .055, .036)


LOOK = {   # border, panel, name
    # border, panel, name; then the foil's second colour and what makes it rare
    'cindermoth': (YELLOW, (240, 150, 100), 'CINDERMOTH'), 'tidebell': (YELLOW, (138, 196, 212), 'TIDEBELL'), 'lampowl': ((36, 32, 44), (62, 52, 84), 'LAMPOWL'),
    'goldhorn': ((222, 178, 70), (250, 222, 130), 'GOLDHORN'), 'mosshog': ((186, 194, 202), (166, 200, 134), 'MOSSHOG')}
CALM = ((206, 214, 208), (214, 190, 160), (178, 204, 220), (222, 200, 206), (198, 210, 168), (210, 204, 226))


def ordinary(i):
    """A quiet one: a plain sky and one small creature of six sorts, two colourings each."""
    r = random.Random(i * 7 + 1)
    c = ((198, 104, 84), (92, 136, 168), (120, 156, 92), (186, 150, 78), (150, 112, 160), (104, 118, 132), (222, 150, 120), (84, 150, 142), (158, 176, 84), (206, 128, 58), (112, 100, 168), (156, 92, 72))[i % 12]
    d, bg = _mix(c, INK, .35), _mix(c, (255, 255, 255), .68)
    o = [(rect(0, 1.4, 0, 1), bg, 0), ([(0, 0), (1.4, 0), (1.4, .24), (.7, .30 + r.uniform(-.04, .04)), (0, .22)], _mix(c, (120, 140, 110), .6), 0)]
    k = i % 6
    if k == 0:                                                                       # a snail
        o += [([(.34, .20), (1.10, .20), (1.10, .44), (1.0, .48), (.94, .32), (.36, .30)], d, .9), (ell(.62, .46, .24), c, 1), (ell(.62, .46, .11), d, .7)]
        e = (1.03, .43, .04, .03)
    elif k == 1:                                                                     # a mushroom that walks
        o += [(rect(.56, .84, .18, .54, .05), PAPER, .9), (ell(.7, .50, .36, .34, a0=0, a1=180), c, 1), (ell(.56, .66, .05), PAPER, 0), (ell(.82, .70, .06), PAPER, 0)]
        e = (.7, .40, .06, .035)
    elif k == 2:                                                                     # a fish
        o += [([(.40, .50), (.20, .72), (.20, .28)], d, .9), (ell(.74, .50, .38, .24), c, 1), ([(.62, .70), (.80, .90), (.92, .68)], d, .9)]
        e = (.94, .56, .05, .036)
    elif k == 3:                                                                     # a stone with a sprout
        o += [([(.36, .18), (1.04, .18), (1.10, .44), (.90, .68), (.54, .70), (.32, .46)], c, 1), ([(.69, .68), (.54, .92), (.74, .84), (.90, .94), (.73, .68)], (96, 150, 80), .9)]
        e = (.7, .46, .09, .045)
    elif k == 4:                                                                     # a cloud
        o += [([(.30, .40), (.26, .56), (.40, .66), (.50, .82), (.72, .84), (.86, .72), (1.06, .70), (1.14, .52), (1.02, .38)], _mix(c, (255, 255, 255), .3), 1)]
        e = (.7, .56, .10, .045)
    else:                                                                            # a worm out of its hole
        o += [(rect(.54, .88, .16, .90, .15), c, 1), (rect(.55, .87, .36, .40), d, 0), (rect(.55, .87, .50, .54), d, 0), (ell(.71, .18, .30, .07), d, .9)]
        e = (.72, .72, .07, .04)
    return o + _eyes(*e)


ART = dict(cindermoth=cindermoth, tidebell=tidebell, lampowl=lampowl, goldhorn=goldhorn, mosshog=mosshog)
POKE = ('charizard', 'blastoise', 'pikachu', 'kangaskhan', 'arceus')      # drawn in cards_poke.py
HIS = POKE[:4]                   # what the King owns. Never an Arceus: he hasn't got one, that is the whole joke (Sam, 27 Dec). His binder and his glass case are filled from these


# ------------------------------------------------------------------------------------------------ the sheets
def _put(items, x, y, k):
    return [([(x + a * k, y + b * k) for a, b in it[0]], it[1], it[2], len(it) > 3 and it[3]) for it in items]


def _s(items):
    return [(tuple(it) + (False,))[:4] for it in items]


FOIL = {'cindermoth': (255, 236, 160), 'tidebell': (190, 240, 236), 'lampowl': (96, 84, 122), 'goldhorn': (255, 240, 178), 'mosshog': (246, 248, 250)}


def _laurel(x, y, r, col):
    """Two sprigs of leaves round a medal."""
    o = []
    for q in (-1, 1):
        for i in range(6):
            a = math.radians(-62 + i * 25)
            u, v = x + q * r * math.cos(a), y + r * math.sin(a)
            o.append((ell(u, v, r * .30, r * .13, rot=math.degrees(a) * q + (90 if q > 0 else -90) + 28 * q, n=10), col, .4))
    return o


@functools.lru_cache(None)
def _rare(which, lvl):
    """A very rare card."""
    W, H = CARD
    border, panel, name = LOOK[which]
    foil, art, full = _mix(border, FOIL[which], .62), ART[which](), which == 'tidebell'
    dark = which == 'lampowl'
    ink, bar = ((250, 226, 150), (30, 28, 38)) if dark else (INK, PAPER)
    o = [(rect(0, W, 0, H, .003), border, 1)]
    if lvl:                                                                       # the foil: hard slants round the border, one flat colour each
        e = .0032
        for i in range(9):
            y = .004 + i * .0098
            for x0, x1 in ((.0004, e), (W - e, W - .0004)):
                o.append(([(x0, y), (x1, y + .0022), (x1, y + .0058), (x0, y + .0036)], foil, 0))
        for i in range(6):
            x = .005 + i * .0098
            for y0, y1 in ((.0004, e), (H - e, H - .0004)):
                o.append(([(x, y0), (x + .0022, y1), (x + .0058, y1), (x + .0036, y0)], foil, 0))
    if dark:
        o.append((rect(.0029, W - .0029, .0029, H - .0029), GOLD, 0))                 # a gold line inside the black
    o.append((rect(.0035, W - .0035, .0035, H - .0035), art[0][1] if full else panel, .7 if lvl else 0))
    if full:                                                                      # the picture runs to the border: water, light, the creature large
        x0, x1, y0, y1 = .0035, W - .0035, .0035, H - .0035
        for a, b, u in ((.10, .28, .55), (.36, .43, .8), (.62, .72, .4)):
            w = x1 - x0
            o.append(([(x0 + w * a, y0), (x0 + w * b, y0), (x0 + w * min(1, b + .27), y1), (x0 + w * min(1, a + .27), y1)], _mix(art[0][1], (150, 220, 212), u), 0))
        o.append(([(x0, y0), (x1, y0), (x1, .017), (.040, .021), (.018, .015), (x0, .020)], (24, 66, 90), 0))
        k = .052
        o += _put(_s(art[5:]), W / 2 - .7 * k, .0270, k)
        if lvl:
            o += [(ell(x, y, r), None, .5) for x, y, r in ((.012, .060, .0018), (.052, .036, .0022), (.049, .066, .0014), (.013, .034, .0013))]
    if lvl:
        o.append((rect(.0055, W - .0055, H - .0135, H - .0055), bar, .6))
        o += word(name, .0075, H - .0120, .0062, .036, ink, bar) if lvl > 1 else [(rect(.0075, .036, H - .0108, H - .0082), ink if dark else (92, 84, 80), 0)]
        o.append((star(W - .0100, H - .0095, .0034, n=5), GOLD, .5))
    if not full:
        k = .0364
        x, y = (W - 1.4 * k) / 2, H - .0155 - k
        o += _put(_s(art if lvl else [q[:2] + (0,) for q in art]), x, y, k)
        o.append((rect(x, x + 1.4 * k, y, y + k), None, .9))
    else:
        y = .0215
    if lvl and which == 'goldhorn':                                                # the trophy: a medal in laurels where the small print would be
        cx, cy = W / 2, .0195
        o += _laurel(cx, cy, .0118, (150, 112, 44)) + [(ell(cx, cy, .0080), (252, 232, 150), .7), (ell(cx, cy, .0066), GOLD, .5)]
        if lvl > 1:
            o += word('1', cx - .0016, cy - .0040, .0092, .0070, INK, GOLD)
        o += [(rect(.0085, .0165, .0085, .0091), GOLD_D, 0), (rect(W - .0165, W - .0085, .0085, .0091), GOLD_D, 0)]
    elif lvl:
        c = (244, 208, 110) if dark else art[0][1]
        txt = (238, 226, 190) if dark else (84, 76, 74)
        if full:
            o.append((rect(.0065, W - .0065, .0062, .0235), PAPER, .6))
        for j, yy in enumerate((y - .0050, y - .0110) if full else (y - .0085, y - .0175)):
            o += [(ell(.0105, yy, .0022), c, .5), (rect(.0165, .036 - .004 * j, yy - .0009, yy + .0009), txt, 0), (rect(W - .0125, W - .0085, yy - .0013, yy + .0013), txt, 0)]
        if lvl > 1 and not full:
            o += [(rect(.0165, .046, yy - .0040, yy - .0034), _mix(panel, txt, .45), 0) for yy in (y - .0085, y - .0175)]
            o += [(rect(.0085, .040, .0070, .0076), _mix(panel, txt, .45), 0)]
    o.append((rect(0, W, 0, H, .003), None, 1))                                   # the outer line again, over the foil
    if lvl > 1 and which == 'cindermoth':                                             # the first printing's stamp, at the picture's lower corner
        cx, cy = .0118, H - .0155 - .0364
        o += [(star(cx, cy, .0056, r1=.78, n=12), (40, 34, 38), .5)]
        o += word('1', cx - .0011, cy - .0029, .0068, .0060, (250, 246, 232), (40, 34, 38))
    return _s(o)


@functools.lru_cache(None)
def _face(which, lvl):
    if which in POKE:
        import cards_poke
        return cards_poke.card(which, lvl)
    if which in LOOK:
        return _rare(which, lvl)
    W, H = CARD
    i = int(which[1:])
    border, panel = ((226, 206, 132), (204, 204, 198))[i % 2], CALM[i % 6]
    o = [(rect(0, W, 0, H, .003), border, 1), (rect(.0035, W - .0035, .0035, H - .0035), panel, .7 if lvl else 0)]
    art = ordinary(i)
    if lvl:
        o += [(rect(.0055, W - .0055, H - .0135, H - .0055), PAPER, .6)]
        o += [(rect(.0075, .028, H - .0108, H - .0082), (92, 84, 80), 0)]
        o += [(ell(W - .0100, H - .0095, .0028), art[0][1], .5)]
    k = .0364 / 1.0
    x, y = (W - 1.4 * k) / 2, H - .0155 - k
    o += _put(_s(art if lvl else [q[:2] + (0,) for q in art]), x, y, k)
    o.append((rect(x, x + 1.4 * k, y, y + k), None, .9))
    if lvl:
        c = art[0][1]
        for j, yy in enumerate((y - .0085, y - .0175)):                               # two lines of what it does: a mark, its name, how hard
            o += [(ell(.0105, yy, .0024), c, .5), (rect(.0165, .036 - .004 * j, yy - .0009, yy + .0009), (84, 76, 74), 0), (rect(W - .0125, W - .0075, yy - .0014, yy + .0014), (84, 76, 74), 0)]
        if lvl > 1:
            o += [(rect(.0165, .046, yy - .0040, yy - .0034), _mix(panel, INK, .4), 0) for yy in (y - .0085, y - .0175)]
            o += [(rect(.0075, W - .0075, .0095, .0100), _mix(panel, INK, .4), 0), (rect(.0075, .034, .0065, .0070), _mix(panel, INK, .4), 0)]
    return _s(o)


def level(px):
    return 0 if px < 500 else 1 if px < 2200 else 2


def face(which, px=3000):
    return _face(which, level(px))


def star(x, y, r, r1=.42, n=8, rot=90.):
    return [(x + (r if i % 2 == 0 else r * r1) * math.cos(math.radians(rot + 180 * i / n)), y + (r if i % 2 == 0 else r * r1) * math.sin(math.radians(rot + 180 * i / n))) for i in range(2 * n)]


def back(px=3000):
    """The blue back: a pale border and our own gold compass star over crossed bands."""
    W, H = CARD
    b, l_ = (44, 74, 132), (88, 124, 178)
    o = [(rect(0, W, 0, H, .003), (214, 220, 226), 1), (rect(.0035, W - .0035, .0035, H - .0035), b, .7)]
    if level(px):
        o += [([(.0035, .012), (.0035, .026), (W - .0035, H - .012), (W - .0035, H - .026)], l_, 0), ([(W - .0035, .012), (W - .0035, .026), (.0035, H - .012), (.0035, H - .026)], l_, 0)]
    return _s(o + [(ell(W / 2, H / 2, .0205), b, .8), (star(W / 2, H / 2, .0185), GOLD, .8), (ell(W / 2, H / 2, .0045), PAPER, .6)])


def slab(which, px=3000, turned=False):
    """A card in its hard grading case: clear plastic, a label over it with its mark, the card in a frosted well."""
    W, H = SLAB
    o = [(rect(0, W, 0, H, .004), (208, 220, 224), 1), (rect(.0035, W - .0035, .0035, H - .0035, .003), (232, 238, 238), .6)]
    o += [(rect(.0065, W - .0065, H - .0275, H - .0070), (250, 248, 242), .8), (rect(.0065, W - .0065, H - .0275, H - .0245), (176, 46, 50), 0), (rect(.0065, W - .0065, H - .0100, H - .0070), (176, 46, 50), 0)]
    if level(px) and not turned:
        o += [(rect(.0100, .040, H - .0150, H - .0130), (84, 76, 74), 0), (rect(.0100, .034, H - .0185, H - .0170), (150, 142, 138), 0), (rect(.0100, .030, H - .0220, H - .0205), (150, 142, 138), 0)]
        o += word('10', W - .0220, H - .0220, .0105, .013, INK, (250, 248, 242))
    elif level(px):
        o.append((star(W / 2, H - .0172, .0062), GOLD, .5))
    o = _s(o) + _put(back(px) if turned else face(which, px), (W - CARD[0]) / 2, .0085, 1.)
    return o + _s([([(.0046, .020), (.0046, .046), (.0074, .056), (.0074, .030)], (250, 252, 252), 0)])      # one hard-edged glint down the plastic beside the card


def cover(px=1200, turned=False, pull=True):
    """The binder shut: dark red leather, a stitched edge, two gold tooled lines with corner leaves, a gold star ball, the spine's crease on its left (turned: its back, plain, the spine on the right)."""
    W, H = BINDER
    o = [(rect(0, W, 0, H, .012), LEATHER, 1), (rect(0, .026, .006, H - .006, .004), LEATHER_D, .8)]
    if px > 260:
        for a, b in (((.034, .007), (W - .007, .007)), ((W - .007, .007), (W - .007, H - .007)), ((W - .007, H - .007), (.034, H - .007))):          # the stitches
            L = math.hypot(b[0] - a[0], b[1] - a[1])
            n = int(L / .0085)
            o += [([(a[0] + (b[0] - a[0]) * (i + q) / n, a[1] + (b[1] - a[1]) * (i + q) / n) for q in (.2, .75)], (214, 150, 128), .7, True) for i in range(n)]
    if not turned:
        for m, w in ((.020, 1.4), (.027, .8)):
            o.append((rect(.026 + m, W - m, m, H - m) + [(.026 + m, m)], GOLD, w, True))
        for sx, x in ((1, .062), (-1, W - .036)):
            for sy, y in ((1, .036), (-1, H - .036)):
                o += [([(x, y), (x + sx * .034, y + sy * .006), (x + sx * .012, y + sy * .013)], GOLD, 0), ([(x, y), (x + sx * .006, y + sy * .034), (x + sx * .013, y + sy * .012)], GOLD, 0)]
        cx, cy = .026 + (W - .026) / 2, H * .53
        o += [(ell(cx, cy, .056, n=40), GOLD, .9), (ell(cx, cy, .049, n=40), LEATHER_D, .7), (star(cx, cy, .045), GOLD, .8), (ell(cx, cy, .013), PAPER, .8), (ell(cx, cy, .007), GOLD, .6)]
    o += [] if not pull else [(rect(.040, .052, -.004, .009), GOLD_D, .7), (rect(.038, .054, -.036, -.003, .005), GOLD, .9), (ell(.046, -.027, .003), LEATHER_D, .5)]      # the zip's gold pull, by the spine
    if turned:
        o = [([(W - a, b) for a, b in it[0]],) + tuple(it[1:]) for it in o]
    return _s(o)


HIS18 = ('rayquaza', 'mudkip', 'mewtwo', 'espeon', 'mew', 'charizard', 'umbreon', 'illustrator', 'raichu',                     # the open binder's left page, top left first ...
         'magikarp', 'kangaskhan', 'psyduck', 'gyarados', 'chansey', 'lugia', 'gengar', 'venusaur', 'blastoise')             # ... and its right. Sam's own choice and order, 27 Dec. Never an Arceus
_ATLAS = []


def picture(name):
    """One of the King's 18 finished cards, RGBA, 240 x 330 (references/props/royal-library-cards/his-18-cards.png: six to a row)."""
    if not _ATLAS:
        import os
        import numpy as np
        from PIL import Image
        _ATLAS.append(np.asarray(Image.open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'references', 'props', 'royal-library-cards', 'his-18-cards.png')).convert('RGBA')))
    i = HIS18.index(name)
    return _ATLAS[0][(i // 6) * 330:(i // 6 + 1) * 330, (i % 6) * 240:(i % 6 + 1) * 240]


def pocketful(first):
    """Which nine cards are on a page: rare ones among quiet ones, no two neighbours alike (nor across the spine)."""
    P = {0: ('n0', 'blastoise', 'n1', 'n2', 'n3', 'charizard', 'pikachu', 'n4', 'n5'), 1: ('n9', 'kangaskhan', 'n6', 'n11', 'n8', 'n7', 'n0', 'n10', 'n2'),
         2: ('n3', 'n8', 'n5', 'pikachu', 'n10', 'n1', 'n6', 'kangaskhan', 'n2'), 3: ('n4', 'charizard', 'n7', 'n9', 'n0', 'blastoise', 'n11', 'n2', 'n8')}
    return P[first % 4]


def page(px=1200, first=0, his=False):
    """One page of nine. his: the King's 18 finished cards, laid in as pictures (pages 0 and 1; only on a set piece: `lay` with its img)."""
    W, H = PAGE
    o = [(rect(0, W, 0, H, .003), (46, 48, 56), .9)]
    pw, ph = W / 3, H / 3
    for i, c in enumerate(pocketful(first)):
        x, y = (i % 3) * pw, (2 - i // 3) * ph
        if his and first < 2:
            x0, y0 = x + (pw - CARD[0]) / 2, y + (ph - CARD[1]) / 2 - .002
            o.append(([(x0, y0), (x0 + CARD[0], y0), (x0 + CARD[0], y0 + CARD[1]), (x0, y0 + CARD[1])], ('picture', HIS18[first * 9 + i]), 0))
            continue
        o += _put(face(c, px), x + (pw - CARD[0]) / 2, y + (ph - CARD[1]) / 2 - .002, 1.)
    for i in (1, 2):
        o += [([(i * pw, .002), (i * pw, H - .002)], (112, 116, 128), .7, True), ([(.002, i * ph), (W - .002, i * ph)], (112, 116, 128), .7, True)]
    return _s(o)


def spread(px=1200, first=0, his=False):
    """The binder lying open, seen square on: two leather covers, the zip round them, two pages of nine, the gold pull at the foot of the spine."""
    W, H = 2 * BINDER[0] + SPINE, BINDER[1]
    o = [(rect(0, W, 0, H, .012), LEATHER, 1), (rect(.015, W - .015, .012, H - .012, .007), (38, 34, 38), .7), (rect(BINDER[0], BINDER[0] + SPINE, .006, H - .006), LEATHER_D, .7)]
    if px > 700:
        for i in range(int(W / .010)):                                                # the zip's gold teeth, top and bottom
            x = .020 + i * .010
            if x < W - .024 and not BINDER[0] - .002 < x < BINDER[0] + SPINE + .002:
                o += [(rect(x, x + .005, y, y + .0035), GOLD_D, 0) for y in (.0135, H - .0170)]
    y = (H - PAGE[1]) / 2
    o = _s(o) + _put(page(px, first, his), BINDER[0] - PAGE[0] - .004, y, 1.) + _put(page(px, first + 1, his), BINDER[0] + SPINE + .004, y, 1.)
    x = BINDER[0] + SPINE / 2
    return o + _s([(rect(x - .003, x + .003, -.004, .010), GOLD_D, .7), (rect(x - .008, x + .008, -.036, -.003, .005), GOLD, .9), (ell(x, -.027, .003), LEATHER_D, .5)])


def _lay_picture(F, img, ring, name):
    """A finished card laid in the pocket's own perspective (ring: bottom left, bottom right, top right, top left). Warped three times too big and shrunk, so its lines stay clean."""
    import cv2
    import numpy as np
    from PIL import Image
    q = F.two_pts(ring)
    if len(q) < 4:
        return
    dst, art = np.float32([F.p.cam.P(*c) for c in q]), picture(name)
    x0, y0 = np.floor(dst.min(0)).astype(int) - 1
    x1, y1 = np.ceil(dst.max(0)).astype(int) + 2
    if x1 <= 0 or y1 <= 0 or x0 >= img.size[0] or y0 >= img.size[1]:
        return
    import setparts
    if setparts.LETTERS[0] is not None:                                                # the card has its own rough line: the set's wobble leaves its picture and its name alone (rustic.small)
        setparts.LETTERS[0].append(('#' + name, float(np.ptp(dst[:, 1])), tuple(float(v) for v in dst.mean(0))))
    n, H, W = 3, *art.shape[:2]
    M = cv2.getPerspectiveTransform(np.float32([[0, H], [W, H], [W, 0], [0, 0]]), (dst - np.float32([x0, y0])) * n)
    u = cv2.warpPerspective(art, M, (int(x1 - x0) * n, int(y1 - y0) * n), flags=cv2.INTER_AREA)
    u = Image.fromarray(cv2.resize(u, (int(x1 - x0), int(y1 - y0)), interpolation=cv2.INTER_AREA))
    img.paste(u.convert(img.mode), (int(x0), int(y0)), u.getchannel('A'))


def lay(F, at, items, k=1., img=None):
    """A list on a face of a set piece: at(s, t) as places_furniture.Fr.on gives it. img: the page, when a card among them is a picture."""
    for pts, col, w, open_ in items:
        if col and col[0] == 'picture':
            _lay_picture(F, img, [at(*q) for q in pts], col[1])
            continue
        if open_:
            F.line([at(*q) for q in pts], col, 1.1 * w * k)
        else:
            F.poly([at(*q) for q in pts], col, INK if w else col, 1.2 * w * k if w else .5)          # a shape with no line is edged in its own colour, so its edge is smooth


# ------------------------------------------------------------------------------------------------ in a hand (blocks_poses' own _prop places them)
WORDS = {'card': RARE + POKE + ('shown',), 'slab': RARE + POKE + ('shown',), 'binder': ('open', 'shown')}


def _hold(S, G, sd, how, items, w, h, y0, side=.66):
    """Laid over the circle hand. From the side it is turned a little to us, so that it reads as a card and not a stick."""
    import cv2
    import numpy as np
    import blocks_poses as BP
    at, o, k = BP._prop(S, G, sd, how)
    c = np.zeros(2)
    if how.get('two') and not G['side']:
        c = (G['handL'] + G['handR']) / 2 - G['hand' + sd]
    f = side if G['side'] else 1.
    for pts, col, lw, open_ in items:
        q = np.asarray(pts, float)
        q = np.stack([(q[:, 0] - w / 2) * f, q[:, 1] + y0 + (q[:, 0] - w / 2) * (.16 * G['face'] if G['side'] else 0)], 1)
        d = S.pt(at(q) + c)
        if col is not None and not open_:
            cv2.fillPoly(S.im, [np.round(d * 16).astype(np.int32)], tuple(int(v) for v in col), cv2.LINE_AA, 4)
        if open_:
            S.stroke(d, .7 * lw, col)
        elif lw:
            S.stroke(d, .8 * lw, closed=True)


def _seen(G, how):
    """Whether its face is towards us: he looks at it himself (we see its back from the front), or shows it (`shown`)."""
    return (G['view'] != 'front') != ('shown' in how.get('words', ())) or G['side']


def _which(how):
    return next((w for w in how.get('words', ()) if w in RARE + POKE), 'cindermoth')


def card(S, G, sd, how):
    px = S.px / S.ss
    _hold(S, G, sd, how, face(_which(how), px) if _seen(G, how) else back(px), *CARD, -.012)


def slab_held(S, G, sd, how):
    _hold(S, G, sd, how, slab(_which(how), S.px / S.ss, turned=not _seen(G, how)), *SLAB, -.020)


def binder(S, G, sd, how):
    """Shut: upright in one hand, its cover to us. `open` (both hands): its pages to him, so we see the covers; `open shown`: turned to us."""
    import blocks_poses as BP
    px = S.px / S.ss
    if 'open' not in how.get('words', ()):
        if how.get('two') and sd == 'L' and not G['side']:
            return
        _hold(S, G, sd, how, cover(px), *BINDER, -.05)
    else:
        if (how.get('two') and sd == 'L' and not G['side']) or (G['side'] and sd != G['near']):
            return
        W = 2 * BINDER[0] + SPINE
        if _seen(G, how):
            it = spread(px)
        else:                                                       # its outside: the back cover, the spine, the front cover
            it = _put(cover(px, turned=True, pull=False), 0, 0, 1.) + _s([(rect(BINDER[0] - .002, BINDER[0] + SPINE + .002, 0, BINDER[1]), LEATHER_D, .9)]) + _put(cover(px, pull=False), BINDER[0] + SPINE, 0, 1.) + _s([(rect(W / 2 - .008, W / 2 + .008, -.036, -.001, .005), GOLD, .9)])
        _hold(S, G, sd, how, it, W, BINDER[1], -.05, side=.30)
    if not how.get('free'):
        BP._thumbs(S, G, sd, how.get('two'))


HELD = {'card': card, 'slab': slab_held, 'binder': binder}
