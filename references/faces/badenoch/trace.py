# Known by: 1 long thin plaits from a rounded hairline, falling past the shoulders; 2 a round, smooth, wide-cheeked face, level stare;
# 3 arched brows over large almond eyes; 4 full lips, closed, a dimple at each corner; a broad soft nose.   (traced from k01)
import math
S = lambda p: [(-x, y) for x, y in p]
_out = [(0, -178), (44, -172), (84, -152), (114, -120), (134, -80), (146, -30), (154, 30), (162, 100), (170, 170), (176, 240), (180, 318)]
_in = [(92, 330), (90, 250), (90, 190), (96, 140), (101, 100), (102, 50), (101, 0), (98, -44), (86, -84), (60, -112), (30, -126), (0, -131)]
def _x(poly, y):
    q = sorted((b, a) for a, b in poly); ys = [a for a, _ in q]; xs = [b for _, b in q]
    for i in range(len(q) - 1):
        if ys[i] <= y <= ys[i + 1]:
            return xs[i] + (xs[i + 1] - xs[i]) * (y - ys[i]) / max(1e-6, ys[i + 1] - ys[i])
    return xs[0] if y < ys[0] else xs[-1]
_pl = []
_v = lambda x, y, w, **k: dict(p=[(x - w, y - 5), (x, y + 4), (x, y + 4), (x + w, y - 5)], w=1.5, **k)
for sg in (-1, 1):                                           # the plaits: five a side, each its own row of small Vs with a gap between
    for k in range(5):
        f = (k + .5) / 5; y = -62 - k * 9; edge = []
        while y < 312:
            a, b = _x(_in, y), _x(_out, y); x = a + (b - a) * f; w = (b - a) / 5
            _pl.append(_v(sg * x, y, w * .34, face=.1)); edge.append((sg * (a + (b - a) * (k + 1) / 5), y)); y += 13
        if k < 4:
            _pl.append(dict(p=edge[::3], w=2.2, c=(18, 15, 17), face=.1))
    for a in (10, 27, 44, 61, 78):                           # and combed back from the hairline
        x = 100 * math.sin(math.radians(a)); y = -42 - 90 * math.cos(math.radians(a))
        _pl.append(dict(p=[(sg * x, y), (sg * x * 1.1, y - 18), (sg * x * 1.13, y - 34)], w=1.7, face=.1))
for k in range(6):                                           # the same plaits from the side
    z = -126 - k * 23; y = -40 - 5 * k
    while y < 312:
        _pl.append(_v(z, y, 8, side=1, face=.72)); y += 13
    _pl.append(dict(p=[(z - 12, -50 - 5 * k), (z - 12, 120), (z - 12, 316)], w=2.2, c=(18, 15, 17), side=1, face=.72))
for k in range(5):                                           # and across the back of her head
    x = -46 + 23 * k; y = -70 + 6 * abs(k - 2)
    while y < 312:
        _pl.append(_v(x, y, 8, back=1, face=.3)); y += 13
    if k < 4:
        _pl.append(dict(p=[(x + 11.5, -76), (x + 11.5, 120), (x + 11.5, 316)], w=2.2, c=(18, 15, 17), back=1, face=.3))
P = dict(house=True,
    looks=dict(                                                 # Auld Lang Syne (31 Dec): they meet under the London Eye
        scowl=dict(smile=-1.1, frown=1.5, lids=.72, squint=.35, brow=-.45),
        thaw=dict(smile=.45, frown=.25, lids=.92, browR=.7),
        fond=dict(smile=1.2, wide=.5, lids=.92, brow=.5, squint=.25),
        beam=dict(smile=2.0, wide=1.15, lids=1.0, brow=.7, squint=.3),
        jolted=dict(brow=2.3, worry=.55, lids=1.75, jaw=.95, pucker=.3, smile=-.15),
        ohwell=dict(smile=.7, brow=1.7, worry=.45, lids=1.08)),
    lw=2.7, mouth_y=101, jaw_drop=26, rest=dict(lids=1.02),
    push=[dict(at=(0, 100), r=(60, 28), s=(1.08, 1.12)), dict(at=(54, -2), r=(40, 24), s=(1.08, 1.1), both=1), dict(at=(0, 70), r=(120, 60), s=(1.04, 1.0))],
    col=dict(skin=(140, 98, 70), neck=(126, 87, 61), shade=(114, 77, 53), hair=(34, 29, 31), hair_in=(24, 20, 22), strand=(98, 90, 93), brow=(44, 30, 25), lip=(122, 66, 60), line=(66, 40, 30), iris=(54, 34, 26), nostril=(62, 36, 28), cloth=(34, 38, 62)),
    head=[(-160, 0), (-152, 44), (-132, 74), (-102, 94), (-62, 105), (-15, 109), (30, 109), (65, 106), (95, 99), (120, 87), (142, 69), (160, 45), (171, 22), (175, 0)],
    profile=profile(-160, 175, tip=48, tipz=74, base=62, mouth=101, brow=46), back=[(-160, -100), (-130, -185), (-90, -230), (-50, -248), (10, -240), (50, -220), (90, -186), (114, -170), (230, -146)],
    neck=dict(w=54, front=-28, back=-162, top=70, foot=246, flare=.25), bust=[(222, 40, 26), (230, 76, 50), (248, 132, 66), (276, 184, 78), (326, 212, 90), (430, 222, 100)],
    hair=[dict(front=S(_out[::-1]) + _out[1:] + _in + S(_in[::-1])[1:],
        side=[(-56, -174), (-14, -150), (8, -128), (-10, -100), (-38, -70), (-48, -30), (-48, 20), (-48, 80), (-44, 150), (-36, 220), (-24, 318), (-120, 326), (-200, 322), (-250, 300), (-262, 220), (-262, 130), (-262, 40), (-260, -30), (-240, -96), (-196, -148), (-130, -176)], turn=(44, 74), lift=6, square=.9)],
    strands=_pl + [dict(p=p, side=1, face=.72) for p in ([(-10, -140), (-90, -160), (-180, -130), (-236, -70)], [(-50, -90), (-120, -110), (-200, -70), (-244, -30)])],
    eyes=both(dict(up=[(29, 6), (39, -6), (52, -12), (66, -8), (78, 1)], lo=[(29, 6), (43, 8), (58, 8), (78, 1)], iris=(52, -2, 9.5), lash=4.4, low=1.5, crease=[dict(p=[(34, -9), (50, -18), (66, -15), (82, -4)], w=1.5), dict(p=[(38, 17), (54, 20), (70, 15)], w=1.2)])),
    brows=both(dict(p=[(22, -27), (24, -34), (46, -42), (70, -45), (95, -27), (95, -27), (70, -37), (46, -34), (28, -27)])),
    nose=dict(lines=[dict(p=[(-24, 34), (-35, 42), (-38, 52), (-31, 61), (-21, 59)], w=2.3), dict(p=[(24, 34), (35, 42), (38, 52), (31, 61), (21, 59)], w=2.3), dict(p=[(-21, 59), (-10, 64), (0, 66), (10, 64), (21, 59)], w=2.4)], fill=[[(-26, 59), (-16, 55), (-8, 61), (-16, 64)], [(26, 59), (16, 55), (8, 61), (16, 64)]]),
    lines=[dict(p=q, w=1.8, smile=1) for q in ([(43, 60), (56, 74), (63, 90)], [(-43, 60), (-56, 74), (-63, 90)])] + [dict(p=[(-14, 136), (0, 133), (14, 136)], w=1.5)],
    mouth=dict(ot=[(-49, 100), (-26, 91), (-9, 86), (0, 89), (9, 86), (26, 91), (49, 100)], it=[(-49, 100), (-20, 101), (0, 103), (20, 101), (49, 100)], ib=[(-49, 100), (-20, 101), (0, 103), (20, 101), (49, 100)], ob=[(-46, 102), (-26, 116), (0, 121), (26, 116), (46, 102)], w=2.6, teeth=10, corner=[[(49, 100), (55, 97)], [(-49, 100), (-55, 97)]]),
    clothes=[dict(p=[(-80, 214), (-80, 214), (0, 224), (80, 214), (80, 214), (60, 300), (0, 440), (-60, 300)], c=(140, 98, 70), w=0, over=1), dict(p=[(-58, 222), (-80, 216), (-92, 250), (-70, 330), (-30, 430), (0, 440), (0, 440), (-14, 360), (-40, 290)], c=(240, 240, 242), w=2, over=1), dict(p=[(58, 222), (80, 216), (92, 250), (70, 330), (30, 430), (0, 440), (0, 440), (14, 360), (40, 290)], c=(240, 240, 242), w=2, over=1)])
