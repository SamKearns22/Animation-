#!/usr/bin/env python3
"""patriots5_eyecheck: do the Patriot's eyes read open and alive, as in Patriots 3? Measured on the DRAWN picture, not the
settings (Patriot 5 note 51, Sam, 30 Nov, animatic 9: "the wide-eye acting ... prevalent in Patriots 3, none of it was
implemented. The Patriot's eyes are dead and inexpressive"; note 49 given twice). Why 49's check missed it: kittest
patriot_eyes_open read the numbers (no lid, wide in range), while the drawn eye's dark iris filled the opening's whole
height, so no white ever showed above or below it whatever the numbers said.

Patriots 3's eye ("Jesus Christ, lads", 21.5-26.3 s; REF below, measured on its frame by ref()): a white eye, a small
black dot about a third of its height, white above and below the dot, and the dot darting to the eye's corners.

MAP
  measure_eye(rgb) ... one eye's crop: (white above the dot, white below, dot height), each a share of the eye's
                       height, and the dot's centre across the eye (-1 left corner .. 1 right)
  head(extra) ........ the Patriot's head drawn front-on, large, with these face settings (patriots5_cast)
  faults() ........... rest, stress, looking left and right against REF's floors
  ref() .............. re-measure REF on Patriots 3's frame
    python3 source/patriots5_eyecheck.py          prints PASS or each fault
    python3 source/patriots5_eyecheck.py ref      Patriots 3's numbers
"""
import os
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
P3_FILM = os.path.join(os.path.dirname(HERE), 'animations', 'the-patriots-3-vertical.mp4')
P3_AT, P3_CROP = 22.3, (420, 660, 660, 770)     # a frame of "Jesus Christ, lads" and the face's box in it
REF = dict(above=0.25, below=0.0, dot=0.69, reach=0.45)   # ref_many(): Patriots 3, median of 7 frames (chat 31): the
#   dot sits low, touching the lower line, white above it
KEY = (255, 0, 255)
FLOOR = dict(above=0.12, below=0.0, dot_most=0.85, reach=0.4, stress=1.15)   # about half Patriots 3's white above


def measure_eye(rgb, dot=None):
    """rgb: an array holding one eye. White: every channel over 215; the dot: `dot` (a mask of the dark part, from a
    second drawing with it in a key colour: the Patriot's) or every channel under 90 inside the white's outline
    (a film's frame: Patriots 3). The eye's opening is the white and the dark part together."""
    a = rgb.astype(int)
    white = a.min(axis=2) > 215
    if dot is not None:
        return _measure_keyed(white, dot)
    if white.sum() < 8:
        return None
    from scipy import ndimage
    lab, n = ndimage.label(ndimage.binary_closing(white, iterations=2))   # the eye: the biggest white patch
    if n > 1:
        big = 1 + int(np.argmax(ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))))
        white &= lab == big
    ys, xs = np.nonzero(white)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    dark = (a.max(axis=2) < 90)
    dark[:y0] = dark[y1 + 1:] = False
    dark[:, :x0] = dark[:, x1 + 1:] = False
    from scipy.spatial import ConvexHull
    from PIL import ImageDraw
    pts = np.c_[xs, ys][ConvexHull(np.c_[xs, ys]).vertices]   # the eye's shape (convex): its white and the dot in
    m = Image.new('L', (a.shape[1], a.shape[0]), 0)            # it, never the outline drawn round it
    ImageDraw.Draw(m).polygon([tuple(map(float, q)) for q in pts], fill=1)
    dark &= np.asarray(m).astype(bool)
    if dark.sum() < 3:
        return dict(above=1.0, below=1.0, dot=0.0, across=0.0)
    dy, dx = np.nonzero(dark)
    col = int(np.median(dx))                      # the dot's column: white above and below it there
    wc = np.nonzero(white[:, col])[0]
    h = float(y1 - y0 + 1)
    above = ((wc < dy.min()).sum()) / h if len(wc) else 0.0
    below = ((wc > dy.max()).sum()) / h if len(wc) else 0.0
    return dict(above=above, below=below, dot=(dy.max() - dy.min() + 1) / h,
                across=(dx.mean() - (x0 + x1) / 2) / max(1.0, (x1 - x0) / 2), h=h)


def _measure_keyed(white, dot):
    if dot.sum() < 3 or white.sum() < 3:
        return dict(above=0.0, below=0.0, dot=1.0, across=0.0, h=0.0)
    ys, xs = np.nonzero(white | dot)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    dy, dx = np.nonzero(dot)
    col = int(np.median(dx))
    wc = np.nonzero(white[:, col])[0]
    h = float(y1 - y0 + 1)
    return dict(above=(wc < dy.min()).sum() / h, below=(wc > dy.max()).sum() / h, dot=(dy.max() - dy.min() + 1) / h,
                across=(dx.mean() - (x0 + x1) / 2) / max(1.0, (x1 - x0) / 2), h=h)


def _boxes(img):
    """The two eyes' boxes (our left, our right) from a front-on face: the white either side of the middle."""
    a = np.asarray(img.convert('RGB'))
    white = a.astype(int).min(axis=2) > 215
    ys, xs = np.nonzero(white)
    mid = (xs.min() + xs.max()) // 2
    out = []
    for side in (xs < mid, xs >= mid):
        y, x = ys[side], xs[side]
        out.append((max(0, y.min() - 8), y.max() + 9, max(0, x.min() - 30), x.max() + 31))
    return out


def patriot_eyes_measured(extra=None):
    """Both of the Patriot's eyes measured on his drawn head (the dark part found from a second drawing in KEY)."""
    a = np.asarray(head(extra).convert('RGB')).astype(int)
    k = np.asarray(head(dict(extra or {}, _key=True)).convert('RGB')).astype(int)
    key = np.abs(k - np.array(KEY)).sum(axis=2) < 60
    out = []
    for y0, y1, x0, x1 in _boxes(Image.fromarray(a.astype('uint8'))):
        sub = a[y0:y1, x0:x1]
        white = sub.min(axis=2) > 215
        out.append(_measure_keyed(white, key[y0:y1, x0:x1]))
    return out


def _eyes(img):
    """The two eyes' crops (our left, our right) from a front-on face: the white blobs either side of the middle."""
    a = np.asarray(img.convert('RGB'))
    white = a.astype(int).min(axis=2) > 215
    ys, xs = np.nonzero(white)
    mid = (xs.min() + xs.max()) // 2
    out = []
    for side in (xs < mid, xs >= mid):
        y, x = ys[side], xs[side]
        out.append(a[max(0, y.min() - 4):y.max() + 5, max(0, x.min() - 4):x.max() + 5])
    return out


def head(extra=None, box=(380, 380, 700, 470)):
    import patriots5_cast as PC
    import people_parts as PP
    PC.install()
    B, V = PP.B, PP.V
    extra = dict(extra or {})
    keep = dict(PC.LINES)
    if extra.pop('_key', False):                    # the dark part in KEY, its pupil none (the dot's whole size)
        PC.LINES.update(iris_c=KEY, pupil_r=0.03,   # (a pupil of 0 is drawn as the whole opening)
                        iris_r=max(PC.LINES.get('iris_r', 0.95), PC.LINES.get('pupil_r', 0.42)))
    try:
        sp, j = PC.patriot('rest')
    finally:
        PC.LINES.clear()
        PC.LINES.update(keep)
    sp = dict(sp, full=True, pose='custom', **extra)
    ss, B.SS = B.SS, 1
    img = Image.new('RGBA', (1080, 1920), (120, 120, 120, 255))
    V.person(img, B.Cam(1.0, 540, 960), 540, 700, 1.6, sp, 0.0, 0, j)
    B.SS = ss
    return img.crop(box)                            # (default) the eye slot of the balaclava (no other white there)


def faults():
    rest = patriot_eyes_measured()
    stress = patriot_eyes_measured(dict(wide=1.0))
    left = patriot_eyes_measured(dict(look=-1.0))
    right = patriot_eyes_measured(dict(look=1.0))
    bad = []
    for name, m in (('resting', rest), ('stressing a word', stress)):
        for e in m:
            if e is None:
                bad.append(f'{name}: no white drawn'); continue
            if e['above'] < FLOOR['above'] or e['below'] < FLOOR['below']:
                bad.append(f"{name}: white above the dot {e['above']:.2f}, below {e['below']:.2f} of the eye's height "
                           f"(Patriots 3: {REF['above']:.2f} / {REF['below']:.2f}; at least {FLOOR['above']:.2f}): "
                           f"the dark part fills the eye, it reads half-shut")
            if e['dot'] > FLOOR['dot_most']:
                bad.append(f"{name}: the dark part {e['dot']:.2f} of the eye's height (Patriots 3's dot {REF['dot']:.2f})")
    if rest[0] and stress[0] and stress[0]['h'] < FLOOR['stress'] * rest[0]['h']:
        bad.append(f"stressing a word opens the eye only x{stress[0]['h'] / rest[0]['h']:.2f} (at least x{FLOOR['stress']})")
    for name, m, sgn in (('looking left', left, -1), ('looking right', right, 1)):
        for e in m:
            if e and sgn * e['across'] < FLOOR['reach']:
                bad.append(f"{name}: the dot only {sgn * e['across']:.2f} of the way to the corner "
                           f"(Patriots 3: {REF['reach']:.2f})")
    return bad


def ref():
    import subprocess
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        png = os.path.join(d, 'f.png')
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', str(P3_AT), '-i', P3_FILM, '-frames:v', '1', png],
                       check=True)
        img = Image.open(png).crop(P3_CROP)
        return [measure_eye(e) for e in _eyes(img)]


def ref_many(times=(21.7, 22.1, 22.5, 22.9, 23.3, 25.7, 26.1)):
    """REF as the median over several frames of the line (one compressed frame is noisy)."""
    global P3_AT
    got = []
    for t in times:
        P3_AT = t
        try:
            got += [m for m in ref() if m and m['h'] >= 10]
        except ValueError:                                     # the head moved out of the box on this frame
            pass
    return {k: float(np.median([abs(m[k]) if k == 'across' else m[k] for m in got])) for k in ('above', 'below', 'dot', 'across')}


if __name__ == '__main__':
    if sys.argv[1:] == ['ref']:
        print(ref_many())
    else:
        f = faults()
        print('\n'.join('FAULT ' + x for x in f) or 'eyecheck: PASS (the Patriot\'s eyes read open, as Patriots 3)')
