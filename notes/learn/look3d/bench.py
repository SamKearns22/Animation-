#!/usr/bin/env python3
"""The "do they look 3D?" bench (notes/look-3d-job.md): five people of today's kit (glasses, long hair, a beard, the King, an invented man) stand, shake their heads and nod. No film is touched. Sam kept way 0, today's (26 Dec); ways 1 to 3 are in git only, commit de596a9.
    python3 notes/learn/look3d/bench.py still OUT.png [WAY ...]                 their faces, one row a way (blocks_face.WAY)
    python3 notes/learn/look3d/bench.py strip OUT.png WHO T0 T1 [WAY ...]       one person drawing by drawing, one row a way
    python3 notes/learn/look3d/bench.py run DIR WAY [T0 T1]                      every drawing, on twos
"""
import multiprocessing as mp
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'source'))
WHO = ['Burnham', 'Rayner', 'Ted', 'K', 'Sid']
PLAN = '## shot all: to 3.6\nview: office\npeople: Burnham, Rayner, Sid\ncamera: knees Burnham Rayner Sid\nBurnham: at -0.62 3.75, faces us\nRayner: at 0 3.75, faces us\nSid: at 0.62 3.75, faces us\n' \
    'Burnham looks: at us\nRayner looks: at us\nSid looks: at us\nRayner face: calm\nBurnham shakes: at 0.5\nRayner shakes: at 0.8\nSid shakes: slight at 1.0\nBurnham nods: at 2.6\nRayner nods: at 2.8\n'
for _i, _w in enumerate(WHO):
    _t = 3.6 + 3.6 * _i
    PLAN += f'\n## shot {_w}: to {_t + 3.6:.1f}\nview: office\npeople: {_w}\ncamera: chest {_w}\n{_w}: at 0 3.75, faces us\n{_w} looks: at us\n' + (f'{_w} face: calm\n' if _w == 'Rayner' else '') + f'{_w} shakes: at {_t + .4:.1f}\n{_w} nods: at {_t + 2.5:.1f}\n'
KING = '\n# K: the King\nhead: house charles\nbody: 1.78 m, build older, man\noutfit: suit 66 70 80, shirt white, tie 206 192 198, trousers 66 70 80, shoes 62 40 32\nflat: smart 150 122 134, square\n'
BEARD = '\n# Ted: a full beard\nhead: house mamdani\nbody: 1.88 m, build average, man\noutfit: suit 84 74 66, shirt 226 220 208, tie 74 92 84, trousers 84 74 66, shoes 40 34 34\n'
F = None


def film():
    global F
    if F is None:
        import film_plan as FP
        rd = lambda k: open(os.path.join(ROOT, 'story', f'head-shake-{k}.txt'), encoding='utf-8').read()      # noqa: E731
        import quickrender as Q
        FP.B.SMOOTH[0] = True; FP.B.SS = 1; Q.people(True)                   # at an animatic's fineness
        F = FP.Film('look3dbench', plan=PLAN, people=rd('people') + KING + BEARD, places=rd('places'))
    return F


def draw(a):
    t, way, look = a
    import blocks_face as BF
    import blocks_flat as FL
    if hasattr(BF, 'WAY'):
        BF.WAY = way; getattr(FL, 'SAME', {}).clear()
    f = film(); im = f.paint(f.state(t), t).convert('RGB')
    if look:
        import house_look as HL
        import quickrender as Q
        im = im.resize((1080, 1920)); im = HL.apply(im) if look == 1 else Q.look(im, (540, 960))
    return im


def pool(J):
    film()
    with ProcessPoolExecutor(4, mp_context=mp.get_context('fork')) as ex:
        return list(ex.map(draw, J))


def grid(rows, out, w=None):
    rows = [[i.resize((w, int(i.height * w / i.width)), Image.LANCZOS) if w else i for i in r] for r in rows]
    S = Image.new('RGB', (sum(i.width for i in rows[0]), sum(r[0].height for r in rows))); y = 0
    for r in rows:
        x = 0
        for i in r:
            S.paste(i, (x, y)); x += i.width
        y += r[0].height
    S.convert('RGB').save(out); print(S.size)


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'still':
        ways = [int(v) for v in sys.argv[3:]] or [0]
        I = pool([(3.6 + 3.6 * i + .1, w, 1) for w in ways for i in range(5)]); print(I[0].size)
        grid([[i for i in I[5 * k:5 * k + 5]] for k in range(len(ways))], sys.argv[2], 480)
    elif c == 'strip':
        a, b = float(sys.argv[4]), float(sys.argv[5]); t0 = 3.6 + 3.6 * WHO.index(sys.argv[3]); ways = [int(v) for v in sys.argv[6:]] or [0]
        T = [t0 + a + i / 12 + 1e-4 for i in range(int(round((b - a) * 12)))]
        I = pool([(t, w, 2) for w in ways for t in T]); n = len(T)
        grid([I[n * k:n * k + n] for k in range(len(ways))], sys.argv[2], 300)
    else:
        d, way = sys.argv[2], int(sys.argv[3]); os.makedirs(d, exist_ok=True); f = film(); a, b = (float(v) for v in sys.argv[4:6]) if len(sys.argv) > 5 else (0, f.dur)
        J = [(i / 12 + 1e-4, way, 2) for i in range(int(a * 12), int(b * 12))]
        with ProcessPoolExecutor(4, mp_context=mp.get_context('fork')) as ex:
            for n, im in enumerate(ex.map(draw, J)):
                im.save(f'{d}/{int(a * 12) + n:04d}.png')
                if n % 40 == 0:
                    print(n, len(J), flush=True)
