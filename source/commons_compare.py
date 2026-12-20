#!/usr/bin/env python3
"""MAP  The room as built beside the real one, through Parliament TV's own cameras (Sam, 20 Dec: "give me some views of
the whole room as built ... compare the room you've built to reference pictures of the empty and filled House of
Commons space").

Each row: one of the twelve TV cameras (commons_set.CAMS, solved on the 17 Dec stills): the real chamber full (the
17 Dec still, references/commons/stills), the real chamber nearly empty where the broadcast showed that view at the end
of the sitting (references/commons/empty, 16:45-17:16), ours empty, ours full (commons_crowd). Drawn in the TV's own
wide frame (1920 x 1080 shape), so they sit side by side with the stills.

    python3 source/commons_compare.py sheet OUTDIR [CAM ...]      one sheet per group of cameras, phone readable
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import commons_set as CS                                                               # noqa: E402

EMPTY = {2: 'end-164700.jpg', 6: 'end-164900.jpg', 9: 'end-170400.jpg', 5: 'end-165800.jpg', 11: 'end-170200.jpg'}
GROUPS = [('Whole room', (2, 1, 8)), ('Government and Opposition at the despatch boxes', (3, 4, 9, 10)),
          ('The benches: front benches and backbenchers, both sides', (6, 7, 11, 12)), ('The Speaker', (5,))]


# Sam's photos (references/commons/sam-photos, 20 Dec): each with a camera placed by hand from what the photo shows
# (x, y, z, yaw, pitch, focal at 1920 wide; plan as commons_set: x east, z north, origin the Table's door end). The high
# ones stand at the Bar-end gallery's front (z -7.3, as camera 2): further back they were behind the end wall
SAM = [('empty-2.jpg', 'From the floor at the Bar, straight at the Speaker', (0.0, 1.6, -6.0, 0.0, -4.0, 1750.0)),
       ('empty-1.jpg', 'Low on the government side near the Bar', (-1.2, 1.3, -8.2, 14.0, -6.0, 1150.0)),
       ('empty-3.jpg', 'High from the Bar-end gallery: the whole room', (0.0, 5.6, -7.3, 0.0, -20.0, 900.0)),
       ('full-1.jpg', 'Straight down from high over the Bar end', (0.0, 8.5, -7.3, 0.0, -45.0, 950.0)),
       ('full-3.jpg', 'High from the Bar end, the House on its feet', (0.0, 5.8, -7.3, 0.0, -25.0, 1000.0))]


def wide_cam(n):
    """Camera n as the TV frame sees it, drawn on the kit's 1080 x 1920 canvas: the lens scaled so the TV's width fills
    the canvas's width; the TV picture is the canvas's middle 1080 x 608 band."""
    from sets import Cam
    pos, at, f = CS.cam_from(CS.CAMS[n] if isinstance(n, int) else n)
    return Cam(pos, at, f * 1080 / 1920)


def ours(n, full=False, aspect=16 / 9):
    import sets
    CS.B.SS = 1
    sets.B.SS = 1
    cm = wide_cam(n)
    if full:
        import commons_crowd as CC
        img = CC.full(cm)
    else:
        img = CS.draw(cm, Image.new('RGBA', (1080, 1920), (255, 255, 255, 255)))
    h = int(round(1080 / aspect / 2))
    band = img.convert('RGB').crop((0, 960 - h, 1080, 960 + h))
    import house_look
    return house_look.for_sam(band.resize((1920, int(1920 / aspect))))


def _font(size, bold=False):
    return ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'), size)


def sheet(out, title, cams, W=720):
    H = W * 9 // 16
    cams_txt = {int(c[1].split('.')[0]): c[1] for c in []}
    names = {i + 1: c for i, c in enumerate(json.load(open(os.path.join(ROOT, 'references', 'commons', 'cams.json'))))}
    cols = ['Real, full (17 Dec)', 'Real, nearly empty (17 Dec, 16:45-17:16)', 'Ours, empty', 'Ours, full']
    img = Image.new('RGB', (20 + 4 * (W + 10), 90 + len(cams) * (H + 60)), (240, 238, 232))
    d = ImageDraw.Draw(img)
    d.text((20, 18), title, font=_font(34, True), fill=(20, 20, 20))
    for k, c in enumerate(cols):
        d.text((20 + k * (W + 10), 62), c, font=_font(22), fill=(60, 60, 60))
    for r, n in enumerate(cams):
        y = 90 + r * (H + 60)
        d.text((20, y + 6), names[n][1] + ': ' + names[n][2], font=_font(26, True), fill=(20, 20, 20))
        tiles = [Image.open(os.path.join(ROOT, 'references', 'commons', 'stills', names[n][0])).convert('RGB')]
        e = EMPTY.get(n)
        tiles.append(Image.open(os.path.join(ROOT, 'references', 'commons', 'empty', e)).convert('RGB') if e else None)
        tiles += [ours(n), ours(n, full=True)]
        for k, t in enumerate(tiles):
            x = 20 + k * (W + 10)
            if t is None:
                d.rectangle([x, y + 44, x + W, y + 44 + H], fill=(225, 222, 215))
                d.text((x + 20, y + 44 + H // 2 - 14), 'not shown empty that day', font=_font(22), fill=(110, 110, 110))
            else:
                img.paste(t.resize((W, H)), (x, y + 44))
    img.save(out, quality=88)
    return out


def sam_sheet(out, W=720):
    rows = SAM
    cols = ["Sam's photo", 'Ours, empty, from the same spot', 'Ours, full']
    tiles_h = []
    for f, _, _ in rows:
        im = Image.open(os.path.join(ROOT, 'references', 'commons', 'sam-photos', f))
        tiles_h.append(int(W * im.height / im.width))
    img = Image.new('RGB', (20 + 3 * (W + 10), 90 + sum(h + 60 for h in tiles_h)), (240, 238, 232))
    d = ImageDraw.Draw(img)
    d.text((20, 18), "Your photos beside our room from the same spot", font=_font(34, True), fill=(20, 20, 20))
    for k, c in enumerate(cols):
        d.text((20 + k * (W + 10), 62), c, font=_font(22), fill=(60, 60, 60))
    y = 90
    for (f, label, cam), h in zip(rows, tiles_h):
        d.text((20, y + 6), label, font=_font(26, True), fill=(20, 20, 20))
        ph = Image.open(os.path.join(ROOT, 'references', 'commons', 'sam-photos', f)).convert('RGB')
        asp = ph.width / ph.height
        for k, t in enumerate([ph, ours(cam, aspect=asp), ours(cam, True, aspect=asp)]):
            img.paste(t.resize((W, h)), (20 + k * (W + 10), y + 44))
        y += h + 60
    img.save(out, quality=88)
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['sam']:
        print(sam_sheet(a[1]))
    if a[:1] == ['sheet']:
        os.makedirs(a[1], exist_ok=True)
        only = {int(x) for x in a[2:]}
        for i, (title, cams) in enumerate(GROUPS):
            cs = [c for c in cams if not only or c in only]
            if cs:
                print(sheet(os.path.join(a[1], f'room-compare-{i + 1}.jpg'), title, cs))
