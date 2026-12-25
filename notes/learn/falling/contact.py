"""How far each part of him is off the floor (cm) once he lies still, and big pictures of it: python3 contact.py OUT.jpg WHO,WHO [FALL,FALL]"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageDraw
import zoom                                               # noqa: F401
from zoom import BF, B
AC, FL = BF.AC, BF.FL


def one(a):
    t, w = a
    d = BF.fall(t, w)
    G = AC.drawn(w, AC.face(d['F'][-8:], 'right'), 'right')[-1]
    p = BF.parts(G)
    k, W, H = 300, 660, 260
    c = (G['J']['P'][0] + G['J']['at'](B.SHY)[0]) / 2 - (.1 if d['rest'] != 'front' else -.1)
    S = FL.Sheet((W, H), (c, .34), k, bg=(222, 214, 200))
    S.shape(S.poly([(c - 6, 0), (c + 6, 0), (c + 6, -2), (c - 6, -2)]), (188, 178, 162))
    if d['behind']:
        d['behind'](S, G, len(d['F']) - 1)
    FL.person(S, G)
    im = Image.fromarray(np.asarray(S.done()))
    ImageDraw.Draw(im).text((4, 2), f'{t} {w}  ' + ' '.join(f'{n} {v * 100:.0f}' for n, v in p.items()), fill='black')
    return t, w, p, np.asarray(im)


if __name__ == '__main__':
    J = [(t, w) for t in (sys.argv[3].split(',') if len(sys.argv) > 3 else BF.FALLS) for w in sys.argv[2].split(',')]
    with ProcessPoolExecutor(4) as ex:
        R = list(ex.map(one, J))
    for t, w, p, _ in R:
        print(f'{t:11}{w:12}' + '  '.join(f'{n} {v * 100:5.1f}' + ('*' if abs(v) > .02 else ' ') for n, v in p.items()))
    n = len(sys.argv[2].split(','))
    Image.fromarray(np.vstack([np.hstack([x[3] for x in R[r:r + n]]) for r in range(0, len(R), n)])).save(sys.argv[1], quality=88)
