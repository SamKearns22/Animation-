#!/usr/bin/env python3
"""MAP  profile_pics: the CranbriJoos profile pictures (Sam, 27 Dec: "new profile pictures across all socials. Workshop five options inspired by our films").
Five faces from the films, each redrawn flat in today's house style on a square page, made to be cut to a circle and read at the size of a thumbnail.

  python3 source/profile_pics.py draw OUT_DIR [NAME ...]    the squares, 1080 x 1080, with the paper look
  python3 source/profile_pics.py line OUT.jpg [DIR]         all of them as circles, large and at the size a phone shows them

  PICS ......... name -> the function that draws it on a page (a blocks_flat.Sheet)
  carton ....... the CranbriJoos carton with its striped straw (the logo is the sign-off's, flat)
  human ........ one of the kit's flat people, head and shoulders, on the page
Units: a square page is 1 across, its middle at 0 0, y up.
"""
import math
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import blocks_flat as FL            # noqa: E402
import blocks_people as BP          # noqa: E402
import blocks_poses as PO           # noqa: E402
import house_look                   # noqa: E402
import rustic                       # noqa: E402

rustic.wear('rough')                # these pictures were drawn, and picked by Sam, before 28 Dec: they come out as they were

N = 1080
PEN = 4.2                            # every outline, dots of the finished square
FONT = os.path.join(HERE, 'fonts', 'TikTokSans-Bold.woff')
CRAN = (190, 24, 48)                 # cranberry
WHITE = (246, 243, 234)

PEOPLE = """
# patriot: The Patriot
head: house patriot

# officer: Officer 1 of Coplifting (invented)
body: 1.78 m, shoulders 186, head 76 x 96, neck 1.3, hem 520, build stout, arms 40, legs 1.0, man
skin: 236 196 172 | hair: crop, 120 86 56
beard: stubble 0.86, colour 120 90 64
face: jaw_wide ++, face_wide ++, chin_long -, eye_size -0.02, nose_wide +, lip_low +
eyes: 96 112 124 | lips: 186 120 112 | brows: 110 80 54, width 4.0, thick 0.05
rest smile: -0.3
outfit: jumper 22 22 26, shirt 22 22 26, no tie, trousers 22 22 26, shoes 18 18 20
"""


def page(bg, px=N, at=(0, 0)):
    return FL.Sheet((N, N), at, px, bg=bg, ss=3, line=PEN / px / FL.PEN)


def human(S, who, **f):
    BP.cast('profile-pics', PEOPLE)
    fr = PO.turn(PO.stand(who), 'front')
    fr.update(f)
    g = FL.track(who, [fr], view='front')[0]
    FL.person(S, g)
    return g


# ------------------------------------------------------------------------------------------------ drawing in dots of the finished square (0 0 top left)
def q(pts):
    p = np.asarray(pts, float)
    return np.stack([p[..., 0] / N - .5, .5 - p[..., 1] / N], -1)


def smooth(pts, closed=True, n=14):
    """A curve through the points."""
    p = np.asarray(pts, float)
    k = len(p)
    get = (lambda i: p[i % k]) if closed else (lambda i: p[min(max(i, 0), k - 1)])
    out = []
    for i in range(k if closed else k - 1):
        a, b, c, d = get(i - 1), get(i), get(i + 1), get(i + 2)
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out if closed else out + [p[-1]])


def both(half, cx, off=0.):
    """A shape from its right half (x out from the middle), its left a touch uneven."""
    h = np.asarray(half, float)
    l = h[::-1] * [-1, 1]
    l = l * [1 - off, 1] + [0, off * 60]
    return np.vstack([h, l[(l[:, 0] < -1)]]) + [cx, 0]


def mask(S, pts, curve=True):
    return S.poly(q(smooth(pts) if curve else pts))


def put(S, pts, col, w=1., curve=True, clip=None):
    S.shape(mask(S, pts, curve), col, w, clip=clip)


def dot(S, c, r, col, w=1., clip=None):
    S.shape(S.disc(q(c), r / N), col, w, clip=clip)


def pen(S, pts, w=1., col=FL.INK, curve=True, clip=None):
    S.line(q(smooth(pts, False) if curve else pts), w, col, clip=clip)


def rough(S, bare, cut=3.):
    """The rough paper look's cut edges and uneven pen, on what was drawn since `bare`."""
    rustic.thing(S, bare, (0., 0.), cut=cut)


def words(S, text, c, wide, col, turn=0.):
    """Flat lettering, `wide` dots across, its middle at c."""
    f = ImageFont.truetype(FONT, 300)
    b = f.getbbox(text)
    m = Image.new('L', (b[2] - b[0] + 40, b[3] - b[1] + 40))
    ImageDraw.Draw(m).text((20 - b[0], 20 - b[1]), text, font=f, fill=255)
    k = wide * S.ss / (b[2] - b[0])
    a = np.radians(turn)
    M = np.float32([[k * math.cos(a), k * math.sin(a), 0], [-k * math.sin(a), k * math.cos(a), 0]])
    M[:, 2] = np.asarray(c) * S.ss - M[:, :2] @ [m.width / 2, m.height / 2]
    S._ink(cv2.warpAffine(np.asarray(m), M, (S.W, S.H), flags=cv2.INTER_AREA), 0, 0, col)


def straw(S, path, r=11.):
    """A paper straw, striped cranberry and white, through these points."""
    p = np.asarray(path, float)
    m = S.tube(q(p), np.full(len(p), r / N), start=False)
    S.shape(m, WHITE)
    L = 0.
    for a, b in zip(p, p[1:]):
        d = np.linalg.norm(b - a)
        t = (b - a) / d
        s = np.array([-t[1], t[0]])
        for x in np.arange(16 - L % 44, d, 44):
            z = a + t * x
            S.fill(S.poly(q([z - s * r - t * 9, z - s * r + t * 9, z + s * r + t * 21, z + s * r + t * 3])) & m, CRAN)
        L += d
    for e in S.edge(m):
        S.stroke(e, closed=True)


def hole(S, c, rx, ry, col=(40, 20, 24), line=FL.INK):
    m = S.poly(q([(c[0] + rx * math.cos(a), c[1] + ry * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 40, endpoint=False)]))
    S.shape(m, col, 0)
    for e in S.edge(m):
        S.stroke(e, .8, line, closed=True)


def carton(S, c, w=236., turn=0.):
    """The CranbriJoos carton. c: the middle of its front. Returns where the straw goes in."""
    a = np.radians(turn)
    at = lambda pts: (np.asarray(pts, float) * w) @ np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]) + c
    bare = S.im.copy()
    put(S, at([(-.5, -.52), (.5, -.52), (.5, .74), (-.5, .74)]), WHITE, curve=False)
    put(S, at([(-.5, .60), (.5, .60), (.5, .74), (-.5, .74)]), CRAN, curve=False)
    put(S, at([(-.5, -.50), (-.36, -.86), (.36, -.86), (.5, -.50)]), CRAN, curve=False)
    put(S, at([(-.38, -1.0), (.38, -1.0), (.38, -.86), (-.38, -.86)]), CRAN, curve=False)
    hole(S, at([(.16, -.66)])[0], 21, 10)
    rough(S, bare, 2.)
    words(S, 'Cranbri', at([(0, -.20)])[0], .88 * w, CRAN, turn)
    words(S, 'Joos', at([(0, .16)])[0], .66 * w, CRAN, turn)
    return at([(.16, -.66)])[0]


# ------------------------------------------------------------------------------------------------ 1 the beaver (Dam)
FUR, FUR2, MUZZLE = (134, 86, 52), (104, 64, 40), (186, 138, 94)


def flame(x, y, h, w, sway, k=1.):
    """One tongue of fire: fat low down, a bend in it, a sharp tip. k: the same tongue smaller, inside it."""
    h, w, y = h * k, w * k, y - 6 * (1 - k)
    t = np.linspace(0, 1, 26)
    mid = x + sway * k * (t ** 2 * 1.5 - .5 * np.sin(t * np.pi))
    half = w / 2 * np.interp(t, [0, .12, .3, .55, .8, 1], [.62, .92, 1., .66, .26, 0])
    up = y - h * t
    return np.vstack([np.stack([mid - half, up], 1), np.stack([mid + half, up], 1)[::-1]])


FIRE = [(88, 980, 450, 150, -34), (152, 880, 560, 160, 30), (222, 760, 600, 170, -30), (306, 350, 262, 140, 26), (408, 290, 232, 140, -24), (512, 280, 246, 140, 26),
        (614, 292, 236, 140, -22), (712, 360, 280, 140, 28), (796, 760, 606, 170, -28), (864, 880, 545, 160, 32), (930, 980, 440, 150, -30)]


def fire(S):
    for k, col in ((1., (112, 166, 224)), (.6, (236, 242, 244))):
        m = S.mask()
        for f in FIRE:
            S.poly(q(flame(*f, k)), m)
        S.shape(m, col)


def beaver():
    S = page((40, 44, 60))
    bare, cx = S.im.copy(), 506
    fire(S)
    put(S, both([(0, 640), (230, 650), (350, 730), (430, 860), (470, 1010), (480, 1200)], cx), FUR)
    for s in (-1, 1):
        dot(S, (cx + s * 268, 250), 60, FUR)
        dot(S, (cx + s * 272, 252), 31, FUR2)
    put(S, both([(0, 168), (112, 176), (208, 214), (272, 288), (304, 384), (326, 484), (320, 590), (262, 676), (150, 726), (0, 740)], cx, .015), FUR)
    for s in (-1, 1):                                            # pencil in the fur
        for x, y, l in ((40, 206, 44), (96, 226, 40), (-10, 232, 38), (160, 262, 44), (214, 330, 40), (258, 430, 42), (276, 520, 40), (250, 610, 38), (60, 262, 34)):
            pen(S, [(cx + s * x, y), (cx + s * (x + 9), y + l)], .55, FUR2)
    put(S, both([(0, 512), (92, 494), (168, 540), (186, 612), (138, 676), (54, 694), (0, 684)], cx), MUZZLE)
    for s in (-1, 1):
        e = (cx + s * 158, 392)
        m = S.disc(q(e), 50 / N)
        S.shape(m, FUR2)
        low = S.poly(q([(e[0] - 90, e[1] - 4), (e[0] + 90, e[1] - 4), (e[0] + 90, e[1] + 90), (e[0] - 90, e[1] + 90)]))
        S.shape(m & low, (244, 238, 222))
        dot(S, (e[0], e[1] + 8), 22, (22, 18, 20), 0, clip=low)
        pen(S, [(e[0] - 50, e[1] - 4), (e[0] + 50, e[1] - 4)], 1.5, curve=False)
        for a, b in (((130, 590), (316, 556)), ((136, 616), (322, 616)), ((128, 642), (306, 676))):
            pen(S, [(cx + s * a[0], a[1]), (cx + s * b[0], b[1])], .7)
    put(S, both([(0, 470), (56, 462), (92, 486), (88, 528), (44, 566), (0, 574)], cx), (38, 32, 34))
    pen(S, [(cx, 574), (cx, 640)])
    for s in (-1, 1):
        put(S, [(cx + min(0, s * 42), 640), (cx + max(0, s * 42), 640), (cx + max(0, s * 40), 726), (cx + min(0, s * 40), 728)], (236, 138, 44), curve=False)
    pen(S, [(cx - 96, 636), (cx - 50, 642), (cx, 640), (cx + 50, 642), (cx + 96, 636)], 1.2)
    hole(S, (cx + 84, 641), 18, 13)
    rough(S, bare)
    c = (706, 868)
    i = carton(S, c, 246, 4)
    straw(S, [i + [0, 3], (694, 600), (cx + 86, 641)])
    bare = S.im.copy()
    for x, y in ((564, 934), (852, 900)):
        dot(S, (x, y), 50, (58, 44, 40))
        for k in (-20, 2, 24):
            pen(S, [(x + (14 if x < 700 else -14), y + k - 4), (x + (38 if x < 700 else -38), y + k)], .9, (206, 190, 170))
    rough(S, bare)
    return S


# ------------------------------------------------------------------------------------------------ 2 the pigeon (The Park)
def pigeon():
    S = page(CRAN)
    bare, cx = S.im.copy(), 540
    SLATE, BREAST, WING = (104, 114, 138), (166, 172, 184), (122, 130, 150)
    m = mask(S, both([(0, 118), (128, 138), (214, 226), (238, 350), (226, 476), (240, 590), (318, 700), (392, 830), (420, 980), (424, 1240)], cx, .01))
    S.shape(m, BREAST)
    zig = lambda y, d, n=17, r=520: [(cx - r + 2 * r * i / (2 * n), y + (d if i % 2 else 0) + 26 * math.cos((i / n - 1) * 1.4)) for i in range(2 * n + 1)]
    for y, d, col in ((736, 22, (132, 88, 140)), (644, 22, (74, 146, 108)), (556, 20, SLATE)):
        S.shape(S.poly(q(zig(y, d) + [(cx + 520, -60), (cx - 520, -60)])), col, clip=m)
    for s in (-1, 1):
        put(S, [(cx + s * x, y) for x, y in ((262, 690), (352, 716), (440, 830), (486, 980), (500, 1200), (300, 1200), (274, 960), (240, 800))], WING)
        for y in (860, 952):
            put(S, [(cx + s * x, y + v) for x, v in ((292, 0), (440, 34), (446, 64), (296, 32))], (52, 54, 70), curve=False)
        e = (cx + s * 122, 336)
        dot(S, e, 76, (240, 146, 36))
        dot(S, e, 34, (22, 18, 20), 0)
        k = S.disc(q(e), 78 / N) & S.poly(q([(e[0] - 90, e[1] - 90), (e[0] + 90, e[1] - 90), (e[0] + 90, e[1] - 34), (e[0] - 90, e[1] - 34)]))
        S.shape(k, (84, 92, 114))
    put(S, both([(0, 452), (34, 432), (62, 446), (56, 476), (0, 490)], cx), (240, 236, 226))
    put(S, [(cx - 50, 478), (cx, 488), (cx + 50, 478), (cx + 30, 530), (cx, 560), (cx - 30, 530)], (50, 48, 58))
    put(S, both([(0, 548), (30, 532), (70, 552), (98, 574), (66, 606), (0, 622)], cx), (206, 62, 84))
    pen(S, [(cx - 94, 574), (cx - 40, 570), (cx, 578), (cx + 40, 570), (cx + 94, 574)], 1.3)
    rough(S, bare)
    return S


# ------------------------------------------------------------------------------------------------ 3 The Patriot
def patriot():
    S = page((226, 216, 190), 2300, (.018, 1.585))
    human(S, 'patriot')
    S.px, S.at = N * S.ss, np.zeros(2)
    hole(S, (500, 664), 27, 17, (12, 12, 14), (92, 92, 104))
    c = (668, 862)
    i = carton(S, c, 232, 5)
    straw(S, [i + [0, 3], (660, 628), (504, 663)])
    bare = S.im.copy()
    S.shape(S.tube(q([(990, 1130), (900, 1060), (826, 986)]), np.array([84, 74, 62]) / N), (44, 44, 54))
    dot(S, (806, 962), 58, (236, 198, 178))
    rough(S, bare)
    return S


# ------------------------------------------------------------------------------------------------ 4 the officer (Coplifting)
BROAD = [dict(at=(0, 60), r=(160, 110), s=(1.24, .98)), dict(at=(64, 130), r=(50, 46), s=(1.5, 1.), both=1), dict(at=(0, 176), r=(80, 40), t=(0, -16))]      # his thick-set jaw


def officer():
    import blocks_folk as FO
    FO.SHAPES['square'] = BROAD
    S = page((44, 98, 158), 1900, (0, 1.585))
    clean = S.im.copy()
    human(S, 'officer')
    body = (np.abs(S.im.astype(int) - clean).sum(-1) > 12).astype(np.uint8) * 255
    S.px, S.at = N * S.ss, np.zeros(2)
    bare = S.im.copy()
    HI = (214, 228, 50)
    m = mask(S, [(262, 930), (330, 884), (404, 862), (440, 896), (540, 936), (640, 896), (676, 862), (750, 884), (818, 930), (836, 1000), (830, 1140), (250, 1140), (244, 1000)]) & body
    S.shape(m, HI)
    pen(S, [(540, 936), (540, 1100)], .8)
    put(S, [(392, 956), (688, 956), (688, 1022), (392, 1022)], (206, 210, 214), curve=False)
    a, b = np.array([572., 664.]), np.array([846., 730.])                 # the sausage roll
    t = (b - a) / np.linalg.norm(b - a)
    s = np.array([-t[1], t[0]])
    P = lambda *l: [a + t * x + s * y for x, y in l]
    put(S, P((-6, -34), (40, -50), (150, -54), (262, -50), (284, 0), (262, 50), (150, 54), (40, 50), (-6, 34)), (218, 150, 70))
    put(S, P((262, -50), (286, -28), (294, 2), (285, 34), (262, 50), (242, 28), (235, 0), (242, -28)), (238, 200, 138))
    put(S, P((264, -37), (280, -20), (284, 2), (279, 24), (264, 37), (251, 20), (246, 0), (251, -20)), (176, 104, 88))
    for x in (62, 118, 174):
        pen(S, P((x - 6, -36), (x + 12, 0), (x + 24, 32)), 1.5, (150, 88, 38))
    for x, y, r in ((330, 944, 12), (478, 934, 10), (742, 940, 13), (714, 914, 9)):
        put(S, [(x - r * 1.3, y + 2), (x - r * .5, y - r), (x + r * .9, y - r * .7), (x + r * 1.4, y + r * .4), (x + 1, y + r)], (238, 180, 96), .8, curve=False)
    rough(S, bare)
    words(S, 'POLICE', (540, 989), 226, (28, 28, 34))
    return S


# ------------------------------------------------------------------------------------------------ 5 the lord (The Salt)
def lord():
    S = page((62, 104, 88))
    bare, cx = S.im.copy(), 510
    SKIN, GREY, COAT, LAPEL = (232, 206, 186), (184, 184, 186), (50, 50, 60), (78, 78, 92)
    put(S, both([(0, 690), (150, 700), (300, 760), (400, 860), (440, 1000), (450, 1200)], cx), COAT)
    put(S, [(cx - 120, 700), (cx + 120, 700), (cx + 104, 860), (cx, 1130), (cx - 104, 860)], WHITE, curve=False)
    for s in (-1, 1):
        put(S, [(cx + s * x, y) for x, y in ((112, 694), (178, 716), (214, 850), (160, 868), (178, 900), (0, 1150), (92, 860))], LAPEL, curve=False)
        put(S, [(cx + s * x, y) for x, y in ((0, 712), (112, 660), (124, 716), (62, 760))], WHITE, curve=False)
    for s in (-1, 1):
        put(S, [(cx + s * x, y) for x, y in ((8, 742), (104, 700), (112, 790), (8, 762))], (30, 28, 34), curve=False)
    dot(S, (cx, 750), 22, (30, 28, 34))
    put(S, both([(0, 96), (98, 114), (162, 196), (182, 320), (176, 450), (142, 570), (78, 652), (0, 676)], cx, .01), SKIN)
    for s in (-1, 1):
        m = S.mask()
        for x, y, r in ((196, 286, 58), (262, 330, 66), (282, 420, 68), (236, 494, 68), (190, 410, 66), (180, 350, 48), (184, 500, 58)):
            S.disc(q((cx + s * x, y)), r / N, m)
        S.shape(m, GREY)
        for x, y, r, a in ((258, 340, 34, 0), (236, 456, 38, 2)):
            pen(S, [(cx + s * (x + r * (1 - i / 16) * math.cos(a + i * .55)), y + r * (1 - i / 16) * math.sin(a + i * .55)) for i in range(15)], .8, (112, 112, 118))
        put(S, [(cx + s * x, y) for x, y in ((40, 292), (128, 236), (136, 262), (46, 316))], GREY, curve=False)
        pen(S, [(cx + s * x, y) for x, y in ((46, 372), (66, 350), (92, 344), (118, 354), (134, 376))], 1.7)
    pen(S, [(cx + 2, 350), (cx - 26, 474), (cx - 6, 490), (cx + 24, 478)], 1.2)
    dot(S, (cx + 36, 604), 17, (70, 34, 38))
    put(S, both([(0, 520), (40, 498), (104, 512), (168, 536), (224, 520), (252, 474), (276, 500), (252, 566), (176, 592), (92, 580), (32, 556), (0, 552)], cx), GREY)
    for s in (-1, 1):
        pen(S, [(cx + s * 26, 524), (cx + s * 96, 546), (cx + s * 170, 562)], .8, (112, 112, 118))
    g, GLASS = (806, 704), (206, 220, 214)                                 # the glass
    bowl = mask(S, [(g[0] + x, g[1] + y) for x, y in ((-88, -96), (88, -96), (94, -20), (60, 66), (0, 92), (-60, 66), (-94, -20))])
    S.shape(bowl, GLASS)
    S.shape(bowl & S.poly(q([(600, g[1] - 26), (1000, g[1] - 26), (1000, 1000), (600, 1000)])), CRAN)
    put(S, both([(0, 268), (56, 274), (74, 288), (0, 300)], g[0]) + [0, g[1] - 6], GLASS)
    put(S, [(g[0] - 9, g[1] + 88), (g[0] + 9, g[1] + 88), (g[0] + 9, g[1] + 272), (g[0] - 9, g[1] + 272)], GLASS, curve=False)
    rough(S, bare)
    top = (g[1] - 27) * S.ss                                               # the straw goes no further than the top of the drink
    was = S.im[top:].copy()
    straw(S, [(800, g[1] + 20), (752, 540), (cx + 42, 605)])
    S.im[top:] = was
    bare = S.im.copy()
    S.shape(S.tube(q([(930, 985), (836, 872)]), np.array([50, 50]) / N), WHITE)
    S.shape(S.tube(q([(1080, 1160), (985, 1050), (884, 930)]), np.array([96, 80, 60]) / N, start=False), COAT)
    dot(S, (g[0] + 10, 856), 58, SKIN)
    rough(S, bare)
    return S


PICS = dict(beaver=beaver, pigeon=pigeon, patriot=patriot, officer=officer, lord=lord)


def save(a):
    name, d = a
    out = os.path.join(d, f'{list(PICS).index(name) + 1}-{name}.jpg')
    house_look.for_sam(Image.fromarray(PICS[name]().done())).save(out, quality=93, subsampling=0)      # under 2 MB: X takes no more
    return out


def line(out, d):
    """All of them as circles, numbered: large, and as small as a phone shows them (on a page and beside a comment)."""
    f = ImageFont.truetype(FONT, 44)
    W = Image.new('RGB', (480 * len(PICS) + 40, 800), (255, 255, 255))
    for i, n in enumerate(PICS):
        im = Image.open(os.path.join(d, f'{i + 1}-{n}.jpg')).convert('RGB')
        for r, x, y in ((440, 40, 90), (150, 110, 590), (72, 320, 629)):
            m = Image.new('L', (r * 4, r * 4))
            ImageDraw.Draw(m).ellipse((0, 0, r * 4 - 1, r * 4 - 1), fill=255)
            W.paste(im.resize((r, r), Image.LANCZOS), (i * 480 + x, y), m.resize((r, r), Image.LANCZOS))
        ImageDraw.Draw(W).text((i * 480 + 248, 22), str(i + 1), font=f, fill=(20, 20, 20))
    W.save(out, quality=93)
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['draw']:
        from multiprocessing import get_context
        os.makedirs(a[1], exist_ok=True)
        with get_context('forkserver').Pool(4) as p:
            for r in p.imap_unordered(save, [(n, a[1]) for n in (a[2:] or PICS)]):
                print(r, flush=True)
    elif a[:1] == ['line']:
        print(line(a[1], a[2] if len(a) > 2 else os.path.join(ROOT, 'profile', 'options')))
    else:
        print(__doc__)
