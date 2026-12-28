#!/usr/bin/env python3
"""MAP  blocks_reporters: six reporters seen from behind along the bottom of the press room picture (First Strike shots 3 and 5; Sam, 28 Dec: "no hands up"). Heads and shoulders only, each an invented
person with their own build, hair and clothes, drawn as flat paper pieces: shoulders, then neck and head. Nobody raises a hand: there is no drawing of one here.

  extra(t, mood, turn) ... for a film's extra(t): [(metres from the camera, draw(img), what tells one drawing from the next)]
        t      seconds since the shot began
        mood   'watch': small shifts, heads that tilt, one who takes notes (shot 3) | 'still': slower, nobody writes (shot 5)
        turn   seconds into the shot when the grey-haired man and the woman on his right turn to each other, raise their eyebrows and turn back (None: never)
  WHO .................... the six: where they sit (x, metres; row), how high, and their drawing
  pose(i, t, mood) ....... that person's lean, sway and tilt at t: held poses, eased, each on their own clock, so no two move in step

Made for the view `podium` (up 1.6, horizon 772, lens 2880, the lens at 0 0). Any time can be drawn alone. Drawn in metres (y up from the base of the neck) on a strip SS times too big, then laid on the page.
The rough line goes with each piece (rustic.thing), so an edge never crawls.
"""
import math
import random

import cv2
import numpy as np
from PIL import Image

import houseline
import rustic
from body import INK

UP, HORIZON, LENS = 1.6, 772., 2880.              # the view `podium`
BACK, FRONT = 3.25, 2.75                          # how far off the two rows sit
TOP, SS = 1440, 3                                 # the strip of the page they are on; how many times too big it is drawn
LILAC = (146, 122, 160)                           # the note-taker's cardigan
PEN = 2.3                                         # an outline, dots of the finished page: First Strike's own width. A new film's: houseline.py


class Strip:
    """The bottom of the page, SS times too big, with a person's own metres laid on it."""

    def __init__(self, img):
        self.k = img.width / 1080
        self.box = (0, int(TOP * self.k), img.width, img.height)
        a = np.asarray(img.convert('RGB').crop(self.box))
        self.im = cv2.resize(a, None, fx=SS, fy=SS, interpolation=cv2.INTER_NEAREST).copy()
        self.H, self.W = self.im.shape[:2]
        self.ss, self.page = SS, self.k
        self.at(0, 0, 1000.)

    def at(self, X, Y, ppm, turn=0., dx=0., dy=0.):
        """(X, Y): where the neck's base is, dots of the page; ppm: dots to a metre; turn: degrees clockwise."""
        self.o, self.px, self.g = (X, Y), ppm * SS * self.k, math.radians(turn)
        self.d = dx, dy

    def pt(self, p):
        p = np.asarray(p, float)
        c, s = math.cos(self.g), math.sin(self.g)
        x, y = p[..., 0] * c + p[..., 1] * s + self.d[0], -p[..., 0] * s + p[..., 1] * c + self.d[1]
        return np.stack([self.o[0] * SS * self.k + x * self.px, (self.o[1] - TOP) * SS * self.k - y * self.px], -1)

    def poly(self, P, fill, line=INK, w=1.):
        q = np.round(self.pt(P) * 16).astype(np.int32)
        if fill is not None:
            cv2.fillPoly(self.im, [q], fill, cv2.LINE_AA, 4)
        if line is not None:
            cv2.polylines(self.im, [q], True, line, max(1, round(houseline.line(PEN * w, PEN, SS * self.k))), cv2.LINE_AA, 4)

    def line(self, P, w=.6, col=INK):
        cv2.polylines(self.im, [np.round(self.pt(P) * 16).astype(np.int32)], False, col, max(1, round(houseline.line(PEN * w, PEN, SS * self.k, True))), cv2.LINE_AA, 4)

    def clip(self, P, fn):
        """What fn draws, only inside the shape P."""
        was = self.im.copy()
        fn()
        m = np.zeros(self.im.shape[:2], np.uint8)
        cv2.fillPoly(m, [np.round(self.pt(P) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
        self.im[m == 0] = was[m == 0]


def curve(P, n=7, closed=True):
    """A smooth line through P."""
    m, out = len(P), []
    for i in range(m if closed else m - 1):
        g = (lambda k: P[k % m]) if closed else (lambda k: P[min(max(k, 0), m - 1)])
        a, b, c, d = (np.asarray(g(i + q), float) for q in (-1, 0, 1, 2))
        for j in range(n):
            t = j / n
            out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out if closed else out + [np.asarray(P[-1], float)])


def tufts(P, n=16, out=.0045, seed=1):
    """The line P with short uneven tufts of hair along it, instead of a clean cut."""
    r, P = random.Random(seed), np.asarray(P, float)
    L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    u = np.linspace(0, L[-1], 2 * n + 1)
    Q = np.stack([np.interp(u, L, P[:, i]) for i in (0, 1)], 1)
    d = np.gradient(Q, axis=0)
    m = np.stack([-d[:, 1], d[:, 0]], 1) / (np.hypot(*d.T)[:, None] + 1e-9)
    k = np.array([0. if i % 2 == 0 else out * r.uniform(.5, 1.3) for i in range(len(Q))])
    return Q + m * k[:, None]


def dark(c, k=.8):
    return tuple(int(v * k) for v in c)


def both(P):
    """Right half (top to bottom, x > 0) and its mirror image, a touch uneven."""
    return list(P) + [(-x * 1.02, y - .002) for x, y in reversed(P)]


# ------------------------------------------------------------------------------------------------ pieces they share
def shoulders(S, wide, slope, col, neck=.075):
    """Shoulders and back down to the bottom of the page."""
    P = [(neck, .045), (neck + .55 * (wide * .62 - neck), .020), (wide * .62, -.012 - slope * .3), (wide * .88, -.045 - slope), (wide, -.13 - slope), (wide * 1.05, -.30), (wide * 1.03, -.60)]
    R = [(-x * (1.02 if i % 2 else .99), y - (.006 if i % 3 else -.004)) for i, (x, y) in enumerate(P)]
    nape = curve([(-neck, .045), (-neck * .55, .030), (0, .024), (neck * .55, .030), (neck, .045)], 5, False)      # we look a little down on it: the neck stands inside this dip
    P = np.vstack([curve(P, closed=False), curve(R, closed=False)[::-1], nape])
    S.poly(P, col)
    return P


def collar(S, x, col, top=.050, dip=.026, high=.042, ribs=0):
    """A collar round the back of the neck, in front of it: a band that dips in the middle, its ends going round to the front. x: half the neck's width there."""
    up = curve([(-x, top), (-x * .6, dip + .008), (0, dip), (x * .6, dip + .008), (x, top)], 6, False)
    lo = curve([(x * 1.26, top - high * .75), (x * .75, dip - high * .92), (0, dip - high), (-x * .75, dip - high * .92), (-x * 1.26, top - high * .75)], 6, False)
    S.poly(np.vstack([up, lo]), col)
    for i in range(ribs):
        j = int((i + 1) * (len(up) - 1) / (ribs + 1))
        S.line([up[j], lo[::-1][j]], .4, dark(col, .62))


def neck(S, w, skin, low=-.03):
    """Drawn BEFORE the clothes (each person's `neck` in WHO), so a collar always goes round in front of it: painted with the head it lay on top of the cardigan and ended in a flat cut (Sam, 28 Dec)."""
    S.poly([(-w, .10), (w, .10), (w * 1.12, low), (-w * 1.12, low)], tuple(v - 6 for v in skin))      # a shade off the head's skin: where the two were one colour, thing() did not count the head as painted there and the neck's line came through a cheek


def ears(S, x, y, skin, size=1.):
    for s in (-1, 1):
        S.poly(curve([(s * (x - .006), y + .034 * size), (s * (x + .020 * size), y + .030 * size), (s * (x + .024 * size), y), (s * (x + .010 * size), y - .034 * size), (s * (x - .006), y - .030 * size)], 5), skin)


# ------------------------------------------------------------------------------------------------ the six
def ann_body(S, a):
    """Left, back row: lilac cardigan with a ribbed neck."""
    c = LILAC
    shoulders(S, .205, .02, c, .070)
    collar(S, .070, dark(c, .86), ribs=9)
    S.line([(-.160, -.06), (-.176, -.20), (-.172, -.40)], .55)
    S.line(curve([(.138, -.062), (.150, -.13), (.147, -.22)], 5, False), .55)


def ann_head(S, a):
    """Dark brown hair pulled into a low bun, small gold earrings."""
    skin, h = (214, 166, 132), (74, 50, 40)
    ears(S, .112, .165, skin, .9)
    for s in (-1, 1):
        S.poly(curve([(s * .124, .128), (s * .133, .118), (s * .124, .106), (s * .116, .118)], 4), (206, 164, 74), INK, .6)
    S.poly(curve(both([(0.012, .342), (.066, .330), (.106, .286), (.122, .222), (.114, .150), (.086, .092), (.046, .066)])), h)
    for x in (-.075, -.038, .004, .044, .080):                                        # combed back and down to the bun
        S.line(curve([(x * 1.15, .300 - abs(x) * .5), (x * 1.05, .20), (x * .45, .115)], 5, False), .45, dark(h, .55))
    S.poly(curve([(-.004, .136), (.040, .128), (.062, .092), (.052, .048), (.010, .026), (-.036, .036), (-.060, .070), (-.046, .118)]), dark(h, .92))
    S.line(curve([(-.030, .100), (.010, .108), (.036, .080), (.018, .054), (-.012, .062)], 5, False), .45, dark(h, .5))


def bob_body(S, a):
    """Middle, back row: a broad man in a navy jacket, white shirt collar."""
    c = (58, 72, 104)
    shoulders(S, .285, .0, c, .090)
    collar(S, .092, (232, 230, 224), .060, .036, .040)
    collar(S, .098, dark(c, .86), .046, .018, .056)
    S.line([(0, -.040), (.004, -.60)], .55)
    for s in (-1, 1):
        S.line(curve([(s * .205, -.035), (s * .190, -.13), (s * .204, -.30)], 5, False), .55)


def bob_head(S, a):
    """Bald on top, a grey fringe of hair round the back, glasses. a['look'] 0: from behind; 1: part of the way round to his right; 2: side on, looking at his neighbour."""
    skin, h, look = (222, 172, 146), (150, 148, 146), a.get('look', 0)
    if look == 0:
        ears(S, .120, .170, skin, 1.1)
        S.poly(curve(both([(.010, .322), (.064, .312), (.106, .270), (.124, .210), (.116, .130), (.080, .070), (.030, .052)])), skin)
        S.poly(np.vstack([curve([(.106, .276), (.126, .222), (.126, .165), (.112, .110), (.076, .062), (.028, .048), (-.030, .046), (-.078, .062), (-.114, .112), (-.128, .168), (-.127, .224), (-.108, .274)], closed=False), tufts(curve([(-.108, .274), (-.080, .254), (-.044, .238), (0, .232), (.044, .238), (.080, .254), (.106, .276)], closed=False), 8)]), h)
        for x in (-.104, -.074, -.040, -.006, .030, .064, .098):                          # combed straight down
            S.line(curve([(x, .212 + abs(x) * .35), (x * 1.02, .15), (x * .86, .078)], 5, False), .42, dark(h, .62))
        S.line(curve([(-.040, .020), (0, .012), (.042, .021)], 4, False), .5, dark(skin, .6))
        for s in (-1, 1):
            S.line([(s * .118, .196), (s * .142, .200)], 1.1, (44, 40, 44))
        return
    if look == 1:                                                                     # his far cheek and the arm of his glasses come round
        S.poly(curve([(.030, .322), (.082, .304), (.114, .262), (.126, .214), (.128, .176), (.120, .120), (.098, .072), (.050, .050), (-.030, .050), (-.082, .074), (-.114, .130), (-.120, .206), (-.100, .272), (-.050, .314)]), skin)
        S.poly(np.vstack([curve([(-.112, .268), (-.127, .186), (-.117, .124), (-.084, .064), (-.040, .046), (.008, .056)], closed=False)[::1], curve([(.008, .056), (.034, .110), (.046, .200), (.030, .256)], closed=False), tufts(curve([(.030, .256), (-.010, .240), (-.060, .246), (-.112, .268)], closed=False)[::-1], 6)[::-1]]), h)
        for x in (-.094, -.060, -.026, .006):
            S.line(curve([(x - .004, .214), (x, .150), (x + .008, .084)], 4, False), .42, dark(h, .62))
        S.line([(.058, .196), (.130, .204)], 1.1, (44, 40, 44))
        S.poly(curve([(.046, .206), (.070, .200), (.076, .168), (.060, .132), (.044, .140), (.040, .176)], 5), skin)
        S.line(curve([(.054, .188), (.064, .172), (.056, .152)], 4, False), .45)
        return
    F = [(-.030, .322), (.030, .318), (.074, .292), (.096, .252), (.100, .226), (.106, .212), (.136, .168), (.134, .154), (.112, .148), (.116, .132), (.108, .124), (.112, .110), (.104, .098), (.104, .070), (.084, .050), (.030, .046), (-.060, .056)]
    B = [(-.100, .110), (-.122, .180), (-.112, .250), (-.076, .302)]
    S.poly(curve(F + B, 5), skin)                                                     # side on: brow, nose, shut mouth, chin
    S.poly(np.vstack([curve([(-.116, .252), (-.127, .176), (-.102, .106), (-.064, .052), (-.024, .066)], closed=False), curve([(-.024, .066), (-.010, .110), (.002, .150), (.030, .172), (.034, .214), (.012, .244)], closed=False), tufts(curve([(-.116, .252), (-.070, .238), (-.028, .234), (.012, .244)], closed=False), 6)[::-1]]), h)
    for x in (-.098, -.070, -.040):
        S.line(curve([(x, .226), (x + .002, .160), (x + .018, .094)], 4, False), .42, dark(h, .62))
    S.poly(curve([(-.018, .206), (.010, .204), (.020, .172), (.006, .134), (-.012, .138), (-.020, .172)], 5), skin)
    S.line(curve([(-.006, .190), (.008, .174), (-.002, .152)], 4, False), .45)
    eye = np.array([(.100, .199), (.1015, .190), (.099, .181), (.086, .182), (.070, .188), (.084, .196)])
    S.poly(eye, (234, 229, 216), None)                                                # a flat eye side on: a wedge, open at the front, the lid a little low
    S.clip(eye, lambda: S.poly([(.098 + .0055 * math.cos(g), .190 + .0095 * math.sin(g)) for g in np.linspace(0, 6.28, 15)[:-1]], (62, 50, 46), None))
    S.line([(.068, .189), (.084, .198), (.103, .200)], .85)
    S.line([(.074, .186), (.088, .181), (.099, .180)], .45)
    b = a.get('brow', 0.)
    S.line(curve([(.058, .226 + .012 * b), (.080, .234 + .020 * b), (.101, .226 + .017 * b)], 4, False), 1.7, (112, 108, 106))
    if b > .5:                                                                        # the brow it pushes up
        S.line(curve([(.064, .272), (.080, .276), (.092, .272)], 4, False), .5)
    S.line(curve([(.080, .112), (.094, .115), (.109, .121)], 4, False), .7)
    S.line([(.006, .206), (.056, .206)], .9, (44, 40, 44))                             # thin round-cornered glasses
    S.line(np.vstack([curve([(.058, .212), (.084, .216), (.106, .208), (.108, .186), (.100, .168), (.074, .166), (.058, .178)], 5), [(.058, .212)]]), .8, (44, 40, 44))


def cass_body(S, a):
    """Right, back row: a burgundy blazer."""
    c = (134, 52, 66)
    shoulders(S, .240, .015, c)
    collar(S, .078, dark(c, .84), .048, .024, .060)
    S.line([(.002, -.036), (0, -.60)], .55)
    for s in (-1, 1):
        S.line(curve([(s * .172, -.045), (s * .158, -.14), (s * .168, -.32)], 5, False), .55)


def cass_head(S, a):
    """A full round head of curls, long earrings. a['look'] as Bob's, but to her left: they look at each other."""
    skin, h, look = (122, 80, 60), (46, 36, 36), a.get('look', 0)
    if look:
        return cass_side(S, a, skin, h, look)
    for s in (-1, 1):
        S.line([(s * .096, .108), (s * .098, .070)], .8, (206, 164, 74))
        S.poly(curve([(s * .098, .074), (s * .112, .056), (s * .098, .036), (s * .084, .056)], 4), (206, 164, 74), INK, .6)
    r = random.Random(4)
    P = []
    for i in range(22):                                                               # an uneven, bumpy edge
        g = 2 * math.pi * i / 22
        k = (1.05 if i % 2 else .965) + r.uniform(-.02, .02)
        P.append((.152 * k * math.cos(g), .206 + (.146 if math.sin(g) > 0 else .124) * k * math.sin(g)))
    S.poly(curve(P, 5), h)
    for x, y in ((-.095, .285), (-.040, .305), (.020, .295), (.080, .290), (-.115, .225), (-.062, .245), (-.005, .240), (.052, .238), (.112, .222),
                 (-.092, .170), (-.036, .185), (.024, .178), (.084, .165), (-.060, .120), (.000, .118), (.056, .115)):      # curls: small even hooks, no two alike
        q, w = r.uniform(-.5, .5), r.uniform(.011, .016)
        S.line(curve([(x + w * math.cos(q + g), y + w * math.sin(q + g)) for g in (0., .9, 1.8, 2.7, 3.5)], 4, False), .5, (84, 68, 64))


def cass_side(S, a, skin, h, look):
    """Cass part of the way round (1) or side on (2). Written facing right, drawn facing left."""
    L = lambda P: [(-x, y) for x, y in P]                                             # noqa: E731
    r = random.Random(4)
    if look == 1:
        S.poly(curve(L([(.060, .300), (.112, .262), (.132, .214), (.134, .176), (.126, .118), (.098, .072), (.050, .056), (.020, .150)])), skin)
        c, wide = -.022, .134
    else:
        F = [(-.010, .310), (.052, .300), (.086, .270), (.098, .236), (.098, .214), (.105, .196), (.123, .166), (.121, .153), (.107, .147), (.120, .134), (.121, .124), (.111, .118), (.118, .108), (.111, .096),
             (.106, .078), (.086, .056), (.040, .052), (-.040, .070)]
        S.poly(curve(L(F + [(-.080, .160), (-.070, .260)]), 5), skin)                  # brow, nose, full lips shut, chin
        c, wide = -.052, .118
    P = []
    for i in range(22):                                                               # the same bumpy curls, gone round with her head
        g = 2 * math.pi * i / 22
        k = (1.05 if i % 2 else .965) + r.uniform(-.02, .02)
        x, y = c + wide * k * math.cos(g), .206 + (.146 if math.sin(g) > 0 else .124) * k * math.sin(g)
        if look == 2 and math.cos(g) > .2:                                            # they stand up over her forehead and stop before the ear
            x = c + wide * k * math.cos(g) * (1. + .30 * max(0., math.sin(g))) - .030 * max(0., -math.sin(g))
            x = min(x, .034 + .55 * max(0., y - .245))                                    # clear of her brow
        P.append((x, y))
    S.poly(curve(L(P), 5), h)
    for x, y in ((-.115, .285), (-.062, .312), (-.004, .306), (-.140, .222), (-.084, .245), (-.030, .252), (-.112, .165), (-.056, .186), (-.080, .116)):
        q, w = r.uniform(-.5, .5), r.uniform(.011, .016)
        S.line(curve(L([(x + w * math.cos(q + g), y + w * math.sin(q + g)) for g in (0., .9, 1.8, 2.7, 3.5)]), 4, False), .5, (84, 68, 64))
    if look == 1:
        return
    S.poly(curve(L([(-.006, .196), (.018, .198), (.028, .172), (.016, .140), (-.002, .142), (-.010, .170)]), 5), skin)
    S.line(curve(L([(.004, .186), (.017, .174), (.008, .154)]), 4, False), .45)
    S.line(L([(.008, .138), (.010, .098)]), .8, (206, 164, 74))
    S.poly(curve(L([(.010, .102), (.024, .084), (.010, .064), (-.004, .084)]), 4), (206, 164, 74), INK, .6)
    b = a.get('brow', 0.)
    eye = np.array(L([(.093, .198), (.0945, .188), (.092, .178), (.078, .179), (.062, .186), (.076, .196)]))
    S.poly(eye, (234, 229, 216), None)
    S.clip(eye, lambda: S.poly(L([(.091 + .0055 * math.cos(g), .188 + .0095 * math.sin(g)) for g in np.linspace(0, 6.28, 15)[:-1]]), (48, 34, 30), None))
    S.line(L([(.058, .188), (.076, .198), (.097, .201)]), 1.1)
    S.line(L([(.066, .183), (.080, .178), (.092, .177)]), .45, dark(skin, .55))
    S.line(curve(L([(.052, .222 + .012 * b), (.072, .232 + .020 * b), (.095, .224 + .018 * b)]), 4, False), 1.6, (34, 26, 26))
    S.line(curve(L([(.088, .120), (.102, .121), (.114, .122)]), 4, False), .7, dark(skin, .4))


def dee_body(S, a):
    """Left, front row: a green roll-neck jumper."""
    shoulders(S, .225, .0, (92, 124, 92), .080)


def dee_head(S, a):
    """Short ginger hair to the ears, parted, a bare nape, the roll of her jumper round it."""
    skin, h, c = (232, 190, 166), (168, 84, 44), (92, 124, 92)
    S.poly(curve([(-.066, .066), (0, .058), (.066, .067), (.074, .040), (.070, -.010), (0, -.020), (-.070, -.010), (-.075, .040)], 5), dark(c, .9))
    for x in (-.045, -.022, .002, .026, .048):
        S.line([(x, .050), (x, -.004)], .42, dark(c, .55))
    ears(S, .116, .150, skin, .9)
    S.poly(np.vstack([curve([(.004, .345), (.066, .334), (.110, .290), (.129, .225), (.130, .160)], closed=False),
                      tufts(curve([(.130, .160), (.112, .126), (.062, .098), (0, .092), (-.060, .099), (-.108, .128), (-.130, .162)], closed=False), 7, .007, 3),
                      curve([(-.130, .162), (-.129, .225), (-.108, .292), (-.060, .336)], closed=False)]), h)
    S.line(curve([(.022, .342), (.014, .300), (.020, .262)], 5, False), .6, dark(h, .5))
    for x, z in ((-.108, .24), (-.074, .29), (-.036, .26), (.004, .23), (.050, .27), (.088, .26)):
        S.line(curve([(x * .75 + .004, z), (x * 1.0, .19), (x * .94, .132)], 5, False), .42, dark(h, .66))


def eli_body(S, a):
    """Middle, front row: a grey hooded top, the hood lying on his back, a red lanyard round his neck."""
    c = (142, 144, 150)
    shoulders(S, .270, .01, c, .085)
    S.line(curve([(-.084, .052), (-.050, .036), (0, .030), (.050, .036), (.084, .052)], 5, False), 2.6, (178, 48, 52))
    S.poly(curve([(-.118, .040), (-.060, .022), (0, .018), (.060, .022), (.118, .040), (.136, -.030), (.100, -.120), (0, -.160), (-.100, -.120), (-.138, -.030)]), dark(c, .90))
    S.line(curve([(-.090, -.010), (0, -.050), (.090, -.010)], 6, False), .5)


def eli_head(S, a):
    """Short black hair, shaved lower at the sides, a neat line at the nape."""
    skin, h = (104, 68, 52), (38, 32, 34)
    ears(S, .114, .165, skin)
    S.poly(curve(both([(.010, .330), (.070, .322), (.108, .276), (.119, .205), (.110, .130), (.080, .080), (.030, .062)])), skin)
    S.poly(np.vstack([curve([(-.108, .196), (-.119, .232), (-.108, .290), (-.072, .336), (-.004, .348), (.070, .338), (.107, .290), (.118, .232), (.107, .196)], closed=False),
                      curve([(.100, .168), (.086, .128), (.066, .106), (.030, .100), (-.030, .099), (-.066, .105), (-.086, .127), (-.101, .167)], closed=False)]), h)
    r = random.Random(8)
    for i in range(26):                                                               # a close crop: short even ticks
        g, d = i * 2.4, .020 * math.sqrt(i) * .95
        x, y = d * math.cos(g), .222 + d * math.sin(g) * 1.08
        S.line([(x, y), (x + r.uniform(-.004, .004), y - .011)], .42, (76, 66, 66))


def fay_body(S, a):
    """Right, front row: a teal jacket with a stand-up collar."""
    c = (62, 112, 120)
    shoulders(S, .230, .02, c)
    collar(S, .072, dark(c, .84), .066, .048, .066)
    S.line([(0, -.018), (.002, -.60)], .5)


def fay_head(S, a):
    """Fair hair in a high ponytail."""
    skin, h = (228, 184, 158), (204, 170, 104)
    ears(S, .110, .160, skin, .9)
    S.poly(curve(both([(.010, .336), (.066, .326), (.106, .282), (.120, .216), (.110, .142), (.078, .088), (.030, .070)])), h)
    for x in (-.090, -.056, .056, .090):
        S.line(curve([(x * 1.1, .15), (x * .9, .22), (x * .2, .268)], 5, False), .42, dark(h, .66))
    S.poly(curve([(.010, .300), (.050, .284), (.066, .220), (.058, .130), (.040, .040), (.006, -.030), (-.022, .030), (-.046, .130), (-.052, .216), (-.036, .284)]), dark(h, .93))
    for x in (-.022, .006, .032):
        S.line(curve([(x * .7, .25), (x * 1.1, .15), (x * .7 + .004, .04)], 5, False), .42, dark(h, .6))
    S.poly(curve([(-.046, .296), (-.020, .306), (.008, .299), (.034, .306), (.056, .292), (.050, .268), (.026, .262), (.002, .268), (-.022, .261), (-.044, .270)], 5), (62, 112, 120))      # a gathered hair band
    for x in (-.026, -.006, .014, .034):
        S.line([(x, .298), (x + .002, .272)], .42, (36, 66, 72))


def _sleeve(S, elbow, hand, w0, w1, col):
    """A forearm in its sleeve, from an elbow to a hand, the cuff at its end, the round hand on top. The elbow is always hidden (behind her, or under the picture's edge), so no arm ever starts in mid air."""
    e, h = np.asarray(elbow, float), np.asarray(hand, float)
    m = (h - e) / np.hypot(*(h - e))
    n = np.array([-m[1], m[0]])
    end = h - m * .026
    S.poly([e - n * w0, e + n * w0, end + n * w1, end - n * w1], col)
    S.poly([end - m * .017 - n * w1 * 1.10, end - m * .017 + n * w1 * 1.10, end + n * w1 * 1.06, end - n * w1 * 1.06], dark(col, .8))
    S.poly([(h[0] + .034 * math.cos(g), h[1] + .034 * math.sin(g)) for g in np.linspace(0, 2 * math.pi, 26)[:-1]], (214, 166, 132))


def pad(S, t, writing, front):
    """Ann's notepad, held in front of her a little to the right, below her shoulder, as people hold one. Two goes: before her body (front False) the pad and the left arm that comes across her front to hold it, so
    her back covers where that arm starts; after it (front True) the right forearm, up from an elbow that hangs by her side, and the pen."""
    u = (t * 1.35) % 1. if writing else .55
    row = int(t * 1.35) % 3 if writing else 1
    if not front:
        S.poly([(.262, -.008), (.376, .006), (.384, -.200), (.264, -.212)], (238, 230, 200))
        S.poly([(.261, -.004), (.377, .010), (.376, -.018), (.262, -.032)], (92, 92, 104), INK, .7)
        for i in range(4):
            full = i < row + 1
            if i > row + 1 or (i == row + 1 and u < .08):
                continue
            S.line([(.280, -.046 - .018 * i), (.280 + (.066 if full else .066 * u), -.042 - .018 * i)], .5, (96, 100, 120))
        _sleeve(S, (.060, -.185), (.277, -.138), .048, .034, dark(LILAC, .93))
        return
    q = np.array([.280 + .066 * u, -.042 - .018 * (row + 1) + (.006 * math.sin(t * 21) if writing else 0.)])
    c = q + (.050, -.006)
    S.line([q, q + (.052, .056)], 1.9)
    S.line([q, q + (.052, .056)], .9, (60, 84, 150))
    _sleeve(S, (.262, -.370), c, .054, .032, LILAC)


#            name   x of the neck  row    lift   size  shoulders  head
WHO = (dict(name='Ann', x=-.500, d=BACK, up=.000, k=.90, neck=(.052, (214, 166, 132)), body=ann_body, head=ann_head, writes=True),
       dict(name='Bob', x=.128, d=BACK, up=.000, k=.95, neck=(.078, (222, 172, 146)), body=bob_body, head=bob_head, turns=0., nods=2.),
       dict(name='Cass', x=.445, d=BACK, up=-.030, k=.90, neck=(.050, (122, 80, 60)), body=cass_body, head=cass_head, turns=.12, nods=-2.),
       dict(name='Dee', x=-.025, d=FRONT, up=.062, k=.88, neck=(.054, (232, 190, 166)), body=dee_body, head=dee_head),
       dict(name='Eli', x=.278, d=FRONT, up=-.012, k=.92, neck=(.066, (104, 68, 52)), body=eli_body, head=eli_head, sinks=True),
       dict(name='Fay', x=.480, d=FRONT, up=-.020, k=.86, neck=(.050, (228, 184, 158)), body=fay_body, head=fay_head))
SEAT = {BACK: .465, FRONT: .425}                                                      # the base of the neck, metres over the platform's floor


# ------------------------------------------------------------------------------------------------ how they move
def _ease(u):
    u = min(1., max(0., u))
    return u * u * (3 - 2 * u)


def pose(i, t, mood='watch'):
    """(sway x, dip y, body's lean, head's tilt) of person i at t: they hold a pose, then ease into the next over about .7 s."""
    r = random.Random(97 * i + (0 if mood == 'watch' else 5))
    calm, longer = (1., 1.) if mood == 'watch' else (.75, 1.2)                        # 'still' was .30 and looked frozen (Sam, 28 Dec: "some shuffling, small movements among them")
    a = -r.uniform(.2, 2.2)
    was = now = None
    while True:                                                                       # the clock runs from before the shot, so any t can be drawn alone
        new = (r.uniform(-.013, .013) * calm, r.uniform(-.010, .004) * calm, r.uniform(-1.6, 1.6) * calm, r.uniform(-6., 6.) * calm)
        if now is not None and abs(new[3] - now[3]) < 2.5:             # a move worth making
            new = (*new[:3], new[3] + (3.5 if new[3] >= now[3] else -3.5))
        was, now = now or new, new
        nxt = a + r.uniform(1.3, 2.7) * longer
        if t < nxt:
            break
        a = nxt
    u = _ease((t - a) / .7)
    x, y, lean, tilt = (p + (q - p) * u for p, q in zip(was, now))
    return x, y - .007 * math.sin(math.pi * u), lean, tilt                            # a shuffle sinks a little and comes up again; it does not slide


LOOK, SWING = 2.1, .17                                                                # seconds a shared look lasts, and the part-way head of each turn


def glance(s):
    """s seconds into a look at a neighbour: (0 from behind, 1 part of the way round, 2 side on; how far the brows are up, 0 to 1). It always ends: nobody is left facing sideways (Sam, 28 Dec)."""
    if not 0 <= s < LOOK:
        return 0, 0.
    if s < SWING or s >= LOOK - SWING:
        return 1, 0.
    return 2, _ease((s - SWING - .28) / .14) * (1 - _ease((s - LOOK + SWING + .30) / .22))


def _all(img, t, mood, turn, row):
    S = Strip(img)
    for i, w in enumerate(WHO):
        if w['d'] != row:
            continue
        ppm = LENS / w['d']
        X, Y = 540 + w['x'] * ppm, HORIZON + (UP - SEAT[row] - w['up']) * ppm
        dx, dy, lean, tilt = pose(i, t, mood)
        writing = bool(w.get('writes')) and mood == 'watch' and (t % 3.4) < 2.3
        a = {}
        if w.get('writes'):
            tilt = 5. + .4 * tilt                                                     # her head bent over her pad
        if w.get('turns') is not None and turn is not None:
            s = t - turn - w['turns']
            a['look'], a['brow'] = glance(s)
            on = _ease((s + .2) / .4) * (1 - _ease((s - LOOK + .2) / .4))              # the head comes upright for the look, and goes back
            tilt = tilt * (1 - on) + (1.5 + w['nods'] * a['brow']) * on
        if w.get('sinks') and turn is not None:                                        # the man in front of them slides down in his seat, so both faces are seen
            on = _ease((t - turn + .7) / .7) * (1 - _ease((t - turn - LOOK) / .9))
            dy, tilt = dy - .050 * on, tilt * (1 - on) - 4. * on
        dy += .0016 * math.sin(2 * math.pi * (t / (3.3 + .37 * i) + .17 * i))          # breathing
        ppm *= w['k']
        bare = S.im.copy()
        S.at(X, Y, ppm, lean + .5 * tilt, dx, dy)
        neck(S, *w['neck'])
        S.at(X, Y, ppm, lean, dx, dy)
        if w.get('writes'):
            pad(S, t, writing, False)
        w['body'](S, a)
        if w.get('writes'):
            pad(S, t, writing, True)
        rustic.thing(S, bare, (0, 0), -lean)
        bare = S.im.copy()
        S.at(X, Y, ppm, lean + tilt, dx, dy)
        w['head'](S, a)
        rustic.thing(S, bare, (0, 0), -(lean + tilt))
    out = cv2.resize(S.im, (S.box[2], S.box[3] - S.box[1]), interpolation=cv2.INTER_AREA)
    img.paste(Image.fromarray(out).convert(img.mode), S.box[:2])


def extra(t, mood='watch', turn=None):
    if mood not in ('watch', 'still'):
        raise ValueError(f'mood {mood!r}: watch or still')
    t = max(0., round(float(t) * 24) / 24)
    key = ('reporters', t, mood, turn)
    return [(row, lambda img, row=row: _all(img, t, mood, turn, row), (*key, row)) for row in (BACK, FRONT)]
