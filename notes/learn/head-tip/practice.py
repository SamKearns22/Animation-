#!/usr/bin/env python3
"""Head-tip practice sheet (Huang-derful note 32): Jensen's solid head tipped down and up from the front, the
three-quarter and the side, the trunk upright (nod only) and in a bow. Run: python3 notes/learn/head-tip/practice.py OUT [hat]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'source'))
import huangderful_s2 as S2
import santa_hat
from PIL import Image, ImageDraw

V, HD = S2.V, S2.HD


def tile(yaw, pitch, lean=0.0, hat=False, tip=True, T=520):
    sp = dict(S2.CAST['huang'])
    j = V.standing(sp)
    j['lean'] = lean
    j['nod'] = (pitch - lean) / V.NOD_DEG
    if lean:
        j['bend'] = True
    j['tip3d'] = tip
    if hat:
        j['head_props'] = [santa_hat.santa_prop(0.0)]
    img = Image.new('RGBA', (T, T), (200, 214, 232, 255))
    s = 0.62 if not lean else 0.5
    V.person(img, HD.CAM2 if hasattr(HD, 'CAM2') else None, T / 2, T * 0.62 + (0 if not lean else 120), s, sp, 0.0, yaw, j)
    ImageDraw.Draw(img).text((8, 6), f'yaw {yaw} tip {pitch:+.0f}' + (f' lean {lean:.0f}' if lean else ''), fill=(0, 0, 0))
    return img


if __name__ == '__main__':
    out = sys.argv[1]
    hat = 'hat' in sys.argv[2:]
    old = 'old' in sys.argv[2:]
    rows = [[tile(y, p, hat=hat, tip=not old) for p in (-40, -20, 0, 20, 40, 60)] for y in (0, -40, -90)]
    T = rows[0][0].size[0]
    sheet = Image.new('RGB', (T * 6, T * len(rows)), 'white')
    for r, row in enumerate(rows):
        for c, im in enumerate(row):
            sheet.paste(im.convert('RGB'), (c * T, r * T))
    sheet.save(out)
    print(out)
