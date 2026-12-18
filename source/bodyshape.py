"""bodyshape: ONE description per body shape, read by every view (R1 body shapes, step 2; Sam's "Y", 18 Dec;
plan notes/plans/r1-body-shapes.md).

Each shape is one entry in SHAPES: its front half widths at a few heights (shares of the shoulders, as body.FIGS
always was), the hem, its side profile (depths front and back), how its turned views carry that profile, its legs,
its arm hang and the seated 3D body's numbers. The views read the entry (body.FIGS and FIG_HEM, views_c's side and
turned outlines and TURNED_* tables, views.WOMAN_LEGS, standing's arm hang, body.seat_hem, solid_seat's build and
seat), so no view picks by a build's name.

The five builds drawn before (man, woman, female, straight, stout) are here word for word: their side points and
turned numbers are the ones views_c drew by name, so every finished film draws exactly as it did (a pixel lock of
196 drawings, 18 Dec). The fifteen new shapes (Sam's sheet, 17 Dec) carry their side depths as a few numbers and are
drawn by the step 1 tools (notes/proposals/body-shapes/trial/learn.py, moved here): the turned outline from width AND
depth, the arms round the body in any pose, men's legs out to the hem, the seated legs and seat from the table. Those
tools run only for a person carrying the new-film switch 'body_r1' (people.NEW_FILM_KEYS; films cast before 18 Dec
are in people.BEFORE_BODY_R1).

A body line names a shape by its word: `body: 1.80 m, man, build heavy` (the man's 'heavy': 'm_heavy');
`build female`, `straight`, `stout`, `man`, `woman` are the older builds, as before.
"""
import math
import numpy as np

# ------------------------------------------------------------------------------------------------ the descriptions
# side: the side profile. Older builds: 'pts', the points views_c drew (each (share of the depth d = 0.6 of the
# shoulders, height); height None is the body's bottom), between the neck's back (-34, -8) and front (30, -6).
# New shapes: 'depth', six shares of d (chest, waist, belly or front seat line, upper back, small of back, seat),
# drawn on the man's or woman's template (side_points).
# turned: older builds' (side share, bust bump, its height, its spread), views_c's TURNED_* by name until today;
# 'oval': each turned edge from the body's oval reach at 45 degrees (width and depth; step 1).
# legs: 'woman' (views.WOMAN_LEGS: the slimmer leg, knees together seated) or 'man'; leg_k: the legs' thickness.
# arm_hang: the standing arm's (upper, fore) directions over a man's (None: the house hang).
# seat_hem: a short jacket's hem ends at body.SEAT_HEM (the two builds measured from Kemi and May).
# sw, arms, muscle, leg_k: what a body line naming the shape gets unless it says otherwise.
# mh: the seated 3D body's (weight, muscle) as MakeHuman numbers (route M; route T, kept, uses only muscle on the
# jacked shapes: MH_MUSCLE).
WOMAN_HANG = ((0.16, 0.99, -0.14), (0.02, 0.99, 0.21))

OLD = dict(
    man=dict(sex='man', front=((110, 0.98), (190, 0.92), (300, 0.81), (420, 0.85)),
             side=dict(pts=((-0.96, 22), (-1.06, 130), (-0.92, 320), (-0.92, None), (0.94, None), (0.94, 300),
                            (1.18, 150), (0.92, 30)))),
    woman=dict(sex='woman', front=((100, 0.95), (170, 0.86), (275, 0.67), (360, 0.80), (430, 0.85)),
               side=dict(pts=((-0.92, 22), (-0.98, 130), (-0.84, 270), (-1.04, 380), (-0.98, None), (0.92, None),
                              (0.86, 290), (0.84, 250), (1.2, 150), (1.0, 90), (0.86, 30)))),
    female=dict(sex='woman', legs='woman', arm_hang=WOMAN_HANG, seat_hem=True, hem=0.92,
                front=((100, 0.92), (150, 0.86), (225, 0.70), (300, 0.86), (370, 0.96), (430, 0.95)),
                side=dict(pts=((-0.92, 22), (-0.98, 120), (-0.82, 225), (-1.1, 350), (-1.08, None), (0.96, None),
                               (0.9, 330), (0.8, 225), (1.24, 140), (1.04, 80), (0.86, 30))),
                turned=(0.7, 27.0, 145.0, 52.0)),
    straight=dict(sex='woman', legs='woman', arm_hang=WOMAN_HANG, seat_hem=True, hem=0.96,
                  front=((100, 0.92), (200, 0.87), (275, 0.85), (470, 0.97)),
                  side=dict(pts=((-0.88, 22), (-0.93, 120), (-0.84, 275), (-1.1, 400), (-1.04, None), (0.96, None),
                                 (0.94, 340), (0.9, 260), (1.26, 165), (1.04, 80), (0.86, 30))),
                  turned=(0.7, 30.0, 170.0, 42.0)),
    stout=dict(sex='man', hem=0.94, front=((110, 0.99), (200, 1.0), (300, 1.06), (420, 1.0)),
               side=dict(pts=((-0.96, 22), (-1.06, 130), (-0.94, 320), (-0.94, None), (1.12, None), (1.38, 400),
                              (1.42, 300), (1.26, 190), (1.16, 120), (0.92, 30))),
               turned=(0.8, 0.0, 170.0, 42.0)),
)


def _new(sex, label, sw, front, hem, depth, arms, legs, mh, muscle=False, old=False):
    return dict(sex=sex, label=label, sw=sw, front=front, hem=hem, side=dict(depth=depth), turned='oval',
                arms=arms, muscle=muscle, leg_k=legs, mh=mh, old=old, r1=True,
                legs='woman' if sex == 'woman' else 'man', arm_hang=WOMAN_HANG if sex == 'woman' else None,
                bust=(26.0, 150.0, 50.0) if sex == 'woman' else None)


# The fifteen (Sam's sheet, 17 Dec: notes/proposals/body-shapes/sheet-new-arms/, learn/ s1-s5). depth: chest,
# waist, belly, upper back, small of back, seat.
NEW = dict(
    m_slim=_new('man', 'Slim', 126, ((110, .95), (190, .86), (300, .78), (420, .80)), .80,
                (1.05, .86, .86, .90, .86, .88), 22, .80, (.25, .4)),
    m_average=_new('man', 'Average', 150, ((110, .98), (190, .95), (300, .90), (420, .92)), .92,
                   (1.15, .96, .98, .96, .92, .94), 30, 1.0, (.5, .5)),
    m_athletic=_new('man', 'Athletic', 160, ((110, .98), (190, .90), (300, .80), (420, .82)), .82,
                    (1.20, .90, .88, .98, .88, .96), 31, 1.04, (.45, .7)),
    m_jacked=_new('man', 'Jacked', 174, ((110, 1.0), (190, .90), (300, .70), (420, .74)), .74,
                  (1.32, .88, .86, 1.04, .88, .98), 39, 1.1, (.5, .9), muscle=True),
    m_stocky=_new('man', 'Stocky', 166, ((110, 1.0), (200, 1.03), (300, 1.04), (420, 1.03)), 1.03,
                  (1.24, 1.12, 1.16, 1.08, 1.0, 1.02), 37, 1.28, (.7, .7)),
    m_heavy=_new('man', 'Heavy', 160, ((110, 1.0), (200, 1.12), (300, 1.30), (400, 1.24)), 1.14,
                 (1.26, 1.5, 1.8, 1.06, .98, 1.04), 36, 1.34, (.95, .45)),
    m_older=_new('man', 'Older', 134, ((110, .94), (200, .92), (320, 1.08), (420, 1.05)), 1.0,
                 (1.0, 1.1, 1.34, 1.2, .92, .90), 27, .94, (.6, .3), old=True),
    w_slim=_new('woman', 'Slim', 120, ((100, .92), (170, .84), (240, .73), (330, .82), (430, .84)), .84,
                (1.12, .80, .84, .88, .82, 1.0), 21, .82, (.25, .4)),
    w_athletic=_new('woman', 'Athletic', 142, ((100, .98), (170, .86), (240, .70), (330, .80), (430, .80)), .80,
                    (1.14, .84, .84, .92, .84, 1.06), 25, 1.06, (.4, .7)),
    w_jacked=_new('woman', 'Jacked', 164, ((100, 1.0), (170, .94), (240, .72), (330, .78), (430, .80)), .80,
                  (1.22, .88, .86, 1.0, .88, 1.10), 34, 1.22, (.5, .95), muscle=True),
    w_pear=_new('woman', 'Pear', 124, ((100, .92), (160, .84), (230, .74), (330, 1.10), (420, 1.26)), 1.24,
                (1.14, .82, .90, .88, .84, 1.36), 24, 1.28, (.65, .4)),
    w_full=_new('woman', 'Full', 142, ((100, .98), (180, 1.06), (260, 1.13), (360, 1.07), (430, 1.0)), 1.0,
                (1.32, 1.16, 1.24, 1.0, .96, 1.04), 30, 1.08, (.8, .4)),
    w_heavy=_new('woman', 'Heavy', 156, ((100, 1.0), (170, 1.08), (250, 1.04), (360, 1.18), (430, 1.18)), 1.18,
                 (1.38, 1.12, 1.2, 1.04, .98, 1.3), 34, 1.36, (.95, .4)),
)
# The hourglass and straight women are the two measured builds (May's and Kemi's), with the sheet's own sizes.
NEW['w_hourglass'] = dict(OLD['female'], label='Hourglass', sw=138, arms=27, leg_k=1.0, mh=(.55, .5), r1=True)
NEW['w_straight'] = dict(OLD['straight'], label='Straight', sw=140, arms=26, leg_k=1.0, mh=(.6, .5), r1=True)

SHAPES = dict(OLD, **NEW)
ORDER = ('m_slim', 'm_average', 'm_athletic', 'm_jacked', 'm_stocky', 'm_heavy', 'm_older', 'w_slim',
         'w_hourglass', 'w_straight', 'w_athletic', 'w_jacked', 'w_pear', 'w_full', 'w_heavy')
WORDS = sorted({n[2:] for n in NEW})          # the body line's words: build slim, heavy, pear ...
MUSCLE_R22 = 0.14     # 'arms N muscle' on the R22 arm (step 1: 0.28 was set on the old, thinner arm; doubled up)
MH_MUSCLE = True      # route T keeps the house 3D weight; the jacked shapes take their own 3D muscle number


def of(sp):
    """The person's description (None: the house body)."""
    return SHAPES.get(sp.get('figure')) if sp else None


def resolve(word, sex):
    """A body line's build word -> the figure name: an older build as it was, or the shape for this sex."""
    if word in OLD:
        return word
    n = ('w_' if sex == 'woman' else 'm_') + word
    if n in NEW:
        return n
    raise KeyError(word)


def line_defaults(fig):
    """What a body line naming a new shape gets unless the line says it (shoulders, arms, muscle, legs)."""
    d = NEW.get(fig)
    if not d:
        return {}
    out = dict(shoulders=d['sw'], arm_w=float(d['arms']), leg_k=d['leg_k'])
    if d.get('muscle'):
        out['arm_bulge'] = 0.28
    return out


MAPPED = {'female': 'w_hourglass', 'straight': 'w_straight'}   # an older build -> its shape, in a new film (the
#   same description with the sheet's sizes; 'man', 'woman' and 'stout' stay their own: each was one person's build)


def upgrade(sp, d):
    """A new film's person on an older build: the shape it is now (MAPPED), with what the shape's description gives
    that the body line did not say (d: the person's description as read)."""
    new = MAPPED.get(sp.get('figure'))
    if not new:
        return sp
    sp['figure'] = new
    for k, v in line_defaults(new).items():
        if k not in d:
            sp[k] = v
    return sp


# ------------------------------------------------------------------------------------------------ tables the views read
def figs():
    return {n: d['front'] for n, d in SHAPES.items()}


def fig_hems():
    return {n: d['hem'] for n, d in SHAPES.items() if 'hem' in d}


def women_legs():
    return tuple(n for n, d in SHAPES.items() if d.get('legs') == 'woman')


def turned_tables():
    """(TURNED_SIDE, TURNED_BUST, TURNED_BUST_Y, TURNED_BUST_SD) for the builds turned by the side's share."""
    t = {n: d['turned'] for n, d in SHAPES.items() if isinstance(d.get('turned'), tuple)}
    return ({n: v[0] for n, v in t.items()}, {n: v[1] for n, v in t.items()}, {n: v[2] for n, v in t.items()},
            {n: v[3] for n, v in t.items()})


def side_points(fig, d, bottom):
    """The side view's outline points (before views_c.curve), facing right, d = 0.6 of the shoulders. None: the
    house side (views_c.torso_outline draws it)."""
    desc = SHAPES.get(fig)
    if not desc:
        return None
    s = desc['side']
    if 'pts' in s:
        return ([(-34, -8)] + [(k * d, bottom if y is None else y) for k, y in s['pts']] + [(30, -6)])
    chest, waist, belly, ub, lb, seat = s['depth']
    if desc['sex'] == 'man':
        return [(-34, -8), (-d * ub * .96, 22), (-d * ub, 130), (-d * lb, 320), (-d * seat, bottom),
                (d * belly * .9, bottom), (d * belly, 350), (d * waist, 245), (d * chest, 150), (d * .92, 30), (30, -6)]
    return [(-34, -8), (-d * ub * .96, 22), (-d * ub, 120), (-d * lb, 230), (-d * seat, 360),
            (-d * seat * .97, bottom), (d * belly * .98, bottom), (d * belly, 340), (d * waist, 230),
            (d * chest, 145), (d * 1.04, 80), (d * .86, 30), (30, -6)]


# ------------------------------------------------------------------------------------------------ turned (step 1)
def turned_oval(sp, view, bottom, o, fig, V, B):
    """Turned (three, three_back) for a new shape: each edge of the house turned body scaled by the shape's oval
    reach at that edge over the house body's at 45 degrees (front edge: half width and front depth; back edge: half
    width and back depth), the bust bump on the front edge. Was the front's width alone."""
    desc = SHAPES[fig]
    sw = sp.get('shoulders', 150)
    base = V.torso_outline(dict(sp, figure=None), view, bottom, o)
    dense = []
    for (x0, y0), (x1, y1) in zip(base, base[1:] + base[:1]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / 18))
        dense += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n) for k in range(n)]
    hem = B.seat_hem(sp)
    sd, hs = V._side_depths(sp, fig, bottom), V._side_depths(sp, None, bottom)
    lead = 1 if view == 'three' else -1
    c2 = s2 = 0.5
    tb = float(sp.get('turned_bust', 1.0))
    bust = desc.get('bust')
    out = []
    for x, y in dense:
        i = 0 if x * lead > 0 else 1
        a_s, a_h = B.fig_half(fig, y, sw, bottom, hem), B.fig_half(None, y, sw, bottom)
        d_s, d_h = float(np.interp(y, sd[2], sd[i])), float(np.interp(y, hs[2], hs[i]))
        r = math.sqrt(a_s * a_s * c2 + d_s * d_s * s2) / max(1.0, math.sqrt(a_h * a_h * c2 + d_h * d_h * s2))
        u = min(1.0, max(0.0, (y - 70.0) / 50.0))      # over the shoulders: the house's (the arms hang there)
        x = x * (1.0 + (r - 1.0) * u)
        if i == 0 and bust:
            x += tb * lead * bust[0] * math.exp(-((y - bust[1]) / bust[2]) ** 2)
        out.append((x, y))
    V.LAST_TURNED[:] = [(view, out, sp)]
    if hem:
        out = V._seat_into_thighs(sp, out, view, bottom)
    return out


# ------------------------------------------------------------------------------------------------ the arms round the body
ARM_IN = 0.55       # an arm's centre may come this share of its half width inside the body's edge (it rests on the
#                     body: the house man's elbow sits 0.6 of the arm's half width out from his side)
ARMPIT = 150.0      # the arm meets the body down to here (the shoulder joint at 60)
LEG_OUT = 0.81      # the house man's thigh's outer edge over his hem's half width (103 / 127.5)
REST_NEAR = 30.0    # a hand this near its standing rest is a hanging arm (swung out whole, as standing's)
_SEC = {}


def _unit(v):
    n = math.sqrt(sum(c * c for c in v))
    return tuple(c / n for c in v) if n > 1e-9 else (0.0, 0.0, 0.0)


def _section(sp, V, B):
    """The body's half width, front depth and back depth every 10 units of height (the description's)."""
    fig, sw = sp.get('figure'), sp.get('shoulders', 150)
    bottom = sp.get('bottom', V.JACKET)
    key = (fig, sw, bottom, B.seat_hem(sp))
    if key not in _SEC:
        fr, bk, ys = V._side_depths(dict(sp, figure=fig), fig, bottom)
        a = np.array([B.fig_half(fig, y, sw, bottom, B.seat_hem(sp)) for y in ys])
        _SEC[key] = (ys, a, fr, bk)
    return _SEC[key]


def _inside(p, r, sec):
    """How far point p (x, y, z) with radius r is inside the body's oval at its height: > 0 inside."""
    ys, a, fr, bk = sec
    if p[1] < ARMPIT or p[1] > ys[-1] + 40:          # above the armpit the arm joins the body
        return -1.0
    y = min(p[1], ys[-1])
    A = float(np.interp(y, ys, a)) + r
    D = float(np.interp(y, ys, fr if p[2] > 0 else bk)) + r
    return 1.0 - math.sqrt((p[0] / A) ** 2 + (p[2] / D) ** 2)


def _arm_hits(S, E, W, aw, sec, upto=1.0):
    """The worst overlap along the upper arm and forearm (half widths tapering 1.0 to 0.7 of aw); `upto`: how far
    down the forearm to test (a hand placed on the body itself is its pose's, not a fault)."""
    worst = -9.0
    for (P, Q, r0, r1, t1) in ((S, E, 1.0, 0.85, 1.0), (E, W, 0.85, 0.7, upto)):
        for t in np.linspace(0.15 if P is S else 0.0, t1, 8):
            pt = tuple(P[i] + (Q[i] - P[i]) * t for i in range(3))
            worst = max(worst, _inside(pt, (r0 + (r1 - r0) * t) * aw * (1 - ARM_IN), sec))
    return worst


def _rot(P, O, k, a):
    """P rotated by a about the axis through O along unit k (Rodrigues)."""
    v = tuple(P[i] - O[i] for i in range(3))
    c, s = math.cos(a), math.sin(a)
    kv = sum(k[i] * v[i] for i in range(3))
    kx = (k[1] * v[2] - k[2] * v[1], k[2] * v[0] - k[0] * v[2], k[0] * v[1] - k[1] * v[0])
    return tuple(O[i] + v[i] * c + kx[i] * s + k[i] * kv * (1 - c) for i in range(3))


def _elbow(S, W, L1, L2, E0):
    """Two-bone reach: the elbow for shoulder S and hand W, bent the way the old elbow E0 was."""
    d = min(math.dist(S, W), L1 + L2 - 0.5)
    u = _unit(tuple(W[i] - S[i] for i in range(3)))
    a = (L1 * L1 - L2 * L2 + d * d) / (2 * d)
    h = math.sqrt(max(0.0, L1 * L1 - a * a))
    off = tuple(E0[i] - S[i] for i in range(3))
    perp = tuple(off[i] - u[i] * sum(off[k] * u[k] for k in range(3)) for i in range(3))
    pu = _unit(perp) if math.sqrt(sum(c * c for c in perp)) > 1e-6 else (0.0, 0.0, -1.0)
    return tuple(S[i] + u[i] * a + pu[i] * h for i in range(3))


def _lap_hand(j, sd, S, E, W, aw, sec, V):
    """Seated: a hand on the thigh that the belly covers slides along the thigh toward the knee (and over to its
    outer side) until the arm is clear; the elbow swung out with it. The least overlap if none is clear."""
    K = V.knee_of(j, sd)
    H = j['hip' + sd]
    sg = 1.0 if S[0] > 0 else -1.0
    L1, L2 = math.dist(S, E), math.dist(E, W)
    best, score = (E, W), _arm_hits(S, E, W, aw, sec)
    for t in np.linspace(0.05, 0.6, 12):
        for out in (0.0, 12.0, 24.0):
            Wt = tuple(W[i] + (K[i] - H[i]) * t for i in range(3))
            Wt = (Wt[0] + sg * out, Wt[1], Wt[2])
            if math.dist(S, Wt) > L1 + L2 - 1:
                continue
            Et = _elbow(S, Wt, L1, L2, (E[0] + sg * 40.0, E[1], E[2]))
            h = _arm_hits(S, Et, Wt, aw, sec)
            if h < score:
                best, score = (Et, Wt), h
            if h <= 0:
                return best
    return best


def clear_arms(j, sp, V, B):
    """Each arm kept out of the body (any pose; lengths kept): a hanging arm (standing's rest, or a hand near it)
    swings out whole from the shoulder until it rests on the body; a placed hand keeps its place and the elbow
    swings out round the shoulder-hand line; seated, a hand on the thigh that the belly covers slides toward the
    knee. A hand placed ON the body (a hand on the chest) is its pose's: only the arm above it is cleared."""
    sec = _section(sp, V, B)
    aw = float(sp.get('arm_w', 30.0))
    rest = V.standing(sp) if not j.get('_hang') else j
    for sd in 'LR':
        S, E, W = j['sh' + sd], j['el' + sd], j['wr' + sd]
        sg = 1.0 if S[0] > 0 else -1.0
        if _arm_hits(S, E, W, aw, sec) <= 0:
            continue
        hang = j.get('_hang') or (not j.get('lap') and math.dist(W, rest['wr' + sd]) < REST_NEAR)
        if hang:
            for deg in range(1, 60):
                a = -sg * math.radians(deg)
                Er, Wr = _rot(E, S, (0.0, 0.0, 1.0), a), _rot(W, S, (0.0, 0.0, 1.0), a)
                if _arm_hits(S, Er, Wr, aw, sec) <= 0:
                    j['el' + sd], j['wr' + sd] = Er, Wr
                    break
            continue
        on_body = _inside(W, 0.0, sec) > 0                     # the hand itself on the body: its pose's
        upto = 0.6 if on_body else 1.0
        ax = _unit(tuple(W[i] - S[i] for i in range(3)))
        found = None
        for deg in range(3, 120, 3):
            for s in (1, -1):
                Er = _rot(E, S, ax, s * math.radians(deg))
                if Er[0] * sg > E[0] * sg and _arm_hits(S, Er, W, aw, sec, upto) <= 0:
                    found = Er
                    break
            if found:
                break
        if found:
            j['el' + sd] = found
        elif j.get('lap') and not on_body:
            j['el' + sd], j['wr' + sd] = _lap_hand(j, sd, S, E, W, aw, sec, V)
    return j


def legs_out(j, sp, V, B):
    """A man's legs: the hip joints and feet out so the thigh's outer edge sits under the hem as the house man's
    does (never in). Standing and walking (not seated)."""
    desc = of(sp)
    if not desc or desc.get('legs') == 'woman' or j.get('lap'):
        return j
    sw, bottom = sp.get('shoulders', 150), sp.get('bottom', V.JACKET)
    hem = B.fig_half(sp.get('figure'), bottom, sw, bottom)
    k = float(sp.get('leg_k', 1.0))
    dx = max(0.0, LEG_OUT * hem - (55.0 + 48.0 * k))
    if dx < 1:
        return j
    for sd, sg in (('L', -1), ('R', 1)):
        for part in ('hip', 'foot'):
            p = j[part + sd]
            j[part + sd] = (p[0] + sg * dx, p[1], p[2])
    j['_legs_out'] = dx
    return j


def fit_pose(sp, joints, V, B):
    """views.person's pose for a new film's described body: legs under the hem, arms round the body. The joints
    handed in are never changed (a copy)."""
    if not sp.get('body_r1') or not of(sp) or not of(sp).get('r1'):
        return joints
    j = dict(joints) if joints is not None else dict(V.standing(sp), _hang=True)
    j = legs_out(j, sp, V, B)
    return clear_arms(j, sp, V, B)


# ------------------------------------------------------------------------------------------------ seated (route T)
def seat_build(sp, b):
    """solid_seat.build for a new film's new shape: the house 3D weight (route T: the table thickens, below); the
    jacked shapes' own 3D muscle number (the one place the blind judge kept route M)."""
    desc = of(sp)
    if sp.get('body_r1') and desc and desc.get('r1') and MH_MUSCLE and desc.get('muscle'):
        b = dict(b, muscle=desc['mh'][1])
    return b


def seat_scale(sp):
    """(legs, hips, seat) scale of the seated 3D body for a new film's new shape over the average man's or slim
    woman's (route T, step 1's blind judge); None: as built."""
    desc = of(sp)
    if not (sp.get('body_r1') and desc and desc.get('r1')):
        return None
    ref = NEW['m_average'] if desc['sex'] == 'man' else NEW['w_slim']
    lk = float(sp.get('leg_k', desc.get('leg_k', 1.0))) / (1.0 if desc['sex'] == 'man' else 0.9)
    sw = sp.get('shoulders', desc.get('sw', 150))
    own = 'depth' in desc['side']                    # the two measured women: hips as built (step 1's sheet)
    hk = (desc['hem'] * sw) / (ref['hem'] * ref['sw']) if own else 1.0
    seat = desc['side']['depth'][5] if own else 0.94
    sk = seat / ref['side']['depth'][5] * (sw / ref['sw'])
    return round(lk, 3), round(hk, 3), round(sk, 3)


_SEAT = {}


def seat_rest(R, scale, cloth):
    """The seated 3D body R with its legs thickened about their own bones (legs), its hips widened (hips) and its
    seat deepened (seat), from the waist down."""
    lk, hk, sk = scale
    key = (id(R), lk, hk, sk)
    if key in _SEAT:
        return _SEAT[key]
    v, G, J = R['v'].copy(), R['G'], R['J']
    for s, cols in (('R', (1, 2)), ('L', (4, 5))):
        for col, a, b in ((cols[0], J['hip' + s], J['knee' + s]), (cols[1], J['knee' + s], J['ankle' + s])):
            w = G[:, col]
            m = w > 0.02
            ab = b - a
            t = np.clip(((v[m] - a) @ ab) / (ab @ ab), 0, 1)
            on = a + t[:, None] * ab
            f = 1.0 + (lk - 1.0) * w[m]
            v[m] = on + (v[m] - on) * f[:, None]
    hip_y = 0.5 * (J['hipL'][1] + J['hipR'][1])
    tr = G[:, 0] > 0.5
    u = np.clip((hip_y + 2.0 - v[:, 1]) / 2.0, 0, 1) * tr     # the trunk from the waist down: full at the hips
    v[:, 0] = v[:, 0] * (1.0 + (min(hk, 1.6) - 1.0) * u)
    back = v[:, 2] < 0
    v[back, 2] = v[back, 2] * (1.0 + (min(sk, 1.6) - 1.0) * u[back])
    R2 = dict(R, v=v, seat_scale=scale)
    R2['vc'] = cloth(R2)
    _SEAT[key] = R2
    return R2
