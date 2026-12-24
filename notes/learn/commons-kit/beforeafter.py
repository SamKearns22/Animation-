"""beforeafter.py OLD.mp4 NEW.mp4 OUT.jpg : all fourteen shots, the old scene's picture over the new one's at the same moment (picture 53)."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__)); R = H + '/../../../'; sys.path.insert(0, R + 'source')
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import commons_scene as SC
ft = lambda n: ImageFont.truetype(R + 'source/fonts/DejaVuSans-Bold.ttf', n)
def at(f, t):
    c = cv2.VideoCapture(f); c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, im = c.read(); return cv2.resize(cv2.cvtColor(im, cv2.COLOR_BGR2RGB), (330, 587), interpolation=cv2.INTER_AREA)
rows = []
for k in range(0, 14, 5):
    a = []
    for i in range(k, k + 5):
        if i > 13: a.append(np.full((587 * 2 + 60, 340, 3), 250, np.uint8)); continue
        t = SC.start(i) + SC.SHOTS[i][1] * .6; bar = Image.new('RGB', (330, 44), (250, 248, 244)); ImageDraw.Draw(bar).text((6, 6), f'Shot {i + 1}', font=ft(26), fill=(50, 46, 44))
        a.append(np.hstack([np.vstack([np.array(bar), at(sys.argv[1], t), np.full((6, 330, 3), 250, np.uint8), at(sys.argv[2], t), np.full((10, 330, 3), 250, np.uint8)]), np.full((587 * 2 + 60, 10, 3), 250, np.uint8)]))
    rows.append(np.hstack(a))
g = np.vstack(rows); top = Image.new('RGB', (g.shape[1], 76), (250, 248, 244)); ImageDraw.Draw(top).text((12, 14), '53. House of Commons: before (top) and now (below)', font=ft(38), fill=(50, 46, 44))
Image.fromarray(np.vstack([np.array(top), g])).save(sys.argv[3], quality=88)
