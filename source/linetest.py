#!/usr/bin/env python3
"""MAP  linetest: a new film's first pictures beside our finished films, at the same size, so whoever draws sees any drift before Sam does (Sam, 28 Dec: "What most concerns me is why the project began drawing in
a house style we don't use"; notes/archive/house-line-job.md). It runs by itself: film_plan's cast sheet, stills and small renders, and every practice still, strip and clip, come out with it.

  widths(img) ............ how thick each pen line on a finished picture is, across the line, in dots of a 1080 page
  thick(img) ............. the middle one of them (the captions' heavy outline left out)
  beside(pics, out) ...... the new pictures, then our finished films (First Strike first: the one to copy, Sam, 28 Dec), all as frames of the same width, each with its line's thickness under it; under them a square of each at full size
  tell(pics, out) ........ beside(), and one plain line said: the same as ours, or `LOOK: ... thicker than our films`
  same_size(pic) ......... a picture as a 1080 page

    python3 source/linetest.py beside OUT.jpg PIC [PIC ...]
    python3 source/linetest.py measure PIC [PIC ...]
Our frames: source/data/house; when a later film becomes the one to copy, its frame goes first there and in OURS. How thick a line is drawn is houseline.py's; nothing is chosen here.
"""
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
OURS = [(n, os.path.join(HERE, 'data', 'house', f)) for n, f in (('First Strike', 'first-strike.jpg'), ('Press Secretary', 'press-secretary.jpg'), ('Milburn', 'milburn.jpg'), ('Christmas Preach', 'christmas-preach.jpg'))]
AT = {'Milburn': (350, 850)}    # where its full-size square is taken: a face
MOST = 2.1                      # our own films' middle line is 1.4 to 1.9 dots by this measure, First Strike's first morning 2.4 to 3.3 (28 Dec)


def same_size(p):
    im = (Image.open(p) if isinstance(p, str) else p).convert('RGB')
    return im if im.size[0] == 1080 else im.resize((1080, max(1, round(im.size[1] * 1080 / im.size[0]))), Image.LANCZOS)


def widths(im, R=7):
    a, out = np.asarray(im.convert('L'), np.float32), []
    for A in (a, a.T):                                                    # lines across, then lines down
        A = np.ascontiguousarray(A)
        g = cv2.GaussianBlur(A, (0, 0), 1.2)
        xx, yy, xy = cv2.Sobel(g, 5, 2, 0), cv2.Sobel(g, 5, 0, 2), cv2.Sobel(g, 5, 1, 1)
        nx = np.abs(np.cos(.5 * np.arctan2(2 * xy, xx - yy)))[:, R:-R]     # how squarely this row crosses the line
        c = A[:, R:-R]
        win = np.stack([A[:, R + d:A.shape[1] - R + d] for d in range(-R, R + 1)], 0)
        l, r = win[:R].max(0), win[R + 1:].max(0)
        lo = np.minimum(l, r)
        on = (c <= win.min(0) + .01) & (c < 110) & (lo - c > 40) & (nx > .92)
        w = np.zeros(c.shape, np.float32)
        for side, hi in ((range(1, R + 1), r), (range(-1, -R - 1, -1), l)):      # out to where it is half as dark, each way
            half, done, prev, acc = (c + hi) / 2, np.zeros(c.shape, bool), c, np.full(c.shape, np.nan, np.float32)
            for k, d in enumerate(side):
                v = win[R + d]
                hit = ~done & (v >= half)
                acc[hit] = (k + (half - prev) / np.maximum(v - prev, 1e-3))[hit]
                done |= hit
                prev = v
            w += acc
        dark = np.clip((lo - c) / np.maximum(lo - 26, 1), 0, 1)                   # a line fainter than ink is thinner than a dot
        out.append((w * dark * nx)[on & np.isfinite(w)])
    v = np.concatenate(out)
    return v[v < 4.5]                                                      # wider is no pen line: a tie, a shadow, a caption's edge


def thick(im):
    v = widths(im)
    return float(np.median(v)) if len(v) > 400 else None


def beside(pics, out, names=None):
    rows = [(n, same_size(p)) for n, p in zip(names or [f'new {i + 1}' for i in range(len(pics))], pics)] + [(n, same_size(f)) for n, f in OURS]
    w, sq, gap, bar = 360, 360, 14, 34
    f = ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), 17)
    tall = max(min(im.size[1], 1920) for _, im in rows) // 3
    page = Image.new('RGB', (len(rows) * (w + gap) + gap, tall + sq + 3 * bar), (250, 248, 244))
    d, got = ImageDraw.Draw(page), []
    for i, (n, im) in enumerate(rows):
        x, t = gap + i * (w + gap), thick(im)
        got.append(t)
        page.paste(im.resize((w, im.size[1] // 3), Image.LANCZOS).crop((0, 0, w, tall)), (x, bar))
        cx, cy = AT.get(n, (540, int(im.size[1] * .36)))
        cy = max(sq // 2, min(im.size[1] - sq // 2, cy))
        page.paste(im.crop((cx - sq // 2, cy - sq // 2, cx + sq // 2, cy + sq // 2)), (x, tall + 2 * bar))
        d.text((x, 8), n, font=f, fill=(30, 28, 28) if i < len(pics) else (120, 84, 40))
        d.text((x, tall + bar + 8), 'line: ' + (f'{t:.1f} dots' if t else 'too few to say') + ', full size:', font=f, fill=(90, 84, 80))
    page.save(out, quality=90)
    return got[:len(pics)], got[len(pics):]


def tell(pics, out, names=None):
    new, ours = beside(pics, out, names)
    bad = [n for n, t in zip(names or [f'new {i + 1}' for i in range(len(pics))], new) if t and t > MOST]
    say = f'BESIDE OUR FILMS: {out} (look at it before Sam sees anything: the same line, the same proportions, as quiet as ours?)'
    print(say + (f'\nLOOK: the lines in {", ".join(bad)} are thicker than our films (over {MOST} dots): something is drawing with a pen of its own; send it through houseline.py' if bad else
                 f'\nline: {", ".join(f"{t:.1f}" for t in new if t) or "too few to say"} dots; our films {min(ours):.1f} to {max(ours):.1f}'), flush=True)
    return not bad


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['beside'] and len(a) > 2:
        tell(a[2:], a[1], [os.path.splitext(os.path.basename(p))[0] for p in a[2:]])
    elif a[:1] == ['measure'] and len(a) > 1:
        for q in a[1:]:
            v = widths(same_size(q))
            print(f'{os.path.basename(q):40s} ' + ('  '.join(f'{k}: {np.percentile(v, p):.2f}' for k, p in (('quarter', 25), ('middle', 50), ('three quarters', 75), ('nine tenths', 90))) if len(v) > 400 else 'too few lines'))
    else:
        raise SystemExit(__doc__)
