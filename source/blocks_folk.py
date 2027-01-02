"""MAP  blocks_folk: invented people who all look different (body kit stage 6, part 3; Sam, 23 Dec: fight, dance, crowds). Nobody real. All flat drawings, front, side and back.

  head(base, hair, ...) ......... an invented head made from the kit's own (invented-man, -woman, -boy, -girl), with another cut of hair, face shape, glasses, beard (BEARD: full, stubble, tache, droopy, pencil, goatee, long), skin and hair colour. Returns
                                  its name, to put in a person's 'face'. HAIR: crop, parted, quiff, curls, bald, beanie / tied, bun, bob, long, curls, crop, beanie; SHAPES: how the face is built
  someone(n, sex, age, build) ... the n-th invented person: a build of blocks_shapes, a head of their own and plain clothes of their own. The same n is always the same person
  folk(n, seed, kids) ........... n people for a crowd: no two next to each other alike (build, skin, hair, top all differ), each put in the cast as 'folk_SEED_I'

A head is worked out once and kept. blocks_face.load asks MADE for a name before it looks in references/faces.
"""
import copy
import re

import numpy as np

import blocks_body as B
import blocks_face as BF
import blocks_flat as FL                                               # noqa: F401  (loads the builds and their clothes)
import blocks_shapes as SH
import blocks_young as YG

_K = lambda t: [tuple(float(v) for v in q.strip(' !').split()) for q in t.split(',') for _ in range(2 if '!' in q else 1)]      # '!' a sharp point


def _sym(half):
    """A front drawing from its right half: outside first (temple up to the crown), then inside (hairline, middle out to the temple)."""
    out, inn = half
    m = lambda p: [(-x, y) for x, y in p]
    return m(out) + out[::-1][1:] + inn[::-1] + m(inn)[1:] if out[-1][0] == 0 else m(out) + out[::-1] + inn[::-1] + m(inn)


def _bumpy(p, amp, n, calm=None):
    """An outline in locks: bumps along it, none where calm(x, y) is true (over the face)."""
    q = BF.smooth(p, 260, True)
    c = q.mean(0)
    L = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
    w = np.ones(len(q)) if calm is None else 1. - np.array([calm(*v) for v in q])
    d = q - c
    d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
    return [tuple(v) for v in (q + d * (amp * (np.abs(np.sin(np.pi * n * L / L[-1])) - .5) * w)[:, None])[::2]]


_NAPE = '-232 62, -206 92, -184 108, -170 114!, -160 92, -150 54, -140 18, -132 -8, -124 -12, -116 8'
_CROP = dict(front=_sym((_K('118 10!, 124 -30, 124 -80, 113 -130, 82 -163, 40 -179, 0 -183'), _K('0 -104, 48 -103, 84 -94, 101 -70!, 108 -38, 111 -4'))),
             outer=_K('-98 80, -112 50, -120 14, -124 -30, -124 -80, -113 -130, -82 -163, -40 -179, 0 -183, 40 -179, 82 -163, 113 -130, 124 -80, 124 -30, 120 14, 112 50, 98 80'),
             side=_K('-106 24!, -92 18, -88 -20, -78 -54!, -50 -66, -14 -82!, 6 -98, 24 -112, 28 -132, 12 -156, -24 -177, -76 -190, -140 -187, -200 -167, -242 -126, -259 -72, -261 -20, -251 26, ' + _NAPE), turn=(38, 62), inner_from=999, lift=4)
_QUIFF = dict(front=_K('-120 14!, -127 -30, -130 -84, -124 -138, -100 -190, -52 -224, 6 -232, 62 -222, 104 -192, 126 -138, 130 -84, 127 -30, 120 14!, 112 -6, 110 -44, 100 -84!, 74 -104, 30 -112, -14 -110, -58 -104, -86 -92, -100 -82!, -109 -44, -112 -6'),
              outer=_K('-98 80, -112 50, -120 14, -127 -30, -130 -84, -124 -138, -100 -190, -52 -224, 6 -232, 62 -222, 104 -192, 126 -138, 130 -84, 127 -30, 120 14, 112 50, 98 80'),
              side=_K('-106 24!, -90 20, -86 -14, -78 -48!, -46 -66, -10 -84!, 10 -100, 34 -112, 54 -146, 48 -190, 14 -222, -44 -232, -110 -222, -180 -198, -236 -150, -264 -84, -266 -20, -254 26, ' + _NAPE), turn=(38, 62), inner_from=999, lift=6)
_CURLS = dict(front=_bumpy(_sym((_K('126 26!, 146 -20, 154 -80, 142 -146, 108 -196, 58 -222, 0 -230'), _K('0 -92, 50 -92, 88 -84, 104 -58!, 110 -30, 114 6'))), 13, 23, lambda x, y: abs(x) < 118 and y > -110),
              outer=_bumpy(_K('-108 80, -128 50, -138 14, -148 -30, -152 -84, -140 -146, -106 -196, -56 -222, 0 -230, 56 -222, 106 -196, 140 -146, 152 -84, 148 -30, 138 14, 128 50, 108 80'), 11, 19),
              side=_bumpy(_K('-104 26!, -88 16, -84 -20, -72 -52!, -44 -66, -6 -80!, 22 -92, 44 -120, 44 -164, 14 -204, -40 -226, -110 -230, -180 -212, -236 -172, -274 -112, -288 -44, -278 20, -254 70, -222 106, -186 126!, -160 96, -150 54, -140 18, -132 -8, -124 -12, -116 8'), 12, 24, lambda z, y: z > -150 and y > -124), turn=(38, 62), inner_from=999, lift=9)
_BEANIE = dict(front=_sym((_K('124 -36!, 128 -70, 122 -120, 100 -166, 56 -197, 0 -207'), _K('0 -72, 50 -70, 98 -62, 118 -40!'))),
               outer=_K('-104 84, -118 40, -126 -20, -128 -70, -122 -120, -100 -166, -56 -197, 0 -207, 56 -197, 100 -166, 122 -120, 128 -70, 126 -20, 118 40, 104 84'),
               side=_K('-120 -8!, -70 -34, -10 -56, 42 -70!, 50 -100, 40 -142, 8 -182, -50 -208, -120 -212, -190 -192, -240 -150, -268 -90, -274 -30, -262 30, -240 76, -214 104!, -180 80, -150 30'), turn=(50, 74), inner_from=999, lift=9)
_LONG = dict(front=_sym((_K('96 214!, 128 208, 148 170, 152 100, 146 20, 140 -70, 122 -140, 84 -184, 40 -200, 0 -202'), _K('0 -132!, 44 -106, 84 -66, 106 -16, 116 50, 112 120, 98 180'))),
             side=_K('-70 208!, -62 150, -66 70, -70 0, -58 -50, -24 -90, 10 -124!, 30 -142, 14 -172, -26 -194, -82 -204, -146 -198, -206 -174, -250 -128, -274 -70, -280 0, -280 90, -270 170, -248 214!, -190 224, -120 220'), turn=(44, 74), lift=6, square=.9, inner_from=999)
_BOB = dict(front=_sym((_K('100 128!, 130 122, 144 70, 146 0, 142 -78, 124 -142, 86 -184, 40 -200, 0 -203'), _K('0 -130!, 46 -104, 86 -64, 106 -16, 114 40, 106 90'))),
            side=_K('-66 124!, -54 70, -62 14, -66 -20, -56 -54, -22 -92, 10 -124!, 30 -142, 14 -172, -26 -194, -82 -204, -146 -198, -206 -174, -250 -128, -272 -70, -276 0, -268 70, -252 124!, -200 134, -120 132'), turn=(44, 74), lift=6, square=.9, inner_from=999)
_L = lambda *P, **k: [dict(p=_K(p), **k) for p in P]
_LINES = dict(crop=[], beanie=_L('-116 -84, -60 -100, 0 -104, 60 -100, 116 -84') + _L('48 -100, -20 -84, -90 -54, -180 -4, -268 30', side=1) + _L('-120 24, 0 40, 120 24', back=1),
              quiff=_L('-70 -124, -30 -168, 20 -196', '-20 -124, 16 -168, 58 -190', '34 -124, 64 -156, 92 -166') + _L('0 -112, -10 -160, -60 -196', '-50 -84, -100 -140, -170 -164', '-90 -40, -160 -90, -230 -100', side=1),
              curls=_L('-60 -130, -40 -150, -20 -130', '20 -160, 44 -176, 62 -154', '70 -112, 92 -124, 104 -104', '-104 -120, -84 -140, -64 -120') + _L('-20 -130, -44 -150, -66 -130', '-110 -170, -136 -186, -158 -166', '-150 -90, -176 -106, -196 -84', '-210 -30, -232 -44, -250 -22', side=1),
              long=_L('0 -196, 60 -150, 108 -80, 130 40, 126 160', '0 -196, -60 -150, -108 -80, -130 40, -126 160') + _L('0 -150, -80 -100, -100 20, -100 190', '-40 -180, -150 -120, -180 20, -180 200', '-110 -196, -220 -110, -240 20, -236 190', side=1) + _L('-20 -190, -60 -60, -70 180', '20 -190, 60 -60, 70 180', back=1),
              bob=_L('0 -196, 58 -150, 104 -80, 122 20, 120 90', '0 -196, -58 -150, -104 -80, -122 20, -120 90') + _L('0 -150, -80 -100, -100 0, -96 110', '-50 -180, -150 -120, -178 0, -172 116', '-120 -194, -220 -110, -234 0, -224 110', side=1) + _L('-20 -190, -60 -60, -66 110', '20 -190, 60 -60, 66 110', back=1))
_BUN = dict(front=_K('0 -136, 30 -144, 44 -172, 38 -204, 18 -222, 0 -226, -18 -222, -38 -204, -44 -172, -30 -144'), side=_K('-196 -126, -178 -158, -184 -196, -212 -218, -246 -216, -270 -192, -272 -158, -250 -134, -224 -124'), mid=[(-240, -224), (-100, -226)], behind=True, turn=(38, 62), inner_from=999, lift=0)
_SETS = dict(crop=[_CROP], quiff=[_QUIFF], curls=[_CURLS], beanie=[_BEANIE], long=[_LONG], bob=[_BOB], bald=[])
# a bun tied high on the crown, so that it shows from the front too (Keyboard Karen: "hair tied up in a bun")
_TOPBUN = dict(front=_K('0 -176, 34 -184, 60 -204, 66 -236, 48 -266, 14 -280, -20 -278, -52 -262, -67 -232, -58 -202, -32 -184'), side=_K('-92 -176, -56 -186, -30 -206, -24 -238, -44 -268, -80 -282, -116 -278, -146 -258, -156 -226, -142 -196, -118 -182'), mid=[(-160, -276), (-20, -280)], behind=True, top=True, turn=(38, 62), inner_from=999, lift=0)
_COIL = _L('-46 -216, -18 -246, 22 -248, 46 -226', '-30 -200, 4 -216, 40 -206') + _L('0 0, 0 0', '-136 -222, -108 -252, -66 -250, -42 -226')[1:]
# children's own cuts, drawn on the grown-up's head like every other and grown back with it (blocks_young)
_FR = '-60 -54!, -40 -66, -20 -52!, 4 -64, 26 -50!, 46 -64, 66 -52!, 84 -62, 100 -48!'
_FRINGE = dict(front=_K('-118 16!, -127 -30, -129 -80, -119 -130, -90 -172, -44 -194, 8 -198, 58 -190, 98 -160, 122 -116, 129 -62, 125 -20, 118 16!, 112 -8, 109 -30, 100 -46!, 84 -62, 66 -50!, 46 -66, 26 -52!, 4 -68, -20 -54!, -40 -68, -60 -54!, -84 -64, -100 -46!, -109 -30, -112 -8'),
               outer=_K('-98 80, -112 50, -120 14, -127 -30, -129 -80, -119 -130, -90 -172, -44 -194, 8 -198, 58 -190, 98 -160, 122 -116, 129 -62, 125 -20, 119 14, 112 50, 98 80'),
               side=_K('-106 26!, -90 22, -84 -8, -72 -34!, -50 -48, -34 -40!, -8 -56, 14 -46!, 40 -60, 50 -56!, 58 -84, 50 -128, 24 -164, -20 -188, -76 -200, -140 -196, -200 -174, -244 -130, -264 -74, -266 -20, -256 26, -236 66, -210 98, -186 116, -172 118!, -162 92, -152 54, -142 18, -134 -8, -124 -12, -116 8'), turn=(38, 62), inner_from=999, lift=7)
_BOBF = dict(_BOB, front=_sym((_K('100 128!, 130 122, 144 70, 146 0, 142 -78, 124 -142, 86 -184, 40 -200, 0 -203'), _K('0 -52, 24 -58, 50 -50, 76 -56, 100 -44!, 110 -10, 114 40, 106 90'))),
             side=_K('-66 124!, -54 70, -62 14, -64 -10, -58 -42!, -20 -52, 48 -56!, 56 -84, 48 -130, 16 -172, -26 -194, -82 -204, -146 -198, -206 -174, -250 -128, -272 -70, -276 0, -268 70, -252 124!, -200 134, -120 132'))
_LONGF = dict(_LONG, front=_sym((_K('96 214!, 128 208, 148 170, 152 100, 146 20, 140 -70, 122 -140, 84 -184, 40 -200, 0 -202'), _K('0 -52, 24 -58, 50 -50, 76 -56, 100 -44!, 110 -10, 116 50, 112 120, 98 180'))),
              side=_K('-70 208!, -62 150, -66 70, -68 0, -60 -40!, -20 -52, 48 -56!, 56 -84, 48 -130, 16 -172, -26 -194, -82 -204, -146 -198, -206 -174, -250 -128, -274 -70, -280 0, -280 90, -270 170, -248 214!, -190 224, -120 220'))
_SETS.update(fringe=[_FRINGE], bobfringe=[_BOBF], longfringe=[_LONGF])
_LINES.update(fringe=_L('-10 -176, -50 -140, -62 -84', '6 -180, 0 -130, -6 -86', '22 -176, 60 -140, 72 -84') + _L('-90 -180, -30 -130, 0 -76', '-120 -176, -96 -110, -70 -60', '-160 -170, -206 -100, -216 -20', side=1),
              longfringe=_L('0 -190, -6 -130, -10 -70', '-30 -186, -60 -130, -62 -70', '30 -186, 60 -130, 64 -70', '-120 -60, -132 40, -126 160', '120 -60, 132 40, 126 160') + _L('-20 -186, 20 -130, 30 -72', '-80 -196, -150 -110, -170 20, -176 200', '-130 -196, -220 -110, -240 20, -236 190', side=1) + _L('-20 -190, -60 -60, -70 180', '20 -190, 60 -60, 70 180', back=1))
_LINES['bobfringe'] = _LINES['longfringe'][:3] + _L('-20 -186, 20 -130, 30 -72', '-80 -196, -140 -110, -160 0, -166 110', '-124 -194, -210 -110, -226 0, -220 104', side=1) + _L('-20 -190, -60 -60, -66 110', '20 -190, 60 -60, 66 110', back=1)
KIDCUT = dict(boy={5: 'fringe', 8: 'parted', 11: 'quiff', 15: 'curls'}, girl={5: 'bobfringe', 8: 'tied', 11: 'longfringe', 15: 'long'})      # the stand-ins'
HAIR = dict(boy=('fringe', 'fringe', 'crop', 'parted', 'quiff', 'curls'), girl=('bobfringe', 'tied', 'longfringe', 'long', 'bob', 'curls'), m=('crop', 'parted', 'quiff', 'curls', 'bald', 'beanie'), w=('tied', 'bob', 'long', 'curls', 'bun', 'crop', 'beanie'))

# how a face is built: soft patches moved or scaled (blocks_face.pushed; the house finish halves them, so they are written double)
SHAPES = dict(
    plain=[], square=[dict(at=(84, 96), r=(46, 60), s=(1.5, 1.), both=1)], long=[dict(at=(0, 150), r=(170, 70), s=(.90, 1.34), t=(0, 26))], round=[dict(at=(0, 60), r=(150, 90), s=(1.26, .94)), dict(at=(0, 170), r=(100, 40), t=(0, -16))],
    narrow=[dict(at=(0, 90), r=(140, 100), s=(.76, 1.06))], pointed=[dict(at=(80, 130), r=(60, 56), s=(.40, 1.), both=1), dict(at=(0, 172), r=(60, 30), t=(0, 14))])
NOSES = dict(plain=[], big=[dict(at=(0, 50), r=(34, 36), s=(1.7, 1.4), z=22)], broad=[dict(at=(0, 58), r=(36, 22), s=(1.9, 1.05), z=4)], small=[dict(at=(0, 54), r=(34, 34), s=(.70, .70), z=-14)])
GLASSES = dict(round=dict(rim=[(53 + 34 * np.cos(t), 6 + 32 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 16, endpoint=False)], z=60, bow=.0042, bridge=[(-19, 2), (0, -3), (19, 2)], arm=(87, 4, -4), w=4.2, c=(52, 46, 46), glint=0, arm_w=3.6),
               square=dict(rim=[(17, -6), (24, -13), (60, -15), (97, -14), (106, -7), (104, 14), (97, 34), (82, 44), (56, 46), (36, 42), (22, 28), (17, 10)], z=60, bow=.0042, bridge=[(-18, 0), (0, -4), (18, 0)], arm=(105, -8, 0), w=7, c=(40, 34, 36), glint=0, arm_w=6))
BEARD = dict(full=dict(edge=[(0, 92), (6, 89), (14, 82), (24, 79), (34, 84), (46, 88), (58, 80), (68, 64), (80, 46), (92, 26), (102, 8), (112, 4), (118, 30), (128, 120)], thick=5, down=1.1),
             stubble=dict(kind='stubble', edge=[(0, 80), (6, 79), (14, 77.5), (24, 77.5), (34, 83), (46, 88), (58, 80), (68, 64), (80, 46), (92, 26), (102, 8), (112, 4), (118, 30), (128, 120)], thick=0, down=0),
             long=dict(kind='long', edge=[(0, 92), (6, 89), (14, 82), (24, 79), (34, 84), (46, 88), (58, 80), (68, 64), (80, 46), (92, 26), (102, 8), (112, 4), (118, 30), (128, 120)], thick=6, down=1.),
             tache=dict(kind='tache', edge=[(0, 84), (8, 79), (18, 83), (27, 96), (33, 113), (35, 122)], foot=[(0, 101), (8, 103), (18, 107), (26, 114), (31, 122), (35, 123)], thick=5, down=.2),
             goatee=dict(kind='goatee', edge=[(0, 92), (6, 88), (14, 84), (22, 92), (28, 108), (32, 126), (35, 148), (38, 170), (42, 230), (128, 230)], thick=4, down=.6),
             pencil=dict(kind='tache', edge=[(0, 90), (8, 87), (18, 92), (27, 102), (33, 111)], foot=[(0, 97), (8, 96), (18, 100), (27, 108), (33, 113)], thick=2, down=0),
             droopy=dict(kind='tache', edge=[(0, 82), (8, 77), (20, 80), (32, 96), (42, 118), (49, 138), (53, 158)], foot=[(0, 112), (10, 115), (22, 120), (34, 134), (43, 152), (49, 162), (53, 160)], thick=10, down=.2))      # (Sam, 25 Dec: "Add them to our kits for our citizens and crowds to use")


def _kinds(b, n, old, hair):
    """Which beard the n-th man of a crowd has. b: the plain pick (full, tache or none). Its own dice, so that everything else about him stays as it was."""
    r = np.random.default_rng(104729 * n + 5); u = r.random()
    if b == 'full':
        return 'long' if u < (.30 if old else .07) else 'goatee' if u < (.42 if old else .36) else 'full'
    if b == 'tache':
        return 'droopy' if u < (.55 if old else .25) else 'pencil' if u > .92 else 'tache'
    return 'stubble' if u < (.10 if old else .24) else None
SKINS = [dict(skin=(240, 202, 176), shade=(218, 172, 146)), dict(skin=(236, 190, 160), shade=(212, 160, 130)), dict(skin=(216, 164, 126), shade=(190, 136, 100)), dict(skin=(186, 130, 92), shade=(160, 106, 72)),
         dict(skin=(142, 94, 66), shade=(118, 74, 50)), dict(skin=(104, 68, 50), shade=(84, 52, 38))]
_LIP = [(206, 134, 118), (202, 126, 110), (186, 108, 92), (158, 88, 76), (124, 66, 58), (102, 54, 50)]
HAIRS = dict(black=(44, 38, 40), dark=(70, 50, 40), brown=(110, 76, 50), copper=(172, 92, 48), blond=(206, 166, 98), grey=(168, 166, 164), white=(214, 212, 206))
WOOL = ((150, 60, 54), (56, 88, 112), (94, 104, 74), (196, 150, 70))
MADE = {}                                                              # name -> how that head is made


def _build(base, hair, shape, nose, glasses, beard, skin, col, wool, old=0):
    kid = re.fullmatch(r'invented-(boy|girl)-(\d+)', base)                  # a child is grown from our grown-ups (blocks_young), so every haircut, nose and face shape works on one
    P = copy.deepcopy(BF.load(dict(boy='invented-man', girl='invented-woman')[kid[1]] if kid else base))
    c = P['col']
    sk = SKINS[skin]
    h = HAIRS[col]
    dk = lambda q, a: tuple(int(v * a) for v in q)
    line = dk(h, .66) if sum(h) > 200 else tuple(min(255, int(v * 1.75 + 14)) for v in h)       # drawn strands show on black hair too
    c.update(sk, hair=h, hair_in=dk(h, .7), strand=line, brow=dk(h, .80) if sum(h) < 460 else dk(h, .72), lip=_LIP[skin] if 'woman' in base or 'girl' in base else dk(sk['shade'], .93), line=dk(sk['shade'], .72), ear=sk['skin'], cloth=(60, 70, 90))
    c.pop('blush', None)
    if 'iris' in c and skin > 1:
        c['iris'] = (74, 52, 40)
    if hair == 'beanie':
        c.update(hair=wool, strand=dk(wool, .72), hair_in=dk(wool, .7))
    if hair in _SETS:
        P['hair'] = copy.deepcopy(_SETS[hair])
        P['strands'] = copy.deepcopy(_LINES.get(hair, []))
        if not P['hair']:
            P.pop('hair')
            P['strands'] = []
    elif hair == 'bun':
        P['hair'] = [P['hair'][0], copy.deepcopy(_BUN)]
        P['strands'] = [q for q in P['strands'] if q['p'][0][0] > -280]
    elif hair == 'topbun':
        P['hair'] = [P['hair'][0], copy.deepcopy(_TOPBUN)]
        P['strands'] = [q for q in P['strands'] if q['p'][0][0] > -280]
    P['push'] = list(P.get('push', [])) + SHAPES[shape] + NOSES[nose]
    if old:
        _age(P, old)
    if glasses:
        P['glasses'] = copy.deepcopy(GLASSES[glasses])
    if beard:
        P['beard'] = copy.deepcopy(BEARD[beard])
        if P['beard'].get('kind') == 'stubble' and 'nose' in P:        # it grows right up to THIS nose, however long: set at one height for everybody, a bare patch showed over his lip (Sam, 30 Dec: "beard coverage")
            foot = max(float(np.asarray(q['p'], float)[:, 1].max()) for q in P['nose']['lines'])
            P['beard']['under'] = foot + 3.
        c.update(beard=h if hair != 'beanie' else HAIRS[col], beard_ink=(24, 20, 22))
    return YG.young(P, int(kid[2]), kid[1]) if kid else P


def _age(P, old):
    """Years on an invented face, as the traced real ones have them: old 1, late thirties to mid forties (a fold beside the mouth, a crease under each eye); 2, fifty or so (deeper folds,
    bags, two lines between the brows, one across the forehead, the corners of the mouth pulled down). Plain pen lines, no shading."""
    ym = P.get('mouth_y', 110)
    mir = lambda q: [(-x, y) for x, y in q]                                                         # noqa: E731
    both = lambda q, **k: [dict(p=q, **k), dict(p=mir(q), **k)]                                     # noqa: E731
    fold = [(31, ym - 46), (43, ym - 30), (50, ym - 10)] if old == 1 else [(31, ym - 48), (47, ym - 30), (56, ym - 6), (55, ym + 10)]
    L = both(fold, w=1.5 if old == 1 else 1.9, smile=1)
    if old > 1:
        L += both([(33, ym + 12), (39, ym + 24), (40, ym + 36)], w=1.5) + both([(6, -34), (8, -20)], w=1.5) + [dict(p=[(-40, -66), (-6, -62), (38, -66)], w=1.4, brow=1)]
    P['lines'] = list(P.get('lines', [])) + L
    for k, e in P['eyes'].items():
        sg = 1 if e['iris'][0] > 0 else -1
        bag = [(sg * x, y) for x, y in ((34, 17), (50, 22), (68, 17))]
        e['crease'] = list(e.get('crease', []))[:1] + [dict(p=bag, w=1.3 if old == 1 else 1.6, a=.8)]


def head(base='man', hair='parted', shape='plain', nose='plain', glasses=None, beard=None, skin=1, col='brown', wool=0, old=0):
    if base in ('boy', 'girl'):                                          # (2 Jan: the Dubai family asked for the old one-age face, which no longer fits the children's bodies)
        raise ValueError(f"a child's head is asked for by age, the age of its body: '{base}-5', '{base}-8', '{base}-11' or '{base}-15'")
    a = ('invented-' + base, hair, shape, nose, glasses, beard, skin, col, WOOL[wool % 4])
    name = 'made-' + '-'.join(str(q) for q in a[:-1] + (wool % 4,))
    if old:
        a, name = a + (int(old),), f'{name}-old{int(old)}'
    MADE[name] = a
    return name


def made(name):
    """blocks_face.load's question: a head of ours, or None. 'made-boy-8', 'made-girl-5' ...: the plain stand-in child of that age."""
    if re.fullmatch(r'made-(boy|girl)-\d+', name):
        k, a = name.split('-')[1:]
        return _build(f'invented-{k}-{a}', KIDCUT[k].get(int(a), 'parted' if k == 'boy' else 'tied'), 'plain', 'plain', None, None, *((0, 'brown') if k == 'boy' else (2, 'dark')), WOOL[0])
    return _build(*MADE[name]) if name in MADE else None


# ------------------------------------------------------------------------------------------------ whole people
TOPS = ((176, 72, 62), (62, 104, 142), (92, 126, 86), (206, 160, 74), (110, 90, 136), (72, 130, 126), (226, 220, 206), (74, 78, 92), (188, 112, 132), (152, 118, 82), (52, 66, 98), (138, 150, 158))
LEGS = ((58, 62, 78), (92, 80, 66), (52, 66, 98), (74, 74, 78), (118, 108, 92), (44, 44, 50))
SHOES = ((84, 60, 44), (52, 46, 48), (224, 220, 210), (120, 74, 48))
SUITS = ((56, 62, 82), (74, 74, 80), (92, 78, 66), (44, 48, 56))
_GREY = ('grey', 'white')


def someone(n, sex=None, age=None, build=None, wear=None, **over):
    """The n-th invented person, as a CAST entry. sex 'm' or 'w'; age: a number under 18 for a child; build: a word of blocks_shapes; wear: tee, jumper, suit, dress, skirt."""
    r = np.random.default_rng(7919 * n + 13)
    pick = lambda T: T[int(r.integers(len(T)))]
    sex = sex or pick('mw')
    m = sex == 'm'
    skin, old = int(r.choice(6, p=(.24, .30, .14, .14, .10, .08))), False
    if age is not None and age < 18:
        s = SH.shape('', 'm' if m else 'f', age)
        k = 'boy' if m else 'girl'
        s['face'] = head(f"{k}-{s['kid']}", pick(HAIR[k]), 'plain', 'plain', pick((None, None, None, 'round')), None, skin, pick(('black', 'dark', 'brown', 'copper', 'blond') if skin < 2 else ('black', 'dark')))
        wear = wear or pick(('tee', 'jumper'))
    else:
        T = SH.MEN if m else SH.WOMEN
        build = build or pick(list(T))
        s = SH.shape(build, 'm' if m else 'f')
        old = build == 'older'
        hair = pick(HAIR[sex])
        col = pick(_GREY if old else ('black', 'dark', 'brown', 'brown', 'copper', 'blond', 'grey') if skin < 2 else ('black', 'black', 'dark') + (('grey',) if r.random() < .3 else ()))
        s['face'] = head('man' if m else 'woman', hair, pick(list(SHAPES)), pick(list(NOSES)), pick((None, None, None, 'round', 'square')) if not old else pick((None, 'square', 'round')),
                         _kinds(pick(('full', 'tache')) if hair == 'bald' and r.random() < .6 else pick((None, None, None, None, 'full', 'full', 'tache')), n, old, hair) if m else None, skin, col, int(r.integers(4)))
        wear = wear or (pick(('tee', 'jumper', 'jumper', 'tee', 'suit')) if m else pick(('tee', 'jumper', 'jumper', 'dress', 'skirt', 'suit')))
    s.update(top=pick(TOPS), legs=pick(LEGS), shoe=pick(SHOES), short=.62, seam=.13)
    if wear == 'suit':
        c = pick(SUITS)
        s.pop('short'), s.pop('seam')
        s.update(wear='two_piece', top=c, legs=c, shirt=(236, 236, 232), tie=pick(TOPS[:6]) if m else None, shoe=(46, 40, 40))
    elif wear in ('dress', 'skirt'):
        import blocks_skirts as SK
        s['wear'] = 'plain_tee'
        s = (SK.dress(s, pick(TOPS), long=.52 + .2 * r.random()) if wear == 'dress' else SK.skirted(s, pick(TOPS + LEGS), long=.46 + .2 * r.random()))
    else:
        s['wear'] = 'plain_' + wear
    s.update(over)
    return s


def folk(n, seed=1, kids=.12, suits=None, who=None):
    """n people for a crowd, each in the cast as folk_SEED_I (their names, in order). kids: the share of children. Nobody has the same top, hair and skin as the two before them."""
    r = np.random.default_rng(seed)
    names, last, i, k = [], [], 0, 0
    while len(names) < n:
        k += 1
        kid = r.random() < kids
        s = someone(seed * 1000 + k, age=int(r.choice((8, 11, 15))) if kid else None, wear=('suit' if suits and r.random() < suits else None) if not kid else None, **({} if not who else who))
        h = MADE[s['face']]
        tag = (s['top'], h[1], h[6], s.get('build'))
        if tag[1] in ('beanie', 'bald', 'curls', 'bun') and any(tag[1] == t[1] for t in last[-4:]) or any(tag[0] == t[0] or tag[1] == t[1] and tag[2] == t[2] or tag[3] == t[3] and k < 40 * n and r.random() < .7 for t in last[-3:]):
            continue
        last.append(tag)
        nm = f'folk_{seed}_{i}'
        B.CAST[nm] = s
        names.append(nm)
        i += 1
    return names
