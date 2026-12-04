"""Acting chat 9: the far cheek's swell, before and after, both test heads turned at a medium shot (the picture sent
to Sam). python3 notes/learn/acting-library/cheeksheet.py OUT.png SCALE (0.8 sent; 0.44 phone size)."""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, '..', '..', '..', 'source')]
import facerange as FR, turnhead as TH, house_look as HL
from PIL import Image, ImageDraw, ImageFont
out, scale = sys.argv[1], float(sys.argv[2])
keep = TH.cheek_swell
cols = [('resting', {}, True), ('smirk, before', dict(smirk=1.3), False), ('smirk, now', dict(smirk=1.3), True)]
tiles = []
for who, film, c in FR.HEADS:
    sp = FR.person(film, c)
    rest = FR.head_at(sp, 240, None, 'three')
    y0, y1, x0, x1 = FR.face_px(rest)
    cx, cy, r = (x0 + x1) // 2, (y0 + y1) // 2, (y1 - y0) // 2 + 30
    row = []
    for name, d, on in cols:
        TH.cheek_swell = keep if on else (lambda *a, **k: None)
        im = FR.head_at(sp, 240, d, 'three').crop((cx - r, cy - r, cx + r, cy + r))
        row.append(im.resize((int(im.width * scale / 2), int(im.height * scale / 2))))   # canvas is 2x the frame
    tiles.append(row)
TH.cheek_swell = keep
w, h = tiles[0][0].size
try:
    font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', max(12, int(28 * scale)))
except Exception:
    font = None
top = int(40 * scale) + 10
sheet = Image.new('RGB', (w * 3, h * 2 + top), (236, 236, 236))
d = ImageDraw.Draw(sheet)
for k, (name, _, _) in enumerate(cols):
    d.text((k * w + 8, 6), name, fill=(20, 20, 20), font=font)
for r_, row in enumerate(tiles):
    for k, im in enumerate(row):
        sheet.paste(im, (k * w, top + r_ * h))
sheet = HL.for_sam(sheet).convert('RGB')      # rule S7: the paper look on the whole sheet as shown
sheet.save(out, quality=90)
print(sheet.size)
