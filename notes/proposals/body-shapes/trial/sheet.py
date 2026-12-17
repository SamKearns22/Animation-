import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # R1 trial (scratch, not the kit)
import shapes as SH
SH.install()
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


O = SH.OUTD
tc, PP = cast([], today=True)
men = ['m_slim', 'm_average', 'm_fit', 'm_athletic', 'm_stocky', 'm_heavy', 'm_older']
wom = list(SH.W)
mc, PP = cast(men)
cells_m = [(SH.ALL[n]['label'], fig(mc[n], PP), False) for n in men]
today_m = ('Today', fig(tc['today_m'], PP), True)
page('Men: seven body shapes', 'Grey: today\'s one man. All 1.80 m, same suit',
     [(None, [today_m] + cells_m[:3]), (None, cells_m[3:])], f'{O}/p1-men.jpg')
wc, PP = cast(wom)
cells_w = [(SH.ALL[n]['label'], fig(wc[n], PP), False) for n in wom]
today_w = ('Today', fig(tc['today_w'], PP), True)
page('Women: eight body shapes', 'Grey: today\'s woman (the same as Hourglass). All 1.68 m',
     [(None, [today_w] + cells_w[:4]), (None, cells_w[4:])], f'{O}/p2-women.jpg')
NOTES = {'m_heavy': ['Not right yet: front on his shoulders are a stiff', 'box; seated he goes back to average width;', 'his legs stay thin; side on the arm hides the belly'],
         'w_pear': ['Not right yet: turned, side on and seated', 'her hips are lost']}
rows = []
for n in NOTES:
    c = mc if n in mc else wc
    sp = c[n]
    rows.append((f"{SH.ALL[n]['label']} {'man' if n in mc else 'woman'}: drawn from one description",
                 [('Front', fig(sp, PP, 0), False), ('Turned', fig(sp, PP, 45), False), ('Side', fig(sp, PP, 90), False),
                  ('Seated', fig(sp, PP, 45, seated=True), False)], NOTES[n]))
page('Turned and seated', 'Each shape is drawn from the same few numbers', rows, f'{O}/p3-turned-seated.jpg')
cells = []
for h in (1.62, 1.80, 1.95):
    hc, PP = cast(['m_fit'], height=h)
    cells.append((f'{h:.2f} m', fig(hc['m_fit'], PP), False))
cells2 = []
for h in (1.52, 1.68, 1.82):
    hc, PP = cast(['w_hourglass'], height=h)
    cells2.append((f'{h:.2f} m', fig(hc['w_hourglass'], PP), False))
page('Tall and short', 'Height is its own setting: any shape at any height', [('Athletic man', cells), ('Hourglass woman', cells2)],
     f'{O}/p4-heights.jpg')
print('done')
