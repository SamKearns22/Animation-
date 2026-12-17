"""R22 trial sheet: today's arm above, the planned arm below, five people, six views. source/ untouched.
python3 notes/proposals/r22/trial/sheet.py OUTDIR"""
import os
import sys
sys.path.insert(0, 'source')
sys.path.insert(0, 'notes/proposals/r22/trial')
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import body as B
import moves
import people
import views as V
import newarm as N

B.SS = 2
H = people.load('huangderful')
C = people.load('coplifting')
CAST = [('Suit', H['barlow']), ('Woman, polo', C['manager']), ('Heavy, hi-vis', C['officer1']),
        ('Hoodie', C['robber']), ('Dress', H['mei'])]
people.install({'barlow': H['barlow'], 'manager': C['manager'], 'officer1': C['officer1'], 'robber': C['robber'],
                'mei': H['mei']})
VIEWS = [('front', 0, False), ('turned', 45, False), ('side on', 90, False), ('turned away', 135, False),
         ('back', 180, False), ('seated', 0, True)]
BG = (226, 222, 214)
cam = B.Cam(1.0, 540, 960)


def new_sp(sp):
    j = V.standing(sp)
    sw = (2 * abs(j['shL'][0]) + 2.3 * sp.get('arm_w', 30.0)) * 1.05
    return dict(sp, arm_w=round(N.target_w(sp, sw), 1))


def draw(sp, yaw, seated, new):
    if new:
        N.install(); sp = new_sp(sp)
    else:
        N.uninstall()
    N.set_yaw(yaw)
    img = B.canvas(BG)
    j = moves.seated(sp) if seated else V.standing(sp)
    V.person(img, cam, 540, 820, 1.0, sp, 0.0, yaw, j)
    N.uninstall()
    return img.convert('RGB')


def bbox(imgs):
    box = None
    for im in imgs:
        a = np.abs(np.asarray(im).astype(int) - np.array(BG)).sum(2) > 20
        r = np.flatnonzero(a.any(1)); c = np.flatnonzero(a.any(0))
        b = (c[0], r[0], c[-1], r[-1])
        box = b if box is None else (min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3]))
    return (box[0] - 20, box[1] - 20, box[2] + 20, box[3] + 20)


if __name__ == '__main__':
    od = sys.argv[1]
    only = sys.argv[2:] or None
    for who, sp in CAST:
        if only and who not in only:
            continue
        for lab, yaw, seated in VIEWS:
            for new in (False, True):
                fn = f"{od}/{who.split(',')[0].lower().replace(' ', '_')}_{yaw}{'_seat' if seated else ''}_{'new' if new else 'old'}.png"
                if not os.path.exists(fn):
                    draw(sp, yaw, seated, new).save(fn)
        print(who, 'drawn', flush=True)
