"""Face-part range test (acting learning job, step 3): how far each face part moves on screen, close and wide.

Draws one cast head front-on at a known size on the 1080 x 1920 frame, once at rest and once with one setting
changed, and measures how far the changed part moved (the largest distance any changed ink moved, read from the
two pictures). MIN_PX (movesize): 10 px on the frame is the least a viewer sees on a phone (about 5 phone dots).

    python3 notes/learn/acting-library/facerange.py FILM WHO OUT_DIR
"""
import os
import sys

import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, 'source'))
import body as B            # noqa: E402
import views as V           # noqa: E402
import house_look as HL     # noqa: E402

BG = (236, 236, 236)


def draw(sp, s, size=(420, 520)):
    img = B.canvas(BG)
    img = img.crop((0, 0) + size) if img.size != size else img
    cam = B.Cam(1.0, size[0] / 2, size[1] / 2)
    p = B.Pen(img, B.Local(cam, size[0] / 2, size[1] * 0.62, s))
    V.head_view(img, p, sp, 0.0, 'front', 0.0, -150.0)
    return img


def face_px(img):
    a = np.asarray(img.convert("RGB")).astype(int)
    m = (np.abs(a - np.array(BG)).sum(2) > 30)
    ys, xs = np.nonzero(m)
    return ys.min(), ys.max(), xs.min(), xs.max()


def moved(a, b):
    """The most any ink moved between two pictures: dark pixels of b not near dark pixels of a (distance transform)."""
    from scipy import ndimage
    da = np.asarray(a.convert("L")) < 120
    db = np.asarray(b.convert("L")) < 120
    if not db.any() or not da.any():
        return 0.0
    dist_a = ndimage.distance_transform_edt(~da)
    dist_b = ndimage.distance_transform_edt(~db)
    return float(max(dist_a[db].max(), dist_b[da].max()))


FACE_UNITS = 172.0 * 1.15          # faces.H x people_parts.HEAD_K: the face's height at scale 1
MIN_PX = 10.0                      # movesize.MIN_PX
SIZES = {'close': 480.0, 'medium': 240.0, 'wide': 100.0}   # face height on the 1920 frame (Huwbris wide two-shot ~100)
TESTS = [('brows up', dict(brow_up=0.02)), ('brows up', dict(brow_up=0.05)), ('brows up', dict(brow_up=0.09)),
         ('one brow up', dict(brow_up=(0.0, 0.09))),
         ('cross brows', dict(frown=0.05)), ('cross brows', dict(frown=0.11)), ('cross brows', dict(frown=0.14)),
         ('worried brows', dict(frown=-0.025)), ('worried brows', dict(frown=-0.06)),
         ('top lids down', dict(lid4=0.2)), ('top lids down', dict(lid4=0.34)), ('top lids down', dict(lid4=0.5)),
         ('eyes wide', dict(wide=0.5)), ('eyes wide', dict(wide=1.0)),
         ('squint', dict(squint=0.35)), ('squint', dict(squint=0.55)),
         ('corners up', dict(corners=0.4)), ('corners up', dict(corners=1.0)),
         ('corners down', dict(corners=-0.6)), ('corners down', dict(corners=-1.0)),
         ('smirk', dict(smirk=0.5)), ('smirk', dict(smirk=0.8)),
         ('old smile', dict(smile=0.45)), ('old smile', dict(smile=-0.18)),
         ('eyes look aside', dict(look=0.5))]
REST = dict(brow_up=0.0, frown=0.0, lid4=0.08, wide=0.0, squint=0.0, corners=0.0, smirk=0.0, smile=0.0, look=0.0,
            gaze_dy=0.0, blink=False)


def head_at(sp, face_h, extra=None):
    img = B.canvas(BG)
    s = face_h / FACE_UNITS
    cam = B.Cam(1.0, 540, 960)
    p = B.Pen(img, B.Local(cam, 540, 960 + 150 * s * 0.6, s))
    V.head_view(img, p, {**sp, **REST, **(extra or {})}, 0.0, 'front', 0.0, -150.0)
    return img.convert('RGB')


def run(sp):
    rows = []
    for size, fh in SIZES.items():
        rest = head_at(sp, fh)
        for name, d in TESTS:
            rows.append((size, name, d, moved(rest, head_at(sp, fh, d))))
    return rows


SHEET = [('rest', {}), ('brows up', dict(brow_up=0.05)), ('cross', dict(frown=0.11)), ('worried', dict(frown=-0.06)),
         ('lids down', dict(lid4=0.5)), ('eyes wide', dict(wide=1.0)), ('squint', dict(squint=0.55)),
         ('corners up', dict(corners=1.0)), ('corners down', dict(corners=-1.0)), ('smirk', dict(smirk=0.8))]


def sheet(people, out, phone=0.44):
    """Each person, each size: the face at rest, then each part at its 'clear' setting, as a phone shows it
    (the 1920 frame at about 844 points tall: x0.44), labelled."""
    from PIL import ImageDraw
    tiles = []
    for who, sp in people:
        for size in ('close', 'medium', 'wide'):
            fh = SIZES[size]
            row = []
            for name, d in SHEET:
                im = head_at(sp, fh, d)
                box = face_px(im)                  # measured on the clean drawing

                y0, y1, x0, x1 = box
                pad = int(fh * 0.15)
                c = im.crop((x0 - pad, y0 - pad, x1 + pad, y1 + pad))
                c = c.resize((max(1, int(c.width * phone)), max(1, int(c.height * phone))), Image.LANCZOS)
                row.append((name, c))
            tiles.append((f'{who} {size}', row))
    cw = max(c.width for _, r in tiles for _, c in r) + 8
    rh = [max(c.height for _, c in r) + 22 for _, r in tiles]
    W = 110 + cw * len(SHEET)
    img = Image.new('RGB', (W, sum(rh) + 10), (255, 255, 255))
    dr = ImageDraw.Draw(img)
    y = 5
    for (label, row), h in zip(tiles, rh):
        dr.text((4, y + h // 2), label, fill=(0, 0, 0))
        for i, (name, c) in enumerate(row):
            x = 110 + i * cw
            img.paste(c, (x, y + 16))
            dr.text((x, y + 2), name, fill=(0, 0, 0))
        y += h
    img = HL.for_sam(img).convert("RGB")      # rule S7: the paper look on the whole sheet as shown (on each
    img.save(out)                              # frame it was softened below the send check by the phone shrink)
    return out
