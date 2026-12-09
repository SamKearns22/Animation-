#!/usr/bin/env python3
"""MAP  truesize: every body part's true size, read from the people kit's own drawing (R19, Sam 9 Dec: "all
measurements of all objects and characters are appropriate for our Satire films"). The solid room (world.py) used
rough stand-ins (a hand a 9 cm ball, a forearm 8 cm, one torso for every build), so a hand lying flat on a counter
measured 3-4 cm "into" it. Here each person is drawn ONCE, alone, by the kit itself (views.person), in two test poses
(front, arms out; side, arms forward), and every part is measured straight off the painted outline: the width of
the drawn limb across its bone, the torso across (front) and front to back (side), the hand's breadth and length,
the head, the foot. In person units (1 unit = 1 px at scale 1), so the room turns them into metres from the person's
own height on screen, as it already does for the bones. A size the drawing cannot give (a hand's thickness: the
drawing is flat) comes from a real hand's.

  kit_widths(sp) . each limb's width from the people kit's own numbers (arm_w, leg widths): what the drawing is
                   drawn FROM (Sam's Y, 9 Dec: one set of numbers for drawing and checking)
  sizes(sp) ...... {part: person units} for one person (cached by build): arm, forearm, thigh, shin (the kit's
                   numbers; '... drawn' the read-out beside them, a cross-check), hand (breadth, length), body
                   (across, deep, at chest and waist, and where its middle sits), head (top, chin, across, deep),
                   foot (heel, toe)
  Real sizes are NOT used (Sam, 9 Dec: "what matters is that you can navigate the objects appropriately and
  accurately"), except a hand's thickness, which a flat drawing cannot give (PALM_THICK, FIST_THICK).
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

PALM_THICK = 0.030     # m: an open hand's thickness at the knuckles (ANSUR II hand thickness, about 2.6-3.3 cm)
FIST_THICK = 0.050     # m: a closed fist, palm to back of the fingers
NECK_Y = 400.0
_CACHE = {}


def _key(sp):
    keep = ('figure', 'outfit', 'shoulders', 'arm_w', 'arm_bulge', 'leg_k', 'hw', 'hh', 'short_sleeve', 'sleeve_w',
            'height', 'hair', 'build', 'belly', 'skirt', 'dress', 'jacket_len', 'cast', 'who', 'name')
    return tuple((k, repr(sp.get(k))) for k in keep)


def _draw(sp, yaw, j):
    from PIL import Image
    import body as B
    import views as V
    img = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    recs = [m.REC for m in (sys.modules.get(n) for n in ('world', 'cover', 'seeing')) if m is not None]
    keep = [r[0] for r in recs]                      # a test drawing off the picture: no recorder may see it
    for r in recs:
        r[0] = None
    try:
        V.person(img, B.Cam(1.0, 540, 960), 540, NECK_Y, 1.0, dict(sp), 0.0, yaw, j)
    finally:
        for r, k in zip(recs, keep):
            r[0] = k
    return np.asarray(img)[:, :, 3] > 40


def _run(mask, p, d):
    """Length (px) of the painted run through point p across direction d (unit, screen)."""
    n = np.array((-d[1], d[0]))
    H, W = mask.shape

    def on(q):
        x, y = int(round(q[0])), int(round(q[1]))
        return 0 <= x < W and 0 <= y < H and mask[y, x]
    if not on(p):
        return 0.0
    k = [0, 0]
    for i, sg in enumerate((1, -1)):
        while k[i] < 400 and on(p + n * sg * (k[i] + 1)):
            k[i] += 1
    return float(k[0] + k[1] + 1)


def _pose(sp, front):
    import views as V
    j = V.standing(sp)
    for side, sg in (('L', -1), ('R', 1)):
        sh = np.array(j['sh' + side], float)
        L1 = np.linalg.norm(np.subtract(j['el' + side], sh))
        L2 = np.linalg.norm(np.subtract(j['wr' + side], j['el' + side]))
        if front:                                    # arms out to the side, 50 degrees from hanging: clear of the body
            d = np.array((sg * math.sin(math.radians(50)), math.cos(math.radians(50)), 0.0))
        else:                                        # arms straight forward at shoulder height: clear of chest and waist
            d = np.array((0.0, -0.05, 1.0))
            d /= np.linalg.norm(d)
        j['el' + side] = tuple(sh + d * L1)
        j['wr' + side] = tuple(sh + d * (L1 + L2))
        j['hand'][side] = 'palm'
        if front:
            j['foot' + side] = (sg * 140.0, j['foot' + side][1], j['foot' + side][2])
    return j


INK_W = 2.6             # person units: the house outline round every limb (limbs.arm: Pen w 2.6)


def kit_widths(sp):
    """Each limb's drawn width (person units, outline to outline) straight from the people kit's own numbers: the
    arm from limbs._arm_spine (half width w x (1.15 - 0.42 s), w = sp['arm_w'] or 30, upper arm s 0.25, forearm
    s 0.75), the legs from views_b.leg (half widths at hip, knee and ankle: a man's 48, 38, 27; views.WOMAN_LEG for a
    woman's figure; times sp['leg_k']). R19 (Sam's Y, 9 Dec: one set of numbers for drawing and checking)."""
    import views as V
    w = float(sp.get('arm_w', 30.0))
    k = float(sp.get('leg_k', 1.0))
    hip, knee, ankle = V.WOMAN_LEG if sp.get('figure') in V.WOMAN_LEGS else (48.0, 38.0, 27.0)
    return {'arm': 2 * w * (1.15 - 0.42 * 0.25) * (1 + 0.05) + INK_W,
            'forearm': 2 * w * (1.15 - 0.42 * 0.75) * (1 - 0.05) + INK_W,
            'thigh': (hip + knee) * k + INK_W, 'shin': (knee + ankle) * k + INK_W}


def sizes(sp):
    """{part: size in person units}, measured off the kit's own drawing of this person (cached by build)."""
    k = _key(sp)
    if k in _CACHE:
        return _CACHE[k]
    import views as V
    out = {}
    try:
        jf = _pose(sp, True)
        mf = _draw(sp, 0.0, jf)
        P = lambda q: np.array(V.project(q, 0.0)[0], float) + (540.0, NECK_Y)
        w = {n: [] for n in ('arm', 'forearm', 'thigh', 'shin')}
        hb, hl = [], []
        for side in 'LR':
            sh, el, wr = P(jf['sh' + side]), P(jf['el' + side]), P(jf['wr' + side])
            hip, ft = P(jf['hip' + side]), P(jf['foot' + side])
            kn = P(V.knee_of(jf, side))
            for nm, a, b, us in (('arm', sh, el, (0.45, 0.55, 0.65)), ('forearm', el, wr, (0.35, 0.5, 0.65)),
                                 ('thigh', hip, kn, (0.55, 0.65, 0.75)), ('shin', kn, ft, (0.3, 0.45, 0.6))):
                d = (b - a) / (np.linalg.norm(b - a) or 1.0)
                w[nm] += [_run(mf, a + (b - a) * u, d) for u in us]
            d = (wr - el) / (np.linalg.norm(wr - el) or 1.0)
            runs = [_run(mf, wr + d * t, d) for t in range(6, 70, 4)]
            hb.append(max(runs))
            t = 0
            while t < 200 and mf[int(round((wr + d * t)[1])), int(round((wr + d * t)[0]))]:
                t += 1
            hl.append(float(t))
        kit = kit_widths(sp)
        for nm, v in w.items():                      # the kit's own width numbers; the drawn read-out beside them
            v = [x for x in v if x > 0]
            out[nm + ' drawn'] = float(np.median(v)) if v else None
            out[nm] = kit.get(nm) or out[nm + ' drawn']
        out['hand breadth'] = float(np.median(hb))
        out['hand length'] = float(np.median(hl))
        hx = lambda y: _run(mf, np.array((540.0, NECK_Y + y)), np.array((0.0, 1.0)))
        out['body across'] = float(np.median([hx(y) for y in (170, 200, 230)]))
        out['waist across'] = float(np.median([hx(y) for y in (340, 370, 400)]))
        cw = [(y, int(mf[int(NECK_Y) + y, 340:740].sum())) for y in range(-int(NECK_Y) + 1, 60)]
        top = next(y for y, v in cw if v > 0)                # the head: its top (hair), its chin (where the width
        big = max(v for y, v in cw if y < -30)               # falls to the neck's), its width across the skull
        ymax = max(y for y, v in cw if y < -30 and v == big)
        chin = next(y for y, v in cw if y > ymax and v < 0.5 * big)
        band = [v for y, v in cw if top + (chin - top) * 0.3 <= y <= top + (chin - top) * 0.7]
        out['head top'], out['chin'] = float(top), float(chin)
        out['head across'] = float(np.median(band))
        js = _pose(sp, False)
        ms = _draw(sp, 90.0, js)
        for nm, y in (('body', 200), ('waist', 370)):        # side on (facing right): front to back, and where
            cols = np.where(ms[int(NECK_Y + y)])[0]           # its middle sits ahead of the spine (+ = forward)
            out[nm + ' deep'] = float(cols.max() - cols.min() + 1)
            out[nm + ' z'] = float((cols.max() + cols.min()) / 2 - 540.0)
        rows = [int(NECK_Y + top + (chin - top) * u) for u in (0.3, 0.4, 0.5, 0.6)]
        out['head deep'] = float(np.median([len(np.where(ms[y])[0]) for y in rows]))
        out['head z'] = float(np.median([(np.where(ms[y])[0].max() + np.where(ms[y])[0].min()) / 2 - 540.0 for y in rows]))
        soles = np.where(ms.any(axis=1))[0].max()
        cols = np.where(ms[soles - 4])[0]
        out['foot length'] = float(cols.max() - cols.min() + 1)
        out['heel z'], out['toe z'] = float(cols.min() - 540.0), float(cols.max() - 540.0)
        out['_soles'] = float(soles - NECK_Y)
    except Exception as e:                           # never break a drawing: the room falls back to its stand-ins
        out = {'_error': f'{type(e).__name__}: {e}'}
    _CACHE[k] = out
    return out


def on_surface(point, normal, shape='palm'):
    """The point to give views.arm_to so a hand of this shape lies ON a surface, not in it (R19, Sam's Y 9 Dec: the
    movers plan with the same shapes the solid room checks): `point` where it touches (torso frame, person units),
    `normal` the surface's outward direction there; lifted by half the hand's thickness, the size
    clipcheck._true_solids gives the hand, so a planned touch is a touch to the check too (within world.TOL)."""
    import clipcheck as C
    import views as V
    th = (PALM_THICK if shape in C.FLAT_HANDS else FIST_THICK) / V.M_PER_UNIT
    n = np.asarray(normal, float)
    n = n / (np.linalg.norm(n) or 1.0)
    return tuple(float(v) for v in np.asarray(point, float) + n * th / 2)
