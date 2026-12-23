"""Whole heads large, any people at any yaws (Sam's notes 6 to 8, 23 Dec): head_sheet.py OUT names yaws [cols]"""
import sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'source'))
import patriot_christmas_cast as C
from PIL import Image
B = C.B; C.cast()
names = sys.argv[2].split(','); yaws = [int(v) for v in sys.argv[3].split(',')]
cols = int(sys.argv[4]) if len(sys.argv) > 4 else len(yaws)
W, H = 400, 460
n = len(names) * len(yaws)
S = Image.new('RGB', (W * cols, H * ((n + cols - 1) // cols)))
B.SS = 2
i = 0
for nme in names:
    for y in yaws:
        im = B.canvas((232, 228, 220)); sp, j = C.who(nme)
        C.V.person(im, B.Cam(1.0, 540, 960), 540, 900, 1.25, sp, 0.0, y, j)
        q = im.convert('RGB').crop((680, 980, 1480, 1900)).resize((W, H), 1)
        S.paste(q, (i % cols * W, i // cols * H)); i += 1
S.save(sys.argv[1])
