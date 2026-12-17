import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from heads import *
C = {}
def sp(fw):
    f, w = fw.split(':')
    if f not in C: C[f] = cast(f)
    return C[f][w]
def h(fw, y): return head_crop(sp(fw), y)
film = Image.open('' + sys.argv[2] + '')
PANELS = [
 ('1', 'Glasses lose their arms when turned', 'Invented people (left): lenses float, no arm to the ear. Famous heads (right) already have arms.',
  [(h('blessed:juror8', 90), 'now'), (h('brexit-is-done:kemi', 90), 'how it should be')]),
 ('2', 'A strip of face runs up to the crown', 'Three-quarter from behind: a skin strip up the far side, like a mask.',
  [(h('disgraced:huw', 135), ''), (h('huangderful:barlow', 135), '')]),
 ('3', 'Bald men: a band like a blindfold', 'From behind, the hair band sits on more head below it, so it reads as a blindfold or a beard wrapped round.',
  [(h('blessed:inmate2', 180), ''), (h('huangderful:dunmore', 180), '')]),
 ('4', 'The neck is long from behind', 'The head is drawn down to chin height from behind, so the neck starts too high. Left: Patriot 5. Right: front and back.',
  [(film, 'The Patriot 5'), (h('coplifting:officer1', 0), 'front'), (h('coplifting:officer1', 180), 'back')]),
 ('5', 'Hair goes flat from the side and back', 'The front hair\'s shape and strands are lost: one flat colour with a straight cut at the bottom.',
  [(h('brexit-is-done:may', 0), 'front'), (h('brexit-is-done:may', 180), 'back'), (h('disgraced:huw', 180), 'back')]),
 ('6', 'White hair loses its outline', 'On a pale background the hair\'s ink line is left out (snow, offices).',
  [(h('huangderful:barlow', 180), ''), (h('huangderful:barlow', 90), '')]),
 ('7', 'Small: side-on mouths and beards', 'Closed lips poke out like a beak; a beard ends in a hard corner below the jaw.',
  [(h('coplifting:robber', 90), ''), (h('coplifting:officer2', 90), '')]),
]
W = 1080
fb, fs = ImageFont.truetype(FONT, 46), ImageFont.truetype(FONT, 32)
import textwrap
blocks = []
for n, title, cap, ims in PANELS:
    gap = 14
    cw = (W - gap * (len(ims) + 1)) // len(ims)
    row = []
    for im, lab in ims:
        k = cw / im.width; row.append((im.resize((cw, int(im.height * k)), Image.LANCZOS), lab))
    rh = max(r[0].height for r in row)
    lines = textwrap.wrap(cap, 52)
    hh = 70 + 40 * len(lines) + 10
    b = Image.new('RGB', (W, hh + rh + 50 + 30), (255, 255, 255))
    d = ImageDraw.Draw(b)
    d.text((20, 14), f'{n}. {title}', fill=(160, 20, 20), font=fb)
    for i, l in enumerate(lines): d.text((20, 72 + 40 * i), l, fill=(0, 0, 0), font=fs)
    for i, (im, lab) in enumerate(row):
        x = gap + i * (cw + gap); b.paste(im, (x, hh))
        if lab: d.text((x + 6, hh + rh + 6), lab, fill=(60, 60, 60), font=fs)
    d.line((0, b.height - 4, W, b.height - 4), fill=(180, 180, 180), width=4)
    blocks.append(b)
H = sum(b.height for b in blocks)
sheet = Image.new('RGB', (W, H), (255, 255, 255)); y = 0
for b in blocks: sheet.paste(b, (0, y)); y += b.height
sheet.save(sys.argv[1], quality=85); print(sheet.size)
