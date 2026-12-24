"""strip.py OUT.jpg SHOT[,SHOT] [N] : N pictures through each shot of the animatic's drawn frames, a row a shot"""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); R = H + '/../../../'; sys.path.insert(0, R + 'source')
import cv2, numpy as np, commons_scene as SC
N = int(sys.argv[3]) if len(sys.argv) > 3 else 8; rows = []
for s in sys.argv[2].split(','):
    i = int(s) - 1; a, b = SC.start(i) * 12, SC.start(i + 1) * 12
    ks = [int(round(k)) for k in np.linspace(np.ceil(a), b - 1.5, N)]
    fs = [R + 'source/data/commons_flat/frames/f%04d.png' % k for k in ks]
    rows.append(np.hstack([cv2.resize(cv2.imread(f), (270, 480), interpolation=cv2.INTER_AREA) if os.path.exists(f) else np.zeros((480, 270, 3), np.uint8) for f in fs]))
cv2.imwrite(sys.argv[1], np.vstack(rows))
