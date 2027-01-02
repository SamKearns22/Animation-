"""The second sitting sheet for Sam (2 Jan 2027): everything the lap sheet could not do yet, each real photo and ours beside it.  python3 notes/lap-kit-pics/gaps_sheet.py OUT.jpg"""
import os
import sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sheet                                                                   # noqa: E402  (first: source/ has a sheet.py of its own)
import rig                                                                     # noqa: E402
from PIL import Image, ImageDraw, ImageFont                                    # noqa: E402

R, W, H = sheet.R, sheet.W, sheet.H
K = dict(seated='kit')
A = lambda **k: dict(K, kind='armchair', **k)                                  # noqa: E731
# label, photo (or a second drawing of ours), the part of it, dots a metre, middle, who sits how
P = [
    ('Papers on the lap', 'turned-armchair-paper-on-lap', (.30, .18, .95, 1), 330, (0, .66), A(who='j_man', on_lap='paper', arms='lap', turned=-1.)),
    ('A book; a mug', (420, (0, .62), dict(K, who='k_slim', kind='chair', on_lap='mug', arms='lap', turned=1.)), None, 420, (0, .62), dict(K, who='s_slim', kind='chair', on_lap='book', arms='lap')),
    ('A cat on the lap', 'cat-on-lap', (0, 0, 1, 1), 560, (0, .66), dict(K, who='s_woman', kind='chair', on_lap='cat', arms='lap')),
    ('A child on the lap', 'front-bench-boy-on-lap', (.05, 0, 1, 1), 330, (0, .68), A(who='s_slim', on_lap=dict(kind='person', who='boy_8'), arms='lap', turned=-1.)),
    ('Open suit, sat facing us', 'front-sofa-jacket-open', (.05, .30, 1, 1), 360, (0, .66), dict(K, who='o_slim', kind='sofa', off=0., arms='lap')),
    ('Open suit, turned in', 'turned-left-chair-suit-open', (.10, .17, .85, .95), 320, (-.02, .62), dict(K, who='o_black', kind='chair', turned=-1., arms='lap')),
    ('Open suit, stood', 'front-stool-jacket-open', (.02, .22, 1, 1), 370, (0, 1.12), dict(who='o_slim', kind='none', f='stand', arms=None)),
    ('Ankle on the other knee', 'front-armchair-ankle-on-knee', (.10, .05, 1, 1), 290, (0, .66), A(who='j_man', legs='four', arms=dict(L='armrest', R='lap'))),
    ('Leaning back, hands on its arms', 'leaning-back-armchair-suit', (.02, .05, 1, 1), 330, (0, .70), A(who='s_slim', back=18., arms='armrest', turned=-.5)),
    ('Leaning back, side on', 'oval-office-armchairs-sofas', (.10, .28, .42, .85), 270, (0, .66), A(who='s_slim', back=18., arms='armrest', view='right')),
    ('A sofa', 'seat-sofa', (0, 0, 1, 1), 210, (-.45, .62), dict(K, who='j_man', kind='sofa', off=-.5333, arms='lap')),
    ('An office chair', 'seat-office-chair', (.24, .35, .66, 1), 290, (0, .58), dict(K, who='s_slim', kind='office chair', arms='armrest', view='right')),
    ('A bar stool', 'front-high-stool', (.1, .25, .9, 1), 300, (0, .78), dict(K, who='j_man', kind='bar stool', arms='lap')),
    ('A throne', 'seat-throne', (.25, .05, .75, 1), 255, (0, .74), dict(K, who='harry', kind='throne', arms='armrest')),
    ('From behind', 'behind-bench-four-people', (.05, .20, .46, .86), 290, (0, .66), dict(K, who='j_man', kind='chair', view='back', arms='lap')),
    ('Legs crossed in a dress: before, now', 'crossed-before', (0, 0, 1, 1), 330, (0, .60), dict(K, who='d_slim', kind='chair', legs='crossed', turned=1., arms='lap')),
    ('On the floor, cross-legged', 'front-floor-cross-legged', (.0, .10, 1, 1), 330, (0, .44), dict(K, who='s_slim', kind='none', h=0., legs='floor', arms='lap')),
    ('On the floor, legs out', 'front-floor-leg-out', (0, .15, 1, .95), 330, (0, .36), dict(K, who='d_slim', kind='none', h=0., legs='out', arms='lap', turned=-1.)),
]

if __name__ == '__main__':
    from multiprocessing import Pool
    import blocks_poses as PO
    import house_look
    rig.cast()
    J = []
    for _, ph, _, px, at, k in P:
        for q in (((px, at, k),) if isinstance(ph, str) else ((px, at, k), ph)):
            k_ = dict(q[2])
            if k_.get('f') == 'stand':
                k_['f'] = PO.stand(k_['who'])
            J.append(dict(w=W * 2, tall=H * 2, px=q[0] * 2, at=q[1], **k_))
    with Pool(4) as p:
        ours = iter(p.map(rig._go, J, chunksize=1))
    cols, gap, top = 3, 26, 34
    S = Image.new('RGB', (cols * (2 * W + 4 + gap) + gap, -(-len(P) // cols) * (H + top + 16) + 70), (245, 242, 235))
    d = ImageDraw.Draw(S)
    f = lambda n: ImageFont.truetype(os.path.join(rig.ROOT, 'source/fonts/DejaVuSans-Bold.ttf'), n)      # noqa: E731
    d.text((gap, 16), 'New ways of sitting: each real photo, and ours on its right', font=f(30), fill=(40, 36, 34))
    look = lambda im: house_look.for_sam(im).convert('RGB').resize((W, H), Image.LANCZOS)      # noqa: E731
    for i, (n, ph, box, *_) in enumerate(P):
        x, y = gap + (i % cols) * (2 * W + 4 + gap), 64 + (i // cols) * (H + top + 16)
        d.text((x, y + 5), f'{i + 1}. {n}', font=f(20), fill=(40, 36, 34))
        im = look(next(ours))
        S.paste(sheet.fit(Image.open(os.path.join(HERE if ph == 'crossed-before' else R, ph + '.jpg')).convert('RGB'), box) if isinstance(ph, str) else look(next(ours)), (x, y + top))
        S.paste(im, (x + W + 4, y + top))
    S.save(sys.argv[1], quality=92)
    print(sys.argv[1], S.size)
