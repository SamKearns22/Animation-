"""Coplifting story post (Sam, 20 Dec): a still of the opening shot (the two officers arrive), no subtitles, with
Sam's words in the cranberry lettering (add_title.py style), placed on the ceiling between the story bar and the
Greggs sign. Rule 103: drawn from the finished film's saved copy (save e9ea63a72), not the live code:

    git worktree add --detach /tmp/freeze/film_coplifting e9ea63a72
    cd /tmp/freeze/film_coplifting && python3 /home/user/Animation-/source/coplifting_story.py 0.3 OUT.jpg
"""
import sys
sys.path.insert(0, 'source')
import coplifting as C, house_look
from PIL import Image, ImageFont
import importlib.util
spec = importlib.util.spec_from_file_location('add_title', '/home/user/Animation-/source/add_title.py')
AT = importlib.util.module_from_spec(spec); spec.loader.exec_module(AT)
t = float(sys.argv[1]); out = sys.argv[2]
pic = house_look.apply(C.picture(t)).convert('RGB').resize((1080, 1920), Image.LANCZOS).convert('RGBA')
rows = [('FIRST 100K VIDEO', 118), ('THANK U SHOPLIFTERS', 72), ('& GREGGS STAFF', 72), ('I OWE U EVERYTHING', 72)]
lays = []
for text, size in rows:
    while True:
        f = ImageFont.truetype(AT.FONT, size)
        lay = AT._line(text, f, max(3, int(size * 0.075)), AT.CRANBERRY)
        lay = lay.resize((int(lay.width * 1.2), lay.height), Image.LANCZOS)
        if lay.width <= 900: break
        size = int(size * 0.95)
    lays.append(lay)
gap = 8
total = sum(l.height for l in lays) + gap * (len(lays) - 1)
y = int(240 + (690 - 240 - total) / 2)          # between the story bar (top ~270) and the heads/sign (~730)
top = y
for i, lay in enumerate(lays):
    pic.alpha_composite(lay, (int(540 - lay.width / 2), y))
    y += lay.height + gap + (10 if i == 0 else 0)
print('text from', top, 'to', y - gap)
pic.convert('RGB').save(out, quality=92)
