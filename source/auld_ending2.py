#!/usr/bin/env python3
"""MAP  auld_ending2: the last scene of Auld Lang Syne (Sam, 31 Dec 2026): straight up from the London Eye, over London, through the cloud, the whole Earth, the
beaver from Dam flies by, cut to black, HAPPY NEW YEAR in cranberry. No people kit, no plan: every picture is worked out from the time alone.

    python3 source/auld_ending2.py stills OUT_DIR T [T ...]
    python3 source/auld_ending2.py final OUT.mp4 [--small] [--nostamp]

  the camera ........ camera(t): how far (D), how steeply it looks down (E), which way (A); one unbroken pull-back, metres round the Eye, a true round Earth
  the ground ........ earth(): sea, land, towns and the lit edge, a ray for every dot; world() the map it reads (source/data/auld_ending2_world.npz, Natural Earth, public domain)
  London ............ city(): river, bridges, blocks, streets, landmarks, the Eye, the crowd on the South Bank
  cloud, stars, fireworks, beaver(), words()
"""
import math
import os
import subprocess
import sys
from multiprocessing import Pool

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fireworks                 # noqa: E402

cv2.setNumThreads(1)
FPS, N, START = 12, 124, 87.6667
W, H, SS = 1080, 1920, 2
F, CX, CY = 1100., 540., 900.
RE = 6371000.
LAT0, LON0 = 51.5033, -0.1196
INK = (20, 16, 16)
SKY, SPACE = (27, 33, 68), (17, 18, 32)
SEA, LAND, TOWN = (33, 47, 84), (58, 74, 72), (116, 92, 64)
RIVER, GROUND, PARK = (48, 74, 124), (56, 56, 68), (54, 70, 62)
TREE = ((42, 60, 52), (48, 68, 56), (38, 54, 50))
GLOW, WARM = (246, 196, 104), (236, 160, 76)
CRAN = (179, 18, 63)


# ---------------------------------------------------------------------------------------------- the camera
def pchip(x, y, t, first=None):
    """A smooth line through the points that never overshoots."""
    x, y = np.array(x, float), np.array(y, float)
    h, d = np.diff(x), np.diff(y) / np.diff(x)
    m = np.zeros(len(x))
    for i in range(1, len(x) - 1):
        if d[i - 1] * d[i] > 0:
            a, b = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
            m[i] = (a + b) / (a / d[i - 1] + b / d[i])
    m[0], m[-1] = d[0] * .5 if first is None else first, d[-1]
    t = min(max(t, x[0]), x[-1])
    i = min(int(np.searchsorted(x, t, 'right')) - 1, len(h) - 1)
    s = (t - x[i]) / h[i]
    return ((1 + 2 * s) * (1 - s) ** 2 * y[i] + s * (1 - s) ** 2 * h[i] * m[i] + s * s * (3 - 2 * s) * y[i + 1] + s * s * (s - 1) * h[i] * m[i + 1])


def smooth(t, a, b):
    k = min(max((t - a) / (b - a), 0.), 1.)
    return k * k * (3 - 2 * k)


HUB0, HORIZON0, D0 = (514., 733.), 1285., 136.4     # ending1's last picture: the middle of its wheel, its far bank, and how far off that makes us


CROWD0 = True                                      # True when source/data/auld_ending1_last.png shows ending1's crowd from behind, as it ends now


class Cam:
    pass


def camera(t):
    c = Cam()
    c.t = t
    d = c.d = math.exp(pchip([0, .4, .9, 1.4, 1.9, 2.4, 2.9, 3.5, 4.2, 6.9], [math.log(v) for v in (D0, 330, 1900, 9000, 38000, 170000, 760000, 3.4e6, 1.12e7, 1.28e7)], t, .30))
    e = math.radians(pchip([0, .4, 1.0, 1.6, 2.3, 3.0, 3.6, 6.9], [0, 9, 38, 66, 72, 62, 58, 57], t, 0.))
    a = math.radians(262 + 98 * smooth(t, .3, 3.3) - 9 * (1 - smooth(t, 0, 1.4)))
    c.cx, c.cy = CX + (HUB0[0] - CX) * (1 - smooth(t, 0, 1.2)), CY + (HORIZON0 - CY) * (1 - smooth(t, 0, 1.2))      # the page slides: ending1 looks level, with its horizon low on the page
    fw = np.array([math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), -math.sin(e)])
    up = np.array([math.sin(a) * math.sin(e), math.cos(a) * math.sin(e), math.cos(e)])
    tgt = np.array([0, 0, 8. * (1 - smooth(t, .4, 1.4))])
    c.C = tgt - d * fw
    k = smooth(t, 2.9, 4.2)
    if k:
        v = np.array([0, 0, -RE]) - c.C
        fw = fw * (1 - k) + k * v / np.linalg.norm(v)
        fw /= np.linalg.norm(fw)
        up = up - fw * (up @ fw)
        up /= np.linalg.norm(up)
    c.F, c.U, c.R = fw, up, np.cross(fw, up)
    c.alt = np.linalg.norm(c.C + [0, 0, RE]) - RE
    return c


def see(c, P):
    """Points in metres to dots of the finished page: (x, y, how far in front)."""
    q = np.asarray(P, float) - c.C
    z = q @ c.F
    zz = np.where(z > 1e-3, z, 1e-3)
    return np.stack([c.cx + F * (q @ c.R) / zz, c.cy - F * (q @ c.U) / zz], -1), z


_la, _lo = math.radians(LAT0), math.radians(LON0)
_UP = np.array([math.cos(_la) * math.cos(_lo), math.cos(_la) * math.sin(_lo), math.sin(_la)])
_EA = np.array([-math.sin(_lo), math.cos(_lo), 0])
_NO = np.cross(_UP, _EA)
AX = np.stack([_EA, _NO, _UP])                    # rows: east, north, up at the Eye


def place(lon, lat, h=0.):
    """Longitude and latitude to metres round the Eye, on the round Earth."""
    la, lo = np.radians(np.asarray(lat, float)), np.radians(np.asarray(lon, float))
    n = np.stack([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)], -1)
    return (n @ AX.T) * (RE + np.asarray(h, float)[..., None] if np.ndim(h) else RE + h) - [0, 0, RE]


def drop(x, y, z=0.):
    """Metres east and north of the Eye (and up), let down onto the round Earth."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    return np.stack([x, y, z - (x * x + y * y) / (2 * RE)], -1)


# ---------------------------------------------------------------------------------------------- the pen
def fill(im, q, col, line=0., ink=INK):
    q = np.round(np.asarray(q) * SS * 16).clip(-4e6, 4e6).astype(np.int32)
    cv2.fillPoly(im, [q], col, cv2.LINE_AA, 4)
    if line:
        cv2.polylines(im, [q], True, ink, max(1, int(round(line * SS))), cv2.LINE_AA, 4)


def stroke(im, q, col, w, closed=False):
    q = np.round(np.asarray(q) * SS * 16).clip(-4e6, 4e6).astype(np.int32)
    cv2.polylines(im, [q], closed, col, max(1, int(round(w * SS))), cv2.LINE_AA, 4)


def dot(im, x, y, r, col, line=0., ink=INK):
    if -50 < x < W + 50 and -50 < y < H + 50:
        cv2.circle(im, (int(x * SS * 16), int(y * SS * 16)), max(1, int(r * SS * 16)), col, -1, cv2.LINE_AA, 4)
        if line:
            cv2.circle(im, (int(x * SS * 16), int(y * SS * 16)), int(r * SS * 16), ink, max(1, int(round(line * SS))), cv2.LINE_AA, 4)


def near(c, P, m=2.):
    """A flat shape cut where it would pass behind the lens, then put on the page."""
    P = np.asarray(P, float)
    z = (P - c.C) @ c.F
    if (z > m).all():
        return see(c, P)[0]
    out = []
    for i in range(len(P)):
        a, b, za, zb = P[i - 1], P[i], z[i - 1], z[i]
        if (za > m) != (zb > m):
            out.append(a + (b - a) * (m - za) / (zb - za))
        if zb > m:
            out.append(b)
    return see(c, np.array(out))[0] if len(out) > 2 else None


def solid(im, c, P, col, line=0.):
    q = near(c, P)
    if q is not None and q[:, 0].max() > -20 and q[:, 0].min() < W + 20 and q[:, 1].max() > -20 and q[:, 1].min() < H + 20:
        fill(im, q, col, line)


def curve(P, n=8, closed=False):
    P = np.asarray(P, float)
    Q = np.vstack([P[-1:], P, P[:2]]) if closed else np.vstack([2 * P[:1] - P[1:2], P, 2 * P[-1:] - P[-2:-1]])
    s = np.linspace(0, 1, n, endpoint=False)[:, None]
    out = [.5 * (2 * Q[i] + (Q[i + 1] - Q[i - 1]) * s + (2 * Q[i - 1] - 5 * Q[i] + 4 * Q[i + 1] - Q[i + 2]) * s ** 2 + (3 * Q[i] - Q[i - 1] - 3 * Q[i + 1] + Q[i + 2]) * s ** 3)
           for i in range(1, len(Q) - 2)]
    return np.vstack(out + ([] if closed else [P[-1:]]))


# ---------------------------------------------------------------------------------------------- the ground
BOX = (-13., 46., 14., 62.)                       # the close map: west, south, east, north
FAR, CLOSE = 24., 380.                            # its dots to a degree: the whole world, and round Britain (cos 52: across is finer than up)
_W = {}


def world():
    if _W:
        return _W
    z = np.load(os.path.join(HERE, 'data', 'auld_ending2_world.npz'))

    def rings(n):
        i = z[n + '_i']
        return [z[n][a:b] for a, b in zip(i[:-1], i[1:])]

    def raster(sets, x0, y1, k, w, h):
        m = np.zeros((h, w), np.uint8)
        for rs, v in sets:
            for r in rs:
                cv2.fillPoly(m, [np.round((r - [x0, y1]) * [k, -k] * 16).astype(np.int32)], v, 8, 4)
        return m
    _W['far'] = raster(((rings('land'), 1), (rings('lakes'), 0), (rings('urban'), 2)), -180, 90, FAR, int(360 * FAR), int(180 * FAR))
    _W['close'] = raster(((rings('near'), 1), (rings('urban'), 2)), BOX[0], BOX[3], CLOSE, int((BOX[2] - BOX[0]) * CLOSE), int((BOX[3] - BOX[1]) * CLOSE))
    p = z['places']
    _W['places'] = p[p[:, 2] > 20000]
    return _W


SUN = np.array([.80, .42, -.52])
SUN /= np.linalg.norm(SUN)


def earth(c):
    """The page's bottom layer: sky or space, and the ground under every dot."""
    k = smooth(c.t, 1.7, 2.9)
    sky = tuple(int(round(a + (b - a) * k)) for a, b in zip(SKY, SPACE))
    im = np.empty((H * SS, W * SS, 3), np.uint8)
    im[:] = sky
    X, Y = np.meshgrid(((np.arange(W * SS) + .5) / SS - c.cx) / F, (c.cy - (np.arange(H * SS) + .5) / SS) / F)
    v = c.F + X[..., None] * c.R + Y[..., None] * c.U
    v /= np.linalg.norm(v, axis=2, keepdims=True)
    o = c.C + [0, 0, RE]
    b = v @ o
    oo = o @ o
    miss = np.sqrt(np.maximum(oo - b * b, 0))      # how near each line of sight passes to the Earth's middle
    disc = b * b - (oo - RE * RE)
    hit = (disc > 0) & (b < 0)
    if c.alt > 60000:                              # the air: a thin flat ring round the edge
        lit = (o + v * (-b)[..., None]) @ SUN / RE
        px = (np.arcsin(np.clip(miss / math.sqrt(oo), 0, 1)) - math.asin(RE / math.sqrt(oo))) * F
        ring = ~hit & (b < 0)
        im[ring & (px < 9)] = (66, 104, 158)
        im[ring & (px < 9) & (lit > .15)] = (150, 196, 230)
    s = -b[hit] - np.sqrt(disc[hit])
    n = (o + v[hit] * s[:, None]) / RE
    if c.alt < 25000:                              # over London it is all town
        im[hit] = GROUND
        return im, hit
    g = n @ AX
    lat, lon = np.degrees(np.arcsin(np.clip(g[:, 2], -1, 1))), np.degrees(np.arctan2(g[:, 1], g[:, 0]))
    wd = world()
    m = wd['far'][np.clip(((90 - lat) * FAR).astype(int), 0, wd['far'].shape[0] - 1), np.clip(((lon + 180) * FAR).astype(int), 0, wd['far'].shape[1] - 1)]
    if c.alt < 9e6:
        q = (lon > BOX[0]) & (lon < BOX[2] - .01) & (lat > BOX[1] + .01) & (lat < BOX[3])
        m[q] = wd['close'][((BOX[3] - lat[q]) * CLOSE).astype(int), ((lon[q] - BOX[0]) * CLOSE).astype(int)]
    K = np.zeros((H * SS, W * SS), np.uint8)
    k = min(max(math.log(c.alt / 30000) / math.log(12), 0), 1)
    town = [a + (b - a) * k for a, b in zip((66, 62, 66), TOWN)]
    pal = np.array([SEA, LAND, town if c.alt < 1.5e6 else LAND], np.uint8)
    im[hit] = pal[m]
    K[hit] = 1 + np.minimum(m, 1)
    d = n @ SUN                                    # the lit edge: two flat steps
    day = np.zeros((H * SS, W * SS), np.uint8)
    day[hit] = (d > -.02).astype(np.uint8) + (d > .16)
    for lv, cols in ((1, ((62, 92, 146), (92, 116, 106))), (2, ((112, 158, 206), (150, 170, 138)))):
        for land in (0, 1):
            im[(day == lv) & (K == 1 + land)] = cols[land]
    e = cv2.morphologyEx(K, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)) > 0
    im[e & hit_wide(hit)] = INK
    return im, hit


def hit_wide(h):
    return cv2.erode(h.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0


# ---------------------------------------------------------------------------------------------- London
THAMES = [(-.45, 51.43), (-.40, 51.39), (-.335, 51.395), (-.305, 51.41), (-.325, 51.435), (-.308, 51.457), (-.318, 51.47), (-.285, 51.488), (-.262, 51.471), (-.248, 51.484), (-.229, 51.488),
          (-.224, 51.475), (-.205, 51.467), (-.188, 51.462), (-.177, 51.476), (-.150, 51.4845), (-.130, 51.4862), (-.1235, 51.4925), (-.1216, 51.5009), (-.1212, 51.5040), (-.1190, 51.5075),
          (-.1140, 51.5095), (-.1040, 51.5098), (-.0945, 51.5088), (-.0877, 51.5078), (-.0754, 51.5055), (-.062, 51.5025), (-.050, 51.5045), (-.038, 51.5085), (-.0285, 51.505), (-.0275, 51.494),
          (-.021, 51.4855), (-.008, 51.4845), (.001, 51.492), (-.002, 51.501), (.004, 51.5075), (.012, 51.502), (.016, 51.494), (.035, 51.4935), (.065, 51.4965), (.092, 51.507), (.125, 51.511),
          (.170, 51.498), (.205, 51.482), (.250, 51.465), (.310, 51.4605), (.355, 51.448), (.41, 51.458), (.46, 51.485), (.56, 51.495)]
WIDE = np.interp(np.arange(len(THAMES)), [0, 8, 14, 18, 24, 30, 38, 43, 46, 49], [90, 130, 190, 240, 235, 330, 430, 700, 900, 1500])
KX, KY = 69400., 111200.


def xy(lon, lat):
    return np.stack([(np.asarray(lon) - LON0) * KX, (np.asarray(lat) - LAT0) * KY], -1)


_mid = curve(np.column_stack([xy(*np.array(THAMES).T), WIDE]), 8)
MID, MW = _mid[:, :2], _mid[:, 2]
_tan = np.gradient(MID, axis=0)
_tan /= np.linalg.norm(_tan, axis=1, keepdims=True)
_nor = np.stack([-_tan[:, 1], _tan[:, 0]], 1)
BRIDGES = [(-.1218, 51.5009), (-.1200, 51.5062), (-.1168, 51.5086), (-.1045, 51.5096), (-.0945, 51.5088), (-.0877, 51.5078), (-.0754, 51.5055), (-.1225, 51.4945), (-.1267, 51.4875), (-.150, 51.4845),
           (-.172, 51.4815), (-.188, 51.4625), (-.213, 51.4685), (-.229, 51.488), (-.287, 51.4875), (.25, 51.465)]
# the real parks, corner by corner; their water; the lamplit paths across them
PARKS = [[(-.1877, 51.5103), (-.1735, 51.5120), (-.1590, 51.5132), (-.1535, 51.5085), (-.1512, 51.5035), (-.1600, 51.5022), (-.1745, 51.5018), (-.1875, 51.5020)],                                       # Hyde Park
         [(-.1500, 51.5034), (-.1415, 51.5070), (-.1398, 51.5048), (-.1425, 51.5020)], [(-.1400, 51.5032), (-.1300, 51.5055), (-.1290, 51.5012), (-.1395, 51.5010)],                                      # Green Park, St James's
         [(-.1630, 51.5362), (-.1540, 51.5368), (-.1460, 51.5360), (-.1440, 51.5300), (-.1475, 51.5245), (-.1560, 51.5235), (-.1640, 51.5270), (-.1690, 51.5320)],                                        # Regent's Park
         [(-.1660, 51.4818), (-.1500, 51.4828), (-.1480, 51.4790), (-.1640, 51.4765)], [(-.0530, 51.5345), (-.0400, 51.5405), (-.0265, 51.5385), (-.0300, 51.5350), (-.0420, 51.5345)],                  # Battersea, Victoria Park
         [(-.0070, 51.4808), (.0045, 51.4800), (.0090, 51.4740), (.0020, 51.4710), (-.0040, 51.4740)],                                                                                                  # Greenwich
         [(-.187, 51.566), (-.178, 51.571), (-.170, 51.573), (-.158, 51.570), (-.150, 51.571), (-.148, 51.558), (-.162, 51.554), (-.166, 51.561), (-.176, 51.559)],                                       # Hampstead Heath
         [(-.295, 51.452), (-.275, 51.456), (-.262, 51.448), (-.252, 51.446), (-.258, 51.430), (-.280, 51.425), (-.290, 51.436), (-.300, 51.438)],                                                       # Richmond Park
         [(-.250, 51.444), (-.236, 51.448), (-.225, 51.446), (-.218, 51.430), (-.232, 51.427), (-.245, 51.422)]]                                                                                         # Wimbledon Common
LAKES = [([(-.1768, 51.5112), (-.1745, 51.5075), (-.1700, 51.5056), (-.1640, 51.5049), (-.1580, 51.5042)], 95), ([(-.1382, 51.5021), (-.1345, 51.5026), (-.1308, 51.5033)], 50),
         ([(-.1625, 51.5300), (-.1590, 51.5272), (-.1545, 51.5256), (-.1520, 51.5262)], 60), ([(-.1555, 51.4785), (-.1525, 51.4790)], 60)]
PATHS = [[(-.1590, 51.5132), (-.1512, 51.5035)], [(-.1590, 51.5132), (-.1660, 51.5075), (-.1745, 51.5018)], [(-.1735, 51.5120), (-.1720, 51.5065), (-.1700, 51.5020)], [(-.1877, 51.5060), (-.1790, 51.5068)],
         [(-.1512, 51.5035), (-.1600, 51.5032), (-.1875, 51.5032)], [(-.1590, 51.5132), (-.1535, 51.5060)], [(-.1500, 51.5034), (-.1398, 51.5048)], [(-.1460, 51.5051), (-.1425, 51.5020)],
         [(-.1395, 51.5012), (-.1300, 51.5040)], [(-.1475, 51.5245), (-.1500, 51.5300), (-.1560, 51.5366)], [(-.1690, 51.5320), (-.1560, 51.5300), (-.1440, 51.5300)], [(-.1660, 51.4800), (-.1490, 51.4808)],
         [(-.0530, 51.5345), (-.0265, 51.5385)], [(-.0040, 51.4806), (.0055, 51.4735)], [(-.187, 51.566), (-.148, 51.558)], [(-.170, 51.573), (-.162, 51.554)], [(-.295, 51.452), (-.258, 51.430)],
         [(-.275, 51.456), (-.280, 51.425)], [(-.236, 51.448), (-.232, 51.427)]]


def from_river(P):
    """Metres from each point to the water's edge (below nought: in it)."""
    out = np.empty(len(P))
    for i in range(0, len(P), 4000):
        d = np.linalg.norm(P[i:i + 4000, None] - MID[None], axis=2)
        j = d.argmin(1)
        out[i:i + 4000] = d[np.arange(len(j)), j] - MW[j] / 2
    return out


def in_shape(P, S):
    """Which points lie inside a closed shape."""
    x, y, m = P[:, 0], P[:, 1], np.zeros(len(P), bool)
    for (x0, y0), (x1, y1) in zip(np.roll(S, 1, 0), S):
        if y0 != y1:
            m ^= ((y0 > y) != (y1 > y)) & (x < (x1 - x0) * (y - y0) / (y1 - y0) + x0)
    return m


def park_shapes():
    """Each park's edge in metres, its corners a little rounded and never ruled."""
    out = []
    for p in PARKS:
        q = xy(*np.array(p).T)
        q = np.vstack([a + (b - a) * np.array([[.12], [.5], [.88]]) for a, b in zip(q, np.roll(q, -1, 0))])
        out.append(curve(q, 5, True))
    return out


def lake_shapes():
    out = []
    for p, w in LAKES:
        q = curve(xy(*np.array(p).T), 8)
        t = np.gradient(q, axis=0)
        t /= np.linalg.norm(t, axis=1, keepdims=True)
        h = w / 2 * np.sin(np.linspace(.12, np.pi - .12, len(q))) ** .4
        n = np.stack([-t[:, 1], t[:, 0]], 1) * h[:, None]
        out.append(np.vstack([q + n, (q - n)[::-1]]))
    return out


def in_park(P, by=26.):
    """Points inside a park, or within a street's width of one."""
    m = np.zeros(len(P), bool)
    for S in park_shapes():
        c = S.mean(0)
        r = np.linalg.norm(S - c, axis=1, keepdims=True)
        m |= in_shape(P, c + (S - c) * (r + by) / r)
    return m


def every(P, step):
    """Points a step apart along a line."""
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
    s = np.arange(0, d[-1], step)
    return np.stack([np.interp(s, d, P[:, i]) for i in (0, 1)], 1)


def _green():
    """The parks' trees (in clumps, thick round the edge, open grass between), and their lamps: along the railings and the paths."""
    r = np.random.default_rng(31)
    lakes, T, L = lake_shapes(), [], []
    paths = np.vstack([every(xy(*np.array(p).T), 20.) for p in PATHS])
    for S in park_shapes():
        a, b = S.min(0), S.max(0)
        big = (b - a).prod() > 3.2e6                                                          # the far, wild ones: fewer, larger clumps
        st = 105. if big else 36.
        g = np.stack(np.meshgrid(np.arange(a[0], b[0], st), np.arange(a[1], b[1], st)), -1).reshape(-1, 2)
        g = g + r.uniform(-.42, .42, g.shape) * st
        g = g[in_shape(g, S)]
        edge = np.array([np.hypot(*(S - p).T).min() for p in g])
        wood = np.sin(g[:, 0] / 130 + 1) + np.sin(g[:, 1] / 105 + g[:, 0] / 260)
        g = g[((edge < st * 2.2) | (wood > .15)) & (edge > st * .3)]
        for q in lakes:
            g = g[~in_shape(g, q)]
        g = g[np.array([np.hypot(*(paths - p).T).min() for p in g]) > st * .42]
        T.append(np.column_stack([g, r.uniform(.42, .68, len(g)) * st]))
        L.append(every(np.vstack([S, S[:1]]), 62.))
    L.append(np.vstack([every(xy(*np.array(p).T), 78.) for p in PATHS]))
    T = np.vstack(T)
    return T, r.integers(0, 3, len(T)), np.vstack(L)


def parks(im, c, line, jobs):
    """The ground of the parks and their water; the trees go in `jobs` with the buildings, the nearest last."""
    d = c.d
    if d < 450:
        return
    for S in park_shapes():
        solid(im, c, drop(*S.T), PARK, 0)
    if d < 40000:
        for q in lake_shapes():
            solid(im, c, drop(*q.T), RIVER, line)
    if d < 26000:
        T, tone, _ = london()['green']
        q, z = see(c, drop(T[:, 0], T[:, 1], T[:, 2] * .5))
        for i in np.nonzero((z > 60) & (q[:, 0] > -20) & (q[:, 0] < W + 20) & (q[:, 1] > -20) & (q[:, 1] < H + 20))[0]:
            r = T[i, 2] * F / z[i]
            if r > .7:
                jobs.append((z[i], lambda i=i, r=r: dot(im, *q[i], r, TREE[tone[i]], 1. if r > 4 else 0)))

def _blocks():
    r = np.random.default_rng(4)
    g = np.arange(-3300, 3301, 88.)
    P = np.stack(np.meshgrid(g, g), -1).reshape(-1, 2) + r.uniform(-9, 9, (len(g) ** 2, 2))
    a = .35
    P = P @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])
    P = P[(from_river(P) > 62) & ~in_park(P) & (np.hypot(*(P - [112, 0]).T) > 158)]
    P = P[np.hypot(*(P - xy(-.1246, 51.5002)).T) > 170]
    city = np.exp(-(np.hypot(*(P - xy(-.083, 51.514)).T) / 700) ** 2)
    n = len(P)
    h = r.uniform(14, 34, n) + city * r.uniform(0, 150, n) * (r.random(n) < .4)
    return P, r.uniform(24, 35, n), r.uniform(24, 35, n), h, r.integers(0, 5, n), a


def _lights():
    """London's lamps: the big roads out and round, and the streets between them."""
    r = np.random.default_rng(8)
    P, S = [], []
    n = 46000
    q = np.abs(r.normal(0, 1, n)) * 10500 + r.uniform(0, 1500, n)
    g = r.uniform(0, 2 * np.pi, n)
    p = np.stack([q * np.cos(g) * 1.1, q * np.sin(g) * .95], 1)
    k = r.random(n) < .75                         # most of them stand along streets
    st = 420.
    ax = r.integers(0, 2, n)
    snap = p.copy()
    snap[np.arange(n), ax] = np.round((snap[np.arange(n), ax] + 160 * np.sin(p[np.arange(n), 1 - ax] / 1900)) / st) * st + r.normal(0, 16, n)
    p[k] = snap[k]
    P.append(p)
    S.append(r.uniform(.6, 1.0, n))
    for i in range(17):                           # roads out of town
        s = np.arange(700, 30000, 95.)
        b = i * 2 * np.pi / 17 + r.uniform(-.12, .12)
        w = b + .16 * np.sin(s / r.uniform(3500, 7000) + r.uniform(0, 6))
        P.append(np.stack([s * np.cos(w), s * np.sin(w)], 1))
        S.append(np.full(len(s), 1.45))
    for R0, amp in ((5200, .10), (11500, .12), (25500, .09)):          # and round it
        w = np.arange(0, 2 * np.pi, 95 / R0)
        q = R0 * (1 + amp * np.sin(2 * w + 1) + amp * .6 * np.sin(3 * w + R0))
        P.append(np.stack([q * np.cos(w) * 1.08, q * np.sin(w) * .93], 1))
        S.append(np.full(len(w), 1.6))
    P, S = np.vstack(P), np.concatenate(S)
    m = (from_river(P) > 15) & ~in_park(P)
    P, S = P[m], S[m]
    G = _green()[2]                                # and the parks' own, along their railings and paths
    P, S = np.vstack([P, G]), np.concatenate([S, np.full(len(G), .95)])
    return P, S, r.integers(0, 4, len(P))


_L = {}


def london():
    if not _L:
        _L['blocks'], _L['lights'], _L['green'] = _blocks(), _lights(), _green()
        r = np.random.default_rng(2)
        # the New Year crowd along the South Bank, on the land side of the wheel
        n = 2600
        s = np.stack([16 + 205 * r.random(n) ** .62, r.uniform(-140, 140, n)], 1)
        s = np.vstack([s, np.stack([r.uniform(52, 118, 330), r.uniform(-46, 46, 330)], 1)])     # packed close round the lens, as in ending1
        s = s[(from_river(s) > 3) & (np.hypot(s[:, 0] - 32, np.abs(s[:, 1]) - 24) > 5)]
        s = s[np.abs(s[:, None] - _L['blocks'][0][None]).max(2).min(1) > 46]                   # nobody stands in a building
        _L['crowd'] = s[np.argsort(s[:, 0])], r.integers(0, 7, len(s)), r.uniform(0, 6, len(s))
    return _L


WALL = ((104, 92, 88), (92, 84, 92), (116, 102, 90), (84, 82, 98), (98, 94, 100))
PAVE = (92, 88, 112)
COAT = ((150, 76, 70), (84, 106, 150), (134, 128, 116), (92, 124, 104), (168, 134, 86), (118, 92, 134), (82, 88, 112))


def darker(c, k):
    return tuple(int(v * k) for v in c)


def box(im, c, x, y, hw, hd, z0, z1, ang, col, line, lights=0., seed=0, top=None):
    """A building: the sides that face us, its roof, its lit windows."""
    ca, sa = math.cos(ang), math.sin(ang)
    U, V = np.array([ca, sa]), np.array([-sa, ca])
    o = np.array([x, y])
    K = [o + U * a * hw + V * b * hd for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    g = -(x * x + y * y) / (2 * RE)
    for i in range(4):
        a, b = K[i], K[(i + 1) % 4]
        nrm = np.array([(b - a)[1], -(b - a)[0]])
        if nrm @ (c.C[:2] - a) <= 0:
            continue
        cc = col if i % 2 else darker(col, .82)
        solid(im, c, [(*a, z0 + g), (*b, z0 + g), (*b, z1 + g), (*a, z1 + g)], cc, line)
        if lights:
            r = np.random.default_rng(seed * 7 + i)
            wd = float(np.hypot(*(b - a)))
            nu, nz = max(2, int(wd / 7)), max(1, int((z1 - z0) / 5.5))
            for j in range(nu):
                for k in range(nz):
                    if r.random() < .45:
                        p, q = a + (b - a) * (j + .28) / nu, a + (b - a) * (j + .72) / nu
                        h0, h1 = z0 + g + (z1 - z0) * (k + .3) / nz, z0 + g + (z1 - z0) * (k + .78) / nz
                        solid(im, c, [(*p, h0), (*q, h0), (*q, h1), (*p, h1)], GLOW if r.random() < .7 else WARM)
    if c.C[2] > z1:
        solid(im, c, [(*k, z1 + g) for k in K], top or darker(col, .66), line)


def spire(im, c, x, y, hw, z0, z1, ang, col, line):
    ca, sa = math.cos(ang), math.sin(ang)
    U, V = np.array([ca, sa]) * hw, np.array([-sa, ca]) * hw
    o = np.array([x, y])
    K = [o - U - V, o + U - V, o + U + V, o - U + V]
    for i in range(4):
        a, b = K[i], K[(i + 1) % 4]
        if np.array([(b - a)[1], -(b - a)[0]]) @ (c.C[:2] - a) > 0:
            solid(im, c, [(*a, z0), (*b, z0), (x, y, z1)], col if i % 2 else darker(col, .8), line)


RIM, RIM2, POD, LEG = (106, 126, 222), (74, 80, 176), (206, 212, 234), (182, 184, 208)


def eye(im, c, line):
    """The London Eye as ending1 draws it: two blue rims with white lamps between, pale pods outside, two grey-white legs."""
    k = F / c.d
    R0, hz = 60., 76.
    g = np.linspace(0, 2 * np.pi, 121)
    n = np.array([math.cos(math.radians(17)), math.sin(math.radians(17)), 0])                   # it faces where we first stand
    s = np.array([-n[1], n[0], 0])
    at = lambda q, r, o=0.: np.outer(np.cos(q) * r, s) + np.outer(np.sin(q) * r, [0, 0, 1]) + [0, 0, hz] + n * o     # noqa: E731
    lw = lambda m: max(m * k, .8)                                                              # noqa: E731
    hub = see(c, [[0, 0, hz]])[0][0]
    turn = c.t * .05
    for q in np.arange(64) * 2 * np.pi / 64 + turn:
        stroke(im, [hub, see(c, at(np.array([q]), R0 - 5))[0][0]], (66, 70, 118), lw(.10))
    for sd in (-1, 1):                                                                         # the legs, down to the bank
        foot = see(c, [n * 12 + s * 23 * sd])[0][0]
        w = np.array([1., 0]) * k
        fill(im, [hub - w * 1.4, hub + w * 1.4, foot + w * 2.0, foot - w * 2.0], LEG)
    for r, w, col in ((R0 - 5.6, 1.1, RIM2), (R0 - .8, 1.7, RIM)):
        stroke(im, see(c, at(g, r))[0], col, lw(w), True)
    if k > .5:
        for x, y in see(c, at(np.arange(120) * 2 * np.pi / 120 + turn, R0 - 3.2))[0]:
            dot(im, x, y, max(.62 * k, .7), (240, 240, 244))
    for x, y in see(c, at(np.arange(32) * 2 * np.pi / 32 + turn, R0 + 2.6))[0]:
        a = np.linspace(0, 2 * np.pi, 21)
        fill(im, np.stack([x + max(2.9 * k, 1.4) * np.cos(a), y + max(1.75 * k, 1.) * np.sin(a)], 1), POD)
    dot(im, *hub, max(3.4 * k, 1.2), LEG)
    dot(im, *hub, max(1.6 * k, .8), RIM)


def parliament(im, c, line, lit):
    """The Houses of Parliament along the water, Victoria Tower at one end and Big Ben at the other."""
    b, v = xy(-.12463, 51.50070), xy(-.12555, 51.49845)
    stone, dark = (196, 156, 96), (120, 92, 66)
    u = (v - b) / np.hypot(*(v - b))
    ang = math.atan2(u[1], u[0])
    m = (b + v) / 2

    def ben():
        k = 1.25                                                                               # a little taller than life: it must be known at once
        ang = math.radians(29)                                                                 # one clock face square to us, never two like a pair of eyes
        box(im, c, *b, 9, 9, 0, 62 * k, ang, stone, line)
        box(im, c, *b, 10.5, 10.5, 62 * k, 78 * k, ang, (222, 184, 112), line)
        for i in range(4):                                                                     # the clock faces
            g = ang + i * np.pi / 2
            nr = np.array([math.cos(g), math.sin(g)])
            if nr @ (c.C[:2] - b) > 11:
                q = np.linspace(0, 2 * np.pi, 25)
                sd = np.array([-nr[1], nr[0]])
                face = lambda r: [(*(b + nr * 10.8 + sd * r * math.cos(a)), 70 * k + r * math.sin(a)) for a in q]     # noqa: E731,B023
                solid(im, c, face(8.2), (250, 240, 206), line)
                if F / c.d > .5:
                    for a, r in ((math.pi / 2, 7.), (math.pi / 2 + .12, 5.)):                  # midnight, just gone
                        p = see(c, [(*(b + nr * 11), 70 * k), (*(b + nr * 11 + sd * r * math.cos(a)), 70 * k + r * math.sin(a))])[0]
                        stroke(im, p, INK, max(1.1 * F / c.d, .5))
        spire(im, c, *b, 10.5, 78 * k, 104 * k, ang, dark, line)
    parts = [(np.hypot(*(b - c.C[:2])), ben)]

    def hall():
        box(im, c, *m, 118, 26, 0, 30, ang, stone, line, lit, 91, dark)
        for i in range(9):
            p = m + u * (i - 4) * 27 + np.array([-u[1], u[0]]) * 26 * (1 if np.array([-u[1], u[0]]) @ (c.C[:2] - m) > 0 else -1)
            spire(im, c, *p, 3.5, 28, 46, ang, stone, line)

    def vic():
        box(im, c, *v, 13, 13, 0, 92, ang, stone, line, lit, 92, dark)
        for sx in (-1, 1):
            for sy in (-1, 1):
                spire(im, c, *(v + np.array([sx, sy]) * 10), 4, 92, 110, ang, stone, line)
    return parts + [(np.hypot(*(m - c.C[:2])), hall), (np.hypot(*(v - c.C[:2])), vic)]


def bridge(im, c, i, line):
    p = xy(*BRIDGES[i])
    j = int(np.linalg.norm(MID - p, axis=1).argmin())
    n, w = _nor[j], MW[j] / 2 + 45
    t = _tan[j] * (13 if c.d < 6000 else 20)
    z = 11
    k = F / max(np.linalg.norm(c.C - [*MID[j], 0]), 1)
    if k * w < 1.5:
        return
    A, B = MID[j] - n * w, MID[j] + n * w
    if k > .4:                                                                                 # its side, and the piers in the water
        sd = 1 if t @ (c.C[:2] - MID[j]) > 0 else -1
        solid(im, c, [(*(A + t * sd), z), (*(B + t * sd), z), (*(B + t * sd), z - 5), (*(A + t * sd), z - 5)], (92, 96, 104), line)
        for s in np.linspace(-.7, .7, 5):
            q = MID[j] + n * w * s + t * sd
            solid(im, c, [(*(q - n * 5), z - 5), (*(q + n * 5), z - 5), (*(q + n * 5), 0), (*(q - n * 5), 0)], (78, 80, 92), line)
    solid(im, c, [(*(A - t), z), (*(B - t), z), (*(B + t), z), (*(A + t), z)], (128, 116, 108), line)
    for sd in (-1, 1):
        q, zz = see(c, [(*(A + (B - A) * s + t * sd), z + 5) for s in np.linspace(.03, .97, 13)])
        for a, zd in zip(q, zz):
            if zd > 5:
                dot(im, *a, min(max(1.5 * F / zd, .9), 5), GLOW)
    if i == 6 and k > .03:                                                                     # Tower Bridge
        for s in (-.36, .36):
            q = MID[j] + n * w * s
            box(im, c, *q, 14, 14, 0, 62, math.atan2(n[1], n[0]), (170, 150, 120), line)
            spire(im, c, *q, 15, 62, 88, math.atan2(n[1], n[0]), (96, 110, 130), line)


def spots(im, x, y, r, col):
    for a, b, q, k in zip(x, y, r, col):
        dot(im, a, b, q, k)


LAMP = ((250, 204, 116), (240, 170, 84), (246, 190, 100), (252, 226, 168))


def city(im, c):
    """London from the wheel's own height to the whole of it from the edge of space."""
    d, L = c.d, london()
    if d > 700000:
        return
    line = 1.5 if d < 2500 else 1. if d < 6000 else 0
    if d > 5000:                                                                               # the built-up town: one ragged patch, no straight edge
        g = np.linspace(0, 2 * np.pi, 90, endpoint=False)
        q = 24500 * (1 + .10 * np.sin(3 * g + 1) + .07 * np.sin(5 * g) + .06 * np.sin(11 * g + 2) + .04 * np.sin(17 * g))
        if d > 400000:
            solid(im, c, drop(q * np.cos(g) * 1.05, q * np.sin(g) * .92), GROUND, 1.)
    jobs = []
    parks(im, c, line, jobs)
    k = smooth(c.t, .1, .9)
    water = tuple(int(a + (b - a) * k) for a, b in zip((44, 48, 92), RIVER))                   # ending1's river is a dim strip
    e1, e2 = MID + _nor * MW[:, None] / 2, MID - _nor * MW[:, None] / 2
    if d < 4000:                                                                               # near: only the stretch that can be seen, a piece at a time
        a, b = drop(*e1.T), drop(*e2.T)
        for i in range(len(MID) - 1):
            solid(im, c, [a[i], a[i + 1], b[i + 1], b[i]], water)
        for e in (a, b):
            q, z = see(c, e)
            for i in range(len(q) - 1):
                if z[i] > 5 and z[i + 1] > 5 and np.abs(q[i:i + 2]).max() < 9000:
                    stroke(im, q[i:i + 2], INK, line)
        r = np.random.default_rng(5)                                                           # lamplight lying on the water
        for i in range(260):
            j = r.integers(120, 215)
            p = MID[j] + _nor[j] * MW[j] * r.uniform(-.45, .45)
            w = r.uniform(4, 15)
            q, z = see(c, [(*(p + [0, -w]), 0), (*(p + [0, w]), 0)])
            if (z > 40).all():
                stroke(im, q, (92, 112, 150) if i % 3 else (206, 160, 92), max(1.1 * F / z[0], .6))
    else:
        solid(im, c, np.vstack([drop(*e1.T), drop(*e2.T)[::-1]]), RIVER, line if d < 14000 else 0)
        if d > 14000:
            stroke(im, see(c, drop(*MID.T))[0], RIVER, 3.2)
    if d < 2600:                                                                               # the paved bank, as ending1 has it
        j = np.nonzero((np.abs(MID[:, 1]) < 330) & (np.abs(MID[:, 0]) < 420))[0]
        bank = MID[j] - _nor[j] * (MW[j, None] / 2 + 1)
        if bank[:, 0].mean() < MID[j, 0].mean():
            bank = MID[j] + _nor[j] * (MW[j, None] / 2 + 1)
        j = np.argsort(bank[:, 1])
        solid(im, c, drop(*np.vstack([bank[j], [[262, 330], [262, -330]]]).T), PAVE)
    for i in range(len(BRIDGES)):
        if d < 14000:
            bridge(im, c, i, line)
    if d < 9000:
        B, hw, hd, h, w, a = L['blocks']
        q, z = see(c, drop(*B.T, 10.))
        for i in np.nonzero((z > 25) & (q[:, 0] > -300) & (q[:, 0] < W + 300) & (q[:, 1] > -500) & (q[:, 1] < H + 700))[0]:
            lit = z[i] < 1500
            jobs.append((z[i], lambda i=i, lit=lit: box(im, c, *B[i], hw[i], hd[i], 0, h[i], a, WALL[w[i]], line if z[i] < 5000 else .6, lit, int(i))))
        for f, fn in parliament(im, c, line, d < 1500):
            jobs.append((f, fn))
        sh = xy(-.0865, 51.5045)
        jobs.append((np.hypot(*(sh - c.C[:2])), lambda: spire(im, c, *sh, 34, 0, 330, .3, (150, 176, 200), line)))
        jobs.append((np.hypot(*c.C[:2]), lambda: eye(im, c, line)))
    for _, fn in sorted(jobs, key=lambda j: -j[0]):
        fn()
    # the lamps of the streets
    P, S, K = L['lights']
    if d > 900:
        q, z = see(c, drop(*P.T, 3.))
        k = F / np.maximum(z, 1)
        r = np.clip(np.where(S > 1.2, 26, 15) * k * S, 0, np.where(S > 1.2, 1.9, 1.5))
        few = np.clip(d / 45000, 1, 7)                                                         # from high up, fewer and brighter
        m = (z > 50) & (r > .16) & (q[:, 0] > 0) & (q[:, 0] < W) & (q[:, 1] > 0) & (q[:, 1] < H) & (np.arange(len(P)) % 100 < 100 / few)
        r = np.maximum(r, .85 + .35 * smooth(c.t, 1.0, 1.5))
        spots(im, q[m, 0], q[m, 1], r[m], [LAMP[i] for i in K[m]])
    if d < 1300:
        s, col, ph = L['crowd']
        q0, z = see(c, np.column_stack([s, np.zeros(len(s))]))
        for i in np.argsort(-z):
            k = F / max(z[i], 1)
            x, y = q0[i]
            g = 3.7 * k                           # ending1's people are drawn big against its wheel: these match them
            if z[i] < 15 or not (-g < x < W + g and y < H + 1.2 * g):
                continue
            x += math.sin(c.t * 4.4 + ph[i]) * .06 * g
            coat, skin, hair = darker(COAT[col[i]], .82), ((190, 146, 118), (120, 80, 62), (204, 164, 138))[i % 3], ((44, 36, 38), (92, 66, 48), (150, 122, 84), (132, 130, 138))[i % 4]
            ln = 1.2 if g > 60 else 0
            if g > 16:
                for sd in (-1, 1):
                    fill(im, [(x + sd * .02 * g, y - .3 * g), (x + sd * .13 * g, y - .3 * g), (x + sd * .12 * g, y), (x + sd * .03 * g, y)], (44, 42, 54), ln)
                    fill(im, [(x + sd * .13 * g, y - .80 * g), (x + sd * .20 * g, y - .74 * g), (x + sd * .23 * g, y - .42 * g), (x + sd * .16 * g, y - .40 * g)], darker(coat, .86), ln)
            fill(im, [(x - .17 * g, y - .24 * g), (x - .15 * g, y - .70 * g), (x - .11 * g, y - .82 * g), (x + .11 * g, y - .82 * g), (x + .15 * g, y - .70 * g), (x + .17 * g, y - .24 * g)], coat, ln)
            back = z[i] < 62 or i % 7 > 0         # nearly all face the fireworks, their backs to us (Sam, 31 Dec)
            dot(im, x, y - .90 * g, .085 * g, hair if back else skin, ln)
            if g > 16 and not back:
                a = np.linspace(math.pi, 2 * math.pi, 9)
                fill(im, np.stack([x + .09 * g * np.cos(a), y - .915 * g + .085 * g * np.sin(a)], 1), hair)


# ---------------------------------------------------------------------------------------------- sky, cloud, small lights
def stars(im, c, hit):
    k = smooth(c.t, 2.0, 2.9)
    r = np.random.default_rng(11)
    v = r.normal(0, 1, (5200, 3))
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    z = v @ c.F
    m = z > .3
    x, y = c.cx + F * (v[m] @ c.R) / z[m], c.cy - F * (v[m] @ c.U) / z[m]
    b = r.random(len(v))[m]
    for a, e, q in zip(x, y, b):
        if 0 < a < W and 0 < e < H and not hit[int(e * SS), int(a * SS)] and (k > q * .9):
            dot(im, a, e, .7 + 1.5 * q ** 4, (232, 228, 214) if q > .4 else (160, 166, 190))


def burst(im, x, y, r, u, col, n=9, seed=0):
    """One small firework: u from 0 (it opens) to 1 (it is gone)."""
    a = 1 - math.exp(-4 * u)
    for i in range(n):
        g = 2 * math.pi * (i + .3 * (seed % 3)) / n
        p, q = r * a, r * max(0, a - .42 * (1 - u))
        stroke(im, [(x + math.cos(g) * q, y + math.sin(g) * q), (x + math.cos(g) * p, y + math.sin(g) * p)], col, max(.09 * r * (1 - u) + .5, .6))


def big_fireworks(im, c):
    if c.d > 2500:
        return
    a = math.radians(253)
    side = np.array([math.cos(a), -math.sin(a), 0]) * -1
    mid = np.array([math.sin(a), math.cos(a), 0]) * 330

    def put(P, col):
        P = np.array(P)
        solid(im, c, mid - side * P[:, :1] + np.array([0, 0, 1.]) * P[:, 1:2], col)
    fireworks.show(put, c.t + 4., seed=6, every=.24, x=0, low=190, high=400, across=230, big=74)


def london_fireworks(im, c):
    """Over the roofs, small, all round the town, while it falls away."""
    if not .75 < c.t < 2.4:
        return
    r = np.random.default_rng(21)
    for i in range(70):
        p = r.normal(0, 1, 2) * (900 + 5200 * (i / 70) ** 1.5) * (1, .8)
        a, col = r.uniform(.3, 2.3), fireworks.COLOURS[i % 6]
        u = (c.t - a) / .6
        q, z = see(c, [drop(*p, 160.)])
        if 0 <= u < 1 and z[0] > 100:
            burst(im, *q[0], min(max(110 * F / z[0], 9), 60), u, col, 10, i)


def town_lights(im, c, hit):
    """Britain and Europe at night: a lamp for each town, and tiny fireworks over them."""
    if c.alt < 60000:
        return
    p = world()['places']
    P = place(p[:, 0], p[:, 1])
    out = P + [0, 0, RE]
    q, z = see(c, P)
    face = ((c.C - P) * out).sum(1) > 0
    dark = out @ SUN / RE < -.02
    m = face & dark & (z > 0) & (q[:, 0] > 0) & (q[:, 0] < W) & (q[:, 1] > 0) & (q[:, 1] < H)
    size = np.clip((p[:, 2] / 1e6) ** .33, .3, 3)
    home = (p[:, 0] > -11) & (p[:, 0] < 32) & (p[:, 1] > 35) & (p[:, 1] < 61)
    r = np.clip(size * np.clip(2.4e6 / c.alt, .55, 2.2) * np.where(home, 1.6, 1.1), .7, 5)
    for i in np.nonzero(m)[0]:
        dot(im, *q[i], r[i], LAMP[i % 4])
    if c.t > 2.6:
        big = np.nonzero(m & home & (p[:, 2] > 350000))[0]
        rn = np.random.default_rng(3)
        R = float(np.clip(20 * 5e6 / c.alt, 13, 26))
        uk = (p[:, 0] > -8) & (p[:, 0] < 1.8) & (p[:, 1] > 50)
        for i in big[rn.random(len(big)) < .5]:
            s = np.random.default_rng(int(i))
            for j in range(2):
                every = s.uniform(.9, 1.5) if uk[i] else s.uniform(1.5, 2.6)
                a = (c.t + s.uniform(0, every)) % every / .75
                if a < 1:
                    burst(im, *(q[i] + s.uniform(-7, 7, 2)), R * s.uniform(.7, 1.05), a, fireworks.COLOURS[(i + j) % 6], 8, int(i))


def clouds(im, c):
    """The layer it climbs through: flat heaps, each with one darker underside, rushing out past the lens and dropping away."""
    if not 1.75 < c.t < 3.5:
        return
    r = np.random.default_rng(14)
    L = []
    for i in range(80):
        h = math.exp(r.uniform(math.log(55000), math.log(330000)))
        p = r.normal(0, 1, 2) * h * (.75, 1.0)
        L.append((h, p, h * r.uniform(.16, .30), int(r.integers(1 << 30)), r.random()))
    gone = smooth(c.t, 2.65, 3.25)
    for h, p, s, sd, u in sorted(L, key=lambda q: q[0]):
        # measured along the line the lens climbs, so that they part round it
        P = -c.F * h + c.R * p[0] + c.U * p[1]
        z = (P - c.C) @ c.F
        if z < s * .55:
            continue
        x, y = see(c, [P])[0][0]
        k = F / z * s * (1 - gone)
        if k < 1.5 or not (-2.5 * k < x < W + 2.5 * k and -2 * k < y < H + 2 * k):
            continue
        q = np.random.default_rng(sd)
        n = int(q.integers(5, 8))
        lump = [(-1.25 + 2.5 * (j + .5) / n + q.uniform(-.06, .06), -.42 * math.sin(math.pi * (j + .5) / n) * q.uniform(.7, 1.25), q.uniform(.34, .50) * (.72 + .4 * math.sin(math.pi * (j + .5) / n))) for j in range(n)]
        base = curve(np.array([(-1.6, .16), (-1.3, -.06), (0, -.12), (1.3, -.06), (1.6, .16), (1.2, .34), (0, .38), (-1.2, .34)]), 6, True)
        o = np.array([x, y])
        tone = ((112, 122, 158), (100, 109, 146), (126, 135, 168))[sd % 3]
        fill(im, o + base * k, tone, 3)
        for on in (1.5, 0):                                                                    # every lump's edge first, then all their insides: one outline round the heap
            for a, b, w in lump:
                cv2.circle(im, (int((x + a * k) * SS), int((y + b * k) * SS)), int((w * k + on) * SS), INK if on else tone, -1, cv2.LINE_AA)
        fill(im, o + base * k, tone)
        low = curve(np.array([(-1.5, .17), (-.8, .06), (0, .16), (.8, .04), (1.5, .17), (1.15, .33), (0, .37), (-1.15, .33)]), 6, True)
        fill(im, o + low * k, darker(tone, .80))


# ---------------------------------------------------------------------------------------------- the beaver from Dam
FUR = (122, 74, 40)
FIRE = ((140, 182, 238), (196, 220, 248), (246, 249, 252))


def both(pts, cx=0.):
    p = np.array(pts, float)
    return np.vstack([p, (p * [-1, 1])[::-1]]) + [cx, 0]


def _pelt():
    """His coat, once: thousands of fine hairs that ride on him (never drawn afresh, or he would shimmer). Units: dots of a Dam frame, twice up; x from his middle."""
    r = np.random.default_rng(77)
    edge = curve(both([(0, 74), (90, 84), (160, 122), (196, 190), (216, 262), (214, 330), (212, 392), (236, 470), (262, 560), (264, 650), (232, 730), (170, 784), (80, 800), (0, 802)]), 8, True)
    m = np.zeros((900, 640), np.uint8)
    cv2.fillPoly(m, [np.round(edge + [320, 0]).astype(np.int32)], 255)
    n = 9500
    p = np.stack([r.uniform(-280, 280, n), r.uniform(70, 805, n)], 1)
    p = p[m[p[:, 1].astype(int), (p[:, 0] + 320).astype(int)] > 0]
    x, y = p.T
    fx = np.where(y < 330, x / 150, x / 420)                                                   # the face's hair fans out from the nose, the body's falls
    fy = np.where(y < 330, (y - 215) / 150, 1.)
    fy = np.where(y < 330, np.where(y < 150, fy, fy + .25), fy)
    a = np.arctan2(fy, fx) + r.normal(0, .26, len(p))
    ln = r.uniform(11, 26, len(p)) * np.where(y < 330, .8, 1.15)
    hairs = np.stack([p, p + np.stack([np.cos(a), np.sin(a)], 1) * ln[:, None]], 1)
    kind = r.choice(5, len(p), p=(.30, .26, .22, .14, .08))
    j = np.repeat(np.arange(len(edge)), 5)                                                     # the scruff all round his edge
    e = edge[j] + r.normal(0, 2.5, (len(j), 2))
    o = e - [0, 420]
    o = np.where(e[:, 1:] < 330, (e - [0, 250]) / 200, np.stack([np.sign(e[:, 0]) * .8, np.full(len(e), .75)], 1))
    b = np.arctan2(o[:, 1], o[:, 0]) + r.normal(0, .3, len(e))
    rim = np.stack([e - np.stack([np.cos(b), np.sin(b)], 1) * 8, e + np.stack([np.cos(b), np.sin(b)], 1) * r.uniform(5, 19, len(e))[:, None]], 1)
    return edge, hairs, kind, rim, r.choice(3, len(e), p=(.45, .35, .2))


_P = {}
HAIR = ((92, 54, 28), (150, 98, 56), (112, 66, 34), (178, 126, 80), (64, 38, 24))


def beaver(im, t):
    """The beaver from Dam, from its own frames: the scruffy coat, round black eyes, black nose, two orange teeth, black clawed paws, his leaves, the blue-white fire all round him. He never blinks."""
    t0, t1 = 4.3, 6.4
    if not t0 <= t < t1:
        return
    if not _P:
        _P['p'] = _pelt()
    edge, hairs, kind, rim, rk = _P['p']
    u = (t - t0) / (t1 - t0) * 2 - 1
    way = .40 * u + .60 * u ** 3
    k = 1.16 + .10 * u
    at = np.array([530 + 1260 * way, 900 - 760 * way + 14 * math.sin(t * 7)])
    lean, nod = math.radians(33 + 2.5 * math.sin(t * 6)), math.radians(13 + 2.5 * math.sin(t * 6 + 1))
    frame = int(round(t * FPS))
    ys = np.arange(-400, 1900, 5.)                                                             # his back bends: the body leans into the flight, the head stays nearer upright
    s = np.clip((ys - 300) / 200, 0, 1)
    ang = nod + (lean - nod) * s * s * (3 - 2 * s)
    sx, sy = np.cumsum(-np.sin(ang)) * 5, np.cumsum(np.cos(ang)) * 5
    i0 = int(np.searchsorted(ys, 430))
    sx, sy = sx - sx[i0], sy - sy[i0]

    def on(p):
        p = np.asarray(p, float)
        a = np.interp(p[..., 1], ys, ang)
        return np.stack([np.interp(p[..., 1], ys, sx) + p[..., 0] * np.cos(a), np.interp(p[..., 1], ys, sy) + p[..., 0] * np.sin(a)], -1) * k + at

    def put(p, col, line=1.5, n=7):
        fill(im, on(curve(p, n, True)), col, line)

    def pen(p, w, col=INK):
        stroke(im, on(curve(p, 6) if len(p) > 2 else p), col, w)

    def oval(x, y, a, b, turn=0.):
        g = np.linspace(0, 2 * np.pi, 33)[:-1]
        return np.stack([x + a * np.cos(g) * math.cos(turn) - b * np.sin(g) * math.sin(turn), y + a * np.cos(g) * math.sin(turn) + b * np.sin(g) * math.cos(turn)], 1)

    def hair(q, which, cols, w):
        q = np.round(on(q) * SS * 16).astype(np.int32)
        for i, c in enumerate(cols):
            cv2.polylines(im, list(q[which == i]), False, c, w, cv2.LINE_AA, 4)

    # Dam's fire: tongues that curl, three flat blues, all round him, and long behind him now that he flies
    def tongue(x, y, a, h, w, curl, f):
        s = np.linspace(0, 1, 18)
        half = w * f / 2 * np.interp(s, [0, .15, .35, .6, .82, 1], [.75, 1, .92, .58, .24, 0])
        mid = curl * f * (s ** 2 * 1.3 - .35 * np.sin(s * np.pi))
        q = np.vstack([np.stack([mid - half, h * f * s], 1), np.stack([mid + half, h * f * s], 1)[::-1]])
        ca, sa = math.cos(a), math.sin(a)
        return on(np.stack([x + q[:, 0] * ca - q[:, 1] * sa, y + q[:, 0] * sa + q[:, 1] * ca], 1))
    r = np.random.default_rng(frame)
    L = []
    for i in range(34):                                                                        # a: which way it points, 0 = down his body
        g = i / 34 * 2 * math.pi
        x, y = 205 * math.sin(g), 430 + 350 * math.cos(g)
        a = -g * 1. if g <= math.pi else 2 * math.pi - g
        a = a * (1 - .30 * abs(a) / math.pi)
        L.append((x, y, a, (190 if i % 2 else 260) * r.uniform(.85, 1.15), r.uniform(92, 116), r.uniform(-34, 34)))
    for x, h in ((-170, 420), (170, 440), (-95, 640), (95, 620), (0, 820)):
        L.append((x, 690, 0., h * r.uniform(.9, 1.1), 150, r.uniform(-60, 60)))
    for f, col in zip((1., .74, .46), FIRE):
        for q in L:
            fill(im, tongue(*q, f), col)
        fill(im, on([0, 430] + (edge - [0, 430]) * (1.0 + .06 * f)), col)
    # tail, feet
    wag = 22 * math.sin(t * 9)
    put([(150, 752), (230, 742), (330, 742 + wag * .5), (408, 758 + wag), (424, 784 + wag), (396, 808 + wag), (320, 806 + wag * .5), (220, 800), (150, 796)], (48, 44, 50))
    for i in range(8):
        x, w = 214 + 25 * i, wag * i / 8
        pen([(x, 750 + w), (x + 22, 802 + w)], 1.1, (92, 88, 96))
        pen([(x + 22, 750 + w), (x, 802 + w)], 1.1, (92, 88, 96))
    for sd in (-1, 1):
        put([(sd * 70, 770), (sd * 62, 836), (sd * 78, 862), (sd * 104, 850), (sd * 120, 868), (sd * 142, 848), (sd * 168, 850), (sd * 172, 822), (sd * 150, 770)], (46, 42, 46), n=4)
        for a, b in ((78, 858), (120, 864), (166, 846)):
            pen([(sd * 112, 790), (sd * a, b)], 1.2, (18, 16, 18))
            pen([(sd * a, b - 3), (sd * (a + 3), b + 9)], 2., (226, 222, 214))
    # the coat
    for sd in (-1, 1):
        put(oval(sd * 166, 119, 27, 26), (104, 62, 36))
        put(oval(sd * 170, 121, 15, 15), (66, 40, 30), 0)
    fill(im, on(edge), FUR)
    hair(rim, rk, (FUR, (92, 54, 28), (44, 28, 22)), 3)
    hair(hairs, kind, HAIR, 3)
    # muzzle: paler hairs round the mouth, the whiskers
    r = np.random.default_rng(5)
    n = 420
    a, d = r.uniform(-.25, math.pi + .25, n), r.uniform(8, 62, n)
    p = np.stack([np.cos(a) * d * 1.15, 268 + np.sin(a) * d], 1)
    q = p + np.stack([np.cos(a), np.sin(a) * .8 + .3], 1) * r.uniform(10, 22, n)[:, None]
    hair(np.stack([p, q], 1), r.integers(0, 2, n), ((176, 142, 114), (150, 112, 84)), 2)
    for sd in (-1, 1):
        for i in range(8):
            pen([(sd * 52, 238 + 4.5 * i), (sd * 150, 228 + 9 * i), (sd * (238 + 8 * (i % 3)), 226 + 14 * i)], 1.1, (30, 22, 20))
    # arms folded in, the leaves in his paws
    arms = np.random.default_rng(9)
    for sd in (-1, 1):
        o = oval(sd * 128, 402, 104, 43, -.42 * sd)
        put(o, (106, 62, 34), 1.2, 2)
        n = 260
        g, d = arms.uniform(0, 6.283, n), np.sqrt(arms.uniform(0, .86, n))
        c, z = math.cos(-.42 * sd), math.sin(-.42 * sd)
        e = np.stack([sd * 128 + 104 * d * np.cos(g) * c - 43 * d * np.sin(g) * z, 402 + 104 * d * np.cos(g) * z + 43 * d * np.sin(g) * c], 1)
        hair(np.stack([e, e + np.stack([arms.uniform(-20, -8, n) * sd * c, arms.uniform(2, 14, n)], 1)], 1), arms.integers(0, 3, n), ((82, 48, 26), (136, 86, 48), (104, 60, 32)), 3)
    fl = 5 * math.sin(t * 13)
    pen([(-30, 452), (60, 446), (150, 424 + fl * .5), (188, 402 + fl)], 3.4, (112, 74, 44))
    for x, y, a, z in ((52, 436, -1.15, 1.), (112, 438, -.62, .95), (128, 436, -.98, 1.18)):
        a += .012 * fl
        lf = np.array([(0, 0), (18, -20), (48, -27), (76, -14), (92, 0), (76, 14), (48, 27), (18, 20)]) * z
        put(np.stack([x + lf[:, 0] * math.cos(a) - lf[:, 1] * math.sin(a), y + fl * .5 + lf[:, 0] * math.sin(a) + lf[:, 1] * math.cos(a)], 1), (98, 164, 76), 1.4)
        tip = np.array([math.cos(a), math.sin(a)])
        b = np.array([x, y + fl * .5])
        pen([b, b + tip * 86 * z], 1.2, (46, 88, 40))
        for v in (.35, .6):
            for sd in (-1, 1):
                pen([b + tip * 92 * z * v, b + tip * 92 * z * (v + .16) + sd * 15 * z * np.array([-tip[1], tip[0]])], 1., (46, 88, 40))
    for sd in (-1, 1):
        put(oval(sd * 42, 449, 33, 24), (42, 40, 44))
        for i in range(4):
            x = sd * 42 + (i - 1.5) * 13
            pen([(x, 434), (x - 1, 460)], 1.2, (16, 14, 16))
            pen([(x, 460), (x - 2, 474)], 2.2, (232, 230, 224))
    # the face
    for sd in (-1, 1):
        put(oval(sd * 98, 159, 25, 24), (70, 42, 28), 0)
        put(oval(sd * 98, 158, 18, 18), (12, 10, 12), 0)
        put(oval(sd * 98 - 5, 151, 4.6, 4.6), (250, 250, 248), 0)
    put(oval(0, 319, 22, 9), (34, 26, 28), 0)
    for sd in (-1, 1):
        fill(im, on([(0, 272), (sd * 18, 272), (sd * 17, 312), (0, 312)]), (238, 128, 36), 1.4)
    pen([(-34, 276), (-16, 271), (0, 270), (16, 271), (34, 276)], 2.)
    pen([(0, 232), (0, 271)], 2.)
    put([(-46, 212), (-34, 192), (0, 184), (34, 192), (46, 212), (30, 233), (0, 238), (-30, 233)], (32, 30, 36))
    put(oval(-12, 201, 13, 5, -.25), (92, 92, 102), 0)


# ---------------------------------------------------------------------------------------------- the words
def words():
    im = Image.new('RGB', (W * 2, H * 2), (0, 0, 0))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(os.path.join(HERE, 'fonts', 'Anton-Regular.ttf'), 660)
    lines = ('HAPPY', 'NEW', 'YEAR')
    B = [d.textbbox((0, 0), s, font=f) for s in lines]
    hi, gap = B[0][3] - B[0][1], 110
    y = H - (3 * hi + 2 * gap) / 2 - 60
    for s, b in zip(lines, B):
        d.text((W - (b[0] + b[2]) / 2, y - b[1]), s, font=f, fill=CRAN)
        y += hi + gap
    return im.resize((W, H), Image.LANCZOS)


# ---------------------------------------------------------------------------------------------- a picture, the film
def picture(t):
    if t >= 7.0 - 1e-6:
        return words()
    if t >= 6.8 - 1e-6:
        return Image.new('RGB', (W, H), (0, 0, 0))
    c = camera(t)
    im, hit = earth(c)
    im = np.ascontiguousarray(im)
    stars(im, c, hit)
    big_fireworks(im, c)
    city(im, c)
    town_lights(im, c, hit)
    london_fireworks(im, c)
    clouds(im, c)
    beaver(im, t)
    return Image.fromarray(im).resize((W, H), Image.LANCZOS)


def finished(t):
    """The picture with the house paper laid on it, as film_engine lays it."""
    import house_look
    import rustic
    rustic.wear('house')
    house_look.SHADE[0] = None
    if t >= 6.8 - 1e-6:                           # the cut to black stays black; the words keep their cranberry
        return picture(t)
    im = house_look.apply(picture(t))
    if t < .27:                                   # ending1's own last picture, shrinking with the wheel, melts into this one: no jump where the two scenes meet
        c = camera(t)
        k = 133. / c.d
        hub = see(c, [[0, 0, 76.]])[0][0]
        last = Image.open(os.path.join(HERE, 'data', 'auld_ending1_last.png')).convert('RGB').resize((W, H), Image.LANCZOS)
        n = np.asarray(last.resize((int(W * k), int(H * k)), Image.LANCZOS), np.float32)
        a = np.minimum(np.minimum(np.arange(n.shape[1]), np.arange(n.shape[1])[::-1])[None], np.minimum(np.arange(n.shape[0]), np.arange(n.shape[0])[::-1])[:, None])
        a = np.clip(a / (26. + 1000 * t), 0, 1) * (1 - smooth(t, 0, .28))
        if not CROWD0:                            # its crowd left out (it faced the other way): only the wheel, the sky and the far bank melt
            a = a * np.clip((1300 * k - np.arange(n.shape[0])) / 30., 0, 1)[:, None]
        x0, y0 = int(round(hub[0] - HUB0[0] * k)), int(round(hub[1] - HUB0[1] * k))
        o = np.asarray(im.convert('RGB'), np.float32).copy()
        X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0 + n.shape[1], W), min(y0 + n.shape[0], H)
        a, n = a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0, None], n[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
        o[Y0:Y1, X0:X1] = o[Y0:Y1, X0:X1] * (1 - a) + n * a
        im = Image.fromarray(o.astype(np.uint8))
    return im


def _one(a):
    i, size = a
    return np.asarray(finished(i / FPS).resize(size, Image.LANCZOS)).tobytes()


def final(out, small):
    size = (540, 960) if small else (W, H)
    song = os.path.join(HERE, 'audio', 'auld-lang-syne-film.m4a')
    dur = N / FPS
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{size[0]}x{size[1]}', '-r', str(FPS), '-i', '-', '-ss', str(START), '-i', song,
                          '-map', '0:v', '-map', '1:a', '-af', f'apad,atrim=0:{dur:.5f}', '-r', str(FPS * 2), '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                          '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '1', '-movflags', '+faststart', '-t', f'{dur:.5f}', out], stdin=subprocess.PIPE)
    world(), london()
    with Pool(os.cpu_count()) as pool:
        for i, b in enumerate(pool.imap(_one, [(i, size) for i in range(N)])):
            p.stdin.write(b)
            if (i + 1) % 6 == 0:
                print(f'PROGRESS {100 * (i + 1) // N}%  frame {i + 1} of {N}', flush=True)
    p.stdin.close()
    if p.wait():
        raise SystemExit('ffmpeg failed')
    print('PROGRESS 100% ', out, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        os.makedirs(sys.argv[2], exist_ok=True)
        world(), london()
        T = [float(v) for v in sys.argv[3:]]
        with Pool(os.cpu_count()) as pool:
            for t, im in zip(T, pool.imap(finished, T)):
                im.save(os.path.join(sys.argv[2], f'{t:05.2f}.png'))
    else:
        final(sys.argv[2], '--small' in sys.argv)
