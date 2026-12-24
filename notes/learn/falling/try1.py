import sys
import falltest as FT, weightfall as W
who = sys.argv[1] if len(sys.argv) > 1 else 'm_average'
m = FT.rec(who, 'banana')
i = int((2.92 - 1.75) * 24)
S = W.start(who, m, i)
print({k: round(W.math.degrees(v)) for k, v in S[0].items()}, S[1], S[3])
fly = dict(chest=8, head=20, uarmL=110, uarmR=60, farm=40, thighL=70, thighR=50, shinL=-10, shinR=-40)
land = dict(chest=15, head=35, uarm=60, farm=60, thigh=75, shin=-40)
limp = dict(chest=0, head=0, uarm=20, farm=20, thigh=15, shin=-25)
sd = 'L'
q, K = W.run(who, S, [(0, fly, 1.), (.42, land, .5), (.62, limp, .06)], seconds=2.2, slick=[(0, .5, sd)], push=[(0, .10, 'foot' + sd, (520, 60))])
F = m[:i] + W.frames(q, K)
FT.look('/tmp/ref/w1.jpg', [('weight', who, F), ('recorded', who, m)], t=[.9 + .1 * x for x in range(14)], cols=7)
