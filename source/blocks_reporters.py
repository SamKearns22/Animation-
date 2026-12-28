#!/usr/bin/env python3
"""MAP  blocks_reporters: six reporters seen from behind along the bottom of the press room picture (First Strike shots 3 and 5; Sam, 28 Dec: "no hands up"). Heads and shoulders only, each an invented
person with their own build, hair and clothes, drawn as flat paper pieces: shoulders, then neck and head. Nobody raises a hand: there is no drawing of one here.

  extra(t, mood, turn) ... for a film's extra(t): [(metres from the camera, draw(img), what tells one drawing from the next)]
        t      seconds since the shot began
        mood   'watch': small shifts, heads that tilt, one who takes notes (shot 3) | 'still': they hardly move, nobody writes (shot 5)
        turn   seconds into the shot when the grey-haired man slowly turns to look at the woman on his right, and stays so (None: never)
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

import rustic
from body import INK

UP, HORIZON, LENS = 1.6, 772., 2880.              # the view `podium`
BACK, FRONT = 3.25, 2.75                          # how far off the two rows sit
TOP, SS = 1440, 3                                 # the strip of the page they are on; how many times too big it is drawn
LILAC = (146, 122, 160)                           # the note-taker's cardigan
PEN = 2.3                                         # an outline, dots of the finished page (as thick as the man's at the lectern)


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
            cv2.polylines(self.im, [q], True, line, max(1, round(PEN * w * SS * self.k)), cv2.LINE_AA, 4)

    def line(self, P, w=.6, col=INK):
        cv2.polylines(self.im, [np.round(self.pt(P) * 16).astype(np.int32)], False, col, max(1, round(PEN * w * SS * self.k)), cv2.LINE_AA, 4)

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
    P = [(neck, .045), (neck + .05, .020), (wide * .62, -.012 - slope * .3), (wide * .88, -.045 - slope), (wide, -.13 - slope), (wide * 1.05, -.30), (wide * 1.03, -.60)]
    R = [(-x * (1.02 if i % 2 else .99), y - (.006 if i % 3 else -.004)) for i, (x, y) in enumerate(P)]
    P = np.vstack([curve(P, closed=False), curve(R, closed=False)[::-1]])
    S.poly(P, col)
    return P


def neck(S, w, skin, low=-.03):
    S.poly([(-w, .12), (w, .12), (w * 1.12, low), (-w * 1.12, low)], skin)


def ears(S, x, y, skin, size=1.):
    for s in (-1, 1):
        S.poly(curve([(s * (x - .006), y + .034 * size), (s * (x + .020 * size), y + .030 * size), (s * (x + .024 * size), y), (s * (x + .010 * size), y - .034 * size), (s * (x - .006), y - .030 * size)], 5), skin)


# ------------------------------------------------------------------------------------------------ the six
def ann_body(S, a):
    """Left, back row: lilac cardigan with a ribbed neck."""
    c = LILAC
    P = shoulders(S, .235, .02, c)
    S.clip(P, lambda: S.poly(curve([(-.12, .07), (.12, .07), (.10, -.018), (0, -.040), (-.10, -.018)]), dark(c, .84)))
    for x in (-.07, -.035, 0, .035, .07):
        S.line([(x, -.030 + abs(x) * .12), (x * .95, .02)], .4, dark(c, .55))
    S.line([(-.165, -.06), (-.180, -.20), (-.176, -.40)], .55)
    S.line([(.165, -.06), (.178, -.20), (.172, -.40)], .55)


def ann_head(S, a):
    """Dark brown hair pulled into a low bun, small gold earrings."""
    skin, h = (214, 166, 132), (74, 50, 40)
    neck(S, .052, skin)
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
    P = shoulders(S, .285, .0, c, .085)
    S.poly([(-.098, .034), (.098, .034), (.090, -.002), (0, -.014), (-.090, -.002)], (232, 230, 224))
    S.clip(P, lambda: S.poly([(-.125, .028), (-.098, .012), (0, -.006), (.098, .012), (.125, .028), (.112, -.040), (0, -.062), (-.112, -.040)], dark(c, .86)))
    S.line([(0, -.062), (.004, -.60)], .55)
    for s in (-1, 1):
        S.line(curve([(s * .205, -.035), (s * .190, -.13), (s * .204, -.30)], 5, False), .55)


def bob_head(S, a):
    """Bald on top, a grey fringe of hair round the back, glasses. a['look'] 0: from behind; 1: part of the way round to his right; 2: side on, looking at his neighbour."""
    skin, h, look = (222, 172, 146), (150, 148, 146), a.get('look', 0)
    neck(S, .078, skin)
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
    S.line(curve([(.060, .226), (.080, .234), (.100, .226)], 4, False), 1.6, (112, 108, 106))
    S.line(curve([(.080, .112), (.094, .115), (.109, .121)], 4, False), .7)
    S.line([(.006, .206), (.056, .206)], .9, (44, 40, 44))                             # thin round-cornered glasses
    S.line(np.vstack([curve([(.058, .212), (.084, .216), (.106, .208), (.108, .186), (.100, .168), (.074, .166), (.058, .178)], 5), [(.058, .212)]]), .8, (44, 40, 44))


def cass_body(S, a):
    """Right, back row: a burgundy blazer."""
    c = (134, 52, 66)
    P = shoulders(S, .240, .015, c)
    S.clip(P, lambda: S.poly([(-.120, .034), (0, .010), (.120, .034), (.104, -.036), (0, -.056), (-.104, -.036)], dark(c, .84)))
    S.line([(.002, -.056), (0, -.60)], .55)
    for s in (-1, 1):
        S.line(curve([(s * .172, -.045), (s * .158, -.14), (s * .168, -.32)], 5, False), .55)


def cass_head(S, a):
    """A full round head of curls, long earrings."""
    skin, h = (122, 80, 60), (46, 36, 36)
    neck(S, .050, skin)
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


def dee_body(S, a):
    """Left, front row: a green roll-neck jumper."""
    shoulders(S, .225, .0, (92, 124, 92), .080)


def dee_head(S, a):
    """Short ginger hair to the ears, parted, a bare nape, the roll of her jumper round it."""
    skin, h, c = (232, 190, 166), (168, 84, 44), (92, 124, 92)
    neck(S, .054, skin)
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
    S.line([(-.074, .03), (-.060, -.02)], 2.2, (178, 48, 52))
    S.line([(.074, .03), (.060, -.02)], 2.2, (178, 48, 52))
    S.poly(curve([(-.118, .040), (-.060, .022), (0, .018), (.060, .022), (.118, .040), (.136, -.030), (.100, -.120), (0, -.160), (-.100, -.120), (-.138, -.030)]), dark(c, .90))
    S.line(curve([(-.090, -.010), (0, -.050), (.090, -.010)], 6, False), .5)


def eli_head(S, a):
    """Short black hair, shaved lower at the sides, a neat line at the nape."""
    skin, h = (104, 68, 52), (38, 32, 34)
    neck(S, .066, skin)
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
    P = shoulders(S, .230, .02, c)
    S.clip(P, lambda: S.poly([(-.10, .06), (.10, .06), (.092, -.020), (-.092, -.020)], dark(c, .84)))
    S.line([(0, -.020), (.002, -.60)], .5)


def fay_head(S, a):
    """Fair hair in a high ponytail."""
    skin, h = (228, 184, 158), (204, 170, 104)
    neck(S, .050, skin)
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


def pad(S, t, writing):
    """Ann's notepad, held low beside her, and the hand that jots on it: never higher than her shoulder."""
    S.poly([(.215, .000), (.330, .016), (.336, -.190), (.216, -.200)], (238, 230, 200))
    S.poly([(.214, .004), (.331, .020), (.330, -.010), (.215, -.026)], (92, 92, 104), INK, .7)
    u = (t * 1.35) % 1. if writing else .55
    row = int(t * 1.35) % 3 if writing else 1
    for i in range(4):
        full = i < row + 1
        if i > row + 1 or (i == row + 1 and u < .08):
            continue
        S.line([(.230, -.050 - .026 * i), (.230 + (.085 if full else .085 * u), -.047 - .026 * i)], .5, (96, 100, 120))
    q = .240 + .075 * u, -.047 - .026 * (row + 1) + (.006 * math.sin(t * 21) if writing else 0.)
    c = q[0] + .036, q[1] - .004
    e = np.array([.300, -.40]) - c                                                    # her sleeve, up from below to the hand
    n = np.array([-e[1], e[0]]) / np.hypot(*e)
    S.poly([c - n * .030, c + n * .030, c + e + n * .046, c + e - n * .046], LILAC)
    m = e / np.hypot(*e)
    S.poly([c + m * .030 - n * .035, c + m * .030 + n * .035, c + m * .055 + n * .037, c + m * .055 - n * .037], dark(LILAC, .8))      # its cuff
    S.poly([(.150, -.100), (.206, -.092), (.206, -.168), (.150, -.180)], dark(LILAC, .8))
    S.poly([(.222 + .034 * math.cos(g), -.128 + .034 * math.sin(g)) for g in np.linspace(0, 2 * math.pi, 26)[:-1]], (214, 166, 132))      # the other hand holds it
    S.line([q, (q[0] + .042, q[1] + .058)], 1.9)
    S.line([q, (q[0] + .042, q[1] + .058)], .9, (60, 84, 150))
    S.poly([(c[0] + .036 * math.cos(g), c[1] + .036 * math.sin(g)) for g in np.linspace(0, 2 * math.pi, 26)[:-1]], (214, 166, 132))


#            name   x of the neck  row    lift   size  shoulders  head
WHO = (dict(name='Ann', x=-.500, d=BACK, up=.000, k=.90, body=ann_body, head=ann_head, writes=True),
       dict(name='Bob', x=.128, d=BACK, up=.000, k=.95, body=bob_body, head=bob_head, turns=True),
       dict(name='Cass', x=.445, d=BACK, up=-.030, k=.90, body=cass_body, head=cass_head),
       dict(name='Dee', x=-.025, d=FRONT, up=.062, k=.88, body=dee_body, head=dee_head),
       dict(name='Eli', x=.278, d=FRONT, up=-.012, k=.92, body=eli_body, head=eli_head),
       dict(name='Fay', x=.480, d=FRONT, up=-.020, k=.86, body=fay_body, head=fay_head))
SEAT = {BACK: .465, FRONT: .425}                                                      # the base of the neck, metres over the platform's floor


# ------------------------------------------------------------------------------------------------ how they move
def _ease(u):
    u = min(1., max(0., u))
    return u * u * (3 - 2 * u)


def pose(i, t, mood='watch'):
    """(sway x, dip y, body's lean, head's tilt) of person i at t: they hold a pose, then ease into the next over about .7 s."""
    r = random.Random(97 * i + (0 if mood == 'watch' else 5))
    calm = 1. if mood == 'watch' else .30
    longer = 1. if mood == 'watch' else 1.7
    a = -r.uniform(.2, 2.2)
    was = now = None
    while True:                                                                       # the clock runs from before the shot, so any t can be drawn alone
        new = (r.uniform(-.013, .013) * calm, r.uniform(-.010, .004) * calm, r.uniform(-1.6, 1.6) * calm, r.uniform(-6., 6.) * calm)
        if now is not None and calm == 1. and abs(new[3] - now[3]) < 2.5:             # a move worth making
            new = (*new[:3], new[3] + (3.5 if new[3] >= now[3] else -3.5))
        was, now = now or new, new
        nxt = a + r.uniform(1.3, 2.7) * longer
        if t < nxt:
            break
        a = nxt
    u = _ease((t - a) / .7)
    return tuple(p + (q - p) * u for p, q in zip(was, now))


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
        if w.get('turns') and turn is not None and t >= turn:
            a['look'] = 1 if t < turn + .75 else 2
            tilt = 0. if a['look'] == 1 else 1.5
        dy += .0016 * math.sin(2 * math.pi * (t / (3.3 + .37 * i) + .17 * i))          # breathing
        ppm *= w['k']
        bare = S.im.copy()
        S.at(X, Y, ppm, lean, dx, dy)
        w['body'](S, a)
        if w.get('writes'):
            pad(S, t, writing)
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
