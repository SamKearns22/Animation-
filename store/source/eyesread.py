#!/usr/bin/env python3
"""eyesread: do a face's eyes read as eyes, straight-on? (The Patriot 5 chat 12. Sam, 28 Nov: "DT's eyes straight-on
seem like dark pits" ... "Danny's eyes problem traces back to his character sheet ... So it's not to do with the scene
but the model". Saved example: notes/sam-notes/patriots5-cast/n15-dark-pits.jpg (shot 5) and n15-front-before.png.)
The face tool picked his eyes from the photos with the coloured part as wide as the opening (iris_r 1.23, the kit's
most, 1.15) and near-black (74 42 27): straight-on almost no white showed, so the eyes read as two dark holes.

MAP
  measure(sp) .... the head drawn front-on in daylight, large, twice: as it is and with the coloured part (iris) in a
                   key colour; returns (white share of the eye, the coloured part's brightness 0-255)
  faults(sp, who)  white share under WHITE_SHARE: "dark pits"; WHITE_SHARE is set between Sam's example and its fix
    python3 source/eyesread.py FILM [WHO ...]       every person in the film's people file (or the ones named)
"""
import os
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
WHITE_SHARE = 0.30          # of the eye's opening that shows white, straight-on (Sam's example and its fix: see test)
KEY = (255, 0, 255)


def _draw(sp, key=False):
    import people_parts as PPt
    B, V = PPt.B, PPt.V
    sp = dict(sp, full=True)
    if key and isinstance(sp.get('kit_house'), dict):
        sp['kit_house'] = dict(sp['kit_house'], iris_c=KEY)
    elif key:
        sp['iris_c'] = KEY
    ss, B.SS = B.SS, 1
    img = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    V.person(img, B.Cam(1.0, 540, 960), 540, 700, 1.6, sp, 0.0, 0)
    B.SS = ss
    return np.asarray(img).astype(int)


def measure(sp):
    a, k = _draw(sp), _draw(sp, key=True)
    on = a[..., 3] > 200
    ys = np.nonzero(on.any(axis=1))[0]
    band = np.zeros_like(on)
    band[ys[0]:ys[0] + 380] = True                         # the head (the drawing's top, at this size)
    iris = band & (np.abs(k[..., :3] - KEY).sum(axis=2) < 60)
    if iris.sum() < 10:
        return None, None
    rows = np.nonzero(iris.any(axis=1))[0]
    eyes = np.zeros_like(on)
    eyes[max(0, rows[0] - 12):rows[-1] + 12] = True
    white = band & eyes & on & (a[..., :3].min(axis=2) > 225)
    share = white.sum() / float(white.sum() + iris.sum())
    col = a[iris][:, :3].mean(axis=0)
    return float(share), float(col @ np.array([0.299, 0.587, 0.114]))


def faults(sp, who='someone'):
    share, lum = measure(sp)
    if share is None or share >= WHITE_SHARE:
        return []
    return [f"{who}'s eyes read as dark pits straight-on: {100 * share:.0f}% of each eye shows white (at least "
            f"{100 * WHITE_SHARE:.0f}%); the coloured part {lum:.0f} bright: make it smaller (iris_r) or lighter (iris_c)"]


if __name__ == '__main__':
    import people as PK
    cast = PK.install(PK.load(sys.argv[1]))
    names = sys.argv[2:] or list(cast)
    out = [f for n in names for f in faults(cast[n], n)]
    print('\n'.join(out) or 'eyes: every face reads')
