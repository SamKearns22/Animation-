"""Heads only, large: front, turned, side, back for each name. python3 notes/learn/body-kit/kidfaces.py OUT.png WHO,WHO,... [views] [metres tall]   (names of the cast; WHO@haircut puts another cut on a stand-in child: boy_5@curls)"""
import sys; sys.path[:0] = ['source', 'notes/learn/body-kit']
import cv2; cv2.setNumThreads(1)
import numpy as np, blocks_body as B, blocks_flat as FL, bodyaudit as A, blocks_folk as FO, rustic
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
VW = sys.argv[3].split(',') if len(sys.argv) > 3 else ['front', 'turn', 'side', 'back']; T = float(sys.argv[4]) if len(sys.argv) > 4 else .50
def one(a):
    w, v = a; rustic.ON[0] = True
    if '@' in w:
        n, h = w.split('@'); g, a_ = n.split('_'); B.CAST[w] = dict(B.CAST[n], face=FO.head(f'{g}-{a_}', h, 'plain', 'plain', None, None, int(a_) % 4 if g == 'girl' else 0, 'dark' if g == 'girl' else 'brown'))
    G = A.stand(w, v); y = FL._on(G, B.COLLAR)[0][1] + .155; S = FL.Sheet((420, 470), (G['J']['P'][0], y), 470 / T, bg=(222, 214, 200)); FL.person(S, G); return S.done()
if __name__ == '__main__':
    P = sys.argv[2].split(','); q = [(w, v) for w in P for v in VW]
    with ProcessPoolExecutor(4) as ex: r = list(ex.map(one, q))
    k = len(VW) * max(1, 8 // len(VW)); r += [np.full_like(r[0], 255)] * (-len(r) % k); Image.fromarray(np.vstack([np.hstack(r[i:i + k]) for i in range(0, len(r), k)])).save(sys.argv[1])
