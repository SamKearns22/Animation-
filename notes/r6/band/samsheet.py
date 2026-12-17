"""R6 fix chat 3: Sam's sheet. The bald ring before (left) and now (right): from behind, three-quarter behind, the
front, and at phone size."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from heads import *
import turnhead as TH
F = ImageFont.truetype(FONT, 26)


import pickle
BEFORE = sys.argv[2] if len(sys.argv) > 2 else None   # the check chat's drawings, made from the code before this fix
OLDS = {k: Image.frombytes(*v) for k, v in pickle.load(open(BEFORE, 'rb')).items()} if BEFORE else {}


def look(film, who, yaw, new, small=False):
    os.environ['R6'] = '1'
    im = (body_small(cast(film)[who], yaw) if small else head_crop(cast(film)[who], yaw)) if new else \
        OLDS[(who, 's' if small else yaw)].convert('RGB')
    if small:
        k = 390 / 1080
        return im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS)
    return im.resize((300, 292))


rows = []
for film, who, name in (('huangderful', 'dunmore', 'Dunmore'), ('blessed', 'inmate2', 'Inmate 2')):
    rows.append((f'{name}: from behind, three-quarter behind, front (before | now)',
                 [look(film, who, y, n) for y in (180, 135, 0) for n in (False, True)]))
W, H = 300, 292
sheet = Image.new('RGB', (W * 6, 40 + len(rows) * (H + 44) + 44 + 380), PAPER)
d = ImageDraw.Draw(sheet)
d.text((10, 6), 'Bald ring: each pair is before | now', fill=(80, 80, 80), font=F)
y = 40
for lab, ims in rows:
    d.text((10, y + 8), lab, fill=(0, 0, 0), font=F); y += 44
    for i, im in enumerate(ims):
        sheet.paste(im, (i * W, y))
    y += H
d.text((10, y + 8), 'Phone size, from behind (before | now, each man)', fill=(0, 0, 0), font=F); y += 44
x = 0
for film, who in (('huangderful', 'dunmore'), ('blessed', 'inmate2')):
    for n in (False, True):
        im = look(film, who, 180, n, small=True)
        sheet.paste(im, (x, y)); x += im.width + 20
sheet = sheet.crop((0, 0, W * 6, y + 360))
sheet.save(sys.argv[1], quality=88); print(sheet.size)
