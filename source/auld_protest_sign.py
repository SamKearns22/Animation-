#!/usr/bin/env python3
"""MAP  auld_protest_sign: the old lady's sign in the protest scene of Auld Lang Syne. What is under I OPPOSE / GENOCIDE / I SUPPORT must be hidden behind something in EVERY frame (Sam's rule).

    python3 source/auld_protest_sign.py                  every frame, only her and whoever is nearer than she is (the hardest case), full size: how many dots of the blank lower part can be seen (0 is right), and
                                                         how far above the hidden line the board's top stands; then the same without walter, which must NOT be 0 (it shows that the check can see)
    python3 source/auld_protest_sign.py everyone OUT.jpg [T ...]    the whole scene with its crowd at those moments, no caption, nothing kept
    python3 source/auld_protest_sign.py look OUT.jpg [T ...]    her, the man with the board and the two beside him only, both views, to look at while a pose is worked out (seconds, not minutes)

Nothing letters the part below: blocks_auld_protest.SIGN holds the three lines and no file has the rest.
"""
import multiprocessing as mp
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
FPS, N = 12, 68
NEAR = ('oldlady', 'walter', 'hassan', 'idris')


def paint(t, who=NEAR, lower=None):
    import auld_protest as A
    import blocks_auld_protest as BP
    BP.LOWER[0] = lower or BP.CARD
    st = A.FROM_PLAN.state(t)
    st = dict(st, people=[p for p in st['people'] if p['who'] in who])
    return np.asarray(A.FROM_PLAN.paint(st, t).convert('RGB')).astype(int)


def full(t):
    import auld_protest as A
    return np.asarray(A.FROM_PLAN.paint(A.FROM_PLAN.state(t), t, extra=A.extra(t)).convert('RGB')).astype(int)


def one(job):
    t, who = job
    a, b = paint(t, who), paint(t, who, (255, 0, 255))
    return t, int((np.abs(a - b).max(-1) > 24).sum())


if __name__ == '__main__':
    if sys.argv[1:2] in (['look'], ['everyone']):
        import cv2
        T = [float(v) for v in sys.argv[3:]] or [1.4, 4.2]
        with mp.get_context('spawn').Pool(min(4, len(T))) as P:
            I = P.map(paint if sys.argv[1] == 'look' else full, T)
        h, w = I[0].shape[:2]
        cv2.imwrite(sys.argv[2], np.hstack([cv2.resize(i[..., ::-1].astype(np.uint8), (900, 900 * h // w), interpolation=cv2.INTER_AREA) for i in I]))
        sys.exit()
    J = [((i + .01) / FPS, NEAR) for i in range(N)] + [(.5, NEAR[:1]), (4., NEAR[:1])]
    with mp.get_context('spawn').Pool(3) as P:
        R = P.map(one, J, chunksize=4)
    bad = [(round(t, 2), n) for t, n in R[:N] if n]
    print(f'SIGN: {N} frames looked at; the part that must be hidden shows in {len(bad)}' + (f': {bad}' if bad else ''))
    print('SIGN: without the board in front it shows', [n for _, n in R[N:]], 'dots (must not be 0: the check can see)')
