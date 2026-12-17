"""R22 learning step: today's people, whole body, from every side (no code changed). Run from the repo root:
python3 notes/proposals/r22/today/draw_today.py OUT.jpg"""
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
cast = {'man (polo)': C['officer2'], 'woman (polo)': C['manager'], 'heavy (stout)': C['officer1'],
        'suit': H['barlow'], 'hoodie': C['robber']}
people.install({k.split()[0]: v for k, v in cast.items()})
BG = (226, 222, 214)
cam = B.Cam(1.0, 540, 960)
VIEWS = [('front', 0, False), ('3/4', 45, False), ('side', 90, False), ('3/4 back', 135, False),
         ('back', 180, False), ('seated', 0, True), ('seated side', 90, True)]


def draw(sp, yaw, seated):
    img = B.canvas(BG)
    j = moves.seated(sp) if seated else V.standing(sp)
    V.person(img, cam, 540, 820, 1.0, sp, 0.0, yaw, j)
    return img.convert('RGB')


def crop(img):
    a = np.abs(np.asarray(img).astype(int) - np.array(BG)).sum(2) > 20
    r = np.flatnonzero(a.any(1)); c = np.flatnonzero(a.any(0))
    return img.crop((c[0] - 20, r[0] - 20, c[-1] + 20, r[-1] + 20))


if __name__ == '__main__':
    TH = 420
    rows = []
    for who, sp in cast.items():
        row = []
        for lab, yaw, seated in VIEWS:
            t = crop(draw(sp, yaw, seated))
            t = t.resize((max(1, int(t.width * TH / t.height)), TH), Image.LANCZOS)
            row.append((lab, t))
        rows.append((who, row))
    f = ImageFont.truetype('DejaVuSans-Bold.ttf', 24)
    W = max(sum(t.width + 15 for _, t in r) for _, r in rows) + 200
    sheet = Image.new('RGB', (W, len(rows) * (TH + 50) + 20), 'white')
    d = ImageDraw.Draw(sheet)
    for i, (who, row) in enumerate(rows):
        y = 10 + i * (TH + 50)
        d.text((10, y + TH // 2), who, font=f, fill=(0, 0, 0))
        x = 190
        for lab, t in row:
            sheet.paste(t, (x, y)); d.text((x, y + TH + 5), lab, font=f, fill=(90, 90, 90)); x += t.width + 15
    sheet.save(sys.argv[1], quality=88)
    print(sheet.size)
