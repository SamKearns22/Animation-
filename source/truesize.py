#!/usr/bin/env python3
"""MAP  truesize: every body part's true size, read from the people kit's own drawing (R19, Sam 9 Dec: "all
measurements of all objects and characters are appropriate for our Satire films"). The solid room (world.py) used
rough stand-ins (a hand a 9 cm ball, a forearm 8 cm, one torso for every build), so a hand lying flat on a counter
measured 3-4 cm "into" it. Here each person is drawn ONCE, alone, by the kit itself (views.person), in two test poses
(front, arms out; side, arms forward), and every part is measured straight off the painted outline: the width of
the drawn limb across its bone, the torso across (front) and front to back (side), the hand's breadth and length,
the head, the foot. In person units (1 unit = 1 px at scale 1), so the room turns them into metres from the person's
own height on screen, as it already does for the bones. A size the drawing cannot give (a hand's thickness: the
drawing is flat) comes from published adult measurements (REAL), scaled to the person's height.

  sizes(sp) ...... {part: person units} for one person (cached by build): arm, forearm, thigh, shin (widths), hand
                   (breadth, length), body (across, deep, at chest and waist), head (across, deep), foot (length, tall)
  REAL ........... adult sizes in metres for a 1.75 m person (ANSUR II / Pheasant, "Bodyspace"): the range a drawn
                   part is held to (a drawn part outside it is reported by `table`, never silently clamped)
  table(sp) ...... the drawn sizes in cm beside the real range, for Sam and the notes

    python3 source/truesize.py FILM          every person the film draws (at its first frames): the table
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

PALM_THICK = 0.030     # m: an open hand's thickness at the knuckles (ANSUR II hand thickness, about 2.6-3.3 cm)
FIST_THICK = 0.050     # m: a closed fist, palm to back of the fingers
# adult sizes for a 1.75 m person, metres (low, high): diameters for limbs (ANSUR II circumference / pi), breadths
REAL = {'arm': (0.085, 0.120), 'forearm': (0.065, 0.095), 'thigh': (0.140, 0.200), 'shin': (0.095, 0.130),
        'hand breadth': (0.075, 0.095), 'hand length': (0.170, 0.205), 'body across': (0.300, 0.420),
        'body deep': (0.200, 0.300), 'head across': (0.145, 0.165), 'head deep': (0.185, 0.205),
        'foot length': (0.240, 0.285)}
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
        for nm, v in w.items():
            v = [x for x in v if x > 0]
            out[nm] = float(np.median(v)) if v else None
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


def table(sp, height=None):
    """Lines: each part's drawn size in cm (for this person's height) beside the real adult range."""
    import views as V
    s = sizes(sp)
    if '_error' in s:
        return [f'  could not measure: {s["_error"]}']
    h = height or float(sp.get('height', 1.75))
    m = V.M_PER_UNIT * h / 1.75
    lines = []
    for nm, (lo, hi) in REAL.items():
        v = s.get(nm)
        if v is None:
            lines.append(f'  {nm:13s}  not measured')
            continue
        cm, f = v * m * 100, h / 1.75
        tag = '' if lo * f * 0.85 <= v * m <= hi * f * 1.15 else '   <- outside the real range'
        lines.append(f'  {nm:13s} {cm:5.1f} cm   (real {lo * f * 100:.0f}-{hi * f * 100:.0f}){tag}')
    return lines


# ------------------------------------------------------------------------------------------------- things
# Real sizes (metres) of the places kit's pieces that people stand at, sit on, lean on or reach into: published
# furniture and shop-fitting sizes (UK worktop 0.90 m, BS EN 1116; cafe table 0.72-0.76 m; chair seat 0.43-0.47 m;
# multideck chiller 1.9-2.1 m; serve-over counter 1.1-1.35 m high, 0.8-1.1 m deep; door 1.98-2.04 m, BS 4787).
# 'top': the top's height off the floor; 'high': top to bottom; 'wide' along its face; 'deep' front to back.
THINGS = {
    'back counter': {'top': (0.86, 0.95), 'deep': (0.55, 0.75)},
    'display counter': {'top': (1.00, 1.40), 'deep': (0.70, 1.10)},
    'cafe table': {'top': (0.71, 0.77), 'wide': (0.55, 0.95)},
    'cafe chair': {'top': (0.76, 0.95)},
    'chiller': {'high': (1.85, 2.15), 'deep': (0.60, 0.90)},
    'holding oven': {'high': (0.45, 0.80), 'wide': (0.55, 1.10), 'deep': (0.45, 0.70)},
    'coffee machine': {'high': (0.45, 0.75), 'wide': (0.45, 0.95), 'deep': (0.45, 0.65)},
    'till': {'high': (0.20, 0.45)},
    'door': {'high': (1.98, 2.20), 'wide': (0.70, 1.00)},
    'double doors': {'high': (1.98, 3.00), 'wide': (1.40, 2.00)},
    'cell door': {'high': (1.95, 2.10), 'wide': (0.70, 0.95)},
    'bookcase': {'high': (1.80, 2.40)},
    'cot along wall': {'top': (0.35, 0.55)},
    'prison bed': {'top': (0.40, 0.55)},
    'pool table': {'top': (0.74, 0.82)},
    'witness box': {'high': (1.00, 1.25)},
    'skip': {'high': (0.90, 1.70)},
    'heras fence': {'high': (1.95, 2.10)},
    'fireplace': {'high': (1.05, 1.80)},
    'basin': {'top': (0.78, 0.92)},
    'moulded seat': {'top': (0.40, 0.50)},
    'plan room': {'high': (2.30, 3.60)},
    'room': {'high': (2.30, 3.60)},
}


def _sized(it):
    """A plan item's measured sizes (metres) from its own plan line: top, high, wide, deep (None where it gives none)."""
    import places
    r = it['raw']
    try:
        x0, x1 = places._range(r['x']) if 'x' in r else (None, None)
        z0, z1 = places._range(r['z']) if 'z' in r else (None, None)
        d0, d1 = places._range(r['depth']) if 'depth' in r and 'to' in str(r['depth']) else (None, None)
    except Exception:
        return {}
    across, along = (x1 - x0 if x0 is not None else None), (d1 - d0 if d0 is not None else None)
    if str(r.get('face', '')).endswith('x'):                # facing across the room: its width runs with the depth
        across, along = along, across
    return {'top': z1, 'high': None if z0 is None else z1 - z0, 'wide': across, 'deep': along, 'floor': z0}


def things(film):
    """Lines: every piece of this film's sets the real-size table knows, its plan size beside the real one."""
    import places
    D = places.parse(open(places.places_file(film), encoding='utf-8').read())
    out, seen = [], set()
    for vn, v in D['views'].items():
        for it in v['items']:
            k = it['kind']
            key = (it.get('name'), k)
            if k not in THINGS or key in seen:
                continue
            seen.add(key)
            m = _sized(it)
            for what, (lo, hi) in THINGS[k].items():
                val = m.get(what)
                if val is None:
                    continue
                if what == 'top' and m.get('floor') not in (None, 0.0):
                    val, note = m['high'], ' (its foot is not at 0 in this view: measured top to foot)'
                else:
                    note = ''
                ok = lo - 0.005 <= val <= hi + 0.005
                out.append(dict(film=film, view=vn, kind=k, name=it.get('name') or k, what=what, size=val, lo=lo,
                                hi=hi, ok=ok, note=note))
    return out


def main(argv):
    if not argv:
        print(__doc__)
        return 0
    import glob
    films = argv if argv[0] != 'all' else sorted(os.path.basename(p)[:-11] for p in
                                                  glob.glob(os.path.join(HERE, '..', 'story', '*-places.txt')))
    for f in films:
        rows = things(f)
        bad = [r for r in rows if not r['ok']]
        print(f'{f}: {len(rows)} sizes of {len({(r["name"], r["kind"]) for r in rows})} pieces against the real ones; '
              f'{len(bad)} outside')
        for r in bad:
            print(f'  {r["kind"]:16s} {r["name"][:44]:44s} {r["what"]:5s} {r["size"]:.2f} m  '
                  f'(real {r["lo"]:.2f}-{r["hi"]:.2f}){r["note"]}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
