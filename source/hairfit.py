#!/usr/bin/env python3
"""MAP  Hair fitted to the photos (Huang chat 3, Sam's note 14 on cast v4: "the hair could be truer"; rule 97's
solid haircuts). A solid cut's numbers were set by eye; here the person's hair is TRACED off each photo (the photo
segmenter's hair, likeness.segment) and the cartoon's hair is read off the drawing at the same turn, both laid in the
same face units by the same face finder (likeness.find_faces works on the cartoon too): the bridge of the nose at
(0, 0), the chin one unit below. So the two outlines can be laid over each other and measured, and a cut's numbers
moved until they match.

    PHOTOS[film]                       each photo and the drawn turn it is matched with (signed: - turned to our left)
    photo_hair(path)                   the photo's hair as a mask on the shared grid (and the face skin)
    cartoon_hair(sp, yaw)              the same for the drawing (yaw: the drawn turn; - mirrored)
    gaps(sp, film)                     per photo: overlap (IoU), outline gap (face units, top half), the hairline gap
    overlay(out, sp, film)             for looking: each photo beside its cartoon, both outlines on both, one size
    python3 source/hairfit.py FILM [OUT.jpg]   print the gaps, write the overlay

Map: the grid 30 | photos 55 | cartoon 85 | gaps 125 | overlay 185
"""
import math
import os
import sys

import numpy as np
import cv2

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

# ---------------------------------------------------------------------------------------------- the grid
PX = 160                          # grid pixels per face unit (bridge of the nose to the chin)
GX, GY = (-1.3, 1.3), (-1.75, 1.15)
GW, GH = int((GX[1] - GX[0]) * PX), int((GY[1] - GY[0]) * PX)

PHOTOS = {   # the photo, the drawn turn it is matched with (the film's three-quarter is drawn at 30 degrees, read
    #          by the face finder as 17: the photos' own 17-22). Left out: a photo whose head tips up or down far
    #          from the drawing's (Forbes, chin up 16 degrees against the drawing's level head: its hair reads low
    #          over the eyes and short at the crown; shown on the sheet, never fitted to)
    'huang': [('references/faces/huang/02-front-nvidia.jpg', 0),
              ('references/faces/huang/01-front-stanford2026.jpg', -45),
              ('references/faces/huang/03-threequarter-whitehouse2025.jpg', -45)],
}


SHOWN = {'huang': [('references/faces/huang/04-threequarter-forbes.jpg', 45)]}   # on Sam's sheet, not fitted


def _to_grid(P):
    """The affine taking picture pixels to the grid: the bridge (168) to (0, 0), the chin (152) one unit straight
    below it."""
    a, b = P[168, :2], P[152, :2]
    d = b - a
    k = PX / math.hypot(*d)
    ang = math.atan2(d[0], d[1])                    # the face's tilt
    c, s = math.cos(ang) * k, math.sin(ang) * k
    ox, oy = -GX[0] * PX, -GY[0] * PX
    M = np.array([[c, -s, 0.0], [s, c, 0.0]])
    M[:, 2] = [ox, oy] - M[:, :2] @ a
    return M


# ---------------------------------------------------------------------------------------------- photos
def photo_hair(path):
    """(hair mask, face-skin mask) on the grid, and the face finder's turn (signed: - nose to our left)."""
    import likeness as LK
    im, fc = LK.pick_face(path)
    crop, mask, (x0, y0, x1, y1) = LK.segment(im, fc)
    P = (fc['P'][:, :2] - [x0, y0]) * [512 / (x1 - x0), 512 / (y1 - y0)]
    top, chin = P[10], P[152]
    hair = LK._own_region(mask == 1, top, chin).astype(np.uint8) * 255
    skin = (mask == 3).astype(np.uint8) * 255
    M = _to_grid(np.c_[P, np.zeros(len(P))])
    warp = lambda m: cv2.warpAffine(m, M, (GW, GH), flags=cv2.INTER_LINEAR) > 127   # noqa: E731
    return warp(hair), warp(skin), _turn(fc['P']), cv2.warpAffine(np.asarray(crop), M, (GW, GH),
                                                                   borderValue=(255, 255, 255))


def _turn(P):
    import likeness as LK
    _, yaw = LK.frontal(P)
    nose = P[1, 0] - (P[33, 0] + P[263, 0]) / 2
    return yaw if nose >= 0 else -yaw


# ---------------------------------------------------------------------------------------------- cartoon
def _render(sp, yaw, k=2.6):
    import people_parts as PP
    from PIL import Image
    from satire_style import install_circle_hands
    B, V = PP.B, PP.V
    install_circle_hands(B)
    B.SS = 1
    s = k * sp['height'] / 1.75
    t = Image.new('RGBA', (1080, 1920), (232, 228, 222, 255))
    V.person(t, B.Cam(1.0, 540, 960), 540, 1500 - 928 * s * 0.25, s, dict(sp), 0.0, yaw)
    return np.asarray(t.convert('RGB'))


def cartoon_hair(sp, yaw, a=None, paper=None):
    """(hair mask, skin mask, the face finder's turn, the drawing on the grid) for the drawn person at `yaw`
    (paper: the same frame with the house look, shown instead; the masks read the clean frame)."""
    import likeness as LK
    import hair3d
    from PIL import Image
    a = _render(sp, yaw) if a is None else a
    p = os.path.join('/tmp', f'hairfit-{os.getpid()}.png')
    Image.fromarray(a).save(p)
    _, faces = LK.find_faces(p)
    os.remove(p)
    if not faces:
        raise SystemExit(f'hairfit: the face finder found no face on the drawing at {yaw} degrees')
    P = faces[0]['P']
    hc = np.array(sp['hair_c'])
    hair = hair3d._hair_px(a.astype(int), hc).astype(np.uint8) * 255
    hair = cv2.morphologyEx(hair, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))   # (across the light strands: near
    #                                                                             the paper's colour, never matched)
    n, lab, st, _ = cv2.connectedComponentsWithStats(hair, 8)
    if n > 1:
        hair = (lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))).astype(np.uint8) * 255
    cs, _ = cv2.findContours(hair, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    hair = cv2.drawContours(np.zeros_like(hair), cs, -1, 255, -1)
    skin = (np.abs(a.astype(int) - np.array(sp['skin'])).sum(2) < 30).astype(np.uint8) * 255
    M = _to_grid(P)
    warp = lambda m: cv2.warpAffine(m, M, (GW, GH), flags=cv2.INTER_LINEAR) > 127   # noqa: E731
    shown = a if paper is None else paper
    return warp(hair), warp(skin), _turn(P), cv2.warpAffine(shown, M, (GW, GH), borderValue=(232, 228, 222))


# ---------------------------------------------------------------------------------------------- gaps
def _rays(m, inner=False, angles=np.arange(-80, 81, 10)):
    """From the bridge, up and round (0 straight up, - our left): the outline's distance (face units) along each
    ray, or (inner) where the hair first starts going out (the hairline)."""
    oy, ox = -GY[0] * PX, -GX[0] * PX
    out = []
    for a in angles:
        r = np.arange(0, 2.0, 1 / PX)
        x = (ox + r * PX * math.sin(math.radians(a))).astype(int)
        y = (oy - r * PX * math.cos(math.radians(a))).astype(int)
        ok = (x >= 0) & (x < GW) & (y >= 0) & (y < GH)
        h = np.zeros(len(r), bool)
        h[ok] = m[y[ok], x[ok]]
        idx = np.nonzero(h)[0]
        out.append(float('nan') if not len(idx) else float(r[idx[0]] if inner else r[idx[-1]]))
    return np.array(out)


def compare(ph, ch):
    """Two hair masks on the grid: overlap, outline gap (mean, face units; + the cartoon's hair bigger), the
    hairline's gap, ray by ray."""
    iou = float((ph & ch).sum() / max(1, (ph | ch).sum()))
    po, co = _rays(ph), _rays(ch)
    pi, ci = _rays(ph, True, np.arange(-40, 41, 10)), _rays(ch, True, np.arange(-40, 41, 10))
    out = co - po
    line = ci - pi
    return dict(iou=iou, outline=float(np.nanmean(np.abs(out))), out_rays=out.round(3).tolist(),
                hairline=float(np.nanmean(np.abs(line))), line_rays=line.round(3).tolist())


_PHOTO_CACHE = {}


def gaps(sp, film='huang', renders=None):
    """Each photo against its drawn turn: {photo name: compare(...) with the turns read}."""
    res = {}
    renders = renders if renders is not None else {}
    for path, yaw in PHOTOS[film]:
        if path not in _PHOTO_CACHE:
            _PHOTO_CACHE[path] = photo_hair(os.path.join(ROOT, path))
        ph, _, pt, _ = _PHOTO_CACHE[path]
        if yaw not in renders:
            renders[yaw] = cartoon_hair(sp, yaw)
        ch, _, ct, _ = renders[yaw]
        g = compare(ph, ch)
        g.update(photo_turn=round(pt, 1), drawn_turn=round(ct, 1), yaw=yaw)
        res[os.path.basename(path)] = g
    return res


def score(g):
    """One number for a fit (lower is better): outline gap + hairline gap + what the overlap misses."""
    return float(np.mean([v['outline'] + 0.7 * v['hairline'] + 0.5 * (1 - v['iou']) for v in g.values()]))


# ---------------------------------------------------------------------------------------------- overlay
def overlay(out, sp, film='huang', renders=None, title=None, for_sam=False):
    """Each photo beside its cartoon at the same size (the bridge and chin laid on each other), the photo's hair
    outline in red and the cartoon's in blue drawn on both."""
    from PIL import Image, ImageDraw, ImageFont
    renders = renders if renders is not None else {}
    tiles = []
    for path, yaw in PHOTOS[film]:
        if path not in _PHOTO_CACHE:
            _PHOTO_CACHE[path] = photo_hair(os.path.join(ROOT, path))
        ph, _, _, pimg = _PHOTO_CACHE[path]
        if yaw not in renders:
            renders[yaw] = cartoon_hair(sp, yaw)
        ch, _, _, cimg = renders[yaw]
        pair = []
        for img in (pimg, cimg):
            a = np.ascontiguousarray(img.copy())
            for m, col in ((ph, (220, 30, 30)), (ch, (30, 80, 230))):
                cs, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
                cv2.drawContours(a, cs, -1, col, 2)
            pair.append(a)
        tiles.append(np.concatenate(pair, 1))
    W = max(t.shape[1] for t in tiles)
    img = Image.new('RGB', (W * 2 + 30, 60 + (len(tiles) + 1) // 2 * (GH + 20)), (255, 255, 255))
    for i, t in enumerate(tiles):
        img.paste(Image.fromarray(t), (10 + (i % 2) * (W + 10), 50 + (i // 2) * (GH + 20)))
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), 24)
    d.text((10, 12), title or 'His hair: each photo beside the cartoon. Red: the photo\'s hair; blue: the cartoon\'s',
           font=font, fill=(30, 30, 30))
    img.save(out, quality=90)
    return out


# ---------------------------------------------------------------------------------------------- for Sam
def cast_sheet(out, film='huang', who='huang', yaws=(0, 45, 90, 135, 180)):
    """For Sam (rule S7: the paper look on every whole frame, then cropped): row 1 each photo beside the cartoon at
    the same turn and size; row 2 the head close up from five sides; row 3 the full figure from the same sides."""
    import people as PE
    import people_parts as PP
    import house_look
    from PIL import Image, ImageDraw, ImageFont
    sp = PE.install(dict(PE.load(film)))[who]
    font = lambda n: ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), n)   # noqa: E731
    pairs = []
    for path, yaw in PHOTOS[film] + SHOWN.get(film, []):
        _, _, _, pimg = photo_hair(os.path.join(ROOT, path))
        a = _render(sp, yaw)
        paper = np.asarray(house_look.for_sam(Image.fromarray(a)))
        _, _, _, cimg = cartoon_hair(sp, yaw, a, paper)
        crop = lambda m: Image.fromarray(np.ascontiguousarray(m[int(0.05 * GH):int(0.95 * GH), int(0.12 * GW):int(0.88 * GW)]))   # noqa: E731
        pairs.append((crop(pimg), crop(cimg)))
    T = 330
    pairs = [tuple(im.resize((int(im.width * T / im.height), T)) for im in pr) for pr in pairs]
    close, full = [], []
    for yaw in yaws:
        a = _render(sp, yaw, k=1.8)                       # (bigger, the side view's nose ran off the frame)
        paper = house_look.for_sam(Image.fromarray(a))
        hc = np.array(sp['hair_c'])
        m = (np.abs(a.astype(int) - hc).sum(2) < 30) | (np.abs(a.astype(int) - (hc * 0.74).astype(int)).sum(2) < 24)
        ys, xs = np.nonzero(m)
        top = ys.min()
        r = int(max(xs.max() - xs.min(), 1) * 0.62)
        band = np.abs(a[top:top + int(2.1 * r)].astype(int) - np.array([232, 228, 222])).sum(2) > 12   # the whole
        bx = np.nonzero(band.any(0))[0]                   # head (the side view's face ran off a crop round the hair)
        cx = (bx.min() + bx.max()) // 2
        r = max(r, int((bx.max() - bx.min()) * 0.56))
        close.append(paper.crop((cx - r, top - int(0.15 * r), cx + r, top + int(2.15 * r))).resize((400, 456)))
        B, V = PP.B, PP.V
        t = Image.new('RGBA', (1080, 1920), (232, 228, 222, 255))
        s = 0.75 * sp['height'] / 1.75
        V.person(t, B.Cam(1.0, 540, 960), 540, 960 - 928 * s * 0.2, s, dict(sp), 0.0, yaw)
        b = np.asarray(t.convert('RGB')).astype(int)
        ys, xs = np.nonzero(np.abs(b - np.array([232, 228, 222])).sum(2) > 12)
        cy, h = (ys.min() + ys.max()) // 2, ys.max() - ys.min() + 60
        w = h * 400 // 760
        full.append(house_look.for_sam(t).crop((540 - w // 2, cy - h // 2, 540 + w // 2, cy + h // 2)).resize((400, 760)))
    gap = 12
    W1 = sum(p.width + q.width for p, q in pairs) + gap * (len(pairs) * 2)
    W2 = len(yaws) * (400 + gap)
    W = max(W1, W2) + gap
    img = Image.new('RGB', (W, 60 + T + 50 + 40 + 456 + gap + 760 + 40), (255, 255, 255))
    d = ImageDraw.Draw(img)
    d.text((gap, 14), f"{sp['name'].split(' (')[0].split(',')[0]}: each photo beside the cartoon at the same turn, then five sides",
           font=font(30), fill=(30, 30, 30))
    x = gap
    for p, q in pairs:
        img.paste(p, (x, 60))
        img.paste(q, (x + p.width + 2, 60))
        x += p.width + q.width + 2 * gap
    names = {0: 'front', 45: 'three-quarter', 90: 'side', 135: 'back three-quarter', 180: 'back'}
    y = 60 + T + 50
    for i, yaw in enumerate(yaws):
        xx = gap + i * (400 + gap)
        d.text((xx + 6, y), names.get(yaw, str(yaw)), font=font(26), fill=(30, 30, 30))
        img.paste(close[i], (xx, y + 40))
        img.paste(full[i], (xx, y + 40 + 456 + gap))
    img.save(out, quality=90)
    return out


if __name__ == '__main__':
    import people as PE
    film = sys.argv[1] if len(sys.argv) > 1 else 'huang'
    sp = PE.install(dict(PE.load(film)))[film]
    rs = {}
    g = gaps(sp, film, rs)
    for k, v in g.items():
        print(k, {q: v[q] for q in ('iou', 'outline', 'hairline', 'photo_turn', 'drawn_turn')})
        print('   outline by ray (-80..80, + cartoon bigger):', v['out_rays'])
        print('   hairline by ray (-40..40, + cartoon lower):', v['line_rays'])
    print('score', round(score(g), 4))
    if len(sys.argv) > 2:
        overlay(sys.argv[2], sp, film, rs)
