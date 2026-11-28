"""places_yard: a prison yard at night (The Patriot 5 shot 4, chat 13; Sam, 28 Nov: "it's the blankness of the yard,
distant wall and sky that I'd note"). Shared pieces for any film:

  night sky ..... (band) the sky graded from deep at the top to paler at the horizon, stars, a moon's glow (`moon`:
                  screen x y and radius in px at 1080 x 1920), a few long thin clouds
  razor wire .... (plan) coils along a run from (x0, depth0) to (x1, depth1) sitting on height z (a wall's or a fence's
                  top): loops every `pitch` m, `radius` m, steel, with barbs
  flood light ... (plan) a security light on a pole at (x, depth), z from the ground to the lamp; `glow 1` draws only
                  its light (put it on `layer over`, after the night, so it reads as light): a halo round the lamp and
                  a pool on the ground below
"""
import math
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from ink import INK
from places_parts import kind, mix


@kind('night sky', params={'top': 'c', 'horizon': 'c', 'stars': 'n', 'moon': 'nums', 'seed': 'n'},
      defaults={'top': (70, 84, 130), 'horizon': (170, 178, 200), 'stars': 90, 'moon': (60.0, 140.0, 260.0),
                'seed': 5}, band=True)
def night_sky(p, img, cam, a, t):
    """The sky graded top to horizon, stars, a moon's glow (it stands behind everything: depth 150 or more)."""
    W, H = img.size
    hz = cam.P(0, a.get('horizon_y', 960))[1]
    y = np.arange(H, dtype=np.float32)[:, None]
    u = np.clip(y / max(1.0, hz), 0, 1) ** 1.6
    top, hor = np.array(a['top'], np.float32), np.array(a['horizon'], np.float32)
    col = top[None, None, :] * (1 - u[..., None]) + hor[None, None, :] * u[..., None]
    arr = np.asarray(img).copy()
    arr[..., :3] = np.broadcast_to(col, (H, W, 3)).astype(np.uint8)
    arr[..., 3] = 255
    out = Image.fromarray(arr, 'RGBA')
    mx, my, mr = a['moon']
    glow = Image.new('L', (W, H), 0)
    s = W / 1080.0
    ImageDraw.Draw(glow).ellipse([(mx - mr) * s, (my - mr) * s, (mx + mr) * s, (my + mr) * s], fill=110)
    glow = glow.filter(ImageFilter.GaussianBlur(mr * s * 0.6))
    out = Image.composite(Image.new('RGBA', (W, H), (236, 238, 250, 255)), out, glow)
    d = ImageDraw.Draw(out)
    r = random.Random(int(a['seed']))
    for _ in range(int(a['stars'])):
        sx, sy = r.uniform(0, W), r.uniform(0, hz * 0.8) ** 1.0
        if math.hypot(sx - mx * s, sy - my * s) < mr * s:
            continue
        rad = r.choice((1.0, 1.0, 1.5, 2.2)) * s
        d.ellipse([sx - rad, sy - rad, sx + rad, sy + rad], fill=(255, 255, 250, 255))
    for k in range(3):                       # long thin clouds, catching the moonlight
        cx, cy, cw = r.uniform(0.1, 0.9) * W, r.uniform(0.12, 0.6) * hz, r.uniform(0.25, 0.45) * W
        cl = Image.new('L', (W, H), 0)
        ImageDraw.Draw(cl).ellipse([cx - cw / 2, cy - 9 * s, cx + cw / 2, cy + 9 * s], fill=70)
        cl = cl.filter(ImageFilter.GaussianBlur(7 * s))
        out = Image.composite(Image.new('RGBA', (W, H), (200, 206, 226, 255)), out, cl)
    img.paste(out)


@kind('razor wire', params={'radius': 'n', 'pitch': 'n', 'colour': 'c'},
      defaults={'radius': 0.28, 'pitch': 0.32, 'colour': (176, 182, 190)}, plan=True)
def razor_wire(p, img, cam, a, t):
    """Coils along the run from (x0, depth0) to (x1, depth1), resting on height z0 (a wall top): each loop a circle
    standing across the run, leaning a little along it, inked thin, with barbs."""
    pc = a['piece']
    x0, x1, d0, d1, z = pc.x0, pc.x1, pc.d0, pc.d1 if pc.d1 is not None else pc.d0, pc.z0
    L = math.hypot(x1 - x0, d1 - d0)
    if L < 1e-6:
        return
    ux, ud = (x1 - x0) / L, (d1 - d0) / L           # along the run; across it, level: (-ud, ux)
    R = a['radius']
    n = int(L / a['pitch'])
    for k in range(n + 1):
        s = k * a['pitch']
        cx, cd, cz = x0 + ux * s, d0 + ud * s, z + R
        pts = []
        for m in range(18):
            th = 2 * math.pi * m / 18
            acr, up, lean = R * math.cos(th), R * math.sin(th), 0.08 * math.sin(th)
            pts.append((cx - ud * acr + ux * lean, cz + up, cd + ux * acr + ud * lean))
        q = pc.poly3(pts)
        if q:
            p.line(q + q[:1], a['colour'], 1.6)
            p.line(q[::3], mix(a['colour'], INK, 0.5), 0.9)          # barbs: short ticks across the loop


@kind('flood light', params={'glow': 'n', 'colour': 'c', 'light': 'c', 'reach': 'n'},
      defaults={'glow': 0, 'colour': (150, 154, 160), 'light': (255, 244, 214), 'reach': 5.0}, plan=True)
def flood_light(p, img, cam, a, t):
    """A security light on a pole (x, depth; z from the ground to the lamp). glow 1: only its light: a halo round the
    lamp and a soft pool on the ground under it (`reach` m across), added over the night."""
    pc = a['piece']
    x, d, z0, z1 = pc.x0, pc.d0, pc.z0, pc.z1
    if pc.cam_d(x, d) < 0.5:
        return
    if not a['glow']:
        w = 0.16
        q = pc.poly3([(x - w, z0, d), (x + w, z0, d), (x + w, z1, d), (x - w, z1, d)])
        if q:
            p.poly(q, a['colour'], INK, 1.4)
        h = pc.poly3([(x - 0.35, z1 - 0.1, d), (x + 0.35, z1 - 0.1, d), (x + 0.3, z1 + 0.25, d), (x - 0.3, z1 + 0.25, d)])
        if h:
            p.poly(h, mix(a['colour'], (0, 0, 0), 0.3), INK, 1.4)
        return
    W, H = img.size
    lay = Image.new('L', (W, H), 0)
    dr = ImageDraw.Draw(lay)
    r = a['reach'] / 2
    pool = pc.poly3([(x + r * math.cos(k * math.pi / 12), z0 + 0.01, d + r * math.sin(k * math.pi / 12))
                     for k in range(24)])
    if pool:
        dr.polygon([cam.P(*q) for q in pool], fill=50)
    c = pc.poly3([(x - 0.3, z1, d), (x + 0.3, z1, d), (x + 0.3, z1 + 0.2, d), (x - 0.3, z1 + 0.2, d)])
    if c:
        cx = sum(cam.P(*q)[0] for q in c) / 4
        cy = sum(cam.P(*q)[1] for q in c) / 4
        rr = max(6.0, abs(cam.P(*c[1])[0] - cam.P(*c[0])[0]) * 2.2)
        dr.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=230)
    lay = lay.filter(ImageFilter.GaussianBlur(max(3.0, W / 270)))
    img.paste(Image.composite(Image.new('RGBA', (W, H), a['light'] + (255,)), img, lay), (0, 0))
