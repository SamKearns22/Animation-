#!/usr/bin/env python3
"""Christmas Preach's cast sheet: the King's looks and poses large, then everyone in the clothes they wear.  python3 notes/learn/christmas-preach/cast_sheet.py looks|poses|all OUT"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'source'))
import cv2, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
import blocks_body as B, blocks_flat as FL, blocks_people as P

BG = (222, 216, 205)
def looks():
    return B.face_of(P.cast('christmas_preach')['K']).P['looks']

def cell(job):
    """who, view, frame changes, (centre x, centre y, metres tall), dots tall, wide/tall"""
    who, view, kw, (cx, cy, tall), px, asp = job
    P.cast('christmas_preach')
    ex = kw.pop('ex', {})
    prop = kw.pop('prop', None)
    f = P.Actor(who, seed=3).at(1.2, view=view, **kw)
    f['ex'] = dict(ex)
    G = f if 'hipL' in f else FL.track(who, [f], view=view)[0]
    ppm = px / tall
    S = FL.Sheet((int(px * asp), px), (cx, cy), ppm, bg=BG, ss=3)
    S.lw = max(FL.LINE * FL.PEN * S.px, 2.4)
    FL.shadow(S, G)
    if prop: prop[0](S, G, 0)
    FL.person(S, G)
    if prop: prop[0](S, G, 1)
    return S.out() if hasattr(S, 'out') else cv2.resize(S.im, (S.im.shape[1] // 3, S.im.shape[0] // 3), interpolation=cv2.INTER_AREA)

def grid(jobs, cols, out):
    with ProcessPoolExecutor(4) as ex: r = list(ex.map(cell, jobs))
    r += [np.full_like(r[0], BG)] * (-len(r) % cols)
    im = Image.fromarray(np.vstack([np.hstack(r[i:i + cols]) for i in range(0, len(r), cols)]))
    B.paper(im).convert('RGB').save(out, quality=93)

if __name__ == '__main__':
    what, out = sys.argv[1:3]
    if what == 'looks':
        grid([('K', 'front', dict(ex=e), (0, 1.52, .62), 760, .95) for e in looks().values()], 3, out)
