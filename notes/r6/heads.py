"""R6 analysis: draw chosen kit people's heads in every turned view (scratch, not project code)."""
import sys, os, json
sys.path.insert(0, '/home/user/Animation-/source')
from PIL import Image, ImageDraw, ImageFont
import people as P, people_parts as PP
B, V = PP.B, PP.V
from satire_style import install_circle_hands
install_circle_hands(B)
PAPER = (232, 228, 222)
YAWS = (0, 45, 90, 135, 180)
FONT = '/home/user/Animation-/source/fonts/DejaVuSans-Bold.ttf'

def cast(film):
    c = P.install(dict(P.load(film))); B.SS = 1
    if os.environ.get('R6') is not None:          # R6=1: the new turned heads forced on (R6=0: off) for a finished film's people
        for sp in c.values():
            sp['turned_r6'] = os.environ['R6'] == '1'
    return c

def tile(sp, yaw, s, neck=1100):
    im = Image.new('RGBA', (1080, 1920), PAPER + (255,))
    V.person(im, B.Cam(1.0, 540, 960), 540, neck, s, dict(sp), 0.0, yaw, V.standing(sp))
    return im.convert('RGB')

def head_crop(sp, yaw, s=1.8):
    im = tile(sp, yaw, s)
    return im.crop((int(540 - 190 * s), int(1100 - 330 * s), int(540 + 190 * s), int(1100 + 40 * s)))

def body_small(sp, yaw, s=0.62):
    im = tile(sp, yaw, s, neck=int(1540 - 928 * s))
    return im.crop((350, 600, 730, 1560))

if __name__ == '__main__':
    out, picks = sys.argv[1], [a.split(':') for a in sys.argv[2:]]
    rows = []
    for film, who in picks:
        sp = cast(film)[who]
        heads = []
        for y in YAWS:
            try: heads.append(head_crop(sp, y))
            except Exception as e:
                print('FAIL', film, who, y, repr(e)[:200]); heads.append(Image.new('RGB', (684, 666), (255, 0, 0)))
        rows.append((f'{film}:{who}', heads))
    w, h = rows[0][1][0].size
    sheet = Image.new('RGB', (w * 5, (h + 50) * len(rows)), PAPER)
    d = ImageDraw.Draw(sheet); f = ImageFont.truetype(FONT, 34)
    for r, (lab, hs) in enumerate(rows):
        d.text((10, r * (h + 50) + 8), lab, fill=(0, 0, 0), font=f)
        for i, im in enumerate(hs): sheet.paste(im, (i * w, r * (h + 50) + 50))
    sheet.save(out, quality=88); print('wrote', out, sheet.size)
