"""R1 step 1 sheet: all fifteen shapes in five views and seated, drawn with the step 1 practice (learn.py), plus the
seated route test (T written table against M the 3D body's own weight) for the blind judge and a before/after page.
`R1_OUT=DIR python3 notes/proposals/body-shapes/trial/learn_sheet.py` (source/ untouched)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shapes as SH
SH.install()
import learn as L
import draw as D
from PIL import Image, ImageDraw
import numpy as np

O = SH.OUTD
VIEWS = [('Front', 0, False), ('Turned', 45, False), ('Side', 90, False), ('Away', 135, False),
         ('Back', 180, False), ('Seated', 45, True)]
MEN = ['m_slim', 'm_average', 'm_fit', 'm_athletic', 'm_stocky', 'm_heavy', 'm_older']
WOM = list(SH.W)


def rows_for(names, cast, PP, sex):
    return [(f"{SH.ALL[n]['label']} {sex}", [(lab, D.fig(cast[n], PP, y, seated=s), False) for lab, y, s in VIEWS])
            for n in names]


def sheet():
    SH.SPLAY[0] = False
    L.install(SH.ALL)
    D.SC = 0.28                                    # three people to a phone page
    mc, PP = D.cast(MEN)
    wc, PW = D.cast(WOM)
    rows = rows_for(MEN, mc, PP, 'man') + rows_for(WOM, wc, PW, 'woman')
    out = []
    for k in range(0, len(rows), 3):
        f = f'{O}/s{k // 3 + 1}.jpg'
        D.page(f'Body shapes ({k // 3 + 1} of 5)', 'Each drawn from its one description, every view', rows[k:k + 3], f)
        out.append(f)
    return out


def seat_test(names=('m_slim', 'm_heavy', 'm_athletic', 'w_slim', 'w_pear', 'w_heavy')):
    """The seated route test: each shape seated (front and turned) by route T and route M; the judge sees them
    unlabelled as A and B (the order per row from a fixed coin, kept in seat-key.txt)."""
    SH.SPLAY[0] = False
    L.install(SH.ALL)
    D.SC = 0.3
    ims = {}
    for route in 'TM':
        L.LEARN_SEAT[0] = route
        c, PP = D.cast(list(names))
        for n in names:
            ims[(route, n)] = [D.fig(c[n], PP, y, seated=True) for y in (0, 45)]
    L.LEARN_SEAT[0] = 'T'
    rng = np.random.default_rng(17)
    key, rows = [], []
    for i, n in enumerate(names):
        a, b = ('T', 'M') if rng.random() < 0.5 else ('M', 'T')
        key.append(f'{i + 1} {n}: A={a} B={b}')
        rows.append((f'{i + 1}', [('A front', ims[(a, n)][0], False), ('A turned', ims[(a, n)][1], False),
                                  ('B front', ims[(b, n)][0], True), ('B turned', ims[(b, n)][1], True)]))
    open(f'{O}/seat-key.txt', 'w').write('\n'.join(key) + '\n')
    f1, f2 = f'{O}/seat-test-1.jpg', f'{O}/seat-test-2.jpg'
    D.page('Seated: A or B?', 'Six people, each seated two ways', rows[:3], f1)
    D.page('Seated: A or B? (2)', 'Six people, each seated two ways', rows[3:], f2)
    return f1, f2


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'sheet'
    print(sheet() if what == 'sheet' else seat_test())
