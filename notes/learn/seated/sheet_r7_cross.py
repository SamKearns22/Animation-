"""R7 chat 18's before/after sheet for Sam (legs crossed): chat 17's drawing beside the fix, May, Kemi and Blair, the
knees close up (3x) with the old fault ringed, and the whole frame at phone size. Every tile's checks printed, and a
red corner on any tile a check flags. python3 notes/learn/seated/sheet_r7_cross.py OUT"""
import os, sys
sys.path.insert(0, 'source'); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'solid'))
sys.argv = sys.argv[:2] + ['body']
from PIL import Image, ImageDraw, ImageFont
import sheet_solid as SS
import solid_seat as SO
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
f1, f2, f3 = ImageFont.truetype(F, 44), ImageFont.truetype(F, 34), ImageFont.truetype(F, 26)
for w in SS.cast:
    SS.cast[w]['knee_cloth'] = True             # every new film's legs (people.NEW_FILM_KEYS)
CLOSE = (300, 1320, 540, 1560)                  # the crossing, from the knees down past the under knee
RING = {'may': (397, 1459), 'blair': (419, 1418)}


def shots(who, fix):
    SO.CROSS_FIX = fix
    full, chk = SS.tile(who, -45, 'cross, knee over knee', full=True)
    SO.CROSS_FIX = True
    flag = [k for k in ('stray ink', 'knee', 'crossed line') if chk.get(k)]
    close = full.crop(CLOSE).resize((720, 720), Image.LANCZOS)
    d = ImageDraw.Draw(close)
    if not fix and who in RING:
        x, y = RING[who]
        x, y = (x - CLOSE[0]) * 3, (y - CLOSE[1]) * 3
        d.ellipse((x - 70, y - 70, x + 70, y + 70), outline=(230, 0, 0), width=6)
    if flag:
        d.polygon([(0, 0), (90, 0), (0, 90)], fill=(220, 0, 0))
    phone = full.crop((0, 380, 1080, 1840)).resize((532, 720), Image.LANCZOS)
    return close, phone, flag, chk


rows = (('may', 'May'), ('kemi', 'Kemi'), ('blair', 'Blair'))
W, H = 180 + 2 * 740 + 20 + 552, 150 + 3 * 760
page = Image.new('RGB', (W, H), 'white')
d = ImageDraw.Draw(page)
d.text((20, 14), 'Legs crossed: the line between the legs', fill='black', font=f1)
for x, t in ((180, 'BEFORE (close up)'), (920, 'AFTER (close up)'), (1680, 'AFTER, phone size')):
    d.text((x, 86), t, fill=(150, 20, 20) if 'BEFORE' in t else (20, 110, 40), font=f2)
for r, (who, name) in enumerate(rows):
    y = 150 + r * 760
    d.text((20, y + 340), name, fill='black', font=f2)
    b, _, bf, bc = shots(who, False)
    a, ph, af, ac = shots(who, True)
    page.paste(b, (180, y)); page.paste(a, (920, y)); page.paste(ph, (1680, y))
    print(name, 'before flags:', bf, {k: bc[k] for k in bf}, '| after flags:', af, {k: ac[k] for k in af})
page = page.resize((page.width * 2 // 3, page.height * 2 // 3), Image.LANCZOS)
page.save(sys.argv[1], quality=88)
print(sys.argv[1], os.path.getsize(sys.argv[1]) // 1024, 'KB')
