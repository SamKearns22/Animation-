#!/usr/bin/env python3
"""Every cut-out mouth on real faces, one row a face:  MOUTHS=cut|fitted python3 notes/learn/mouths/chart.py OUT.png charles badenoch ..."""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..')); sys.path.insert(0, os.path.join(ROOT, 'source'))
import blocks_body as B, blocks_face as BF, blocks_speech as BS
import numpy as np
from PIL import Image
LOOK = dict(charles=dict(smile=-.38, worry=1.25, brow=.1, lids=.92))
names = sys.argv[2:]; rows = []
for n in names:
    F = B.face_of(dict(face=n)); I = []
    for i, m in enumerate(BS.CUT):
        ex = dict(LOOK.get(n, {}), say=i + 1., jaw=BS.POSE[m][0]); im = F.render(0, 0, 0, ex, .62); im = im if isinstance(im, Image.Image) else Image.fromarray(np.clip(im, 0, 255).astype('uint8'))
        bg = Image.new('RGB', im.size, (226, 220, 206)); bg.paste(im, (0, 0), im); I.append(bg)
    w, h = I[0].size; k = 180 / w; R = Image.new('RGB', (180 * len(I), int(h * k)))
    for i, m in enumerate(I):
        R.paste(m.resize((180, int(h * k)), Image.LANCZOS), (180 * i, 0))
    rows.append(R)
S = Image.new('RGB', (rows[0].width, sum(r.height for r in rows))); y = 0
for r in rows:
    S.paste(r, (0, y)); y += r.height
S.save(sys.argv[1]); print(S.size)
