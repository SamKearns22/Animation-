"""Close pictures of a fall: python3 zoom.py OUT.jpg 'WHO|fall words|t,t,t' ...   (seconds from when he starts to fall; WHO specs: an invented man in glasses)"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../source'))
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
import blocks_people, blocks_folk as FK, blocks_falls as BF, blocks_body as B
B.CAST['specs'] = dict(B.CAST['m_slim'], face=FK.head('man', 'quiff', glasses='round'))


def cell(a):
    w, t, at, H = a
    d = BF.fall(t, w)
    return BF._cell((t, w, d['fell'] + int(at * 24), H, 2.5, 1.95))


if __name__ == '__main__':
    J = [(w, t, float(x), 230) for w, t, ts in (a.split('|') for a in sys.argv[2:]) for x in ts.split(',')]
    n = max(len(a.split('|')[2].split(',')) for a in sys.argv[2:])
    for a in sys.argv[2:]:
        BF.fall(a.split('|')[1], a.split('|')[0])
    with ProcessPoolExecutor(4) as ex:
        P = list(ex.map(cell, J))
    Image.fromarray(np.vstack([np.hstack(P[r:r + n]) for r in range(0, len(P), n)])).save(sys.argv[1], quality=88)
