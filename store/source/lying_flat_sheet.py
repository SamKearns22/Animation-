#!/usr/bin/env python3
"""lying_flat_sheet (STORED 3 Dec 2026, tool audit stage 2): Job I's sheet, JD Vance standing beside his lying
versions, cut word for word from source/lying_flat.py. It drew Vance with Ad-Vanced Notice's own cast file (a finished
film), whose loading swaps in that film's torso, arm and head drawing; so it stays with that film in the store.

    python3 store/source/lying_flat_sheet.py sheet OUT.jpg [WHO]
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'source'))
sys.path.insert(1, os.path.dirname(os.path.abspath(__file__)))
from lying_flat import *          # noqa: E402,F401,F403  (the kit's lying drawing)
from lying_flat import B, V       # noqa: E402

# ---------------------------------------------------------------------------------------------- the sheet
ROLLED = {('back', 60): -40.0, ('back', 30): 40.0}     # the sheet's heads on the back rolled to one side (12, 15)


def numbers(sh, corners, r=26):
    """Each panel's number in a black disc at its top right corner (Sam answers by number)."""
    d = ImageDraw.Draw(sh)
    f = ImageFont.truetype(B.SANS, 34)
    for n, (x, y) in enumerate(corners, 1):
        cx, cy = x - r - 6, y + r + 6
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(20, 20, 20))
        d.text((cx, cy), str(n), fill=(255, 255, 255), font=f, anchor='mm')


def sheet(out, who='vance', extra=()):
    """Vance standing (the flat rig, front and side) beside his lying versions: before (the 3D volumes) and now."""
    import ad_vanced_notice_cast as AC
    import lying as L
    sp = dict(AC.CAST[who])
    font = ImageFont.truetype(B.SANS, 24)
    small = ImageFont.truetype(B.SANS, 19)
    cells = []
    B.SS = 1
    for yaw in (0, 90):
        im = Image.new('RGBA', (1080, 1920), (214, 206, 188, 255))
        V.person(im, B.Cam(1.0, 540, 960), 540, 700, 1.0, sp, 0.0, yaw)
        cells.append(im.convert('RGB').crop((140, 450, 940, 1750)))
    shots = [('back', None, 0.0), ('back', 60, 0.0), ('face_down', 30, 0.0), ('side', 30, 0.0),
             ('back', 30, 180.0), ('slump', None, -60.0)] + list(extra)
    rows = []
    B.SS = 2
    for mode in ('volumes', 'flat'):
        row = []
        for pose, ang, yaw in shots:
            img = B.canvas((214, 206, 188))
            kk, surf = L.lie(sp, pose, 0.0, 0.0, yaw)
            look = (0, 0.35, 0) if pose == 'slump' else (0, 0.1, 0)
            cam = L._fit(L._cam_for(ang, 4.5, look), [kk[n] for n in L.POINTS] + [kk['head'] + 0.15 * kk['hup']],
                         fill=0.7)
            L._room(img, cam, (L.SLUMP_WALL if pose == 'slump' else None))
            q = dict(sp)
            if pose != 'back':
                q['blink'] = True
            if (pose, ang) in ROLLED:                 # on the back, the head rolled to one side (Sam, 11 Nov)
                q['head_roll'] = ROLLED[(pose, ang)]
            surfs = [(p0, n) for _, p0, n in surf]
            if mode == 'volumes':
                L.draw_volumes(img, cam, kk, q, 0.0, surfaces=surfs)
            else:
                L.draw(img, cam, kk, q, 0.0, surfaces=surfs)
            row.append(img.convert('RGB').resize((1080, 1920), Image.LANCZOS).crop((0, 420, 1080, 1500)))
            print(mode, pose, ang, flush=True)
        rows.append(row)
    cw = 330
    W = 2 * 240 + 30 + len(shots) * cw + 20
    H = 70 + 2 * (cw + 40) + 20
    sh = Image.new('RGB', (W, H), (246, 244, 238))
    d = ImageDraw.Draw(sh)
    nm = sp.get('name', who)
    d.text((14, 12), f'Job I: {nm} standing (our usual drawing) beside {nm} lying: top, the old drawing; '
                     'bottom, the new', fill=(20, 20, 20), font=font)
    for i, im in enumerate(cells):
        im = im.copy()
        im.thumbnail((230, 2 * (cw + 40) - 40))
        sh.paste(im, (14 + i * 245, 90))
    d.text((14, 60), 'standing (front, side)', fill=(20, 20, 20), font=small)
    names = ['on the back, eye level', 'on the back, 60 down', 'face down, 30 down', 'curled, 30 down',
             'on the back, head left', 'slumped, eye level'] + \
        [f'{p_} {a_ or 0} down, turned {int(y_)}' for p_, a_, y_ in extra]
    x0 = 2 * 245 + 30
    for r, (label, row) in enumerate((('OLD', rows[0]), ('NEW', rows[1]))):
        y = 70 + r * (cw + 40)
        for c, im in enumerate(row):
            if r == 0:
                d.text((x0 + c * cw + 4, 46), names[c], fill=(20, 20, 20), font=small)
            sh.paste(im.resize((cw - 8, cw - 8), Image.LANCZOS), (x0 + c * cw + 4, y + 20))
        d.text((x0 + 6, y + 22), label, fill=(170, 20, 20) if r == 0 else (20, 110, 40), font=font)
    boxes = [(14 + i * 245 + 230, 90) for i in range(len(cells))] + \
        [(x0 + c * cw + cw - 4, 70 + r * (cw + 40) + 20) for r in range(2) for c in range(len(shots))]
    numbers(sh, boxes)
    sh.save(out, quality=88)
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'sheet':
        sheet(a[1] if len(a) > 1 else 'lying-flat-sheet.jpg', *(a[2:3] or ['vance']),
              extra=[('ball', 30, 0.0), ('ball', 30, 180.0)] if 'ball' in a else ())
    else:
        print(__doc__)
