"""Montage helper: python3 montage.py DIR PERSON OUT [crop: full|shoulders]"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
d, who, out = sys.argv[1:4]
mode = sys.argv[4] if len(sys.argv) > 4 else 'full'
keys = ['0', '45', '90', '135', '180', '0_seat']
labs = ['front', 'turned', 'side on', 'turned away', 'back', 'seated']
BG = np.array([226, 222, 214])
rows = []
for v in ('old', 'new'):
    rows.append([Image.open(f'{d}/{who}_{k}_{v}.png').convert('RGB') for k in keys])
tiles = []
for i in range(len(keys)):
    pair = [rows[0][i], rows[1][i]]
    a = np.zeros(pair[0].size[::-1], bool)
    for im in pair:
        a |= np.abs(np.asarray(im).astype(int) - BG).sum(2) > 20
    r = np.flatnonzero(a.any(1)); c = np.flatnonzero(a.any(0))
    if mode == 'full':
        b = (c[0] - 20, r[0] - 20, c[-1] + 20, r[-1] + 20)
    else:   # shoulders to hips
        b = (c[0] - 20, 1500, c[-1] + 20, 2700)
    tiles.append([im.crop(b) for im in pair])
TH = 560 if mode == 'full' else 420
f = ImageFont.truetype('DejaVuSans-Bold.ttf', 26)
sc = [[t.resize((max(1, int(t.width * TH / t.height)), TH), Image.LANCZOS) for t in p] for p in tiles]
W = sum(p[0].width + 12 for p in sc) + 110
S = Image.new('RGB', (W, 2 * TH + 70), 'white')
dr = ImageDraw.Draw(S)
for r_, lab in enumerate(('Today', 'New')):
    dr.text((8, 10 + r_ * (TH + 25) + TH // 2), lab, font=f, fill=(160, 30, 30))
    x = 110
    for i, p in enumerate(sc):
        S.paste(p[r_], (x, 10 + r_ * (TH + 25)))
        if r_ == 1:
            dr.text((x, 2 * TH + 38), labs[i], font=f, fill=(80, 80, 80))
        x += p[0].width + 12
S.save(out, quality=88)
print(S.size)
