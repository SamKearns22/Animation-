"""R1 step 2: full-size looks (arm meets body) and the jacked shapes seated with and without their own 3D muscle."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'trial'))
import kit_sheet as K, draw as D, bodyshape as BS
from PIL import Image

c, PP = K.cast(['m_heavy', 'm_stocky', 'm_jacked', 'w_pear', 'w_jacked', 'w_heavy'])
D.SC = 0.62
rows = []
for n in ('m_heavy', 'm_stocky', 'w_pear', 'w_jacked'):
    rows.append((BS.SHAPES[n]['label'] + ' ' + BS.SHAPES[n]['sex'],
                 [(lab, D.fig(c[n], PP, y, seated=s).crop(None), False) for lab, y, s in
                  (('Front', 0, False), ('Turned', 45, False), ('Seated', 0, True), ('Seated', 45, True))]))


def top(im):     # the shoulders to the hips: where arm meets body
    return im.crop((0, int(im.height * 0.12), im.width, int(im.height * 0.62)))


rows = [(r[0], [(l, top(i), s) for l, i, s in r[1]]) for r in rows]
D.page('Where arm meets body (full size)', 'Kit drawing, R1 step 2', rows[:2], f'{HERE}/close-1.jpg')
D.page('Where arm meets body (full size)', 'Kit drawing, R1 step 2', rows[2:], f'{HERE}/close-2.jpg')
D.SC = 0.4
mrows = []
for n in ('m_jacked', 'w_jacked'):
    cells = []
    for on in (False, True):
        BS.MH_MUSCLE = on
        for y in (0, 45):
            cells.append(('3D muscle' if on else 'House', D.fig(c[n], PP, y, seated=True), on))
    mrows.append((BS.SHAPES[n]['label'] + ' ' + BS.SHAPES[n]['sex'], cells))
BS.MH_MUSCLE = True
D.page('Jacked, seated: own 3D muscle?', 'Left two: the house 3D body; right two (shaded): its own muscle', mrows,
       f'{HERE}/muscle.jpg')
print('ok')
