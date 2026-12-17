"""R6 build chat 1: Sam's before/after sheet. Each person: today's turned head (the old drawing, kept by finished
films) above the new one, side on, three-quarter behind and behind; then whole figures at phone size.
python3 notes/r6/beforeafter.py OUT.jpg film:who:label ..."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from heads import *
import textwrap
YS = (45, 90, 135, 180)
out, picks = sys.argv[1], [a.split(':', 2) for a in sys.argv[2:]]
fb, fs = ImageFont.truetype(FONT, 40), ImageFont.truetype(FONT, 30)
W = 1080
C = {}
blocks = []
for film, who, label in picks:
    if film not in C:
        C[film] = P.install(dict(P.load(film))); B.SS = 1
    sp = C[film][who]
    rows = []
    for new in (False, True):
        cells = [head_crop(dict(sp, turned_r6=new), y) for y in YS]
        cw = W // len(YS)
        cells = [c.resize((cw, int(c.height * cw / c.width)), Image.LANCZOS) for c in cells]
        r = Image.new('RGB', (W, cells[0].height), PAPER)
        for i, c in enumerate(cells): r.paste(c, (i * cw, 0))
        rows.append(r)
    hh = 60
    b = Image.new('RGB', (W, hh + 2 * rows[0].height + 20), (255, 255, 255))
    d = ImageDraw.Draw(b)
    d.text((16, 10), label, fill=(20, 20, 20), font=fb)
    b.paste(rows[0], (0, hh)); b.paste(rows[1], (0, hh + rows[0].height + 8))
    d.text((12, hh + 6), 'before', fill=(170, 30, 30), font=fs)
    d.text((12, hh + rows[0].height + 14), 'after', fill=(20, 120, 40), font=fs)
    blocks.append(b)
k = 390 / 1080
figs = []
for film, who, label in picks[:3]:
    sp = C[film][who]
    for new in (False, True):
        for y in (135, 180):
            im = body_small(dict(sp, turned_r6=new), y)
            figs.append(im.resize((int(im.width * k * 1.4), int(im.height * k * 1.4)), Image.LANCZOS))
fw, fh = figs[0].size
per = 4
fr = Image.new('RGB', (W, 70 + fh * len(picks[:3])), (255, 255, 255))
d = ImageDraw.Draw(fr)
d.text((16, 10), 'Whole figures at phone size: before (left pair), after (right pair)', fill=(20, 20, 20), font=fs)
for i, c in enumerate(figs):
    row, col = i // per, i % per
    fr.paste(c, (int(col * W / per + (W / per - fw) / 2), 70 + row * fh))
blocks.append(fr)
H = sum(b.height for b in blocks)
sheet = Image.new('RGB', (W, H), (255, 255, 255)); y = 0
for b in blocks: sheet.paste(b, (0, y)); y += b.height
sheet.save(out, quality=84); print(sheet.size)
