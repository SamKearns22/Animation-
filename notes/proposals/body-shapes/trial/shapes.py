"""R1 visual plan (scratch, NOT the kit): twelve proposed body shapes, each ONE description, drawn by today's kit with
the description patched in at run time. Nothing here is saved into source/."""
import sys, os
sys.path.insert(0, '/home/user/Animation-/source')
os.chdir('/home/user/Animation-')
import numpy as np
from PIL import Image
import people
OUTD = os.environ.get('R1_OUT', '/tmp/r1-shapes')   # the pictures land here
os.makedirs(OUTD, exist_ok=True)

# ONE description per shape: shoulders, front widths (height below the collar, half width over the shoulders),
# hem, side depths (front: chest, waist, belly/seat line; back: upper back, small of back, seat), arms, legs, and the
# seated body's MakeHuman numbers (weight, muscle) -- the same few numbers feed every view.
M = dict(
 m_slim=dict(sex='man', label='Slim', sw=126, front=((110, .95), (190, .86), (300, .78), (420, .80)), hem=.80,
             side=dict(chest=1.05, waist=.86, belly=.86, ub=.90, lb=.86, seat=.88), arms=22, legs=.80, mh=(.25, .4)),
 m_average=dict(sex='man', label='Average', sw=150, front=((110, .98), (190, .95), (300, .90), (420, .92)), hem=.92,
             side=dict(chest=1.15, waist=.96, belly=.98, ub=.96, lb=.92, seat=.94), arms=30, legs=1.0, mh=(.5, .5)),
 m_athletic=dict(sex='man', label='Jacked', sw=174, front=((110, 1.0), (190, .90), (300, .70), (420, .74)), hem=.74,
             side=dict(chest=1.32, waist=.88, belly=.86, ub=1.04, lb=.88, seat=.98), arms=39, muscle=True, legs=1.1,
             mh=(.5, .9)),
 m_fit=dict(sex='man', label='Athletic', sw=160, front=((110, .98), (190, .90), (300, .80), (420, .82)), hem=.82,
             side=dict(chest=1.20, waist=.90, belly=.88, ub=.98, lb=.88, seat=.96), arms=31, legs=1.04, mh=(.45, .7)),
 m_stocky=dict(sex='man', label='Stocky', sw=166, front=((110, 1.0), (200, 1.03), (300, 1.04), (420, 1.03)), hem=1.03,
             side=dict(chest=1.24, waist=1.12, belly=1.16, ub=1.08, lb=1.0, seat=1.02), arms=37, legs=1.28, mh=(.7, .7)),
 m_heavy=dict(sex='man', label='Heavy', sw=160, front=((110, 1.0), (200, 1.12), (300, 1.30), (400, 1.24)), hem=1.14,
             side=dict(chest=1.26, waist=1.5, belly=1.8, ub=1.06, lb=.98, seat=1.04), arms=36, legs=1.34, mh=(.95, .45)),
 m_older=dict(sex='man', label='Older', sw=134, front=((110, .94), (200, .92), (320, 1.08), (420, 1.05)), hem=1.0,
             side=dict(chest=1.0, waist=1.1, belly=1.34, ub=1.2, lb=.92, seat=.90), arms=27, legs=.94, mh=(.6, .3),
             old=True),
)
W = dict(
 w_slim=dict(sex='woman', label='Slim', sw=120, front=((100, .92), (170, .84), (240, .73), (330, .82), (430, .84)), hem=.84,
             side=dict(chest=1.12, waist=.80, belly=.84, ub=.88, lb=.82, seat=1.0), arms=21, legs=.82, mh=(.25, .4)),
 w_hourglass=dict(sex='woman', label='Hourglass', fig='female', sw=138, arms=27, legs=1.0, mh=(.55, .5)),
 w_straight=dict(sex='woman', label='Straight', fig='straight', sw=140, arms=26, legs=1.0, mh=(.6, .5)),
 w_fit=dict(sex='woman', label='Athletic', sw=142, front=((100, .98), (170, .86), (240, .70), (330, .80), (430, .80)),
             hem=.80, side=dict(chest=1.14, waist=.84, belly=.84, ub=.92, lb=.84, seat=1.06), arms=25, legs=1.06,
             mh=(.4, .7)),
 w_jacked=dict(sex='woman', label='Jacked', sw=164, front=((100, 1.0), (170, .94), (240, .72), (330, .78), (430, .80)),
             hem=.80, side=dict(chest=1.22, waist=.88, belly=.86, ub=1.0, lb=.88, seat=1.10), arms=34, muscle=True,
             legs=1.22, mh=(.5, .95)),
 w_pear=dict(sex='woman', label='Pear', sw=124, front=((100, .92), (160, .84), (230, .74), (330, 1.10), (420, 1.26)),
             hem=1.24, side=dict(chest=1.14, waist=.82, belly=.90, ub=.88, lb=.84, seat=1.36), arms=24, legs=1.28,
             mh=(.65, .4)),
 w_apple=dict(sex='woman', label='Full', sw=142, front=((100, .98), (180, 1.06), (260, 1.13), (360, 1.07), (430, 1.0)),
             hem=1.0, side=dict(chest=1.32, waist=1.16, belly=1.24, ub=1.0, lb=.96, seat=1.04), arms=30, legs=1.08,
             mh=(.8, .4)),
 w_heavy=dict(sex='woman', label='Heavy', sw=156, front=((100, 1.0), (170, 1.08), (250, 1.04), (360, 1.18), (430, 1.18)),
             hem=1.16, side=dict(chest=1.38, waist=1.12, belly=1.2, ub=1.04, lb=.98, seat=1.3), arms=34, legs=1.36,
             mh=(.95, .4)),
)
ALL = dict(M, **W)


def side_pts(desc, d, bottom):
    s = desc['side']
    if desc['sex'] == 'man':
        return [(-34, -8), (-d * s['ub'] * .96, 22), (-d * s['ub'], 130), (-d * s['lb'], 320), (-d * s['seat'], bottom),
                (d * s['belly'] * .9, bottom), (d * s['belly'], 350), (d * s['waist'], 245), (d * s['chest'], 150),
                (d * .92, 30), (30, -6)]
    return [(-34, -8), (-d * s['ub'] * .96, 22), (-d * s['ub'], 120), (-d * s['lb'], 230), (-d * s['seat'], 360),
            (-d * s['seat'] * .97, bottom), (d * s['belly'] * .98, bottom), (d * s['belly'], 340), (d * s['waist'], 230),
            (d * s['chest'], 145), (d * 1.04, 80), (d * .86, 30), (30, -6)]


def install():
    import body as B, views as V, solid_seat as SS
    VC = V
    for n, d in ALL.items():
        if 'front' in d:
            B.FIGS[n] = d['front']
            B.FIG_HEM[n] = d['hem']
            VC.TURNED_SIDE[n] = 0.75
            VC.TURNED_BUST[n] = 26.0 if d['sex'] == 'woman' else 0.0
            VC.TURNED_BUST_Y[n] = 150.0
            VC.TURNED_BUST_SD[n] = 50.0
    women = tuple(n for n, d in W.items() if 'front' in d)
    for mod in (V, SS):
        if hasattr(mod, 'WOMAN_LEGS'):
            mod.WOMAN_LEGS = tuple(mod.WOMAN_LEGS) + women
    real = VC._built_outline

    def built(sp, view, bottom, o, fig):
        if view == 'side' and fig in ALL and 'side' in ALL[fig]:
            out = VC.curve(side_pts(ALL[fig], 0.6 * sp.get('shoulders', 150), bottom), 3)
            return out
        return real(sp, view, bottom, o, fig)
    VC._built_outline = built
    realst = V.standing

    def standing(sp):
        j = realst(sp)
        fig = sp.get('figure')
        if fig not in ALL or not SPLAY[0]:
            return j
        sw, aw = sp.get('shoulders', 150), sp.get('arm_w', 30.0)
        bottom = sp.get('bottom', 470)
        widest = lambda a, b: max(B.fig_half(fig, y, sw, bottom) for y in range(a, b, 10))
        for side, sg in (('L', -1), ('R', 1)):
            sh = j['sh' + side]
            el_need = widest(120, 300) + aw * 0.95          # the elbow clears the body down to the waist
            ux = max(0.12, (el_need - abs(sh[0])) / V.F.UPPER)
            up = V._unit((sg * ux, 0.99, -0.08))
            el = V._add(sh, V._mul(up, V.F.UPPER * 0.98))
            wr_need = widest(260, 460) + aw * 0.75          # the hand clears the hips and belly
            fx = max(-0.04, (wr_need - abs(el[0])) / V.F.FORE)
            fo = V._unit((sg * fx, 0.99, 0.16))
            j['el' + side], j['wr' + side] = el, V._add(el, V._mul(fo, V.F.FORE * 0.98))
        return j
    V.standing = standing
    realb = SS.build

    def mbuild(sp):
        b = realb(sp)
        if sp.get('mh'):
            b['weight'], b['muscle'] = sp['mh']
        return b
    SS.build = mbuild


SPLAY = [True]      # the first sheet's fixed arm splay; step 1 (learn.py) swings the arms round the body instead
MUSCLE_R22 = 0.14   # 17 Dec redraw: the athletic arm's swell on the new (R22) arm, half the old 0.28

SUIT_M = 'suit 66 72 84, shirt white, tie 150 40 46'
SUIT_W = 'suit 112 50 86, shirt white, no tie, open collar'


def cast_text(names, height=None):
    t = []
    for n in names:
        d = ALL[n]
        b = d.get('fig') or ('man' if d['sex'] == 'man' else 'female')
        h = height or (1.80 if d['sex'] == 'man' else 1.68)
        arms = f"arms {d['arms']}" + (' muscle' if d.get('muscle') else '')
        hair = 'crop' if d['sex'] == 'man' else 'bob'
        if d.get('old'):
            hair = 'receding'
        t.append(f"# {n}: {d['label']}\nskin: pink | hair: {hair}, 70 52 40\n"
                 f"outfit: {SUIT_M if d['sex'] == 'man' else SUIT_W}\n"
                 f"body: {h} m, {d['sex']}, build {b}, shoulders {d['sw']}, {arms}, legs {d['legs']}\n")
    return '\n'.join(t)


def load(names, height=None, today=False):
    """The kit's own loader on a scratch people file; each person then put on their shape's description."""
    path = os.path.join(OUTD, 'scratch-people.txt')
    if today:
        txt = ("# today_m: Today\nskin: pink | hair: crop, 70 52 40\noutfit: " + SUIT_M + "\nbody: 1.80 m, man\n\n"
               "# today_w: Today\nskin: pink | hair: bob, 70 52 40\noutfit: " + SUIT_W + "\nbody: 1.68 m, woman\n")
    else:
        txt = cast_text(names, height)
    open(path, 'w').write(txt)
    people.people_file = lambda film: path
    people._phone_look = lambda film, ds: None
    out = people.load('r1-body-shapes-scratch')
    for n, sp in out.items():
        if n in ALL:
            d = ALL[n]
            if 'front' in d:
                sp['figure'] = n
            sp['mh'] = d['mh']
            if d.get('muscle') and sp.get('arm_r22'):
                sp['arm_bulge'] = MUSCLE_R22   # the swell was set on the old, thinner arm; on the R22 arm it doubled up
    return out
