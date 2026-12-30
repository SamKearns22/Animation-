"""MAP  blocks_shapes: the body shapes of the flat people (body kit stage 5; Sam, 23 Dec: "there are at least six body types per sex that need adapting,
plus the distinction between children and adults").

  MEN, WOMEN ... slim, average, athletic, jacked, stocky, heavy, older / slim, hourglass, straight, athletic, jacked, pear, full, heavy: the words people files use (bodyshape.ORDER)
  KIDS ......... (age, 'boy' or 'girl') for 5, 8, 11 and 15: a child's own proportions (big head, short legs, narrow shoulders, no waist), never a small adult
  shape(word, sex, age=None) ... the numbers for one build, to put under a person's face and clothes: B.CAST['me'] = dict(shape('heavy', 'm'), face=.., wear=.., top=..)
  STAND_INS .... every build as somebody nobody knows ('m_heavy', 'w_pear', 'girl_8'), in a T-shirt or jumper and trousers; HEADS: their faces (references/faces/invented-*)
  Garments ..... plain_tee, plain_jumper: any build, front, side and back

What a build may say: size, long (trunk), thigh, shin, uarm, farm, shx (shoulders), hipx, wide (chest), waist, hips, belly, bust, seat, deep (side on), limb, arms, thighs, shins
(limbs thicker or thinner than 'limb' says), round (arms pushed out by a big middle, degrees), stoop (degrees). An adult build says no head size: blocks_body.head_unit
works it out from the face and how broad the body is (a person's own 'unit' still wins). Sheets: notes/learn/body-kit/shapes.py. blocks_flat loads this file.
"""
import blocks_body as B
import blocks_flat as FL
import blocks_wear as W
import blocks_young as YG
from blocks_body import dk

# neck: short and upright is SAM'S CHOICE (29 Dec: a longer one, leaning forward as real necks do, "looks bad. Keep the old one"). Not a fault, whatever the measuring says.
_M = dict(B.MAN, torso='m2', long=1.25, thigh=.374, shin=.374, uarm=.315, farm=.276, neck=74, thighs=1.06, deep=1.10, shx=.168, style='none', skin=B.SK, hair=(40, 34, 32), brow=(40, 34, 32))
_W = dict(B.WOMAN, torso='f2', size=.925, long=1.23, thigh=.376, shin=.376, uarm=.306, farm=.268, neck=74, thighs=1.20, shins=1.08, deep=1.07, style='none', skin=B.SK, hair=(40, 34, 32), brow=(40, 34, 32))

MEN = dict(
    slim=dict(size=1.0, shx=.160, wide=1.06, waist=.92, hips=.93, limb=.80, thighs=1.12, shins=1.06, deep=.96, thigh=.380, shin=.380),
    average=dict(size=.985, wide=1.17, waist=1.13, hips=1.06, limb=1.02),
    athletic=dict(size=1.0, shx=.174, wide=1.28, waist=1.03, hips=1.03, limb=1.12, arms=1.04),
    jacked=dict(size=1.01, shx=.186, wide=1.42, waist=1.10, hips=1.08, limb=1.26, arms=1.16, thighs=1.0, deep=1.20, round=3),
    stocky=dict(size=.925, shx=.176, wide=1.34, waist=1.42, hips=1.27, limb=1.26, thighs=1.0, belly=.020, deep=1.22, long=1.27, thigh=.352, shin=.348, hipx=.098, round=3),
    heavy=dict(size=.975, shx=.174, wide=1.36, waist=1.84, hips=1.55, limb=1.24, belly=.110, deep=1.16, hipx=.112, thighs=1.18, seat=.012, round=9),
    older=dict(size=.945, shx=.158, wide=1.08, waist=1.30, hips=1.08, limb=.84, thighs=1.18, shins=1.10, belly=.045, deep=1.04, thigh=.366, shin=.366, stoop=11, round=1),
)
WOMEN = dict(
    slim=dict(size=.935, shx=.130, wide=1.04, waist=1.00, hips=.92, limb=.76, bust=-.004, thigh=.380, shin=.380),
    hourglass=dict(wide=1.20, waist=.98, hips=1.15, limb=.92, bust=.018, seat=.014, hipx=.096, thighs=1.24, shins=1.08),
    straight=dict(wide=1.10, waist=1.24, hips=.98, limb=.86, seat=-.006),
    athletic=dict(size=.945, shx=.150, wide=1.24, waist=1.10, hips=1.04, limb=1.02, arms=1.02, seat=.006),
    jacked=dict(size=.95, shx=.166, wide=1.44, waist=1.20, hips=1.12, limb=1.18, arms=1.14, thighs=1.16, shins=1.0, deep=1.14, seat=.008, round=3),
    pear=dict(size=.915, shx=.130, wide=1.04, waist=1.20, hips=1.42, limb=.84, thighs=1.50, shins=1.18, seat=.040, hipx=.114, round=6),
    full=dict(shx=.144, wide=1.32, waist=1.64, hips=1.34, limb=1.08, thighs=1.22, shins=1.04, belly=.052, bust=.036, seat=.010, hipx=.098, round=3),
    heavy=dict(size=.915, shx=.150, wide=1.44, waist=1.92, hips=1.52, limb=1.22, belly=.062, bust=.036, seat=.034, hipx=.118, thighs=1.24, shins=1.06, deep=1.12, round=9),
)
_K = dict(B.MAN, torso='m2', style='none', skin=B.SK, hair=(40, 34, 32), brow=(40, 34, 32), hipx=.082, ankle=.080, neck=66, thighs=1.10, shins=1.06)
KIDS = {                                                               # legs and trunk: a real child's shares of the height (inside leg 44 to 47 in 100), with our bigger head taken off both alike, as on our grown-ups
    (5, 'boy'): dict(size=.655, long=1.06, thigh=.325, shin=.312, uarm=.262, farm=.228, shx=.142, wide=.98, waist=1.20, hips=1.03, belly=.026, limb=.84, deep=1.12, hand=1.02),
    (8, 'boy'): dict(size=.745, long=1.08, thigh=.342, shin=.330, uarm=.282, farm=.245, shx=.143, wide=.97, waist=1.04, hips=.98, belly=.004, limb=.78, deep=1.04, hand=1.0),
    (11, 'boy'): dict(size=.83, long=1.11, thigh=.357, shin=.346, uarm=.298, farm=.260, shx=.148, wide=.99, waist=1.0, hips=.96, belly=0., limb=.80, deep=1.02, hand=1.0),
    (15, 'boy'): dict(size=.94, long=1.20, thigh=.378, shin=.374, uarm=.316, farm=.278, shx=.160, wide=1.06, waist=.98, hips=.94, limb=.82, deep=.98, hand=1.05),
}
for _a, _d in (((5), {}), (8, dict(shx=.140, wide=.95)), (11, dict(size=.835, shx=.143, wide=.97, hips=1.02)), (15, dict(size=.905, torso='f2', shx=.134, wide=1.06, waist=1.10, hips=1.02, limb=.80, bust=.004, long=1.21, hipx=.088, thigh=.378, shin=.376))):
    KIDS[_a, 'girl'] = dict(KIDS[_a, 'boy'], sex='f', **_d)
_UNIT = dict(boy=B.HEAD_TALL / 348 * .985, girl=B.HEAD_TALL / 337 * .925)      # metres to a unit of the average grown-up's head: a child's face is that same drawing grown back (blocks_young), so it is drawn at that same scale
for (_a, _g), _d in KIDS.items():
    _d.update(unit=_UNIT[_g] / _d['size'], neck=YG.body(_a, _g), kid=_a, trainers=1)


def shape(word, sex='m', age=None):
    """The numbers of one build. sex: m or f. age: 5, 8, 11 or 15 for a child (the nearest is taken); None or 18 and over is an adult."""
    f = sex in ('f', 'woman', 'girl')
    if age is not None and age < 18:
        a = min((5, 8, 11, 15), key=lambda q: abs(q - age))
        return dict(_K, build=f'child {a}', **KIDS[a, 'girl' if f else 'boy'])
    return dict(_W if f else _M, build=word, **(WOMEN if f else MEN)[word])


# ------------------------------------------------------------------------------------------------ plain clothes: any build can wear them
B.WEAR.setdefault('plain_tee', dict(hem=-.062, grow=.016, sleeve=.5, vneck=0))
B.WEAR.setdefault('plain_jumper', dict(hem=-.066, grow=.020, sleeve=1., vneck=0))


def _side_plain(S, G, m):
    S.stroke(S.edge(m)[0], 1, closed=True)


def _crew(S, G, n, q):
    import blocks_dd_a
    blocks_dd_a._crew(S, G, n, q, dk(G['s']['top'], .86))


W.DESIGN.update(plain_tee=lambda s, n: [], plain_jumper=lambda s, n: [])
FL.GARB.update(plain_tee=dict(side=_side_plain, collar=_crew), plain_jumper=dict(side=_side_plain, collar=_crew))

HEADS = dict(m='invented-man', w='invented-woman', boy='invented-boy', girl='invented-girl')
_COL = ((64, 104, 140), (150, 66, 58), (92, 124, 84), (196, 150, 66), (104, 84, 128), (70, 128, 124), (168, 96, 62), (120, 126, 134))
_LEG = ((58, 62, 78), (92, 80, 66), (52, 66, 98), (74, 74, 78))
STAND_INS = {}
for _p, _T in (('m', MEN), ('w', WOMEN)):
    for _i, _n in enumerate(_T):
        STAND_INS[f'{_p}_{_n}'] = dict(shape(_n, 'f' if _p == 'w' else 'm'), face=HEADS[_p], wear='plain_tee', short=.62, seam=.135, top=_COL[_i % 8], legs=_LEG[_i % 4], shoe=(84, 60, 44) if _i % 2 else (52, 46, 48))
for _i, (_a, _g) in enumerate(KIDS):
    STAND_INS[f'{_g}_{_a}'] = dict(shape('', _g, _a), face=f'made-{_g}-{_a}', wear='plain_tee', short=.66, seam=.125, top=_COL[(_i * 3 + 2) % 8], legs=_LEG[(_i + 2) % 4], shoe=(178, 62, 54) if _i % 2 else (70, 88, 120))
STAND_INS['m_older']['tint'] = dict(hair=(186, 184, 180), hair_in=(140, 138, 134), strand=(140, 138, 134), brow=(160, 156, 150))
B.CAST.update(STAND_INS)
