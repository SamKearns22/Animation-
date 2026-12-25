#!/usr/bin/env python3
"""Every cut-out mouth on real faces, one row an entry:  python3 notes/learn/mouths/chart.py OUT.png charles badenoch:shout mackie burnham@side ...   (:a look of theirs or of blocks_face.EXPRESSIONS; @side: from the side)"""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..')); sys.path.insert(0, os.path.join(ROOT, 'source'))
import blocks_body as B, blocks_face as BF, blocks_side as SD, blocks_speech as BS
import numpy as np
from PIL import Image


def row(name, wide=180):
    n, side = name.split('@')[0], '@side' in name; n, _, look = n.partition(':')
    s = dict(face=n.replace('+mask', '')); s.update(masked=True) if '+mask' in n else None
    F = B.face_of(s); L = {**BF.EXPRESSIONS, **(F.P.get('looks') or {})}.get(look, {}); I = []
    for i, m in enumerate(BS.CUT):
        ex = {k: v for k, v in L.items() if k not in ('jaw', 'close') or not i}
        ex.update(say=i + 1., jaw=BS.POSE[m][0] * (1.3 if L.get('jaw', 0) > 1 else 1.) if i else L.get('jaw', 0))
        if side:
            im = SD.Draw(F, 1., 0., ex, .8, 2.2).run(); im = im[0] if isinstance(im, tuple) else im
        else:
            im = F.render(0, 0, 0, ex, .62)
        im = im if isinstance(im, Image.Image) else Image.fromarray(np.clip(im, 0, 255).astype('uint8'))
        im = im.crop(im.getbbox()) if side else im; bg = Image.new('RGB', im.size, (226, 220, 206)); bg.paste(im, (0, 0), im); I.append(bg)
    w, h = max(i.width for i in I), max(i.height for i in I); R = Image.new('RGB', (wide * len(I), int(h * wide / w)), (226, 220, 206))
    for i, m in enumerate(I):
        R.paste(m.resize((int(m.width * wide / w), int(m.height * wide / w)), Image.LANCZOS), (wide * i, 0))
    return R


if __name__ == '__main__':
    rows = [row(n) for n in sys.argv[2:]]; S = Image.new('RGB', (rows[0].width, sum(r.height for r in rows))); y = 0
    for r in rows:
        S.paste(r, (0, y)); y += r.height
    S.save(sys.argv[1]); print(S.size)
