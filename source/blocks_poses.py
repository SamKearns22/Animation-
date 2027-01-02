"""MAP  blocks_poses: the flat people sat down, stood about and holding things (body kit stage 6, part 1; Sam, 23 Dec). All of it flat drawings, for every build.

  sit(who, h=None, ...) ......... a frame of someone sat facing +z (turn() it to the side); h: the seat's height in metres, None: a seat that fits them. A child on a high seat dangles its feet
  stand(who, ...) ............... a plain standing frame, soles on the floor
  rise(who, h, u, room=) ........ from sat (u 0) to stood (u 1), or back: feet in under him, out over them, hips up, then straight; nothing slides or jumps (the lap's tilt eases away, f['ahead']). Front, side and back (Commons, 24 Dec)
                                  room: metres free ahead of the hips when a bench or table is close in front: he tucks his feet, leans little and stays inside it
  turn(f, view) ................. the same frame seen 'front', 'right', 'left' or 'back'
  arms .......................... f['arms'] = {'R': 'chin', 'L': 'support'}: where a hand is, by name, for any build and in every view (STATES). A list [(name, weight), ..] is on its way
                                  between them. BOTH: pairs that belong together ('folded', 'hips', 'thinking', 'clasped', 'waist', 'offer', 'behind', 'desk', 'wheel')
  go(who, F, keys) .............. a whole move: keys [(seconds, arms)], eased, elbows swinging, never sliding through the body
  put, wave ..................... f['put'] = {'R': (x, y)}: a hand on a place of the picture (the despatch box); 'wave': up over the head, f['wave'] -1 to 1 (an order paper); 'aside': held out over the floor, palm down; 'pocket': a hand in the trouser pocket; 'accuse': pointing at us; 'point': the arm out, pointing at a thing (F['point']); both draw a pointing finger; 'open': opened in front of the chest
  f['glide'] = True ............. between two places shoulder and elbow turn evenly (without it a blend can flip from one side to the other in one picture); 'ahead': the forearms swing towards us, hands go straight up
  HELD (blocks_flat) ............ mug, phone, paper, book, clipboard, pint, mic, bag, pen, bailer (a cut bottle): f['held'] = {'R': dict(kind='mug')}. The circle hand first, the prop laid over it

A hand is placed on the DRAWING (chin, ear, hip, the other arm), so it lands there on a child, a heavy man or a woman alike. The elbow comes from the forearm's own direction; an arm is only
ever drawn shorter than it is (it points at us), never longer (guides/figure-rig.md 3). blocks_flat calls lay() at the end of flat(). Seats, desk, car: blocks_seats. Skirts: blocks_skirts.
"""
import math

import numpy as np

import blocks_body as B
import blocks_flat as FL
import blocks_moves as M
from blocks_body import dk, rad

rot = lambda v, a: np.array([v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a)])


# ------------------------------------------------------------------------------------------------ whole frames
def ground(J):
    return min(J[a + sd][1] for a in ('ball', 'heel') for sd in 'LR')


def stand(who, wide=0.):
    """Standing. wide: feet this much further apart (metres)."""
    f = B.frame()
    if wide:
        for sd in 'LR':
            for b in ('thigh', 'shin'):
                f['R'][B.B[b + sd]] = B.Rz(B.SG[sd] * math.degrees(wide / 1.5)) @ f['R'][B.B[b + sd]]
    sd = 'LR'[sum(map(ord, who if isinstance(who, str) else str(who.get('who', '')))) % 2]      # nobody stands as a mirror image: the foot on his easier side (blocks_flat._easy) turns out more and is half a shoe ahead; the weight stays on both
    f['R'][B.B['foot' + sd]] = B.Ry(B.SG[sd] * 24)
    f['R'][B.B['thigh' + sd]] = f['R'][B.B['thigh' + sd]] @ B.Rx(-3.5)
    f['R'][B.B['shin' + sd]] = f['R'][B.B['shin' + sd]] @ B.Rx(-1.5)
    f['root'] = f['root'] - [0, ground(B.joints(who, f)), 0]
    return f


def seat_h(who):
    """The seat a person fits: shins straight down, thighs a touch lower at the knee."""
    s = B.CAST[who] if isinstance(who, str) else who
    return (s['ankle'] + s.get('heel', 0) + s['shin'] - FL._under(s) + .030) * s['size']


def sit(who, h=None, lean=0., slump=0., knees=None, feet=.05, tuck=None, head=0., legs=None, faces=0, back=0.):
    """Sat facing +z. lean: how far the body tips forward (degrees; less than 0: against the back), slump: a rounder back, knees: how far apart (metres further than the hips; not said: as that person sits, blocks_sat.knees),
    feet: how far in front of the knees the ankles are (metres), tuck: each foot further back (left, right).
    legs: None, 'together' (knees and feet), 'apart', 'ankles' (crossed at the ankles), 'crossed' (one knee over the other) or 'four' (an ankle laid on the other knee; in a skirt: 'crossed').
    On the floor (h 0): 'floor' (cross-legged), 'out' (legs straight out in front).
    back: leaning back against the chair, degrees (18 is easy, 26 a sprawl): his hips come forward on the seat until his shoulder blades lie on its back, his feet go out, his chin comes down (f['slid']: how far forward, metres; the seat stays where it was).
    faces: turned in to the right of the picture 1, the left -1: the leg on top then points the way he faces (the other one comes at us end on, a thin stick)."""
    s = B.CAST[who] if isinstance(who, str) else who
    k = s['size']
    import blocks_sat
    legs = 'crossed' if legs == 'four' and s.get('skirt') else legs
    if legs in ('floor', 'out'):
        return _floor(who, legs, back, head)
    knees, tuck = blocks_sat.knees(s) + dict(together=-.5, apart=.055, ankles=-.02, crossed=-.045, four=-.055).get(legs, 0.) if knees is None else knees, blocks_sat.tuck(who) if tuck is None else tuck
    knees = max(knees, -s['hipx'] + .088 * (.35 + .65 * s['limb']) * s.get('thighs', 1.) if not s.get('skirt') else -s['hipx'] + .062)      # two thighs side by side: never one inside the other
    h = seat_h(who) if h is None else h
    if back:
        feet, knees = feet + .006 * back, knees + .0012 * back
    f = M.pose(root=(0, h + (FL._under(s) - .012) * k, 0), spine=(lean * .55 - slump * .8 - back * 1.15, lean * .8 + slump * .2 - back * 1.05, lean + slump - back * .85), head=head + .30 * back, armL=(24, 62), armR=(24, 62), out=(10, 10))
    J = B.joints(who, f)
    if back:
        W = lambda y: FL._w(dict(s=s, J=J, k=k), y)[2] * k               # noqa: E731  how far his back stands behind his spine
        ys = [y for y in np.linspace(.10, .46, 19) if J['at'](y)[1] < h + .46]      # as much of him as the chair's back reaches
        f['slid'] = max(0., max(W(y) - (J['at'](y)[2] - J['P'][2]) for y in ys) - max(.165, W(0.)) - .004)
        f['back'] = back
        f['root'] = f['root'] + [0, 0, f['slid']]
        J = B.joints(who, f)
    for j, sd in enumerate('LR'):
        an = np.array([J['hip' + sd][0] + B.SG[sd] * knees * k, (s['ankle'] + s.get('heel', 0)) * k, 0.])
        d = J['hip' + sd][1] - an[1]                                # the knee straight over the foot when the thigh lies level
        z = s['thigh'] * k * .985 + feet * k - tuck[j] * k
        far = math.hypot(d, z)
        if J['hip' + sd][1] - (s['shin'] * k + .02) > an[1] + s['shin'] * k + (.14 + max(0., FL._under(s) - .105)) * k - (s['shin'] * k + .02):  # a high seat: the feet hang, toes a little down
            an[1] = J['hip' + sd][1] - s['shin'] * k * .97 - .012 * k
            f['R'][B.B['foot' + sd]] = B.Ry(B.SG[sd] * 9) @ B.Rx(14)
            z = s['thigh'] * k + .035 * k
        else:
            f['R'][B.B['foot' + sd]] = B.Ry(B.SG[sd] * 9)
        if legs == 'ankles':                                            # one shin over the other, low down: the feet change sides
            an[0] = J['hip' + sd][0] * (.52 if sd == 'L' else .30) - B.SG[sd] * .105 * k
            z += (.055 if sd == 'L' else -.02) * k
        an[2] = J['hip' + sd][2] + min(z, .9995 * math.sqrt(max(((s['thigh'] + s['shin']) * k) ** 2 - (J['hip' + sd][1] - an[1]) ** 2, .01)))
        B.reach(f, who, 'leg' + sd, an, pole=np.array([B.SG[sd] * (.75 if legs == 'ankles' else .10), 1., .25]))
    if legs == 'four':
        four(f, who, ('R' if faces > 0 else 'L') if faces else 'R' if tuck[0] > tuck[1] else 'L')
    if legs == 'crossed':
        over(f, who, ('R' if faces > 0 else 'L') if faces else 'R' if tuck[0] > tuck[1] else 'L')
    f['seat'] = h
    f['arms'] = dict(L='lap', R='lap')
    return f


def over(f, who, sd):
    """Sat, the knee of side sd laid over the other one, its shin hanging across in front."""
    J = B.joints(who, f)
    s, k = J['s'], J['k']
    o = 'L' if sd == 'R' else 'R'
    H, K = J['hip' + sd], J['kn' + o]
    th = .15 * k * (.35 + .65 * s['limb']) * s.get('thighs', 1.)
    to = B.unit(K + [B.SG[o] * .01 * k, th, .05 * k] - H) * s['thigh'] * k
    shin = B.unit(np.array([B.SG[o] * .34, -1., .34])) * s['shin'] * k
    B.reach(f, who, 'leg' + sd, H + to + shin, pole=B.unit(to) + [0, .6, 0])
    f['R'][B.B['foot' + sd]] = B.Ry(B.SG[o] * 24) @ B.Rx(22)


def _foot_to(f, sd, toe, up):
    """Turn a foot: toe, where its toes point; up, from its sole to its ankle."""
    Y = B.unit(np.asarray(up, float))
    Z = np.asarray(toe, float)
    Z = B.unit(Z - Y * (Z @ Y))
    f['R'][B.B['foot' + sd]] = np.stack([np.cross(Y, Z), Y, Z], 1)


def four(f, who, sd):
    """Sat, the ankle of side sd laid on the other knee: the knee falls out to his side, the shin lies across his lap and the foot hangs past the knee, its toes ahead of him (references/sitting/front-armchair-ankle-on-knee)."""
    J = B.joints(who, f)
    s, k, g = J['s'], J['k'], B.SG[sd]
    o = 'L' if sd == 'R' else 'R'
    th = (.078 * s.get('thighs', 1.) + .052) * k * (.35 + .65 * s['limb'])
    A = J['kn' + o] + [-g * .055 * k, th, -.055 * k]
    B.reach(f, who, 'leg' + sd, A, pole=np.array([g, .16, .30]))
    J = B.joints(who, f)
    d = B.unit(J['an' + sd] - J['kn' + sd])
    _foot_to(f, sd, [-g * .25, .22, 1.], -d)
    f['four'] = sd


def _floor(who, legs, back=0., head=0.):
    """Sat on the floor: cross-legged ('floor', the knees out to his sides and the shins crossed in front) or with his legs straight out ('out')."""
    s = B.CAST[who] if isinstance(who, str) else who
    k = s['size']
    lean = -back if back else 4. if legs == 'floor' else -6.
    f = M.pose(root=(0, (FL._under(s) - .004) * k, 0), spine=(lean * 1.1 - 4, lean + 3, lean + 5), head=head, armL=(24, 62), armR=(24, 62), out=(10, 10))
    J = B.joints(who, f)
    low = (s['ankle'] + s.get('heel', 0)) * k
    for sd in 'LR':
        g, H = B.SG[sd], J['hip' + sd]
        if legs == 'out':
            n = (s['thigh'] + s['shin']) * k * .992
            A = np.array([H[0] + g * .035 * k, .062 * k, 0.])
            A[2] = H[2] + math.sqrt(n * n - (H[1] - A[1]) ** 2)
            B.reach(f, who, 'leg' + sd, A, pole=np.array([g * .15, 1., .1]))
            _foot_to(f, sd, [g * .30, 1., .16], [0., .16, -1.])
        else:
            first = sd == 'L'                                          # one shin in front of the other
            A = np.array([-g * .115 * k, .055 * k, H[2] + (.335 if first else .255) * k])
            B.reach(f, who, 'leg' + sd, A, pole=np.array([g, .06, .14]))
            J2 = B.joints(who, f)
            d = B.unit(J2['an' + sd] - J2['kn' + sd])
            _foot_to(f, sd, [-g * .55, -.10, .85], -d * .55 + [0., .8, 0.])
    f['seat'], f['floor_sat'] = 0., legs
    f['arms'] = dict(L='lap', R='lap')
    return f


def _mirror(f):
    """His legs the other way round (the left one does what the right one did)."""
    X, R = np.diag([-1., 1., 1.]), np.array(f['R'])
    for b in ('thigh', 'shin', 'foot'):
        R[B.B[b + 'L']], R[B.B[b + 'R']] = X @ f['R'][B.B[b + 'R']] @ X, X @ f['R'][B.B[b + 'L']] @ X
    return dict(f, R=R, four='R' if f['four'] == 'L' else 'L')


def turn(f, view):
    if f.get('four') and view in ('right', 'left') and f['four'] == ('R' if view == 'right' else 'L'):      # side on it is always the far ankle that lies on the near knee: its sole is turned to us
        f = _mirror(f)
    T = B.Ry(FL.VIEWS[view])
    more = dict(ahead=T @ np.asarray(f['ahead'], float)) if f.get('ahead') is not None else {}
    return dict(f, root=T @ np.asarray(f['root'], float), R=np.einsum('ij,njk->nik', T, f['R']), **more)


def _toward(a, b, u):
    """Bones a turned a share u of the way to bones b."""
    import blocks_moves as MV
    a, b = np.asarray(a, float), np.asarray(b, float)
    return a if u <= 0 else b if u >= 1 else np.einsum('bij,bjk->bik', a, MV.expR(MV.logR(np.einsum('bji,bjk->bik', a, b)) * u))


def step_up(who, h):
    """How far in front of the seat's middle somebody's feet are when they have got up from it, metres: they come back under the knees first; off a high seat or a desk's edge they come down close in front of it."""
    J = B.joints(who, sit(who, h=h))
    s, k = J['s'], J['k']
    low = (s['ankle'] + s.get('heel', 0)) * k + .03
    return .27 * k if min(J['anL'][1], J['anR'][1]) > low else float(J['anL'][2] + J['anR'][2]) / 2 - .09 * k


def rise(who, h, u, room=None, sat=None, up=None, tip=None, out=0.):
    """Between sat (u 0) on a seat h metres high and stood (u 1), for a body seen from the front, the side or behind: his feet come back under him, he leans out over them, then the hips come up and he straightens.
    sat, up: his own frames at either end, if the film has them (a slumped back, a shifted weight). tip: how far from above he was seen sat (blocks_flat.LAP facing us): it eases to the ordinary one as he gets up, and his feet stay on their spot
    of the floor (f['ahead']), so nothing slides or jumps. room: a bench close in front. out: at least this far in front of his seat's middle when he is up (clear of the arms of a chair)."""
    A, Z = sit(who, h=h) if sat is None else sat, stand(who) if up is None else up
    if A.get('four'):                                                   # an ankle on the other knee: that foot comes down to the floor first, then he gets up as anybody
        sd, low, cut = A['four'], sit(who, h=h), .28
        plain = {q: v for q, v in A.items() if q not in ('four', 'legs')}
        plain['R'] = np.array(A['R'], float)
        for b in ('thigh', 'shin', 'foot', 'toe'):
            for q in 'LR':
                if b + q in B.B:
                    plain['R'][B.B[b + q]] = low['R'][B.B[b + q]]
        if u >= cut:
            return rise(who, h, (u - cut) / (1 - cut), room, plain, up, tip, out)
        f = rise(who, h, 0., room, plain, up, tip, out)
        p = (lambda q: q * q * (3 - 2 * q))(max(u, 0.) / cut)
        a, z = B.joints(who, A)['an' + sd], B.joints(who, f)['an' + sd]
        B.reach(f, who, 'leg' + sd, a * (1 - p) + z * p + [0, 0, .10 * math.sin(math.pi * p)], pole=np.array([B.SG[sd] * (1. - .9 * p), .16 + .84 * p, .30 - .05 * p]))
        b = B.B['foot' + sd]
        f['R'][b] = _toward(A['R'][b][None], plain['R'][b][None], p)[0]
        if p < .5:
            f['four'] = sd
        return f
    ease = lambda a, b: (lambda q: q * q * (3 - 2 * q))(float(np.clip((u - a) / (b - a), 0, 1)))
    u = float(np.clip(u, 0, 1))
    JA, JZ = B.joints(who, A), B.joints(who, Z)
    k = JA['k']
    hang = min(JA['anL'][1], JA['anR'][1]) > min(JZ['anL'][1], JZ['anR'][1]) + .03      # his feet hang: they come down to the floor first
    z = max(step_up(who, h), out)
    if room is not None:                                                # a bench close in front (metres free ahead of the hips): the feet come back under him, and he goes up nearly straight
        z = min(z, room - .23)
    A_root, Z_root = np.array(A['root'], float), np.array(Z['root'], float) + [0, 0, z]
    first = 'LR'.index('L' if JA['anL'][2] < JA['anR'][2] else 'R')     # the foot already further back goes first
    f = dict(A, R=np.array(A['R'], float), root=A_root.copy())
    fwd, lift = ease(.05, .80), ease(.25 if not hang else .10, 1.)
    f['root'] = np.array([A_root[0] * (1 - fwd) + Z_root[0] * fwd, A_root[1] * (1 - lift) + Z_root[1] * lift, A_root[2] * (1 - fwd) + Z_root[2] * fwd])
    f['R'] = _toward(A['R'], Z['R'], ease(.35, 1.))
    lean = (34 if room is None else 11) * math.sin(math.pi * min(1., u / .95)) * float(np.clip((Z_root[1] - A_root[1]) / (.36 * k), .15, 1))      # off a high seat he hardly needs to lean
    for m, s_ in (('abdomen', .4), ('chest', 1.), ('neck', .5), ('head', .1)):
        f['R'][B.B[m]] = B.Rx(lean * s_) @ f['R'][B.B[m]]
    legs, last = f['R'].copy(), ease(.82, 1.)
    for i, sd in enumerate('LR'):
        t0 = .0 if i == first else .12
        g = ease(t0, t0 + .30) if not hang else ease(0., .45)
        foot = JA['an' + sd] * (1 - g) + (JZ['an' + sd] + [0, 0, z]) * g + [0, 0 if hang else .022 * k * math.sin(math.pi * g), 0]
        B.reach(f, who, 'leg' + sd, foot, pole=np.array([B.SG[sd] * .10 * (1 - lift), .6 * (1 - lift) + .05, 1.]))
        b = B.B['foot' + sd]
        f['R'][b] = _toward(A['R'][b][None], Z['R'][b][None], g)[0]
    L_ = [B.B[q + sd] for q in ('thigh', 'shin') for sd in 'LR']
    f['R'][L_] = _toward(f['R'][L_], legs[L_], last)
    for b in ('uarm', 'farm', 'hand'):                                  # the arms he lets hang are his standing ones, not the seated ones underneath
        for sd in 'LR':
            f['R'][B.B[b + sd]] = Z['R'][B.B[b + sd]]
    f['glide'] = True
    e = ease(.60, 1.)
    f['arms'] = {sd: 'lap' if e <= 0 else [('lap', 1 - e), ('hang', e)] for sd in 'LR'}      # hands push on the thighs until he is nearly up, then let go
    for sd, q in named(A.get('arms') or {}).items():
        if any(n == 'armrest' for n, _ in q):                           # or on the arms of his chair, until the hips have left the seat
            e = ease(.10, .55)
            f['arms'][sd] = [(n, v * (1 - e)) for n, v in q] + [('hang', e)]
    f['rise'] = u
    tip = FL.LAP if tip is None else tip
    w = ease(.15, .90)
    f.update(tip=tip * (1 - w) + FL.TIP * w, sat_tip=tip, ahead=np.array([0., 0., z]))
    return f

def spots(G):
    """Places on the head in the picture: chin, mouth, eyes, ear, crown. Side on they are on the outline of the face."""
    s, u, J = G['s'], G['J']['u'], G['J']
    F = B.face_of(s)
    c, ax, up = FL._on(G, B.COLLAR)
    n = J['R'][B.B['neck']] @ np.array([0, s.get('neck', 84) * u, 7 * u])
    A = c + np.array([n[0], n[1] - (0 if G['side'] else FL.TIP * .6) * n[2]])
    Rh = J['R'][B.B['head']]
    if G['side']:
        roll = math.atan2(Rh[0, 1], Rh[1, 1]) * .9
    else:
        o = 1 if G['view'] == 'front' else -1
        roll = float(np.clip(-math.atan2(o * Rh[1, 0], abs(Rh[0, 0]) + .3) * 1.3, -.45, .45))
    at = lambda x, y: A + rot(np.array([x * (G['face'] if G['side'] else 1), 130 - y]), -roll) * u
    e = F.P.get('ear') or {}
    y1 = F.y1
    if G['side']:
        return dict(at=at, u=u, chin=at(62, y1 - 6), mouth=at(98, y1 - 60), eyes=at(80, y1 - 190), ear=at(-8, y1 - 135), cheek=at(48, y1 - 70), crown=at(0, F.y0))
    return dict(at=at, u=u, chin=at(0, y1), mouth=at(0, y1 - 50), eyes=at(0, y1 - 172), ear=at(122, y1 - 135), cheek=at(82, y1 - 80), crown=at(0, F.y0))


# ------------------------------------------------------------------------------------------------ where a hand can be
def reach_seat(G, arms):
    """His arms, with a hand on his lap where the arm of his seat is out of his reach (the far arm of a sofa)."""
    if 'armrest' not in str(arms):
        return arms
    import blocks_seats
    arms = named(arms)
    far = [sd for sd, q in arms.items() if any(n == 'armrest' for n, _ in q) and blocks_seats.rest(G, sd, 1. if G['sh' + sd][0] > (G['shL'][0] + G['shR'][0]) / 2 else -1.) is None]
    return {sd: [('lap' if n == 'armrest' and sd in far else n, w) for n, w in q] for sd, q in arms.items()}


def _st(G, sd, name):
    """(elbow, middle of the hand) of one named place, in the picture."""
    s, k, g, v = G['s'], G['k'], G['face'], G['view']
    r = B.hand_r(s) * k
    c, ax, up = FL._on(G, .25)
    o = (1. if (G['sh' + sd] - c) @ ax > 0 else -1.) if not G['side'] else g
    P = lambda x, y: FL.body(G, [(x * o, y)])[0]                       # out from the middle on his own side; side on: ahead of him
    V = lambda x, y: ax * x * o + up * y
    Sh = G['sh' + sd]
    lu, lf = s['uarm'] * k, s['farm'] * k + .72 * r
    near = not G['side'] or sd == G['near']
    w = lambda y: FL._w(G, y)[0 if not G['side'] else 1]

    def by(H, d, part=1., least=.84, like=None):
        """The hand at H, the forearm coming to it along d (part: how much of its length shows)."""
        H, d = np.asarray(H, float), B.unit(np.asarray(d, float))
        far = np.linalg.norm(H - Sh)
        if far > (lu + lf * part) * .998:                              # out of his reach: the hand stops short on the way there
            H = Sh + (H - Sh) * (lu + lf * part) * .998 / far
        E = H - d * lf * part
        n = np.linalg.norm(E - Sh)
        if n > lu or n < (least - .04) * lu:                                      # the elbow is where the upper arm ends, never pulled up into the shoulder: turn the forearm until both reach
            E = Sh + _two(H - Sh, min(lu, max(n, least * lu)), lf * part, like if like is not None else V(.30, -1) if n < (least - .04) * lu else E - Sh)
        return E, H

    def down(a, part=1.):
        """The elbow, the upper arm hanging a degrees out (side on: ahead)."""
        return Sh + (ax * o * math.sin(rad(a)) - up * math.cos(rad(a))) * lu * part
    q = spots(G) if name in ('chin', 'cheek', 'eyes', 'ear', 'mouth', 'crown', 'temple', 'mic') else None
    if name in ('fold_over', 'fold_under'):
        over = name == 'fold_over'
        if G['side']:
            E = down(15 if near else 24, .95)                           # they cross away from us: the forearms are short, and stop in front of the chest
            return E, E + V(.98, .16 if near else .26) * lf * (.62 if near else .25)
        if v == 'back':
            E = down(9, .93)
            return E, E + V(-.75, .30) * lf * .6
        bare = bool(s.get('short'))                                     # bare arms crossed sit lower, the elbows just above the waist, and the hand comes up onto the other arm (real people in short sleeves: references/crossed-arms)
        E = down(-9 if over else -7, (.99 if over else .95) if bare else .90 if over else .86)
        e_ = E if over else E + V(0, -.012 * k)
        d_, n_ = B.unit(V(-1, (.30 if over else .16) if bare else .20 if over else .13)), lf * (1. if over else .93)
        if G.get('turned'):                                             # turned in he is narrower, and the forearms come round towards us: each hand still ends on the other arm, level with its elbow, never out past his side (Sam, 27 Dec: the King in the queue)
            c_ = FL._on(G, .25)[0]
            there = (G['sh' + ('L' if sd == 'R' else 'R')] - c_) @ ax * -o - lu * .86 * math.sin(rad(7))      # the other elbow, out from the middle
            n_ = min(n_, max(.45 * lf, (there * (.94 if over else .62) + (e_ - c_) @ ax * o) / (d_ @ ax * -o)))
        return e_, e_ + d_ * n_
    if name == 'support':                                               # across the belly, under the other elbow
        if G['side']:
            E = down(8, .90)
            return E, E + B.unit(V(1, .16)) * lf * .10
        if v == 'back':
            E = down(8, .95)
            return E, E + V(-.75, .2) * lf * .6
        E = down(-8, .97)
        return E, E + B.unit(V(-1, .10)) * lf * .97
    if q is not None:
        up2 = np.array([0., 1.])
        if G['side']:
            H, d = dict(chin=(q['chin'] + np.array([-.004 * g * k, -.62 * r]), (.30, 1)), mouth=(q['mouth'] + np.array([.2 * r * g, 0]), (.12, 1)), mic=(q['mouth'] + np.array([.050 * k * g, -.095 * k]), (.40, 1)), cheek=(q['cheek'], (.16, 1)), eyes=(q['eyes'] + np.array([.35 * r * g, 0]), (-.10, 1)),
                        temple=(q['eyes'] + np.array([-.045 * k * g, .02 * k]), (-.06, 1)), ear=(q['ear'] + np.array([.012 * k * g, 0]), (-.18, 1)), crown=(q['crown'] + np.array([0, -.02 * k]), (-.45, .8)))[name]
            return by(H, np.array([d[0] * g, d[1]]), .92, .72)
        x = lambda p: q['at'](p * o, 0) - q['at'](0, 0)
        H, d = dict(chin=(q['chin'] + np.array([.10 * r * o, -.55 * r]), (-.40, 1)), mouth=(q['mouth'], (-.42, 1)), mic=(q['mouth'] + np.array([.006 * k * o, -.112 * k]), (-.55, 1)), cheek=(q['cheek'] if o > 0 else q['cheek'] + x(82) * 2, (-.26, 1)), eyes=(q['eyes'] + x(8), (-.62, .8)),
                    temple=(q['eyes'] + x(88) + [0, .01 * k], (-.45, 1)), ear=(q['ear'] if o > 0 else q['ear'] + x(122) * 2, (-.30, 1)), crown=(q['crown'] + x(40) + [0, -.01 * k], (-.70, .6)))[name]
        return by(H, np.array([d[0] * o, d[1]]), .96, *((.68, None) if name in ('chin', 'mic') else (.72, V(1, -.2))))      # up at the face the elbow is out to his side
    if name == 'hip':
        if G['side']:
            H = P(-.012, .035)
            return by(H, V(.86, -.44), .80)
        H = P(w(.045) + .006, .045)
        return by(H, V(-.80, -.55), .96)
    if name == 'lap':                                                   # sat, a hand on the thigh
        H, K = G['hip' + (G['near'] if G['side'] else sd)], G['kn' + (G['near'] if G['side'] else sd)]
        lk = .35 + .65 * s['limb']
        if G['side']:
            th = B.unit(K - H)
            if G['J']['F'].get('floor_sat') == 'floor':                  # cross-legged, side on: a hand on the knee
                return by(H + np.array([(.20 if near else .24) * g, .092 * lk]) * k + [0, r * .8], V(.55, -.80), 1.)
            h = H + (K - H) * (.66 if near else .78) * (.62 if G['J']['F'].get('four') else 1.) + np.array([-th[1], th[0]]) * g * (np.interp(.7, [.5, 1], [.080, .062]) * k * lk * s.get('thighs', 1.) + r * .80)
            return by(h, V(.80, -.62), 1.)
        if v == 'back':                                                 # from behind the forearm goes away from us: the upper arm hangs close, the elbow is beside his waist, and the rest is out of sight in front of him (references/sitting/behind-bench-four-people; it stuck out like hands on hips: 2 Jan)
            E = down(6, .97)
            return E, E + V(-.80, -.08) * lf * .46
        if G['J']['F'].get('floor_sat') == 'floor':                      # cross-legged: a hand on each thigh, short of the knee
            return by(H + (K - H) * (.88 if G.get('turned') and o * G['turned'] > 0 else .62) + [0, .060 * k * lk + r * .3], V(-.10, -1), .86)
        if G['J']['F'].get('four') and G['J']['F']['four'] != sd:          # the other hand lies on the shin that is laid across
            A_ = G['an' + G['J']['F']['four']]
            K_ = G['kn' + G['J']['F']['four']]
            return by(A_ + (K_ - A_) * .30 + [0, .050 * k * lk + r * .2], V(-.12, -1), 1.)
        return by(K + [-.012 * k * o, .046 * k * lk + r * .2], V(-.12, -1), 1.)
    if name == 'on_it':                                                 # on what lies or sits on his lap (blocks_laps)
        import blocks_laps
        h, d = blocks_laps.hand(G, sd)
        return by(h, V(*d), 1.)
    if name == 'armrest':                                               # on the arm of the chair he sits in (blocks_seats.REST; f['seat_kind']): the forearm lies along it and the hand over its end
        import blocks_seats
        E_, H_ = blocks_seats.rest(G, sd, o)
        E_, H_ = E_ + [0, .040 * k * (.35 + .65 * s['limb'])], H_ + [0, r * .62]
        n_ = np.linalg.norm(E_ - Sh)
        if n_ > lu:                                                     # lower than his elbow comes: he leans no further, the elbow stops over it
            E_ = Sh + (E_ - Sh) * lu / n_
        elif G['side'] and n_ < .97 * lu:                               # side on an arm keeps its length: the elbow goes back along the rest
            E_ = E_ - [g * math.sqrt(max(0., (.985 * lu) ** 2 - (Sh - E_)[1] ** 2)) + (E_ - Sh)[0], 0]
        d_ = H_ - E_
        n_ = np.linalg.norm(d_)
        if n_ > lf or G['side']:
            H_ = E_ + d_ * lf / n_
        return E_, H_
    if name == 'clasp':
        H = P(.030 if not G['side'] else w(.0) + .045, -.030)
        return by(H, V(-.62, -.72) if not G['side'] else V(.42, -1), .98)
    if name == 'waist':                                                 # hands together in front of the navel, the elbows bent at his sides: a correspondent talking to us as he walks (Keyboard Karen, 29 Dec)
        if G['side']:
            return by(P(w(.14) + .110, .150), V(1, .06), .80)
        return by(P(.034, .140 + .010 * (sd == 'R')), V(-.90, .10), .74)
    if name == 'offer':                                                 # the same hands opened a little, still at the waist and inside his own width: "these people"
        if G['side']:
            return by(P(w(.14) + .165, .165), V(1, .12), .86)
        return by(P(.128, .160), V(-.40, .30), .46)
    if name == 'behind':
        if G['side']:
            return by(P(-(FL._w(G, .02)[2] + .02), .015), V(-.42, -1), .95)
        return by(P(.045, .01), V(-.72, -.6), .92)
    if name == 'hold':                                                  # something held up in front of the chest
        if G['side']:
            return by(P(w(.22) + .165, .245), V(1, .30), .98)
        return by(P(.095 * s['wide'] ** .5, .250), V(-.62, .62), .90)
    if name == 'chest':                                                 # flat on his own chest, over the heart
        if G['side']:
            return by(P(w(.22) + .02, .215), V(.55, .60), .85)
        return by(P(-.045, .300), V(-.84, .46), .90)
    if name == 'read':                                                  # a little lower, to look down at
        if G['side']:
            return by(P(w(.20) + .185, .215), V(1, .16), 1.)
        return by(P(.055, .205), V(-.80, .42), .92)
    if name == 'out':                                                   # held out to somebody
        if G['side']:
            return Sh + _two(V(.88, -.22) * (lu + lf), lu, lf, V(.2, -1)), Sh + V(.88, -.22) * (lu + lf)
        return by(P(FL._joint(s) + .185, .265), V(.88, .30), .66)      # the elbow at his side, the forearm coming out and a little at us
    if name == 'shrug':
        if G['side']:
            return by(P(w(.2) + .16, .26), V(1, .35), .95)
        return by(P(FL._joint(s) + .22, .285), V(.80, .50), .76)
    if name == 'carry':                                                 # an arm hanging with a weight in the hand
        H = Sh + (V(.13 if not G['side'] else .05, -1)) * (lu + lf) * .985
        return Sh + (H - Sh) * lu / (lu + lf) + ax * o * .006 * k * (1 if not G['side'] else -1), H
    if name == 'raise':
        if G['side']:
            return by(Sh + V(.34, .30) * k * 1.0, V(.20, 1), 1.)
        return by(P(FL._joint(s) + .15, .60), V(.12, 1), 1.)
    if name in ('desk', 'wheel', 'keys'):
        t = G['J']['F'].get('at', {}).get(name)                         # set in the room by blocks_seats: (height, how far ahead of the hips, how far apart), metres
        h, z, x = t if t else (.72, .40, .13)
        y = h - (0. if G['side'] else FL.TIP) * z + r * .80
        if G['side']:
            H = np.array([G['J']['P'][0] + g * z, y])
            return by(H, V(1, -.12), 1.)
        H = np.array([G['J']['P'][0] + o * x, y])
        return by(H, V(-.55, -.22) if name != 'wheel' else V(-.42, .55), .82)
    if name == 'open':                                                  # both hands opened in front of him, level with the chest, inside his own width: "there it is"
        if G['side']:
            return by(P(w(.2) + .22, .27), V(1, .42), .95)
        return by(P(FL._joint(s) + .135, .315), V(.34, .94), .55)      # the elbows at his sides, the forearms coming at us
    if name == 'aside':                                                 # the whole arm held out over the floor, the palm down (the Speaker's "Order", a sweep of the hand at the other side)
        if G['side']:
            return by(Sh + V(.52, -.16) * k, V(1, -.06), 1.)
        return by(P(FL._joint(s) + .36, .235), V(.96, -.05), .92)
    if name == 'dangle':                                                # held straight out at arm's length, level with the shoulder, something hanging from the fist (Karen's dead cat, 29 Dec)
        if G['side']:
            return Sh + V(1, -.02) * lu, Sh + V(1, -.02) * (lu + lf) * .985
        H = Sh + V(.985, .06) * (lu + lf) * .97
        return Sh + (H - Sh) * lu / (lu + lf) - [0, .010 * k], H
    if name == 'upheld':                                                # hands thrown up at either side, the elbows bent and low, the fists level with the chin: "for heaven's sake!" (Karen, 29 Dec)
        if G['side']:
            return by(P(w(.2) + .24, .42), V(.55, 1), .95)
        return by(P(FL._joint(s) + .175, .455), V(.30, .95), .97)
    if name == 'put':                                                   # at a point of the picture (metres from between his feet), given by whoever built the place he stands in: F['put'] = {'R': (x, y)}
        t = (G['J']['F'].get('put') or {}).get(sd)                        # not said: on a table at his belt, in front of him
        H = (P(.15 if not G['side'] else w(.1) + .20, .06) if t is None else np.asarray(t, float)) + [0, r * .85]
        return by(H, V(.35, -1) if G['side'] else V(-.08, -1), 1.)
    if name == 'pocket':                                                # in his trouser pocket: the elbow a little out, the hand gone inside (it is not drawn)
        if G['side']:
            return by(P(.030, -.030), V(.16, -1), 1., .90)
        return by(P(w(-.02) * .80, -.040), V(-.24, -1), .97)
    if name == 'accuse':                                                # "you!": pointing at us (references/hands): the elbow low, the hand up in front of the shoulder, nearer us and so bigger; finger() draws it
        a = float(G['J']['F'].get('accuse', 1.))                         # 0 to 1: a jab of it, by the film
        if G['side']:
            return by(Sh + V(.50, .02 + .04 * a) * k, V(1, .06), 1.)
        return by(P(.158, .355 + .025 * a), V(-.46, .88), .52, .74)
    if name == 'rest_on':                                               # his hand lying on a thing beside him (a chair back): the upper arm hangs by his side, the forearm goes out to it. F['rest_on'] = {'R': (x, y)}
        H = np.asarray((G['J']['F'].get('rest_on') or {}).get(sd, P(.38, .10)), float) - [0, r * .30]      # it sinks a little onto it, never balanced on top
        E = down(7)
        n = np.linalg.norm(H - E)
        if not .62 * lf <= n <= lf:                                       # too near or too far for that: the upper arm swings just as much as it must
            E = min((down(q) for q in range(0, 60, 2)), key=lambda e: abs(np.linalg.norm(H - e) - float(np.clip(n, .62 * lf, lf))) + .002 * abs(np.linalg.norm(e - down(7))))
            if not G['side'] and math.degrees(math.acos(float(np.clip((Sh - E)[1] / (np.linalg.norm(Sh - E) + 1e-9), -1, 1)))) > 20:      # no elbow winged out to use up the arm's length: he reaches towards us, so the arm is nearly straight and looks shorter (Sam, 28 Dec: "that pose you are addicted to again but no human ever uses")
                E = Sh + (H - Sh) * lu / (lu + lf) + V(.030, 0) * G['k']
        return E, H
    if name == 'point':                                                 # the whole arm out, the finger at a thing beside him (side on: ahead); F['point'] = {'R': (x, y)} says where, metres from between his feet
        to = (G['J']['F'].get('point_to') or {}).get(sd)                  # (a plan's `points:`) the fingertip ON a place of the picture, the elbow bent by how near it is
        if to is not None:
            d = B.unit(np.asarray(to, float) - Sh) * .4 + np.array([.6 * np.sign(to[0] - Sh[0]), 0])
            H = np.asarray(to, float) - B.unit(d) * r * 2.3 - [0, r * .6]
            H = Sh + (H - Sh) * min(1., (lu + lf) * .98 / np.linalg.norm(H - Sh))
            return Sh + _two(H - Sh, lu, lf, V(.15, -1)), H
        t = (G['J']['F'].get('point') or {}).get(sd)
        d = V(.94, -.34) if t is None else np.asarray(t, float) - Sh
        d = B.unit(d)
        return by(Sh + d * (lu + lf) * .95, d, 1.)
    if name == 'wave':                                                  # an arm up over the head with something in the hand
        w = float(G['J']['F'].get('wave', 0.))
        H = P(FL._joint(s) + .12 + .10 * w, .70 - .03 * abs(w)) if not G['side'] else Sh + V(.10 + .10 * w, .52) * k
        H = Sh + (H - Sh) * min(1., (lu + lf) * .98 / np.linalg.norm(H - Sh))
        return Sh + _two(H - Sh, lu, lf, V(1, 0)), H                      # the elbow always bends outwards (side on: ahead), whichever way the hand sways
    raise KeyError(f'no such place for a hand: {name}')


def _two(d, l1, l2, like):
    """The elbow of an arm reaching d, on the side `like` is."""
    n = float(np.clip(np.linalg.norm(d), abs(l1 - l2) * 1.001 + 1e-6, (l1 + l2) * .9995))
    u = B.unit(d)
    x = (l1 * l1 - l2 * l2 + n * n) / (2 * n)
    p = np.array([-u[1], u[0]])
    return u * x + p * (1 if p @ like >= 0 else -1) * math.sqrt(max(0., l1 * l1 - x * x))


STATES = ('hang', 'rest_on', 'fold_over', 'fold_under', 'support', 'chin', 'cheek', 'mouth', 'mic', 'eyes', 'temple', 'ear', 'crown', 'hip', 'lap', 'on_it', 'armrest', 'clasp', 'waist', 'offer', 'upheld', 'behind', 'hold', 'read', 'out', 'shrug', 'carry', 'raise', 'desk', 'wheel', 'keys', 'put', 'wave', 'aside', 'dangle', 'open', 'chest', 'pocket', 'accuse', 'point')
BOTH = dict(folded=dict(R='fold_over', L='fold_under'), hips=dict(L='hip', R='hip'), thinking=dict(R='chin', L='support'), lap=dict(L='lap', R='lap'), armrests=dict(L='armrest', R='armrest'), clasped=dict(L='clasp', R='clasp'), waist=dict(L='waist', R='waist'), offer=dict(L='offer', R='offer'), behind=dict(L='behind', R='behind'), desk=dict(L='desk', R='desk'),
            wheel=dict(L='wheel', R='wheel'), keys=dict(L='keys', R='keys'), shrug=dict(L='shrug', R='shrug'), shock=dict(L='cheek', R='cheek'), read=dict(L='read', R='read'), facepalm=dict(R='eyes'))


def named(a):
    """'folded' or {'R': 'chin'} or {'R': [('hang', .4), ('chin', .6)]} -> {'R': [(name, weight), ..]}."""
    a = BOTH[a] if isinstance(a, str) else a
    return {sd: [(q, 1.)] if isinstance(q, str) else q for sd, q in (a or {}).items()}


def lay(G, arms):
    """Put the arms of drawing G where they are named. Says who is drawn over whom (G['first'], 'z'), and which hand is tucked away."""
    k, s = G['k'], G['s']
    r = B.hand_r(s) * k
    for sd, q in named(arms).items():
        w = sum(a for _, a in q) or 1.
        E0, H0 = G['el' + sd].copy(), G['hand' + sd].copy()
        E, H, near = np.zeros(2), np.zeros(2), []
        for name, a in q:
            e, h = (E0, H0) if name == 'hang' else _st(G, sd, name)
            E, H = E + e * a / w, H + h * a / w
            near.append((a / w, name))
        if len(q) > 1:                                              # on its way: the arm keeps its length and the hand swings out round the body, not through it
            Sh = G['sh' + sd]
            l1 = sum(a * np.linalg.norm((E0 if n == 'hang' else _st(G, sd, n)[0]) - Sh) for n, a in q) / w
            l2 = sum(a * np.linalg.norm(np.subtract(*((H0, E0) if n == 'hang' else _st(G, sd, n)[::-1]))) for n, a in q) / w
            if G['J']['F'].get('glide') == 'ahead':                  # the forearms come up towards us, so they look shorter on the way: elbow and hand each go straight
                pass
            elif G['J']['F'].get('glide'):                             # shoulder and elbow each turn evenly from one place to the next, by way of straight down and a straight elbow: neither hand nor elbow can swap sides in one picture
                P = [((E0, H0) if n == 'hang' else _st(G, sd, n)[:2], a / w) for n, a in q]
                t1 = sum(a * math.atan2(e[0] - Sh[0], Sh[1] - e[1]) for (e, h), a in P)
                t2 = t1 + sum(a * ((math.atan2(h[0] - e[0], e[1] - h[1]) - math.atan2(e[0] - Sh[0], Sh[1] - e[1]) + math.pi) % (2 * math.pi) - math.pi) for (e, h), a in P)      # the elbow's own bend, not the forearm's heading: overhead a heading passes straight up
                E = Sh + l1 * np.array([math.sin(t1), -math.cos(t1)])
                H = E + l2 * np.array([math.sin(t2), -math.cos(t2)])
            else:
                E = Sh + B.unit(E - Sh) * l1
                H = E + B.unit(H - E) * l2
        if not G['side']:                                               # an arm lifted away from the body takes the shoulder up a little with it: the sleeve then runs on from the collar's slope instead of poking out under it
            c_, ax_, up_ = FL._on(G, B.SHY)
            out_ = ax_ * (1 if (G['sh' + sd] - c_) @ ax_ > 0 else -1)
            u_ = B.unit(E - G['sh' + sd])
            G['sh' + sd] = G['sh' + sd] + up_ * .026 * k * float(np.clip((u_ @ up_ + .70) / .55, 0, 1) * np.clip(u_ @ out_ / .4, 0, 1))
        G['el' + sd], G['hand' + sd], G['wr' + sd] = E, H, H - B.unit(H - E) * r * .72
        G['lap' + sd] = np.zeros(2)
        a, top = max(near)
        G.setdefault('arm', {})[sd] = top
        if top in ('fold_under', 'support'):
            G['first'] = sd
        if top == 'behind':
            G['z' + sd] = -.4 if G['view'] == 'front' else .3
        elif top != 'hang':
            G['z' + sd] = .3 if G['view'] == 'front' or G['side'] or top in ('hip', 'carry', 'raise') else -.4
        if top == 'fold_under' and a > .8 and G['view'] == 'front' or top == 'pocket' and a > .8:
            G.setdefault('tucked', set()).add(sd)
        if G['side'] and top in ('fold_under', 'support') and sd != G['near']:
            G.setdefault('tucked', set()).add(sd)
        if top == 'lap' and a > .5 and G['view'] == 'back':             # in front of him, out of sight
            G.setdefault('tucked', set()).add(sd)
        if G['side'] and a > .8 and top in ('fold_under', 'support') and sd != G['near']:      # the far hand comes round and lies on the near arm
            G['round'] = sd


def go(who, F, keys, over=.5):
    """The arms of a whole move. keys: [(seconds, arms)] as named(); each change is eased over `over` seconds and ends at its time. F: the frames (24 a second)."""
    K = [(t, named(a)) for t, a in keys]
    for i, f in enumerate(F):
        t = i / M.FPS
        out = {}
        for sd in 'LR':
            get = lambda a: a.get(sd, [('hang', 1.)])
            now = get(K[0][1])
            for (ta, a), (tb, b) in zip(K, K[1:]):
                d = min(over, tb - ta)
                u = float(M.smooth(np.clip((t - tb + d) / d, 0, 1)))
                if u > 0:
                    now = get(b) if u >= 1 else [(n, w * (1 - u)) for n, w in now] + [(n, w * u) for n, w in get(b)]
            out[sd] = now
        f['arms'] = out
    return F


# ------------------------------------------------------------------------------------------------ things in a hand (laid over the circle)
def _fist(S, G, sd, how, *a, **k):
    """The hand round it; nothing when it stands where it was put down (how['free'], physical.py)."""
    if not how.get('free'):
        S.shape(*a, **k)


def _prop(S, G, sd, how):
    """(at: dots of the prop's own plane into the picture, which way it is held). Upright in the picture unless told: tilt (degrees, top towards where he faces)."""
    k = max(G['k'], .80) * how.get('scale', 1.)                         # a child holds a real-sized mug, not a toy one
    h, a = G['hand' + sd], rad(how.get('tilt', 0.)) * (G['face'] if G['side'] else 1)
    X, Y = np.array([math.cos(a), -math.sin(a)]), np.array([math.sin(a), math.cos(a)])
    c, ax, _ = FL._on(G, .25)
    o = G['face'] if G['side'] else (1. if (G['sh' + sd] - c) @ ax > 0 else -1.)
    return (lambda p: h + (np.asarray(p, float) @ np.stack([X, Y])) * k), o, k


def _box(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def _over_hand(S, G, sd, m=None, cut=None):
    """A bit of the circle hand in front of what it holds (its thumb side)."""
    r = B.hand_r(G['s']) * G['k']
    h = G['hand' + sd]
    return S.disc(h, r)


def mug(S, G, sd, how):
    at, o, k = _prop(S, G, sd, how)
    c = how.get('col', (222, 226, 224))
    q = -o                                                              # the handle in the fist, the mug on the inside
    if G['side']:
        q = G['face']
    x = .052 * q
    t = np.linspace(-1.35, 1.35, 15)
    ring = lambda r_: [(x - q * .036 - q * r_ * math.cos(a) * .9, .012 + r_ * math.sin(a)) for a in t]
    S.shape(S.poly(at(ring(.030) + ring(.018)[::-1])), c, .9)
    S.shape(S.poly(at(_box(x - .038, x + .038, -.036, .060))), c, soft=.9 * S.ss)
    S.shape(S.poly(at([(x + .038 * math.cos(a), .060 + .008 * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 25)[:-1]])), dk(c, .55), .8)


def bailer(S, G, sd, how):
    """A big plastic bottle cut in half to bail with: its open top, the ribs round it, a little water left in the bottom."""
    at, o, k = _prop(S, G, sd, how)
    c = how.get('col', (196, 212, 214))
    S.shape(S.poly(at([(-.046, -.075), (.046, -.075), (.0525, -.055), (.0525, .085), (-.0525, .085), (-.0525, -.055)])), c, soft=.8 * S.ss)
    S.shape(S.poly(at([(-.0525, -.055), (-.046, -.075), (.046, -.075), (.0525, -.055), (.0525, -.02), (-.0525, -.02)])), dk(c, .74), .8)
    S.shape(S.poly(at([(.0525 * math.cos(a), .085 + .009 * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 25)[:-1]])), dk(c, .55), .8)
    _fist(S, G, sd, how, S.disc(G['hand' + sd] + np.array([0, -.004 * k]), B.hand_r(G['s']) * G['k'] * .98) & S.poly(at(_box(-.2 * (o > 0) - .0 * (o < 0), .2 * (o < 0), -.2, .2))), _skin(G), .9)


def pint(S, G, sd, how):
    at, o, k = _prop(S, G, sd, how)
    c = how.get('col', (206, 142, 44))
    S.shape(S.poly(at([(-.032, -.075), (.032, -.075), (.044, .085), (-.044, .085)])), c, soft=.8 * S.ss)
    S.shape(S.poly(at([(-.0405, .055), (.0405, .055), (.044, .085), (-.044, .085)])), (244, 238, 220), .8)
    _fist(S, G, sd, how, S.disc(G['hand' + sd] + np.array([0, -.004 * k]), B.hand_r(G['s']) * G['k'] * .98) & S.poly(at(_box(-.2 * (o > 0) - .0 * (o < 0), .2 * (o < 0), -.2, .2))), _skin(G), .9)


def _skin(G):
    return B.face_of(G['s']).P['col']['skin']


ACCUSE = 1                                                       # how 'accuse' is drawn: 1 straight out at us (Sam's own choice, 25 Dec), 3 the finger aimed off to one side of us. Not for use: 2, the finger straight up (rude beside an angry face)


def point_hand(S, H, d, R, sk, up=None):
    """A hand that points, seen from its side: our circle, one slim finger running straight on along d from the TOP edge of the hand, and the other fingers curled under it (three short lines). So do
    Gravity Falls, Bob's Burgers, Family Guy and Rick and Morty (references/hands); it was one fat round-ended finger on the middle of a bare ball. up: which side the finger is on."""
    d = B.unit(np.asarray(d, float))
    n = np.array([-d[1], d[0]])
    n = n if n @ (np.array([0, 1.]) if up is None else up) >= 0 else -n
    at = lambda p: H + (np.asarray(p, float) @ np.stack([d, n])) * R      # noqa: E731  x ahead, y towards the finger's side, in hands
    fin = FL._curve([(-.10, .985), (.60, .955), (1.40, .915), (2.00, .880), (2.00, .880), (2.25, .835), (2.34, .690), (2.25, .535), (2.00, .480), (2.00, .480), (1.45, .455), (.92, .420), (.92, .430), (.40, .30), (-.10, .40), (-.10, .40)])
    m = S.disc(H, R) | S.poly(at(fin))
    S.shape(m, sk, soft=1.0 * S.ss)
    q, u = np.array([(.93, .425), (.70, .40), (.50, .33)]), np.linspace(0, 1, 12)[:, None]      # its underside runs a little way into the hand, so it grows out of it. Nothing else: no curled fingers, no thumb
    S.line(at((1 - u) ** 2 * q[0] + 2 * u * (1 - u) * q[1] + u * u * q[2]), .8)                    # (Sam, 25 Dec: "I only want to see the pointing finger")


TIP_AT, TIP_R = (.16, .62), .46                                   # the fingertip coming at us: where on the hand (towards his middle, up) and how big, in hands


def point_at_us(S, H, R, sk, o):
    """The hand pointing straight out of the picture: our circle, and one finger seen end on, a second circle in front of it (Sam, 25 Dec: "Single finger as a circle pointing towards camera").
    Nothing else on it. It breaks the hand's top edge, so it stands in front of it: wholly inside, it was a ring on a ball. o: which way his middle is."""
    S.shape(S.disc(H, R), sk)
    S.shape(S.disc(H + np.array([TIP_AT[0] * o, TIP_AT[1]]) * R, TIP_R * R), sk)


def finger(S, G, sd):
    """The pointing hand. 'accuse' front on: at us, bigger as it is nearer; anywhere else straight along the arm."""
    s, k, H, E = G['s'], G['k'], G['hand' + sd], G['el' + sd]
    sk, R = _skin(G), B.hand_r(s) * k
    d = B.unit(H - E)
    how = G['J']['F'].get('accuse_as', ACCUSE)
    if G['view'] == 'front' and G['arm'].get(sd) == 'accuse':
        o = 1. if H[0] < G['sp'][:, 0].mean() else -1.                      # towards his middle
        lk, R = .3 + .7 * s['limb'], R * 1.30
        W_ = H - d * R * .92
        coat = s['robe'] if s['wear'] == 'robe' else s.get('sleeve', s['top'])
        if not s.get('short') and s['wear'] != 'armour':                    # the sleeve comes at us: wider at the cuff than at the elbow
            q = np.linspace(E, W_ - d * .020 * k, 14)
            r_ = np.linspace(.0500 if s['wear'] != 'robe' else .0555, .066, 14) * k * lk
            u_ = G['sh' + sd] - E
            S.shape(S.tube(q, r_, start=True), coat, hide=S.tube(np.linspace(E, E + u_ * .45, 8), np.linspace(.0500, .0535, 8) * k * lk * 1.03, start=False) | S.disc(E - u_ * .02, .044 * k * lk))      # one piece round the elbow; no line across the upper arm it grows from
            if s['wear'] == 'two_piece' or s.get('uni', {}).get('under') in ('footman', 'shirt'):
                S.shape(S.tube([W_ - d * .024 * k, W_ + d * .006 * k], np.array([.056, .054]) * k * lk, start=False), s.get('shirt', (244, 244, 240)), .9)
        if how == 1:
            point_at_us(S, H, R, sk, o)
        else:
            point_hand(S, H, B.unit(np.array([-.93 * o, .20])) if how == 3 else B.unit(np.array([.55 * o, .83])), R, sk, up=np.array([0, 1.]))
        return
    point_hand(S, H, d, R, sk, up=np.array([0, 1.]) if abs(d[0]) > .3 else np.array([1. if d[1] < 0 else -1., 0]) * (G['face'] if G['side'] else np.sign(d[0]) or 1.))
    if (s['wear'] == 'two_piece' or s['wear'] == 'robe') and not s.get('short') and not (s.get('uni') and s['uni'].get('under') not in ('footman', 'shirt')):      # the cuff shows between hand and sleeve
        lk = .3 + .7 * s['limb']
        S.shape(S.tube([G['wr' + sd] - d * .010 * k, G['wr' + sd] + d * .014 * k], np.array([.038, .037]) * k * (.4 + .6 * lk), start=False), s.get('shirt', (244, 244, 240)) if s['wear'] == 'two_piece' or s.get('uni') else s['top'], .85)


FL.FINGER = finger


def phone(S, G, sd, how):
    """At an ear it stands along the cheek; anywhere else its back is to us (front on) or it is seen edge on."""
    how = dict(how)
    ear = G.get('arm', {}).get(sd) == 'ear'
    how.setdefault('tilt', (12 if G['side'] else -10 * (1 if G['hand' + sd][0] > G['sp'][:, 0].mean() else -1)) if ear else 0)
    at, o, k = _prop(S, G, sd, how)
    w, h, y = (.036, .074, .0) if (not G['side'] or ear) else (.007, .074, .030)
    y = .046 if not ear else .030
    S.shape(S.poly(at(_box(-w, w, y - h, y + h))), how.get('col', (44, 46, 54)), soft=1.5 * S.ss)
    if w > .02 and not ear and G['view'] == 'back':
        S.shape(S.poly(at(_box(-w + .005, w - .005, y - h + .008, y + h - .008))), (170, 200, 214), .7)
    elif w > .02:
        S.shape(S.poly(at(_box(.010, .026, y + h - .028, y + h - .010))), (84, 88, 98), .6)
    _fist(S, G, sd, how, S.disc(G['hand' + sd], B.hand_r(G['s']) * G['k']), _skin(G))      # the fist round its lower half


def _sheet(S, G, sd, how, w, h, col, lines=True, board=None):
    at, o, k = _prop(S, G, sd, how)
    both = G.get('arm', {}).get('L') == G.get('arm', {}).get('R') == 'read' or how.get('two')      # two: held in both hands also on its way (a page put down)
    if G['side']:                                                       # edge on, tipped back towards the eyes
        p = np.array([(-.004, -.05), (.004, -.05), (.004, h * 2 - .05), (-.004, h * 2 - .05)])
        g, a = G['face'], rad(28)
        if how.get('open'):                                             # a page turned a little to us, so that it reads as a page (edge on, a crowd's papers read as sticks)
            if sd != G['near']:
                return None
            p, a = np.array([(-.030, -.045), (.052, -.070), (.052, h * 2 - .090), (-.030, h * 2 - .065)]), rad(34)
        p = np.stack([p[:, 0] * math.cos(a) + p[:, 1] * math.sin(a), p[:, 1] * math.cos(a) - p[:, 0] * math.sin(a)], 1) * [g, 1]
        S.shape(S.poly(at(p)), board or col, .9, soft=.6 * S.ss)
        _fist(S, G, sd, how, S.disc(G['hand' + sd], B.hand_r(G['s']) * G['k']) & S.poly(at([(0, -.2), (-g * .2, -.2), (-g * .2, .2), (g * .06, .2)])), _skin(G), .9)
        return None
    if both:
        c = (G['handL'] + G['handR']) / 2
        at0 = at
        d = c - G['hand' + sd]
        at = lambda p: at0(p) + d
    y0 = -.030
    if board:
        S.shape(S.poly(at(_box(-w - .010, w + .010, y0 - .012, y0 + 2 * h + .016))), board, soft=1. * S.ss)
    m = S.poly(at(_box(-w, w, y0, y0 + 2 * h)))
    S.shape(m, col, .9, soft=.7 * S.ss)
    if G['view'] == 'front':
        return at                                                       # we see its back
    if lines:
        for i, y in enumerate(np.linspace(y0 + 2 * h - .03, y0 + .03, 7)):
            S.line(at([(-w + .015, y), (w - .015 - .03 * (i % 3 == 2), y)]), .6, (120, 122, 126))
    return at


def paper(S, G, sd, how):
    if (G.get('arm', {}).get('L') == G.get('arm', {}).get('R') == 'read' or how.get('two')) and sd == 'L' and not G['side']:
        return                                                          # held in both hands: drawn once, with the second
    _sheet(S, G, sd, how, .082, .115, how.get('col', (244, 241, 232)))
    _thumbs(S, G, sd, how.get('two'))


def _thumbs(S, G, sd, both=False):
    if G['side']:
        return
    two = both or G.get('arm', {}).get('L') == G.get('arm', {}).get('R') == 'read'
    r = B.hand_r(G['s']) * G['k']
    for q in 'LR' if two else sd:
        S.shape(S.disc(G['hand' + q], r), _skin(G))


def book(S, G, sd, how):
    if G.get('arm', {}).get('L') == G.get('arm', {}).get('R') == 'read' and sd == 'L' and not G['side']:
        return
    c = how.get('col', (124, 48, 52))
    at = _sheet(S, G, sd, how, .118, .085, c, lines=False)
    if at is not None:
        S.line(at([(0, -.030), (0, .140)]), .9)
    _thumbs(S, G, sd)


def clipboard(S, G, sd, how):
    at = _sheet(S, G, sd, how, .084, .118, (240, 238, 230), board=(132, 92, 58), lines=True)
    if at is not None:
        if G['view'] == 'front':
            S.shape(S.poly(at(_box(-.094, .094, -.042, .222))), (132, 92, 58), soft=1. * S.ss)
        S.shape(S.poly(at(_box(-.030, .030, .205, .232))), (150, 154, 160), .9)
    _thumbs(S, G, sd)


def mic(S, G, sd, how):
    how = dict(how)
    how.setdefault('tilt', -14 if G['side'] else 0)
    at, o, k = _prop(S, G, sd, how)
    S.shape(S.poly(at([(-.013, -.075), (.013, -.075), (.019, .062), (-.019, .062)])), (46, 48, 54), soft=.8 * S.ss)
    S.shape(S.disc(at([(0, .082)])[0], .029 * k), how.get('col', (120, 124, 130)))
    r = B.hand_r(G['s']) * G['k']
    _fist(S, G, sd, how, S.disc(G['hand' + sd], r) & S.poly(at(_box(-.2, .2, -.2, .030))), _skin(G), .9)


def pen(S, G, sd, how):
    how = dict(how)
    how.setdefault('tilt', -32 * (1 if G['side'] else np.sign(G['hand' + sd][0] - G['sp'][:, 0].mean()) or 1))
    at, o, k = _prop(S, G, sd, how)
    S.shape(S.poly(at([(-.0055, -.040), (0, -.062), (.0055, -.040), (.0055, .085), (-.0055, .085)])), how.get('col', (40, 62, 120)), .8, soft=.6 * S.ss)


def bag(S, G, sd, how):
    """A carrier bag or briefcase hanging from the fist by its handle."""
    at, o, k = _prop(S, G, sd, how)
    c = how.get('col', (120, 74, 46))
    w, h = (.175, .125) if G['side'] else (.055, .125)
    if how.get('shop'):
        w, h, c = (.130, .165, how.get('col', (232, 228, 214))) if G['side'] else (.105, .165, how.get('col', (232, 228, 214)))
    t = np.linspace(0, np.pi, 17)
    hw = min(.055, w * .7)
    arc = lambda q: [(hw * q * math.cos(a), -.062 + .062 * q * math.sin(a)) for a in t]
    S.shape(S.poly(at(arc(1.) + [(x, y) for x, y in arc(.74)][::-1])), dk(c, .8), .9, soft=.8 * S.ss)
    S.shape(S.poly(at(_box(-w, w, -.062 - 2 * h, -.060))), c, soft=2. * S.ss)
    if not how.get('shop'):
        S.line(at([(-w, -.062 - h * .62), (w, -.062 - h * .62)]), .8)
        S.shape(S.poly(at(_box(-.014, .014, -.080 - h * .62, -.044 - h * .62))), (196, 164, 90), .8)
    r = B.hand_r(G['s']) * G['k']
    _fist(S, G, sd, how, S.disc(G['hand' + sd], r), _skin(G))


FL.HELD.update(bailer=bailer, mug=mug, pint=pint, phone=phone, paper=paper, book=book, clipboard=clipboard, mic=mic, pen=pen, bag=bag)
import cards                      # noqa: E402  rare cards, bare and in their cases, and the card binder (Sam, 26 Dec)
FL.HELD.update(cards.HELD)
FL.CHEST_WIDE.update(cards.HELD)
