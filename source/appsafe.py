#!/usr/bin/env python3
"""MAP  appsafe: does every person's head stay clear of TikTok's own buttons and tabs? (Right first time, places and light;
Sam, Disgraced N2: "Huw is currently hidden by the TikTok buttons"; the step-0 sort found no check that a PERSON stays
clear of them, only captions and Hook Text.)

The safe area is guides/tiktok-design.md's: x 60-900, y 310-1500 on the 1080 x 1920 frame (tabs on top, the like / comment /
share column on the right, the username and progress bar below). A head is the part that must be seen: it is read from
the recorded drawing (cover.record: every person is split into body, arms and head). So is a person's ACTION (Coplifting,
Sam, 7 Dec: "the rightward character is almost hidden by the buttons ... I don't want that to happen with our robber":
the check read heads only): each arm (it ends in the hand), grown by HELD dots all round for what the hand holds (a
product in the fist, a bag), must be clear too. Only the trunk may be cut at the edge. A part may not go under the
buttons, even partly, for more than a few dots.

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
HELD = 30                            # a hand's box grows this much for what it holds in the fist (a product is checked by
                                     # its own place too: coplifting_grab.plan_grabs)


def _parts(items):
    """(person, what, x0, y0, x1, y1) for each head and each arm (hand and what it holds, grown by HELD)."""
    for it in items:
        n = it.get('name', '')
        what = 'head' if n.endswith(' head') else 'hand' if n[-5:-1] == ' arm' and n[-1] in 'LR' else None
        if what is None or it.get('mask') is None or it.get('box') is None:
            continue
        m = np.asarray(it['mask'])
        if m.ndim == 3:
            m = m[..., -1]
        ys, xs = np.nonzero(m > 0)
        if len(xs):
            g = HELD if what == 'hand' else 0
            yield (n.rsplit(' ', 1)[0], what, xs.min() + it['box'][0] - g, ys.min() + it['box'][1] - g,
                   xs.max() + it['box'][0] + g, ys.max() + it['box'][1] + g)    # (the left strip has no buttons: a hand
            # only counts there if the picture's own edge cuts it off, see faults_from_items)


def faults_from_items(items, shape=(1920, 1080)):
    """Plain-words faults for one recorded frame of `shape` (height, width), scaled to the 1080 x 1920 safe area."""
    k = 1080.0 / shape[1]
    out = []
    for who, what, x0, y0, x1, y1 in _parts(items):
        x0, y0, x1, y1 = (v * k for v in (x0, y0, x1, y1))
        over = []
        if x1 > SAFE[2] + TOL:
            over.append(f'{x1 - SAFE[2]:.0f} px under the buttons down the right')
        if what == 'head' and x0 < SAFE[0] - TOL:
            over.append(f'{SAFE[0] - x0:.0f} px past the left edge of the safe area')
        if what == 'hand' and x0 + HELD * k < 0:
            over.append('cut off by the left edge of the picture')
        if y0 < SAFE[1] - TOL:
            over.append(f'{SAFE[1] - y0:.0f} px under the tabs at the top')
        if y1 > SAFE[3] + TOL:
            over.append(f'{y1 - SAFE[3]:.0f} px under the name and progress bar at the bottom')
        if over:
            out.append(f"{who}'s {what} is " + ' and '.join(over))
    return out


def faults(film, times):
    import cover
    worst = {}
    for t in times:
        items, fr, _bl = cover.record(film, float(t))
        for f in faults_from_items(items, fr.shape[:2]):
            worst.setdefault(f.split(' is ')[0], (t, f))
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
