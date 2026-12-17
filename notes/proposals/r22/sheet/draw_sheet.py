"""R22 learning sheet: today's drawing (sleeves red, body blue) beside the measured 3D body at the same shoulder width,
five views, three builds. Uses the renders saved by measure.py and measured/mh_views.py. No film code changed.
python3 notes/proposals/r22/sheet/draw_sheet.py OUT.jpg"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

D = 'notes/proposals/r22/'
PAIRS = [('Man', 'man', 'man'), ('Woman', 'woman', 'woman'), ('Heavy man', 'stout', 'heavy_man')]
VIEWS = [(0, 'front'), (45, 'turned'), (90, 'side on'), (135, 'turned away'), (180, 'back')]
RED3, BLUE3 = np.array([204, 84, 64]), np.array([158, 179, 204])


def load3d(name, yaw):
    a = np.asarray(Image.open(f'{D}measured/{name}_{yaw}.png').convert('RGB')).astype(int)
    out = np.full(a.shape, 255, np.uint8)
    out[np.abs(a - BLUE3).sum(2) < 60] = (40, 90, 220)
    out[np.abs(a - RED3).sum(2) < 60] = (220, 40, 40)
    return Image.fromarray(out)


def fig(img):
    return np.abs(np.asarray(img).astype(int) - 255).sum(2) > 40


def shoulder(img):
    """(width, top row of the shoulders, centre column) from a front view, below the neck."""
    f = fig(img)
    rows = np.flatnonzero(f.any(1))
    w = np.array([np.ptp(np.flatnonzero(r)) if r.any() else 0 for r in f])
    top = rows[0]
    # the shoulders: the first row (going down) where the width jumps past 1.6x the neck's
    neck = np.median(w[top + int(0.15 * (rows[-1] - top)): top + int(0.2 * (rows[-1] - top))])
    sh = next(r for r in range(top, rows[-1]) if w[r] > 0)
    for r in range(top + 10, rows[-1]):
        if w[r] > 2.2 * min(w[top + 5:r].min(), 1e9) and w[r] > 0.5 * w.max():
            sh = r; break
    band = w[sh: sh + int(0.12 * (rows[-1] - top))]
    c = np.flatnonzero(f[sh + 40]); return band.max(), sh, (c[0] + c[-1]) / 2


def band_w(img, top, h):
    f = fig(img)
    return max(np.ptp(np.flatnonzero(f[r])) for r in range(top + 10, top + h) if f[r].any())


def tile(img, scale, top, cx, out_w, out_h, above, below):
    img = img.resize((int(img.width * scale), int(img.height * scale)), Image.LANCZOS)
    top, cx = top * scale, cx * scale
    return img.crop((int(cx - out_w / 2), int(top - above), int(cx + out_w / 2), int(top + below)))


if __name__ == '__main__':
    TW, TH = 260, 470
    f1 = ImageFont.truetype('DejaVuSans-Bold.ttf', 34)
    f2 = ImageFont.truetype('DejaVuSans-Bold.ttf', 24)
    f3 = ImageFont.truetype('DejaVuSans.ttf', 24)
    lab_w = 150
    W = lab_w + len(VIEWS) * (TW + 12) + 10
    sheet = Image.new('RGB', (W, 150 + len(PAIRS) * (2 * TH + 110)), 'white')
    d = ImageDraw.Draw(sheet)
    d.text((14, 12), 'The arm: our drawing beside a real body, same size', font=f1, fill=(20, 20, 20))
    d.text((14, 60), 'Red = the arm. Blue = the body. Real body: the measured 3D human, scaled to the same shoulders.',
           font=f3, fill=(80, 80, 80))
    d.text((14, 92), 'Side on, the real arm is widest at the top; ours only starts halfway down.', font=f3,
           fill=(80, 80, 80))
    y = 140
    for title, kname, mname in PAIRS:
        kf = Image.open(f'{D}today/kit_{kname}_0.png').convert('RGB')
        mf = load3d(mname, 0)
        J = __import__('json').load(open(D + 'measured/joints.json'))[mname.replace('_', ' ')]
        ktop = 1640                                   # today: neck base at world y 820, drawn at 2x
        mtop = int((9 - J['neck'][1]) * 75)           # 3D: the neck joint, 75 px per decimetre
        kw = band_w(kf, ktop, 160)
        mw = band_w(mf, mtop, int(0.6 * 75))
        ks = TW * 0.78 / kw; ms = ks * kw / mw
        d.text((14, y), title, font=f1, fill=(160, 30, 30))
        y += 44
        for r, (lab, getter, s, top) in enumerate((('Ours', lambda yw: Image.open(f'{D}today/kit_{kname}_{yw}.png')
                                                    .convert('RGB'), ks, ktop),
                                                   ('Real', lambda yw: load3d(mname, yw), ms, mtop))):
            d.text((14, y + TH // 2 - 12), lab, font=f2, fill=(20, 20, 20))
            x = lab_w
            for yaw, vlab in VIEWS:
                im = getter(yaw)
                f = fig(im); rr = int(top + (300 if im.height > 2000 else 90))
                cols = np.flatnonzero(f[min(rr, f.shape[0] - 1)])
                cx = (cols[0] + cols[-1]) / 2 if len(cols) else im.width / 2
                t = tile(im, s, top, cx, TW, TH, 50, TH - 50)
                sheet.paste(t, (x, y))
                if r == 1:
                    d.text((x, y + TH + 4), vlab, font=f2, fill=(90, 90, 90))
                x += TW + 12
            y += TH + (40 if r == 1 else 8)
        y += 10
    sheet.save(sys.argv[1], quality=88)
    print(sheet.size)
