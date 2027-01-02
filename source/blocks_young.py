"""MAP  blocks_young: a child's or teenager's head, GROWN from one of our grown-up heads (Sam, 29 Dec: "Our people look like people, our children look like Christmas elves"; notes/children-job.md).

  young(P, age, sex) ... takes a finished grown-up head (any haircut, face shape, nose, glasses) and gives back the same person at that age: every drawn point goes where real faces grow from.
                         Ages 5 to 17, any number: between the four measured ages it is worked out. Never draw a child's head by hand, and never shrink a grown-up's.
  body(age, sex) ....... what the body needs to know of that head: how long the neck is (chin to collar as short as our grown-ups') and the head's size beside theirs
  GROWN ................ the growth itself: a child's measure as a share of the same grown-up's

Where the numbers come from: the 3D Facial Norms study, 2,024 people aged 3 to 40, boys and girls apart (Weinberg and others; https://stacks.cdc.gov/view/cdc/39061); a child's figure is the mean of
the year each side of the age, the grown-up's the mean of 20 to 40. Three are NOT from it: skull height, ear and neck (marked below).
"""
import copy

import numpy as np
from scipy.interpolate import PchipInterpolator

AGES = (5, 8, 11, 15)
GROWN = dict(
    m=dict(skull=(.935, .955, .970, .990), cheeks=(.859, .892, .939, .966), jaw=(.810, .852, .913, .950), nose_y=(.776, .826, .903, .975), lip_y=(.830, .849, .881, .941), chin_y=(.795, .835, .872, .962),
           inner=(.898, .941, .975, .985), eye=(.848, .903, .943, .986), nose=(.784, .830, .877, .959), out=(.711, .757, .857, .975), mouth=(.736, .797, .860, .920),
           deep=(.845, .879, .927, .966), deep_lip=(.817, .861, .917, .963), deep_chin=(.771, .816, .880, .940), length=(.895, .912, .942, .975),
           high=(.94, .955, .97, .99), ear=(.87, .92, .95, .98), neck=(.70, .74, .81, .92)),              # high, ear, neck: from memory and general growth tables, not from the study
    f=dict(skull=(.952, .968, .980, 1.), cheeks=(.891, .931, .961, .995), jaw=(.851, .901, .946, .980), nose_y=(.794, .852, .918, .970), lip_y=(.874, .904, .925, .945), chin_y=(.838, .892, .938, .960),
           inner=(.931, .969, 1., 1.), eye=(.870, .916, .939, .992), nose=(.851, .886, .955, .995), out=(.748, .786, .882, .950), mouth=(.777, .834, .882, .957),
           deep=(.876, .918, .953, .982), deep_lip=(.853, .910, .954, .982), deep_chin=(.822, .877, .936, .970), length=(.921, .941, .958, .995),
           high=(.95, .965, .98, 1.), ear=(.89, .93, .96, .99), neck=(.80, .85, .92, .98)))
EAR_Z = -116.                                                             # the ear stands still; the face grows forward from it, the skull back from it
ROUND = (5, 8, 11, 15, 17), (.90, .72, .50, .15, 0.)                                                              # how far a child's jaw goes from the grown-up's shape to a round one
STYLE = (5, 8, 11, 15), dict(eye=(1.15, 1.08, 1.04, 1.), cheek=(1.05, 1.02, 1., 1.), tall=(1.26, 1.18, 1.14, 1.05))      # on top of what is measured, most at five: the eye longer and further open, the cheek fuller (as measured, a five-year-old read as seven)
CHIN_GAP = 22.                                                            # chin to collar in the head's units: a grown-up's


def grown(age, sex):
    """Every share at this age (sex m or f)."""
    G = GROWN['f' if sex in ('f', 'w', 'girl', 'woman') else 'm']
    return {**{k: float(np.interp(age, AGES + (18,), v + (1.,))) for k, v in G.items()}, **{'s_' + k: float(np.interp(age, STYLE[0] + (18,), v + (1.,))) for k, v in STYLE[1].items()}}


class _Map:
    """Where a point of the grown-up's drawing goes: front (x, y), side (z, y)."""

    def __init__(self, P, g):
        self.g = g
        nose = max(q[1] for n in P['nose']['lines'] for q in n['p'])
        m, chin = float(P['mouth_y']), float(P['head'][-1][0])
        a = nose * g['nose_y']
        b = a + (m - nose) * g['lip_y']
        c = b + (chin - m) * g['chin_y']
        self.nose, self.m, self.chin = nose, m, chin
        s = (c - b) / (chin - m)
        ya, yb = [-500, -120, -40, 0, nose, m, chin, chin + 400], [-500 * g['high'], -120 * g['high'], -40 * g['high'], 0, a, b, c, c + 400 * s]
        self.fy = PchipInterpolator(ya, yb)
        self.fx = PchipInterpolator([-500, -60, 25, m, chin, chin + 400], [g['skull'], g['skull'], g['cheeks'] * g['s_cheek'], (g['cheeks'] * g['s_cheek'] + g['jaw']) / 2, g['jaw'], g['jaw']])
        self.fz = PchipInterpolator([-500, -130, -70, 0, nose, m, chin, chin + 400], [.93, .93, .5 * (.93 + g['deep']), g['deep'], g['deep_lip'], (g['deep_lip'] + g['deep_chin']) / 2, g['deep_chin'], g['deep_chin']])
        back = (306 * g['length'] - 162 * g['deep']) / 144                # the skull behind the ear: what is left of its whole length
        self.back = back

    def y(self, y):
        return self.fy(np.asarray(y, float))

    def front(self, p):
        p = np.asarray(p, float).reshape(-1, 2)
        return [tuple(q) for q in np.c_[p[:, 0] * self.fx(p[:, 1]), self.y(p[:, 1])]]

    def z(self, z, y):
        z, y = np.asarray(z, float), np.asarray(y, float)
        return EAR_Z + (z - EAR_Z) * np.where(z > EAR_Z, self.fz(y), self.back)

    def side(self, p):
        p = np.asarray(p, float).reshape(-1, 2)
        return [tuple(q) for q in np.c_[self.z(p[:, 0], p[:, 1]), self.y(p[:, 1])]]

    def rows(self, t):
        """(height, how far forward) tables: profile, back, edge."""
        t = np.asarray(t, float)
        return [tuple(q) for q in np.c_[self.y(t[:, 0]), self.z(t[:, 1], t[:, 0])]]

    def eye_x(self, x):
        """Across the eyes: the gap between them and each eye's own length grow apart from one another."""
        x = np.asarray(x, float); a = np.abs(x); i = 30.
        return np.sign(x) * np.where(a < i, a * self.g['inner'], i * self.g['inner'] + (a - i) * self.g['eye'] * self.g['s_eye'])


def _profile(P, M, kid):
    """The side view's middle line: the face goes back by its depth, and the nose stands out from it by its own, shorter, share."""
    t = np.asarray(P['profile'], float); g = M.g
    i0 = int(np.argmin(np.abs(t[:, 0] + 8))); i1 = int(np.argmin(np.abs(t[:, 0] - (M.nose + 12))))
    base = np.interp(t[:, 0], [t[i0, 0], t[i1, 0]], [t[i0, 1], t[i1, 1]])
    inn = (np.arange(len(t)) > i0) & (np.arange(len(t)) < i1) & (t[:, 1] > base)
    z = np.where(inn, M.z(base, t[:, 0]) + (t[:, 1] - base) * g['out'] * (1 - .16 * kid), M.z(t[:, 1], t[:, 0]))
    y = M.y(t[:, 0]) - np.where(inn, 4. * kid * np.clip((t[:, 1] - base) / max(1., float((t[:, 1] - base)[inn].max())), 0, 1), 0)      # (and a child's tip turns up a little)
    return [(float(a), float(b)) for a, b in zip(y, z)]


def _soft(c, d, k):
    return tuple(int(round(a * (1 - k) + b * k)) for a, b in zip(c, d))


def young(P, age, sex):
    """The same person at this age. P: a finished grown-up head (blocks_folk._build), not changed."""
    P = copy.deepcopy(P); g = grown(age, sex); M = _Map(P, g); kid = float(np.interp(age, (5, 11, 15, 18), (1., 1., .45, 0.)))       # how much of a child is left in the finish
    F = M.front
    y_of = lambda v: float(M.y(v))                                        # noqa: E731
    # ---- the skull and its side
    h = np.asarray(P['head'], float); q = np.c_[M.y(h[:, 0]), h[:, 1] * M.fx(h[:, 0])]
    k = np.clip((q[:, 0] - y_of(20)) / (q[-1, 0] - y_of(20)), 0, 1); w0 = float(np.interp(y_of(20), q[:, 0], q[:, 1]))      # a child's cheeks and chin are one round line, no corner of the jaw (the bone is narrower, the cheek fuller)
    rd = float(np.interp(age, *ROUND))
    q[:, 1] = q[:, 1] * (1 - rd * (k > 0)) + w0 * np.maximum(1 - k ** 2.5, 0) ** .5 * rd * (k > 0)
    P['head'] = [(float(a), float(b)) for a, b in q]
    edge = P.get('edge') or [(h[0, 0], -95), (-60, -98), (35, -92), (90, -92), (.62 * h[-1, 0], -80), (.77 * h[-1, 0], -58), (.9 * h[-1, 0], -26), (h[-1, 0], 5)]
    P['edge'] = M.rows(edge); P['profile'] = _profile(P, M, kid); P['back'] = M.rows(P['back'])
    j = np.asarray(P['jaw'], float); P['jaw'] = ([float(v) for v in M.z(j[0], j[1])], [y_of(v) for v in j[1]])
    import blocks_side as SD
    o = {**SD.FLAT, **P.get('side', {})}; cy = h[-1, 0]; at = lambda z, y: float(M.z(z, y))       # noqa: E731
    P['side'] = {**P.get('side', {}), 'chin': at(o['chin'], cy) - 3 * kid, 'under': at(o['under'], cy), 'corner': (at(o['corner'][0], cy - o['corner'][1]), o['corner'][1] * g['chin_y'])}      # the side view's own chin and jaw: one fixed grown-up's chin for all stood out like a shovel
    P['skull_to'] = y_of(P.get('skull_to', 112))
    U = np.asarray(P['points'], float).copy(); U[:, 0] *= M.fx(U[:, 1]); z = M.z(U[:, 2], U[:, 1]); U[:, 1] = M.y(U[:, 1]); U[:, 2] = z; P['points'] = U
    n = P['neck']; mid = EAR_Z + 10; P['neck'] = {**n, 'w': n['w'] * g['neck'], 'front': mid + (n['front'] - mid) * g['neck'], 'back': mid + (n['back'] - mid) * g['neck'], 'top': y_of(n['top']), 'foot': P['head'][-1][0] + (n['foot'] - h[-1, 0])}
    # ---- hair
    for q in P.get('hair', []):
        for k in ('front', 'outer'):
            if k in q:
                q[k] = F(q[k])
        q['side'] = M.side(q['side'])
        if 'mid' in q:
            q['mid'] = [(float(M.y(a)), float(M.z(b, a))) for a, b in q['mid']]
    for q in P.get('strands', []):
        q['p'] = M.side(q['p']) if q.get('side') else F(q['p'])
    # ---- features
    if 'ear' in P:
        e = P['ear']; s = lambda p: [(a * g['ear'], b * g['ear']) for a, b in p]          # noqa: E731
        P['ear'] = {**e, 'y': y_of(e['y']) + 1, 'shape': s(e['shape']), 'lines': [s(l) for l in e.get('lines', [])]}
    ex = lambda p, k=1.: [(float(M.eye_x(a)), b * k) for a, b in p]                       # noqa: E731
    for e in P['eyes'].values():
        up, lo = np.array(e['up'], float), np.array(e['lo'], float)
        e['up'], e['lo'] = ex(up, g['s_tall']), ex(lo, 1 + .6 * (g['s_tall'] - 1)); c = e['iris']; e['iris'] = (float(M.eye_x(c[0])), c[1], c[2] * (.02 + g['s_tall'])); e['lash'] = e.get('lash', 3.) * (1 - .22 * kid)
        e['crease'] = [] if kid > .6 else [{**q, 'p': ex(q['p'])} for q in e.get('crease', [])]
    for b in P['brows'].values():
        q = np.array(b['p'], float); mid = np.interp(q[:, 0], *(lambda o: (q[o, 0], q[o, 1]))(np.argsort(q[:, 0]))); c = q[:, 1].mean()
        lo = np.polyfit(q[:, 0], q[:, 1], 2); line = np.polyval(lo, q[:, 0])                # its own middle line; the hairs lie closer to it on a child
        q[:, 1] = (line + (q[:, 1] - line) * (1 - .30 * kid)) * g['high']; q[:, 0] = M.eye_x(q[:, 0]) * (1 - .02 * kid); b['p'] = [tuple(v) for v in q]
    nose = lambda p: [(a * g['nose'] * (1 - .06 * kid), y_of(b)) for a, b in p]                             # noqa: E731
    P['nose'] = {**P['nose'], 'lines': [{**l, 'p': nose(l['p']), 'w': l.get('w', 2.) * (1 - .16 * kid)} for l in P['nose']['lines']], 'fill': [nose(f) for f in P['nose'].get('fill', [])]}
    my = y_of(P['mouth_y']); lip = lambda p: [(a * g['mouth'], my + (b - P['mouth_y']) * (1 - .12 * kid)) for a, b in p]      # noqa: E731
    P['mouth'] = {k: (lip(v) if k in ('ot', 'it', 'ib', 'ob') else [lip(q) for q in v] if k == 'corner' else v) for k, v in P['mouth'].items()}
    P['lines'] = [{**l, 'p': F(l['p'])} for l in P.get('lines', []) if kid < .6 or max(abs(q[0]) for q in l['p']) < 25]      # the chin's own line stays; folds beside the mouth are a grown-up's
    P['jaw_drop'] = P.get('jaw_drop', 26) * g['chin_y']; P['mouth_y'] = my
    # ---- how this one's face was pushed, and what they wear on it
    for k in ('push', 'hair_push'):
        P[k] = [{**p, 'at': F([p['at']])[0], 'r': (p['r'][0] * g['cheeks'], p['r'][1] * g['chin_y'])} for p in P.get(k, [])]
    if P.get('glasses'):
        G = P['glasses']; cx = float(M.eye_x(53.)); k = 1 - .12 * kid; far = min(q[0] for q in G['rim']); G['rim'] = [(cx + (q[0] - cx) * k, q[1]) for q in ex(G['rim'], .96 * k)]; near = min(q[0] for q in G['rim']) / max(1., float(M.eye_x(far))); G['z'] = float(M.z(G['z'], 0))
        G['bridge'] = [(a * near, b) for a, b in ex(G['bridge'], .96)]      # a child's frame is a small one: a grown-up's ran out to the ear on a turned head
        if isinstance(G.get('arm'), tuple):
            G['arm'] = (float(M.eye_x(G['arm'][0])),) + tuple(G['arm'][1:])
    # ---- the finish: no lid crease, no painted lips, paler brows
    c = P['col']; c['brow'] = _soft(c['brow'], c['skin'], .22 * kid); s_ = c['skin']; c['lip'] = _soft(c['lip'], (s_[0] * .90, s_[1] * .76, s_[2] * .74), .75 * kid)
    P['rest'] = {**P.get('rest', {}), 'lids': P.get('rest', {}).get('lids', 1.) * (1 + .14 * kid)}
    P['age'] = age
    return P


def body(age, sex, chin=None):
    """(units from the collar up to where the head turns, for a grown-up chin at `chin`)."""
    f = sex in ('f', 'w', 'girl', 'woman'); g = grown(age, sex)
    n, m, c = (67., 104., 171.) if f else (73., 108., 180.)
    return n * g['nose_y'] + (m - n) * g['lip_y'] + (c - m) * g['chin_y'] + CHIN_GAP - 130
