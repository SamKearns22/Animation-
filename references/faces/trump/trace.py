# Donald Trump. Known by: 1 the hair: one pale gold sheet combed forward, then swept across and out past his left temple in a blunt wing, thin at the brow, full over the ears; 2 a tanned orange face with paler skin
# round the eyes; 3 small, narrowed eyes far back under low, bushy, straw-coloured brows, bags beneath; 4 a small pursed mouth, corners down, on a long heavy jaw that spreads into jowls and a soft second chin.
# (traced from a01, 6.6 degrees off straight, put level; checked on a02; the hair at three-quarter from a03 and references/midterminal/trump-3)
# 31 Dec, Sam: "base its Trump more like our Trump from MidTerminal, just with the new kit". So the front is now traced off MidTerminal's own drawing (animations/midterminal-vertical.mp4 at 12.0 s, on the same grid: 100 units
# between the eyes): the long oval face, the tall smooth yellow dome, the pale lick of fringe lying across his forehead, pale discs round narrow blue eyes, flat gold brows. The side view is still the photos'.
_L = [(-119, 27), (-119, 27), (-130, 8), (-140, -18), (-143, -36), (-142, -62), (-137, -92), (-132, -126), (-125, -150), (-111, -169), (-89, -184), (-51, -200), (-2, -206), (48, -200), (73, -189), (90, -170), (110, -148), (128, -125), (138, -100), (143, -70), (143, -45), (139, -18), (132, 4), (121, 27), (121, 27)]
_LICK = [(33, -83), (33, -83), (14, -76), (-32, -70), (-72, -71), (-96, -69), (-108, -64), (-115, -69), (-124, -86), (-126, -97), (-118, -106), (-92, -114), (-62, -116), (-32, -110), (-2, -100), (22, -90)]
_disc = lambda x, y, a, b: [(x + a * c, y + b * d) for c, d in ((1, 0), (.87, .5), (.5, .87), (0, 1), (-.5, .87), (-.87, .5), (-1, 0), (-.87, -.5), (-.5, -.87), (0, -1), (.5, -.87), (.87, -.5))]
_X = lambda q: [(-x, y) for x, y in q]
P = dict(house=True, skull_to=100, lw=2.7, mouth_y=119, jaw_drop=27, rest=dict(lids=1.),
    push=[],
    col=dict(skin=(228, 156, 109), shade=(204, 132, 88), hair=(233, 198, 131), hair_in=(196, 156, 92), strand=(190, 152, 92), brow=(184, 138, 83), lip=(214, 138, 104), line=(168, 104, 66), iris=(96, 122, 156), cloth=(29, 37, 67), nostril=(112, 74, 48)),
    head=[(-204, 0), (-195, 50), (-175, 86), (-145, 104), (-100, 113), (-50, 116), (0, 117.5), (27, 118.5), (50, 118), (70, 115.5), (90, 111), (110, 103), (130, 93), (150, 79), (165, 65), (177, 47), (184, 28), (187, 0)],
    profile=profile(-204, 187, tip=62, tipz=82, base=76, mouth=119, brow=54), back=skull(-204),
    neck=dict(w=58, front=-12, back=-160, top=84, foot=250, flare=.10), bust=[(230, 66, 44), (236, 116, 70), (252, 180, 90), (280, 240, 102), (326, 264, 112), (430, 272, 120)],
    ear=dict(y=20, z=-118, flare=50, shape=[(0, -36), (10, -50), (25, -55), (37, -42), (41, -16), (37, 8), (28, 28), (16, 42), (4, 46), (-6, 36), (-8, 8)], lines=[[(8, -6), (17, 6), (20, 20)]]),
    hair=[dict(
        front=_L + [(114, 0), (110, -30), (107, -52), (100, -68), (100, -68), (82, -79), (57, -83), (33, -83), (14, -76), (-32, -70), (-72, -71), (-96, -69), (-96, -69), (-104, -50), (-109, -20), (-114, 10), (-119, 27), (-119, 27)],
        outer=[(-98, 98), (-112, 72)] + _L + [(112, 72), (98, 98)],
        side=[(-100, 40), (-84, 40), (-80, 0), (-72, -42), (-54, -78), (-30, -96), (4, -104), (36, -112), (58, -134), (62, -160), (44, -188), (6, -212), (-50, -228), (-120, -226), (-186, -204), (-240, -156), (-270, -88), (-276, -16), (-262, 42), (-234, 84), (-200, 98), (-170, 70), (-158, 20), (-146, -10), (-126, -14), (-112, 12)],
        turn=(38, 62), inner_from=999, lift=6)],
    patches=[dict(p=_LICK, c=(245, 221, 168))],
    strands=[dict(p=p, c=c, w=2.0) for p, c in (([(-93, -176), (-72, -160), (-60, -138), (-53, -117)], (246, 225, 176)), ([(-62, -180), (-44, -164), (-34, -138), (-28, -112)], (190, 152, 92)), ([(-40, -182), (-20, -164), (-8, -132), (0, -102)], (246, 225, 176)),
              ([(-12, -182), (8, -162), (20, -128), (27, -94)], (190, 152, 92)), ([(12, -182), (34, -160), (46, -124), (53, -86)], (246, 225, 176)), ([(38, -182), (58, -158), (71, -120), (79, -80)], (190, 152, 92)), ([(60, -178), (82, -152), (95, -114), (103, -70)], (246, 225, 176)))]
        + [dict(p=q, w=2.6, c=(24, 20, 22), face=.02) for q in ([(33, -83), (14, -76), (-32, -70), (-72, -71), (-96, -69), (-108, -64)], [(-108, -64), (-115, -69), (-124, -86), (-126, -97), (-118, -106)], [(-118, -106), (-92, -114), (-62, -116), (-32, -110), (-2, -100), (22, -90), (33, -83)])]
        + [dict(p=[(-80, -92), (-98, -94), (-90, -100), (-56, -104), (-24, -101), (0, -95)], w=1.6, c=(214, 180, 120))]
        + [dict(p=p, side=1) for p in ([(50, -140), (-20, -186), (-110, -196), (-196, -164), (-248, -104)], [(20, -112), (-60, -150), (-150, -156), (-226, -110)], [(-60, -76), (-120, -106), (-200, -92), (-256, -44)], [(-150, 0), (-196, -20), (-252, 4)])],
    eyes=both(dict(up=[(27, 1), (36, -3), (50, -6), (62, -4), (74, 1)], lo=[(27, 1), (38, 4), (50, 5.5), (62, 4), (74, 1)], iris=(50, -.5, 6.8), lash=3.2, low=1.5, crease=[])),
    brows=both(dict(p=[(18, -36), (19, -42), (28, -46), (50, -48), (72, -44), (96, -36), (96, -36), (62, -35), (32, -34)])),
    nose=dict(lines=[dict(p=[(-17, 45), (-25, 50), (-29, 58), (-26, 65), (-16, 67)], w=2.4), dict(p=[(17, 45), (25, 50), (29, 58), (26, 65), (16, 67)], w=2.4), dict(p=[(-14, 52), (-12, 60)], w=2.0), dict(p=[(14, 52), (12, 60)], w=2.0),
                    dict(p=[(-10, 67), (-6, 69), (-2, 66), (2, 66), (6, 69), (10, 67)], w=2.2), dict(p=[(-6, 6), (-8, 26), (-10, 46)], w=1.6, c=(150, 92, 58))],
              fill=[_disc(-11, 62, 8, 4.5), _disc(11, 62, 8, 4.5)]),
    lines=[dict(p=q, w=1.8, smile=1) for q in ([(31, 64), (40, 90), (52, 118), (66, 142), (78, 158)], [(-31, 64), (-40, 90), (-52, 118), (-66, 142), (-78, 158)])]
        + [dict(p=q, w=1.5) for q in ([(46, 88), (60, 118), (72, 144)], [(-46, 88), (-60, 118), (-72, 144)])]
        + [dict(p=q, w=1.5, brow=1) for q in ([(-42, -58), (-16, -61), (20, -60), (44, -58)], [(-18, -56), (8, -57), (30, -56)])],
    mouth=dict(ot=[(-38, 118), (-24, 114), (-10, 111), (0, 113), (10, 111), (24, 114), (38, 118)], it=[(-38, 118), (-18, 117), (0, 117), (18, 117), (38, 118)], ib=[(-38, 118), (-18, 117), (0, 117), (18, 117), (38, 118)], ob=[(-38, 118), (-22, 128), (0, 131), (22, 128), (38, 118)], w=2.6, teeth=9, corner=[]),
    looks=dict(                                                  # singing and pleased with himself: joyful's smile, but the brows stay down on his eyes in Midterminal's V (joyful lifts them up under his fringe, and they were gone)
        glad=dict(smile=1.2, lids=1.08, squint=.12, browR=-.1, browL=-.1, frown=.55),
        listless=dict(smile=-.22, lids=1.28, squint=.0, browR=.35, browL=.35, worry=.3, frown=.0),      # This Again (2 Jan): slumped at his desk with nothing to do; the lids far enough up that his eyes show when they lift
        loving=dict(smile=.75, lids=2.3, squint=.0, browR=.6, browL=.6, worry=.9),      # the one fond look at the ghost (Sam, 31 Dec: "look lovingly at Epstein once during the song"); worry under .5, or he frowns on a sung word
        **{'glad big': dict(smile=1.3, lids=1.16, squint=.10, browR=.1, browL=.1, frown=.45)}),
    clothes=suit(shirt=(240, 238, 234), tie=(186, 34, 42), jacket_dark=(29, 37, 67), top=222, w=80),
    shades=[dict(c=(236, 177, 136), p=q) for q in (_disc(52, 0, 32, 20), _disc(-52, 0, 32, 20))])      # the pale discs round his eyes
