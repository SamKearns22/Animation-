#!/usr/bin/env python3
"""Christmas Preach's cast sheet: the King's looks and poses large, then everyone in the clothes they wear.  python3 notes/learn/christmas-preach/cast_sheet.py looks|poses|all OUT"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'source'))
import cv2, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
import blocks_body as B, blocks_flat as FL, blocks_people as P

BG = (222, 216, 205)
def looks():
    return B.face_of(P.cast('christmas_preach')['K']).P['looks']

def cell(job):
    """who, view, frame changes, (centre x, centre y, metres tall), dots tall, wide/tall"""
    who, view, kw, (cx, cy, tall), px, asp = job
    P.cast('christmas_preach')
    ex = kw.pop('ex', {})
    prop = kw.pop('prop', None)
    put = kw.pop('put', None)
    f = P.Actor(who, seed=3).at(1.2, view=view, **kw)
    f['ex'] = dict(ex)
    if put: f['put'] = put
    G = f if 'hipL' in f else FL.track(who, [f], view=view)[0]
    ppm = px / tall
    S = FL.Sheet((int(px * asp), px), (cx, cy), ppm, bg=BG, ss=3)
    S.lw = max(FL.LINE * FL.PEN * S.px, 2.4)
    FL.shadow(S, G)
    if prop: prop[0](S, G, 0)
    FL.person(S, G)
    if prop: prop[0](S, G, 1)
    return S.out() if hasattr(S, 'out') else cv2.resize(S.im, (S.im.shape[1] // 3, S.im.shape[0] // 3), interpolation=cv2.INTER_AREA)

def grid(jobs, cols, out):
    with ProcessPoolExecutor(4) as ex: r = list(ex.map(cell, jobs))
    r += [np.full_like(r[0], BG)] * (-len(r) % cols)
    im = Image.fromarray(np.vstack([np.hstack(r[i:i + cols]) for i in range(0, len(r), cols)]))
    B.paper(im).convert('RGB').save(out, quality=93)

def chair(S, G, late):
    """A plain stand-in for the hall's green chair (the places chat draws the real one): only its back, for his hand to rest on."""
    if late: return
    S.shape(S.poly(np.array([(-.70, 0), (-.72, .70), (-.68, .84), (-.58, .895), (-.42, .915), (-.28, .895), (-.21, .84), (-.19, .70), (-.22, 0)])), (104, 112, 84), 1)

def poses(a='accuse'):
    L = looks(); full = (0, .93, 2.02)
    K = lambda v, **k: ('K', v, k, full, 900, .56)
    return [K('front', ex=L['warm'], arms=dict(R='put'), put=dict(R=(-.335, .912)), prop=(chair,)), K('front', ex=L['unimpressed'], arms=dict(R='pocket')),
            K('front', ex=L['sour']), K('right', ex=L['sour']), K('front', ex=L['betrayed'], arms=dict(R='accuse')), K('right', ex=L['betrayed'], arms=dict(R='accuse'))]

if __name__ == '__main__':
    what, out = sys.argv[1:3]
    if what == 'looks':
        grid([('K', 'front', dict(ex=e), (0, 1.52, .62), 760, .95) for e in looks().values()], 3, out)
    if what == 'work':                                              # what each of the others does in the film
        J = lambda w, v, **k: (w, v, k, (0, .95, 2.06), 760, .62)
        import film_plan as FP
        ex = lambda q: {k: v for k, v in FP.feel(q).items() if k != 'gaze'}
        grid([J('C', 'front', ex=ex('apologetic'), arms=dict(R='point')), J('C', 'front', ex=dict(ex('sad'), jaw=.4)), J('M', 'front', ex=ex('defeated')), J('W', 'front', ex=dict(ex('sad'), blink=1.)),
              J('P', 'front', ex=ex('exasperated'), arms='hips'), J('Q', 'front', ex=ex('defeated'), arms='folded'), J('R', 'front', ex=ex('bored'), arms='folded'), J('R', 'right', ex=ex('irritated'), lean=10),
              J('H', 'right', ex=dict(ex('furious big'), jaw=0, lip_up=1.2, lip_down=1.2, clench=1), lean=-16, arms=dict(R='hold', L='hold')), J('G', 'right', ex=ex('startled big'), lean=14, arms=dict(R='hold', L='hold')), J('F', 'right', ex=ex('pleading'), arms=dict(R='aside')), J('H', 'front', ex=ex('startled big'), arms=dict(R='open', L='open'))], 4, out)
    if what == 'poses':
        grid(poses(), 6, out)
    if what == 'all':                                              # the sheet Sam gets: the King large with his six looks, his poses, then everyone else front, side and back
        from PIL import ImageDraw, ImageFont
        L = looks(); W = 2160
        ft = lambda z: ImageFont.truetype(os.path.join(os.path.dirname(B.__file__), 'fonts', 'DejaVuSans-Bold.ttf'), z)
        names = ['1 warm and sincere', '2 grave', '3 sour, annoyed', '4 betrayed, through his teeth', '5 unimpressed', '6 the full shout']
        a = [('K', 'front', dict(ex=e), (0, 1.52, .62), 760, 720 / 760) for e in L.values()]
        b = [('K', 'back', dict(), (0, .93, 2.02), 800, .45)] + [(w, v, k, (dx, *c[1:]), 800, .50) for (w, v, k, c, _, _), dx in zip(poses(), (-.17, 0, 0, 0, 0, .17))]
        cols = [('F', 'servant, the gentle one'), ('G', 'servant, the frightened one'), ('H', 'servant, the strongest (taken)'), ('C', 'toy shop cashier'), ('M', 'worn-out couple: him'), ('W', 'worn-out couple: her'), ('P', 'fed-up parent 1'), ('Q', 'fed-up parent 2'), ('R', 'fed-up parent 3')]
        c = [(w, v, {}, (0, .95, 2.06), 620, 280 / 620) for w, _ in cols for v in ('front', 'right', 'back')]
        with ProcessPoolExecutor(4) as ex: r = list(ex.map(cell, a + b + c))
        fit = lambda row: np.hstack(row + [np.full((row[0].shape[0], W - sum(q.shape[1] for q in row), 3), BG, np.uint8)])[:, :W] if sum(q.shape[1] for q in row) <= W else cv2.resize(np.hstack(row), (W, int(row[0].shape[0] * W / sum(q.shape[1] for q in row))), interpolation=cv2.INTER_AREA)
        def label(im, words):
            bar = Image.new('RGB', (W, 62), (250, 248, 244)); d = ImageDraw.Draw(bar)
            for i, q in enumerate(words): d.text(((i + .5) * W / len(words), 31), q, font=ft(30 if len(words) < 5 else 24), fill=(60, 54, 50), anchor='mm')
            return np.vstack([np.array(B.paper(Image.fromarray(im)).convert('RGB')), np.array(bar)])
        n, m = len(a), len(a) + len(b)
        out_ = [label(fit(r[0:3]), names[:3]), label(fit(r[3:6]), names[3:]), label(fit(r[n:m]), ['back', 'hand on the chair', 'hand in pocket', 'in the queue', 'queue, side', 'arm up at us', 'arm up, side'])]
        out_ += [label(fit(r[m + 9 * i:m + 9 * i + 9]), [q for _, q in cols[3 * i:3 * i + 3]]) for i in range(3)]
        Image.fromarray(np.vstack(out_)).save(out, quality=92)
    if what == 'point':
        L = looks()
        grid([('K', 'front', dict(ex=L['betrayed'], arms=dict(R='accuse')), (0, 1.40, .86), 1000, .8), ('C', 'front', dict(arms=dict(R='point')), (-.30, 1.18, 1.28), 1000, .8),
              ('K', 'right', dict(ex=L['betrayed'], arms=dict(R='accuse')), (.28, 1.30, 1.10), 1000, .8), ('H', 'front', dict(arms=dict(L='accuse')), (0, 1.40, .98), 1000, .8)], 2, out)
