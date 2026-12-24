import sys
import falltest as FT, weightfall as W
import blocks_acts as AC
from multiprocessing import Pool
LIMP = dict(chest=6, head=10, uarm=30, farm=30, thigh=8, shin=-12)


def walk(who):
    """A recorded walk up to the moment the near foot swings past the other (as the kit's own stumble starts)."""
    m = AC.looped(AC._recorded(who, 'walk').plain(), 2.4)
    Wk = FT.M.tracks(who, FT.M.fit(who, m))
    z = lambda i: [W.B.joints(who, Wk[i])['an' + sd][2] for sd in 'LR']
    a = [z(i) for i in range(len(Wk))]
    i0 = next(i for i in range(int(.9 * 24), len(Wk)) if a[i - 1][1] <= a[i - 1][0] + .02 and a[i][1] > a[i][0] + .02)
    return Wk, i0


def trip(who, down=0, speed=1.35):
    Wk, i = walk(who)
    S = list(W.start(who, Wk, i))
    S[3] = S[3] * [speed, 1]
    reach = dict(chest=20, head=-25, uarmL=100, uarmR=80, farm=30, thighL=20, thighR=10, shin=-35)
    brace = dict(chest=8, head=-35, uarmL=120, uarmR=105, farm=45, thigh=-5, shin=-35)
    x = S[1][0]
    st = [(x + .45 + .30 * n, x + 30, -.17 * (n + 1)) for n in range(down)]
    q, K = W.run(who, S, [(0, reach, .9), (.35, brace, .8), (.75 + .1 * down, LIMP, .10 if not down else .2)], seconds=2.6 + .2 * down, pin=[(0, .24, 'R')], push=[(0, .20, 'chest', (260, -60))])
    return f'trip', who, Wk[:i] + W.frames(q, K)


def faint(who):
    q = AC.Q(who)
    F = AC.still(q, q.stand(), .8)
    S = W.start(who, F, 5)
    sag = dict(chest=18, head=30, uarm=4, farm=12, thigh=60, shin=-95)
    q, K = W.run(who, S, [(0, dict(chest=2, head=-12, uarm=2, farm=8, thigh=2, shin=-4), .5), (.12, sag, .22), (.55, LIMP, .05)], seconds=2.6, push=[(.1, .4, 'chest', (70, 0))])
    return 'faint', who, F + W.frames(q, K)


def steps(who, n=4, rise=.17, go=.30):
    """Trips at the top of n steps: the ground is n steps lower ahead (the whole flight is lifted, so the bottom is the floor)."""
    Wk, i = walk(who)
    S = list(W.start(who, Wk, i))
    x, top = S[1][0], n * rise
    S[1] = S[1] + [0, top]
    boxes = [(x - 6, x + .42, top)] + [(x + .42, x + .42 + go * (j + 1), top - rise * (j + 1)) for j in range(n - 1)]
    S[3] = S[3] * [1.6, 1]
    reach = dict(chest=20, head=-20, uarmL=110, uarmR=80, farm=30, thighL=25, thighR=10, shin=-35)
    tuck = dict(chest=40, head=35, uarmL=80, uarmR=60, farm=80, thigh=80, shin=-90)
    q, K = W.run(who, S, [(0, reach, .9), (.40, tuck, .5), (1.4, LIMP, .15)], seconds=3.4, pin=[(0, .22, 'R')], push=[(0, .3, 'chest', (330, -40))], things=boxes)
    for f in Wk[:i]:
        f['root'] = f['root'] + [0, top, 0]
    return 'steps', who, Wk[:i] + W.frames(q, K), boxes


JOB = {'trip': (trip, 'm_average'), 'trip2': (trip, 'm_heavy'), 'faint': (faint, 'm_average'), 'steps': (steps, 'm_average')}


def one(n):
    f, w = JOB[n]
    r = f(w)
    return (n,) + tuple(r[1:])


if __name__ == '__main__':
    with Pool(4) as p:
        R = p.map(one, JOB)
    rows = [r[:3] for r in R if r[0] != 'steps']
    FT.look('/tmp/ref/w3.jpg', rows, t=[.85 + .13 * x for x in range(10)] + [3.], cols=11, H=170, wide=1.9)
    d = R[-1]
    FT.look('/tmp/ref/w4.jpg', [d[:3]], t=[.85 + .15 * x for x in range(16)], cols=8, H=230, wide=2.0, tall=2.9, things=d[3])
