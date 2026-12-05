#!/usr/bin/env python3
"""MAP  appsafe: does every person's head stay clear of TikTok's own buttons and tabs? (Right first time, places and light;
Sam, Disgraced N2: "Huw is currently hidden by the TikTok buttons"; the step-0 sort found no check that a PERSON stays
clear of them, only captions and Hook Text.)

The safe area is guides/tiktok-design.md's: x 60-900, y 310-1500 on the 1080 x 1920 frame (tabs on top, the like / comment /
share column on the right, the username and progress bar below). A head is the part that must be seen: it is read from
the recorded drawing (cover.record: every person is split into body, arms and head). Hands and arms may pass under the
buttons (a body can be cut at the edge); a head may not, even partly, for more than a few dots.

    faults_from_items(items, shape)   [plain-words faults] for one recorded frame (pure; tests use it)
    faults(film, times)               the same over a film's frames: one line per person and place, the worst frame
    python3 source/appsafe.py FILM T [T ...]
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

SAFE = (60, 310, 900, 1500)          # x0, y0, x1, y1 at 1080 x 1920
TOL = 6                              # dots a head may graze the line (its outline)


def _heads(items):
    for it in items:
        n = it.get('name', '')
        if not n.endswith(' head') or it.get('mask') is None or it.get('box') is None:
            continue
        m = np.asarray(it['mask'])
        if m.ndim == 3:
            m = m[..., -1]
        ys, xs = np.nonzero(m > 0)
        if len(xs):
            yield n[:-5], xs.min() + it['box'][0], ys.min() + it['box'][1], xs.max() + it['box'][0], ys.max() + it['box'][1]


def faults_from_items(items, shape=(1920, 1080)):
    """Plain-words faults for one recorded frame of `shape` (height, width), scaled to the 1080 x 1920 safe area."""
    k = 1080.0 / shape[1]
    out = []
    for who, x0, y0, x1, y1 in _heads(items):
        x0, y0, x1, y1 = (v * k for v in (x0, y0, x1, y1))
        over = []
        if x1 > SAFE[2] + TOL:
            over.append(f'{x1 - SAFE[2]:.0f} px under the buttons down the right')
        if x0 < SAFE[0] - TOL:
            over.append(f'{SAFE[0] - x0:.0f} px past the left edge of the safe area')
        if y0 < SAFE[1] - TOL:
            over.append(f'{SAFE[1] - y0:.0f} px under the tabs at the top')
        if y1 > SAFE[3] + TOL:
            over.append(f'{y1 - SAFE[3]:.0f} px under the name and progress bar at the bottom')
        if over:
            out.append(f"{who}'s head is " + ' and '.join(over))
    return out


def faults(film, times):
    import cover
    worst = {}
    for t in times:
        items, fr, _bl = cover.record(film, float(t))
        for f in faults_from_items(items, fr.shape[:2]):
            worst.setdefault(f.split(' head')[0], (t, f))
    return [f'{t:.2f} s: {f}' for t, f in worst.values()]


if __name__ == '__main__':
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(0)
    import importlib
    film = importlib.import_module(sys.argv[1])
    res = faults(film, [float(a) for a in sys.argv[2:]])
    print('\n'.join(res) or 'every head is inside the safe area')
    sys.exit(1 if res else 0)
