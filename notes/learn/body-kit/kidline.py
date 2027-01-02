"""People side by side on one floor at one scale: python3 notes/learn/body-kit/kidline.py OUT.png VIEW WHO,WHO,... [dots a metre]   (VIEW: front, turn, side, back)"""
import sys; sys.path[:0] = ['source', 'notes/learn/body-kit']
import cv2; cv2.setNumThreads(1)
import numpy as np, bodyaudit as A, blocks_flat as FL, blocks_folk, rustic
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
K = float(sys.argv[4]) if len(sys.argv) > 4 else 420
def one(a):
    w, v = a; rustic.ON[0] = True; G = A.stand(w, v); W, H = int(.66 * K) // 2 * 2, int(2.0 * K) // 2 * 2
    S = FL.Sheet((W, H), (G['J']['P'][0], .93), K, bg=(222, 214, 200)); FL.shadow(S, G); FL.person(S, G); return S.done()
if __name__ == '__main__':
    with ProcessPoolExecutor(4) as ex: rows = [np.hstack(list(ex.map(one, [(w, v) for w in sys.argv[3].split(',')]))) for v in sys.argv[2].split(',')]
    Image.fromarray(np.vstack(rows)).save(sys.argv[1])
