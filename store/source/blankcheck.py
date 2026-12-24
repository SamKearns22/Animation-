#!/usr/bin/env python3
"""blankcheck: large blank areas in a frame (Sam, 28 Nov, The Patriot 5 shot 4, note 16: "it's the blankness of the
yard, distant wall and sky that I'd note"). No check looked at empty space: every number passed while a third of the
picture was flat colour.

  blank(img) .... the frame cut into cells (90 px at 1080 wide); a cell is blank when its brightness barely varies
                  (spread under SPREAD) and no line crosses it; returns (share of the frame blank, the largest single
                  blank patch's share)
  faults(img) ... a fault when the largest blank patch is over PATCH of the frame (a stretch of sky, ground or wall
                  with nothing in it, the size of a quarter of a phone screen's width squared and more)

    python3 source/blankcheck.py FRAME.jpg [...]
"""
import sys

import numpy as np
from PIL import Image

CELL = 90
SPREAD = 2.5
PATCH = 0.08


def blank(img):
    g = np.asarray(img.convert('L').resize((1080, int(1080 * img.height / img.width))), np.float32)
    h, w = g.shape[0] // CELL, g.shape[1] // CELL
    cells = g[:h * CELL, :w * CELL].reshape(h, CELL, w, CELL).transpose(0, 2, 1, 3)
    spread = cells.std(axis=(2, 3))
    edge = np.abs(np.diff(cells, axis=2)).max(axis=(2, 3)) + np.abs(np.diff(cells, axis=3)).max(axis=(2, 3))
    b = (spread < SPREAD) & (edge < 12)
    seen = np.zeros_like(b)
    best = 0
    for y in range(h):                       # the largest patch of blank cells joined edge to edge
        for x in range(w):
            if b[y, x] and not seen[y, x]:
                st, n = [(y, x)], 0
                seen[y, x] = True
                while st:
                    cy, cx = st.pop()
                    n += 1
                    for ny, nx in ((cy + 1, cx), (cy - 1, cx), (cy, cx + 1), (cy, cx - 1)):
                        if 0 <= ny < h and 0 <= nx < w and b[ny, nx] and not seen[ny, nx]:
                            seen[ny, nx] = True
                            st.append((ny, nx))
                best = max(best, n)
    return float(b.mean()), best / float(h * w)


def faults(img, name='frame'):
    share, patch = blank(img)
    if patch > PATCH:
        return [f'{name}: a blank patch {100 * patch:.0f}% of the picture (nothing in it; {100 * share:.0f}% blank '
                f'in all): give the sky, ground or wall something to read (Sam, 28 Nov, note 16)']
    return []


if __name__ == '__main__':
    for f in sys.argv[1:]:
        im = Image.open(f)
        s, p = blank(im)
        print(f, f'blank {100 * s:.0f}%, largest patch {100 * p:.0f}%', faults(im, f) or 'ok')
