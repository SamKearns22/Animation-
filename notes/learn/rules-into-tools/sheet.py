"""The before-and-after sheet for Sam: python3 notes/learn/rules-into-tools/sheet.py BEFORE_DIR AFTER_DIR OUT.jpg (cases.py's own strips, drawn with the tools before 24 Dec and now)."""
import sys
from PIL import Image, ImageDraw, ImageFont
ROWS = [('A mug picked up: out of thin air / off the desk', 'bottle-strip', (0, 3), (60, 60, 540, 620)), ('A chair to sit on: popped up / always there', 'chair', (0, 1), (0, 200, 480, 760)),
        ('Walking past someone: arm through her / clear', 'past', (1,), (180, 180, 540, 600)), ('A desk in the way: through it / round it', 'desk', (1, 2), (140, 270, 540, 737)),
        ('Kneeling: in one drawing / the whole way down', 'kneel', (1, 2), (140, 250, 540, 717)), ('Lifting a box: nothing there / the box', 'carry', (0, 3), (0, 250, 400, 717)),
        ('A stumble: jumps sideways first / starts where he stands', 'stumble', (0, 1), (140, 250, 540, 717)), ('"Looks down": eyes went up / eyes go down', 'look', (0,), (0, 100, 540, 730))]
a, b, out = sys.argv[1:]
F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', n)
W, H, TOP = 260, 300, 40
S = Image.new('RGB', (4 * W + 60, len(ROWS) * (H + TOP + 14) + 50), (250, 248, 242))
d = ImageDraw.Draw(S)
d.text((20, 10), 'BEFORE', fill=(170, 40, 40), font=F(28))
d.text((2 * W + 40, 10), 'NOW', fill=(30, 120, 60), font=F(28))
for r, (text, case, frames, box) in enumerate(ROWS):
    y = 50 + r * (H + TOP + 14)
    d.text((20, y + 6), text, fill=(30, 30, 30), font=F(21))
    for c, folder in enumerate((a, b)):
        im = Image.open(f'{folder}/{case}.png')
        for i, f in enumerate(frames):
            q = im.crop((f * 548 + box[0], box[1], f * 548 + box[2], box[3]))
            w = W if len(frames) == 2 else 2 * W + 4
            k = min(w / q.width, H / q.height)
            q = q.resize((int(q.width * k), int(q.height * k)), Image.LANCZOS)
            S.paste(q, (20 + c * (2 * W + 20) + i * (W + 4) + (w - q.width) // 2, y + TOP))
S.save(out, quality=90)
