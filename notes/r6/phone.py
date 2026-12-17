import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from heads import *
out = sys.argv[1]; picks = [a.split(':') for a in sys.argv[2:]]
k = 390 / 1080   # a 1080-wide frame on a phone about 390 points wide
cells = []
for film, who in picks:
    sp = cast(film)[who]
    for y in YAWS:
        im = body_small(sp, y)
        cells.append(im.resize((int(im.width * k), int(im.height * k)), Image.LANCZOS))
w, h = cells[0].size
sheet = Image.new('RGB', (w * 5, h * len(picks)), PAPER)
for i, c in enumerate(cells): sheet.paste(c, ((i % 5) * w, (i // 5) * h))
sheet.save(out, quality=90); print(sheet.size)
