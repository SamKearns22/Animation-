"""Acting chat 9: side-on brows before and after (worried, cross), both test heads at a medium shot (the picture sent
to Sam). python3 notes/learn/acting-library/browsheet.py OUT.png SCALE"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, '..', '..', '..', 'source')]
import facerange as FR, turnhead as TH, house_look as HL   # noqa: E402
from PIL import Image, ImageDraw, ImageFont                  # noqa: E402
out, scale = sys.argv[1], float(sys.argv[2])
new = (TH.SIDE_TIP, TH.SIDE_MID, TH.SIDE_MID_UP, TH.SIDE_OUT)
cols = [('resting', {}, True), ('worried, before', dict(frown=-0.06), False), ('worried, now', dict(frown=-0.06), True),
        ('cross, before', dict(frown=0.11), False), ('cross, now', dict(frown=0.11), True)]
tiles = []
for who, film, c in FR.HEADS:
    sp = FR.person(film, c)
    rest = FR.head_at(sp, 240, None, 'side')
    y0, y1, x0, x1 = FR.face_px(rest)
    r = (y1 - y0) * 3 // 10
    cx, cy = x1 - r, y0 + (y1 - y0) * 2 // 5
    row = []
    for name, d, on in cols:
        TH.SIDE_TIP, TH.SIDE_MID, TH.SIDE_MID_UP, TH.SIDE_OUT = new if on else (1.0, 0.0, 0.0, 0.0)
        im = FR.head_at(sp, 240, d, 'side').crop((cx - r, cy - r, cx + r, cy + r))
        row.append(im.resize((int(im.width * scale), int(im.height * scale))))
    tiles.append(row)
TH.SIDE_TIP, TH.SIDE_MID, TH.SIDE_MID_UP, TH.SIDE_OUT = new
w, h = tiles[0][0].size
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 20)
top = 34
sheet = Image.new('RGB', (w * len(cols), h * 2 + top), (236, 236, 236))
d = ImageDraw.Draw(sheet)
for k, (name, _, _) in enumerate(cols):
    d.text((k * w + 6, 6), name, fill=(20, 20, 20), font=font)
for r_, row in enumerate(tiles):
    for k, im in enumerate(row):
        sheet.paste(im, (k * w, top + r_ * h))
sheet = HL.for_sam(sheet).convert('RGB')      # rule S7: the paper look on the whole sheet as shown
sheet.save(out, quality=90)
print(sheet.size)
