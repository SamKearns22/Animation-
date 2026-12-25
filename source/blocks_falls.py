"""MAP  blocks_falls: how the flat people fall, worked out from weight (job R24; Sam, 24 Dec: "Weight looked better to me"). Flat drawings from the side, any build, nothing stretched.

In a plan: `A does: trip from TIME`. Words after the fall, in any order (commas or `and`): `bounce` (a small bounce instead of dead still), `gets up`, `loses glasses`, `drops mug` (any thing blocks_flat can hold), `quiet` (no thud).
  FALLS ........................ slip, rug_pull, face_plant (stiff as a plank, on to the face), fall_back (the same, on to the back), trip, shoved (from in front), shoved_on (from behind), faint, off_chair, down_steps
  fall(words, who) ............. dict(F=the frames, 24 a second; behind, front; hits=[(second, how hard 0 to 1)]: the thuds; down=the second he is down). blocks_acts.ACTS knows every one
  run(...) ..................... the weight: twelve stiff sticks with a body's real shares and thicknesses, joints that bend one way, muscles as springs pulling to a pose; the floor, steps or a chair do the rest
  parts(G) ..................... how far each part of someone lying is off the floor; _rest lays every one of them on it
  faults(d, who) ............... what is wrong with a landing, in words ([]: nothing): not down, floating, sunk, an arm over the face, still moving

Every fall is tried a few ways for that build and the one that lands best is kept (blocks_falls.npz, so a film works nothing out twice). After the landing he goes slack (limp, _slacken) and lies dead still, unless told.
    python3 source/blocks_falls.py sheet OUT.jpg [WHO,WHO] [FALL,FALL]      rows of pictures; `make WHO,WHO` works out and keeps
"""
import hashlib
import math
import os
import re
import sys

import numpy as np

import blocks_acts as AC
import blocks_body as B
import blocks_flat as FL

FPS, SUB = 24, 32
HERE = os.path.dirname(os.path.abspath(__file__))
STORE = os.path.join(HERE, 'blocks_falls.npz')
VERSION = 19                                              # another number: every kept fall is worked out again
SHARE = dict(pelvis=.26, chest=.26, head=.08, uarm=.028, farm=.022, thigh=.10, shin=.045, foot=.015)
UP = {'pelvis', 'chest', 'head'}
KIDS = [('pelvis', 'chest'), ('chest', 'head')] + [(a, b) for sd in 'LR' for a, b in (('chest', 'uarm' + sd), ('uarm' + sd, 'farm' + sd), ('pelvis', 'thigh' + sd), ('thigh' + sd, 'shin' + sd), ('shin' + sd, 'foot' + sd))]
# how far a joint can go, degrees: the child's lean less its parent's (lean: ahead is +; a limb's is from hanging straight down)
LIMIT = dict(chest=(-22, 55), head=(-40, 45), uarm=(-60, 185), farm=(2, 145), thigh=(-18, 125), shin=(-140, -2), foot=(-45, 25))
REST = dict(chest=2, head=0, uarm=10, farm=20, thigh=2, shin=-6, foot=0)
POWER = dict(chest=260, head=40, uarm=36, farm=16, thigh=240, shin=120, foot=22)
SLACK = dict(chest=(.10, .10), head=(.10, .06), uarm=(.40, .07), farm=(.35, .06), thigh=(.03, .045), shin=(.05, .04), foot=(.1, .05))      # how he is once slack: spring, and how it is slowed
LIMP_BACK = dict(chest=0, head=0, uarmL=28, uarmR=14, farmL=26, farmR=16, thighL=24, thighR=8, shinL=-40, shinR=-10, foot=-8)
LIMP_FRONT = dict(chest=2, head=-6, uarmL=120, uarmR=30, farmL=40, farmR=18, thigh=4, shin=-8, foot=20)


def base(n):
    return n.rstrip('LR')


def dims(who):
    q = AC.Q(who)
    s, k = q.s, q.k
    L = dict(pelvis=q.sh * .42, chest=q.sh * .58, head=.25 * k, uarm=s['uarm'] * k, farm=s['farm'] * k, thigh=q.T, shin=q.S, foot=q.ball)
    r = dict(pelvis=(q.fr + q.bk) / 2, chest=(q.fr + q.bk) / 2 * .92, head=.135 * k, uarm=.05 * k, farm=q.r * .95, thigh=.075 * k * (1 + .3 * q.belly), shin=q.kn * .95, foot=.03 * k)
    return q, L, r


def weight(q):
    return 78. * q.k ** 2.4 * (1 + .30 * q.belly)


def start(who, F, i):
    """The leans and speeds of every stick at frame i (facing +z): (leans, hips, turning, going)."""
    def lean(f):
        J, R = B.joints(who, f), f['R']
        a = {n: math.atan2(R[B.B[n]][2, 1], R[B.B[n]][1, 1]) for n in ('pelvis', 'chest', 'head')}
        for sd in 'LR':
            for n, p, c in (('uarm', 'sh', 'el'), ('farm', 'el', 'wr'), ('thigh', 'hip', 'kn'), ('shin', 'kn', 'an')):
                d = J[c + sd] - J[p + sd]
                a[n + sd] = math.atan2(d[2], -d[1])
            a['foot' + sd] = math.atan2(R[B.B['foot' + sd]][1, 2], R[B.B['foot' + sd]][2, 2])
        for p, c in KIDS:                                 # an arm turned towards us can look bent the wrong way: kept inside what a joint can do
            o = a[p] * (1 if (p in UP) == (c in UP) else -1)
            lo, hi = np.radians(LIMIT[base(c)])
            a[c] = o + min(max((a[c] - o + math.pi) % (2 * math.pi) - math.pi, lo + .02), hi - .02)
        return a, J['P'][[2, 1]]
    a0, p0 = lean(F[max(0, i - 1)])
    a1, p1 = lean(F[i])
    return a1, p1, {n: ((a1[n] - a0[n] + math.pi) % (2 * math.pi) - math.pi) * FPS for n in a1}, (p1 - p0) * FPS


def run(who, S, plan, seconds=2.6, things=(), push=(), slick=(), pin=(), grip=.75, spring=.06, chair=None, loose=(), calm=None, limp=None, armed=.3):
    """(keys, hits, extras). plan [(t, {joint: degrees}, strength)]; push [(t0, t1, stick, (forward, up) newtons for a 78 kg body)]; slick, pin [(t0, t1, 'L' or 'R')]: a foot that slides, a foot that is caught;
    limp: the pose he goes slack into the moment his trunk is on the floor (armed: not before this second);
    things: boxes (z0, z1, top); chair: dict(x, h) tipping with him; loose: [(t, 'handR' or 'eyes', size, going)] things that come off and fall on their own."""
    import pymunk
    q, L, r = dims(who)
    kg = weight(q)
    big, zip_ = kg / 78., math.sqrt(q.k)                  # a small body falls the same way at a smaller speed
    a, hip, w, v = S
    sp = pymunk.Space()
    sp.gravity, sp.iterations = (0, -9.81), 50
    ground = [pymunk.Segment(sp.static_body, (-30, -.5), (30, -.5), .5)] + [pymunk.Poly(sp.static_body, [(x0, -1), (x1, -1), (x1, y), (x0, y)], radius=.004) for x0, x1, y in things]
    for s in ground:
        s.friction, s.elasticity, s.collision_type = grip, 1., 1
        sp.add(s)

    def end(n):                                           # a stick runs from its joint along its own +y (trunk), -y (limb) or +x (foot)
        return (0, L[base(n)]) if n in UP else (L['foot'], 0) if base(n) == 'foot' else (0, -L[base(n)])

    def turn(p, ang):
        c, s_ = math.cos(ang), math.sin(ang)
        return np.array([c * p[0] - s_ * p[1], s_ * p[0] + c * p[1]])
    ang = {n: (-a[n] if n in UP else a[n]) for n in a}
    om = {n: (-w[n] if n in UP else w[n]) for n in a}
    at, ve, joint, Bd, shp = {'pelvis': np.array(hip, float)}, {'pelvis': np.array(v, float)}, {}, {}, {}
    for p, c in KIDS:
        joint[c] = (0, 0) if base(c) == 'thigh' else end(p)
        d = turn(joint[c], ang[p])
        at[c], ve[c] = at[p] + d, ve[p] + om[p] * np.array([-d[1], d[0]])
    for n in a:
        m, e, rr = SHARE[base(n)] * kg, end(n), r[base(n)]
        ln = max(.05, math.hypot(*e))
        b = pymunk.Body(m, m * (ln * ln / 12 + rr ** 2 / 3))
        b.center_of_gravity = (e[0] / 2, e[1] / 2)
        b.position, b.angle = tuple(at[n]), ang[n]
        d = turn((e[0] / 2, e[1] / 2), ang[n])
        b.velocity, b.angular_velocity = tuple(ve[n] + om[n] * np.array([-d[1], d[0]])), om[n]
        A, E = (0, 0), e
        if base(n) == 'foot':
            A, E = (-q.heel, -q.an + rr), (q.ball + .02, -q.an + rr)
        elif n == 'head':
            A, E = (0, L['head'] * .60), (0, L['head'] * .64)
        elif n == 'chest':
            E = (0, L['chest'] * .9)
        s = pymunk.Segment(b, A, E, rr)
        s.filter, s.friction, s.elasticity, s.collision_type = pymunk.ShapeFilter(group=1), grip, spring, 2
        s.who = n
        sp.add(b, s)
        Bd[n], shp[n] = b, s
    mus = {}
    for p, c in KIDS:
        sp.add(pymunk.PivotJoint(Bd[p], Bd[c], joint[c], (0, 0)))
        lo, hi = np.radians(LIMIT[base(c)])
        lo, hi = (-hi, -lo) if c in UP else (lo, hi)
        lim, spg = pymunk.RotaryLimitJoint(Bd[p], Bd[c], lo, hi), pymunk.DampedRotarySpring(Bd[p], Bd[c], 0, 0, 0)
        lim.max_force = 4000 * big
        sp.add(lim, spg)
        mus[c] = (spg, POWER[base(c)] * big)
    pins = [(t0, t1, pymunk.PivotJoint(sp.static_body, Bd['foot' + sd], tuple(Bd['foot' + sd].local_to_world((q.ball, -q.an + .02)))), [False]) for t0, t1, sd in pin]
    seat = None
    if chair:
        h, k = chair['h'], q.k
        seat = pymunk.Body(7., 1.1)
        seat.position = (chair['x'], 0.)
        seat.center_of_gravity = (-.05, h * .8)
        P = [((-.235, h - .055), (.215, h)), ((-.235, 0), (-.195, h + .46)), ((.175, 0), (.215, h))]
        sh = [pymunk.Poly(seat, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], radius=.002) for (x0, y0), (x1, y1) in P]
        for s in sh:
            s.friction, s.elasticity, s.collision_type, s.filter = .7, .05, 3, pymunk.ShapeFilter(group=2)
        sp.add(seat, *sh)
        for n in ('shin', 'foot'):                        # his lower legs are in front of the chair's, not blocked by them
            for sd in 'LR':
                shp[n + sd].filter = pymunk.ShapeFilter(group=1, categories=2)
        for s in sh:
            s.filter = pymunk.ShapeFilter(group=2, mask=pymunk.ShapeFilter.ALL_MASKS() ^ 2)
    hits, now, slack = [], [0.], [None]
    armed_front = limp is not None and limp.get('uarmL', 0) > 90 or limp is not None and limp.get('foot', 0) > 0

    def struck(arb, space, data):
        j = arb.total_impulse.length / kg
        if slack[0] is None and now[0] > armed and j > .10 * zip_ ** 3 and {getattr(z, 'who', '') for z in arb.shapes} & ({'pelvis', 'chest'} if limp is not None and 'LR' not in limp else {'chest'}):
            slack[0] = now[0]
        if arb.is_first_contact and j > .02:
            hits.append((now[0], j, getattr(arb.shapes[1], 'who', getattr(arb.shapes[0], 'who', 'thing'))))
    for b_ in (2, 3):
        sp.on_collision(1, b_, post_solve=struck)
    things_ = []
    for t, frm, size, go in loose:
        things_.append(dict(t=t, frm=frm, size=size, go=go, b=None))
    out, extra, n = [], [], int(seconds * FPS) + 1
    dt, T = 1 / FPS / SUB, [p[0] for p in plan]
    val = lambda x, c, d: x.get(c, x.get(base(c), d))                                                     # noqa: E731
    for i in range(n):
        out.append(_key(q, L, Bd))
        extra.append([(*o['b'].position, o['b'].angle) if o['b'] else (0., 0., 99.) for o in things_] + ([(*seat.position, seat.angle)] if seat else []))
        for j in range(SUB):
            t = now[0] = (i + j / SUB) / FPS
            h = max(x for x in range(len(T)) if T[x] <= t + 1e-9)
            f, o = min(1, (t - T[h]) / .10), max(0, h - 1)
            if limp is not None and slack[0] is None and t > armed and Bd['pelvis'].position[1] < r['pelvis'] * 1.4 and Bd['chest'].position[1] < r['pelvis'] * 2.2:
                slack[0] = t                              # let down softly on his hands: he goes slack all the same
            for c, (spg, k) in mus.items():
                tgt = val(plan[h][1], c, REST[base(c)]) * f + val(plan[o][1], c, REST[base(c)]) * (1 - f)
                st = plan[h][2] * f + plan[o][2] * (1 - f)
                spg.rest_angle = math.radians(tgt) * (1 if c in UP else -1)
                spg.stiffness, spg.damping = k * st, k * (.05 + .07 * math.sqrt(st))
                if limp is not None and slack[0] is not None and t - slack[0] < .02:
                    for z in shp.values():
                        if seat and base(z.who) == 'thigh':
                            z.filter = pymunk.ShapeFilter(group=1, categories=2)          # his legs drop beside the chair, on our side of it
                        if armed_front and base(z.who) in ('uarm', 'farm'):
                            z.filter = pymunk.ShapeFilter(group=1, mask=0)                # a slack arm does not prop him up (the drawing keeps the hand and elbow on the floor)
                        z.friction = min(grip, .42)                       # cloth slides on a floor; gripping, it stood him up again
                if limp is not None and slack[0] is not None:             # slack: nothing holds a pose, and a leg comes down no faster than its own soft weight lets it
                    f_ = min(1., (t - slack[0]) / .08)
                    spg.rest_angle = spg.rest_angle * (1 - f_) + math.radians(val(limp, c, REST[base(c)])) * (1 if c in UP else -1) * f_
                    spg.stiffness = k * (st * (1 - f_) + SLACK[base(c)][0] * f_)
                    spg.damping = spg.damping * (1 - f_) + k * SLACK[base(c)][1] * f_
                    if armed_front and base(c) in ('uarm', 'farm'):       # the floor is not holding them: they keep to him
                        spg.stiffness, spg.damping = k * 1.2, k * .16
            if calm is not None and t > calm:             # he is down: what still swings dies away
                sp.damping = .02
            for t0, t1, nme, fo in push:
                if t0 <= t < t1:
                    b, e = Bd[nme], end(nme)
                    b.apply_force_at_world_point((fo[0] * big * zip_, fo[1] * big * zip_), b.local_to_world((e[0] * .8, e[1] * .8)))
            for sd in 'LR':
                shp['foot' + sd].friction = .01 if any(t0 <= t < t1 and x == sd for t0, t1, x in slick) else grip if slack[0] is None else .42
            for t0, t1, J, on in pins:
                if t0 <= t < t1 and not on[0]:
                    sp.add(J)
                    on[0] = True
                elif t >= t1 and on[0]:
                    sp.remove(J)
                    on[0] = False
            for o in things_:
                if o['b'] is None and t >= o['t']:
                    b = pymunk.Body(.3, .3 * (o['size'][0] ** 2 + o['size'][1] ** 2) / 12)
                    if o['frm'] == 'eyes':
                        p, m_ = Bd['head'].local_to_world((.11 * q.k, L['head'] * .55)), Bd['head']
                    else:
                        m_ = Bd['farm' + o['frm'][-1]]
                        p = m_.local_to_world((0, -L['farm']))
                    b.position = (p[0], max(p[1], o['size'][1]))
                    b.velocity = tuple(np.array(m_.velocity_at_world_point(p)) * .6 + o['go'])
                    b.angular_velocity = 5. * (1 if o['go'][0] < 0 else -1)
                    s = pymunk.Poly.create_box(b, o['size'], .003)
                    s.friction, s.elasticity, s.filter = .6, .25, pymunk.ShapeFilter(group=1)
                    sp.add(b, s)
                    o['b'] = b
            sp.step(dt)
    return out, hits, extra


def _key(q, L, Bd):
    P = {n: b.local_to_world((0, 0)) for n, b in Bd.items()}
    deg = lambda n: math.degrees(-Bd[n].angle if n in UP else Bd[n].angle)                                # noqa: E731
    p, c = deg('pelvis'), deg('chest')
    d = [P['pelvis'][0], P['pelvis'][1], p, (p + c) / 2, c, deg('head')]
    for sd in 'LR':
        d += [P['foot' + sd][0], P['foot' + sd][1], -deg('foot' + sd)]
    for sd in 'LR':
        h, e, s = Bd['farm' + sd].local_to_world((0, -L['farm'])), P['farm' + sd], P['uarm' + sd]
        d += [h[0], h[1], e[0] - (h[0] + s[0]) / 2, e[1] - (h[1] + s[1]) / 2]
    return d


def key(q, d):
    """A row of numbers as blocks_acts' key."""
    return q.key((d[0], d[1]), tuple(d[2:5]), d[5], tuple(d[6:9]), tuple(d[9:12]), hL=('at', *d[12:16]), hR=('at', *d[16:20]), knee=1.)


# ------------------------------------------------------------------------------------------------ the falls
def _walk(who, ahead):
    """A recorded walk up to: the feet passing (ahead 0), or the front foot just down ahead of him (1). (frames, that frame, the foot in front)."""
    m = AC.looped(AC._recorded(who, 'walk').plain(), 2.4)
    W = AC.M.tracks(who, AC.M.fit(who, m))
    z = np.array([[B.joints(who, f)['an' + sd][2] for sd in 'LR'] for f in W])
    g = z[:, 1] - z[:, 0]
    r = range(int(.9 * FPS), len(W) - 1)
    i = next(i for i in r if g[i - 1] <= .02 and g[i] > .02) if not ahead else next(i for i in r if g[i] > g[i - 1] and g[i] >= g[i + 1] and g[i] > .3 * g.max())
    a = max(0, i - 13)                                    # half a second of walking is enough: a tall picture is only two or three metres wide
    z0 = float(W[a]['root'][2])
    return [dict(f, root=np.asarray(f['root'], float) - [0, 0, z0]) for f in W[a:]], i - a, 'R'


def _stand(who, secs=.6):
    q = AC.Q(who)
    F = AC.still(q, q.stand(), secs)
    return F, len(F) - 1


def _slip(who, x):
    W, i, sd = _walk(who, 1)
    o = 'L' if sd == 'R' else 'R'
    go = {'chest': -8, 'head': 5, 'uarmL': 80, 'uarmR': 105, 'farm': 45, 'thigh' + sd: 82, 'thigh' + o: -8, 'shin' + sd: -10, 'shin' + o: -4}
    fly = {'chest': -4, 'head': 14, 'uarmL': 105, 'uarmR': 80, 'farm': 40, 'thigh' + sd: 95, 'thigh' + o: 50, 'shin' + sd: -12, 'shin' + o: -30}
    land = {'chest': 10, 'head': 24, 'uarmL': 50, 'uarmR': 35, 'farm': 40, 'thigh' + sd: 62, 'thigh' + o: 40, 'shin': -20}
    return dict(W=W, i=i, rest='back', slower=.5, plan=[(0, go, 1.6), (.17, fly, 1.5), (.32, land, 1.4), (.66, LIMP_BACK, .16)], slick=[(0, .6, sd)],
                push=[(0, .12, 'foot' + sd, (400, 0)), (0, .16, 'chest', (-480 * x, 800)), (0, .16, 'pelvis', (380 * x, 800))])


def _rug(who, x):
    W, i = _stand(who)
    fly = dict(chest=-6, head=16, uarmL=95, uarmR=70, farm=35, thighL=62, thighR=52, shin=-14)
    land = dict(chest=10, head=26, uarmL=30, uarmR=-10, farm=22, thighL=58, thighR=46, shin=-12)
    return dict(W=W, i=i, rest='back', plan=[(0, REST, .7), (.10, fly, 1.1), (.30, land, 1.2), (.70, LIMP_BACK, .16)], slick=[(0, .8, 'L'), (0, .8, 'R')], rug=True,
                push=[(0, .16, 'footL', (330 * x, 0)), (0, .16, 'footR', (330 * x, 0))])


def _plank(who, x, way):
    W, i = _stand(who)
    stiff = dict(chest=0, head=-8 * way if way > 0 else 6, uarm=2, farm=4, thigh=0, shin=-3, foot=0)
    limp = dict(LIMP_FRONT, uarmL=6, uarmR=2, farm=6, head=0) if way > 0 else dict(LIMP_BACK, uarmL=6, uarmR=2, farm=6, thigh=2, shin=-4)
    return dict(W=W, i=i, rest='front' if way > 0 else 'back', plan=[(0, stiff, 3.), (1.6, limp, .2)], push=[(0, .22, 'chest', (way * 190 * x, 0))], secs=3.2, limp=limp, stiff=True)


def _trip(who, x):
    W, i, sd = _walk(who, 0)
    reach = dict(chest=20, head=-25, uarmL=100, uarmR=80, farm=30, thighL=20, thighR=10, shin=-35)
    brace = dict(chest=8, head=-35, uarmL=122, uarmR=108, farm=45, thigh=-5, shin=-35)
    return dict(W=W, i=i, rest='front', faster=1.35, plan=[(0, reach, .9), (.35, brace, .8), (.78, LIMP_FRONT, .10)], pin=[(0, .24, 'R')], push=[(0, .20, 'chest', (260 * x, -60))], slab=True)


def _shoved(who, x, way):
    W, i = _stand(who)
    if way < 0:
        fly = dict(chest=10, head=22, uarmL=95, uarmR=80, farm=30, thighL=55, thighR=30, shinL=-30, shinR=-20)
        land = dict(chest=12, head=28, uarmL=20, uarmR=-20, farm=30, thighL=60, thighR=44, shin=-24)
        return dict(W=W, i=i, rest='back', plan=[(0, fly, 1.), (.34, land, 1.2), (.80, LIMP_BACK, .16)], push=[(0, .13, 'chest', (-900 * x, 200 * x)), (0, .13, 'pelvis', (-620 * x, 200 * x))])
    reach = dict(chest=16, head=-28, uarmL=100, uarmR=84, farm=30, thighL=26, thighR=0, shinL=-30, shinR=-20)
    brace = dict(chest=6, head=-34, uarmL=122, uarmR=108, farm=45, thigh=-4, shin=-30)
    return dict(W=W, i=i, rest='front', plan=[(0, reach, 1.), (.40, brace, .8), (.95, LIMP_FRONT, .10)], push=[(0, .13, 'chest', (820 * x, 0)), (0, .13, 'pelvis', (420 * x, 0))])


def _faint(who, x):
    W, i = _stand(who, .8)
    sway = dict(chest=-3, head=-16, uarm=3, farm=8, thigh=2, shin=-6)
    sag = dict(chest=10, head=14, uarm=4, farm=10, thigh=46, shin=-78)
    return dict(W=W, i=i, rest='back', secs=3.2, plan=[(0, sway, .8), (.30, sag, .20), (.72, dict(LIMP_BACK, head=-10), .06)], push=[(.25, .85, 'chest', (-95 * x, 0))])


def _sat(who):
    q = AC.Q(who)
    h = q.an + q.S * .985 - q.seat * .35
    hip = (0., h + q.seat * .80)
    f = (q.T * .97, q.an, 0.)
    d = q.key(hip, (-6, -8, -8), 0, (f[0] + .02, f[1], 0.), (f[0] - .03, f[1], 0.), hL=('at', q.T * .55, hip[1] + .17 * q.k), hR=('at', q.T * .45, hip[1] + .17 * q.k), kup=1.)
    return AC.still(q, d, .7), h


def _chair(who, x):
    W, h = _sat(who)
    lean = dict(chest=-12, head=8, uarmL=60, uarmR=50, farm=40, thigh=86, shin=-60)
    fly = dict(chest=0, head=26, uarmL=115, uarmR=95, farm=30, thighL=96, thighR=84, shinL=-30, shinR=-50)
    lie = dict(LIMP_BACK, thighL=40, thighR=22, shinL=-70, shinR=-40, uarmL=20, uarmR=10)
    return dict(W=W, i=len(W) - 1, rest='chair', secs=3., plan=[(0, lean, 1.), (.28, fly, 1.), (.85, lie, .25)], limp=lie, chair=dict(x=.02, h=h), push=[(0, .26, 'chest', (-330 * x, 0)), (0, .20, 'footL', (0, 120 * x)), (0, .20, 'footR', (0, 120 * x))])


def _steps(who, x, n=6, rise=.17, go=.27):
    """His feet go from under him at the top: down on his bottom, a bump a step, and flat out at the foot of them."""
    W, i, sd = _walk(who, 1)
    o = 'L' if sd == 'R' else 'R'
    z = max(B.joints(who, W[i])['ball' + s][2] for s in 'LR') - .05
    top = n * rise
    W = [dict(f, root=np.asarray(f['root'], float) + [0, top, 0]) for f in W]
    boxes = [(z - 8, z, top)] + [(z + go * j, z + go * (j + 1), top - rise * (j + 1)) for j in range(n - 1)]
    fly = {'chest': 0, 'head': 16, 'uarmL': 100, 'uarmR': 76, 'farm': 35, 'thigh' + sd: 80, 'thigh' + o: 66, 'shin' + sd: -16, 'shin' + o: -34}
    bump = dict(chest=2, head=14, uarmL=88, uarmR=60, farm=40, thighL=52, thighR=42, shin=-16)
    foot = n * go / 1.35 / x                              # about when he gets to the bottom
    return dict(W=W, i=i, rest='back', secs=4.4, things=boxes, grip=.16, plan=[(0, fly, 1.4), (.34, bump, 1.1), (.4 + foot, dict(LIMP_BACK, thighL=30, thighR=16), .16)], slick=[(0, 4, 'L'), (0, 4, 'R')], slower=.4, armed=.4 + foot,
                push=[(0, .14, 'foot' + sd, (300, 0)), (0, .16, 'chest', (-340 * x, 0)), (0, .16, 'pelvis', (60, 0)), (.35, .4 + foot, 'pelvis', (150 * x, 0)), (.35, .4 + foot, 'chest', (-40, 0))])


FALLS = dict(slip=_slip, rug_pull=_rug, face_plant=lambda w, x: _plank(w, x, 1), fall_back=lambda w, x: _plank(w, x, -1), trip=_trip, shoved=lambda w, x: _shoved(w, x, -1),
             shoved_on=lambda w, x: _shoved(w, x, 1), faint=_faint, off_chair=_chair, down_steps=_steps)
TRY = (1., 1.15, .87, 1.3, .75, 1.5, .62, .5)                # how hard the push is, in the order tried


def _judge(q, L, K, rest, H=(), steps=False):
    """How badly it lands (0: well) and why."""
    e, d = K[-1], []
    p = (e[2] + 180) % 360 - 180
    rest = 'back' if rest == 'chair' else rest
    want = -90 if rest == 'back' else 90
    off = abs(p - want)
    if off > (22 if rest != 'chair' else 30):
        d.append((off / 20, f'he is not lying down (his back is {off:.0f} degrees off)'))
    if abs(e[2]) > 200:
        d.append((8, 'he turned right over'))
    sh = np.array([e[0], e[1]]) + q.sh * np.array([math.sin(math.radians(e[3])), math.cos(math.radians(e[3]))])
    hd = sh + .24 * q.k * np.array([math.sin(math.radians(e[5])), math.cos(math.radians(e[5]))])
    if hd[1] > .24 * q.k + (.08 if rest == 'chair' else 0):
        d.append((3, 'his head is held off the floor'))
    for a, i in (('left', 12), ('right', 16)):
        h = np.array(e[i:i + 2])
        el = (h + sh) / 2 + e[i + 2:i + 4]
        if rest != 'front' and min(np.linalg.norm(h + (el - h) * u - hd) for u in (0, .3, .6)) < .17 * q.k:
            d.append((2.5, f'his {a} arm lies over his face'))
        if h[1] > .42 * q.k:
            d.append((1.5, f'his {a} hand is left in the air'))
    for a, i in (('left', 6), ('right', 9)):
        if rest != 'chair' and e[i + 1] > .40 * q.k:
            d.append((1.5, f'his {a} foot is left in the air'))
    if rest == 'back':
        t = next((h[0] for h in H if h[2] in ('pelvis', 'chest') and h[1] > .1), 0.)
        over = max([max(k[0] - k[6], k[0] - k[9]) for k in K[int(t * FPS):]])
        if over > .02:
            d.append((1 + over * 6, 'his legs swing back over him after he lands'))
        rise = max([k[1] + q.sh * math.cos(math.radians(k[3])) for k in K[int(t * FPS) + 4:]]) - sh[1]
        if rise > .10 and not steps:
            d.append((rise * 9, 'his shoulders come up again after he lands'))
        up = max(k[1] for k in K[int(t * FPS) + 3:])
        if up > e[1] + .16 and not steps:
            d.append((1.5, 'he bounds up again after he lands'))
    lo = min(min(k[1] - q.bk * .4, *((k[13], k[17]) if rest == 'back' else ()), k[7], k[10]) for k in K)
    if lo < -.05:
        d.append((4, f'something goes {-lo * 100:.0f} cm into the floor'))
    return d


def _solve(who, name, bounce=False, loose=()):
    q, L, _ = dims(who)
    best = None
    for x in TRY:
        c = FALLS[name](who, x)
        S = list(start(who, c['W'], c['i']))
        if c.get('faster'):
            S[3] = np.array(S[3]) * [c['faster'], 1]
        if c.get('slower'):
            S[3] = np.array(S[3]) * [c['slower'], 1]
        kw = dict(limp=c.get('limp', LIMP_FRONT if c['rest'] == 'front' else LIMP_BACK), armed=c.get('armed', .3), things=c.get('things', ()), push=c.get('push', ()), slick=c.get('slick', ()), pin=c.get('pin', ()), grip=c.get('grip', .75), chair=c.get('chair'), seconds=c.get('secs', 2.8), spring=.42 if bounce else .06)
        K, H, X = run(who, S, c['plan'], loose=loose, **kw)
        t = _down(K, H)
        K, H, X = run(who, S, c['plan'], loose=loose, calm=t + (.6 if bounce else .12 if c.get('chair') else .35), **kw)
        bad = _judge(q, L, K, c['rest'], H, bool(c.get('things') or c.get('chair')))
        cost = sum(b[0] for b in bad) + .4 * abs(x - 1)
        if best is None or cost < best[0]:
            best = cost, x, K, H, X, bad, t
        if not bad:
            break
    return best


def _down(K, H):
    """When the trunk or the head is down for good: the last hard blow of either."""
    t = [h[0] for h in H if h[2] in ('pelvis', 'chest', 'head') and h[1] > .12]
    y = np.array([k[1] for k in K])
    low = next((i for i in range(len(y)) if y[i:].max() < y[-1] + .07), len(y) - 1) / FPS
    return max([low] + [u for u in t if u < low + .8])


def _sig(who, name, *more):
    q, L, r = dims(who)
    v = [round(float(z), 3) for z in (*L.values(), *r.values(), q.an, q.heel, q.up, q.belly, float(q.old))]
    return name + '|' + hashlib.md5(repr((VERSION, v, more)).encode()).hexdigest()[:12]


_KEPT = {}


def kept(who, name, bounce=False, loose=()):
    """The numbers of one fall for one build: read from the store, or worked out and put there."""
    k = _sig(who, name, bounce, tuple((a, b, tuple(c), tuple(d)) for a, b, c, d in loose))
    if not _KEPT and os.path.exists(STORE):
        with np.load(STORE) as z:
            _KEPT.update({n: z[n] for n in z.files})
    if k + '.M' not in _KEPT:
        cost, x, K, H, X, bad, t = _solve(who, name, bounce, loose)
        if bad:
            print(f'blocks_falls: {who} {name}: ' + '; '.join(b[1] for b in bad), file=sys.stderr)
        n = min(len(K), next((i for i in range(int((t + .3) * FPS), len(K)) if np.abs(np.array(K[i:i + 6])[:, :12] - K[i][:12]).max() < .012 or i / FPS > t + 1.3), len(K)) + 6)
        M_, slack = _settle(who, K[:n], H, FALLS[name](who, 1.))
        new = {k + '.H': np.array([(h[0], h[1], h[2] in ('pelvis', 'chest', 'head')) for h in H if h[0] < n / FPS], np.float32).reshape(-1, 3),
               k + '.X': np.array(X[:n], np.float32).reshape(n, -1, 3), k + '.t': np.array([t, x, cost, slack], np.float32), k + '.M': M_}
        _KEPT.update(new)
        _keep(new)
    return tuple(_KEPT[k + e] for e in ('.M', '.H', '.X', '.t'))


def _look(q, d, back=True):
    """One picture's own undersides, read off the drawing with his arms held up out of the way: how high over the floor are (his seat or belly, his shoulders, his head, left foot, right foot)."""
    d = np.array(d, float)
    u = math.radians(d[3])
    sh = d[:2] + q.sh * np.array([math.sin(u), math.cos(u)])
    for i in (12, 16):
        d[i:i + 4] = sh[0], sh[1] + q.arm * .9, 0., 0.
    G = AC.drawn(q.who, AC.face(AC.play(q, [(0, key(q, d))]), 'right'), 'right')[0]
    k, a, b = G['k'], np.asarray(G['J']['at'](B.SHY))[:2], np.asarray(G['J']['P'])[:2]
    ax = (a - b) / (np.linalg.norm(a - b) + 1e-9)
    o = 1 if ax[0] > 0 else -1
    zone = lambda x, y: sorted((b[0] + ax[0] * x * k, b[0] + ax[0] * y * k))                              # noqa: E731
    feet = []
    for sd in 'LR':
        f = [G[n + sd][0] for n in ('heel', 'ball')]
        feet.append(lowest(G, (min(f) - .05 * k, max(f) + .05 * k), px=150, only=sd))
    x = a[0] + o * .07 * k
    return [lowest(G, zone(-.10 if back else -.30, .20), px=150, raw=True), lowest(G, zone(.27, .43), px=150, raw=True), lowest(G, sorted((x, x + o * .4 * k)), px=150, raw=True), *feet]


def _rest(who, q, d, back, bent):
    """The last picture, every part let down on to the floor: seat (or belly) and shoulders by the lean of his back, then his head, feet and hands. Bones keep their length: only the joints turn."""
    d = np.array(d, float)
    if not back:                                          # on his front the feet lie back along the floor, not up on their toes
        far = d[0] - (q.T + q.S) * .996
        for i, p in ((6, 130.), (9, 125.)):
            d[i], d[i + 2] = far + (.02 * q.k if i == 6 else 0.), p + 360 * round((d[i + 2] - p) / 360)
            d[i + 1] = q.an + .05 * q.k
    turn = 1 if back else -1                              # which way the back leans to put his shoulders down
    lean0 = d[2:5].copy()
    soft = 0. if back else .085 * q.k * min(1., q.belly)      # a big belly presses flat against the floor (blocks_flat.person cuts it there): he does not see-saw on it
    best = None
    for _ in range(9 if back else 12):
        hip, sh, head, fL, fR = _look(q, d, back)
        hip += soft
        cost = abs(hip) + abs(sh) + .5 * abs(head) + .5 * (abs(fL) + abs(fR)) * (not bent) + .002 * float(np.abs(d[2:5] - lean0).max())
        if best is None or cost < best[0]:
            best = cost, d.copy()
        if max(abs(hip), abs(sh)) < .006 and abs(head) < .010 and (bent or max(abs(fL), abs(fR)) < .010):
            break
        d[1] -= hip
        by = math.degrees(math.asin(float(np.clip((sh - hip) / (q.sh * .82), -.3, .3))))
        d[2:5] = np.clip(d[2:5] - turn * by * (1. if back else .6), lean0 - (22 if back else 10), lean0 + (22 if back else 10))
        sunk = head - sh                                  # (the shoulders take the head down with them)
        d[5] -= turn * math.degrees(math.asin(float(np.clip(sunk / (.27 * q.k), -.5, .5)))) * .9
        if back:                                          # hair under his head is pressed flat, it does not lift his chin
            d[5] = np.clip(d[5], d[4] - 10, d[4] + 14)
        for i, f in ((7, fL), (10, fR)):
            if abs(f) < .25:
                d[i] -= f
    d = best[1]
    d[[13, 17]] = q.r * .2                                # both hands down: fall() raises them until the hand itself is on the floor
    return d


def _settle(who, K, H, c):
    """The keys as they are drawn: from the first blow he comes to rest as _rest lays him, and on the way nothing of him is in the floor."""
    q = AC.Q(who)
    K = np.array(K, float)
    n = len(K)
    a = int(min([h[0] for h in H if h[2] in ('pelvis', 'chest', 'head')] or [n / FPS]) * FPS)
    a = min(a, next((i for i in range(n) if K[i:, 1].max() < K[-1][1] + .10), n - 1), max(0, n - 10)) if a > n - 10 else a      # so soft a landing that nothing was struck: from when his hips are down
    steps = c.get('things')
    if steps:
        a = next((i for i in range(n) if K[i][0] - q.sh > steps[-1][1] - .1), n - 1)
    back = c['rest'] != 'front'
    R = _rest(who, q, K[-1], back, c['rest'] == 'chair')
    long_ = min(max(1, n - 8 - a), int(.45 * FPS))
    u = np.clip((np.arange(n) - a) / long_, 0, 1)
    M_ = K + (R - K[-1]) * (u * u * (3 - 2 * u))[:, None]
    end = min(n - 1, a + max(long_, int(np.argmax(np.abs(K - K[-1])[:, :12].max(1) < .012)) - a))
    I = sorted(set(list(range(max(0, a - 2), end, 3)) + [end]))
    up = np.zeros((n, 4))
    v = np.array([_look(q, M_[i], back) for i in I])
    v = np.stack([np.maximum(0, -np.minimum(v[:, 0], v[:, 1]) - max(0, -v[-1, 0])), np.maximum(0, -v[:, 2] - max(0, -v[-1, 2])), np.maximum(0, -v[:, 3]), np.maximum(0, -v[:, 4])], 1)
    v[:, 1] = np.maximum(0, v[:, 1] - v[:, 0])
    v[-1] = 0.
    for j in range(4):
        e = np.zeros(n)
        e[I[0]:] = np.interp(np.arange(I[0], n), I, v[:, j])
        up[:, j] = np.convolve(np.pad(e, 2, 'edge'), np.hanning(7)[1:-1] / np.hanning(7).sum(), 'same')[2:-2]
    M_[:, 1] += up[:, 0]
    M_[:, 5] += np.degrees(np.arcsin(np.clip(up[:, 1] / (.27 * q.k), 0, .6))) * (1 if back else -1)
    M_[:, 7] += up[:, 2]
    M_[:, 10] += up[:, 3]
    return M_.astype(np.float32), a / FPS


def _aim(f, b, ax, to, roll=None):
    """Bone b of frame f turned so that its own direction ax points to `to`; roll: which way its front (+z) then faces, as near as it can."""
    R = f['R'][B.B[b]]
    to = B.unit(np.asarray(to, float))
    R = B.between(R @ ax, to) @ R
    if roll is not None:
        z = np.asarray(roll, float) - to * (np.asarray(roll, float) @ to)
        z = B.unit(z)
        y = -to * np.sign(ax[1]) if ax[1] else None
        y = -to if ax[1] < 0 else to
        R = np.stack([np.cross(y, z), y, z], 1)
    f['R'][B.B[b]] = R


LIE = dict(slip='up', rug_pull='belly', face_plant='side', fall_back='side swap', trip='up', shoved='belly swap', shoved_on='side swap', faint='belly', off_chair='up swap', down_steps='up')      # no two falls end the same: the arms (one flung up past his head, a hand on his belly, both by his sides), which leg folds more


def limp(who, q, f, rest, way='up'):
    """Frame f of someone who is down, gone slack: nothing holds a pose. The knees fall outwards and the legs lie along the floor, the feet flop over, the arms lie where they were flung, the head rolls to one side.
    Bones keep their length; what is seen short is lying towards us or away."""
    f = dict(f, R=np.array(f['R'], float), root=np.array(f['root'], float), limp=True)
    k, back, swap = q.k, rest != 'front', 'swap' in way
    o = 1 if back else -1                                 # which way his feet are from his hips
    lk = .35 + .65 * q.s['limb']
    for sd, out, near in (('R', -1., True), ('L', 1., False)):
        J = B.joints(who, f)
        H, A = J['hip' + sd], J['an' + sd]
        D = float(np.clip(abs(A[2] - H[2]), (.56 if near != swap else .80) * (q.T + q.S), (.75 if near != swap else .965) * (q.T + q.S)))
        kn, an = .058 * k * lk, (.084 if back else .062) * k                  # a knee and an ankle lying on their side
        T, S = math.sqrt(max(.01, q.T ** 2 - (H[1] - kn) ** 2)), math.sqrt(q.S ** 2 - (kn - an) ** 2)
        x = (T * T - S * S + D * D) / (2 * D)
        w = math.sqrt(max(0., T * T - x * x))
        t = np.array([out * w, kn - H[1], o * x])
        sh = np.array([-out * w, an - kn, o * (D - x)])
        up = np.array([out * .9, .45 * o, 0.])             # the knee faces outwards
        _aim(f, 'thigh' + sd, np.array([0, -1., 0]), t, up)
        _aim(f, 'shin' + sd, np.array([0, -1., 0]), sh, up)
        ax = B.unit(sh)
        if back:                                          # rolled out, the toes dropping away from him
            toe = B.unit(np.array([out * (.55 if near else .42), .62, 0.]) + ax * .62)
            y = -ax
        else:                                             # face down: laid back on its top, the sole up
            toe, y = B.unit(ax + [out * .35, 0, 0]), np.array([out * .25, -1., 0.])
        y = B.unit(y - toe * (y @ toe))
        f['R'][B.B['foot' + sd]] = np.stack([np.cross(y, toe), y, toe], 1)
    f['loll'], f['tilt'] = True, 0.
    for _ in range(3):                                    # the neck holds nothing: the head hangs from it until it lies on the floor
        g = dict(f, R=np.array(f['R']))
        for sd in 'LR':
            for b in ('uarm', 'farm'):
                _aim(g, b + sd, np.array([B.SG[sd], 0, 0.]), (0., .5, .8 * o))         # (his arms out of the way while it is measured)
        G = AC.drawn(who, AC.face([g], 'right'), 'right')[0]
        c, b_ = np.asarray(G['J']['at'](B.SHY))[:2], np.asarray(G['J']['P'])[:2]
        d_ = 1 if c[0] > b_[0] else -1
        x = c[0] + d_ * .10 * k
        gap = lowest(G, sorted((x, x + d_ * .5 * k)), px=150, raw=True)
        if abs(gap) < .006:
            break
        f['tilt'] = float(np.clip(f['tilt'] + (-1 if back else 1) * math.degrees(math.asin(float(np.clip(gap / (.20 * k), -.4, .4)))), -24, 24))
    r = q.r
    away = -1 if back else 1                              # past his head
    for sd, out, near in (('R', -1., True), ('L', 1., False)):
        J = B.joints(who, f)
        S0 = J['sh' + sd]
        u, w_ = q.s['uarm'] * k, q.s['farm'] * k
        if near:                                          # out from the shoulder and back towards his hip, the elbow bent
            e = np.array([out * .72, 0., -away * .62])
            h = np.array([out * -.15, 0., -away * .96])
        elif 'up' in way:                                 # thrown up past his head
            e = np.array([out * .62, 0., away * .74])
            h = np.array([-out * .25, 0., away * .95])
        else:
            e = np.array([out * .55, 0., -away * .80])
            h = np.array([out * .35, 0., -away * .90])
        dy = max(-u * .95, .050 * k - S0[1])
        e = B.unit(e) * math.sqrt(u * u - dy * dy) + [0, dy, 0]
        h = B.unit(h) * math.sqrt(w_ ** 2 - (r * .98 - .050 * k) ** 2) + [0, r * .98 - .050 * k, 0]
        ax = np.array([B.SG[sd], 0, 0.])
        _aim(f, 'uarm' + sd, ax, e)
        _aim(f, 'farm' + sd, ax, h)
        if near and back and 'belly' in way:              # fallen across him: the elbow on the floor, the hand on his middle
            top = J['P'][1] + q.fr + r * .9
            E = S0 + e
            h = np.array([J['P'][0] - .02, top, S0[2] + .62 * q.sh]) - E
            _aim(f, 'farm' + sd, ax, h)
        f['R'][B.B['hand' + sd]] = f['R'][B.B['farm' + sd]].copy()
    return f


def _slacken(who, q, P, t0, rest, way):
    """The frames from the moment he is down: every part drops to where it will lie, each in its own time and faster as it goes (a leg, the other, the arms, the head last, which rolls over)."""
    L = limp(who, q, P[-1], rest, way)
    PART = {'thighR': (.02, .40), 'shinR': (.02, .40), 'footR': (.10, .40), 'thighL': (.10, .46), 'shinL': (.10, .46), 'footL': (.18, .44), 'uarmR': (.0, .30), 'farmR': (.04, .32), 'handR': (.04, .32),
            'uarmL': (.02, .36), 'farmL': (.06, .38), 'handL': (.06, .38)}
    a = int(round(t0 * FPS))
    n = max(len(P), a + int(.80 * FPS))
    out = []
    for i in range(n):
        f = P[min(i, len(P) - 1)]
        t = (i - a) / FPS
        if t <= 0:
            out.append(f)
            continue
        f = dict(f, R=np.array(f['R'], float), limp=True)
        for b, (s0, d) in PART.items():
            u = float(np.clip((t - s0) / d, 0, 1)) ** 2.1
            j = B.B[b]
            f['R'][j] = f['R'][j] @ AC.M.expR(AC.M.logR((f['R'][j].T @ L['R'][j])[None]) * u)[0] if u < 1 else L['R'][j]
        w = t - .33                                       # the head goes over last, a little too far, and rocks back
        f['loll'] = w >= 0
        f['tilt'] = L['tilt'] + (7. * math.cos(w * 15) * math.exp(-w * 8) * (-1 if rest != 'front' else 1) if w < .7 else 0.) if w >= 0 else 0.
        out.append(f)
    return out


def _head_in(G):
    """How deep his head is in the floor (metres)."""
    a, b = G['J']['at'](B.SHY), G['J']['P']
    o = 1 if a[0] > b[0] else -1
    x = a[0] + o * .05 * G['k']
    return max(0., -lowest(G, sorted((x, x + o * .5 * G['k'])))) if abs(a[0] - b[0]) > .2 * G['k'] else 0.


def under(G):
    """How high the lowest of his trunk, and of his feet, is over the floor (metres; less than 0: in it)."""
    ys, g = np.linspace(.0, .46, 14), G['face']
    P = np.vstack([FL.body(G, [(FL._w(G, y)[1] * g, y) for y in ys]), FL.body(G, [(-FL._w(G, y)[2] * g, y) for y in ys])])
    x = [G[n + sd][0] for n in ('heel', 'ball') for sd in 'LR']
    return float(P[:, 1].min()), lowest(G, (min(x) - .06 * G['k'], max(x) + .06 * G['k']))          # the shoes themselves: a heel is rounder than its bones


def _keep(new):
    import fcntl
    with open('/tmp/blocks_falls.lock', 'w') as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        have = dict(np.load(STORE)) if os.path.exists(STORE) else {}
        have.update(new)
        tmp = STORE[:-4] + f'.{os.getpid()}.npz'
        np.savez_compressed(tmp, **have)
        os.replace(tmp, STORE)


def _thuds(H, t0):
    """The blows as sounds: those of one moment made one, each 0 to 1."""
    out = []
    for t, j, body in sorted(map(tuple, H)):
        g = float(np.clip(j * (1. if body else .7) / 1.1, 0, 1))
        if g < .10:
            continue
        if out and t - out[-1][0] < .09:
            out[-1][1] = max(out[-1][1], g)
        else:
            out.append([t, g])
    return [(round(float(t0 + t), 3), round(float(g), 2)) for t, g in out]


def thud(g, sr):
    """A body on a floor: a low knock and the soft slap of cloth, g 0 to 1."""
    a = np.arange(int(.34 * sr)) / sr
    low = np.sin(2 * np.pi * (58 * a + 26 * (1 - np.exp(-a * 24)) / 24)) * np.exp(-a * 15)
    n = np.random.default_rng(3).normal(size=len(a))
    n = np.convolve(n, np.hanning(23) / np.hanning(23).sum(), 'same')
    return (.62 * low + 1.1 * n * np.exp(-a * 42)) * np.minimum(1, a * 900) * (.22 + .78 * g)


# ------------------------------------------------------------------------------------------------ what is drawn with a fall
def _steps_drawn(boxes):
    """One flight, one shape, one outline."""
    def fn(S, G, i):
        g = G['face']
        P = [(boxes[0][0], -.03)]
        for x0, x1, y in boxes:
            P += [(x0, y), (x1, y)]
        P.append((boxes[-1][1], -.03))
        S.shape(S.poly([(g * max(x, -9), y) for x, y in P]), (176, 166, 150))
    return fn


def _slab(x, k):
    def fn(S, G, i):
        g = G['face']
        S.shape(S.poly([(g * x, -.02), (g * x, .045 * k + .012), (g * (x + .62), .004), (g * (x + .62), -.02)]), (168, 160, 148))
    return fn


def _rug_drawn(i0, k):
    def fn(S, G, i):
        g, t = G['face'], max(0, i - i0) / FPS
        x = .2 * k + min(3.2 * t, 1.9)
        n = 9
        up = [.014 + (.05 * math.sin(math.pi * u) * abs(math.sin(5 * math.pi * u)) if 0 < t < 1.2 else 0.) for u in np.linspace(0, 1, n)]
        X = np.linspace(x - .62, x + .62, n)
        S.shape(S.poly([(g * a, -.012) for a in X] + [(g * a, u) for a, u in zip(X[::-1], up[::-1])]), (150, 62, 58))
    return fn


def _chair_drawn(X, i0, h, col=(150, 104, 66)):
    P = [(-.235, -.195, 0, h + .46), (.175, .215, 0, h), (-.235, .235, h - .055, h)]

    def fn(S, G, i):
        g = G['face']
        x, y, a = X[min(max(0, i - i0), len(X) - 1)]
        c, s = math.cos(a), math.sin(a)
        y = max([y] + [-(s * u + c * v) for x0, x1, y0, y1 in P for u in (x0, x1) for v in (y0, y1)])      # on the floor, never in it
        for x0, x1, y0, y1 in P:
            S.shape(S.poly([(g * (x + c * u - s * v), y + s * u + c * v) for u, v in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]), col)
    return fn


def _all(*fns):
    fns = [f for f in fns if f]
    return (lambda S, G, i: [f(S, G, i) for f in fns]) if fns else None


# ------------------------------------------------------------------------------------------------ the whole act
def words(text):
    """'trip, bounce and gets up' -> (the fall, dict) or None when it is no fall."""
    p = [w for w in re.split(r'\s*(?:,|\band\b)\s*', text.strip()) if w]
    if not p or p[0] not in FALLS:
        return None
    o = dict(bounce=False, up=False, glasses=False, drops=None, quiet=False)
    for w in p[1:]:
        m = re.match(r'drops (?:the |a )?(\w+)$', w)
        if m and m.group(1) in FL.HELD:
            o['drops'] = m.group(1)
        elif w in ('bounce', 'bounces', 'quiet'):
            o[w.rstrip('s')] = True
        elif w in ('gets up', 'get up'):
            o['up'] = True
        elif w == 'loses glasses':
            o['glasses'] = True
        else:
            raise KeyError(f'"{w}" after a fall (bounce, gets up, loses glasses, quiet, drops {"/".join(sorted(FL.HELD))})')
    return p[0], o


def fall(text, who):
    name, o = words(text)
    q, L, r = dims(who)
    c = FALLS[name](who, 1.)
    back = c['rest'] != 'front'
    loose = []
    if o['drops']:
        loose.append((.12, 'handR', (.09, .10), (.7 if back else 1.0, 1.6)))
    if o['glasses']:
        loose.append((.40 if not c.get('stiff') else .95, 'eyes', (.13, .035), (-.5 if back else .9, 1.2)))
    K, H, X, T = kept(who, name, False, loose)
    slack = float(T[3])
    K = np.array(K)
    if o['bounce']:                                       # up off the floor and down again, twice, each a real drop's shape and time
        th = float(T[0]) if c.get('things') else float(H[np.argmax(H[:, 1] * H[:, 2]), 0])
        more = []
        for hop in (.085 * q.k, .022 * q.k):
            w = 2 * math.sqrt(2 * hop / 9.81)
            u = (np.arange(len(K)) / FPS - th) / w
            K[:, [1, 7, 10, 13, 17]] += np.where((u > 0) & (u < 1), 4 * hop * u * (1 - u), 0)[:, None]
            th += w
            more.append((th, .45 if hop > .05 * q.k else .16, 1.))
        H = np.vstack([H[H[:, 0] <= th - .3], more])
    i0, t0 = c['i'], c['i'] / FPS
    P = AC.play(q, [(i / FPS, key(q, d), 'line') for i, d in enumerate(K)])
    for _ in range(2):                                    # a hand hangs past its wrist: raised until the hand itself is on the floor
        dip = np.zeros((len(K), 2))
        for i, f in enumerate(P):
            J = B.joints(who, f)
            for j, sd in enumerate('LR'):
                dip[i, j] = max(0., q.r - (J['wr' + sd] + B.unit(J['wr' + sd] - J['el' + sd]) * q.r * .72)[1])
        if dip.max() < .003:
            break
        K[:, 13] += dip[:, 0]
        K[:, 17] += dip[:, 1]
        P = AC.play(q, [(i / FPS, key(q, d), 'line') for i, d in enumerate(K)])
    P = _slacken(who, q, P, slack, c['rest'], LIE[name])
    lead = c['W'][:i0]
    if lead:                                              # the lead's own small twist fades out as he goes
        d0 = AC.M.logR(np.einsum('bij,bkj->bik', c['W'][i0]['R'], P[0]['R']))
        for i, f in enumerate(P[:8]):
            f['R'] = np.einsum('bij,bjk->bik', AC.M.expR(d0 * (1 - i / 8)), f['R'])
    F = [dict(f) for f in lead + P]
    down = float(t0 + T[0])
    F += [dict(F[-1]) for _ in range(int(1.0 * FPS))]     # dead still
    hits = [] if o['quiet'] else _thuds(H, t0)
    behind, front = [], []
    if c.get('things'):
        behind.append(_steps_drawn(c['things']))
    if c.get('slab'):
        behind.append(_slab(float(B.joints(who, c['W'][i0])['anR'][2]) + .05 * q.k + q.ball + .045 * q.k, q.k))
    if c.get('rug'):
        behind.append(_rug_drawn(i0, q.k))
    if c.get('chair'):
        behind.append(_chair_drawn(X[:, -1], i0, c['chair']['h']))
    for n, (t, frm, size, go) in enumerate(loose):
        at = i0 + int(math.ceil(t * FPS)) + 1
        if frm == 'eyes':
            for f in F[at:]:
                f['bare'] = True
        else:
            for f in F[:at]:
                f['held'] = {'R': dict(kind=o['drops'])}
        front.append(_loose(X[:, n], i0, at, o['drops'] if frm != 'eyes' else None, who))
    for f in F[i0:]:
        f['fall'] = True
    if name == 'faint':                                   # out cold: his eyes are shut from when his knees go (a plan's own face is laid under it: film_plan)
        for f in F[i0 + 10:]:
            f['shut'], f['ex'] = True, dict(f.get('ex', {}), blink=1.)
    if o['up']:
        F += _up(who, q, F[-1], back)
    return dict(F=F, behind=_all(*behind), front=_all(*front), hits=hits, down=down, rest=c['rest'], fell=i0, up=o['up'], mirror=True)


def _loose(X, i0, at, kind, who):
    def fn(S, G, i):
        if i < at:
            return
        x, y, a = X[min(i - i0, len(X) - 1)]
        if a > 90:
            return
        g = G['face']
        if kind:
            H = dict(G, handR=np.array([g * x, y]), near='R')
            FL.HELD[kind](S, H, 'R', dict(kind=kind, tilt=-g * math.degrees(a)))
            return
        k, c, s = G['k'], math.cos(a), math.sin(a)
        p = lambda u, v: (g * (x + (c * u - s * v) * k), y + (s * u + c * v) * k)                          # noqa: E731
        S.shape(S.tube(np.array([p(-.07, .008), p(.05, .008)]), np.array([.006, .006]) * k, end=True), B.face_of(G['s']).P.get('glasses', {}).get('c', (40, 40, 44)))
        S.shape(S.poly([p(.035, -.018), p(.065, -.018), p(.065, .02), p(.035, .02)]), (206, 216, 220))
    return fn


def _up(who, q, f0, back):
    """From wherever he lies: he gathers himself, then gets up as the kit does. Hands and feet go to their places over the floor, never through it."""
    U = (AC.rise if back else AC.get_up)(who)['F']
    lie = AC._floor_keys(q)[-1] if back else q.lie_front(0)
    a = AC.read(q, f0)
    dz = float(a['hip'][0] - lie['hip'][0])
    lie = {n: np.array(v, float) for n, v in lie.items()}
    for n in ('hip', 'L', 'R', 'hL', 'hR'):
        lie[n][0] += dz
    lie['onL'] = lie['onR'] = np.array([1.])
    a['knee'] = np.array([1.])

    def over(i, d):                                       # a hand on its way is lifted clear
        for h in ('hL', 'hR'):
            d[h][1] = max(d[h][1], q.r + .12 * q.k * math.sin(math.pi * min(1., i / FPS / .8)) * min(1., abs(lie[h][0] - a[h][0]) / .3))
    mix = AC.play(q, [(0, a), (.8, lie)], tweak=over)[1:]
    for i, f in enumerate(mix):                           # out of the slack: he comes back into himself over the first of it, his head last
        u_ = min(1., (i + 1) / 10.)
        u_ = u_ * u_ * (3 - 2 * u_)
        f['R'] = np.einsum('bij,bjk->bik', f0['R'], AC.M.expR(AC.M.logR(np.einsum('bji,bjk->bik', f0['R'], f['R'])) * u_))
        f.update(fall=True, limp=i < 12, loll=i < 4)
    U = [dict(f, root=np.asarray(f['root'], float) + [0, 0, dz]) for f in U]
    d0 = AC.M.logR(np.einsum('bij,bkj->bik', mix[-1]['R'], U[0]['R']))
    for i, f in enumerate(U[:7]):
        f['R'] = np.einsum('bij,bjk->bik', AC.M.expR(d0 * (1 - i / 7)), f['R'])
    return mix + U


def faults(d, who):
    """What is wrong with a finished fall, read off the drawing itself: [] or words."""
    out = []
    F = d['F']
    i = min(int(round((d['down'] + .6) * FPS)), len(F) - 1)
    G = AC.drawn(who, AC.face(F, 'right'), 'right')
    for j, w in ((i, 'lying'),) + (() if d.get('up') else ((len(F) - 1, 'at rest'),)):
        lo = lowest(G[j])
        if j == len(G) - 1 and under(G[j])[0] > .03:
            out.append(f'{w}: his back is {under(G[j])[0] * 100:.0f} cm off the floor')
        if lo > .025:
            out.append(f'{w}: he floats {lo * 100:.0f} cm over the floor')
        if lo < -.045:
            out.append(f'{w}: he is {-lo * 100:.0f} cm into the floor')
    x = np.array([np.r_[g['J']['P'][:2], g['anL'], g['anR'], g['handL'], g['handR']] for g in G])
    last = next((j for j in range(len(x)) if np.abs(x[j:] - x[-1]).max() < .02), 0) if not d.get('up') else 0
    if last / FPS > d['down'] + 1.4:
        out.append(f'he takes {last / FPS - d["down"]:.1f} s to lie still')
    return out


def parts(G):
    """How far each part that should lie on the floor is off it, metres (less than 0: in it), read off the drawing: his head, shoulders, bottom (or belly), both hands, both feet."""
    k, g = G['k'], G['face']
    side = 1 if G['J']['at'](B.SHY)[0] * g > G['J']['P'][0] * g else 2          # the side he lies on: 1 his front, 2 his back
    lo = lambda a, b: float(min(FL.body(G, [((FL._w(G, y)[side] * (1 if side == 1 else -1)) * g, y)])[0][1] for y in np.linspace(a, b, 6)))      # noqa: E731
    a, b = G['J']['at'](B.SHY), G['J']['P']
    o = 1 if a[0] > b[0] else -1
    x = a[0] + o * .07 * k
    r = B.hand_r(G['s']) * k
    out = dict(head=lowest(G, sorted((x, x + o * .4 * k))), shoulders=lo(.30, .44), hips=lo(-.02, .12))
    for sd in 'LR':
        out['hand' + sd] = float(G['hand' + sd][1] - r)
        f = [G[n + sd][0] for n in ('heel', 'ball')]
        out['foot' + sd] = lowest(G, (min(f) - .05 * k, max(f) + .05 * k), only=sd)
    return out


def lowest(G, xs=None, px=110, only=None, raw=False):
    """The lowest ink of a drawn person, metres over the floor (xs: only between these two places)."""
    c = G['J']['P'][0]
    S = FL.Sheet((int(4 * px), int(2.8 * px)), (c, 1.0), px, bg=(255, 0, 255))
    if only:
        FL._legs(S, G, only)
    else:
        (FL._person_on if raw else FL.person)(S, G)                      # raw: before the floor cuts him
    im = np.asarray(S.done()).astype(int)
    m = np.abs(im[..., :3] - [255, 0, 255]).sum(-1) > 90
    if xs is not None:
        x = c + (np.arange(im.shape[1]) - im.shape[1] / 2) / px
        m = m & ((x >= xs[0]) & (x <= xs[1]))
    y = np.nonzero(m.any(1))[0]
    if not len(y):
        return 0.
    y = y.max()
    h = 1.0 + im.shape[0] / px / 2                        # the sheet's top edge, metres up
    return h - (y + 1) / px


# ------------------------------------------------------------------------------------------------ looking
def _cell(a):
    text, who, i, H, wide, tall = a
    d = fall(text, who)
    F = AC.face(d['F'], 'right')
    i = min(i, len(F) - 1)
    from PIL import Image, ImageDraw
    G = FL.track(who, F[max(0, i - 6):i + 1] if i > 6 else F[:i + 1], view='right')[-1]
    k = H / tall
    J = [B.joints(who, f) for f in d['F'][d['fell']::4]]
    z = [j[n][2] for j in J for n in ('P', 'shL', 'anL', 'anR')]
    z += [2 * j['shL'][2] - j['P'][2] * 1.0 - (j['shL'][2] - j['P'][2]) * .5 for j in J]
    c = (min(z) + max(z)) / 2
    S = FL.Sheet((int(wide * k), H), (c, tall / 2 - .10), k, bg=(222, 214, 200))
    S.shape(S.poly([(c - 6, 0), (c + 6, 0), (c + 6, -1), (c - 6, -1)]), (188, 178, 162))
    if d['behind']:
        d['behind'](S, G, i)
    FL.shadow(S, G)
    FL.person(S, G)
    if d['front']:
        d['front'](S, G, i)
    im = Image.fromarray(np.asarray(S.done()))
    ImageDraw.Draw(im).text((4, 2), f'{text} {who} {i / FPS:.2f}', fill='black')
    return np.asarray(im)


def sheet(out, folk, falls, n=8, H=125, wide=3.2, tall=2.15, workers=4):
    from concurrent.futures import ProcessPoolExecutor
    from PIL import Image
    J = []
    with ProcessPoolExecutor(workers) as ex:
        D = list(ex.map(fall_, [(t, w) for t in falls for w in folk]))
        for (t, w), d in zip([(t, w) for t in falls for w in folk], D):
            a, b = max(0, d[0] - 2), d[1] + 8
            I = np.linspace(a, b, n).round().astype(int)
            J += [(t, w, int(i), H, wide * (1.6 if 'steps' in t else 1), tall * (1.6 if 'steps' in t else 1)) for i in I]
        P = list(ex.map(_cell, J, chunksize=2))
    w = max(p.shape[1] for p in P)
    P = [np.pad(p, ((0, 0), (0, w - p.shape[1]), (0, 0))) for p in P]
    Image.fromarray(np.vstack([np.hstack(P[r:r + n]) for r in range(0, len(P), n)])).save(out, quality=86)


def fall_(a):
    d = fall(*a)
    return d['fell'], int(d['down'] * FPS), d['hits'], faults(d, a[1])


if __name__ == '__main__':
    import blocks_people                                  # noqa: F401  (the cast)
    A = sys.argv[1:]
    folk = (A[2] if len(A) > 2 else 'm_average').split(',') if A[0] == 'sheet' else A[1].split(',')
    if A[0] == 'sheet':
        sheet(A[1], folk, A[3].split(';') if len(A) > 3 else list(FALLS))
    else:
        from concurrent.futures import ProcessPoolExecutor
        J = [(t, w) for t in (A[2].split(';') if len(A) > 2 else FALLS) for w in folk]
        with ProcessPoolExecutor(4) as ex:
            for (t, w), r in zip(J, ex.map(fall_, J)):
                print(f'{w:12} {t:12} falls {r[0] / FPS:.2f} down {r[1] / FPS:.2f} thuds {r[2]} ' + ('FAULT ' + '; '.join(r[3]) if r[3] else 'ok'))
