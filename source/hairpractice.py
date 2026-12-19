#!/usr/bin/env python3
"""MAP  The hair practice sheet (Coplifting, 7 Dec; Statement Two: a new hairstyle learned before the cast): one
person's head with each version of a solid haircut (hair3d.CUTS), each a row, at front, three-quarter, side, back
three-quarter and back, cropped round the head by its own 3D frame (the cast sheet's crop found hair by its colour
and lost a dark-haired head against a dark jumper); a small whole figure at the end of each row (the phone's view).

    python3 source/hairpractice.py FILM WHO OUT.png CUT [CUT ...]     (WHO may be a crowd member, CROWD:i)

Map: the sheet 20
"""
import os
import sys

import numpy as np

YAWS = (0, 45, 90, 135, 180)
NAMES = {0: 'front', 45: 'three-quarter', 90: 'side', 135: 'back three-quarter', 180: 'back'}


def _render(sp, yaw, s):
    import hair3d
    import people_parts as PP
    from PIL import Image
    B, V = PP.B, PP.V
    got = {}
    real = hair3d.draw

    def spy(img, p, f, cut, hc, head_poly, **kw):
        base = p.pen if hasattr(p, 'pen') else p
        got['cam'], got['f'] = base.cam, f
        return real(img, p, f, cut, hc, head_poly, **kw)
    hair3d.draw = spy
    try:
        cam = B.Cam(1.0, 540, 960)
        t = Image.new('RGBA', (1080, 1920), (232, 228, 222, 255))
        V.person(t, cam, 540, 1500 - 928 * s * 0.25, s, dict(sp), 0.0, yaw)
    finally:
        hair3d.draw = real
    import house_look                                   # rule S7: Sam sees the paper look, laid on the whole
    got['clean'] = np.asarray(t.convert('RGB')).astype(int)            # (the crop is found on the clean drawing)
    return house_look.for_sam(t.convert('RGB')).convert('RGB'), got   # frame before the crop


def sheet(film, who, out, cuts, labels=None):
    import hair3d
    import people as PE
    from PIL import Image, ImageDraw, ImageFont
    from satire_style import install_circle_hands
    import people_parts as PP
    install_circle_hands(PP.B)
    PP.B.SS = 1
    if ':' in who:                                      # a crowd member, CROWD:i (House of Commons, 19 Dec: an
        name, i = who.split(':')                        # invented MP practised on before any named face)
        base = PE.install({who: PE.crowd_person(PE.crowds(film)[name], int(i))})[who]
    else:
        base = PE.install(dict(PE.load(film)))[who]
    font = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'DejaVuSans-Bold.ttf'), 30)
    T, gap, top = 420, 10, 60
    rows = []
    for cut in cuts:
        sp = dict(base)
        sp['kit_face'] = dict(base['kit_face'], cut=cut)
        tiles = []
        for yaw in YAWS:
            img, g = _render(sp, yaw, 2.2 * sp['height'] / 1.75)
            f, cam = g['f'], g['cam']
            c = hair3d._screen(cam, f, np.array([[0.0, 0.45, 0.0]]))
            a = hair3d._screen(cam, f, np.array([[0.0, -0.95, 0.0]]))
            b = hair3d._screen(cam, f, np.array([[0.0, 1.85, 0.0]]))
            h = abs(b[1][0] - a[1][0])
            cx, cy = c[0][0], (a[1][0] + b[1][0]) / 2
            tiles.append(img.crop((int(cx - h / 2), int(cy - h / 2), int(cx + h / 2), int(cy + h / 2))).resize((T, T)))
        small, g2 = _render(sp, 45, 0.75 * sp['height'] / 1.75)
        a = g2['clean']
        ys, xs = np.nonzero(np.abs(a - [232, 228, 222]).sum(2) > 12)
        hh = ys.max() - ys.min() + 40
        cy = (ys.min() + ys.max()) // 2
        pad = Image.new('RGB', (1080, 1920 + hh), small.getpixel((10, 1900)))
        pad.paste(small, (0, 0))
        fig = pad.crop((540 - hh // 4, cy - hh // 2, 540 + hh // 4, cy + hh // 2)).resize((T // 2, T))
        rows.append((cut, tiles, fig))
    W = gap + len(YAWS) * (T + gap) + T // 2 + gap
    Hh = top + len(rows) * (T + 50 + gap)
    out_img = Image.new('RGB', (W, Hh), (255, 255, 255))
    d = ImageDraw.Draw(out_img)
    for i, yaw in enumerate(YAWS):
        d.text((gap + i * (T + gap) + 6, 14), NAMES[yaw], font=font, fill=(30, 30, 30))
    for r, (cut, tiles, fig) in enumerate(rows):
        y = top + r * (T + 50 + gap)
        lab = (labels[r] if labels else cut)
        d.text((gap + 6, y + 6), lab, font=font, fill=(30, 30, 30))
        for i, t in enumerate(tiles):
            out_img.paste(t, (gap + i * (T + gap), y + 50))
        out_img.paste(fig, (gap + len(YAWS) * (T + gap), y + 50))
    out_img.save(out)
    return out


if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    film, who, out, *cuts = sys.argv[1:]
    labels = None
    if '--labels' in cuts:
        i = cuts.index('--labels')
        cuts, labels = cuts[:i], cuts[i + 1].split('|')
    print(sheet(film, who, out, cuts, labels))
