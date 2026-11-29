#!/usr/bin/env python3
"""Disgraced (notes/disgraced.md): Channel 4 interview with Huw Edwards in his living room. Chat 2 build: the room
(story/disgraced-places.txt, places kit, three locked views: two, huw, jour), the cast (story/disgraced-people.txt),
both seated in the sitting kit's 'armchair, head level'. Voices, timing and moves come once Sam's takes arrive.

MAP
  frame(view, who_at) ... one view painted with the people seated: [(who, x metres, depth metres, turn degrees)]
  stills ................ the three views: python3 source/disgraced.py stills OUT_DIR
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import people          # noqa: E402
import sitting as C    # noqa: E402
import places as PL    # noqa: E402
import views as V      # noqa: E402
from PIL import Image  # noqa: E402

FILM = 'disgraced'
SHOT_VIEWS = {'two': [('journalist', -0.75, 3.5, 65), ('huw', 0.75, 3.5, -65)],
              'huw': [('huw', 0.0, 1.7, -65)], 'jour': [('journalist', 0.0, 1.7, 65)]}
_S = {}


def _setup():
    if not _S:
        _S['B'], _S['H'] = C._setup()
        _S['P'] = people.load(FILM)
        people.install(_S['P'])
        _S['D'] = PL.load(FILM)
    return _S


def frame(view, who_at=None):
    s = _setup()
    B, P, D = s['B'], s['P'], s['D']
    img = Image.new('RGBA', (1080, 1920), (255, 255, 255, 255))
    cam = B.Cam(1.0, 540, 960)
    for layer in ('back', 'mid'):
        f = PL.painter(D, view, layer)
        if f:
            f(img, cam, 0.0)
    v = D['views'][view]['camera']
    for who, x, d, yaw in (who_at or SHOT_VIEWS[view]):
        ppm = v['lens'] / d
        k = ppm * 0.00152
        ny = v['horizon'] + v['up'] * ppm - 928 * k
        sp = P[who]
        V.person(img, cam, 540 + x * ppm, ny, k, sp, 0.0, float(yaw), C.pose(sp, 'armchair, head level'))
    f = PL.painter(D, view, 'front')
    if f:
        f(img, cam, 0.0)
    return img.convert('RGB')


def stills(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    for v in SHOT_VIEWS:
        frame(v).save(os.path.join(out_dir, f'still-{v}.jpg'), quality=88)
        print(os.path.join(out_dir, f'still-{v}.jpg'))


if __name__ == '__main__':
    if sys.argv[1:2] == ['stills']:
        stills(sys.argv[2])
    else:
        raise SystemExit(__doc__)
