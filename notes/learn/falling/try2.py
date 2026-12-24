import sys, copy
import falltest as FT, weightfall as W
from multiprocessing import Pool
who = 'm_average'
raw = FT.rec(who, 'banana', raw=True)
m = FT.M.fit(who, FT.off_mat(who, raw, 1.42, 1.80))
i = int(1.12 * 24)
S = W.start(who, m, i)
def one(a):
    n, kick, back, up, st = a
    fly = dict(chest=-5, head=10, uarmL=120, uarmR=150, farm=40, thighL=95, thighR=45, shinL=-12, shinR=-30)
    go = dict(chest=-10, head=5, uarmL=80, uarmR=110, farm=50, thighL=80, thighR=-10, shinL=-10, shinR=-4)
    land = dict(chest=20, head=40, uarmL=100, uarmR=170, farm=50, thigh=95, shin=-60)
    limp = dict(chest=0, head=0, uarm=40, farm=30, thigh=30, shin=-45)
    q, K = W.run(who, S, [(0, go, st), (.17, fly, st), (.42, land, .8), (.75, limp, .10)], seconds=2.4, slick=[(0, .6, 'L')],
                 push=[(0, .12, 'footL', (kick, 0)), (0, .16, 'chest', (-back, up)), (.0, .16, 'pelvis', (back * .55, up))])
    return f'k{kick} b{back} u{up}', who, m[:i] + W.frames(q, K)
V = [(0, 300, 500, 700, 1.4), (1, 400, 700, 900, 1.6), (2, 300, 900, 1000, 1.6)]
if __name__ == '__main__':
    with Pool(3) as p:
        R = p.map(one, V)
    FT.look('/tmp/ref/w2.jpg', R + [('recorded', who, m)], t=[1.12 + .11 * x for x in range(10)] + [3.], cols=11, H=170, wide=1.9)
