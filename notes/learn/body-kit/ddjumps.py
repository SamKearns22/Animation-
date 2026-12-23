# ddjumps.py [WHO ...] : every picture of Dumbsday's battlefield shots, joints only (nothing drawn): a hand or elbow that moves much further in one picture than V2's own does (metres)
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'source'))
import numpy as np, dumbsday_v2_flat as M
from concurrent.futures import ProcessPoolExecutor
D = M.D
class Got(Exception): pass
def one(a):
    who, k = a; shot, t0, t1 = D.SHOTS[k]; got = []
    if who in D.STEPS_OUT.get(shot, ()): return []
    def grab(img, G, pl, *r, **q): got.append((G, pl)); raise Got
    M.draw_flat = grab; M._ink_shadow = lambda *a: None; D.dumbsday = None
    import dumbsday_v2_doom as DD; DD.shadow = lambda *a: None
    was = M.posed; js = []
    M.posed = lambda kw, pl, j, *r, **q: (js.append(j), was(kw, pl, j, *r, **q))[1]
    prev, out = None, []
    for i in range(int(np.ceil(t0 * 12 - 1e-6)), int(round(t1 * 12))):
        t = i / 12; got.clear(); js.clear(); c = D.cam_for(t)
        try: (M.doom(t) if who == 'doom' else M.hero(who, t, c))[1](None, c)
        except Got: pass
        if not got: return []
        G, pl = got[0]; j = js[0]
        now = {n + s: (G[n + M.SIDE[s]] , np.array(j[m + s], float)[:2] * pl.unit) for s in 'LR' for n, m in (('hand', 'wr'), ('el', 'el'))}
        now['hip'] = (G['hipL'], np.array([0, j.get('bob', 0) * pl.unit]))
        if prev:
            for n in now:
                d, v = np.linalg.norm(now[n][0] - prev[n][0]), np.linalg.norm(now[n][1] - prev[n][1])
                if d > .07 + 1.6 * v: out.append(f'{who} {shot} {t:.2f} {n}: {d:.2f} (V2 {v:.2f})')
        prev = now
    return out
if __name__ == '__main__':
    W = sys.argv[1:] or M.HEROES + ['doom']
    J = [(w, k) for w in W for k in range(11) if (D.SHOTS[k][0][0] == 'D') == (w == 'doom')]
    r = []
    with ProcessPoolExecutor(4) as ex:
        for a, q in zip(J, ex.map(one, J)): r += q; print(a, len(q), flush=True)
    print('\n'.join(r[:60])); print(len(r), 'jumps')
