"""NVIDIA HQ Christmas opening, shot 1 test: the camera swoops down in front of the building, passes the
Christmas NVIDIA sign and lands facing the front doors. Simple 3D set in metres, painter's-order polygons.
Usage: nvidia_swoop.py OUTDIR [FPS] [SECONDS]   (frames as PNG; door bursts open at DOOR_T)"""
import sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool
W, H = 1080, 1920
HFOV = math.radians(64); F = (W / 2) / math.tan(HFOV / 2)
HOOK = None; POST = None
DOOR_T = 6.5          # singing starts: doors burst open
SUN = np.array([-.4, .8, .45]); SUN /= np.linalg.norm(SUN)
GREEN = (118, 185, 0)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def logo_texture(w=900, h=420, bg=(14, 14, 14)):
    im = Image.new("RGB", (w, h), bg); d = ImageDraw.Draw(im)
    cx, cy = 190, h // 2
    d.rounded_rectangle((cx - 150, cy - 150, cx + 150, cy + 150), 40, fill=GREEN)
    d.ellipse((cx - 105, cy - 62, cx + 105, cy + 62), fill=(12, 12, 12))
    d.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill=GREEN)
    d.ellipse((cx - 30, cy - 30, cx + 30, cy + 30), fill=(12, 12, 12))
    d.polygon([(cx - 150, cy + 20), (cx - 40, cy + 150), (cx - 150, cy + 150)], fill=GREEN)
    f = ImageFont.truetype(FONT, 118); d.text((365, cy - 72), "NVIDIA", font=f, fill=(245, 245, 245))
    return im
LOGO = logo_texture()

def shade(c, n):
    k = 0.62 + 0.45 * max(0.0, float(np.dot(n, SUN)))
    return tuple(int(min(255, v * k)) for v in c)
def quad(p, c, n=None):
    p = [np.array(q, float) for q in p]
    if n is None:
        n = np.cross(p[1] - p[0], p[2] - p[0]); n = n / (np.linalg.norm(n) + 1e-9)
    return ("poly", p, shade(c, n) if c is not None else None)
def box(x0, x1, y0, y1, z0, z1, c, top=None):
    s = []
    s.append(quad([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], c, np.array([0, 0, 1.])))
    s.append(quad([(x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0)], c, np.array([-1, 0, 0.])))
    s.append(quad([(x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1)], c, np.array([1, 0, 0.])))
    s.append(quad([(x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0)], top or c, np.array([0, 1, 0.])))
    return s
def dome(cx, cz, rx, rz, h, c, n=10):
    out = []
    for i in range(n):
        a0, a1 = math.pi * i / n, math.pi * (i + 1) / n
        for j in range(2):
            pts = []
            for a, hh in ((a0, 0), (a1, 0), (a1, 0), (a0, 0)):
                pass
        # half-ellipse drift built as a fan of vertical wedges
    return out

def scenery():
    S = []
    # sky is drawn separately. ground: snow
    for gx in range(-120, 120, 8):
        for gz in range(-10, 140, 8):
            S.append(("ground", quad([(gx, 0, gz + 8), (gx + 8, 0, gz + 8), (gx + 8, 0, gz), (gx, 0, gz)], (236, 241, 247), np.array([0, 1, 0.]))))
    # cleared path and forecourt
    for z0 in range(4, 60, 4):
        S.append(("ground", quad([(-5.5, .02, z0 + 4), (5.5, .02, z0 + 4), (5.5, .02, z0), (-5.5, .02, z0)], (178, 182, 190), np.array([0, 1, 0.]))))
    for z0 in range(4, 12, 4):
        for x0 in range(-16, 16, 4):
            S.append(("ground", quad([(x0, .02, z0 + 4), (x0 + 4, .02, z0 + 4), (x0 + 4, .02, z0), (x0, .02, z0)], (178, 182, 190), np.array([0, 1, 0.]))))
    # facade: glass wall in panes, 3 storeys, x -40..40
    for i in range(-10, 10):
        for k in range(3):
            x0, x1 = i * 4, i * 4 + 4; y0, y1 = k * 4.6, k * 4.6 + 4.6
            tint = (86, 122, 150) if (i + k) % 2 else (104, 140, 168)
            if k == 2 and (i % 3 == 0): tint = (150, 178, 198)
            S.append(quad([(x0 + .1, y0 + .1, 0), (x1 - .1, y0 + .1, 0), (x1 - .1, y1 - .1, 0), (x0 + .1, y1 - .1, 0)], tint, np.array([0, 0, 1.])))
    S += box(-40, 40, 0, .5, -1, .6, (60, 66, 74))              # plinth
    S += box(-40, 40, 13.8, 14.6, -1, .8, (58, 64, 72), (240, 244, 250))   # roof edge with snow
    # entrance portico with columns and canopy
    S += box(-7.5, 7.5, 5.6, 6.3, 0, 3.3, (50, 56, 64), (244, 247, 252))
    S.append(quad([(-7.5, 5.6, 0), (7.5, 5.6, 0), (7.5, 5.6, 3.3), (-7.5, 5.6, 3.3)], (205, 208, 214), np.array([0, -1, 0.])))
    S += box(-7.2, -6.6, 0, 5.6, 2.7, 3.2, (210, 214, 220)); S += box(6.6, 7.2, 0, 5.6, 2.7, 3.2, (210, 214, 220))
    S.append(quad([(-1.9, 0, .0), (1.9, 0, .0), (1.9, 3.2, .0), (-1.9, 3.2, .0)], (255, 226, 150), np.array([0, 0, 1.])))
    S += box(-2.05, -1.9, 0, 3.3, -.2, .06, (30, 32, 38)); S += box(1.9, 2.05, 0, 3.3, -.2, .06, (30, 32, 38)); S += box(-2.05, 2.05, 3.2, 3.35, -.2, .06, (30, 32, 38))
    S.append(("doors",))
    return S

def tinsel(a, b, sag, c, seg=14, tw=0.0, thick=3):
    pts = []
    for i in range(seg + 1):
        u = i / seg; p = np.array(a) * (1 - u) + np.array(b) * u; p[1] -= sag * 4 * u * (1 - u); pts.append(p)
    return ("line", pts, c, thick)
def tree(x, z, h=6.5):
    S = []
    S += box(x - .25, x + .25, 0, .9, z - .25, z + .25, (92, 62, 40))
    for k in range(4):
        r = (h * .42) * (1 - k * .21); y0 = .8 + k * h * .2; y1 = y0 + h * .34
        pts = [(x - r, y0, z + r * .3), (x + r, y0, z + r * .3), (x, y1, z)]
        S.append(quad(pts, (24, 112 - k * 6, 52), np.array([0, .3, 1.])))
        S.append(quad([(x - r * .8, y0, z - r * .3), (x + r * .8, y0, z + r * .3), (x, y1, z)], (18, 92, 44), np.array([.5, .3, .6])))
    S.append(("dot", np.array([x, .8 + h * .2 * 3 + h * .36, z]), (255, 220, 90), 0.5))
    rng = np.random.default_rng(int(abs(x * 7 + z)))
    for _ in range(26):
        k = rng.integers(0, 4); r = (h * .42) * (1 - k * .21) * rng.uniform(.15, .8); y = .9 + k * h * .2 + rng.uniform(.2, h * .24) * (1 - r / (h * .45))
        a = rng.uniform(0, 6.28); col = [(255, 70, 70), (255, 225, 120), (120, 190, 255), (255, 255, 255)][rng.integers(0, 4)]
        S.append(("dot", np.array([x + r * math.cos(a), y, z + r * .35 * math.sin(a) + .3]), col, .22))
    return S
def drift(cx, cz, rx, h):
    S = []; n = 8
    for i in range(n):
        a0 = math.pi * i / n; a1 = math.pi * (i + 1) / n
        x0, x1 = cx + rx * math.cos(a0), cx + rx * math.cos(a1)
        y0, y1 = h * math.sin(a0), h * math.sin(a1)
        S.append(quad([(x0, y0, cz + 1.2), (x1, y1, cz + 1.2), (x1, y1, cz - .3), (x0, y0, cz - .3)], (246, 249, 253), np.array([0, 1, .4])))
        S.append(quad([(x0, 0, cz + 1.2), (x1, 0, cz + 1.2), (x1, y1, cz + 1.2), (x0, y0, cz + 1.2)], (226, 233, 243), np.array([0, 0, 1.])))
    return S
def sign():
    """Big freestanding NVIDIA monument sign, left of the path, wrapped in Christmas."""
    S = []; sx, sz = -9.0, 20.0
    S += box(sx - 5.2, sx + 5.2, 0, 1.0, sz - .8, sz + .8, (70, 74, 82), (248, 250, 253))
    S += box(sx - 5, sx + 5, 1.0, 6.2, sz - .45, sz + .45, (16, 16, 16), (248, 250, 253))
    S.append(("logo", [(sx - 4.6, 5.9, sz + .46), (sx + 4.6, 5.9, sz + .46), (sx + 4.6, 1.3, sz + .46), (sx - 4.6, 1.3, sz + .46)]))
    S.append(tinsel((sx - 5, 6.0, sz + .5), (sx + 5, 6.0, sz + .5), 1.0, (210, 40, 50), 18, thick=5))
    S.append(tinsel((sx - 5, 6.2, sz + .5), (sx + 5, 6.2, sz + .5), 1.5, (230, 190, 60), 18, thick=4))
    S.append(tinsel((sx - 5, 1.0, sz + .5), (sx + 5, 1.0, sz + .5), -.5, (40, 160, 80), 18, thick=4))
    for i in range(24):
        x = sx - 5 + 10 * i / 23
        S.append(("dot", np.array([x, 6.0 - .45 * math.sin(math.pi * i / 23) * 1.0, sz + .55]), [(255, 80, 80), (255, 230, 120), (110, 190, 255)][i % 3], .18))
    S += drift(sx - 6.0, sz + .6, 3.2, 1.5) + drift(sx + 6.2, sz + .6, 3.2, 1.2)
    # big red bow on the sign top
    S += box(sx - .9, sx + .9, 6.2, 6.9, sz - .1, sz + .3, (205, 28, 40))
    S += box(sx - 2.0, sx - .8, 6.2, 7.3, sz - .1, sz + .3, (205, 28, 40)); S += box(sx + .8, sx + 2.0, 6.2, 7.3, sz - .1, sz + .3, (205, 28, 40))
    # Santa hat perched on the sign's top corner
    S.append(quad([(sx + 3, 6.2, sz + .4), (sx + 5, 6.2, sz + .4), (sx + 4.6, 8.0, sz + .3)], (205, 28, 40), np.array([0, .5, 1.])))
    S += box(sx + 2.9, sx + 5.1, 6.2, 6.6, sz - .1, sz + .5, (250, 250, 250)); S.append(("dot", np.array([sx + 4.7, 8.1, sz + .3]), (250, 250, 250), .35))
    return S
def decor():
    S = []
    # tinsel garlands along the canopy front and the facade
    for i in range(-3, 4):
        a = (i * 2.1, 5.6, 3.35); b = ((i + 1) * 2.1, 5.6, 3.35)
        S.append(tinsel(a, b, .5, [(210, 40, 50), (240, 200, 70), (40, 160, 80)][i % 3], 8, thick=5))
    for i in range(-9, 9):
        S.append(tinsel((i * 4 + .1, 13.6, .1), (i * 4 + 3.9, 13.6, .1), .8, [(210, 40, 50), (40, 160, 80)][i % 2], 10, thick=4))
    for i in range(-7, 8):                       # string lights along the canopy edge
        S.append(("dot", np.array([i * 1.0, 5.45, 3.36]), [(255, 80, 80), (255, 230, 120), (110, 190, 255), (120, 230, 140)][i % 4], .08))
    for x in (-3.4, 3.4):                        # wreaths either side of the door and on the columns
        S.append(("ring", np.array([x, 3.1, .12]), (28, 130, 60), .6)); S.append(("ball", np.array([x, 2.45, .16]), (205, 28, 40), .16))
    for x in (-6.9, 6.9):
        S.append(tinsel((x + .5, 5.5, 2.95), (x - .5, .5, 2.95), 0, (210, 40, 50), 20, thick=5))
    for x, z in ((-14, 10), (14, 10), (-26, 8), (26, 8), (-18, 36), (18, 36), (-30, 52), (30, 52)):
        S += tree(x, z, 6.5 if abs(x) < 20 else 8.0)
    S += drift(-12.8, 2.0, 6, 1.6) + drift(12.8, 2.0, 6, 1.6) + drift(-26, 1.5, 8, 2.0) + drift(26, 1.5, 8, 2.0) + drift(0, 3.8, 3.0, .5)
    return S

def candy_cane(x, z, h=2.6):
    S = []
    n = 6
    for i in range(n):
        c = (222, 32, 44) if i % 2 == 0 else (250, 250, 250)
        S += box(x - .12, x + .12, h * i / n, h * (i + 1) / n, z - .12, z + .12, c)
    S += box(x - .12, x + .5, h, h + .24, z - .12, z + .12, (222, 32, 44)); S += box(x + .26, x + .5, h - .3, h + .24, z - .12, z + .12, (250, 250, 250))
    return S
def present(x, z, w, h, c, rib=(250, 214, 80)):
    S = box(x - w / 2, x + w / 2, 0, h, z - w / 2, z + w / 2, c)
    S += box(x - .08, x + .08, 0, h + .02, z - w / 2 - .01, z + w / 2 + .01, rib)
    S += box(x - w / 2 - .01, x + w / 2 + .01, h * .45, h * .45 + .16, z - .1, z + .1, rib)
    S += box(x - .22, x + .22, h, h + .22, z - .05, z + .05, rib)
    return S
def snowman(x, z):
    S = [("ball", np.array([x, .75, z]), (248, 250, 253), .8), ("ball", np.array([x, 1.75, z]), (248, 250, 253), .6), ("ball", np.array([x, 2.55, z]), (248, 250, 253), .42)]
    S += box(x - .4, x + .4, 2.9, 2.98, z - .3, z + .3, (30, 30, 34)); S += box(x - .25, x + .25, 2.98, 3.6, z - .2, z + .2, (30, 30, 34))
    S += box(x - .46, x + .46, 2.1, 2.3, z + .2, z + .45, (205, 28, 40))
    S.append(("dot", np.array([x, 2.55, z + .42]), (255, 140, 40), .08)); S.append(("dot", np.array([x - .15, 2.7, z + .42]), (20, 20, 20), .05)); S.append(("dot", np.array([x + .15, 2.7, z + .42]), (20, 20, 20), .05))
    for k in range(3): S.append(("dot", np.array([x, 1.9 - k * .35, z + .58 - k * .04]), (20, 20, 20), .06))
    return S
def lamp_post(x, z):
    S = box(x - .1, x + .1, 0, 4.6, z - .1, z + .1, (44, 48, 54))
    S.append(("ball", np.array([x, 4.9, z]), (255, 236, 160), .35))
    S.append(tinsel((x, 4.0, z + .12), (x, 1.2, z + .12), 0, (210, 40, 50), 14, thick=4))
    S += box(x - .5, x + .5, 3.2, 3.5, z - .06, z + .12, (205, 28, 40))
    for k in range(10): S.append(("dot", np.array([x + .22 * math.sin(k * 1.3), 4.3 - k * .3, z + .2 * math.cos(k * 1.3)]), [(255, 80, 80), (255, 230, 120), (110, 190, 255)][k % 3], .09))
    return S
def more_decor():
    S = []
    for z in range(8, 60, 4):                      # candy canes line the path
        S += candy_cane(-6.2, z); S += candy_cane(6.2, z)
    for z in range(10, 60, 8):
        S += lamp_post(-7.4, z); S += lamp_post(7.4, z)
    # fairy lights round every window pane edge
    for i in range(-10, 10):
        for k in (0, 1):
            x0, y0 = i * 4 + .2, k * 4.6 + .25
            for m in range(8):
                S.append(("dot", np.array([x0 + 3.6 * m / 7, y0 + 4.1, .1]), [(255, 80, 80), (255, 230, 120), (110, 190, 255), (120, 230, 140)][(m + i) % 4], .09))
    for i in range(-10, 10):                       # icicle lights hang from the roof edge
        for m in range(4):
            x = i * 4 + .5 + m; l = .5 + .4 * ((i + m) % 3)
            S.append(tinsel((x, 13.6, .15), (x, 13.6 - l, .15), 0, (210, 230, 255), 2, thick=2))
            S.append(("dot", np.array([x, 13.6 - l, .15]), (200, 230, 255), .08))
    for i, x in enumerate((-30, -22, -16, 16, 22, 30)):    # giant baubles hanging on the glass
        S.append(("ball", np.array([x, 9.5 - (i % 2) * 2, .3]), [(205, 28, 40), (230, 190, 60), (40, 130, 200)][i % 3], 1.2))
        S.append(tinsel((x, 12.5, .3), (x, 10.7 - (i % 2) * 2, .3), 0, (230, 190, 60), 3, thick=2))
    # giant wreath and bow over the door
    S.append(("ring", np.array([0, 4.7, .12]), (28, 130, 60), .9)); S.append(("ball", np.array([0, 3.85, .2]), (205, 28, 40), .2))
    S += present(-9.5, 7, 1.2, 1.0, (205, 28, 40)) + present(-8.2, 7.4, .9, .8, (40, 130, 200)) + present(-8.9, 6.4, .7, 1.5, (40, 160, 80))
    S += present(9.0, 7, 1.3, 1.1, (40, 160, 80)) + present(10.3, 7.4, .9, .8, (205, 28, 40)) + present(9.7, 6.3, .8, 1.5, (230, 190, 60))
    S += present(-14.8, 18, 1.5, 1.2, (205, 28, 40)) + present(-13.0, 18.5, 1.0, 1.0, (40, 130, 200))
    S += snowman(-12.0, 9.0) + snowman(12.0, 9.0) + snowman(15.5, 24)
    for x in (-2.4, 2.4):                          # trees at the door edge
        pass
    return S
SCENE = scenery() + decor() + sign() + more_decor()

# ---------- camera ----------
def hermite(keys, t):
    ts = [k[0] for k in keys]; t = min(max(t, ts[0]), ts[-1])
    i = max(j for j in range(len(ts) - 1) if ts[j] <= t) if t < ts[-1] else len(ts) - 2
    t0, t1 = ts[i], ts[i + 1]; u = (t - t0) / (t1 - t0); u = u * u * (3 - 2 * u) if False else u
    P = [np.array(k[1], float) for k in keys]
    m = lambda j: (P[min(j + 1, len(P) - 1)] - P[max(j - 1, 0)]) / (ts[min(j + 1, len(P) - 1)] - ts[max(j - 1, 0)]) * (t1 - t0)
    h00, h10, h01, h11 = 2*u**3-3*u**2+1, u**3-2*u**2+u, -2*u**3+3*u**2, u**3-u**2
    return h00 * P[i] + h10 * m(i) + h01 * P[i + 1] + h11 * m(i + 1)
CAM = [(0, (6, 13, 47)), (1.8, (4, 9.5, 38)), (3.6, (2, 6, 29)), (5.2, (.8, 3.0, 19)), (6.2, (0, 1.7, 11.5)), (28, (0, 1.7, 10.3))]
TGT = [(0, (-9, 5.5, 20)), (1.8, (-9, 4.5, 20)), (3.6, (-2, 3.6, 8)), (5.2, (0, 2.6, 2)), (6.2, (0, 3.6, 0)), (28, (0, 3.6, 0))]
def basis(C, T):
    f = T - C; f /= np.linalg.norm(f); r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r); u = np.cross(r, f)
    return r, u, f
def proj(P, C, B):
    r, u, f = B; d = P - C; x, y, z = d @ r, d @ u, d @ f
    return x, y, z
def to_screen(x, y, z): return (W / 2 + F * x / z, H / 2 - F * y / z)
def clip_near(pts, near=.4):
    out = []
    for i in range(len(pts)):
        a, b = pts[i], pts[(i + 1) % len(pts)]
        ina, inb = a[2] >= near, b[2] >= near
        if ina: out.append(a)
        if ina != inb:
            t = (near - a[2]) / (b[2] - a[2]); out.append(a + t * (b - a))
    return out

def sky(t):
    im = Image.new("RGB", (W, H)); px = np.zeros((H, W, 3), np.uint8)
    top, bot = np.array([176, 200, 226]), np.array([228, 236, 246])
    g = np.linspace(0, 1, H)[:, None]; px[:] = (top * (1 - g) + bot * g)[:, None, :].astype(np.uint8)
    return Image.fromarray(px)
def door_angle(t):
    if t < DOOR_T: return 0.0
    u = min(1.0, (t - DOOR_T) / .28); a = 1 - (1 - u) ** 3
    ang = 105 * a
    if t > DOOR_T + .28: ang = 105 - 5 * math.exp(-(t - DOOR_T - .28) * 7) * math.cos((t - DOOR_T - .28) * 22) * -1 - 0
    return ang
def render(args):
    n, fps, outdir = args; t = n / fps
    C = hermite(CAM, t); T = hermite(TGT, t); B = basis(C, T)
    img = sky(t).convert("RGBA"); d = ImageDraw.Draw(img, "RGBA")
    items = []
    ang = math.radians(door_angle(t))
    # glowing interior when the doors open
    scene = list(SCENE)
    for it in scene:
        if it[0] == "doors":
            for side in (-1, 1):
                hx = side * 1.8; ex = hx - side * 1.8 * math.cos(ang) * 1.0
                ez = 1.8 * math.sin(ang) * 1.0
                x2, z2 = hx - side * 1.8 * math.cos(ang), 0.05 + 1.8 * math.sin(ang)
                col = (240, 245, 250) if door_angle(t) < 1 else (225, 232, 240)
                pts = [(hx, 0, .05), (x2, 0, z2), (x2, 3.0, z2), (hx, 3.0, .05)]
                items.append(("poly", [np.array(p, float) for p in pts], shade((150, 190, 215), np.array([0, 0, 1.]))))
                items.append(("poly", [np.array(p, float) for p in [(hx - side*.15, .9, .06), (x2 + side*.15*math.cos(ang), .9, z2), (x2 + side*.15*math.cos(ang), 1.0, z2), (hx - side*.15, 1.0, .06)]], (200, 205, 212)))
        else: items.append(it)
    draw_list = []
    if door_angle(t) > .5:      # warm light spilling out from the lobby
        op = min(1.0, (t - DOOR_T) / .3)
        draw_list.append(("glow", op))
    ground = [it[1] for it in scene if it[0] == "ground"]
    items = [it for it in items if it[0] != "ground"]
    for g in ground:
        pc = clip_near([np.array(proj(p, C, B)) for p in g[1]])
        if len(pc) >= 3: draw_list.append(((2e6 if g[1][0][1] < .01 else 1e6) + np.mean([p[2] for p in pc]), "poly", pc, g[2]))
    for it in items:
        if it[0] == "poly":
            pc = [np.array(proj(p, C, B)) for p in it[1]]
            pc = clip_near(pc)
            if len(pc) < 3: continue
            depth = np.mean([p[2] for p in pc]); draw_list.append((depth, "poly", pc, it[2]))
        elif it[0] == "line":
            pc = [np.array(proj(p, C, B)) for p in it[1]]
            if min(p[2] for p in pc) < .5: continue
            depth = np.mean([p[2] for p in pc]); draw_list.append((depth, "line", pc, it[2], it[3]))
        elif it[0] == "dot":
            p = proj(it[1], C, B)
            if p[2] < .5: continue
            draw_list.append((p[2], "dot", p, it[2], it[3]))
        elif it[0] == "ring":
            p = proj(it[1], C, B)
            if p[2] < .5: continue
            draw_list.append((p[2], "ring", p, it[2], it[3]))
        elif it[0] == "ball":
            p = proj(it[1], C, B)
            if p[2] < .5: continue
            draw_list.append((p[2], "ball", p, it[2], it[3]))
        elif it[0] == "logo":
            pc = [np.array(proj(p, C, B)) for p in it[1]]
            if min(p[2] for p in pc) < .5: continue
            draw_list.append((np.mean([p[2] for p in pc]) - .01, "logo", pc))
    # sort polygons far->near ; glow after the lobby but before the doors is handled by drawing first
    if HOOK: draw_list += HOOK(t, C, B)
    glow = [x for x in draw_list if x[0] == "glow"]; draw_list = [x for x in draw_list if x[0] != "glow"]
    draw_list.sort(key=lambda a: -a[0])
    # lobby interior (always behind the doors, visible as the doors open)
    if door_angle(t) > .5:
        lob = [np.array(proj(np.array(p, float), C, B)) for p in [(-1.8, 0, -.2), (1.8, 0, -.2), (1.8, 3.0, -.2), (-1.8, 3.0, -.2)]]
        lc = clip_near(lob)
        if len(lc) >= 3:
            pts = [to_screen(*p) for p in lc]; d.polygon(pts, fill=(255, 226, 150, 255))
    for a in draw_list:
        kind = a[1]
        if kind == "poly":
            pts = [to_screen(*p) for p in a[2]]; d.polygon(pts, fill=a[3] + (255,))
        elif kind == "line":
            pts = [to_screen(*p) for p in a[2]]; w = max(1, int(a[4] * F / max(a[0], 1) / 38)); d.line(pts, fill=a[3] + (255,), width=w)
        elif kind == "dot":
            x, y = to_screen(*a[2]); r = max(1.2, a[4] * F / a[2][2]); tw = .75 + .25 * math.sin(t * 6 + x * .1)
            d.ellipse((x - r * 2.2, y - r * 2.2, x + r * 2.2, y + r * 2.2), fill=a[3] + (int(55 * tw),)); d.ellipse((x - r, y - r, x + r, y + r), fill=a[3] + (255,))
        elif kind == "custom":
            a[2](img); d = ImageDraw.Draw(img, "RGBA")
        elif kind == "ring":
            x, y = to_screen(*a[2]); r = a[4] * F / a[2][2]
            d.ellipse((x - r, y - r, x + r, y + r), outline=a[3] + (255,), width=max(2, int(r * .3)))
            for q in range(14):
                aa = q * .45; d.ellipse((x + r * .85 * math.cos(aa) - r * .08, y + r * .85 * math.sin(aa) - r * .08, x + r * .85 * math.cos(aa) + r * .08, y + r * .85 * math.sin(aa) + r * .08), fill=[(255, 80, 80), (255, 230, 120), (250, 250, 250)][q % 3] + (255,))
        elif kind == "ball":
            x, y = to_screen(*a[2]); r = a[4] * F / a[2][2]
            d.ellipse((x - r, y - r, x + r, y + r), fill=a[3] + (255,), outline=tuple(int(v * .55) for v in a[3]) + (255,), width=max(1, int(r / 7)))
            d.ellipse((x - r * .55, y - r * .6, x - r * .15, y - r * .25), fill=(255, 255, 255, 170))
        elif kind == "logo":
            q = [to_screen(*p) for p in a[2]]
            src = [(0, 0), (LOGO.width, 0), (LOGO.width, LOGO.height), (0, LOGO.height)]
            M = []; Y = []
            for (X, Yv), (u, v) in zip(q, src):
                M.append([X, Yv, 1, 0, 0, 0, -u * X, -u * Yv]); M.append([0, 0, 0, X, Yv, 1, -v * X, -v * Yv]); Y += [u, v]
            co = np.linalg.solve(np.array(M, float), np.array(Y, float))
            wrp = LOGO.transform((W, H), Image.PERSPECTIVE, tuple(co), Image.BICUBIC)
            mk = Image.new("L", (W, H), 0); ImageDraw.Draw(mk).polygon(q, fill=255)
            img.paste(wrp, (0, 0), mk); d = ImageDraw.Draw(img, "RGBA")
    # ---- snow: twinkling flakes in the air, bigger near the camera ----
    rng = np.random.default_rng(7); N = 2600
    base = np.stack([rng.uniform(-45, 45, N), rng.uniform(0, 130, N), rng.uniform(-5, 110, N)], 1)
    ph = rng.uniform(0, 6.28, N); sz = rng.uniform(.9, 1.6, N); tw = rng.uniform(2, 5, N)
    P = base.copy(); P[:, 1] = (base[:, 1] - 4.0 * t) % 130
    P[:, 0] += 1.6 * np.sin(t * 1.1 + ph) + 0.6 * t; P[:, 2] += 1.2 * np.cos(t * .9 + ph)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    r_, u_, f_ = B; dd = P - C; x, y, z = dd @ r_, dd @ u_, dd @ f_
    order = np.argsort(-z)
    for i in order:
        if z[i] < .8: continue
        sx_, sy_ = W / 2 + F * x[i] / z[i], H / 2 - F * y[i] / z[i]
        if not (-20 < sx_ < W + 20 and -20 < sy_ < H + 20): continue
        rad = max(1.1, sz[i] * .09 * F / z[i]); a = int(min(255, 140 + 100 * math.sin(t * tw[i] + ph[i])))
        od.ellipse((sx_ - rad, sy_ - rad, sx_ + rad, sy_ + rad), fill=(255, 255, 255, a))
        if rad > 2.4 or math.sin(t * tw[i] + ph[i]) > .8:        # twinkle: a four-point star
            L = rad * 2.6; od.line((sx_ - L, sy_, sx_ + L, sy_), fill=(255, 255, 255, a), width=max(1, int(rad / 3)))
            od.line((sx_, sy_ - L, sx_, sy_ + L), fill=(255, 255, 255, a), width=max(1, int(rad / 3)))
    img = Image.alpha_composite(img.convert("RGBA"), ov.filter(ImageFilter.GaussianBlur(.6))).convert("RGB")
    if POST: img = POST(img.convert("RGB"), t)
    img.save(f"{outdir}/f{n:05d}.png")
    return n
if __name__ == "__main__":
    out = sys.argv[1]; fps = int(sys.argv[2]) if len(sys.argv) > 2 else 30; secs = float(sys.argv[3]) if len(sys.argv) > 3 else 8.0
    with Pool(4) as p: p.map(render, [(n, fps, out) for n in range(int(secs * fps))], chunksize=4)
