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



# ---------------------------------------------------------------------------------------------- the cut's four points
def _rows(m, y0, y1):
    """Grid rows between face heights y0 and y1 (bridge 0, chin 1)."""
    return m[int((y0 - GY[0]) * PX):int((y1 - GY[0]) * PX)]


def _lines_angle(img, m):
    """Which way the lines run inside mask m (a picture's strands, or a photo's hair texture): degrees from straight
    up, + leaning to our right as they rise (the structure tensor: lines lie across the strongest gradient)."""
    g = cv2.GaussianBlur(cv2.cvtColor(np.ascontiguousarray(img), cv2.COLOR_RGB2GRAY).astype(np.float32), (0, 0), 1.2)
    gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1)
    jxx, jyy, jxy = (gx * gx)[m].sum(), (gy * gy)[m].sum(), (gx * gy)[m].sum()
    th = 0.5 * math.atan2(2 * jxy, jxx - jyy)            # the gradient's main way (from screen x)
    la = math.degrees(th) + 90.0                          # the lines: across it
    la = (la + 90) % 180 - 90                             # from screen x, -90..90 (screen y points down)
    return float(-(90 - abs(la)) * np.sign(la) if la else 90.0)


def front_measures(hair, skin, img):
    """His cut's points read off a front view on the grid (a photo or the drawing), face units (bridge 0, chin 1):
    low_w: the head's widest (hair and skin) from the temples down to the eyes (a round cap full at the sides is
    widest here); part_step: how far the crest just past the parting stands above the hair beyond it (his right);
    peak_x: where the top is highest (+: his left); temple_gap: how much lower the hair comes over his left temple
    than his right (the wave covers one, the other is bare); lines: the strands' lean on the top, degrees from
    straight up (+: across to his left)."""
    xs = (np.arange(GW) / PX) + GX[0]
    width = lambda y: (lambda r: float(np.ptp(xs[r])) if r.any() else 0.0)(_rows(hair | skin, y - 0.02, y + 0.02).any(0))   # noqa: E731
    cols = hair.any(0)
    topy = np.where(cols, hair.argmax(0), GH) / PX + GY[0]
    at = lambda x: float(topy[int((x - GX[0]) * PX)])    # noqa: E731
    ks = skin.any(0)
    ky = np.where(ks, skin.argmax(0), GH) / PX + GY[0]
    line = lambda x: float(np.median(ky[int((x - 0.04 - GX[0]) * PX):int((x + 0.04 - GX[0]) * PX)]))   # noqa: E731
    forehead = line(0.0)
    ok = cols & (topy < forehead)
    peak_x = float(xs[ok][np.argmin(topy[ok])]) if ok.any() else float('nan')
    beyond = float(np.median([at(x) for x in np.arange(-0.6, -0.44, 0.02)]))
    crest = float(min(at(x) for x in np.arange(-0.36, -0.04, 0.02)))
    reg = np.zeros_like(hair)
    reg[int((forehead - 0.32 - GY[0]) * PX):int((forehead - 0.04 - GY[0]) * PX), int((-0.1 - GX[0]) * PX):int((0.4 - GX[0]) * PX)] = True
    reg &= cv2.erode(hair.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    bey = np.zeros_like(hair)                             # beyond the parting (his right): the hair falls away
    bey[int((forehead - 0.3 - GY[0]) * PX):int((forehead + 0.1 - GY[0]) * PX), int((-0.66 - GX[0]) * PX):int((-0.4 - GX[0]) * PX)] = True
    bey &= cv2.erode(hair.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
    return dict(low_w=round(max(width(y) for y in np.arange(-0.35, 0.01, 0.03)), 3),
                lines_beyond=round(_lines_angle(img, bey), 1) if bey.sum() > 200 else float('nan'),
                part_step=round(beyond - crest, 3), peak_x=round(peak_x, 3),
                temple_gap=round(line(0.5) - line(-0.5), 3),
                lines=round(_lines_angle(img, reg), 1) if reg.sum() > 200 else float('nan'))


def _view(sp, yaw):
    """A drawn view's hair (mask), its parting's dark line, and a face height in pixels."""
    import hair3d
    a = _render(sp, yaw)
    hc = np.array(sp['hair_c'])
    hm = hair3d._hair_px(a.astype(int), hc)
    hm = cv2.morphologyEx(hm.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)) > 0
    dark = np.zeros(a.shape[:2], bool)
    for k in (0.5, 0.42):
        dark |= np.abs(a.astype(int) - (hc * k).astype(int)).sum(2) < 18
    dark &= cv2.erode(hm.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0   # inside the hair (the glasses' frames
    sc = 2.6 * sp['height'] / 1.75 * 928 * 0.155           # (about a face height in pixels at this size)
    top = int(np.nonzero(hm.any(1))[0].min())             # and only over the top: v5's side hair covered the
    dark[int(top + 0.4 * sc):] = False                    # glasses' arms, the same grey, and passed on them
    return a, hm, dark, sc


def side_measures(sp):
    """From the side and behind, face heights: lines: the strands' angle from level over the side of the top (they
    run back); front_tall: how much higher the hair stands over the front quarter than the back quarter (side view);
    parting: the longest dark parting line in the three-quarter view on its side; back_low: from behind, how much
    wider the hair is low (by the ears) than over the top (+: a round cap full low; his is a wedge)."""
    out = {}
    a, hm, _, sc = _view(sp, 90)
    cols = np.nonzero(hm.any(0))[0]
    x0, x1 = cols.min(), cols.max()
    topy = np.where(hm.any(0), hm.argmax(0), a.shape[0])
    q = (x1 - x0) // 4
    out['front_tall'] = round(float(np.median(topy[x0:x0 + q]) - np.median(topy[x1 - q:x1])) / sc, 3)
    reg = cv2.erode(hm.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
    reg[int(np.median(topy[x0:x1]) + 0.35 * sc):] = False
    out['lines'] = round(90 - abs(_lines_angle(a, reg)), 1)
    for yaw, key in ((45, 'parting'), (0, 'parting_front')):   # seen at phone size (a face 60 pixels high): how
        a, hm, _, sc = _view(sp, yaw)                     # much dark line over the top of the hair still shows (v5
        f = PHONE_FACE / sc                               # drew a thin parting line that vanished at that size)
        small = cv2.resize(a, None, fx=f, fy=f, interpolation=cv2.INTER_AREA).astype(float).mean(2)
        hs = cv2.resize(hm.astype(np.uint8), None, fx=f, fy=f, interpolation=cv2.INTER_AREA) > 0
        hs = cv2.erode(hs.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        hs[int(np.nonzero(hs.any(1))[0].min() + 0.4 * PHONE_FACE):] = False
        out[key] = round(float(((small < 0.75 * np.median(small[hs])) & hs).sum()) / PHONE_FACE, 3)
    import hair3d                                         # the hair's own thickness off the skull over the sides and
    got = []                                              # back, below the temples (a round cap: full there)
    keep = hair3d.Solid

    class Seen(keep):
        def __init__(self, *a, **k):
            super().__init__(*a, **k)
            got.append(self)
    hair3d.Solid = Seen
    try:
        _render(sp, 90)
    finally:
        hair3d.Solid = keep
    S = got[-1]
    m = S.inside & (np.abs(S.psi)[None, :] > 75) & (S.vs[:, None] > 0.0)
    out['side_thick'] = round(float(np.percentile(S.t[m], 90)), 3) if m.any() else 0.0
    return out


PHONE_FACE = 60
LIMITS = dict(low_w=0.04, parting=0.08, part_step=0.05, lines=30, side_lines=35, peak_x=0.3, temple_gap=0.1,
              front_tall=0.08, side_thick=0.04)


def cut_points(sp, film='huang', renders=None):
    """Note 20's four points (Sam on cast v5: "a little old lady's haircut", no parting, no swept-back look), each
    PASS or FAULT, the drawing measured against his front photo on the same grid where the photo can say:
    (a) tight sides: no wider from the temples to the eyes than the photo (+ low_w), the hair thin off the skull over
        the sides and back below the temples (side_thick, read on the solid);
    (b) the parting shows: its dark line still shows at phone size in the three-quarter view (v5 drew a thin parting
        line that vanished at that size) and the crest past it stands over the hair beyond (part_step);
    (c) the lines follow the sweep: on the front within `lines` degrees of the photo's lean; from the side, run back;
    (d) a wedge: taller over the front than the back (front_tall), highest near the photo's place (peak_x), the wave
        lower over his left temple than his right (temple_gap)."""
    path = PHOTOS[film][0][0]
    if path not in _PHOTO_CACHE:
        _PHOTO_CACHE[path] = photo_hair(os.path.join(ROOT, path))
    ph, pk, _, pimg = _PHOTO_CACHE[path]
    renders = renders if renders is not None else {}
    if 0 not in renders:
        renders[0] = cartoon_hair(sp, 0)
    ch, ck, _, cimg = renders[0]
    P, C = front_measures(ph, pk, pimg), front_measures(ch, ck, cimg)
    S = side_measures(sp)
    L = LIMITS
    pts = {
        'a tight sides': (C['low_w'] <= P['low_w'] + L['low_w'] and S['side_thick'] <= L['side_thick'],
                          f"widest from temples to eyes {C['low_w']} (photo {P['low_w']}, at most +{L['low_w']}); "
                          f"the hair's thickness over the sides and back {S['side_thick']} (at most {L['side_thick']})"),
        'b the parting shows': (S['parting'] >= L['parting'] and C['part_step'] >= L['part_step'],
                                f"its dark line at phone size in the three-quarter view {S['parting']} of a face (at "
                                f"least {L['parting']}; from the front {S['parting_front']}); the crest past it over "
                                f"the hair beyond {C['part_step']} (photo {P['part_step']}, at least {L['part_step']})"),
        'c lines follow the sweep': (abs(C['lines'] - P['lines']) <= L['lines'] and abs(S['lines']) <= L['side_lines'],
                                     f"front lines lean {C['lines']} degrees (photo {P['lines']}, within "
                                     f"{L['lines']}); side lines {S['lines']} from level (at most {L['side_lines']})"),
        'd a wedge': (S['front_tall'] >= L['front_tall'] and abs(C['peak_x'] - P['peak_x']) <= L['peak_x']
                      and C['temple_gap'] >= L['temple_gap'],
                      f"front taller than back by {S['front_tall']} (at least {L['front_tall']}); highest at "
                      f"{C['peak_x']} (photo {P['peak_x']}, within {L['peak_x']}); his left temple's hair lower by "
                      f"{C['temple_gap']} (photo {P['temple_gap']}, at least {L['temple_gap']})"),
    }
    return pts, dict(photo=P, drawing=C, side=S)


# (chat 5, Sam's note 25 on the three versions: "there are parts of the head where the hair doesn't cover") nothing
# looked at the sides: the outline and the cut's points are read off the front, and the side and back views' skin
# between the hairline and the ear passed. His photos (all four) show hair down to the top of each ear, a short
# sideburn in front of it to about the ear's middle, and behind it down past the ear's middle. Points on the skull
# (degrees round the head, 90 the ear; face heights down, the ear 0.28 to 0.56): each must be drawn as hair in every
# view that faces it.
EAR_HAIR = {'over the ear': (91, 0.235), 'in front of the ear': (74, 0.33), 'above the front of the ear': (80, 0.25),
            'behind the ear': (109, 0.38), 'beside the ear from behind': (125, 0.46)}
BARE_YAWS = (0, 45, 90, 135, 180, -45, -90, -135)


def bare_patches(sp, yaws=BARE_YAWS, ear=None):
    """Skin where his photos have hair (EAR_HAIR), as a viewer sees each drawn view: [(yaw, side, place)] for every
    point that faces the camera and shows mostly skin round it (a patch a twentieth of a face across). `ear`: the
    places to test (None: Huang's EAR_HAIR; {} for anyone else: only skin past the hair's edge is looked for)."""
    import hair3d
    keep = hair3d.seen_mask
    seen = []

    def spy(img_size, cam, f, cut, hp):
        seen.append((cam, f))
        return keep(img_size, cam, f, cut, hp)
    hc, skin = np.array(sp['hair_c']), np.array(sp['skin'])
    out = []
    hair3d.seen_mask = spy
    try:
        for yaw in yaws:
            seen.clear()
            a = _render(sp, yaw)
            if not seen:
                continue
            cam, f = seen[-1]
            sk = np.abs(a.astype(int) - skin).sum(2) < 30
            hr = hair3d._hair_px(a.astype(int), hc)
            sc = 2.6 * sp['height'] / 1.75 * 928 * 0.155
            r = max(2, int(0.025 * sc))
            _, zf = f.ring(0.0, 0.3)
            _, zb = f.ring(180.0, 0.3)
            z0 = (float(zf) + float(zb)) / 2
            bg = (np.abs(a.astype(int) - np.array([232, 228, 222])).sum(2) < 12).astype(np.uint8)
            _, ey, _ = hair3d._screen(cam, f, np.array([[0.0, 0.22, 0.0]]))   # (Sam's second look, note 26: two
            edge = sk & (cv2.dilate(bg, np.ones((9, 9), np.uint8)) > 0)        # bald bits at the temples from the
            edge[int(ey[0]):] = False                     # front, the head's skin past the hair's edge against the
            ps, vs = np.meshgrid(np.arange(-180, 180, 3.0), np.arange(f.v0, 0.23, 0.02))
            RX, RZ = [], []
            for v in vs[:, 0]:
                x, z = f.ring(ps[0], v)
                RX.append(x), RZ.append(z)
            P = np.stack([np.concatenate(RX), vs.ravel(), np.concatenate(RZ)], -1)
            px, py, _ = hair3d._screen(cam, f, P)
            ey_, ex_ = np.nonzero(edge)                   # each edge pixel's nearest place on the skull: the face
            if len(ex_):                                  # (|angle| under 55: the forehead, the brow's profile,
                d = (ex_[:, None] - px[None, :]) ** 2 + (ey_[:, None] - py[None, :]) ** 2   # his bare temple
                face = np.abs(ps.ravel())[np.argmin(d, 1)] < 55   # corner) is rightly skin
                edge[ey_[face], ex_[face]] = False
            n, _, st, _ = cv2.connectedComponentsWithStats(edge.astype(np.uint8), 8)   # background: above the
            for k in range(1, n):                         # ears, the head's outline is hair, never skin)
                if st[k, cv2.CC_STAT_AREA] >= 12:
                    out.append((yaw, 'our left' if st[k, 0] + st[k, 2] / 2 < a.shape[1] / 2 else 'our right',
                                f"skin past the hair's edge ({st[k, cv2.CC_STAT_AREA]} px)"))
            for place, (deg, v) in (EAR_HAIR if ear is None else ear).items():
                for sgn, side in ((-1, 'his right'), (1, 'his left')):
                    x, z = f.ring(sgn * deg, v)
                    x, z = float(x), float(z)
                    n = np.array([x, z - z0]) / max(1e-6, math.hypot(x, z - z0))
                    _, Z0 = f.view(x, z)
                    _, Z1 = f.view(x + 0.05 * n[0], z + 0.05 * n[1])
                    if Z1 - Z0 < 0.03:                    # turned more than 53 degrees away: side on,
                        continue                          # hidden by the ear, or (front) under the flat face
                    sx, sy, _ = hair3d._screen(cam, f, np.array([[x, v, z]]))
                    ix, iy = int(round(sx[0])), int(round(sy[0]))
                    box = (slice(iy - r, iy + r + 1), slice(ix - r, ix + r + 1))
                    nsk, nhr = int(sk[box].sum()), int(hr[box].sum())
                    if nsk > nhr:                         # (a person drawn flipped wears the cut
                        if hair3d._mirrored(cam, f):      # mirrored: the drawn side is his other one)
                            side = 'his left' if side == 'his right' else 'his right'
                        out.append((yaw, side, place))
    finally:
        hair3d.seen_mask = keep
    return out


def versions_sheet(out, cuts, film='huang', who='huang', yaws=(0, 45, 90, -45, 180)):
    """For Sam (chat 4: a cartoonist sketches a few versions pushing the traits by different amounts and picks the
    strongest): one row per cut, his front photo first, then the head from five sides, each whole frame given the
    paper look (rule S7) before it is cropped. cuts: [(cut name, label)]."""
    import people as PE
    import house_look
    from PIL import Image, ImageDraw, ImageFont
    font = lambda n: ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), n)   # noqa: E731
    sp0 = PE.install(dict(PE.load(film)))[who]
    T = 420
    ph = Image.open(os.path.join(ROOT, PHOTOS[film][0][0])).convert('RGB')
    ph = ph.crop((int(ph.width * 0.15), 0, int(ph.width * 0.8), int(ph.height * 0.42)))
    ph = ph.resize((int(ph.width * T / ph.height), T))
    rows = []
    for cut, label in cuts:
        sp = dict(sp0)
        sp['kit_house'] = dict(sp0['kit_house'], cut=cut)
        tiles = []
        for yaw in yaws:
            a = _render(sp, yaw, k=1.8)
            paper = house_look.for_sam(Image.fromarray(a))
            bg = np.abs(a.astype(int) - np.array([232, 228, 222])).sum(2) > 12
            ys, xs = np.nonzero(bg[:1300])
            top = ys.min()
            cx = int(np.median(xs[ys < top + 300]))
            r = 270
            tiles.append(paper.crop((cx - r, top - 25, cx + r, top - 25 + int(2.15 * r))).resize((int(2 * r * T / (2.15 * r)), T)))
        rows.append((label, tiles))
    gap = 12
    W = ph.width + gap + sum(t.width + gap for t in rows[0][1]) + gap
    H = 60 + len(rows) * (T + 50) + gap
    img = Image.new('RGB', (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    d.text((gap, 12), 'Pick one: his photo, then the cartoon from five sides', font=font(32), fill=(30, 30, 30))
    y = 60
    for label, tiles in rows:
        d.text((gap, y), label, font=font(30), fill=(30, 30, 30))
        img.paste(ph, (gap, y + 40))
        x = gap + ph.width + gap
        for t in tiles:
            img.paste(t, (x, y + 40))
            x += t.width + gap
        y += T + 50
    img.save(out, quality=88)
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
