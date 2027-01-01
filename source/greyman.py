#!/usr/bin/env python3
"""MAP  greyman: a move from a film shown in a blank test space: a plain grey test man on the left, the character's own art in the very same pose on the right (Sam, 1 Jan: "show me each fixed pose as a test grey man and one with the character art overlaid, in a blank test space ... Might be easier to see errors that way").
    python3 source/greyman.py SCENE WHO,WHO FROM TO OUT_DIR [--grey] [--others] [--crop x0,y0,x1,y1]
        SCENE: a film's script without .py (auld_boats); WHO: only these people of it; FROM TO: seconds of its clip. Writes OUT_DIR/0000.png ... (900 x 1000), one for each of the film's 12 drawings a second.
        --grey: the grey man: the same bones, sizes and frames, drawn by the same kit code, in a plain grey jumper and trousers with a plain grey head (so a spike, a cut sleeve or a hand in the wrong place shows on him too)
  The camera of the test space stands still and holds everything they do; the film's own holding, leaping and bending tools draw them (film.draw_one), so what is seen here is what the film shows.
"""
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
W, H = 900, 1000
PAPER, FLOOR = (238, 236, 230), (222, 219, 211)
GREYS = (212, 212, 212), (172, 173, 176), (142, 143, 147), (106, 107, 111)      # skin, top, legs, shoes


def greyed(F, who):
    """Everybody of `who` becomes the test man before anything of him is drawn: his own lengths and girth, nothing of his clothes or face."""
    import blocks_body as B
    import blocks_folk as FO
    import blocks_people as P
    keep = ('sex', 'size', 'thigh', 'shin', 'uarm', 'farm', 'shx', 'hipx', 'ankle', 'wide', 'waist', 'hips', 'belly', 'limb', 'head', 'hand', 'torso', 'long', 'deep', 'neck', 'thighs', 'arms', 'who')
    for n, w in enumerate(who):
        q = lambda c: tuple(v - 16 * (n % 3) for v in c)             # noqa: B023,E731  each his own grey: two of one grey run into each other where they overlap
        SKIN, TOP, LEGS, SHOE = (q(c) for c in GREYS)
        s = {k: v for k, v in F.cast[w].items() if k in keep}
        s.update(style='none', wear='plain_jumper', skin=SKIN, hair=LEGS, brow=LEGS, top=TOP, legs=LEGS, shoe=SHOE, face=FO.head('man', 'bald', 'plain', 'plain', None, None, 1, 'grey'),
                 tint=dict(skin=SKIN, ear=SKIN, shade=(176, 176, 176), line=(120, 120, 120), hair=SKIN, hair_in=SKIN, strand=SKIN, brow=(110, 110, 110), iris=(90, 90, 90)))
        for T in (F.cast, B.CAST, getattr(P, 'CAST', {})):
            if w in T:
                T[w].clear()
                T[w].update(s)


def main():
    a = sys.argv[1:]
    grey = '--grey' in a
    a = [q for q in a if q != '--grey']
    scene, who, t0, t1, out = a[0], a[1].split(','), float(a[2]), float(a[3]), a[4]
    sys.argv = [scene]
    M = importlib.import_module(scene)
    import blocks_body as B
    import body
    import cover
    import house_look
    from PIL import Image, ImageDraw
    F = M.FROM_PLAN
    if grey:
        greyed(F, who)
    body.SS = 1
    os.makedirs(out, exist_ok=True)
    T = [t0 + i / 12 for i in range(int(round((t1 - t0) * 12)))]
    S = []
    for t in T:
        st = F.state(t + 1e-4)
        S.append([p for p in st['people'] if p['who'] in who])
    import blocks_people as P
    box = []
    for st in S:                                                     # one still camera that holds all of it
        for p in st:
            G = P.laid(p['who'], p['f'], p['view'])
            X = [p['X'] + G[j + sd][0] / p['m'] for j in ('sh', 'el', 'hand', 'kn', 'an') for sd in 'LR']
            Y = [p['Y'] - G[j + sd][1] / p['m'] for j in ('sh', 'el', 'hand', 'kn', 'an') for sd in 'LR']
            top = .36 / p['m']
            box.append((min(X) - .17 / p['m'], min(Y[0], Y[1]) - top, max(X) + .17 / p['m'], max(Y) + .09 / p['m']))
    x0, y0, x1, y1 = (f(b[i] for b in box) for i, f in enumerate((min, min, max, max)))
    z = min((W - 60) / (x1 - x0), (H - 90) / (y1 - y0))
    size = (1080, 1920)
    k = 1080 / W
    zz = z * k
    cam = body.Cam(zz, (x0 + x1) / 2, (y0 + y1) / 2)
    for i, (t, st) in enumerate(zip(T, S)):
        F.state(t + 1e-4)
        im = Image.new('RGB', size, PAPER)
        d = ImageDraw.Draw(im)
        feet = max((cam.P(0, p['Y'])[1] for p in st), default=1500)
        floor = max(cam.P(0, q)[1] for q in [max(b[3] for b in box) - .12 / st[0]['m']]) if st else feet
        d.rectangle((0, floor, size[0], size[1]), fill=FLOOR)
        with cover.nearest(im):                                      # as the film does: nearer arms stay in front
            for p in sorted(st, key=lambda p: -p['d']):
                with cover.person(im, p['who'], p['d'], touch=p['touch']):
                    F.draw_one(im, cam, p, False)
        c = H * k / 2
        im = house_look.apply(im).crop((0, int(960 - c), 1080, int(960 + c))).resize((W, H), Image.LANCZOS)
        im.save(os.path.join(out, f'{i:04d}.png'))
    print(scene, who, 'grey' if grey else 'art', len(T), 'drawings', out)


if __name__ == '__main__':
    main()
