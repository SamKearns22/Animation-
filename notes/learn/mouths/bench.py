#!/usr/bin/env python3
"""The mouth bench (notes/mouth-job.md): the King says the same words in every way of drawing a mouth, so they can be put side by side. Nothing of the film itself is touched.
    MOUTHS=slide|cut|cut+act|lips+act python3 notes/learn/mouths/bench.py sheet OUT.png T0 T1 [step]      a strip of his face, drawing by drawing
    MOUTHS=... python3 notes/learn/mouths/bench.py run DIR [T0 T1]                                         every drawing of the bench, 540 wide, on twos
"""
import os, re, sys, time
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
from PIL import Image
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'source'))
PLAN = """
line 1 K: This report has been long in the making. Would you like to see the findings or would you prefer to interrupt? | at 0.2, audio milburn-long-in-the-making
line 2 K: Good afternoon and a very Merry Christmas. | after .9, takes 3.4
line 3 K: This year, an epidemic of scalpers and smash-and-grab hoodlums have made it near impossible for many of us to obtain Pokémon cards. | after 0.5, takes 10

## shot m: to line 2 -0.5
view: hall close
people: K
K: at 0 1.5, faces us
K hand R: rest
K face: grave
K looks: us

## shot 1: to line 3 -0.15
view: hall wide
people: K
K: at 0 1.5, faces us
K face: warm
K looks: us
K hand R: on the green chair .36
K nods: at "Merry"

## shot 2: to end +0.4
view: hall close
people: K
K hand R: rest
K face: grave
K looks: us
K shakes: slight at "near"
"""
F = None


def film():
    global F
    if F is None:
        import film_plan as FP
        rd = lambda k: open(os.path.join(ROOT, 'story', f'christmas_preach-{k}.txt'), encoding='utf-8').read()
        FP.B.SMOOTH[0] = True; FP.B.SS = 1                               # at an animatic's fineness, as film_engine does for every review copy
        import quickrender as Q
        Q.people(True)
        F = FP.Film('mouthbench', plan=PLAN, people=rd('people'), places=rd('places'))
    return F


def draw(t):
    f = film()
    return f.paint(f.state(t), t).convert('RGB').resize((1080, 1920))


def small(a):
    t, out = a
    if not os.path.exists(out):
        import quickrender as Q
        Q.look(draw(t), (540, 960)).resize((540, 960), Image.NEAREST).save(out)
    return out


if __name__ == '__main__':
    f = film(); say = [(s['name'], round(s['t0'], 2), round(s['t1'], 2)) for s in f.D['shots']]
    if sys.argv[1] == 'times':
        print(say, f.dur); L = f.actor['K'][None]
        for q in f.lines:
            print(round(q['start'], 2), round(q['end'], 2), [(round(a, 2), w) for a, b, w in q['_heard']])
        for b in L.beats:
            print('beats', [(round(a, 2), w, n) for a, _, n, w in b.at], 'blinks', b.blinks)
        import blocks_speech as BS
        for l in L.L:
            if hasattr(l, 'k'):
                k = [BS.CUT[i] for i in l.k]; ch = sum(a != b for a, b in zip(k, k[1:])); print('%.1f changes a second' % (ch / (len(k) / 12)), ' '.join(k))
    elif sys.argv[1] == 'sheet':
        out, a, b = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); st = float(sys.argv[5]) if len(sys.argv) > 5 else 1 / 12
        T = [a + i * st for i in range(int((b - a) / st) + 1)]
        with ProcessPoolExecutor(4, mp_context=mp.get_context('fork')) as ex:
            I = list(ex.map(draw, T))
        w = f.shot(a)['view']; box = (290, 500, 750, 1080) if 'close' in w else (330, 500, 750, 920)
        I = [i.crop(box).resize((195, int(195 * (box[3] - box[1]) / (box[2] - box[0])))) for i in I]; n = 10
        S = Image.new('RGB', (195 * n, I[0].height * ((len(I) + n - 1) // n)))
        for i, m in enumerate(I):
            S.paste(m, (195 * (i % n), I[0].height * (i // n)))
        S.save(out); print(S.size, len(I))
    else:
        d = sys.argv[2]; os.makedirs(d, exist_ok=True); a, b = (float(v) for v in sys.argv[3:5]) if len(sys.argv) > 4 else (0, f.dur)
        J = [(i / 12 + 1e-4, f'{d}/{i:04d}.png') for i in range(int(a * 12), int(b * 12))]; t0 = time.time()
        with ProcessPoolExecutor(int(os.environ.get('N', 4)), mp_context=mp.get_context('fork')) as ex:
            for i, _ in enumerate(ex.map(small, J, chunksize=4)):
                if i % 40 == 0:
                    print(i, len(J), round(time.time() - t0), flush=True)
