#!/usr/bin/env python3
"""MAP  levelcheck: is a straight edge drawn level? (Right first time, sitting; The Patriot 5 note 23, second set: "the line
of the bed where he is sat is not on the same level on left and right": a blanket's hang sagged below the mattress, so the
bed's edge stepped down beside him.)

A piece that is a straight horizontal edge in a flat side or front view (a bed or bench front edge, a table top, a ledge, a
shelf) must show the same height along its whole length. The recorded drawing (cover.record) gives each piece on its own
layer, so the person sitting on it does not hide any of its edge. The top edge's height is read at every column; more than
TOL px of spread (a step or a sag, not the line's own ink width) is a fault, named in plain words with where it steps.
The film (or a place's tool) names the pieces that must be level (LEVEL_PIECES); a draped blanket, a slope or a camera
tilted on purpose is not named, so is never judged.

    level_faults(items, names, tol=TOL)    [faults] for one recorded frame
    python3 source/levelcheck.py FILM T NAME [NAME ...]
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

TOL = 6                      # px at 1080 x 1920: the line's own width and an anti-aliased edge are under this
MIN_COLS = 40                # a piece narrower than this is not a long edge


def top_edge(mask, box):
    """(xs, ys) of the highest dot in every column of the piece, in frame pixels."""
    m = np.asarray(mask)
    if m.ndim == 3:
        m = m[..., -1]
    m = m > 0
    cols = np.nonzero(m.any(axis=0))[0]
    first = np.argmax(m[:, cols], axis=0)
    return cols + box[0], first + box[1]


def level_faults(items, names, tol=TOL):
    out = []
    for it in items:
        if it.get('name') not in names or it.get('mask') is None or it.get('box') is None:
            continue
        xs, ys = top_edge(it['mask'], it['box'])
        if len(xs) < MIN_COLS:
            continue
        lo, hi = np.percentile(ys, 5), np.percentile(ys, 95)         # a corner's rounding is not a step
        if hi - lo > tol:
            lowx = int(xs[np.argmax(ys)])
            out.append(f"the edge of {it['name']} is not level: it varies by {hi - lo:.0f} px along its length "
                       f"(lowest near x {lowx}): a straight edge must read level on both sides of anyone sitting on it")
    return out


if __name__ == '__main__':
    if len(sys.argv) < 4:
        print(__doc__)
        sys.exit(0)
    import importlib
    import cover
    film = importlib.import_module(sys.argv[1])
    items, _fr, _bl = cover.record(film, float(sys.argv[2]))
    res = level_faults(items, set(sys.argv[3:]))
    print('\n'.join(res) or 'level')
    sys.exit(1 if res else 0)
