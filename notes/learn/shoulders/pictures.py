"""The two pictures for Sam: 1 before, after and the references; 2 the pointing hands. pictures.py DIR_SHOTS DIR_OUT"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'); ft = lambda z: ImageFont.truetype(R + '/source/fonts/DejaVuSans-Bold.ttf', z)
op = lambda p: Image.open(p).convert('RGB')
def at(im, h): return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
def row(ims, h, lab, W, col=(60, 54, 50)):
    ims = [at(i, h) for i in ims]; g = 14; k = (W - g * (len(ims) + 1)) / sum(i.width for i in ims); ims = [i.resize((int(i.width * k), int(i.height * k)), Image.LANCZOS) for i in ims]
    o = Image.new('RGB', (W, ims[0].height + 74), (250, 248, 244)); d = ImageDraw.Draw(o); d.text((g, 14), lab, font=ft(36), fill=col); x = g; X = []
    for i in ims: o.paste(i, (x, 64)); X.append((x, i.width, i.height)); x += i.width + g
    return o, X
def stack(rs): 
    o = Image.new('RGB', (rs[0].width, sum(r.height for r in rs) + 14), (250, 248, 244)); y = 0
    for r in rs: o.paste(r, (0, y)); y += r.height
    return o
def ring(o, X, i, fx, fy, r, n):
    d = ImageDraw.Draw(o); x, w, h = X[i]; cx, cy = x + fx * w, 64 + fy * h
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(214, 30, 30), width=6); d.ellipse([cx + r * .5, cy - r * 1.3, cx + r * .5 + 50, cy - r * 1.3 + 50], fill=(214, 30, 30)); d.text((cx + r * .5 + 25, cy - r * 1.3 + 25), str(n), font=ft(32), fill='white', anchor='mm')
S, O = sys.argv[1:3]; W = 1800
b = op(R + '/references/shoulders/ours-before-25dec.jpg'); B = [b.crop(c) for c in ((0, 0, 717, 638), (718, 0, 1434, 638), (1436, 0, 2100, 638))]
sh = lambda d, t: op(f'{S}/{d}/n{t}.png').resize((1080, 1920), Image.LANCZOS)
s = lambda d, t, y, w=1080, x=0: sh(d, t).crop((x, y, x + w, y + round(w * .89)))
r1, X = row(B, 400, 'BEFORE', W, (190, 30, 30))
ring(r1, X, 1, .27, .54, 58, 1); ring(r1, X, 1, .93, .80, 62, 2); ring(r1, X, 0, .22, .16, 62, 3); ring(r1, X, 2, .42, .30, 70, 4)
r2, _ = row([s('s1', '2', 940), s('s1', '8', 958), s('s1', '28.2', 958)], 400, 'NOW, the same three shots', W, (30, 110, 50))
f = lambda n, c=None: (lambda i: i.crop([round(q * z) for q, z in zip(c, (i.width, i.height) * 2)]) if c else i)(op(f'{R}/references/shoulders/{n}.jpg'))
r3, _ = row([op(R + '/references/christmas-preach/sam-1-king-tree-fireplace.jpg').crop((165, 0, 440, 330)), f('bojack-horseman-suit-turnaround', (.20, .10, .345, .60)), f('simpsons-burns-standing', (0, 0, 1, .72)), f('american-dad-stan-standing', (.18, .15, .46, 1)), f('family-guy-carter-standing', (0, 0, 1, .72))], 400, 'WHO I MEASURED (5 of the 10)', W)
stack([r1, r2, r3]).save(O + '/shoulders-1-before-now.jpg', quality=90)
o, X = row([B[2].crop((0, 0, 664, 591)), sh('s1', '28.2').crop((180, 900, 1080, 1701)), sh('s2', '28.2').crop((180, 900, 1080, 1701))], 400, 'BEFORE                                 1                                          2', W)
stack([o]).save(O + '/shoulders-3-pointing.jpg', quality=90)
