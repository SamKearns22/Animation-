"""R1 trial: the sheet's drawing helpers (fig, cast, page), shared by sheet.py and learn.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # R1 trial (scratch, not the kit)
import shapes as SH
import castsheet as CS, sitting as S
from PIL import Image, ImageDraw, ImageFont
import numpy as np
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
font = lambda n, b=False: ImageFont.truetype(FB if b else F, n)
SC = 0.42          # one scale for every figure on every page, so heights and widths compare


def fig(sp, PP, yaw=0, seated=False):
    tile = Image.new('RGBA', (1080, 1920), (255, 255, 255, 255))
    s_ = 0.5 * sp['height'] / 1.75
    j = S.pose(sp, 'upright') if seated else 0.0
    if seated:
        PP.V.person(tile, PP.B.Cam(2.0, 540, 470), 540, 840 - 928 * s_, s_, dict(sp), 0.0, yaw, j)
    else:
        PP.V.person(tile, PP.B.Cam(2.0, 540, 470), 540, 840 - 928 * s_, s_, dict(sp), 0.0, yaw)
    a = np.asarray(tile.convert('RGB'))
    x0, y0, x1, y1 = CS.box(a)
    assert y1 < 1915 and x0 > 2 and x1 < 1078, (sp['name'], yaw, (x0, y0, x1, y1))
    im = Image.fromarray(a)
    # keep the floor line: crop from the drawing's own feet; return with the foot position
    im = im.crop((x0, y0, x1, y1))
    return im.resize((max(1, int(im.width * SC)), max(1, int(im.height * SC))), Image.LANCZOS)


def cast(names, today=False, height=None):
    c0 = SH.load(names, height=height, today=today)
    return CS._setup('x', None, load=lambda f: c0)


def page(title, sub, rows, out):
    """rows: list of (row_label or None, [(label, image, shaded)])"""
    W, H = 1080, 1920
    pg = Image.new('RGB', (W, H), 'white')
    d = ImageDraw.Draw(pg)
    d.text((40, 30), title, fill=(20, 20, 20), font=font(54, True))
    d.text((40, 100), sub, fill=(90, 90, 90), font=font(30))
    y = 170
    rh = (H - y - 20) // len(rows)
    for row in rows:
        rl, cells = row[0], row[1]
        if rl:
            d.text((40, y + 4), rl, fill=(20, 20, 20), font=font(32, True))
        for k, line in enumerate(row[2] if len(row) > 2 else ()):
            d.text((40, y + 46 + 36 * k), line, fill=(170, 30, 30), font=font(28))
        n = len(cells)
        cw = W // n
        foot = y + rh - 70
        for i, (lab, im, shade) in enumerate(cells):
            cx = cw * i + cw // 2
            if shade:
                d.rounded_rectangle((cw * i + 8, y + 44, cw * (i + 1) - 8, y + rh - 8), 18, fill=(236, 236, 240))
            m = Image.fromarray(((np.abs(np.asarray(im).astype(int) - 255).sum(2) > 12) * 255).astype('uint8'))
            pg.paste(im, (cx - im.width // 2, foot - im.height), m)
            d.line((cw * i + 20, foot, cw * (i + 1) - 20, foot), fill=(200, 200, 200), width=2)
            tw = d.textlength(lab, font=font(36, True))
            d.text((cx - tw / 2, foot + 10), lab, fill=(20, 20, 20), font=font(36, True))
        y += rh
    pg.save(out, quality=92)


