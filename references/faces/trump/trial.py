# TRIAL of Trump's head (2 Jan 2027, Sam: "How could we improve Trump and bring him in line to the same quality"): the head in trace.py, with his features traced again from a01 and a05 (they had been traced from MidTerminal's
# drawing of him), and his hair given what everybody else's has. Nothing uses this file until Sam says yes.
exec(open(os.path.join(REFS, 'trump', 'trace.py')).read())
GOLD, PALE, DEEP, TAN2 = (233, 198, 131), (246, 224, 172), (206, 162, 92), (238, 182, 142)
P['col'].update(brow=(168, 124, 72), lip=(204, 124, 98), line=(146, 84, 52), nostril=(92, 52, 36), hair=GOLD)
P['profile'] = profile(-204, 187, tip=68, tipz=86, base=82, mouth=119, brow=54)
# heavy lids: the fold above, the bag below
P['eyes'] = both(dict(up=[(25, 3), (33, -3), (45, -8), (58, -8), (70, -3), (79, 4)], lo=[(25, 3), (38, 6), (52, 8), (66, 7), (79, 4)], iris=(52, -1, 9.2), lash=3.6, low=1.5,
    crease=[dict(p=[(25, -7), (38, -15), (56, -17), (72, -11), (86, 2)], w=1.7), dict(p=[(30, 15), (46, 24), (64, 24), (80, 15)], w=1.6)]))
# low, bushy, the outer end hanging
P['brows'] = both(dict(p=[(14, -18), (14, -27), (24, -34), (42, -38), (60, -43), (78, -43), (78, -43), (90, -40), (101, -31), (109, -15), (109, -15), (103, -18), (100, -11), (100, -11), (90, -20), (76, -25), (56, -25), (38, -21), (24, -15)]))
P['nose'] = dict(lines=[dict(p=[(-20, 46), (-31, 56), (-34, 67), (-27, 76), (-17, 76)], w=2.3), dict(p=[(20, 46), (31, 56), (34, 67), (27, 76), (17, 76)], w=2.3), dict(p=[(-17, 76), (-9, 81), (0, 83), (9, 81), (17, 76)], w=2.4), dict(p=[(11, 8), (12, 24), (16, 42)], w=1.6)],
                 fill=[[(-25, 75), (-15, 69), (-8, 76), (-16, 80)], [(25, 75), (15, 69), (8, 76), (16, 80)]])
# the fold from nose to cheek, the line down from the corner of the mouth, the crease over the chin
P['lines'] = [dict(p=q, w=1.9, smile=1) for q in ([(36, 62), (50, 80), (60, 102), (64, 122)], [(-36, 62), (-50, 80), (-60, 102), (-64, 122)])] \
    + [dict(p=q, w=1.6) for q in ([(52, 130), (57, 142), (55, 154)], [(-52, 130), (-57, 142), (-55, 154)], [(-22, 153), (0, 147), (22, 153)])] \
    + [dict(p=q, w=1.5, brow=1) for q in ([(-50, -57), (-18, -60), (20, -60), (52, -57)], [(-9, -30), (-7, -20), (-10, -12)])]
P['mouth'] = dict(ot=[(-49, 124), (-30, 116), (-10, 113), (0, 115), (10, 113), (30, 116), (49, 124)], it=[(-49, 124), (-26, 119), (0, 119), (26, 119), (49, 124)], ib=[(-49, 124), (-26, 119), (0, 119), (26, 119), (49, 124)], ob=[(-40, 123), (-20, 130), (0, 132), (20, 130), (40, 123)],
                  w=2.7, teeth=9, corner=[])
P['ear'] = dict(y=22, z=-118, flare=50, shape=[(8, -32), (16, -48), (31, -55), (45, -47), (51, -26), (47, 0), (36, 26), (25, 45), (11, 57), (-3, 56), (-10, 43), (-7, 26), (2, 8), (5, -10)], lines=[[(12, -28), (23, -42), (36, -36), (41, -16), (35, 10), (25, 30)], [(14, -13), (24, -7), (20, 10), (8, 18)]])
# the tan stops short of his eyes: one lumpy shape round each, brow to bag, never an oval
P['shades'] = [dict(c=TAN2, p=[(s * x, y) for x, y in ((20, 0), (26, -14), (46, -21), (70, -20), (88, -12), (95, 2), (88, 16), (72, 28), (50, 31), (31, 23), (21, 11))]) for s in (1, -1)]
P['looks']['listless'] = dict(smile=-.28, lids=.96, squint=.0, browR=.1, browL=.1, worry=.35, frown=-.2)
T = dict(P['three']); P['three'] = T
taper = lambda a, b, w: [*a, *a[-1:], *[(x + w * k, y + w * .8 * k) for (x, y), k in zip(a[::-1], (0., .5, 1., .8, .3))][1:]]      # noqa: E731
streak = lambda a, w, c: dict(p=[(x, y - w * s) for (x, y), s in zip(a, (.1, .8, 1., .7, 0.))] + [a[-1]] + [(x, y + w * s) for (x, y), s in zip(a[::-1], (0., .7, 1., .8, .1))], c=c)      # noqa: E731
T['ear'] = (-75, 30, 1.0, .92)
T['patches'] = [streak(a, w, c) for a, w, c in (
        ([(-150, 30), (-154, -20), (-138, -74), (-104, -114), (-62, -136)], 7, DEEP), ([(-138, 60), (-142, 10), (-120, -46), (-88, -84), (-50, -108)], 6, DEEP), ([(-120, -116), (-76, -146), (-20, -161), (40, -164), (104, -155)], 5, DEEP),
        ([(-128, 0), (-116, -34), (-94, -62), (-72, -80), (-52, -90)], 4, PALE), ([(-130, -92), (-90, -128), (-34, -148), (28, -152), (112, -147)], 5, PALE), ([(-78, -158), (-34, -170), (16, -176), (60, -173), (98, -165)], 4, PALE))] \
    + [dict(p=[(-48, -84), (-20, -108), (30, -121), (84, -128), (138, -139), (143, -127), (126, -114), (126, -114), (104, -110), (96, -103), (96, -103), (66, -106), (52, -99), (52, -99), (28, -108), (12, -106), (12, -106), (-8, -106), (-24, -95)], c=PALE)]
T['strands'] = [dict(p=p, c=(150, 108, 56), w=1.9) for p in ([(-48, -84), (-20, -108), (30, -121), (84, -128), (136, -139)], [(-10, -102), (30, -114), (84, -119), (124, -126)], [(-134, -60), (-100, -100), (-46, -128), (10, -138), (76, -140)], [(-146, -6), (-124, -48), (-90, -80), (-56, -98)], [(-108, -134), (-56, -160), (6, -170), (70, -168)], [(-150, 44), (-142, 74), (-126, 100)], [(-136, 40), (-130, 70), (-114, 100)])]
T['lines'] = [dict(p=[(-60, 122), (-40, 142), (-8, 156)], w=1.5)]
P['strands'] = [s for s in P['strands']]

# the temple and the hair before the ear are silver, as in a03; then the pencil every other head has, along the way the hair is swept
SILVER = (240, 222, 184)
T['patches'] += [dict(p=q, c=SILVER) for q in ([(-50, -50), (-50, -50), (-60, -24), (-66, 6), (-72, 40), (-72, 40), (-62, 38), (-56, 12), (-48, -14), (-52, -40)], [(-62, -66), (-62, -66), (-82, -40), (-94, -8), (-96, 14), (-96, 14), (-86, -4), (-76, -32)])]
import numpy as np, blocks_face
_g = np.random.default_rng(5)
def _pencil(n=60):
    import cv2
    in_ = [smooth_(q).astype(np.float32) for q in T['hair'] + T['rear']]; flow = [np.asarray(s_['p'], float) for s_ in T['strands']] + [np.asarray(q, float) for q in _SWEEP]; out = []
    mid = np.vstack([(f[1:] + f[:-1]) / 2 for f in flow]); way = np.vstack([f[1:] - f[:-1] for f in flow]); way /= np.linalg.norm(way, axis=1)[:, None]
    while len(out) < n:
        p = _g.uniform((-160, -184), (143, 116)); L = _g.uniform(16, 42); q = [p]
        for _ in range(3):
            d = np.linalg.norm(mid - q[-1], axis=1); w = np.exp(-(d / 16) ** 2) + 1e-9; v = (way * w[:, None]).sum(0); q.append(q[-1] + v / np.linalg.norm(v) * L / 3)
        if max(min(cv2.pointPolygonTest(f[:, None], tuple(map(float, k)), True) for k in q) for f in in_) > 4:
            out.append(dict(p=[tuple(k) for k in q], c=(158, 128, 82), w=_g.uniform(.9, 1.5), a=_g.uniform(.45, .85)))
    return out
smooth_ = lambda q: blocks_face.smooth(q, 200, True)
_SWEEP = [[(-150, 30), (-154, -20), (-138, -74), (-104, -114), (-62, -136)], [(-70, 30), (-64, 0), (-58, -40), (-50, -80)], [(-90, 20), (-84, -20), (-72, -56), (-54, -90)], [(-120, -116), (-76, -146), (-20, -161), (40, -164), (104, -155)]]
T['strands'] = T['strands'] + _pencil()
