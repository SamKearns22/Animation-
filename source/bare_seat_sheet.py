#!/usr/bin/env python3
"""MAP  bare_seat_sheet: the bare seated male lower body kit, five sides (Sam, 2 Dec 2026: "just draw a model male
lower body part sat down that you can use for any conceivable male character ... and then we can put it onto that
character and paint it the colours of its clothes"; notes/bare-seated-body-job.md).

The kit itself is solid_seat with the spec's bare_seat=True (and seat_solid='legs'): the measured body on the sitting
kit's 'upright' joints, knees straight forward and together, the seat under the thighs where they rest, two round
buttocks resting on it, a clean round waist top (cut_top, or KIT_WAIST above the hips), one outline, one tone per leg.
Colours: the spec's trousers (waist to ankle) and shoe (below); bare() paints both the skin.

  kit_sp(base, **kw) ..... any male spec as the bare kit (default: Huw from Disgraced, the build DWP'd wears)
  bare(sp) ............... the same, painted skin (no clothes)
  tile(sp, yaw, ...) ..... one view at full frame (1080 x 1920) with a plain seat cushion, the body's own checks run
  sheet(sp, out, ...) .... five sides (front, three-quarter, side, back three-quarter, back), labelled, + the checks
  phone_and_close(...) ... the sheet for Sam: the five sides at phone size over the same five close up
  dwpd(out) .............. the kit on DWP'd's screen (the claimant chair, hands in its lap), five sides, waist_gap

    python3 source/bare_seat_sheet.py OUT.png [bare|clothes|dwpd]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import solid_seat as SO     # noqa: E402

YAWS = ((0, 'front'), (35, 'three-quarter'), (90, 'side'), (145, 'back three-quarter'), (180, 'back'))
BG = (238, 234, 228, 255)
SEAT_COL, SEAT_TOP, INK = (150, 154, 162), (178, 182, 190), (24, 20, 22)
CUSHION = 40                # the plain seat's thickness (person units, 6 cm)
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
_K = {}


def _kit():
    if not _K:
        import castsheet as CS
        _, PP = CS._setup('brexit-is-done', None)
        _K.update(B=PP.B, V=PP.V)
    return _K['B'], _K['V']


def kit_sp(base=None, **kw):
    """Any male spec worn as the bare seated kit (its own trousers and shoe colours)."""
    import people
    sp = dict(base or people.load('disgraced')['huw'])
    sp.update(seat_solid='legs', seat_r7=True, bare_seat=True)
    sp.setdefault('trousers', sp['skin'])
    sp.update(kw)
    return sp


def bare(sp):
    return dict(sp, trousers=sp['skin'], shoe=sp['skin'])


def joints(sp, pose='upright'):
    import sitting as S
    j = S.pose(dict(sp), pose)
    return SO.kit_joints(j, sp) if sp.get('bare_seat') else j


def _seat_polys(j, yaw, p):
    """The plain cushion under the kit (its box and its top), in picture dots."""
    B, V = _kit()
    from scipy.spatial import ConvexHull
    seat, y0, a = j['seat'], SO._seat_y(j), math.radians(yaw)

    def P(x, y, z):
        d = -x * math.sin(a) + z * math.cos(a)
        u, v = p.cam.P(x * math.cos(a) + z * math.sin(a), y + V._E[0] * d)
        return u / B.SS, v / B.SS
    w, r, f = seat.width, seat.rear, seat.front
    q = np.array([P(x, y, z) for x in (-w, w) for z in (r, f) for y in (y0, y0 + CUSHION)])
    box = [tuple(v) for v in q[ConvexHull(q).vertices]]
    top = [P(x, y0, z) for x, z in ((-w, r), (w, r), (w, f), (-w, f))]
    return box, top


def tile(sp, yaw, zoom=2.0, seat=True, pose='upright'):
    """One view, full frame. Returns (picture, the body's faults: bare_faults + stray ink inside it)."""
    B, V = _kit()
    from scipy import ndimage
    img = Image.new('RGBA', (1080, 1920), BG)
    j = joints(sp, pose)
    s = 0.5 * sp.get('height', 1.75) / 1.75
    oy = 840 - 928 * s
    mid = 0.5 * (j['footL'][2] + j['footR'][2]) * 0.5 * math.sin(math.radians(yaw))   # the body's middle, turned
    p = B.Pen(img, B.Local(B.Cam(zoom, 540, oy + s * 560), 540 - s * mid, oy, s))
    lw = max(2, int(1.3 * zoom))
    if seat:
        box, top = _seat_polys(j, yaw, p)
        d = ImageDraw.Draw(img)
        d.polygon(box, fill=SEAT_COL, outline=INK, width=lw)
        d.polygon(top, fill=SEAT_TOP, outline=INK, width=lw)
    base = img.copy()
    SO.draw(p, j, yaw, sp)
    L = dict(SO.LAST)
    body = img.convert('RGB')
    if seat and abs(yaw) > 90:      # from behind, the cushion is in front of what hangs past its front edge
        cover = Image.new('L', img.size, 0)
        ImageDraw.Draw(cover).polygon(box, fill=255)
        cm = (np.array(cover) > 0) & (~L['shown'] | (L['zk'] > j['seat'].front))
        a, b = np.array(img), np.array(base)
        a[cm] = b[cm]
        img = Image.fromarray(a)
    # the checks read the body as drawn, before the cushion is laid over it
    SO.LAST.clear()
    SO.LAST.update(L)
    faults = SO.bare_faults(body, sp, j, yaw)
    inner = ndimage.binary_erosion(L['shown'], iterations=6)
    ends = SO.stray_ink(body, sp, where=inner)
    if ends:
        faults.append('stray ink: %d loose line ends' % len(ends))
    return img.convert('RGB'), faults


def _fit(pics, pad=40):
    """One crop box holding everything drawn in every view (the same box for all five, so they compare)."""
    box = None
    for t in pics:
        a = np.asarray(t).astype(int)
        drawn = np.abs(a - np.array(BG[:3])).sum(-1) > 12
        ys, xs = np.where(drawn)
        b = (xs.min(), ys.min(), xs.max(), ys.max())
        box = b if box is None else (min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3]))
    return (max(0, box[0] - pad), max(0, box[1] - pad - 50), min(1080, box[2] + pad), min(1920, box[3] + pad))


def sheet(sp, out=None, zoom=2.0, crop=None, label=True):
    tiles, found = [], {}
    f = ImageFont.truetype(FONT, int(15 * zoom)) if label else None
    made = [tile(sp, yaw, zoom) for yaw, _ in YAWS]
    crop = crop or _fit([m[0] for m in made])
    for (yaw, name), (t, faults) in zip(YAWS, made):
        t = t.crop(crop)
        if label:
            ImageDraw.Draw(t).text((20, 14), name, fill=(60, 60, 60), font=f)
        tiles.append(t)
        found[name] = faults
    page = Image.new('RGB', (sum(t.width for t in tiles), tiles[0].height), 'white')
    x = 0
    for t in tiles:
        page.paste(t, (x, 0))
        x += t.width
    if out:
        page.save(out)
    return page, found


def phone_and_close(sp, out, title):
    """Sam's sheet: the five sides as a phone shows them (small), then each close up."""
    small, f1 = sheet(sp, zoom=2.0)
    close, f2 = sheet(sp, zoom=4.0)
    small = small.resize((small.width // 2, small.height // 2), Image.LANCZOS)
    W = max(small.width, close.width)
    page = Image.new('RGB', (W, 90 + small.height + 30 + close.height), 'white')
    d = ImageDraw.Draw(page)
    d.text((24, 24), title, fill=(30, 30, 30), font=ImageFont.truetype(FONT, 40))
    page.paste(small, ((W - small.width) // 2, 90))
    page.paste(close, ((W - close.width) // 2, 120 + small.height))
    page.save(out)
    return {k: f1[k] + [v for v in f2[k] if v not in f1[k]] for k in f1}


def dwpd(out, k=0.62):
    """The kit on DWP'd (the error screen sat on the claimant chair, hands in its lap): the same five sides, one row,
    at the cast sheet's scale; each view's waist_gap (the waist meeting the lid's bottom edge)."""
    import dwp_screen as D
    page = Image.new('RGB', (700 * len(YAWS), 800), (238, 234, 226))
    found = {}
    for i, (yaw, name) in enumerate(YAWS):
        img = Image.new('RGBA', (700, 800), (238, 234, 226, 255))
        D.Rig(yaw, 0, 'lap', seated=True).draw(img, D.Cam(350, 420, k))
        page.paste(img.convert('RGB'), (700 * i, 0))
        found[name] = D.waist_gap(yaw, k=k)[2] + D.waist_gap(yaw, k=1.2)[2]
    page.save(out, quality=92)
    return found


if __name__ == '__main__':
    out = sys.argv[1]
    look = sys.argv[2] if len(sys.argv) > 2 else 'bare'
    if look == 'dwpd':
        for k, v in dwpd(out).items():
            print(k, v or 'passes')
        print(out)
        sys.exit()
    sp = kit_sp()
    if look == 'bare':
        sp = bare(sp)
    found = phone_and_close(sp, out, 'Seated male lower body, %s: five sides (small as on a phone; then close up)' % look)
    for k, v in found.items():
        print(k, v or 'passes')
    print(out)
