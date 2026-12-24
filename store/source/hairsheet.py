#!/usr/bin/env python3
"""hairsheet: heads of the kit's men's cuts at 0, 45, 90, 135, 180 degrees on one sheet (note 59: the three new cuts
checked from every side, beside the old ones). `python3 source/hairsheet.py OUT.png [style ...] [--beard]`."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import huangderful as HD   # noqa: E402  (the cast's drawing route, V_.person and CAM2)
import people              # noqa: E402
from PIL import Image, ImageDraw   # noqa: E402

STYLES = ['crop', 'side', 'short', 'slick', 'taper', 'fringe']
YAWS = (0, 45, 90, 135, 180)


def head(style, yaw, hair_c=(70, 48, 34), beard=False, sc=0.55):
    import copy
    d = copy.deepcopy(people.crowds('huangderful')['techbros'])
    cyc = []
    for k, f, items in d['crowd']['cycle']:
        if k == 'hair':
            items = [style]
        if k == 'beard':
            items = ['boxed 1 1 1' if beard else '']
        cyc.append((k, f, items))
    cyc.append(('hair colour', (1, 0), ['%d %d %d' % tuple(hair_c)]))
    d['crowd']['cycle'] = cyc
    d['name'] = 'sheet-%s-%s' % (style, beard)
    sp = people.crowd_person(d, 0)
    tile = Image.new('RGBA', (1500, 1800), (0, 0, 0, 0))
    j = HD.V.standing(sp)
    HD.V_.person(tile, HD.CAM2, 750, 1650 - 928 * sc, sc, sp, 0.0, yaw, j)
    return tile.crop((750 - 150, int(1650 - 928 * sc) - 195, 750 + 150, int(1650 - 928 * sc) - 195 + 220))


if __name__ == '__main__':
    out = sys.argv[1]
    styles = [a for a in sys.argv[2:] if not a.startswith('--')] or STYLES
    beard = '--beard' in sys.argv
    w, h = 330, 242
    sheet = Image.new('RGB', (w * len(YAWS), h * len(styles)), (214, 224, 236))
    dr = ImageDraw.Draw(sheet)
    for r, st in enumerate(styles):
        for c, yaw in enumerate(YAWS):
            t = head(st, yaw, beard=beard).resize((w, h))
            sheet.paste(t, (c * w, r * h), t)
        dr.text((6, r * h + 4), st, fill=(0, 0, 0))
    sheet.save(out)
    print(out)
