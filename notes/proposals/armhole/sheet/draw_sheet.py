"""Armpit line, 17 Dec chat 2: the before/after sheet redrawn with the line as built now (rises from the armpit into
the shoulder and fades, never over the arm's top). Today on top, new below; five views. Run from the repo root:
python3 notes/proposals/armhole/sheet/draw_sheet.py OUT.jpg"""
import sys
sys.path.insert(0, 'source')
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import body as B
import moves
import people
import views as V

B.SS = 2
H = people.load('huangderful')
C = people.load('coplifting')
cast = {'barlow': H['barlow'], 'manager': C['manager'], 'robber': C['robber']}
people.install(cast)
BG = (226, 222, 214)
cam = B.Cam(1.0, 540, 960)
CHEST = float(sys.argv[2]) if len(sys.argv) > 2 else 0.6
UP = float(sys.argv[3]) if len(sys.argv) > 3 else -0.3   # B ends this far above the joint (arm half-widths)
COLS = [('Suit, front', 'barlow', 0, False), ('Woman, front', 'manager', 0, False),
        ('Suit, turned', 'barlow', 45, False), ('Woman, side on', 'manager', 90, False),
        ('Hoodie, seated', 'robber', 0, True)]


def draw(name, yaw, seated, on, chest=0.0):
    import limbs
    limbs.CAP['chest'] = chest
    limbs.CAP['up'] = UP if chest else 0.1
    sp = dict(cast[name], one_line=True, armhole=on)
    img = B.canvas(BG)
    j = moves.seated(sp) if seated else V.standing(sp)
    V.person(img, cam, 540, 700, 1.0, sp, 0.0, yaw, j)
    return img.convert('RGB')


def box(img):
    a = np.abs(np.asarray(img).astype(int) - np.array(BG)).sum(2) > 20
    rows = np.flatnonzero(a.any(1))
    w = a.sum(1)
    top = rows[0]
    half = rows[0] + (rows[-1] - rows[0]) // 2
    sh = top + int(np.argmax(w[top:half] > 0.75 * w[top:half].max()))    # the shoulders' row
    cols = np.flatnonzero(a[sh:sh + 500].any(0))
    return cols[0] - 30, sh - 120, cols[-1] + 30, sh + 620


tiles = {}
for title, name, yaw, seated in COLS:
    old, new = draw(name, yaw, seated, False), draw(name, yaw, seated, True)
    alt = draw(name, yaw, seated, True, CHEST)
    b = box(old)
    if yaw == 90:                     # side on the head is the widest part up top: drop to the shoulder and arm
        b = (b[0] - 60, b[1] + 480, b[2] + 60, b[3] + 480)
    tiles[title] = [im.crop(b) for im in (old, new, alt)]
TH = 360
scaled = {k: [t.resize((int(t.width * TH / t.height), TH), Image.LANCZOS) for t in v] for k, v in tiles.items()}
W = sum(v[0].width for v in scaled.values()) + 20 * (len(scaled) + 1)
try:
    f1 = ImageFont.truetype('DejaVuSans-Bold.ttf', 40)
    f2 = ImageFont.truetype('DejaVuSans-Bold.ttf', 26)
except OSError:
    f1 = f2 = ImageFont.load_default()
sheet = Image.new('RGB', (W, 140 + 3 * (TH + 70) + 60), 'white')
d = ImageDraw.Draw(sheet)
d.text((20, 15), 'The arm where it meets the shoulder', font=f1, fill=(20, 20, 20))
d.text((20, 70), 'Today; then A: the line from the armpit rises into the shoulder and fades; B: it turns into the chest'
       ' and fades', font=f2, fill=(90, 90, 90))
for r, lab in enumerate(('Today', 'A: into the shoulder', 'B: into the chest')):
    y = 130 + r * (TH + 70)
    d.text((20, y), lab, font=f1, fill=(160, 30, 30))
    x = 20
    for k, v in scaled.items():
        sheet.paste(v[r], (x, y + 55))
        if r == 2:
            d.text((x, y + 60 + TH), k, font=f2, fill=(20, 20, 20))
        x += v[r].width + 20
sheet.save(sys.argv[1], quality=90)
print(sheet.size)
