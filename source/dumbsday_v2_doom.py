#!/usr/bin/env python3
"""Dumbsday: Doctor Doom (refs references/dumbsday/02-sam-doom-sentinels, 03-doom-sentinels-hd, trailer-03-doom-plain),
built on the people engine (views.person: the figure rig's solved arms, so the passed acting set moves him like
everyone else), with his own head (body.HEADS: the hood and the mask), his own torso pieces (body.TORSOS: the
panelled chest plate, belt and tunic), a plain hanging cloak behind him (j['pre']; its swing is the practice chat's,
session_01GznaASpZFvFz1FsfcUcLhc) and, over him, the mantle on his shoulders, the brooches and chain, and the
gauntlets. Front on only (the plan: every Doom shot faces him; rule 38). No face acting: his face is a metal mask.

What the trailer shows, piece by piece (rule 104: each beside the stills at full size before Sam sees it):
- MASK: brushed steel, a flat brow band, deep dark eye slots angled down to the nose, a straight nose ridge, cheek
  plates divided by seams from the eyes to the jaw, a narrow mouth slot with a grille, a squared jaw, rivets down
  the sides (`mask`);
- HOOD: deep dark green, rising to a soft point above the head, falling wide onto the shoulders; inside it, near black
  round the mask (`hood_back`, `hood_rim`);
- CLOAK: the same dark green, long to below the feet, hanging behind him from the shoulders (`cloak_back`); over the
  shoulders a mantle (`mantle`);
- CHEST PLATE: dark gunmetal, a grid of square panels each with an engraved square inside it, a raised border
  (`plate`); a belt (`belt`); below it the dark tunic to the knees (the engine's suit, `bottom`);
- BROOCHES: two round silver discs on the collarbones, each engraved (a cross in a ring), joined by a hanging chain
  (`brooches`);
- GAUNTLETS: steel forearm guards flaring at the elbow, steel hands (`gauntlets`; the hands are the engine's circles
  in steel, sp['skin']).
He floats 1 m up (dumbsday_v2_plan.LIFT), a slow bob (`bob`).

    python3 source/dumbsday_v2_doom.py sheet OUT.jpg    Doom alone at full size beside the trailer stills
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import burnham as B              # noqa: E402
import body                      # noqa: E402
import views as V                # noqa: E402
import sets as S                 # noqa: E402
from ed import INK               # noqa: E402

STEEL, STEEL_L, STEEL_D = (168, 172, 174), (206, 210, 210), (118, 122, 126)
GUN, GUN_D, GUN_L = (78, 82, 82), (54, 58, 58), (112, 116, 114)
GREEN, GREEN_D, GREEN_IN = (36, 46, 40), (24, 32, 28), (12, 15, 14)
TUNIC, SLEEVE = (40, 48, 42), (52, 58, 56)
SLOT = (18, 20, 22)

DOOM = dict(who='doom', name='Doom', skin=STEEL, hw=74, hh=94, head_dy=0, outfit='suit', jacket=TUNIC, sleeve=SLEEVE,
            trousers=GREEN_D, shoe=GUN_D, shirt=TUNIC, tie=None, shoulders=160, bottom=760, neck_c=GREEN_IN,
            full=True, pose='custom', height=1.85, seed=71, brow_c=SLOT)


def _ell(cx, cy, rx, ry, n=28):
    return [(cx + rx * math.cos(a), cy + ry * math.sin(a)) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]


# ---------------------------------------------------------------------------------------------- the head: hood, mask
def hood_back(p, hx, hy, hw, hh):
    """The hood's outside: a soft point above the head, wide at the temples, falling onto the shoulders."""
    out = [(hx, hy - hh - 58), (hx + 40, hy - hh - 40), (hx + hw + 34, hy - hh + 10), (hx + hw + 50, hy - 10),
           (hx + hw + 52, hy + 70), (hx + hw + 66, hy + 140), (hx + 150, hy + 192), (hx, hy + 200),
           (hx - 150, hy + 192), (hx - hw - 66, hy + 140), (hx - hw - 52, hy + 70), (hx - hw - 50, hy - 10),
           (hx - hw - 34, hy - hh + 10), (hx - 40, hy - hh - 40)]
    p.poly(out, GREEN, INK, 2.6)
    for sg in (-1, 1):                                  # two soft folds down the hood's sides
        p.line([(hx + sg * (hw + 30), hy - 40), (hx + sg * (hw + 38), hy + 60), (hx + sg * (hw + 52), hy + 130)],
               GREEN_D, 2.0)
    # the opening: near black round the mask
    p.poly([(hx, hy - hh - 26), (hx + hw + 4, hy - hh + 14), (hx + hw + 20, hy + 10), (hx + hw + 18, hy + hh + 10),
            (hx + hw - 10, hy + hh + 44), (hx - hw + 10, hy + hh + 44), (hx - hw - 18, hy + hh + 10),
            (hx - hw - 20, hy + 10), (hx - hw - 4, hy - hh + 14)], GREEN_IN, INK, 2.2)


def mask(p, hx, hy, hw, hh, smile=False):
    """The steel mask (02, 03): brow band, eye slots, nose ridge, cheek seams, mouth slot with grille, rivets.
    smile: the coaster's mask (Sam, 19 Dec: "Turn Doomsday's mask's face into a big happy smile"): a wide grin slot
    curving up to the cheeks, the eye slots tipped up at the outer ends (happy, not stern), the folds lifted."""
    w = hw - 6
    outline = [(hx - w + 6, hy - hh + 8), (hx + w - 6, hy - hh + 8), (hx + w, hy - hh + 24), (hx + w + 2, hy + 6),
               (hx + w - 8, hy + 40), (hx + w - 24, hy + 72), (hx + 30, hy + hh), (hx + 12, hy + hh + 8),
               (hx - 12, hy + hh + 8), (hx - 30, hy + hh), (hx - w + 24, hy + 72), (hx - w + 8, hy + 40),
               (hx - w - 2, hy + 6), (hx - w, hy - hh + 24)]
    p.poly(outline, STEEL, INK, 2.6)
    # brow band: a lighter flat band across the forehead, dipping to a shallow V over the nose
    p.poly([(hx - w + 2, hy - 44), (hx + w - 2, hy - 44), (hx + w, hy - 26), (hx + 8, hy - 18), (hx, hy - 12),
            (hx - 8, hy - 18), (hx - w, hy - 26)], STEEL, STEEL_D, 1.8)
    for sg in (-1, 1):
        # eye slots: deep, angled down towards the nose (stern)
        if smile:                                         # happy: arched up, the outer ends lifted
            p.poly([(hx + sg * 12, hy - 6), (hx + sg * 30, hy - 18), (hx + sg * 52, hy - 10), (hx + sg * 50, hy - 2),
                    (hx + sg * 30, hy - 9), (hx + sg * 14, hy + 2)], SLOT, INK, 1.6)
        else:
            p.poly([(hx + sg * 12, hy - 8), (hx + sg * 50, hy - 20), (hx + sg * 54, hy - 10), (hx + sg * 16, hy + 4)],
                   SLOT, INK, 1.6)
        # cheek seams: from under the eye's outer end down to the jaw corner
        p.line([(hx + sg * 50, hy - 4), (hx + sg * 44, hy + 38), (hx + sg * 30, hy + 84)], STEEL_D, 1.8)
        # cheekbone plate: a lighter facet under each eye
        p.poly([(hx + sg * 20, hy + 8), (hx + sg * 46, hy + 2), (hx + sg * 44, hy + 34), (hx + sg * 24, hy + 30)],
               STEEL_L, None)
        # rivets down the sides
        for k in range(3):
            p.ell(hx + sg * (w - 9), hy - hh + 36 + k * 38, 3.2, 3.2, STEEL_D, INK, 1.0)
        p.ell(hx + sg * 34, hy - 58, 2.8, 2.8, STEEL_D, INK, 0.9)   # one on the forehead each side
    # the nose: a straight ridge from the brow, lit left facet, shaded right facet
    p.poly([(hx, hy - 12), (hx - 9, hy + 34), (hx, hy + 40)], STEEL_L, None)
    p.poly([(hx, hy - 12), (hx + 9, hy + 34), (hx, hy + 40)], STEEL_D, None)
    p.poly([(hx, hy - 12), (hx - 9, hy + 34), (hx, hy + 40), (hx + 9, hy + 34)], None, INK, 1.6)
    if smile:                                             # a big open grin: a wide crescent up to the cheeks
        top = [(hx + 44 * math.cos(a), hy + 50 + 10 * math.sin(a)) for a in np.linspace(math.pi, 0, 13)]
        low = [(hx + 44 * math.cos(a), hy + 52 + 32 * math.sin(a)) for a in np.linspace(0, math.pi, 13)]
        p.poly(top + low, SLOT, INK, 1.8)
        p.poly([(hx - 30, hy + 52), (hx + 30, hy + 52), (hx + 26, hy + 60), (hx - 26, hy + 60)], STEEL_L, None)  # top teeth
        for sg in (-1, 1):                                # the folds lifted round the grin's ends, cheeks pushed up
            p.line([(hx + sg * 40, hy + 30), (hx + sg * 52, hy + 46), (hx + sg * 48, hy + 62)], STEEL_D, 1.6)
        return
    # the mouth: a narrow grim slot turned down at the corners (02, 03: never a grin), sculpted lips round it
    p.poly([(hx - 28, hy + 64), (hx - 12, hy + 55), (hx + 12, hy + 55), (hx + 28, hy + 64), (hx + 24, hy + 67),
            (hx + 10, hy + 61), (hx - 10, hy + 61), (hx - 24, hy + 67)], SLOT, INK, 1.4)
    p.line([(hx - 14, hy + 72), (hx, hy + 75), (hx + 14, hy + 72)], STEEL_D, 1.4)    # the lower lip's edge
    for sg in (-1, 1):                                    # the folds from the nose past the mouth's corners
        p.line([(hx + sg * 14, hy + 38), (hx + sg * 30, hy + 58), (hx + sg * 32, hy + 74)], STEEL_D, 1.4)


def doom_head(img, p, sp, t, hx, hy):
    hw, hh = sp.get('hw', 74), sp.get('hh', 94)
    hood_back(p, hx, hy, hw, hh)
    mask(p, hx, hy, hw, hh, smile=sp.get('mask_smile', False))
    return hx


# ---------------------------------------------------------------------------------------------- the torso
def doom_torso(img, p, sp, t):
    """The panelled chest plate (a 4 x 5 grid of square panels, each with an engraved square), its raised border, and
    the belt; the tunic below is the engine's suit (DOOM's jacket colour, long hem)."""
    sw = sp.get('shoulders', 160)
    top, bot = 30, 300
    def half(y):                                         # the plate's half width: nearly the whole torso (02)
        return (sw - 16) - (y - top) / (bot - top) * 24
    plate = [(-half(top), top), (half(top), top), (half(bot), bot), (-half(bot), bot)]
    p.poly(plate, GUN, INK, 2.4)
    cols, rows = 5, 6
    for r in range(rows):
        y0 = top + 14 + r * (bot - top - 24) / rows
        y1 = y0 + (bot - top - 24) / rows - 6
        hw0 = half(y0) - 12
        for cc in range(cols):
            x0 = -hw0 + cc * (2 * hw0) / cols + 3
            x1 = x0 + (2 * hw0) / cols - 6
            p.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], GUN_D, INK, 1.2)
            mx, my, a = (x0 + x1) / 2, (y0 + y1) / 2, min(x1 - x0, y1 - y0) * 0.26
            p.poly([(mx - a, my - a), (mx + a, my - a), (mx + a, my + a), (mx - a, my + a)], GUN_L, None)
            p.poly([(mx - a * 0.45, my - a * 0.45), (mx + a * 0.45, my - a * 0.45), (mx + a * 0.45, my + a * 0.45),
                    (mx - a * 0.45, my + a * 0.45)], GUN_D, None)
    p.poly(plate, None, INK, 3.0)
    # the belt
    p.poly([(-half(bot) - 4, bot), (half(bot) + 4, bot), (half(bot) + 6, bot + 30), (-half(bot) - 6, bot + 30)],
           GUN_D, INK, 2.2)
    p.poly([(-16, bot + 3), (16, bot + 3), (16, bot + 27), (-16, bot + 27)], STEEL, INK, 1.6)
    # the tunic's front panel and two folds below the belt
    for x in (-40, 40):
        p.line([(x, bot + 34), (x * 1.2, 700)], GREEN_IN, 2.0)


# ---------------------------------------------------------------------------------------------- cloak and over-pieces
def cloak_back(p, j2, view):
    """The cloak hanging behind him from the shoulders to below his feet, plain (its swing: the practice chat). Seen
    from the front: its inside (darker) between its outer edges, the edges falling a little outward."""
    sw = 160
    out = [(-sw + 20, 10), (-sw - 30, 120), (-sw - 70, 500), (-sw - 100, 960), (-120, 975), (0, 968), (120, 978),
           (sw + 100, 962), (sw + 70, 500), (sw + 30, 120), (sw - 20, 10)]
    p.poly(out, GREEN_D, INK, 2.6)
    for sg in (-1, 1):                                    # the outer fabric turned at the front edges, and two folds
        p.poly([(sg * (sw - 10), 20), (sg * (sw + 30), 120), (sg * (sw + 70), 500), (sg * (sw + 100), 960),
                (sg * (sw + 60), 966), (sg * (sw + 36), 500), (sg * (sw + 4), 130)], GREEN, INK, 2.0)
        p.line([(sg * (sw - 30), 300), (sg * (sw - 10), 960)], GREEN_IN, 2.0)


def mantle(p):
    """The cloak over his shoulders: a dark green mantle from the hood down over the shoulder caps."""
    sw = 160
    pts = [(-sw + 40, -6), (-sw - 4, 24), (-sw - 30, 80), (-sw - 22, 124), (-sw + 12, 112), (-sw + 46, 70),
           (-70, 46), (70, 46), (sw - 46, 70), (sw - 12, 112), (sw + 22, 124), (sw + 30, 80), (sw + 4, 24),
           (sw - 40, -6)]
    p.poly(pts, GREEN, INK, 2.4)
    for sg in (-1, 1):
        p.line([(sg * (sw - 20), 30), (sg * (sw - 6), 104)], GREEN_D, 1.8)


def brooches(p):
    """Two big round engraved silver brooches at the chest plate's top corners (02: about a third of the plate's
    width; his right one a star, his left one a cross with a bar in a ring), the chain almost straight between them."""
    n = 15
    for k in range(n):                                    # the chain first: its ends run under the brooches
        u = k / (n - 1)
        x = -118 + 236 * u
        y = 52 + 10 * math.sin(math.pi * u)
        p.ell(x, y, 7.0 if k % 2 else 4.4, 4.4 if k % 2 else 7.0, STEEL_L if k % 2 else STEEL, INK, 1.1)
    for sg in (-1, 1):
        cx, cy = sg * 120, 46
        p.ell(cx, cy, 46, 46, STEEL, INK, 2.4)
        p.ell(cx, cy, 36, 36, STEEL_L, INK, 1.4)
        if sg < 0:                                        # the star (screen left: his right)
            pts = []
            for i in range(16):
                a = math.pi * i / 8
                r = 30 if i % 2 == 0 else 11
                pts.append((cx + r * math.sin(a), cy - r * math.cos(a)))
            p.poly(pts, STEEL_D, INK, 1.0)
        else:                                             # the cross with a bar, in a ring
            p.ell(cx, cy, 20, 20, None, STEEL_D, 2.2)
            p.line([(cx, cy - 30), (cx, cy + 30)], STEEL_D, 3.4)
            p.line([(cx - 17, cy - 10), (cx + 17, cy - 10)], STEEL_D, 3.4)
            p.line([(cx - 11, cy + 10), (cx + 11, cy + 10)], STEEL_D, 3.4)


def gauntlets(p, j2):
    """Steel forearm guards from just below the elbow to the wrist, flaring into a cuff at the elbow end."""
    for sd in 'LR':
        el, wr = j2.get('el' + sd), j2.get('wr' + sd)
        if el is None or wr is None:
            continue
        (ex, ey), (wx, wy) = el[:2], wr[:2]
        dx, dy = wx - ex, wy - ey
        n = math.hypot(dx, dy) or 1.0
        ux, uy, nx, ny = dx / n, dy / n, -dy / n, dx / n
        a = (ex + ux * 26, ey + uy * 26)
        b = (wx - ux * 6, wy - uy * 6)
        wa, wb = 40, 30
        p.poly([(a[0] + nx * wa, a[1] + ny * wa), (b[0] + nx * wb, b[1] + ny * wb), (b[0] - nx * wb, b[1] - ny * wb),
                (a[0] - nx * wa, a[1] - ny * wa)], STEEL, INK, 2.2)
        p.line([(a[0] + ux * 10, a[1] + uy * 10), (b[0] - ux * 4, b[1] - uy * 4)], STEEL_L, 3.0)
        p.line([(a[0] + nx * wa + ux * 14, a[1] + ny * wa + uy * 14), (a[0] - nx * wa + ux * 14,
                a[1] - ny * wa + uy * 14)], STEEL_D, 1.6)


# ---------------------------------------------------------------------------------------------- poses and placing
def arms_out(k=1.0):
    """The grand pose (02, 03): both arms out wide and a little down, palms open; k 0..1 from hanging."""
    j = V.standing(DOOM)
    for sd, sg in (('L', -1), ('R', 1)):
        sh = j['sh' + sd]
        el = (sh[0] + sg * 175, sh[1] + 110, 20.0)       # out wide and down, about 30 degrees below level
        wr = (el[0] + sg * 140, el[1] + 95, 30.0)
        j['el' + sd] = tuple(a + (b - a) * k for a, b in zip(j['el' + sd], el))
        j['wr' + sd] = tuple(a + (b - a) * k for a, b in zip(j['wr' + sd], wr))
        j['hand'][sd] = 'palm' if k > 0.5 else 'fist'
    return j


def bob(t):
    """The float: a slow bob of 3 cm, once every 2.4 s."""
    return 0.03 * math.sin(2 * math.pi * t / 2.4)


SHADOW_SIZE = 0.5   # his shadow half its first size (Sam, 19 Dec)


def shadow(img, cam, x, z, lift):
    """His shadow on the mud straight below him (the float reads by the gap between his hem and it): a flat dark
    oval, fainter and wider the higher he floats; under the hazy sun it falls a little towards the lens."""
    k = max(0.25, 1.0 - lift * 0.35)
    h = SHADOW_SIZE                                # Sam, 19 Dec: "Doom's shadow needs to be reduced by half"
    ring = [(x + h * 0.62 * (1 + lift * 0.15) * math.cos(a), 0.0, z - h * 0.25 + h * 0.38 * math.sin(a))
            for a in np.linspace(0, 2 * math.pi, 28, endpoint=False)]
    q = [(px * B.SS, py * B.SS) for px, py in cam.clip(ring)]
    if len(q) >= 3:
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0))
        ImageDraw.Draw(lay).polygon(q, fill=(34, 30, 26, int(150 * k)))
        img.alpha_composite(lay)


def put(img, cam, x, z, j=None, t=0.0, lift=None, facing=180.0):
    """Doom floating at plan point (x, z), `lift` metres up (dumbsday_v2_plan.LIFT), through the camera: the cloak behind,
    the person, then the mantle, brooches and gauntlets over him (midterminal_set.put's way, copied: the freeze)."""
    import dumbsday_v2_plan as PL
    lift = (PL.LIFT if lift is None else lift) + bob(t)
    f = DOOM['height'] / 1.75
    neck = 928 * V.M_PER_UNIT * f + lift
    (Xn, Yn), _ = cam.project((x, neck, z))
    (Xf, Yf), _ = cam.project((x, lift, z))
    s = max(1e-3, (Yf - Yn) / 928.0)
    fd = (math.sin(math.radians(facing)), math.cos(math.radians(facing)))
    yaw = cam.yaw_of((x, 0, z), fd)
    shadow(img, cam, x, z, lift)
    j = dict(j or V.standing(DOOM))
    j['pre'] = list(j.get('pre', [])) + [cloak_back]
    j['ground'] = False                            # he floats: his shadow is the one above, straight below him
    j2 = V.person(img, S.FLAT, Xf, Yf - 928 * s, s, dict(DOOM), t, yaw, j)
    p = B.Pen(img, B.Local(S.FLAT, Xf, Yf - 928 * s + j.get('bob', 0.0) * s, s, 1))
    mantle(p)
    brooches(p)
    gauntlets(p, j2 if isinstance(j2, dict) else {})
    return j2


body.HEADS['doom'] = doom_head
body.TORSOS['doom'] = doom_torso


def sheet(out):
    """Doom alone at full size (no set: plain grey), hanging and in the grand pose, beside the trailer stills at the
    same mask height (rule 104), and his mask large."""
    B.SS = body.SS = 1
    refs = [os.path.join(HERE, '..', 'references', 'dumbsday', n) for n in ('03-doom-sentinels-hd.jpg',
                                                                            '02-sam-doom-sentinels.jpg')]
    cam = S.Cam((0.0, 1.95, 10.6), (0.0, 1.95, 14.0), focal=1100.0)
    tiles = []
    for k in (0.0, 1.0):
        im = Image.new('RGBA', (1080, 1920), (176, 170, 160, 255))
        put(im, cam, 0.0, 14.0, arms_out(k) if k else None, 0.0)
        tiles.append(im.convert('RGB'))
    H = 1100
    row = [t.crop((0, 300, 1080, 1700)).resize((int(1080 * H / 1400), H)) for t in tiles]
    for r in refs:
        im = Image.open(r).convert('RGB')
        row.append(im.resize((int(im.width * H / im.height), H)))
    W = sum(t.width for t in row) + 20 * (len(row) - 1)
    sh = Image.new('RGB', (W, H), (255, 255, 255))
    x = 0
    for t in row:
        sh.paste(t, (x, 0))
        x += t.width + 20
    sh.save(out, quality=90)


if __name__ == '__main__':
    if len(sys.argv) >= 3 and sys.argv[1] == 'sheet':
        sheet(sys.argv[2])
    else:
        print(__doc__)
