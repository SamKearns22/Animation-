#!/usr/bin/env python3
"""MAP  profile_words: the CranbriJoos words alone as a profile picture (Sam, 28 Dec: "only using the red CranbriJoos logo and lettering on white background, five concepts"; "the words written on the carton. Maybe written like it is spilled cranberry juice? I want to avoid any 'AI Generated' tells").
The carton's own letters (TikTok Sans Bold) in the carton's cranberry on plain white, one flat red, made to be cut to a circle and read at thumbnail size.
Juice is worked out, not decorated: settle() lets the letters spread as a liquid does (its skin pulls corners round, the
table is wetter in some places than others, the amount of juice stays the same), so no two r's or o's come out alike.
Never: shine, gradients, even drips, a ring of splatter, long thin runs (they read as blood).

  letters ...... the carton's words, each letter placed by hand
  settle ....... a shape becomes a puddle of `grow` times its area; the holes of a, b, o stay dry
  drop ......... a thrown drop, longer the way it flew
  pour ......... one line poured by hand: thick where the hand slows, thin where it hurries
  lids ......... the two o's of `Joos` as a deadpan pair of eyes
  socials ...... the picture he chose, cut for each app
  smear ........ one stroke of a wet finger, going dry in streaks
  PICS ......... the pictures

    python3 source/profile_words.py draw DIR [NAME...]    the pictures, 1080 x 1080
    python3 source/profile_words.py socials DIR           Sam's picture (4A) in each app's size
    python3 source/profile_words.py four DIR              4 as sent (4A), with the look (4B), as a prop in our films (4C)
    python3 source/profile_words.py line OUT.jpg DIR      all of them as circles at phone sizes, on light and dark
"""
import math
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, 'fonts', 'TikTokSans-Bold.woff')
CRAN, WHITE, INK = (190, 24, 48), (255, 255, 255), (30, 26, 28)          # the carton's red (profile_pics.CRAN)
N, K = 1080, 3                                        # the picture; drawn this many times larger
M = N * K


def blank():
    return np.zeros((M, M), np.float32)


def blur(a, s):
    return cv2.GaussianBlur(a, (0, 0), s * K)


def letter(ch, size, x, base, turn=0., track=0.):
    """One letter of the carton's lettering: its left edge at x, standing on `base`. Returns its mask, its right edge."""
    f = ImageFont.truetype(FONT, size * K)
    im = Image.new('L', (M, M))
    l, t, r, b = f.getbbox(ch, anchor='ls')
    ImageDraw.Draw(im).text((x * K - l, base * K), ch, font=f, fill=255, anchor='ls')
    if turn:
        im = im.rotate(turn, Image.BICUBIC, center=(x * K + (r - l) / 2, base * K))
    return np.asarray(im, np.float32) / 255, x + (r - l) / K + track


def letters(text, wide, cx, base, gap=.055, nudge=(), tall=1.):
    """A word `wide` across, centred on cx. nudge: (turn, up, size) for each letter, so it sits by hand; tall: stretched."""
    probe = ImageFont.truetype(FONT, 1000)
    w = [(lambda b: b[2] - b[0])(probe.getbbox(c)) / 1000 for c in text]
    size = wide / (sum(w) + gap * (len(text) - 1))
    x, out = cx - wide / 2, []
    for i, c in enumerate(text):
        turn, up, k = nudge[i] if i < len(nudge) else (0, 0, 1)
        m, _ = letter(c, int(round(size * k)), x, base - up, turn)
        if tall != 1:
            m = cv2.warpAffine(m, np.float32([[1, 0, 0], [0, tall, base * K * (1 - tall)]]), (M, M))
        out.append(m)
        x += (w[i] + gap) * size
    return out


def noise(seed, scale):
    """Uneven table: smooth blotches about `scale` dots across, -1 to 1."""
    r = np.random.default_rng(seed)
    n = int(N / scale) + 4
    a = cv2.resize(r.normal(size=(n, n)).astype(np.float32), (M, M), interpolation=cv2.INTER_CUBIC)
    return a / (np.abs(a).max() + 1e-6)


def gaps(m, reach=30):
    """Where a letter must stay open to be read: the middle of its holes and notches (a, b, o; the bays of C, s, n)."""
    y, x = np.where(m > .5)
    pad = 2 * reach * K
    y0, x0 = max(0, y.min() - pad), max(0, x.min() - pad)
    z = (m[y0:y.max() + pad, x0:x.max() + pad] > .5).astype(np.uint8)
    r = reach * K
    shut = cv2.distanceTransform(1 - z, cv2.DIST_L2, 5) < r
    shut = cv2.distanceTransform(shut.astype(np.uint8), cv2.DIST_L2, 5) > r
    bay = (shut & (z == 0)).astype(np.uint8)
    far = cv2.distanceTransform(1 - z, cv2.DIST_L2, 5) * bay
    out = np.zeros(m.shape, bool)
    n, lab = cv2.connectedComponents(bay, connectivity=4)
    w = np.zeros(z.shape, bool)
    for i in range(1, n):
        k = lab == i
        if far[k].max() > 7 * K:
            w |= k & (far > .5 * far[k].max())
    out[y0:y0 + z.shape[0], x0:x0 + z.shape[1]] = w
    return out


def settle(ms, grow=1.25, seed=1, rough=.16, skin=5., steps=22, core=.5, lobe=62, lean=(0, 0), more=None, reach=30):
    """Let these letters lie as juice: every step its skin pulls it smooth, dry patches hold it back and wet ones draw it
    on, and the edge is put where the amount of juice comes out the same. The middle of every stroke stays wet (core: how
    much of it; 1 = the whole letter), the gaps() stay dry. lean: which way the table slopes. more: juice beyond the letters."""
    ms = ms if isinstance(ms, list) else [ms]
    shape = union(ms)
    dry = np.zeros(shape.shape, bool)
    if reach:
        for m in ms:
            dry |= gaps(m, reach)
    solid = shape > .5
    deep = cv2.distanceTransform(solid.astype(np.uint8), cv2.DIST_L2, 5)
    ridge = cv2.dilate(deep, np.ones((3, 3)), iterations=14 * K)
    wet = solid & (deep >= (1 - core) * ridge)
    if more is not None:
        solid = solid | (more > .5)
        wet |= more > .5
        dry &= cv2.dilate(more, np.ones((3, 3)), iterations=16 * K) < .5
    want = int(solid.sum() * grow)
    table = rough * (noise(seed, lobe) + .6 * noise(seed + 50, lobe * .45) + .5 * noise(seed + 90, lobe * 2.4))
    near = solid.astype(np.uint8)
    if any(lean):
        near = np.maximum(near, cv2.warpAffine(near, np.float32([[1, 0, lean[0] * K], [0, 1, lean[1] * K]]), (M, M)))
    hold = cv2.distanceTransform(1 - near, cv2.DIST_L2, 5) / K / 60                           # it only reaches so far
    chi = solid.astype(np.float32)
    for _ in range(steps):
        u = blur(chi, skin) + table - hold
        u[dry] = -9
        u[wet] = 9
        cut = np.partition(u.ravel()[::7], -want // 7)[-want // 7]
        chi = (u > cut).astype(np.float32)
    return close(chi) if core < 1 else chi


def close(chi, skin=2.6, steps=4):
    """Last of all, the skin closes over every nick; thin strokes keep their width."""
    for _ in range(steps):
        chi = (blur(chi, skin) > .47).astype(np.float32)
    return chi


def drop(a, x, y, r, long=1., turn=0.):
    cv2.ellipse(a, (int(x * K), int(y * K)), (int(r * long * K), int(r * K)), turn, 0, 360, 1., -1, cv2.LINE_AA)
    return a


def curve(pts, step=.012):
    """A smooth line through these points."""
    p = np.asarray(pts, float)
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for t in np.linspace(0, 1, max(4, int(np.linalg.norm(c - b) / step)), endpoint=False):
            out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [p[-2]])


def pour(a, pts, x, base, u, w, seed):
    """One line poured in one go. u: a small letter's size across and up; w: how thick, dots."""
    p = curve(pts)
    r = np.random.default_rng(seed)
    d = np.gradient(p, axis=0)
    turn = np.abs(np.gradient(np.unwrap(np.arctan2(d[:, 1], d[:, 0]))))
    turn = np.convolve(np.pad(turn, 12, 'edge'), np.ones(25) / 25, 'valid')
    s = np.linspace(0, 1, len(p))
    wave = np.interp(s, np.linspace(0, 1, 9), r.uniform(-.17, .17, 9))
    ends = .38 * np.exp(-(s / .06) ** 2) + r.uniform(.35, .75) * np.exp(-((1 - s) / .07) ** 2)
    th = w * (.88 + wave + ends + np.minimum(.35, turn * 3.2))
    for (px, py), t in zip(p, th):
        cv2.circle(a, (int((x + px * u[0]) * K * 16), int((base - py * u[1]) * K * 16)), int(t / 2 * K * 16), 1., -1, cv2.LINE_AA, 4)
    return a


def done(mask, px=N):
    m = cv2.resize(blur(np.clip(mask, 0, 1), .35 * N / px), (px, px), interpolation=cv2.INTER_AREA)[..., None]
    return Image.fromarray((np.array(WHITE) * (1 - m) + np.array(CRAN) * m + .5).astype(np.uint8))


def union(ms):
    return np.maximum.reduce(ms)


# ------------------------------------------------------------------------------------------------ the pictures
TOP, LOW = 484, 778                                       # the two lines the words stand on


def printed(text, wide, cx, base):
    """A word exactly as the carton prints it, its own spacing kept."""
    f = ImageFont.truetype(FONT, 1000).getbbox(text, anchor='ls')
    return letter(text, int(round(wide * 1000 / (f[2] - f[0]))), cx - wide / 2, base)[0]


def carton():
    """The carton's words as printed."""
    return done(np.maximum(printed('Cranbri', 890, 540, TOP), printed('Joos', 690, 540, LOW + 12)))


def spilled(seed=12):
    """Both words are the spill."""
    a = (letters('Cranbri', 868, 536, TOP - 4, .07, [(3, 0, 1.03), (-2, 5, 1), (2, -4, 1), (-3, 3, 1), (1, 0, 1), (4, -5, 1), (-3, 3, 1.04)], 1.2)
         + letters('Joos', 676, 528, LOW + 26, .06, [(-3, 4, 1), (4, -3, 1), (-6, 6, 1.02), (3, -2, 1)], 1.12))
    tail = blank()
    for z in ((838, 800, 30, 1.5, 24), (880, 822, 17, 1.6, 20)):
        drop(tail, *z)
    a = settle(a, 1.3, seed, .2, 5, core=.72, lean=(7, 9), more=tail)
    b = blank()
    for z in ((936, 838, 11, 1.5, 24), (916, 652, 12, 1.3, -20)):
        drop(b, *z)
    return done(np.maximum(a, settle(b, 1.0, 9, .06, 2.5, 8, reach=0)))


def melt():
    """The carton's words as printed, but `Joos` is standing in what has run out of it."""
    a = printed('Cranbri', 884, 540, TOP - 14)
    j = [printed('Joos', 690, 540, LOW - 14)]
    pool = blank()
    edge = curve([(142, 812), (150, 788), (182, 776), (262, 772), (330, 756), (420, 764), (512, 750), (600, 766), (700, 752),
                  (790, 764), (862, 770), (908, 786), (916, 810), (890, 828), (838, 832), (770, 834), (706, 860), (610, 872),
                  (540, 850), (440, 852), (372, 882), (286, 874), (238, 842), (188, 838), (156, 832), (142, 812)], 6)
    cv2.fillPoly(pool, [(edge * K).astype(np.int32)], 1.)
    j = settle(j, 1.05, 23, .16, 5, core=1, more=pool, reach=0)
    sunk = np.clip((np.arange(M, dtype=np.float32) / K - (LOW - 130)) / 80, 0, 1)[:, None]
    j = (blur(j, 1) * (1 - sunk) + blur(close(j, 4.5, 5), 1) * sunk > .5).astype(np.float32)      # crisp print above, juice below
    b = blank()
    for z in ((944, 852, 9, 1.6, 12), (452, 910, 12, 1.7, 6)):
        drop(b, *z)
    return done(union([a, j, settle(b, 1.0, 9, .06, 2.5, 8, reach=0)]))


C = [(1.24, 1.46), (1.05, 1.78), (.66, 1.92), (.22, 1.62), (.02, 1.0), (.14, .36), (.52, .0), (.98, .08), (1.3, .4)]
R1 = [(.0, 1.03), (.04, .5), (.02, .0), (.06, .5), (.22, .86), (.44, 1.02), (.68, .9)]
A = [(.80, .84), (.5, 1.02), (.14, .8), (.0, .42), (.2, .03), (.54, .1), (.78, .5), (.86, .98), (.84, .42), (.92, .05), (1.12, .1)]
NN = [(.02, .98), (.04, .5), (.0, .0), (.07, .52), (.3, .92), (.6, .98), (.76, .62), (.76, .02)]
B = [(.06, 1.98), (.03, 1.0), (.04, .12), (.32, -.03), (.7, .18), (.8, .58), (.54, .97), (.24, .88), (.05, .56)]
R2 = [(.03, .96), (.0, .45), (.04, -.04), (.05, .46), (.18, .82), (.38, .98), (.62, 1.0)]
I = [(.0, .98), (.03, .5), (.0, .1), (.14, -.02)]
J = [(.84, 1.72), (.9, 1.1), (.84, .3), (.52, -.05), (.14, .06), (.0, .4)]
O1 = [(.5, 1.0), (.14, .84), (.0, .44), (.24, .02), (.62, .05), (.86, .5), (.68, .92), (.42, 1.0)]
O2 = [(.58, .96), (.2, .96), (.0, .5), (.22, .03), (.62, .0), (.88, .42), (.76, .86), (.46, 1.0), (.3, .86)]
S = [(.68, .84), (.42, 1.03), (.1, .86), (.18, .58), (.5, .44), (.68, .2), (.42, -.04), (.0, .1)]


def lids(a, look=0., low=.33):
    """The two o's of `Joos` as our films' resting face: lids a little low, the pupil hanging from the lid. Red and white
    only. look: which way they look (-1 to 1); low: how far down the lids are."""
    n, lab, st, _ = cv2.connectedComponentsWithStats((a < .5).astype(np.uint8), connectivity=4)
    eye = sorted((i for i in range(1, n) if i != lab[0, 0] and st[i, 1] > TOP * K), key=lambda i: -st[i, 4])[:2]
    y, x = np.mgrid[0:M, 0:M].astype(np.float32)
    top, tall = min(st[i, 1] for i in eye), max(st[i, 3] for i in eye)
    lid = top + low * tall                                                                    # one level for both: deadpan
    for i in sorted(eye, key=lambda i: st[i, 0]):
        l, t, w, h = st[i, :4]
        hole = lab == i
        cx = l + w / 2
        a[hole & (y < lid + .05 * (x - cx))] = 1
        a[hole & (np.hypot(x - cx - look * .2 * w, y - lid - .09 * h) < .27 * w)] = 1
    return (blur(a, 1.3) > .5).astype(np.float32)


def poured(eyes=False, bare=False):
    """Written by pouring it. eyes: the o's look back (lids). bare: the shape alone, for socials()."""
    ms = []
    x = 118
    for i, (p, up, room) in enumerate(((C, 0, .30), (R1, -5, .36), (A, 4, .34), (NN, -4, .46), (B, 3, .42), (R2, -5, .38), (I, 3, 0))):
        ms.append(pour(blank(), p, x, TOP - 30 - up, (108, 140), 32, 30 + i))
        x += (max(q[0] for q in p) + room) * 108
    drop(ms[-1], x - 12, 258, 20, 1.12, 30)
    x = 180 if eyes else 214
    for i, (p, up, room) in enumerate(((J, 0, .34), (O1, 5, .30), (O2, -6, .36), (S, 4, 0))):
        o = eyes and p in (O1, O2)
        u = (194, 182) if o else (146, 172)                                                   # room for the eyes
        ms.append(pour(blank(), p, x, LOW + 38 - up, u, 35 if o else 42, 60 + i))
        x += max(q[0] for q in p) * u[0] + room * 146
    a = settle(ms, 1.03, 41, .09, 3., 12, .8, 48, reach=0)
    if eyes:
        return lids(a)
    for z in ((904, 836, 14, 1.35, -14), (957, 803, 6, 1.5, -32)):          # the last of it, lifting away
        drop(a, *z)
    return a if bare else done(a)


SOCIALS = {'tiktok-instagram-1080': 1080, 'youtube-800': 800, 'x-400': 400}


def socials(d, room=.90):
    """Sam's picture (4A, 28 Dec) cut for each app: the words centred in the circle by their own outline, reaching `room`
    of the way to its edge, each size made from the large drawing and never from a smaller one."""
    a = poured(bare=True)
    pts = np.argwhere(a > .5)[:, ::-1]
    (cx, cy), rad = cv2.minEnclosingCircle(cv2.convexHull(pts.astype(np.float32)))
    k = room * M / 2 / rad
    a = cv2.warpAffine(a, np.float32([[k, 0, M / 2 - k * cx], [0, k, M / 2 - k * cy]]), (M, M), flags=cv2.INTER_AREA)
    print(f'words at {k:.0%} of their size, moved {(M / 2 - cx) / K:.0f} across, {(M / 2 - cy) / K:.0f} down')
    for n, px in SOCIALS.items():
        out = os.path.join(d, f'cranbrijoos-{n}.png')
        done(a, px).save(out, optimize=True)
        print(out)


def stare():
    """The poured words, and the o's look back."""
    return done(poured(True))


def film():
    """The same as a prop in our films: the thin dark line round it, on our paper."""
    import house_look
    a = poured(True)
    solid = (a > .5).astype(np.uint8)
    d = cv2.distanceTransform(solid, cv2.DIST_L2, 5) + cv2.distanceTransform(1 - solid, cv2.DIST_L2, 5)
    im = np.asarray(done(a), np.float32)
    m = cv2.resize((d < 2.1 * K).astype(np.float32), (N, N), interpolation=cv2.INTER_AREA)[..., None]
    return house_look.for_sam(Image.fromarray((im * (1 - m) + np.array(INK) * m + .5).astype(np.uint8)))


def smear(a, pts, x, base, u, w, seed, juice=1.):
    """One stroke of a wet finger: full at the start, streaks as the juice runs out. juice: how far it lasts (1 = the
    stroke's end is just going dry)."""
    r = np.random.default_rng(seed)
    p = curve(pts, .01) * u
    p = np.stack([x + p[:, 0], base - p[:, 1]], 1)
    d = np.gradient(p, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
    n = np.stack([-d[:, 1], d[:, 0]], 1)
    run = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    full, k = run[-1], 23
    lane = np.convolve(r.normal(size=k + 4), [.25, .5, .25], 'same')[2:-2]                 # neighbours dry together
    for j in range(k):
        v = (j + .5) / k * 2 - 1
        last = juice * (.98 + .3 * lane[j] - .28 * abs(v) ** 3)                              # the finger's edges go first
        flick = np.interp(run, np.arange(0, full + 40, 13), r.normal(0, .075, len(np.arange(0, full + 40, 13))))
        on = run / max(full, 190) + flick < last
        on |= run < 26
        wide = w / 2 * np.interp(run, [0, 14, 60, full], [.86, 1.1, 1.0, .93])
        q = p + n * (v * wide * 1.)[:, None]
        cap = w / 2 * math.sqrt(max(0, 1 - v * v)) - w * .16                                 # a round fingertip at each end
        q = np.vstack([q[:1] - d[:1] * cap, q, q[-1:] + d[-1:] * cap])
        on = np.r_[on[:1], on, on[-1:]]
        z = (q * K * 16).astype(np.int32)
        for i in np.flatnonzero(on[:-1] & on[1:]):
            cv2.line(a, tuple(map(int, z[i])), tuple(map(int, z[i + 1])), 1., max(1, int(w / k * 1.5 * K)), cv2.LINE_8, 4)
    return a


FINGER = {
    'C': [([(1.22, 1.44), (1.04, 1.76), (.64, 1.88), (.2, 1.58), (.02, .96), (.14, .34), (.52, .02), (.96, .08), (1.24, .36)], .98)],
    'r': [([(.0, 1.04), (.03, .5), (.02, -.02)], 1.3), ([(.05, .52), (.24, .88), (.46, 1.0), (.7, .9)], 1.1)],
    'a': [([(.78, .88), (.46, 1.02), (.1, .78), (.02, .4), (.24, .02), (.58, .12), (.8, .48)], 1.0), ([(.86, 1.02), (.84, .5), (.92, -.02)], 1.2)],
    'n': [([(.02, 1.0), (.04, .5), (.0, -.03)], 1.25), ([(.05, .5), (.28, .9), (.58, .96), (.76, .62), (.78, .0)], .94)],
    'b': [([(.06, 1.92), (.03, 1.0), (.04, .02)], 1.05), ([(.06, .62), (.32, .98), (.68, .84), (.8, .44), (.56, .02), (.22, .0), (.04, .2)], .98)],
    'R': [([(.03, .98), (.0, .45), (.05, -.04)], 1.2), ([(.04, .46), (.2, .84), (.42, 1.0), (.66, .96)], .95)],
    'i': [([(.0, .98), (.03, .5), (.02, -.02)], 1.15)],
    'J': [([(.82, 1.74), (.87, 1.1), (.82, .32), (.5, -.03), (.14, .08), (.0, .44)], .93)],
    'o': [([(.5, 1.0), (.14, .84), (.0, .44), (.24, .02), (.62, .05), (.86, .5), (.68, .92), (.42, 1.02)], .97)],
    'O': [([(.6, .97), (.2, .95), (.0, .5), (.22, .03), (.62, .0), (.88, .42), (.78, .84), (.5, 1.0)], .9)],
    's': [([(.7, .86), (.42, 1.03), (.1, .86), (.18, .58), (.5, .44), (.7, .2), (.42, -.03), (.0, .1)], .9)]}


def finger():
    """Written with a finger dipped in it: every stroke starts wet and runs dry."""
    a = blank()
    for word, x, base, u, w, gap, seed in (('CranbRi', 122, TOP - 24, (106, 136), 39, .43, 11), ('JoOs', 222, LOW + 32, (142, 168), 52, .43, 47)):
        for i, c in enumerate(word):
            up = (0, -4, 3, -3, 2, -5, 3)[i]
            for j, (pts, juice) in enumerate(FINGER[c]):
                smear(a, pts, x, base - up, u, w, seed + 10 * i + j, juice)
            x += (max(q[0] for pts, _ in FINGER[c] for q in pts) + gap) * u[0]
        if word[-1] == 'i':
            drop(a, x - gap * u[0] + 2, base - 1.52 * u[1], 23, 1.15, 62)
    return done((blur(a, .9) > .5).astype(np.float32))


PICS = {'carton': carton, 'spilled': spilled, 'melt': melt, 'poured': poured, 'finger': finger}
FOUR = {'as-sent': poured, 'stare': stare, 'film': film}                              # his pick, 4, and what it could gain


def save(a):
    name, d, i = a
    out = os.path.join(d, f'{i}-{name}.png')
    {**PICS, **FOUR}[name]().save(out, optimize=True)
    return out


def line(out, d):
    """Every picture in DIR as a phone shows it: a circle, large, on a profile page and beside a comment; light and dark."""
    f = ImageFont.truetype(FONT, 44)
    fs = sorted(x for x in os.listdir(d) if x[:1].isdigit() and x.endswith('.png'))
    W = Image.new('RGB', (480 * len(fs) + 40, 1010), (244, 244, 245))
    ImageDraw.Draw(W).rectangle((0, 800, W.width, 1010), fill=(18, 18, 20))
    for i, n in enumerate(fs):
        im = Image.open(os.path.join(d, n)).convert('RGB')
        for r, x, y in ((440, 40, 90), (150, 110, 590), (72, 320, 629), (150, 110, 830), (72, 320, 869)):
            m = Image.new('L', (r * 4, r * 4))
            ImageDraw.Draw(m).ellipse((0, 0, r * 4 - 1, r * 4 - 1), fill=255)
            W.paste(im.resize((r, r), Image.LANCZOS), (i * 480 + x, y), m.resize((r, r), Image.LANCZOS))
        ImageDraw.Draw(W).text((i * 480 + 235, 22), n.split('-')[0], font=f, fill=(20, 20, 20))
    W.save(out, quality=93)
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['draw']:
        from multiprocessing import get_context
        os.makedirs(a[1], exist_ok=True)
        jobs = [(n, a[1], i + 1) for i, n in enumerate(PICS) if not a[2:] or n in a[2:]]
        with get_context('forkserver').Pool(3) as p:
            for r in p.imap_unordered(save, jobs):
                print(r, flush=True)
    elif a[:1] == ['four']:
        os.makedirs(a[1], exist_ok=True)
        for i, n in enumerate(FOUR):
            print(save((n, a[1], '4' + 'ABC'[i])), flush=True)
    elif a[:1] == ['socials']:
        os.makedirs(a[1], exist_ok=True)
        socials(a[1])
    elif a[:1] == ['line']:
        print(line(a[1], a[2]))
    else:
        print(__doc__)
