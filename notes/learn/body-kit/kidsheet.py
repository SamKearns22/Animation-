"""The before and after picture of the children: python3 notes/learn/body-kit/kidsheet.py OUT.jpg OLDLINE OLDFACES NEWLINE NEWFACES (pictures of kidline.py and kidfaces.py)"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
o, l0, f0, l1, f1 = sys.argv[1:]; L0, F0, L1, F1 = [Image.open(p).convert('RGB') for p in (l0, f0, l1, f1)]
W = L1.width; h = L1.height // 3; cut = int(h * .06); BG = (222, 214, 200); font = ImageFont.load_default(54)
fit = lambda im: im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
R = [('BEFORE', fit(F0)), ('AFTER', fit(F1)), ('BEFORE', L0.crop((0, cut, W, h))), ('AFTER', L1.crop((0, cut, W, h))), ('AFTER, turned a little', L1.crop((0, h + cut, W, 2 * h))), ('AFTER, from the side', L1.crop((0, 2 * h + cut, W, 3 * h)))]
P = Image.new('RGB', (W, sum(r.height + 84 for _, r in R) + 70), BG); d = ImageDraw.Draw(P); y = 0
for i, a in enumerate(('5', '5', '8', '8', '11', '11', '15', '15')): d.text(((i + .5) * W / 8, 36), f'age {a}', (40, 36, 34), font=ImageFont.load_default(38), anchor='mm')
y = 64
for t, r in R: d.text((24, y + 10), t, (150, 50, 40) if t == 'BEFORE' else (30, 100, 60), font=font); P.paste(r, (0, y + 84)); y += r.height + 84
P.save(o, quality=90)
