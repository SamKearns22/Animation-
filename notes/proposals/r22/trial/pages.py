"""R22 trial pages for Sam: p1 whole people (today above, new below, six views), p2 close-ups of the shoulder
(front, turned, side on). python3 notes/proposals/r22/trial/pages.py RENDERDIR OUTDIR"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
d, od = sys.argv[1:3]
PEOPLE = [('suit', 'Suit'), ('woman', 'Woman, polo'), ('heavy', 'Heavy, hi-vis'), ('hoodie', 'Hoodie'),
          ('dress', 'Dress')]
BG = np.array([226, 222, 214])
f1 = ImageFont.truetype('DejaVuSans-Bold.ttf', 34)
f2 = ImageFont.truetype('DejaVuSans-Bold.ttf', 22)
f4 = ImageFont.truetype('DejaVuSans-Bold.ttf', 18)
f3 = ImageFont.truetype('DejaVuSans.ttf', 24)


def ims(who, key):
    return [Image.open(f'{d}/{who}_{key}_{v}.png').convert('RGB') for v in ('old', 'new')]


def box(pair, rows=None):
    a = np.zeros(pair[0].size[::-1], bool)
    for im in pair:
        a |= np.abs(np.asarray(im).astype(int) - BG).sum(2) > 20
    r = np.flatnonzero(a.any(1)); c = np.flatnonzero(a.any(0))
    if rows:
        return (c[0] - 20, rows[0], c[-1] + 20, rows[1])
    return (c[0] - 20, r[0] - 20, c[-1] + 20, r[-1] + 20)


def page(views, rows, TH, title, sub, out):
    blocks = []
    for who, lab in PEOPLE:
        tiles = []
        for key, vl in views:
            pair = ims(who, key)
            b = box(pair, rows)
            tiles.append([t.crop(b).resize((max(1, int((b[2] - b[0]) * TH / (b[3] - b[1]))), TH), Image.LANCZOS)
                          for t in pair])
        blocks.append((lab, tiles))
    W = max(sum(t[0].width + 10 for t in tl) for _, tl in blocks) + 110
    Hh = 130 + len(blocks) * (2 * TH + 80) + 40
    S = Image.new('RGB', (W, Hh), 'white')
    dr = ImageDraw.Draw(S)
    dr.text((14, 12), title, font=f1, fill=(20, 20, 20))
    dr.text((14, 58), sub, font=f3, fill=(80, 80, 80))
    y = 110
    for lab, tl in blocks:
        dr.text((14, y), lab, font=f2, fill=(160, 30, 30))
        y += 34
        for r, rl in enumerate(('Today', 'New')):
            dr.text((10, y + TH // 2 - 12), rl, font=f2, fill=(20, 20, 20))
            x = 110
            for (key, vl), t in zip(views, tl):
                S.paste(t[r], (x, y))
                if r == 1:
                    dr.text((x, y + TH + 2), vl, font=f4, fill=(90, 90, 90))
                x += t[r].width + 10
            y += TH + 6
        y += 40
    S.save(out, quality=88)
    print(out, S.size)


V6 = [('0', 'front'), ('45', 'turned'), ('90', 'side'), ('135', 'away'), ('180', 'back'), ('0_seat', 'seated')]
page(V6, None, 330, 'The new arm, whole people',
     'Today above, new below. Circle hands kept.',
     f'{od}/p1-whole.jpg')
page([('0', 'front'), ('45', 'turned'), ('90', 'side on'), ('180', 'back')], (1580, 2560), 300,
     'The new arm, close up', 'Today above, new below.', f'{od}/p2-close.jpg')
