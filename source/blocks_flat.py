#!/usr/bin/env python3
"""MAP  blocks_flat: the body kit's people as FLAT DRAWINGS (Sam, 23 Dec: "the kits need to be built according to the 2D nature of the house style").

A person is four drawings, front, side, back and turned a little towards us (rule 38). Limbs are flat shapes jointed in the picture. The solid body of
blocks_body is never drawn: it only says how long the bones are, when things move, where the weight is and where a planted foot stands.

  plan(who, F, cam) .... which drawing each picture uses, and the one square-on turn held for as long as that drawing is (so a planted foot stays)
  track(who, F, cam) ... every picture of a move laid flat (x to the right, y up, metres); flat() does one
  Sheet ................ the page: shape() one flat colour with one even line, join() where a shape grows out of another with no line
  person(sheet, G) ..... legs, shoes, body with its drawn clothes, arms and circle hands, the traced head; back to front in the order for that view
  chair(sheet, **seat_of(G)) .... a flat chair, side or front, under whoever sits in drawing G
  G['seam'] ............ after person(): where each hanging sleeve's inner line stopped (share of the upper arm) and how far it bends out
  proportions(who) ..... height in heads, trunk, legs, shoulders and any fault against the size Sam picked (note 5: no puppets)
  frame['turned'] = 1 | -1 . turned a little towards us, facing the right or the left of the picture (_inward; in a plan: `faces left, turned in`): the front drawing slid the way he faces, flat; standing only
  Clothes, each with its own front, side and back: suit (_side_suit, _collar), school robe (_robe), Thor's armour and cape (_side_armour, _cape), The Patriot's
  jacket (_side_bomber, _stand, _badge, _cargo). Robes and capes hang from _skirt and trail by 'sway' (_sway); long hair lies over the arms (_hair_over).

The drawn clothes are blocks_wear's designs, the head is blocks_face's, both unchanged. Test sheets and clips: notes/learn/body-kit/flat.py.
"""
import copy
import math
import sys

import cv2
import numpy as np

import blocks_body as B
import houseline
import rustic
from blocks_body import INK, SG, YS, dk, rad

VIEWS = {'front': 0, 'right': 90, 'left': -90, 'back': 180}     # which way the body faces in the picture
LAP = .40                                                       # somebody sat facing us, seen from a little higher so that his lap shows: f['tip'] (film_plan gives it to everybody sat facing us; Sam, 2 Jan, Hegseth on the desk: "needs a lap. Currently his torso just meets his legs in a flat way")
TIP = .17                                                       # we look very slightly down: what is nearer sits a touch lower
FAR = 1.                                                        # the far arm and leg: the same flat colour (no darker side: Sam, 14 Nov)
SEAM_SIDE = .190                                                # the same from the side
SEAM = .255                                                     # how far below the shoulder's point a hanging sleeve's inner line stops, metres
JOINT = (.165, .235), (1.15, 1.04)                                                  # front and back, the shoulder joint's distance from the spine beside the solid body's: narrow people gain most, broad ones hardly (or their heads look tiny: Sam, 23 Dec)
CHEST = .73                                                     # how wide the chest is beside the shoulders, sleeves and all: the arms hang OUTSIDE it (nine cartoon suits and a real one: .67 to .80; ours was .92 to 1.0, so the joint sat inside the chest)
LEAN = (3.5, 6.)                                                # how far out each hanging upper arm leans, degrees: the two are never the same (references/shoulders: 2 to 7; ours was 11.5 on both)
SET_BACK = .026                                                 # side on, the shoulder sits this far behind the middle of the chest: the sleeve covers the back half of the coat, not its front
SIDE = dict(m=(.65, .73, .68), f=(.85, .86, .67), child=(.74, .82, .74))      # how deep a body is from the side beside how wide it is drawn from the front, at the chest, waist and hips (6,068 measured people, clothes allowed for: references/anatomy; ours were .77, .82, .81): one rule for every build, so front and side are the same person. A child under about 12 is rounder: 7,119 measured children
LINE = .0030                                                    # the pen, metres
PEN = .5                                                        # every line's thickness, bodies and faces alike (Sam, 23 Dec: "Thinnest is superior by far"; 1 was the first, thicker pen)
wrap = lambda a: (a + 180) % 360 - 180
GARB = {}                                                       # garments kept in files of their own (blocks_dd_a ...): design name -> dict(side=fn(S, G, m), collar=fn(S, G, n, q), arm=fn(S, G, sd, Sh, path, rr, t, m)), each optional
FINGER = None                                                   # blocks_poses.finger: the pointing hand
CHEST_WIDE = set()                                              # kinds as wide as a chest (cards, a binder): seen from behind they are laid down before the arms and the back that hide them
HELD = {}                                                       # things held or worn on an arm: kind -> fn(S, G, sd, how), drawn over the hand; a person's s['held'] or a frame's F['held']: {'R': dict(kind='hammer')}
_garb = lambda s: GARB.get(s.get('design', s['wear']), {})
SAME = {}                                                        # the last heads drawn, each with all that decides it to the last dot: asked for again, they are not drawn again
HEADS = None                                                    # a dict here (blocks_crowd): small heads far off are drawn once for each pose to the nearest 2 degrees and used again
KIT = {}      # garments drawn in a film's own file (blocks_dd_b.py ...): CAST 'kit' (or 'wear') -> dict of what it draws itself, all may be left out: paint(S, G, m) on the body
              # in any view, collar(S, G), arm(S, G, sd, path, rr, m) over the sleeve, held(S, G, sd) laid over the hand, own=True: a sleeve of another colour than the chest,
              # cover=True: the sleeve hides the chest's panels under it, leg(S, G, sd, path, rr, m) over the trouser leg, behind(S, G) before anything else of him (a tail),
              # over(S, G) after everything


def _kit(s, what):
    return KIT.get(s.get('kit') or s['wear'], {}).get(what)


# ------------------------------------------------------------------------------------------------ which drawing
def _yaw(R):
    """Which way a block faces: from ear to ear, so that looking down does not turn it round."""
    return math.degrees(math.atan2(-R[2, 0], R[0, 0]))


def nearest(a, was=None, slack=0):
    """The drawing for a body turned a degrees from the lens; the one in use is kept until it is clearly wrong."""
    v = min(VIEWS, key=lambda n: abs(wrap(a - VIEWS[n])))
    return was if was and abs(wrap(a - VIEWS[was])) < 45 + slack else v


def plan(who, F, cam=0., view=None, least=6):
    """[dict(view, turn, pivot, head)] a picture. cam: the way the camera looks at them (degrees), view: hold this drawing throughout."""
    n = len(F)
    ch = np.unwrap([rad(_yaw(f['R'][B.B['pelvis']]) * .5 + (_yaw(f['R'][B.B['pelvis']]) + wrap(_yaw(f['R'][B.B['chest']]) - _yaw(f['R'][B.B['pelvis']]))) * .5) for f in F])
    ch = np.degrees(ch) - cam
    sq = [f.get('sq') for f in F]                                   # blocks_acts: a body that tips right over says itself which way it faces (its own turn cannot be read off a back that lies level)
    if None not in sq:
        ch = np.array(sq, float) - cam
    V, w = [], None
    X = np.array([f['root'] for f in F], float)
    for i, a in enumerate(ch):
        a = wrap(a)
        q = X[min(n - 1, i + 8)] - X[max(0, i - 8)]
        if np.hypot(q[0], q[2]) > .35 and 25 < abs(a) < 155:            # walking across the picture, however slantwise, is drawn from the side
            w = view or ('right' if a > 0 else 'left')
        else:
            w = view or nearest(a, w, 18)
        V.append(w)
    i = 0                                                       # a drawing shown for a moment only is a flicker: it is skipped
    while i < n:
        j = i
        while j < n and V[j] == V[i]:
            j += 1
        if j - i < least and i and j < n:
            V[i:j] = [V[i - 1]] * (j - i)
        i = j
    out, i = [None] * n, 0
    while i < n:
        j = i
        while j < n and V[j] == V[i]:
            j += 1
        a = VIEWS[V[i]] + 360 * round((ch[i:j].mean() - VIEWS[V[i]]) / 360)
        mid = float(np.median(ch[i:j]))
        P = np.mean([f['root'] for f in F[i:j]], 0)
        h = None
        for q in range(i, j):
            hy = wrap(_yaw(F[q]['R'][B.B['head']]) - np.degrees(rad(ch[q])) - cam) if None in sq else 0.
            h = 0 if abs(hy) < (62 if h in (0, None) else 38) else 90 * int(np.sign(hy))
            dv = ch[q] - mid                                       # turning on the spot, the drawing stays square until the next one takes over
            out[q] = dict(view=V[i], turn=a - mid - cam - (dv - float(np.clip(dv, -14, 14))), pivot=P, head=h, look=float(np.clip(hy / 40, -1, 1)) if h == 0 else 0.)
        i = j
    return out


# ------------------------------------------------------------------------------------------------ the joints, laid flat
def _tilt(R, side):
    """How far a block of the trunk leans over in the picture (degrees, + to the right)."""
    up = R[:, 1]
    return math.degrees(math.atan2(up[0], up[1]))


def flat(who, f, p):
    v = p['view']
    inn = float(np.sign(f.get('turned', 0))) if v == 'front' else 0.      # turned a little towards us: +1 he faces the right of the picture, -1 the left
    T = B.Ry(p['turn'] + inn * INWARD)
    F2 = dict(f, R=np.einsum('ij,njk->nik', T, f['R']), root=T @ (np.asarray(f['root'], float) - p['pivot']) * [1, 1, 1] + p['pivot'])
    J = B.joints(who, F2)
    st = J['s'].get('stoop')
    if st and f.get('sq') is None:                                   # an older back: the chest leans forward a little and the head is held up in front of it
        R = F2['R'] = np.array(F2['R'])
        c = B.B['chest']
        c0 = R[c].copy()
        R[c] = c0 @ B.Rx(st)
        R[B.B['abdomen']] = R[B.B['abdomen']] @ B.Rx(-st * .15)
        for n in ('clavL', 'clavR'):
            R[B.B[n]] = R[c] @ c0.T @ R[B.B[n]]
        R[B.B['neck']] = R[B.B['neck']] @ B.Rx(st * 1.3)
        J = B.joints(who, F2)
    s, k = J['s'], J['k']
    side = v in ('right', 'left')
    tip = 0. if side else f.get('tip', TIP)                          # f['tip']: someone sat facing us is seen from a little higher, so that his lap shows (blocks_crowd.seats)
    z0 = J['P'][2]
    if tip and f.get('ahead') is not None:                           # up off a seat, or on his way (blocks_poses.rise): his feet stay on the spot of floor they had when he sat, in front of the seat and so lower in the picture
        ah = float((T @ np.asarray(f['ahead'], float))[2])
        z0 = ah - f.get('sat_tip', LAP if v == 'front' else TIP) * ah / tip
    if tip and f.get('slid'):                                        # leaning back (blocks_poses.sit): his hips are forward on the seat, so lower in the picture; the seat itself has not moved
        z0 = z0 - float((T @ np.array([0., 0., f['slid']]))[2])
    pt = lambda q: np.array([q[0], q[1] - tip * (q[2] - z0)])
    G = dict(who=who, s=s, k=k, J=J, z0=z0, view=v, side=side, face=1 if v != 'left' else -1, p=p, tip=tip, act=f.get('sq') is not None, turned=inn)      # act: off his seat, down on the floor or climbing (blocks_acts)
    # the spine in the picture, and which way is across it
    sp = np.stack([J['sp'][:, 0], J['sp'][:, 1] - tip * (J['sp'][:, 2] - z0)], 1)
    if not side:                                                     # leaning to us or away the trunk is drawn a little shorter, never folded up (guides 5: the head never dips far), but for f['fold']: doubled over with laughter on purpose (Auld Lang Syne, blocks_auld_blessed.hysterics)
        d3 = np.diff(J['sp'], axis=0)
        L = np.linalg.norm(d3, axis=1)
        tb = tip * (1 - min(1., f.get('back', 0.) / 12.))                # (leaning back he is drawn as from his own level: seen from above the trunk would look longer, and it did not show at all)
        dy = np.maximum(d3[:, 1] - tb * d3[:, 2], f.get('fold', .84) * np.sqrt(np.maximum(L ** 2 - np.minimum(np.abs(d3[:, 0]), .5 * L) ** 2, 0)))
        i0 = int(np.argmin(abs(YS)))
        y = np.r_[0, np.cumsum(dy)]
        sp = np.stack([sp[:, 0], y - y[i0] + pt(J['P'])[1]], 1)
    G['sp'] = sp
    # shoulders and hips are square on: across the spine in front and back, one behind the other from the side
    sh = _on(G, B.SHY + .012)
    for sd, sg in SG.items():
        o = 1 if v == 'front' else -1
        lift = J['sh' + sd][1] - np.interp(B.SHY + .012, YS, J['sp'][:, 1])
        if side:
            G['sh' + sd] = sh[0] + [np.clip((J['sh' + sd][0] - sh[0][0]) * .8, -.07, .07) - (0. if G['act'] else SET_BACK * k * G['face']), np.clip(lift, -.02, .09)]
            G['hip' + sd] = pt(J['P']) + [np.clip((J['hip' + sd][0] - J['P'][0]) * .6, -.03, .03), 0]
        else:
            q = 1. if not inn else SHOULDERS[0 if o * sg * inn < 0 else 1]       # turned in, both shoulders and both hips come nearer the middle
            G['sh' + sd] = sh[0] + sh[1] * o * sg * _joint(s) * k * q + [0, np.clip(lift, -.045, .09)]
            G['hip' + sd] = pt(J['P']) + [o * sg * s['hipx'] * k * (HIPS if inn else 1.), 0]
        for a, b, c, L1, L2, e in (('sh', 'el', 'wr', s['uarm'], s['farm'], 0), ('hip', 'kn', 'an', s['thigh'], s['shin'], 1)):
            G[b + sd], G[c + sd] = _limb(G, sd, a, b, c, L1 * k, L2 * k, e)
        an, h, bl = pt(J['an' + sd]), pt(J['heel' + sd]), pt(J['ball' + sd])
        G['an' + sd], G['heel' + sd], G['ball' + sd] = an, h, bl
        if inn:                                                      # a hanging arm hangs: seen partly from the side it would point ahead of him; one that is raised or points stays where it was put
            A, L = G['sh' + sd], (s['uarm'] + s['farm']) * k
            q = 1 - HANGS * float(np.clip(((A - G['wr' + sd])[1] / L - .55) / .3, 0, 1))
            for j in ('el', 'wr'):
                G[j + sd] = np.array([A[0] + (G[j + sd][0] - A[0]) * q, G[j + sd][1]])
        elif not side:
            _flow(G, sd)
        w, e = G['wr' + sd], G['el' + sd]
        G['hand' + sd] = w + B.unit(w - e) * B.hand_r(s) * k * .72
        G['z' + sd] = float(J['palm' + sd][2] - np.interp(.30, YS, J['sp'][:, 2]))     # in front of the chest or behind it
    G['near'] = 'L' if v == 'left' else 'R'
    if side and f.get('back') and not f.get('four') and f.get('legs') != 'crossed':      # leaning back, the far leg never shows behind the near one: it was a dark spike behind his knee
        far = 'L' if G['near'] == 'R' else 'R'
        for j in ('hip', 'kn', 'an', 'heel', 'ball'):                  # (knees together, the far foot a little further out)
            G[j + far] = G[j + G['near']] + [(0. if j in ('hip', 'kn') else .040) * k * G['face'], 0]
    for sd in 'LR':
        G['lap' + sd] = _lap(G, sd) if not G['act'] and sd not in f.get('placed', ()) else np.zeros(2)       # blocks_acts puts its hands itself; f['placed']: a hand on a desk or a rail is not in his lap (it dragged
                                                                                                             # a typing hand 8 cm down off the keys: Patriots 2, 25 Dec)
    if f.get('arms'):                                              # a hand put somewhere by name: folded, at the chin, on a desk (blocks_poses)
        import blocks_poses
        arms_ = blocks_poses.reach_seat(G, f['arms'])
        if f.get('on_lap'):
            import blocks_laps
            arms_ = blocks_laps.arms(G, arms_)
        blocks_poses.lay(G, arms_)
    if v == 'front':
        lv = lambda d: float(np.hypot(d[0], d[2])) if d[2] > 0 else 0.      # noqa: E731  how level a thigh lies, whichever way it points (turned in with one knee over the other, it points half across: only its share towards us was counted, and the coat hung as if he stood)
        fw = np.mean([np.clip(lv((J['kn' + sd] - J['hip' + sd]) / (s['thigh'] * k)), 0, 1) for sd in 'LR'])
        G['sat'] = float(np.clip((fw - .55) / .30, 0, 1))              # 0 standing, 1 sat facing us
    if v == 'back' and not G['act']:
        fw = np.mean([np.clip(((J['hip' + sd] - J['kn' + sd]) / (s['thigh'] * k))[2], 0, 1) for sd in 'LR'])
        G['satb'] = float(np.clip((fw - .55) / .30, 0, 1))             # the same, sat with his back to us
    return G


HANG_IN = .8                                                    # how much of an arm's extra lean out is taken back when it hangs


def _easy(G):
    """The arm that hangs a little looser and further out: nobody stands as a mirror image, and not everybody is easier on the same side."""
    w = G['who'] if isinstance(G['who'], str) else str(G['who'].get('who', ''))
    return 'LR'[sum(map(ord, w)) % 2]


def _flow(G, sd):
    """A hanging arm leaves the shoulder outwards, its elbow a little out from the body and the forearm coming back in (Sam, 23 Dec: "the arm needs to
    flow outwards from the shoulder a bit more"; guides/figure-rig.md 2). An arm that is raised, or reaches across the body, is left where it was put."""
    k, s, A, E, Wr = G['k'], G['s'], G['sh' + sd], G['el' + sd], G['wr' + sd]
    c, ax, _ = _on(G, .30)
    out = 1. if (A - c) @ ax > 0 else -1.
    L = (s['uarm'] + s['farm']) * k
    low = np.clip(((A - Wr)[1] / L - .55) / .3, 0, 1)                   # hanging, not raised
    aside = np.clip((((Wr - c) @ ax) * out / k - .10 * s['wide']) / .06, 0, 1)   # beside him, not across him
    w = float(low * aside)
    if w <= 0:
        return
    rot = lambda v, a: np.array([v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a)])
    now = math.degrees(math.atan2((E - A) @ ax * out, -(E - A)[1]))       # how far out the upper arm already leans
    easy = sd == _easy(G)
    lean = LEAN[1 if easy else 0] + s.get('round', 0.) * .8               # 'round': a big middle pushes the arms further out (degrees)
    a = rad((lean - now) * w * (1. if now < lean else HANG_IN * float(np.clip((32 - now) / 14, 0, 1)))) * out      # (an arm held well out on purpose stays out)
    fore = math.degrees(math.atan2((Wr - E) @ ax * out, -(Wr - E)[1]))
    want = (-3.5 if easy else -.5) + s.get('round', 0.) * .3               # the forearm comes back in, a touch more on the easier side
    b = rad((want - fore) * w * (float(np.clip((fore + 26) / 14, 0, 1)) if fore < want else HANG_IN * float(np.clip((32 - fore) / 14, 0, 1)))) * out
    E2 = A + rot(E - A, a)
    G['el' + sd], G['wr' + sd] = E2, E2 + rot(Wr - E, b)


def _lap(G, sd):
    """Sat down, how far a hand must move to rest on the lap: it never sinks in or hangs beside it."""
    k, g, s, J = G['k'], G['face'], G['s'], G['J']
    r = B.hand_r(s) * k
    h, H, K = G['hand' + sd], G['hip' + sd], G['kn' + sd]
    lk = .35 + .65 * s['limb']
    if G['side']:
        H, K = G['hip' + G['near']], G['kn' + G['near']]
        th, L = B.unit(K - H), np.linalg.norm(K - H)
        up = np.array([-th[1], th[0]]) * g
        a, b = float((h - H) @ th), float((h - H) @ up)
        w = np.clip((th[0] * g - .72) / .2, 0, 1) * np.clip(a / (.05 * k), 0, 1) * np.clip((L + .10 * k - a) / (.06 * k), 0, 1)
        want = np.interp(np.clip(a / L, 0, 1), [0, .5, 1], [.090, .080, .062]) * k * lk + r * .84
        return up * max(0., want - b) * w
    if G['view'] == 'front':
        w = float(np.clip((((J['kn' + sd] - J['hip' + sd]) / (s['thigh'] * k))[2] - .60) / .3, 0, 1))
        top = max(H[1], K[1]) + .045 * k
        w *= float(np.clip((top + .20 * k - h[1]) / (.10 * k), 0, 1) * np.clip((G['z' + sd] + .02) / .08, 0, 1))
        to = np.array([K[0] + np.clip(h[0] - K[0], -.03 * k, .03 * k), min(H[1], K[1]) + .075 * k])
        return (to - h) * w
    return np.zeros(2)


def _lay_hand(G, sd, d):
    """Move a hand by d and bend the arm to follow."""
    if np.linalg.norm(d) < 1e-4:
        return
    A, k, s, g = G['sh' + sd], G['k'], G['s'], G['face']
    r = B.hand_r(s) * k * .72
    l1, l2 = np.linalg.norm(G['el' + sd] - A), np.linalg.norm(G['wr' + sd] - G['el' + sd]) + r
    e = G['hand' + sd] + d
    v = e - A
    if not G['side']:
        c = max(1., np.linalg.norm(v) / (.985 * (l1 + l2)))
        l1, l2 = min(l1 * c, s['uarm'] * k), min(l2 * c, s['farm'] * k + r)
    n = min(np.linalg.norm(v), (l1 + l2) * .9995)
    n = max(n, abs(l1 - l2) * 1.001)
    x, u = (l1 * l1 - l2 * l2 + n * n) / (2 * n), B.unit(v)
    q = np.array([-u[1], u[0]])
    was = G['el' + sd] - A
    q = q if (q @ was if not G['side'] else -q[0] * g) > 0 else -q     # the elbow stays on the side it was
    E = A + u * x + q * math.sqrt(max(0., l1 * l1 - x * x))
    H = A + u * n
    G['el' + sd], G['hand' + sd], G['wr' + sd] = E, H, H - B.unit(H - E) * r


def track(who, F, cam=0., view=None):
    """Every picture of a move laid flat. A hand settles onto the lap over a few pictures, never in one."""
    P = plan(who, F, cam, view)
    out = [flat(who, f, p) for f, p in zip(F, P)]
    for sd in 'LR':
        D = np.array([g['lap' + sd] for g in out])
        V = [g['view'] for g in out]
        i = 0
        while i < len(out):
            j = i
            while j < len(out) and V[j] == V[i]:
                j += 1
            e = np.pad(D[i:j], ((6, 6), (0, 0)), 'edge')
            m = np.linalg.norm(e, axis=1)
            top = np.array([e[max(0, q - 3):q + 4][np.argmax(m[max(0, q - 3):q + 4])] for q in range(len(e))])
            w = np.hanning(9)[1:-1]
            w /= w.sum()
            q = np.stack([np.convolve(top[:, c], w, 'same') for c in (0, 1)], 1)[6:-6]
            for a in range(i, j):
                _lay_hand(out[a], sd, q[a - i])
            i = j
    _sides(out)
    _sway(out)
    if out and out[0]['s'].get('cloth'):                                # someone whose cloth is his own (Doom's cloak)
        out[0]['s']['cloth'](out)
    return out


def _sway(out, fps=24.):
    """How far the hem of a robe or cape trails and swings (metres in the picture): a soft weight pulled along by the hips, never a jump."""
    if not out or not (out[0]['s'].get('cape') or out[0]['s'].get('robe') or out[0]['s'].get('skirt')):
        return
    x = np.array([g['J']['P'][0] for g in out])
    act = all(g['act'] for g in out)                                 # someone ducking, hit or dancing (an act): the cloth hangs from the shoulders, so it feels them too
    if act:
        x = .45 * x + .8 * np.array([g['J']['at'](B.SHY)[0] for g in out])
    v = np.clip(np.gradient(x) * fps, -2.6 if act else -2., 2.6 if act else 2.) if len(x) > 1 else np.zeros(1)
    e = np.pad(v, 4, 'edge')
    v = np.convolve(e, np.hanning(11)[1:-1] / np.hanning(11).sum(), 'valid')
    a = .15 if out[0]['s'].get('cape') else .07 if out[0]['s'].get('robe') else .030 * min(1., .3 + 14 * out[0]['s']['skirt'].get('flare', 0))
    s, d, w, z = -a * v[0], 0., 2 * math.pi * 1.0, .55
    for g, q in zip(out, v):
        for _ in range(4):
            d += (w * w * (-a * q - s) - 2 * z * w * d) / (4 * fps)
            s += d / (4 * fps)
        g['sway'] = float(s)


def _limb(G, sd, a, b, c, l1, l2, leg):
    """The middle joint and the end of a limb in the picture. Bones keep their length seen from the side; front on, one that points at us is drawn shorter,
    never longer (guides/figure-rig.md 3)."""
    J, tip, z0 = G['J'], G['tip'], G['z0']
    pt = lambda q: np.array([q[0], q[1] - tip * (q[2] - z0)])
    A, m, e = G[a + sd], pt(J[b + sd]), pt(J[c + sd])
    m, e = m + (A - pt(J[a + sd])) * (0 if leg else 1), e + (A - pt(J[a + sd])) * (0 if leg else 1)
    if G['side'] and leg and J['F'].get('floor_sat') == 'floor':     # cross-legged, seen from the side: the near knee points at us
        return m, e
    if G['side'] and J['F'].get('limp'):                            # blocks_falls: a slack limb lies out over the floor towards us or away, and is drawn as short as it looks
        return m, e
    if G['side'] and leg or G['side'] and not G['act'] and np.linalg.norm(e - A) > .55 * (l1 + l2):   # (an act's arm is drawn where its elbow is, so it can swing across)
        d = e - A
        if not leg:                                                # an arm reaching partly to us or away is drawn shorter, never bent more than it is
            c3 = np.clip(np.linalg.norm(d) / (np.linalg.norm(J[c + sd] - J[a + sd]) + 1e-9), .72, 1)
            l1, l2 = l1 * c3, l2 * c3
        n = min(np.linalg.norm(d), (l1 + l2) * .9995)
        x = (l1 * l1 - l2 * l2 + n * n) / (2 * n)
        u = B.unit(d)
        q = np.array([-u[1], u[0]])                                # knees go forward, elbows back
        q *= (1 if q[0] * G['face'] > 0 else -1) * (1 if leg else -1)
        if not leg and abs(q[0]) < .5:                             # an arm held out level: the elbow hangs
            q = np.array([-u[1], u[0]]) * (-1 if u[0] > 0 else 1)
        if G['act'] and abs((m - A) @ q) > .010 * G['k']:            # an act says itself which way a knee or elbow bends (sat on the floor with the knees up, a hand pushed in under the chest)
            q = q * (1 if (m - A) @ q > 0 else -1)
        h = math.sqrt(max(0., l1 * l1 - x * x))
        return A + u * x + q * h, (A + u * n if not leg else e)
    lo = .30 if leg else .40
    out = []
    P0 = A
    prev = np.array([0, -1.])
    for q0, q1, L in ((A, m, l1), (m, e, l2)):
        d = q1 - q0
        n = np.linalg.norm(d)
        w = np.clip(n / (.35 * L), 0, 1)
        u = B.unit(B.unit(d) * w + prev * (1 - w)) if n > 1e-6 else prev
        P0 = P0 + u * np.clip(n, lo * L, L)
        out.append(P0)
        prev = u
    if leg:                                                        # the planted ankle is where it is; the knee lies between
        out = [m, e]
    return out


def _on(G, y):
    """(the spine's point at height y, across it to the right, up it)."""
    sp, k = G['sp'], G['k']
    yy = np.clip(y, YS[0], YS[-1])
    p = np.array([np.interp(yy, YS, sp[:, 0]), np.interp(yy, YS, sp[:, 1])])
    a, b = np.clip(yy - .07, YS[0], YS[-1]), np.clip(yy + .07, YS[0], YS[-1])
    up = B.unit([np.interp(b, YS, sp[:, 0]) - np.interp(a, YS, sp[:, 0]), np.interp(b, YS, sp[:, 1]) - np.interp(a, YS, sp[:, 1])])
    return p + up * (y - yy) * k, np.array([up[1], -up[0]]), up


def body(G, pts):
    """Points drawn on the standing body (x across to the right in the picture, y up from the hips; metres) where the body is now."""
    out = []
    for x, y in np.asarray(pts, float):
        p, ax, up = _on(G, y)
        out.append(p + ax * (_inward(G, x, y) if G.get('turned') else x) * G['k'])
    return np.array(out)


# Turned a little towards us (Sam, 25 Dec, the shop queue: "everyone turned slightly inwards"). A fourth FLAT drawing, made from the front one: everything drawn on the body slides across it the way he
# faces, most in the middle and nothing at the edges, and the body is as narrow as his own depth makes it. No solid is turned and nothing is shaded. Every garment is laid by body(), so every garment has it.
INWARD = 27.                                                    # how far round he is, degrees: ONE turn for the whole person, the head's own (blocks_face.TURNED). Until 29 Dec each part had its own, set by eye: the head 27, the feet 38, the trunk as narrow as at 48, the hips as at 52, so
#                                                                 a turned person was a thinner one under the same head (Sam: "tell me that those are the same faces and body dimensions, just turned"). How wide each height comes out is worked out from that person's own width and depth (_inward)
HANGS = .62                                                     # how much of a hanging arm's reach ahead of him is taken back
SHOULDERS, HIPS = (math.cos(math.radians(INWARD)),) * 2, math.cos(math.radians(INWARD))      # the near and the far shoulder's distance from the spine, and the hips', beside the front drawing's


def _inward(G, x, y, h=None):
    """Where a point of the front drawing (x across, y up; metres of a size-1 body) is when he is turned in."""
    if 'half' not in G:
        ys = np.linspace(-.12, .43, 23)
        n = _neck_w(G) * 1.18
        G['half'] = np.r_[ys, .475, .505, .60], np.r_[[_w(G, q)[0] for q in ys], (_w(G, .43)[0] + 2 * n) / 3, n, n]
        c_, s_ = math.cos(math.radians(INWARD)), math.sin(math.radians(INWARD))
        R = np.array([_w(G, q) for q in ys])                       # his half width, and how far his front and back stand from the middle, at each height
        wide = [np.hypot(c_, s_ * (f + b) / (2 * w)) for w, f, b in R]       # an oval as wide and as deep as he is, turned
        part = s_ / math.sin(math.radians(27.))                    # the collar's own numbers were measured at 27 degrees: a man turned less has them less, or the knot slides off the tie (Trump, This Again: Sam, 2 Jan)
        G['oval'] = np.r_[ys, .475, .505, .60], np.r_[wide, [wide[-1], 1 - .03 * part, 1 - .03 * part]], np.r_[[min(s_ * f / w, .46 * q) for (w, f, _), q in zip(R, wide)], [.36 * part, .34 * part, .34 * part]]
    h, d = h or float(np.interp(max(y, .0), *G['half'])), G['turned']
    narrow, across = (float(np.interp(y, G['oval'][0], G['oval'][i])) for i in (1, 2))      # how wide he is there beside the front drawing; how far his middle line goes, share of the half width
    u = x * d / h                                                 # + the way he faces
    c = min(1., max(-1., u))
    if G['s']['wear'] == 'armour':                               # a bare neck is round: its sides stay where they are, only what is on the chest goes round
        across *= float(np.clip((.525 - y) / .025, 0, 1))
    return d * h * (narrow * u + across * (1 - c * c))


# ------------------------------------------------------------------------------------------------ the page
class Sheet:
    """A picture drawn three times too big. at: the point of the world in its middle; px: dots a metre when finished."""

    def __init__(self, size, at, px, bg=(203, 208, 199), ss=3, line=LINE):
        self.W, self.H, self.ss = size[0] * ss, size[1] * ss, ss
        self.px, self.at = px * ss, np.asarray(at, float)
        self.im = np.full((self.H, self.W, 3), bg, np.uint8) if not isinstance(bg, np.ndarray) else cv2.resize(bg, (self.W, self.H), interpolation=cv2.INTER_CUBIC)
        self.lw = houseline.nib(self.px * line / LINE, ss)              # never so fine that it breaks up when people are small

    again = ()                                                          # these parts of somebody already in the picture, drawn once more over a thing in front of them ('armR',)
    twice = False                                                       # an arm of theirs is drawn again later: the same way of telling the parts both times, or its ripple differs and its line shows double
    whole = {}                                                          # person(): {'armR': the exact dots of that part, its line and all}, for an arm laid over a thing
    alone = None                                                        # person(): the dots painted, whatever their colour, while a trial drawing is made
    lab = None                                                          # follow(): which part of a person painted each finished dot (flatsolid.py)

    def follow(self):
        self._was = np.ascontiguousarray(self.im[self.ss::2 * self.ss, self.ss::2 * self.ss])       # every second finished dot is enough, four times as fast
        self.lab, self.names = np.zeros(self._was.shape[:2], np.uint8), []

    def labels(self):
        """lab for every finished dot."""
        h, w = self.H // self.ss, self.W // self.ss
        a = np.repeat(np.repeat(self.lab, 2, 0), 2, 1)
        return np.pad(a, ((0, max(0, h - a.shape[0])), (0, max(0, w - a.shape[1]))), mode='edge')[:h, :w]

    def did(self, name):
        """Everything painted since the last call belongs to `name` ('body', 'legs', 'armL', 'head' ...). Nothing at all unless follow() was called."""
        if self.lab is None:
            return
        now = np.ascontiguousarray(self.im[self.ss::2 * self.ss, self.ss::2 * self.ss])
        ch = cv2.inRange(cv2.absdiff(now, self._was), (0, 0, 0), (0, 0, 0)) == 0
        if name not in self.names:
            self.names.append(name)
        self.lab[ch] = self.names.index(name) + 1
        self._was[ch] = now[ch]
        if self.alone is not None:                                  # person(): each part on a clean sheet, so a black sleeve on a black coat is still a sleeve
            new = rustic._changed(self.im, np.full_like(self.im, NOBODY))
            self.alone |= new
            for q, m in self.whole.items():                         # each part asked for (draw's `only`), dot for dot: what is painted over it later is not it
                m[:] = m | new if q == name else m & ~new
            self.im[:] = NOBODY
            self._was[:] = NOBODY

    def pt(self, p):
        p = np.asarray(p, float)
        return np.stack([self.W / 2 + (p[..., 0] - self.at[0]) * self.px, self.H / 2 - (p[..., 1] - self.at[1]) * self.px], -1)

    def mask(self):
        return np.zeros((self.H, self.W), np.uint8)

    def poly(self, p, m=None):
        m = self.mask() if m is None else m
        cv2.fillPoly(m, [np.round(self.pt(p) * 16).astype(np.int32)], 255, cv2.LINE_8, 4)
        return m

    def disc(self, c, r, m=None):
        m = self.mask() if m is None else m
        cv2.circle(m, tuple(np.round(self.pt(c) * 16).astype(int)), int(round(r * self.px * 16)), 255, -1, cv2.LINE_8, 4)
        return m

    def tube(self, path, r, m=None, start=True, end=False):
        """A limb: discs along a path and what lies between them; a cut end is square."""
        m = self.mask() if m is None else m
        path, r = np.asarray(path, float), np.asarray(r, float)
        d = np.gradient(path, axis=0)
        d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
        nn = np.stack([-d[:, 1], d[:, 0]], 1)
        a, b = path + nn * r[:, None], path - nn * r[:, None]
        for i in range(len(path) - 1):
            cv2.fillConvexPoly(m, cv2.convexHull(np.round(self.pt(np.array([a[i], a[i + 1], b[i + 1], b[i]])) * 16).astype(np.int32)), 255, cv2.LINE_8, 4)
        L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
        for i in range(len(path)):
            if (start or L[i] > r[i]) and (end or L[-1] - L[i] > r[i]):
                self.disc(path[i], r[i], m)
        return m

    def stroke(self, q, w=1., col=INK, hide=None, clip=None, closed=False):
        """One pen line through dots of the picture. hide: where it is not drawn; clip: only there."""
        q = np.asarray(q, float)
        lo, hi = np.floor(q.min(0) - 6 * self.ss).astype(int), np.ceil(q.max(0) + 6 * self.ss).astype(int)
        x0, y0, x1, y1 = max(0, lo[0]), max(0, lo[1]), min(self.W, hi[0]), min(self.H, hi[1])
        if x1 <= x0 or y1 <= y0:
            return
        a = np.zeros((y1 - y0, x1 - x0), np.uint8)
        t = max(1, int(round(self.lw * w)))
        cv2.polylines(a, [np.round((q - (x0, y0)) * 16).astype(np.int32)], closed, 255, t, cv2.LINE_AA, 4)
        if hide is not None:
            a[hide[y0:y1, x0:x1] > 0] = 0
        if clip is not None:
            a[clip[y0:y1, x0:x1] == 0] = 0
        self._ink(a, x0, y0, col)

    def _ink(self, a, x0, y0, col):
        x, y, w, h = cv2.boundingRect(a)                            # only where there is some (the same picture, about twice as fast on a big page)
        if not w or not h:
            return
        a, r = a[y:y + h, x:x + w], self.im[y0 + y:y0 + y + h, x0 + x:x0 + x + w]
        some = (a > 0) & (a < 255)
        k = a[some][:, None].astype(np.float32) / 255
        r[some] = np.round(r[some] * (1 - k) + np.array(col, np.float32) * k).astype(np.uint8)
        r[a == 255] = np.round(np.array(col[:3], np.float32)).astype(np.uint8)

    def edge(self, m, soft=None):
        """The outline(s) of a mask, as smooth closed curves of dots."""
        soft = soft or 1.6 * self.ss
        cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        out = []
        for c in cs:
            c = c[:, 0].astype(np.float32) + .5
            if len(c) < 24:
                continue
            n = int(3 * soft)
            g = np.exp(-np.arange(-n, n + 1) ** 2 / (2 * soft * soft))
            g /= g.sum()
            e = np.vstack([c[-n:], c, c[:n]])
            out.append(np.stack([np.convolve(e[:, i], g, 'valid') for i in (0, 1)], 1))
        return out or [np.full((2, 2), -99.)]                      # nothing of it in the picture (someone half out of the frame): a line nobody sees

    def shape(self, m, col, w=1., hide=None, clip=None, soft=None):
        """One flat colour with one even line round it."""
        if clip is not None:
            m = m & clip
        E = self.edge(m, soft)
        f = np.zeros_like(m)
        for e in E:
            cv2.fillPoly(f, [np.round(e * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
        ys, xs = np.nonzero(f.any(1))[0], np.nonzero(f.any(0))[0]
        if not len(ys):
            return
        self._ink(f[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1], xs[0], ys[0], col)
        if w:
            for e in E:
                self.stroke(e, w, hide=hide, closed=True)

    def fill(self, m, col):
        self._ink(cv2.GaussianBlur(m, (0, 0), .5 * self.ss) if m.any() else m, 0, 0, col)

    def recolour(self, m, a, b):
        """What is painted in colour a becomes colour b inside the mask, its pen lines kept."""
        y, x = np.nonzero(m)
        if not len(y):
            return
        q, ink, a, b = self.im[y, x].astype(np.float32), np.array(INK, np.float32), np.array(a, np.float32), np.array(b, np.float32)
        w = np.clip(((q - ink) @ (a - ink)) / ((a - ink) @ (a - ink)), 0, 1)[:, None]
        self.im[y, x] = np.round(ink + w * (b - ink)).astype(np.uint8)

    def line(self, p, w=.8, col=INK, clip=None):
        self.stroke(self.pt(p), w, col, clip=clip)

    def done(self):
        return cv2.resize(self.im, (self.W // self.ss, self.H // self.ss), interpolation=cv2.INTER_AREA)


# ------------------------------------------------------------------------------------------------ the parts
def _joint(s):
    """How far each shoulder joint is from the spine, front on and from behind (metres of a size-1 body)."""
    j = s['shx'] * s['wide']
    return j * float(np.interp(j, *JOINT))


def _slope(G):
    """How high over the hips the shoulder's slope ends, just inside the joint: the lower of the two sides (a shrug or a raised arm lifts its own)."""
    c, _, up = _on(G, B.SHY)
    return min(float((G['sh' + sd] - c) @ up) for sd in 'LR') / G['k'] + B.SHY + .026


def _slope_line(G, Sh, turn=0.):
    """(beside the collar, just inside the joint): the straight slope of one shoulder, for the coat and for the sleeve alike."""
    k = G['k']
    c, ax, up = _on(G, B.SHY)
    out = ax * (1 if (Sh - c) @ ax > 0 else -1)
    a = body(G, [(math.copysign(_neck_w(G) + .020, out[0]), .4985)])[0]
    lift = max([0.] + [float((G['J']['F'].get('shrug') or {}).get(sd, 0.)) - .030 for sd in 'LR' if (G['sh' + sd] - c) @ out > 0])      # a shrug: the coat goes up at the collar too, as cloth does (1 Jan: only the sleeve rose, and its top stood up as a spike beside the neck); a breath or a sigh (3 cm and less) as it was
    if (Sh - a) @ out < .02 * k:
        a = Sh - out * .05 * k + up * .045 * k
    elif lift > 0:
        a = a + up * (lift * 1.5) * k
    return a, Sh - out * (.030 + .016 * turn) * k + up * .026 * k


def _sleeve_r(s):
    """How thick the sleeve is just under the shoulder (its half width, metres of a size-1 body)."""
    return (.055 if s['sex'] == 'm' else .049) * (.3 + .7 * s['limb']) * s.get('arms', 1.)


def _trim(G, g):
    """(chest, waist, hem): what the solid body's width is taken by, front on, so that the chest fits BETWEEN the arms. A big belly keeps what it has over the chest."""
    key = ('trim', g)
    if key not in G:
        s, J, k = G['s'], G['J'], G['k']
        at = lambda y: B.body_ring(J, y, g)[3] / k
        c, w, h = at(.36), min(at(q) for q in (.10, .13, .16)), at(-.03)
        to = CHEST * (_joint(s) + _sleeve_r(s)) + (g - .020) * .5
        q = min(1., to / c)
        waist = to + (w - c) if w > c else max(w * q, .86 * to, w * (.97 if s['sex'] == 'f' else .92))
        legs = s['hipx'] + .100 * (.35 + .65 * s['limb']) * s.get('thighs', 1.) + .004      # the coat still goes round the trousers
        thigh = s['hipx'] + .086 * (.35 + .65 * s['limb']) * s.get('thighs', 1.) + .006      # (a hem is let out where the thighs are wider than the shirt was cut)
        G[key] = q, min(1., waist / w), max(min(1., max(h * q, legs, waist * .94) / h), thigh / h)
    return G[key]


def _w(G, y, grow=None):
    """The body's half width, front and back at height y, clothed (metres of a size-1 body)."""
    g = B.WEAR[G['s']['wear']]['grow'] if grow is None else grow
    J = G['J']
    _, _, _, w, f, b = B.body_ring(J, y, g)
    q = G['s'].get('deep', 1.)                                      # how thick the body is, seen from the side
    t = float(np.interp(y, *_TRIM_Y(G, g)))
    q *= float(np.interp(y, *_side_trim(G, g)))
    return w / G['k'] * t, f / G['k'] * q, b / G['k'] * q


def _side_trim(G, g):
    """(heights, shares): what the solid body's depth is taken by, so that the side view is as deep as a real person of the width the front view shows (SIDE). Never deeper than it was, and never thinner than his legs."""
    key = ('side', g)
    if key not in G:
        s, J, k = G['s'], G['J'], G['k']
        deep = s.get('deep', 1.)

        def share(y, r):
            _, _, _, w, f, b = B.body_ring(J, y, g)
            return min(1., max(r * 2 * w * float(np.interp(y, *_TRIM_Y(G, g))), least if y < .1 else 0.) / max((f + b) * deep, 1e-6))
        lk = .35 + .65 * s['limb']
        least = (2 * LEG_SIDE[0] * lk * s.get('thighs', 1.) * deep + .012) * k
        c, w, h = (share(y, r) for y, r in zip((.33, .14, 0.), SIDE['child' if s['size'] < .88 else 'm' if s['sex'] == 'm' else 'f']))
        G[key] = (-.03, .03, .10, .18, .28, .39, .46, .50), (h, h, h * .4 + w * .6, w, c, c, c + (1 - c) * .15, 1.)
    return G[key]


def _TRIM_Y(G, g):
    a, b, c = _trim(G, g)
    return (-.03, .02, .07, .13, .19, .25, .30), (c, c * .72 + b * .28, c * .28 + b * .72, b, b * .72 + a * .28, b * .25 + a * .75, a)


def _over(p):
    """A line of points bridged over its hollows."""
    h = []
    for x, y in p:
        while len(h) > 1 and (h[-1][0] - h[-2][0]) * (y - h[-2][1]) - (h[-1][1] - h[-2][1]) * (x - h[-2][0]) > 0:
            h.pop()
        h.append((x, y))
    ys, hx = [q[1] for q in h][::-1], [q[0] for q in h][::-1]
    return [(float(np.interp(y, ys, hx)), y) for _, y in p]


def _drape(G, y):
    """Half width, front and back of what hangs loose from the shoulders (a robe, a cape): straight down, never in at the waist."""
    q = [_w(G, a) for a in np.linspace(max(y, -.03), .40, 9)] if y < .40 else [_w(G, y)]
    s = .05 * max(0., .40 - y)
    return max(a[0] for a in q) + s, _w(G, y)[1], max(a[2] for a in q) + s


def _curve(p, closed=True):
    import blocks_wear
    return blocks_wear.curve(p, closed)


def _bent(G, a, m, e, r=.05):
    """A limb's middle line: straight bones with the joint a little rounded."""
    k = G['k']
    return B.bend(np.r_[a, 0], np.r_[m, 0], np.r_[e, 0], r * k)[:, :2]


LEG_SIDE = [.090, .090, .082, .071, .068, .066, .062, .060, .061]    # half a leg's thickness from the side, hip to ankle: a thigh is about as deep as it is wide (it was a fifth deeper)


def _legs(S, G, sides):
    s, k = G['s'], G['k']
    if s.get('bare') and not (G.get('satb', 0) > 0 and not G['act']):                                              # bare legs, for a skirt or dress (blocks_skirts)
        import blocks_skirts
        blocks_skirts.legs(S, G, sides)
        return _skirted(S, G, False)
    if v_front(G) and G.get('sat', 0) > 0 and not G['act']:          # sat facing us, or on the way down or up: the lap kit
        import blocks_sat
        return blocks_sat.legs(S, G, sides)
    if G.get('satb', 0) > 0 and not G['act']:                         # sat with his back to us
        import blocks_sat
        return blocks_sat.behind(S, G, sides)
    if G['side'] and G['J']['F'].get('floor_sat') == 'floor':
        import blocks_sat
        return blocks_sat.floor_side(S, G, sides)
    if G['side'] and G['J']['F'].get('four') and len(sides) == 2:     # an ankle on the other knee: the near leg, and the far one's sole over it
        import blocks_sat
        _legs(S, G, sides[1:])
        return blocks_sat.four_side(S, G, sides[0])
    lk = .35 + .65 * s['limb']
    th, sn = s.get('thighs', 1.), s.get('shins', 1.)                 # a build's own legs: thighs and shins thicker or thinner than its arms say
    for sd in sides:
        f = FAR if G['side'] and sd != G['near'] else 1
        H, K, A = G['hip' + sd], G['kn' + sd], G['an' + sd]
        boot = BOOTS.get(s.get('kit') or s['wear'])
        if not boot:
            _shoe(S, G, sd, dk(s['shoe'], f))
        if G['side']:
            r, end = LEG_SIDE, A + (K - A) * .02
        else:
            r, end = [.084, .085, .079, .069, .066, .065, .061, .060, .062], A + (K - A) * .02
            if G['tip'] > TIP and G.get('sat', 0) > .3:                 # his lap shows: the knee, nearest us, runs down into the shin with no bulge
                r = [.084, .085, .085, .082, .076, .070, .063, .060, .062]
        end = A - B.unit(A - K) * .012 * k
        path = _bent(G, H, K, end, G.get('knee', .06))                # 'knee': how round the bend is (a film's low stance asks for a clear one)
        t = B.along(path)
        rr = np.interp(t, [0, .12, .3, .46, .53, .62, .8, .93, 1], r) * k * lk * (1 + (s.get('deep', 1.) - 1) * (1 - .5 * t) if G['side'] else 1) * np.interp(t, [0, .30, .62, 1], [th, th, sn, sn])
        if th != 1 or sn != 1:
            from scipy.ndimage import gaussian_filter1d
            u = np.linspace(0, 1, 5 * len(t))                         # many small steps: a limb that tapers fast has one clean edge
            path, rr = np.stack([np.interp(u, t, path[:, j]) for j in (0, 1)], 1), gaussian_filter1d(np.interp(u, t, rr), len(u) * .06, mode='nearest')
        m = S.tube(path, rr)
        if not boot:
            _hem(S, G, sd, m, path[-1], rr[-1])
        if G['side'] and B.unit(K - H)[0] * G['face'] > .7:
            g, un = G['face'], _under(s) * k                           # his seat, on the chair when he sits
            yb = H[1] - un                                             # what rests on a seat is flat along it, and settles there over a few pictures
            w = float(np.clip((.18 * k - abs((K - H)[1])) / (.09 * k), 0, 1)) * (not G['act'])
            kb = K[1] - .070 * k * lk
            tt, r0, r1 = np.linspace(0, 2 * np.pi, 48), un * .97, (.034 if not G['act'] else .078) * k      # in the air his seat is round, no chair's corner
            ring = lambda c, r: np.asarray(c) + r * np.stack([np.cos(tt), np.sin(tt)], 1)
            bk_ = (_w(G, 0.)[2] + .001) * k                              # his seat is as deep as what he wears over it, no more and no less: no gap between the shirt and the chair, and no trousers bulging out behind the shirt
            far_ = H[0] - (bk_ - r1) * g
            S.poly(cv2.convexHull(np.vstack([ring(H + [-min(.050 * k, bk_ - r0) * g, -.03 * un], r0), ring((far_, H[1] + (yb + r1 - H[1]) * w), r1), ring((far_, H[1] + .02 * k), r1)]).astype(np.float32))[:, 0], m)
            if w > 0 and G['J']['F'].get('floor_sat'):                   # legs out on the floor: the cloth lies on it under the thigh and lifts a little at the knee, in one line
                S.poly([(H[0] - .10 * k * g, H[1]), (H[0] - .10 * k * g, yb), (H[0] + .20 * k * g, yb + .002 * k), (K[0] - .02 * k * g, kb + .004 * k), (K[0], K[1])], m)
            elif w > 0:
                S.poly([(H[0] - .10 * k * g, H[1]), (H[0] - .10 * k * g, H[1] + (yb - H[1]) * w), (K[0] - .045 * k * g, kb + (min(yb, kb) - kb) * w), (K[0] - .045 * k * g, K[1])], m)
        sat_ = G.get('sat', 0) > .3
        if sat_:                                                       # sat facing us: the thigh comes at us and turns down into the shin, all one shape (no circular knees: Sam, 25 Nov)
            m = _close(m | S.tube(np.linspace(H + [0, .02 * k], K + [0, .012 * k], 8), np.linspace(.084, .086, 8) * k * lk * th, end=True), .07 * k * S.px)
        lap_ = sat_ and G['tip'] > TIP and G.get('sat', 0) > .5 and v_front(G)
        if lap_:                                                       # sat on a bench facing us: the shin hangs behind the end of the thigh
            t_ = B.along(path)
            m = S.tube(path[t_ > .40], rr[t_ > .40] * np.interp(t_[t_ > .40], [.4, .6, 1], [.95, 1., 1.] if s['wear'] == 'two_piece' else [.86, .92, 1]))      # (a suit's trouser leg is as wide below the knee as above it: narrower, they were breeches)
            if not boot:
                _hem(S, G, sd, m, path[-1], rr[-1])
        if G['side'] and sd == G['near'] and _top(G):
            m = m | _seat_side(S, G)
            m = m | _close(m, .26 * k * S.px) & S.disc(H + [0, .02 * k], .19 * k)      # the crease of the hip in one easy curve, whatever the stride
        if G['side'] and sd == G['near'] and not G['act'] and _lift(G) > .6:      # the top of his lap is one line, from under the coat to the knee: no step where the seat's round meets the thigh
            m = m | _close(m, .30 * k * S.px) & S.disc(H + B.unit(K - H) * .15 * k + [0, .10 * k], .13 * k)
        if G['side'] and sd != G['near'] and not G['act'] and _lift(G) > .6 and np.linalg.norm(K - G['kn' + G['near']]) < .05 * k:      # sat side on, the far thigh lies behind the near one: only its shin shows, never a second line along the thigh
            m[:max(0, int(S.pt((0., min(K[1], G['kn' + G['near']][1]) - .074 * k * lk * th))[1]))] = 0
        S.shape(m, dk(s['legs'], f))
        if G['side'] and sd == G['near']:
            G['near_leg'] = m
        if lap_:
            S.shape(_thigh(S, H, K, k, lk * th), dk(s['legs'], f))
        elif sat_:
            _knee(S, G, K, A, lk * th, m)
        if boot:
            _boot(S, G, sd, s['shoe'], *boot)
        be = _turn(H, K, A)
        if be > 45 and G['side'] or be > 30 and 'knee' in G:
            _folds(S, G, H, K, A, .050 * lk)
        if s['wear'] == 'bomber':
            _cargo(S, G, sd, path, rr, m)
        if _kit(s, 'leg'):
            _kit(s, 'leg')(S, G, sd, path, rr, m)
    if _top(G) and len(sides) == 2 and not G['side']:
        _seat(S, G, sides[-1])


def _top(G):
    """How high the trousers are drawn: to the waistband under a tucked shirt, and under a suit worn open (blocks_open)."""
    if G['s'].get('unbuttoned') and not G['s'].get('bare') and not G['act'] and not G.get('sat', 0) > 0 and G['view'] != 'back' and not (G['side'] and any(B.unit(G['kn' + sd] - G['hip' + sd])[1] > -.42 for sd in 'LR')):
        import blocks_open
        return blocks_open.WAIST
    return _high(G)


def _high(G):
    """How high the trousers come over a tucked shirt (metres above the hips), stood up and seen from the front or behind; nought: the shirt ends at the hips, as it did (its people looked all shirt under
    crossed arms: Sam, 29 Dec, "weird proportions"; a real waistband sits just under the elbows). Side on too since 29 Dec (her shirt was 10 cm longer there). Sat it still ends at the hips."""
    s = G['s']
    if G['side'] and any(B.unit(G['kn' + sd] - G['hip' + sd])[1] > -.42 for sd in 'LR'):       # a thigh lifted past 65 degrees: he sits
        return 0.
    return 0. if G['act'] or G.get('sat', 0) > 0 or s.get('bare') else s.get('high', 0.)


def _seat_side(S, G):
    """Side on, the top of the trousers: waistband, belly and seat, as a mask that is drawn as one piece with the near leg, with one line round both."""
    s, k, g = G['s'], G['k'], G['face']
    ys = np.linspace(_top(G) + .004, -.01, 7)
    r_ = LEG_SIDE[1] * (.35 + .65 * s['limb']) * s.get('thighs', 1.) * (1 + (s.get('deep', 1.) - 1) * .95)
    H, K = G['hip' + G['near']], G['kn' + G['near']]
    d = B.unit(K - H)
    n = np.array([-d[1], d[0]])
    n = n if n[0] * g > 0 else -n                                   # towards the front
    at = lambda q, x: H + d * q * k + n * x * k
    fr = body(G, [((_w(G, y)[1] - .006) * g, y) for y in ys])
    bk = body(G, [(-(_w(G, y)[2] - .004) * g, y) for y in ys])
    return S.poly(_curve(np.vstack([fr, [at(.10, r_ - .001), at(.16, r_ * .97 - .004)], [at(.165, 0)], [at(.15, -r_ * .95 + .004), at(.10, -r_ - .001)], bk[::-1]])))


def _hip_w(G, y):
    """Half the shirt's width at y under a high waistband: the body's own, evened out."""
    return float(np.mean([_w(G, max(y + q, -.03))[0] for q in np.linspace(-.09, .09, 13)]))


NECK_FAR = .97                                                      # how much of the neck's far half shows turned in, beside its front width: a neck is round, so all but what the collar's own turn takes (it was .80 to hide inside a collar drawn too narrow, 29 Dec)


def _seat(S, G, over):
    """The top of the trousers, waist to crotch, one piece with the legs; the shirt's hem lies over its top edge. over: the leg drawn last."""
    s, k = G['s'], G['k']
    top, r_ = _top(G), .084 * (.35 + .65 * s['limb']) * s.get('thighs', 1.) * k
    c, ax, up = _on(G, 0.)
    out, inn = [], {}
    for sd in 'LR':
        o = ax * (1. if (G['hip' + sd] - c) @ ax > 0 else -1.)
        H, K = G['hip' + sd], G['kn' + sd]
        d = B.unit(K - H)
        n = np.array([-d[1], d[0]])
        n = n if n @ o > 0 else -n
        inn[sd] = H + d * .100 * k - n * r_
        w0 = body(G, [(math.copysign(_hip_w(G, top) - .004, o @ ax), top + .002)])[0]
        a, b = H + d * .085 * k + n * r_, H + d * .150 * k + n * (r_ - 2.5 * S.lw / S.px)
        h_ = w0 + (a - w0) * .5 + o * .010 * k                         # a soft hip, waist to thigh
        u = np.linspace(0, 1, 16)[:, None]
        out.append(np.vstack([(1 - u) ** 2 * w0 + 2 * u * (1 - u) * h_ + u * u * a, [b]]))
    gap = float(np.sign((G['hipL'] - G['hipR']) @ ax) * (inn['L'] - inn['R']) @ ax)      # daylight between the legs, or one lies over the other
    crotch = (inn['L'] + inn['R']) / 2 if gap > 0 else inn[over]
    m = S.poly(np.vstack([out[0], crotch + (inn['L'] - inn['R']) / 2 * np.cos(np.linspace(0, math.pi, 14)[:, None]) + up * min(.5 * gap, .016 * k) * np.sin(np.linspace(0, math.pi, 14)[:, None]) if gap > 0 else [crotch], out[1][::-1]]))
    low = S.poly([c + ax * k - up * .083 * k, c - ax * k - up * .083 * k, c - ax * k - up * k, c + ax * k - up * k])
    S.shape(m, s['legs'], hide=low)
    if s.get('belt') and top:                                          # a belt round the waistband, just under the tucked shirt: loops, a plain buckle (`belt` in a people file; Sam, 29 Dec)
        y, h = top + .004, .038
        band = lambda x0, x1, a, b: S.poly(body(G, [(x0, a), (x1, a), (x1, b), (x0, b)]))      # noqa: E731
        S.shape(band(-.5, .5, y, y - h), s['belt'], .8, clip=m)
        for x in (-.088, .088):
            S.shape(band(x - .0055, x + .0055, y, y - h - .004), s['legs'], .7, clip=m)
        if v_front(G):
            S.shape(band(-.024, .024, y - .002, y - h + .002), (206, 178, 96), .8, clip=m)
            S.shape(band(-.014, .014, y - .010, y - h + .010), s['belt'], .6, clip=m)
            S.line(body(G, [(-.004, y - h / 2), (.024, y - h / 2)]), 1.4, (206, 178, 96))
    if gap > 0:
        u = np.linspace(0, math.pi, 14)[:, None]
        S.line(crotch + (inn['L'] - inn['R']) / 2 * np.cos(u) + up * min(.5 * gap, .016 * k) * np.sin(u), .9)
    S.line([crotch + up * (.055 * k + (min(.5 * gap, .016 * k) if gap > 0 else 0)), crotch + up * (min(.5 * gap, .016 * k) if gap > 0 else 0)], .8)      # a short seam up from the crotch


def v_front(G):
    return G['view'] == 'front'


def _thigh(S, H, K, k, w):
    """A thigh that comes at us, sat on a bench: short, as wide as it is, its end a nearly flat edge lying over the shin (never a round knee: Sam, 25 Nov). Without it people sat facing us
    looked half stood up (pictures 50 and 51)."""
    u = B.unit(K - H)
    x = np.array([-u[1], u[0]])
    L = float(np.linalg.norm(K - H)) / k
    a, b = .086 * w, .094 * w
    off = math.degrees(math.atan2(abs(u[0]), max(1e-6, -u[1])))
    if off > 12:                                                     # the knee goes out to one side (sat turned a little in): the end of the thigh still faces us, its edge nearly level over the shin. Turned with the thigh it was a diamond
        b = .090 * w; g = math.radians(.22 * off) * math.copysign(1, u[0]); x2, y2 = np.array([math.cos(g), math.sin(g)]), np.array([math.sin(g), -math.cos(g)])
        ring = H + a * k * np.stack([np.cos(q_ := np.linspace(0, 2 * math.pi, 40)), np.sin(q_)], 1)
        end = K + _curve(np.array([(-b, -.055), (-b * 1.02, 0), (-b * .96, .040), (-b * .62, .058), (b * .62, .058), (b * .96, .040), (b * 1.02, 0), (b, -.055), (b * .5, -.075), (-b * .5, -.075)])) @ np.stack([x2, y2]) * k
        return S.poly(cv2.convexHull(np.vstack([ring, end]).astype(np.float32))[:, 0].astype(float))
    p = [(-a, -.03), (-a, -.03), (-b, L * .55), (-b * 1.02, L + .010), (-b * .90, L + .050), (-b * .45, L + .060), (b * .45, L + .060), (b * .90, L + .050), (b * 1.02, L + .010), (b, L * .55), (a, -.03), (a, -.03)]
    return S.poly(H + _curve(np.array([(q[0], q[1]) for q in p])) @ np.stack([x, u]) * k)


def _skirted(S, G, tuck):
    """The skirt, if there is one: under the shirt's hem (tuck False: drawn before the body) or over it (a dress, a tucked top: drawn after)."""
    c = G['s'].get('skirt')
    if c and bool(c.get('tuck', True)) == tuck:
        import blocks_skirts
        blocks_skirts.cloth(S, G)


def _knee(S, G, K, A, lk, m):
    """Sat facing us: two short creases where the cloth turns down over the knee, one from each side, never a ring."""
    k, d = G['k'], B.unit(A - K)
    n = np.array([-d[1], d[0]])
    more = 1.35 if G['tip'] > TIP else 1.                            # his lap shows: the turn of the knee is told more plainly
    for q, L in ((1, .052 * more), (-1, .040 * more)):
        a = K + d * (.074 if q > 0 else .062) * k * lk + n * q * .084 * k * lk
        S.line([a - n * q * u * L * k + d * (.016 * u * (2 - u)) * k for u in np.linspace(0, 1, 7)], .8, clip=m)


def _cargo(S, G, sd, path, rr, m):
    """A cargo pocket on the thigh: on its outer half in front and behind, in the middle from the side (his passed drawing, Patriots 5)."""
    k = G['k']
    if G.get('sat', 0) > .3:
        return
    d = B.unit(G['kn' + sd] - G['hip' + sd])
    n = np.array([-d[1], d[0]])
    out = 0. if G['side'] else float(np.sign((G['hip' + sd] - (G['hipL'] + G['hipR']) / 2) @ n)) * .022
    c = G['hip' + sd] + (G['kn' + sd] - G['hip' + sd]) * .66 + n * out * k
    w, h, r = (.040 if G['side'] else .036) * k, .052 * k, .5
    q = lambda x, y: c + n * x * w + d * y * h
    P = [q(-1, -1), q(1, -1), q(1, 1), q(-1, 1)]
    S.shape(S.poly(P), dk(G['s']['legs'], .82), .85, clip=m)
    S.line([q(-1, -.52), q(1, -.52)], .7, clip=m)


def _under(s):
    """From the hip joint down to what he sits on (metres of a size-1 body)."""
    return .100 * s.get('thighs', 1.) * (.35 + .65 * s['limb']) * (1 + (s.get('deep', 1.) - 1) * .96)


def seat_of(G):
    """The chair for someone sat in drawing G: what chair() is given (the middle of its seat, its height, which way it faces, front on or not)."""
    k, sl = G['k'], G['J']['F'].get('slid', 0.)
    off = dict(off=G['J']['F']['seat_off']) if G['J']['F'].get('seat_off') else {}      # at one end of a sofa (blocks_seats.END)
    if G['side']:
        return dict(off, x=G['hip' + G['near']][0] + (.03 - sl - max(0., _w(G, 0.)[2] - .165) * k) * G['face'], h=G['hip' + G['near']][1] - (_under(G['s']) - .012) * k, face=G['face'], front=False)
    return dict(off, x=(G['hipR'][0] + G['hipL'][0]) / 2, h=G['hipR'][1] - (_under(G['s']) - .012) * k + G['tip'] * sl * (-1 if G['view'] == 'back' else 1), face=G['face'], front=True, **(dict(yaw=180., tip=TIP) if G['view'] == 'back' else dict(yaw=G['turned'] * INWARD) if G.get('turned') else {}))


def _turn(a, m, e):
    return math.degrees(math.acos(float(np.clip(B.unit(m - a) @ B.unit(e - m), -1, 1))))


def _folds(S, G, a, m, e, r):
    """Two short folds in the crook of a bent knee or elbow."""
    q = B.unit(B.unit(e - m) - B.unit(m - a))
    n = B.unit(e - a)
    for w in (1, -1):
        S.line([m + q * (r * .95 - .030 * u) * G['k'] + n * w * (.012 + .020 * u) * G['k'] for u in np.linspace(0, 1, 5)], .7)


CROOK = 50                                                       # degrees of bend from which the forearm is its own piece of paper, laid over the upper arm


def _notch(S, a, m, e, path, rr, mask):
    """The inside of a bent elbow is a clean corner: the sleeve without the cloth that filled it (the rounded path webbed the forearm to the upper arm; Sam, 28 Dec: "glued together at the inner elbow")."""
    q = B.unit(B.unit(e - m) - B.unit(m - a))
    t = B.along(path)
    i = int(np.argmin(np.linalg.norm(path - m, axis=1)))
    u = np.linspace(0, 1, 24)
    on = lambda p0, p1, t0, t1: S.tube(p0 + (p1 - p0) * u[:, None], np.interp(t0 + (t1 - t0) * u, t, rr))      # noqa: E731
    two = on(path[0], m, 0., t[i]) | on(m, path[-1], t[i], 1.)
    w = 6 * rr[i]
    n = np.array([-q[1], q[0]])
    inner = S.poly([m + n * w, m - n * w, m - n * w + q * w, m + n * w + q * w]) & S.disc(m, 4.5 * rr[i])
    return mask & ~(inner & ~two)


def _crook(S, G, a, m, e, path, rr, cloth, clear):
    """The forearm's inner edge, whole: from the cuff down past the corner of the elbow into the sleeve, level with the joint, where it bends towards the elbow's point and dies away. How far it runs into the
    sleeve comes from the bend itself: a little at a wide angle, all along the arm when it is folded back. cloth: where a line may show (its outside edge has the sleeve's own outline); clear: the hand."""
    f = B.unit(e - m)
    n = np.array([-f[1], f[0]])
    mid = _on(G, B.SHY)[0]
    side = B.unit(a - m) + (.40 * np.array([np.sign(mid[0] - m[0]), 0.]) if not G['side'] else 0)      # folded straight back on itself: the edge beside the body
    n = n if n @ side > 0 else -n
    t = B.along(path)
    i = int(np.argmin(np.linalg.norm(path - m, axis=1)))
    if G.get('torso') is not None:                                   # across the chest its other edge shows too (a raised arm's shoulder wiped it)
        S.line([m + (e - m) * x - n * np.interp(t[i] + (1 - t[i]) * x, t, rr) for x in np.linspace(.93, .34, 16)], 1., clip=cv2.erode(G['torso'], np.ones((2 * int(S.lw) + 1,) * 2, np.uint8)) & ~clear)
    v = np.linspace(.93, 0, 24)
    P = [m + (e - m) * x + n * np.interp(t[i] + (1 - t[i]) * x, t, rr) for x in v]
    r = rr[i]
    P += [m + n * r * (1 - .42 * x * x) - f * r * .50 * x for x in np.linspace(.12, 1, 8)]
    S.line(P, 1., clip=cv2.erode(cloth, np.ones((2 * int(S.lw * .5) + 1,) * 2, np.uint8)) & ~clear)


# A shoe seen from above: how far out (+, away from the other foot) and how far ahead of the ankle, metres; and the same foot at rising heights (Sam, 23 Dec: "The ankle area ... needs work")
SOLE = np.array([(0, -.082), (.026, -.075), (.036, -.048), (.034, .0), (.040, .050), (.053, .105), (.053, .145), (.040, .178), (.014, .196), (-.012, .194), (-.034, .172), (-.045, .135), (-.045, .100), (-.034, .050), (-.030, .0), (-.034, -.048), (-.026, -.075)])
WELT = .017                                                      # how thick the sole is
HEM = (.034, .012)                                               # how far a trouser end hangs over the shoe past the ankle, and how much lower the middle of its curve is


def _foot(G, sd):
    """Any spot of a shoe laid into the picture: at(out, up from the sole, ahead of the ankle), metres of a size-1 body. The toes bend at the ball: rolled up on it they stay flat on the floor."""
    J, k, s = G['J'], G['k'], G['s']
    tip, z0 = G['tip'], G['z0']
    R = J['F']['R'][B.B['foot' + sd]]
    an, ball = J['an' + sd], J['ball' + sd]
    drop = s['ankle'] + s.get('heel', 0)
    X, Y, Z = R[:, 0] * SG[sd], R[:, 1], R[:, 2]
    toe, tup = Z, Y
    if Z[1] < 0:
        w = float(np.clip((ball[1] - J['F'].get('floor', 0.)) / (.05 * k), 0, 1))
        flatz = B.unit(Z * [1, 0, 1])
        toe = B.unit(Z * w + flatz * (1 - w))
        tup = B.unit(np.cross(toe, R[:, 0]))
        tup = tup if tup @ Y > 0 else -tup
    hid = .85 * float(np.clip(Z[1] / .2, 0, 1)) if G['view'] == 'back' else 0.      # from behind, raised toes go up behind the leg, never out beside it
    lift = s.get('heel', 0)                                         # a heeled shoe: its sole climbs from the ball to the heel

    def at(x, y, z):
        y = y + lift * float(np.clip((.095 - z) / .13, 0, 1)) if lift else y
        q = an + (X * x + Y * (y - drop) + Z * z) * k if z <= .115 else ball + (X * x + toe * (z - .115) + tup * y) * k
        return np.array([q[0] - Z[0] * hid * max(z, 0.) * k, q[1] - tip * (q[2] - z0)])
    at.up, at.fw = Y, Z
    return at


def _sole_col(c):
    """The sole's own flat colour: lighter than a dark shoe, darker than a light one."""
    c = np.array(c[:3], float)
    return tuple(int(v) for v in (c * .62 if c.mean() > 120 else c + (np.array([150, 138, 124]) - c) * .34))


BOOTS = {'armour': (.26, (.082, .078, .062)), 'yelena': (.36, (.074, .070, .058))}      # who wears tall boots: garment or kit -> how far down the shin they start, and how wide they are at the top, half way and at the ankle


def _boot(S, G, sd, col, top, r):
    """A tall boot: shaft and foot are one shape with one line round it, a turned top, and the shoe's own sole."""
    k, lk = G['k'], .35 + .65 * G['s']['limb']
    K, A = G['kn' + sd], G['an' + sd]
    a, u = K + (A - K) * top, B.unit(A - K)
    n = np.array([-u[1], u[0]])
    p = np.linspace(a, A + u * .010 * k, 10)
    leg = S.tube(p, np.interp(np.linspace(0, 1, 10), [0, .5, 1], r) * k * lk, start=False, end=True)
    _shoe(S, G, sd, col, leg=leg)
    S.line([a + u * .028 * k + n * x * .10 * k * lk for x in (-1, 1)], .7, clip=leg)


SOLE_PALE = (226, 222, 212)


def _shoe(S, G, sd, col, sole=None, leg=None):
    """A shoe with a drawn sole and instep, its ankle well up inside the trouser end so that leg and foot are joined however it bends; front, side and back.
    leg: a boot's shaft (mask), drawn as one with the foot."""
    k, s = G['k'], G['s']
    join = lambda m: m if leg is None else _close(m | leg, .05 * k * S.px)
    tr = s.get('trainers') and leg is None                          # a child's trainers: a thick pale sole, a toe cap and laces (the plain slip-on made an elf of them: Sam, 29 Dec)
    sole = sole or (SOLE_PALE if tr else _sole_col(col))
    at = _foot(G, sd)
    hl = s.get('heel', 0)
    if G['side']:
        A, H, Bl = G['an' + sd], G['heel' + sd], G['ball' + sd]
        fw = B.unit(Bl - H)
        up = np.array([-fw[1], fw[0]]) * G['face']
        w = float(np.clip((Bl[1] - G['J']['F'].get('floor', 0.)) / (.05 * k), 0, 1)) if fw[1] < 0 else 1.
        toe = B.unit(fw * w + np.array([G['face'], 0.]) * (1 - w))     # rolled up on the ball, the toes stay flat on the floor
        tup = np.array([-toe[1], toe[0]]) * G['face']
        q = lambda x, y: Bl + (toe * (x - .115) + tup * y if x > .115 else fw * (x - .115) + up * y) * k
        if hl:
            P = [(-.080, .020), (-.072, 0), (-.072, 0), (-.044, 0), (-.044, 0), (-.036, .024), (.02, .018), (.100, 0), (.178, .001), (.198, .012), (.186, .032), (.120, .050), (.074, .074), (.055, .098), (.042, .122), (-.044, .122), (-.063, .086), (-.080, .05)]
            low = [(-.10, .026), (-.03, .034), (.02, .028), (.100, .010), (.150, .009), (.205, .012), (.21, -.03), (-.10, -.03)]
        else:
            P = [(-.082, .012), (-.076, 0), (-.030, 0), (-.026, .006), (.030, .007), (.115, 0), (.178, .002), (.198, .016), (.190, .040), (.140, .062), (.086, .080), (.060, .100), (.046, .122), (-.044, .122), (-.064, .086), (-.079, .046)]
            low = [(-.10, .020), (.02, .019), (.110, .015), (.160, .016), (.21, .020), (.21, -.03), (-.10, -.03)]
        m = S.poly(_curve([q(*p) for p in P]))
        S.shape(join(m), col)
        S.shape(S.poly([q(x, y + (.012 if tr and y > 0 else 0)) for x, y in low]), sole, clip=m)
        if tr:
            S.line(B.bend(np.r_[q(.138, .066), 0], np.r_[q(.128, .046), 0], np.r_[q(.136, .026), 0], .01 * k)[:, :2], .7, clip=m)                 # the toe cap
            for x, y in ((.070, .088), (.090, .077), (.110, .069)):
                S.line([q(x, y + .004), q(x - .020, y - .018)], 1.3, clip=m, **({'col': sole} if 'col' in S.line.__code__.co_varnames else {}))      # the laces
            S.line(B.bend(np.r_[q(-.050, .034), 0], np.r_[q(-.040, .070), 0], np.r_[q(-.050, .110), 0], .01 * k)[:, :2], .7, clip=m)              # the heel piece
        elif not hl and leg is None:
            S.line(B.bend(np.r_[q(.102, .074), 0], np.r_[q(.072, .052), 0], np.r_[q(.020, .044), 0], .02 * k)[:, :2], .7, clip=m)      # where the laced part sits on the toe part
        return
    ring = lambda y, f=(1, 1, 1), z=(-1, 1): np.array([at(x * f[0], y, float(np.clip(u, *z)) * f[2]) for x, u in _curve(SOLE)[::3]])
    hull = lambda *r: cv2.convexHull(np.vstack(r).astype(np.float32))[:, 0]
    foot = [ring(WELT), ring(.040, (.92, 1, .97)), ring(.060, (.80, 1, 1), (-.074, .135)), ring(.082, (.80, 1, 1), (-.070, .085)), ring(.112, (.90, 1, 1), (-.058, .045))]
    under = -float(at.up @ np.array([0, G['tip'] or TIP, 1.]))      # the sole turned to us: the toes are up (or, from behind, the heel)
    M = S.poly(hull(ring(0), *foot))
    S.shape(M, sole)
    F = join(S.poly(hull(*foot)))
    S.shape(F, col, clip=None if leg is not None else M)
    if under > 0:
        b = S.poly(hull(ring(0)))
        S.shape(b, sole, clip=M)
        S.line([at(x, 0, -.012) for x in (-.06, .06)], .7, clip=b)      # the front of the heel, under the shoe
    U = F & ~(S.poly(hull(ring(0))) if under > 0 else S.mask())
    if G['view'] == 'front' and not hl and leg is None:
        th = [at(x, y, z) for x, y, z in [(.034, .088, .040), (.030, .074, .080), (.020, .060, .112), (.002, .055, .124), (-.016, .060, .112), (-.024, .074, .080), (-.028, .088, .040)]]
        S.line(_curve(np.array(th), closed=False), .7, clip=U)
        for z, y, x in ((.072, .080, .017), (.094, .072, .014)):
            S.line([at(x + .002, y, z), at(-x + .002, y, z)], .8, clip=U)
    if G['view'] == 'back' and leg is None:
        S.line([at(0, y, -.082 + .10 * max(0, y - .03)) for y in (WELT, .05, .085, .115)], .7, clip=U)      # the seam up the heel


def _hem(S, G, sd, m, end, r):
    """The trouser end: it hangs over the shoe in a shallow curve that keeps to the ankle as the foot bends."""
    k = G['k']
    A, K = G['an' + sd], G['kn' + sd]
    d = B.unit(A - K)
    at = _foot(G, sd)
    n = np.array([-d[1], d[0]])
    n = n if n[0] > 0 else -n                                       # to the right in the picture
    x = np.linspace(-1, 1, 25)
    if G['side']:
        g = G['face']
        lo = HEM[0] - .002 - .013 * x * g + .005 * (1 - x * x)          # longer at the heel, held up a little on the instep
    else:
        lo = HEM[0] - .012 + HEM[1] * (1 - x * x)
    q = end + n * (x * r)[:, None] + d * (lo * k)[:, None]
    S.poly(np.vstack([end - n * r - d * .01 * k, q, end + n * r - d * .01 * k]), m)
    return m


def _torso(S, G):
    """The body and its drawn clothes, one flat shape. Returns its mask."""
    import blocks_wear as W
    s, k, v = G['s'], G['k'], G['view']
    wr = B.WEAR[s['wear']]
    n = _neck_w(G)
    hem = {'robe': -.060, 'bomber': -.100, 'armour': -.070}.get(s['wear']) or wr['hem'] - wr.get('skirt', 0)
    gath = lambda y: .014 * np.clip((-.045 - y) / .05, 0, 1) if s['wear'] == 'bomber' else 0.     # gathered into its ribbed hem
    if not G['side']:
        hem = _high(G) or hem
        ys = np.r_[np.linspace(.405, .10, 12), np.linspace(.07, hem, 7 if hem < .03 else 2)]
        fold_ = any(a in ('fold_over', 'fold_under', 'support', 'accuse') for a in G.get('arm', {}).values())
        j_, x0_ = _joint(s) * (.80 if G.get('turned') else 1.) - (.045 if fold_ else .036 if G.get('turned') else .030), n + .020                               # the coat's own top stays just under the line _shoulder draws from the collar to the joint: that line is the one seen
        yt = _slope(G) - (.016 if fold_ else .009 if G.get('turned') else .008)
        under = [(x0_ + (j_ - x0_) * u, .4975 + (yt - .4975) * u - .004 * (u < 1)) for u in (.33, .67, 1., 1.)] + [(j_ + .014, yt - .020)]
        right = [(0, .499), (n * .6, .503), (n - .002, .516), (n - .002, .516), (n + .020, .4975), *under, (min(_joint(s), _w(G, .405)[0] + .004), min(.418, yt - .045))]
        if s['wear'] == 'armour':                                      # a bare neck slopes into the shoulder
            n0 = n / (1 + B.face_of(s).P['neck'].get('flare', .12)) * 1.05
            right[:6] = [(0, .534), (n0, .534), (n0, .534), (n0 + .003, .518), (n + .004, .503), (n + .036, .492)]
        for y in ys:
            w = (_drape if s['wear'] == 'robe' else _w)(G, max(y, -.03))[0]
            if s['wear'] == 'robe' and v == 'front' and y < .08:          # the jumper's foot stays inside the robe
                w = min(w, _w(G, max(y, -.03))[0]) - .012
            if _high(G) and y < .32:                                      # one easy curve from the ribs over the waist to the hips, no notch at the waist
                w = _hip_w(G, y)
            right.append((w + (.006 * (hem - y) / hem if y < 0 else 0) - (.004 if .1 < y < .3 else 0) - gath(y), y))
        c = _curve(np.array(right), False)
        P = np.vstack([c, (c * [-1, 1])[::-1]])
    else:
        g = G['face']
        tuck = _high(G)
        fr = [(_w(G, y)[1] * 1.0, y) for y in np.linspace(.455, tuck or .02, 13)]
        bk = [(-(_drape if s['wear'] == 'robe' else _w)(G, y)[2] * 1.0, y) for y in np.linspace(.455, tuck or .02, 13)]
        if s['wear'] == 'bomber':                                    # a padded front: one round line over chest and belly
            fr = _over(fr)
        elif s['belly'] > .03:                                         # cloth hangs from a big belly's furthest point, it does not tuck back in under it
            fr = [(.45 * a + .55 * b, y) for (a, y), (b, _) in zip(fr, _over(fr))] if s['sex'] == 'm' else fr
            x0, y0 = max(q for q in fr if q[1] < .22)
            fr = [(max(x, x0 - .30 * (y0 - y)) if y < y0 else x, y) for x, y in fr]
            q = np.pad([x for x, _ in fr], 1, 'edge')
            fr = [(float(q[i:i + 3] @ (.25, .5, .25)), y) for i, (_, y) in enumerate(fr)]
        fr = [(.050, .492)] + fr + [(fr[-1][0] + (-.008 if s['belly'] > .03 and s['wear'] != 'bomber' else .006), -.06 if hem < -.08 else -.03), (fr[-1][0] + (-.014 if s['belly'] > .03 and s['wear'] != 'bomber' else .010) - 1.6 * gath(hem), hem)]
        bk = ([(-.060, .514), (-.082, .494)] if s.get('short') else [(-.052, .535), (-.075, .505)] if s['wear'] != 'armour' else [(-.040, .497), (-.070, .491)]) + bk + [(bk[-1][0] - .004, -.06 if hem < -.08 else -.03), (bk[-1][0] + .002 + 1.6 * gath(hem), hem)]
        if tuck:                                                      # the shirt ends at the waistband: no tail over the seat
            fr, bk = [q for q in fr if q[1] >= tuck - 1e-6], [q for q in bk if q[1] >= tuck - 1e-6]
        a, b = _curve(np.array(fr), False), _curve(np.array(bk), False)
        P = np.vstack([a, b[::-1]]) * [g, 1]
    if not G['side'] and s.get('guard') and not s.get('soft_guard'):                              # a raised arm takes the corner of the chest up with it
        P = np.array(P, float)
        for sd in 'LR':
            up_ = float(np.clip((B.unit(G['el' + sd] - G['sh' + sd])[1] + .1) / .5, 0, 1))
            on = P[:, 0] * (SG[sd] if v == 'front' else -SG[sd]) > 0
            b_ = np.clip((P[:, 1] - .20) / .17, 0, 1)
            P[:, 0] *= 1 - .11 * up_ * on * b_ * b_ * (3 - 2 * b_) * np.clip((.485 - P[:, 1]) / .05, 0, 1)
    Q = body(G, P)
    if s['wear'] == 'armour' and not G['side']:                         # a bare neck leans the way the head does
        c0, _, up0 = _on(G, B.COLLAR)
        Q = Q + (B.unit(G['A'] - c0) - up0) * (np.maximum(0., P[:, 1] - .503) * k)[:, None]
    if G['side']:
        Q = _seated_skirt(G, P, Q)
    elif G.get('sat'):                                                # sat facing us the jacket ends in the lap, and the thighs show under it
        import blocks_sat
        Q = blocks_sat.hem(G, P, len(c))
    elif G.get('satb'):
        import blocks_sat
        Q = blocks_sat.back_hem(G, P, len(c))
    m = S.poly(Q)
    if G.get('turned'):                                               # turned in, the points slide across him: the coat is filled up to the shoulder's own line, so that a lapel runs right up to the collar
        for sd in 'LR':
            a_, t_ = _slope_line(G, G['sh' + sd])
            m = m | S.poly(np.array([a_, t_, G['sh' + sd] - [0, .05 * k], body(G, [(0., .40)])[0]]) - [0, .004 * k])
    if G['side'] and _lift(G) > .3:                                   # sat down, a hem has round corners at the seat and on the lap, never a pointed tail
        c_, ax_, up_ = _on(G, .13)
        r_ = int(.030 * k * S.px)
        far_ = lambda q: cv2.distanceTransform(q.astype(np.uint8), cv2.DIST_L2, 5)               # noqa: E731  (opened by distance: the size of the round brush costs nothing; one close drawing took 50 s)
        o_ = np.clip((r_ + .5 - far_(~(far_(np.asarray(m) > 127) > r_))) * 255, 0, 255).astype(np.uint8)
        low = S.poly([c_ - ax_ * .6 * k, c_ + ax_ * .6 * k, c_ + ax_ * .6 * k - up_ * .5 * k, c_ - ax_ * .6 * k - up_ * .5 * k])
        m = np.where(low > 0, o_, m)
    if G['act'] and G['side'] and s['wear'] != 'robe':                  # folded over his own thigh (crouched, kneeling): the thigh lies over the shirt, no tail hangs down past it
        H_, K_ = G['hip' + G['near']], G['kn' + G['near']]
        c_, ax_, up_ = _on(G, .10)
        th_ = B.unit(K_ - H_)
        w_ = float(np.clip((th_ @ up_ + .25) / .35, 0, 1))
        if w_ > 0:
            lk_ = (.35 + .65 * s['limb']) * s.get('thighs', 1.)
            z_ = np.linspace(H_ + th_ * .10 * k, K_, 14)
            cut = m & ~S.tube(z_, np.linspace(.070, .076, 14) * k * lk_ * w_)
            n_, lab, st_, _ = cv2.connectedComponentsWithStats((cut > 127).astype(np.uint8))
            if n_ > 1:
                m = np.where(lab == 1 + int(np.argmax(st_[1:, 4])), cut, 0).astype(m.dtype)
    if s['wear'] == 'robe' and v == 'back':
        m = m | S.poly(_skirt(G)['back'])
    bare = None
    if not G['side'] and (s['wear'] == 'armour' or not s.get('tie') and s['wear'] == 'two_piece' and v == 'front'):      # a bare neck runs down into the chest with no line across it
        n0 = n * .985 if s['wear'] != 'armour' else n0 + .0015
        bare = S.poly(body(G, [(-n0, .47), (n0, .47), (n0, .512), (n0 + .02, .56), (-n0 - .02, .56), (-n0, .512)]))
    if G['side'] and not G['act'] and G.get('near_leg') is not None and _lift(G) > .3:      # the near knee higher than his hip (legs crossed, a low sofa): the coat ends across that thigh, and the thigh comes out over it
        H_, K_ = G['hip' + G['near']], G['kn' + G['near']]
        d_ = B.unit(K_ - H_)
        if d_[1] > .10:
            n_ = np.array([-d_[1], d_[0]]) * G['face']
            c_ = H_ + d_ * .15 * k
            over = lambda up: S.poly([c_ + n_ * up * k - d_ * .03 * k, c_ - n_ * .4 * k, c_ - n_ * .4 * k + d_ * .6 * k, c_ + n_ * up * k + d_ * .6 * k])      # noqa: E731
            m = m & ~(G['near_leg'] & over(.4)) & ~over(.100 * (.35 + .65 * s['limb']) * s.get('thighs', 1.))
    whole = m
    if s.get('unbuttoned') and v == 'front':                          # the suit worn open: what shows between its fronts, then the coat without it
        import blocks_open
        m, whole = blocks_open.front(S, G, m)
        bare = None
    if not (s.get('unbuttoned') and G['side']):                       # (side on blocks_open.side paints it, after what shows in front of it)
        S.shape(m, s['robe'] if s['wear'] == 'robe' and v == 'back' else s['top'], hide=bare)
    coat_ = not G['side'] and G.get('sat') and s['wear'] == 'two_piece' and not _high(G)      # sat facing us, the coat lies on his thighs, and so does all that is drawn on it
    if coat_:
        import blocks_sat
    if not G['side']:
        for d in W.DESIGN['open' if s.get('unbuttoned') and v == 'front' else s.get('design', s['wear'])](s, n) if not _kit(s, 'paint') else ():
            if bool(d.get('back')) != (v == 'back') or d.get('hem') or 'c' in d and tuple(d['c']) in (s.get('sleeve'), s.get('robe')):
                continue                                               # sleeves and a robe's fronts are pieces of their own
            cl = d.get('closed', 1)
            p = np.asarray(d['p'], float) if d.get('raw') else _curve(d['p'], bool(cl))
            if d.get('lap') and G.get('sat'):                          # sat facing us, a belt or hem goes up into the lap with the body's own edge
                p[:, 1] = np.where(p[:, 1] < .03, .03 - (.03 - p[:, 1]) * (1 - .78 * G['sat']), p[:, 1])
            if s['wear'] == 'armour' and d.get('c') == s['cape']:
                p[:, 1] += .09 * (p[:, 1] > .4785)                        # the cape's red goes right over the shoulder
            if not s.get('tie') and s['wear'] == 'two_piece' and d.get('c') == s['shirt']:
                p[:, 1] = np.minimum(p[:, 1], .500)                       # no shirt above an open collar
            p = p * np.stack([1 + (s['wide'] - 1) * np.clip(np.abs(p[:, 0]) / .09, 0, 1), np.ones(len(p))], 1)      # lapels and pockets widen with the chest
            if coat_ and len(p) < 12 and np.ptp(p, axis=0).max() > .05:      # a long straight edge bends with the cloth
                p = blocks_sat._walk(np.vstack([p, p[:1]]) if cl else p, int(np.ptp(p, axis=0).sum() * 160) + 8)
            q = S.pt(blocks_sat.drape(G, p) if coat_ else body(G, p if v == 'front' else p * [-1, 1]))
            if 'c' in d:
                f = S.mask()
                cv2.fillPoly(f, [np.round(q * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
                f = np.minimum(f, m)
                S._ink(f, 0, 0, B.face_of(s).P['col']['shade'] if d['c'] == 'skin' else d['c'])
            if d.get('w'):
                S.stroke(q, max(d['w'] * .85, 1.05 if d.get('sheet') else 0), d.get('col', INK), clip=m, closed=bool(cl))
        if coat_:
            blocks_sat.coat_creases(S, G, m)
        if _kit(s, 'paint'):
            _kit(s, 'paint')(S, G, m)
        for e in S.edge(m):
            S.stroke(e, 1, hide=bare, closed=True)
        if s['wear'] == 'robe':
            _robe(S, G, m)
    else:
        _side_clothes(S, G, m)
    m = whole
    G['torso'] = m | G.pop('caped') if G.get('caped') is not None else m
    return m


def _lift(G):
    """0 standing, 1 the near thigh level."""
    g = G['face']
    if not G['side']:
        return G.get('sat', 0.)
    th = B.unit(G['kn' + G['near']] - G['hip' + G['near']])
    lift = float(np.clip(th[0] * g, 0, 1)) ** 1.5
    return float(lift if th[0] * g > .45 else lift * np.clip((th[0] * g - .25) / .2, 0, 1))


def _seated_skirt(G, P, Q):
    """Sat down, the jacket's skirt lies along the lap in front and rests on the seat behind."""
    k, g = G['k'], G['face']
    th = B.unit(G['kn' + G['near']] - G['hip' + G['near']])
    lift = _lift(G)
    if lift <= 0:
        return Q
    Q = Q.copy()
    long_ = B.WEAR[G['s']['wear']].get('hem', -.1) - B.WEAR[G['s']['wear']].get('skirt', 0) < -.08 or G['s']['wear'] in ('robe', 'bomber', 'armour', 'two_piece')
    hip = G['hip' + G['near']]
    up = np.array([-th[1], th[0]]) * (1 if -th[1] * g * 0 + th[0] * g > 0 else -1)
    up = up if up[1] > 0 else -up
    for i, (x, y) in enumerate(P):
        if y < .05:
            d = .05 - y
            fx = np.clip((x * g + .02) / .10, 0, 1)
            base = body(G, [(x, .05)])[0]
            lap = base + (th * d * (.75 if long_ else .20) + up * 0) * k      # a jacket's skirt lies along the lap; a shirt just reaches it
            lap[1] = max(lap[1], (hip + th * ((lap - hip) @ th) + up * .080 * k)[1])
            seat = base + np.array([0, -1.]) * min(d, .05 + .075) * k
            seat[1] = max(seat[1], hip[1] - (_under(G['s']) - .004) * k)       # never through the chair
            seat[0] += g * .030 * k * np.clip((d - .03) / .07, 0, 1) ** 2      # and rounded in over his seat, no pointed tail
            Q[i] = Q[i] * (1 - lift) + (lap * fx + seat * (1 - fx)) * lift
    return Q


def _side_clothes(S, G, m):
    """What shows of the clothes from the side, each garment its own drawing."""
    if 'side' in _garb(G['s']):
        return _garb(G['s'])['side'](S, G, m)
    if _kit(G['s'], 'paint'):
        _kit(G['s'], 'paint')(S, G, m)
        for e in S.edge(m):
            S.stroke(e, 1, closed=True)
        return _robe(S, G, m) if G['s']['wear'] == 'robe' else None
    {'two_piece': _side_suit, 'robe': _robe, 'armour': _side_armour, 'bomber': _side_bomber}[G['s']['wear']](S, G, m)


def _side_suit(S, G, m):
    """The lapel's edge, a sliver of shirt and tie (or of an open neck), the pocket."""
    if G['s'].get('unbuttoned'):
        import blocks_open
        return blocks_open.side(S, G, m)
    s, g = G['s'], G['face']
    f = lambda y: _w(G, y)[1]
    at = lambda p: body(G, np.array(p, float) * [g, 1])
    fold = math.degrees(math.acos(float(np.clip(_on(G, .05)[2] @ _on(G, .33)[2], -1, 1))))
    bot = (.165 if s.get('tie') else .235) + .10 * float(np.clip((fold - 20) / 25, 0, 1))        # bent double, the lapels close lower down
    ys = np.linspace(bot, .485, 12)
    fr = [(f(min(y, .455)) + .02, y) for y in ys]
    inn = [(f(min(y, .455)) - (.036 if s.get('tie') else .024) * np.clip((y - bot) / .30, 0, 1) ** .8 - .001, y) for y in ys]
    th = _throat(G)
    if th and s.get('tie'):                                          # the shirt's collar needs its room between the neck and the lapel
        inn = [(min(x, x + (th[0] - .012 - x) * float(np.clip((y - .36) / .10, 0, 1))), y) for x, y in inn]
    v = np.minimum(S.poly(at(fr + inn[::-1])), m)
    S._ink(v, 0, 0, s['shirt'])
    if not s.get('tie'):                                             # an open neck: skin above the top button
        q = np.minimum(S.poly(at([(f(.40) + .02, .372), (f(.40) - .004, .380), (f(.455) - .05, .50), (.2, .50)])), m)
        S._ink(q, 0, 0, B.face_of(s).P['col']['shade'])
    if s.get('tie'):
        t = [(f(min(y, .455)) + .02, y) for y in ys] + [(f(min(y, .455)) - .015 * np.clip((y - bot) / .10, 0, 1), y) for y in ys[::-1]]
        q = np.minimum(S.poly(at(t)), m)
        S._ink(q, 0, 0, s['tie'])
        S.line(at(t[len(ys):]), .7, clip=m)
    lap = [(f(.455) - .058, .505), (f(.455) - .060, .47), (f(.42) - .078, .425), (f(.42) - .078, .425), (f(.41) - .050, .420), (f(.41) - .050, .420), (f(.39) - .066, .395), (f(.39) - .066, .395), (f(.30) - .040, .30), (f(bot + .035) - .012, bot + .035), (f(bot), bot)]
    if th and s.get('tie'):
        lap = [(min(x, x + (th[0] - .040 - (f(.455) - .058)) * float(np.clip((y - .36) / .10, 0, 1))), y) for x, y in lap]
    S._ink(np.minimum(S.poly(at(np.vstack([_curve(lap, False), inn]))), m), 0, 0, s['top'])
    if _kit(s, 'cloth'):                                             # a pattern in the cloth itself (a check)
        _kit(s, 'cloth')(S, G, m)
    S.line(at(inn), .9, clip=m)
    S.line(at(_curve(lap, False)), .85, clip=m)
    S.stroke(S.edge(m)[0], 1, closed=True)
    if s.get('pin') and G['view'] == 'right':                            # the pin, on his right breast
        from blocks_wear import pin_face
        for q, c, w, closed, smooth in pin_face(f(.36) - .078, .362, sx=.72):
            q = at(_curve(np.array(q)) if smooth and closed else np.array(q))
            if c:
                S.shape(S.poly(q), c, w, clip=m) if w else S._ink(np.minimum(S.poly(q), m), 0, 0, c)
            else:
                S.line(q, w, clip=m)
    if s.get('square') and G['view'] == 'left':                          # the pocket square, on his left
        x = f(.36) - .082
        S.shape(S.poly(at(_curve(np.array([(x - .015, .350), (x - .015, .350), (x - .017, .362), (x - .008, .370), (x, .367), (x, .367), (x + .008, .376), (x + .015, .366), (x + .015, .352), (x + .015, .352)])))), s['square'], .7, clip=m)
        S.line(at([(x - .019, .347), (x + .019, .352)]), .8, clip=m)
    if _bend_hip(G) < 30:
        S.line(at(_curve(B.np.array([(.035, .030), (.035, .030), (-.045, .036), (-.045, .036), (-.045, .006), (-.045, .006), (.035, .000), (.035, .000)]))), 1.05, clip=m)


def _side_bomber(S, G, m):
    """The Patriot's jacket from the side: ribbed hem, a pocket's slant, the poppy edge on when it is his left side we see."""
    s, g, top = G['s'], G['face'], G['s']['top']
    fr = _over([(_w(G, y)[1], y) for y in np.linspace(.455, .02, 13)])
    f = lambda y: float(np.interp(y, [q[1] for q in fr][::-1], [q[0] for q in fr][::-1]))
    at = lambda p: body(G, np.array(p, float) * [g, 1])
    q = m & S.poly(_hem_band(G, at, -.052))
    S.fill(q, dk(top, .74))
    up = _on(G, 0.)[2]
    for x in np.linspace(-.20, .24, 27):
        a = _hem_band(G, at, -.057, x)
        S.line([a, a - up * .032 * G['k']], .5, dk(top, 1.35), clip=q)
    S.line(_hem_band(G, at, -.052, None), 1, clip=m)
    if _bend_hip(G) < 40:
        S.line(at([(f(.115) - .085, .115), (f(.04) - .055, .040)]), .8, dk(top, 1.9), clip=m)
    if G['view'] == 'left':
        _poppy(S, G, f(.338) - .020, .338, .0245, .55, m)
    S.stroke(S.edge(m)[0], 1, closed=True)


def _hem_band(G, at, y, x=0):
    """The ribbed hem of a short jacket: its area, one place along its top (x) or the whole top line (None). Sat down it runs along the lap."""
    xs = np.linspace(-.34, .40, 40)
    P = np.array([(q, y) for q in xs]) if x is None or x == 0 else np.array([(x, y)])
    Q = at(P)
    if G['side'] and _lift(G) > 0:
        ends = np.array([(-_w(G, .02)[2] * G['face'], y), (_w(G, .02)[1] * G['face'], y)])
        a, b = _seated_skirt(G, ends, body(G, ends))
        u = ((P[:, 0] + _w(G, .02)[2]) / (_w(G, .02)[1] + _w(G, .02)[2]))[:, None]
        Q = Q + (a + (b - a) * u - Q) * min(1., _lift(G) * 1.5)
    if x is None:
        return Q
    return np.vstack([Q, Q[::-1] - _on(G, 0.)[2] * .12 * G['k']]) if x == 0 else Q[0]


def _poppy(S, G, x, y, r, sq, m):
    """The poppy, sq: how far it is turned from us (1 full on)."""
    at = lambda p: body(G, np.array(p, float) * [G['face'], 1])
    pet = [(x + sq * r * (.78 + .22 * abs(math.cos(2 * a))) * math.cos(a), y + r * .92 * (.78 + .22 * abs(math.cos(2 * a))) * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 33)[:-1]]
    S.shape(S.poly(at([(x - sq * r * .2, y - r * .3), (x - sq * r * 1.6, y - r * 1.25), (x - sq * r * .5, y - r * 1.05)])), (52, 110, 56), .7, clip=m)
    S.shape(S.poly(at(pet)), (206, 32, 38), .85, clip=m)
    S.fill(S.poly(at([(x + sq * r * .30 * math.cos(a), y + r * .30 * math.sin(a)) for a in np.linspace(0, 2 * np.pi, 13)[:-1]])) & m, (24, 22, 22))


def _side_armour(S, G, m):
    """Thor from the side: bare neck, breastplate with its disc edge on, belt, and the cape over the shoulder and down the back."""
    s, g = G['s'], G['face']
    f, b = (lambda y: _w(G, y)[1]), (lambda y: _w(G, y)[2])
    at = lambda p: body(G, np.array(p, float) * [g, 1])
    nk = _curve([(-.14, .487), (-.02, .484), (.040, .468), (f(.44) + .03, .430)], False)
    S.fill(m & S.poly(at(np.vstack([nk, [(.3, .60), (-.3, .60)]]))), B.face_of(s).P['col']['shade'])
    S.line(at(nk), 1, clip=m)
    for r, c, w in ((.026, s['metal'], .9), (.013, dk(s['metal'], .78), .6)):
        S.shape(S.poly(at([(f(.392) - .022 + r * .45 * math.cos(t), .388 + r * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 33)[:-1]])), c, w, clip=m)
    S.line(at(_curve([(f(.24) + .01, .222), (f(.24) - .05, .230), (f(.27) - .085, .262), (f(.33) - .080, .330)], False)), .8, clip=m)
    S.line(at(_curve([(f(.14) + .01, .138), (f(.14) - .07, .150)], False)), .8, clip=m)
    S.shape(S.poly(at([(-.36, .085), (.36, .085), (.36, .038), (-.36, .038)])), (74, 56, 46), .9, clip=m)
    S.shape(S.poly(at([(f(.06) - .022, .092), (f(.06) + .02, .092), (f(.06) + .02, .030), (f(.06) - .022, .030)])), s['metal'], .9, clip=m)
    S.stroke(S.edge(m)[0], 1, closed=True)
    _cape(S, G)


# ------------------------------------------------------------------------------------------------ robes and capes
def _hem_y(G, d):
    """d metres below the hips, but never into the floor."""
    return max(_on(G, 0.)[0][1] - d * G['k'], G['J']['F'].get('floor', 0.) + .045 * G['k'])


def _skirt(G):
    """The long loose part of a robe or cape as flat outlines (points in the picture). It hangs straight down from the body, trails and swings (track gives 'sway'), is pushed
    by the legs, and sat down falls open beside the lap to the floor. Side: 'near' the piece on our side, 'far' the inside of the other. Front: 'L', 'R', 'far'. Back: 'back'."""
    s, k, g = G['s'], G['k'], G['face']
    cape = bool(s.get('cape'))
    L = (s['thigh'] + s['shin']) * (.90 if cape else s.get('robe_long', .86))      # robe_long: a shorter coat (a lab coat .50, an overcoat .56)
    c0 = _on(G, 0.)[0]
    sw, sat = G.get('sway', 0.) / k, _lift(G)
    lk = .35 + .65 * s['limb']
    u = np.linspace(0, 1, 9)
    yh = _hem_y(G, L)
    if G['side'] and not cape and not G['act'] and sat > 0:           # sat side on, he sits on its tail; the front on our side falls over his thigh and hangs beside the seat, a hand or two below it
        yh = yh * (1 - sat) + (c0[1] - min(.62 * L, .36) * k) * sat
    if G.get('satb', 0) > 0 and not cape and not G['act']:           # sat with his back to us: spread on the seat he sits on, not a sheet to the floor
        yh = yh * (1 - G['satb']) + (c0[1] - (_under(s) + .004) * k) * G['satb']
    Y = lambda t: c0[1] + (yh - c0[1]) * t                             # down the skirt, 0 the hips, 1 the hem
    legx = []                                                          # where each leg is at the hem's height, from the hips
    for sd in 'LR':
        K, A = G['kn' + sd], G['an' + sd]
        t = np.clip((yh - K[1]) / min(A[1] - K[1], -1e-3), 0, 1) if A[1] < K[1] - 1e-3 else 1.
        legx.append(((K + (A - K) * t)[0] - c0[0]) / k)
    if G['side']:
        f, b = (lambda y: _w(G, y)[1]), (lambda y: _drape(G, y)[2])
        q = [x * g for x in legx]
        lb, lf = min(q) - .068 * lk, max(q) + .068 * lk
        swg = sw * g
        hb = -b(.02) - .030 + swg
        hb = hb - np.logaddexp(0, (hb - lb + .015) / .02) * .02 * (1 - sat)         # the leg behind pushes it back, softly
        bend_ = lambda a, z, e: a + (z - a) * u ** e
        z = .014 if cape or s.get('robe_long') else 0.                  # a coat clears the seat of the trousers under it
        bs = [(-b(.10) - z, .10), (-b(.05) - z, .05)] if cape else [(-b(.16), .16), (-b(.10) - z * .35, .10), (-b(.05) - z * .8, .05)] if z else [(-b(.10), .10), (-b(.05), .05)]
        back = np.stack([c0[0] + g * k * bend_(-b(.02) - z, hb, 1.15), Y(u)], 1)
        ease = ((1 - u) ** 2)[:, None]                                   # it leaves the body where the body is, however he leans
        back = back + (body(G, [(g * (-b(.02) - z), .0)])[0] - back[0]) * ease
        back = np.vstack([body(G, np.array(bs) * [g, 1]), back])
        if cape:
            x0, hf = -b(.10) + .085, -b(.02) + .135 + .85 * swg
            front = np.stack([c0[0] + g * k * bend_(x0, hf, 1.), Y(u)], 1)
            seat = np.stack([c0[0] + g * k * (-b(.02) + .075 + 0 * u), Y(u)], 1)
            ft = body(G, np.array([(x0 - .004, .10), (x0 - .002, .05)]) * [g, 1])
        else:
            x0 = f(.05) - .040
            hf = .075 + swg + .45 * max(0., lf - .075)
            front = np.stack([c0[0] + g * k * bend_(x0, hf, 1.), Y(u)], 1)
            H, K = G['hip' + G['near']], G['kn' + G['near']]
            lap = H + (K - H) * .50 + [0, .070 * k * lk]
            a = np.clip(u / .25, 0, 1)[:, None]
            seat = (c0 + [g * x0 * k, .03 * k]) * (1 - a) + lap * a
            seat[:, 1] = np.where(u > .25, lap[1] + (yh - lap[1]) * (u - .25) / .75, seat[:, 1])
            seat[:, 0] += g * .02 * k * np.clip((u - .25) / .75, 0, 1)
            ft = body(G, np.array([(f(.10) - .034, .10), (f(.06) - .036, .055)]) * [g, 1])
        if not cape and not G['act'] and sat > 0:
            seat[:, 0] -= g * .07 * k * np.clip((u - .25) / .75, 0, 1) ** 1.6      # its front edge falls back from the lap in a curve, and its tail comes forward under him
            back[-len(u):, 0] += g * .09 * k * (u ** 2) * sat
        front = front * (1 - sat) + seat * sat
        front = front + (body(G, [(g * x0, .0)])[0] - front[0]) * ease * [1, 0]
        front = np.vstack([ft, front])
        hem = lambda a, z, dip: np.array([a + (z - a) * t + [0, -dip * k * math.sin(math.pi * t)] for t in (.25, .5, .75)])
        near = np.vstack([front, hem(front[-1], back[-1], .010), back[::-1]])
        fr2 = front + np.array([g * .030 * k, .012 * k]) * np.r_[0, 0, u][:, None] * (1 - sat)
        far = np.vstack([fr2, hem(fr2[-1], back[-1] + [0, .012 * k], .0), (back + [0, .012 * k])[::-1]])
        return dict(near=near, far=far, front=front, back=back)
    o = 1 if G['view'] == 'front' else -1
    w = _drape(G, .06)[0] + (.012 if cape else 0.)
    hx = max(w + .050, max(abs(x - sw * .3) for x in legx) + .062 * lk + .012)
    hx += .02 * sat
    side = lambda sg, a, z, e=1.: np.stack([c0[0] + k * (sg * (a + (z - a) * u ** e) + sw * u ** 1.4), Y(u)], 1)
    top = lambda sg, x, y: body(G, [(sg * x, y)])
    out = {}
    out_ = {}                                                      # a crouch with the knees wide: a coat hangs over them, and parts so that the legs show between its fronts
    for sd in 'LR' if not cape and sat < .05 else ():
        q = G['kn' + sd]
        x, h = abs(q[0] - c0[0]) / k, np.maximum(Y(u) - q[1], 0) / k
        if x > .20:
            out_[int(np.sign(q[0] - c0[0]))] = x * np.exp(-(h / .22) ** 2) * min(1., (x - .20) / .06)

    def pushed(sg, P, r):
        if sg in out_:
            n = len(u)
            now = (P[-n:, 0] - c0[0]) * sg / k
            P[-n:, 0] = c0[0] + sg * k * (now + np.logaddexp(0, (out_[sg] + r - now) / .02) * .02)
        return P
    e = {sg: pushed(sg, np.vstack([top(sg, w - .002, .10), top(sg, w - .001, .05), side(sg, w + .001, hx)]), .080 * lk + .014) for sg in (1, -1)}
    hem = lambda a, z, dip: np.array([a + (z - a) * t + [0, -dip * k * math.sin(math.pi * t)] for t in np.linspace(.1, .9, 9)])
    out['back'] = np.vstack([e[1], hem(e[1][-1], e[-1][-1], .022), e[-1][::-1]])
    lift = np.array([0, .016 * k])
    out['far'] = np.vstack([e[1] + lift, hem(e[1][-1] + lift, e[-1][-1] + lift, .010), (e[-1] + lift)[::-1]])
    if sat > 0:                                                    # sat on it: only what hangs beside him shows, never a sheet in front of the chair
        y1 = min(c0[1] + (yh - c0[1]) * (1 - sat), c0[1] - (.095 * k if cape else 0.))
        out['cut'] = y1
        out['far'] = out['far'] if cape or c0[1] - y1 > .10 * k else None
    if not cape:
        n = _neck_w(G)
        turn_ = lambda P: P                                          # noqa: E731
        if G.get('turned'):                                          # turned in, the skirts slide the way he faces as the body does; what body() laid has done so already
            wide = lambda y: G['half'][1][int(np.argmin(abs(G['half'][0])))] + (hx - w) * float(np.clip((c0[1] - y) / (c0[1] - yh), 0, 1))      # noqa: E731
            turn_ = lambda P: np.array([[c0[0] + _inward(G, (x - c0[0]) / k, -.03, wide(y)) * k, y] if y <= c0[1] + 1e-6 else [x, y] for x, y in P])      # noqa: E731
        for sd, sg in (('a', 1), ('b', -1)):
            gp = s.get('gape', 0.)                                 # a coat worn less open: its fronts this much nearer the middle
            xi = max(n + .066, .105) + .055 * sat - gp
            inn = pushed(sg, np.vstack([side(sg, n + .070 - gp, xi)]), -.02)
            up_ = body(G, np.array([(sg * (n + .030), .520), (sg * (n + .040), .47), (sg * (n + .056 - gp * .8), .38), (sg * (n + .066 - gp), .22), (sg * (n + .070 - gp), .08)]))
            out[sd] = (np.vstack([_curve(up_, False), turn_(inn)]), turn_(e[sg]))
        if G.get('turned') and out['far'] is not None:
            a, b = turn_(e[1]), turn_(e[-1])
            out['far'] = np.vstack([a + lift, hem(a[-1] + lift, b[-1] + lift, .010), (b + lift)[::-1]])
    return out


def _lining(S, G):
    """The inside of a robe or cape, seen behind the legs."""
    s = G['s']
    col = s.get('cape') or (s.get('robe') if s['wear'] == 'robe' else None)
    if not col or G['view'] == 'back' or G['side'] and s.get('cape'):
        return
    if G.get('sat', 0) > 0 and not s.get('cape') and v_front(G) and not G['act']:      # sat facing us, a long coat's skirts fall beside the thighs, behind the legs (blocks_sat)
        import blocks_sat
        return blocks_sat.panels(S, G)
    P = _skirt(G)
    p = P['far']
    if p is None:
        return
    if s.get('cape'):                                              # from the shoulders down, beside the body
        w = _w(G, .40)[0]
        p = np.vstack([body(G, [(-w * .80, .455), (w * .80, .455), (w + .012, .40), (_drape(G, .25)[0] + .010, .25)]), p, body(G, [(-_drape(G, .25)[0] - .010, .25), (-w - .012, .40)])])
    m = S.poly(p)
    if 'cut' in P:
        m[max(0, int(S.pt([0, P['cut']])[1])):] = 0
    S.shape(m, dk(col, .72))


def _robe(S, G, m):
    """The school robe over the jumper: open fronts, its hood lying on the back, worn loose to the shins."""
    s, g, k, r = G['s'], G['face'], G['k'], G['s']['robe']
    P = _skirt(G)
    if G['view'] == 'back':
        c0 = _on(G, 0.)[0]
        for sg in (1, -1):                                             # two folds only
            a = P['back']
            hx = (a[:, 0].max() - a[:, 0].min()) / 2 / k
            yh = a[:, 1].min()
            q = [c0 + [k * (sg * (.050 + (hx * .52 - .050) * t) + G.get('sway', 0.) / k * t ** 1.4), (yh - c0[1] + .03 * k) * t] for t in np.linspace(.12, .97, 8)]
            S.line(q, .6, clip=m)
        return
    if G['side']:
        f, b = (lambda y: _w(G, y)[1]), (lambda y: _w(G, y)[2])
        at = lambda p: body(G, np.array(p, float) * [g, 1])
        n = .0
        if _kit(s, 'paint'):                                           # a coat: what is under it is the garment's own drawing
            return _coat_side(S, G, m, P)
        tr = ((122, 34, 42), (206, 158, 62))
        ys = np.linspace(.345, .50, 9)                                  # shirt and tie above the jumper's striped neck
        fx = [f(min(y, .455)) for y in ys]
        cut = lambda d: [(x - .050 * ((y - .345) / .155) ** .8 - d, y - d * .5) for x, y in zip(fx, ys)]
        for d, c in ((.018, tr[0]), (.012, tr[1]), (.006, tr[0]), (0., s.get('shirt', (238, 238, 236)))):
            q = m & S.poly(at(cut(d) + [(x + .04, y) for x, y in zip(fx, ys)][::-1]))
            S.fill(q, c)
            if d in (.018, 0.):
                S.line(at(cut(d)), .75, clip=m)
        q = m & S.poly(at([(x - .013, y) for x, y in zip(fx, ys)] + [(x + .04, y) for x, y in zip(fx, ys)][::-1]))
        S.fill(q, tr[0])
        S.line(at([(x - .013, y) for x, y in zip(fx, ys)]), .7, clip=m)
        S.stroke(S.edge(m)[0], 1, closed=True)
        up = [(.030, .53), (f(.455) - .062, .490), (f(.42) - .058, .43), (f(.36) - .046, .36), (f(.25) - .036, .25), (f(.16) - .034, .16)]
        body_part = m & S.poly(np.vstack([at(_curve(up, False)), at([(f(.10) - .034, .10), (f(.06) - .036, .04), (-.30, .04), (-.30, .56)])]))
        S.shape(_close(body_part | S.poly(P['near']), .12 * k * S.px), r, soft=.012 * k * S.px)
        hood = [(-.052, .528), (-.052, .528), (-b(.45) - .008, .480), (-b(.39) - .020, .390), (-b(.33) - .022, .315), (-b(.29) - .006, .290), (-b(.30) + .040, .325), (-.052, .40), (-.030, .49)]
        S.shape(S.poly(at(_curve(hood))), r, .9)
        return
    for sg, sd in ((1, 'a'), (-1, 'b')):
        inn, outr = P[sd]
        if G.get('sat', 0) > 0 and v_front(G) and not G['act']:
            import blocks_sat
            inn, outr = blocks_sat.front_of(G, sg, inn, outr)
        top = m & S.poly(np.vstack([inn[inn[:, 1] > _on(G, .06)[0][1]], body(G, [(sg * .40, .06), (sg * .40, .56)])]))
        low = S.poly(np.vstack([inn[inn[:, 1] < _on(G, .09)[0][1]], [(inn[-1] + outr[-1]) / 2 - [0, .006 * k]], outr[::-1]]))
        S.shape(_close(top | low, .12 * k * S.px), r, soft=.016 * k * S.px if G.get('sat', 0) > .5 else None)
    if _kit(s, 'paint'):
        return
    x, y = .105 * s['wide'], .372
    S.shape(S.poly(body(G, _curve([(x - .013, y), (x - .013, y), (x + .013, y + .003), (x + .013, y + .003), (x + .012, y - .020), (x, y - .034), (x - .012, y - .021)]))), (150, 48, 52), .7, clip=m)


def _coat_side(S, G, m, P):
    """The near front of an open long coat, from the side."""
    s, g, k = G['s'], G['face'], G['k']
    f = lambda y: _w(G, y)[1]
    at = lambda p: body(G, np.array(p, float) * [g, 1])
    up = [(.030, .53), (f(.455) - .062, .490), (f(.42) - .058, .43), (f(.36) - .046, .36), (f(.25) - .036, .25), (f(.16) - .034, .16)]
    q = m & S.poly(np.vstack([at(_curve(up, False)), at([(f(.10) - .034, .10), (f(.06) - .036, .04), (-.30, .04), (-.30, .56)])]))
    if _lift(G) > 0:                                                     # sat down, it covers his seat too
        q = q | m & S.poly(at([(-.02, .06), (-.02, -.20), (-.34, -.20), (-.34, .06)]))
    S.shape(_close(q | S.poly(P['near']), .12 * k * S.px), s['robe'], soft=.012 * k * S.px)


def _cape(S, G):
    """The cape on our side: over the shoulder and down the back from the side, the whole back from behind."""
    s, g, k = G['s'], G['face'], G['k']
    P = _skirt(G)
    b = lambda y: _drape(G, y)[2]
    at = lambda p: body(G, np.array(p, float) * [g, 1])
    c = s['cape']
    if G['side']:
        up = [(.044, .464), (.044, .464), (.062, .430), (.050, .36), (-.005, .24), (-b(.14) + .088, .14)]
        bk = [(-b(.14) - .010, .14), (-b(.28) - .014, .28), (-b(.40) - .016, .40), (-b(.45) - .010, .455), (-.082, .487), (-.082, .487), (-.02, .483), (.018, .475)]
        q = np.vstack([at(_curve(up, False)), P['near'], at(_curve(bk, False))])
        G['caped'] = S.poly(q)
        S.shape(G['caped'], c, soft=.014 * k * S.px)
        f, bb = P['front'], P['back']
        for t in (.42,):
            S.line((bb * (1 - t) + f * t)[2:-1], .6)
        return
    w, n = _w(G, .40)[0], _neck_w(G)
    e = P['back']
    r = _curve([(0, .479), (n * .6, .481), (n + .027, .488), (n + .027, .488), (.150 * s['wide'], .482), (.190 * s['wide'], .460), (w + .018, .39), (_drape(G, .28)[0] + .012, .28), (_drape(G, .14)[0] + .012, .14)], False)
    q = np.vstack([body(G, r * [1, 1]), e, body(G, (r * [-1, 1])[::-1])])
    m = S.poly(q)
    S.shape(m, c)
    c0, yh = _on(G, .30)[0], e[:, 1].min()
    hx = (e[:, 0].max() - e[:, 0].min()) / 2 / k
    for x0, x1 in ((-.085, -.44), (.085, .44)):
        S.line([c0 + [k * (x0 + (x1 * hx - x0) * t) + G.get('sway', 0.) * t ** 1.4, (yh - c0[1] + .03 * k) * t] for t in np.linspace(.05, .97, 10)], .6, clip=m)


def _bend_hip(G):
    th = B.unit(G['kn' + G['near']] - G['hip' + G['near']])
    return math.degrees(math.atan2(abs(th[0]), -th[1]))


def _neck_w(G):
    s = G['s']
    n = B.face_of(s).P['neck']
    return n['w'] * (1 + n.get('flare', .12)) * G['J']['u'] / G['k']


def _collar(S, G):
    """What stands round the neck: a shirt collar and tie knot, an open collar, a school shirt in a robe, or a jacket's stand collar."""
    s, v, g = G['s'], G['view'], G['face']
    G['leaf'] = None
    if _kit(s, 'collar'):
        return _kit(s, 'collar')(S, G)
    if s['wear'] == 'armour':
        return
    n = _neck_w(G)
    nk = B.face_of(s).P['neck']
    q = (nk['front'] - nk['back']) / 2 * B.head_unit(s) / .0685                # how deep this neck is, seen from the side, beside the first one drawn
    if 'collar' in _garb(s):
        return _garb(s)['collar'](S, G, n, q)
    if s['wear'] == 'bomber':
        return _stand(S, G, n, q)
    sh, top = s.get('shirt', (238, 238, 236)), s['robe'] if s['wear'] == 'robe' else s['top']
    tie = s.get('tie') or ((122, 34, 42) if s['wear'] == 'robe' else None)
    at = lambda p: body(G, _curve(np.array(p, float) * [g, 1]))
    if v == 'front' and tie:
        for sg in (1, -1):
            p = _curve(np.array([(.004, .490), (.004, .490), (n * .6, .497), (n * 1.02, .520), (n * 1.02, .520), (n * 1.13, .499), (n * 1.13, .499), (n + .004, .474), (n - .020, .434), (n - .020, .434), (.018, .468)]) * [sg, 1])
            S.shape(S.poly(body(G, p)), sh, .85)
        w_ = .0175 * s.get('knot', 1.)                                 # `knot` in a person's look: how fat he ties it, beside everyone else's
        b_ = .0125 * (1 + .25 * (s.get('knot', 1.) - 1))
        S.shape(S.poly(body(G, _curve([(-w_, .492), (-w_, .492), (w_, .492), (w_, .492), (b_, .455), (b_, .455), (-b_, .455), (-b_, .455)]))), tie, .85)
        for x, y in ((-.007, .484), (.007, .484), (0, .474), (-.006, .464), (.006, .464)) if s.get('tie_dots') else ():      # the knot has the tie's own pattern
            S.fill(S.disc(body(G, [(x, y)])[0], .0021 * G['k']), s['tie_dots'])
    elif v == 'front':                                             # open at the neck: one leaf each side, down to the top button
        G['leaf'] = S.mask()
        for sg in (1, -1):
            p = _curve(np.array([(.003, .366), (.003, .366), (n * .52, .430), (n - .003, .486), (n * 1.02, .522), (n * 1.02, .522), (n + .026, .500), (n + .030, .462), (n + .030, .462), (n + .010, .412), (.004, .360), (.004, .360)]) * [sg, 1])
            S.poly(body(G, p), G['leaf'])
            S.shape(S.poly(body(G, p)), sh, .85)
    elif v == 'back':
        p = [(-n * 1.05, .508), (-n * 1.05, .508), (-n * 1.02, .530), (-n * 1.02, .530), (0, .522), (n * 1.02, .530), (n * 1.02, .530), (n * 1.05, .508), (n * 1.05, .508), (0, .500)]
        S.shape(S.poly(body(G, _curve(p))), sh, .8)
        p = [(-n * 1.22, .490), (-n * 1.22, .490), (-n * 1.10, .518), (-n * 1.10, .518), (0, .508), (n * 1.10, .518), (n * 1.10, .518), (n * 1.22, .490), (n * 1.22, .490), (0, .470)]
        S.shape(S.poly(body(G, _curve(p))), top, .85)
    else:
        F_ = lambda y: _w(G, y)[1]
        if G.get('throat'):
            return _side_collar(S, G, sh, top, tie, F_)
        if tie:
            S.shape(S.poly(at(np.array([(.060, .488), (.060, .488), (.020, .505), (-.050, .540), (-.066, .545), (-.066, .545), (-.076, .522), (-.076, .522), (-.02, .502), (.030, .478), (.062, .440), (.062, .440), (.074, .455), (.066, .478)]) * [q, 1])), sh, .85)
        else:
            S.shape(S.poly(at(np.array([(-.066, .545), (-.066, .545), (-.010, .520), (.030, .494), (F_(.45) - .014, .450), (F_(.38) - .003, .372), (F_(.38) - .003, .372), (F_(.40) - .034, .398), (F_(.43) - .050, .440), (F_(.43) - .050, .440), (-.02, .490), (-.076, .518), (-.076, .518)]))), sh, .85)
        S.shape(S.poly(at(np.array([(-.074, .538), (-.074, .538), (-.092, .505), (-.092, .505), (-.040, .492), (.006, .474), (.006, .474), (.018, .492), (.018, .492), (-.030, .512)]) * [q, 1])), top, .85)


def _throat(G):
    """Side on: (the neck's front, its back) at the collar, metres of a size-1 body, as the neck is drawn; None when it is not drawn flat."""
    if not G.get('throat'):
        return None
    g, k = G['face'], G['k']
    c, ax, up = _on(G, B.COLLAR)
    x = []
    for q, y in zip(G['throat'], (.515, .545)):
        a, b = (q - c) @ ax * g / k, B.COLLAR + (q - c) @ up / k
        x.append(float(np.interp(y, b[::-1], a[::-1])))
    return x


def _side_collar(S, G, sh, top, tie, f):
    """From the side a shirt collar is a band standing round the neck, higher at the nape, with its point at the front, and the jacket's collar lies outside it (the aide of Vetoed; Sam, 24 Dec: "the
    neck and collar ... don't seem to match our usual kits"). Placed from the neck as it is drawn, so it always fits it, and from the chest as it is drawn, so nothing stands out in front of it."""
    g, k = G['face'], G['k']
    c, ax, up = _on(G, B.COLLAR)
    xf, xb = _throat(G)
    pt = lambda a, b: c + ax * g * a * k + up * (b - B.COLLAR) * k
    at = lambda p: S.poly(np.array([pt(a, b) for a, b in _curve(p)]))
    xs = np.linspace(-.02, .20, 160)

    def edge(y):                                                     # the front of the chest, as drawn, at this height
        q = np.round(S.pt(np.array([pt(x, y) for x in xs]))).astype(int)
        ok = (q[:, 0] >= 0) & (q[:, 1] >= 0) & (q[:, 0] < S.W) & (q[:, 1] < S.H)
        on = np.zeros(len(xs), bool)
        on[ok] = G['torso'][q[ok, 1], q[ok, 0]] > 0
        return float(xs[on].max()) if on.any() else f(min(y, .455))
    mid = (xf + xb) / 2
    all_ = S.mask()
    lay_ = lambda m, c: (S.shape(m, c, .85), cv2.bitwise_or(all_, m, all_))
    if tie:
        e, e2 = edge(.470), edge(.455)
        lay_(at([(xf - .004, .506), (xf - .004, .506), (min(xf + .014, e), .500), (min(xf + .014, e), .500), (e + .001, .472), (e2, .455), (e2, .455), (e2 - .017, .450), (e2 - .017, .450)]), tie)
        lay_(at([(xf + .006, .515), (xf + .006, .515), (mid, .531), (xb - .007, .557), (xb - .007, .557), (xb - .015, .520), (xb - .015, .520), (mid, .492), (xf - .038, .476), (xf - .010, .440), (xf - .010, .440),
                    (xf + .009, .488)]), sh)
        a, b = xf - .036, xf - .048
    else:
        e, v = edge(.44), edge(.39)
        lay_(at([(xb - .007, .555), (xb - .007, .555), (mid, .530), (xf + .002, .508), (e - .012, .440), (v - .002, .388), (v - .002, .388), (v - .034, .402), (e - .050, .440), (e - .050, .440),
                    (mid - .01, .488), (xb - .015, .520), (xb - .015, .520)]), sh)
        a = f(.455) - .060
        b = a - .010
    lay_(at([(xb - .009, .541), (xb - .009, .541), (xb - .027, .505), (xb - .027, .505), ((xb + b) / 2 - .004, .476), (b, .462), (b, .462), (a, .488), (a, .488), ((xb + a) / 2 + .002, .507)]), top)
    G['stand'] = cv2.dilate(all_, np.ones((int(S.lw) | 1,) * 2, np.uint8))      # the shoulder's line and the sleeve stop at it


def _stand(S, G, n, q):
    """A jacket's stand collar, zipped up under the chin: one band round the foot of the neck, alike in every view."""
    s, v = G['s'], G['view']
    c = dk(s['top'], 1.12)
    if G['side']:
        p = np.array([(.078, .462), (.078, .462), (.086, .500), (.080, .538), (.080, .538), (0, .546), (-.082, .552), (-.082, .552), (-.094, .515), (-.102, .478), (-.102, .478), (-.01, .462)]) * [q * G['face'], 1]
        G['stand'] = S.poly(body(G, _curve(p)))
        S.shape(G['stand'], c)
        G['stand'] = cv2.dilate(G['stand'], np.ones((int(S.lw) | 1,) * 2, np.uint8))
        return
    a, b, y0 = n * 1.34, n * 1.14, .468
    dip = -.012 if v == 'front' else .004
    p = [(-a, y0 + .012), (-a, y0 + .012), (-b, .546), (-b, .546), (0, .546 + dip), (b, .546), (b, .546), (a, y0 + .012), (a, y0 + .012), (0, y0 + dip)]
    G['stand'] = S.poly(body(G, _curve(p)))
    S.shape(G['stand'], c)
    G['stand'] = cv2.dilate(G['stand'], np.ones((int(S.lw) | 1,) * 2, np.uint8))
    if v == 'front':
        S.line(body(G, [(0, .546 + dip - .004), (0, y0 + dip)]), .9, (112, 112, 122))


SLEEVE = {'coat': [.027, .045, .056, .057, .056, .055, .052, .051], 'robe': [.027, .045, .056, .058, .062, .066, .073, .080], 'bomber': [.028, .046, .058, .060, .059, .057, .050, .045]}


BARE = (0, .10, .22, .36, .47, .53, .64, .84, 1), (.048, .062, .060, .056, .0465, .0445, .0465, .0355, .0275)        # half a man's bare arm, shoulder to wrist (a real forearm and wrist: references/anatomy; the wrist was .034)


def _bare_r(s, t, lk):
    """Half a bare arm's thickness along it. Muscle grows with the build, bone hardly does: a strongman's wrist is little thicker than anybody's (it was 80 in 100 too thick)."""
    bone = np.interp(t, [.30, .50, .64, 1], [0, .35, .45, .75])
    return np.interp(t, *BARE) * (lk if lk <= 1 else lk - (lk - 1) * bone) * (1. if s['sex'] == 'm' else np.interp(t, [.36, .64], [.84, .94]))


def _arm(S, G, sd):
    s, k = G['s'], G['k']
    lk = (.3 + .7 * s['limb']) * s.get('arms', 1.)
    far = G['side'] and sd != G['near']
    f = FAR if far else 1
    Sh, E, Wr = G['sh' + sd], G['el' + sd], G['wr' + sd]
    fa = B.unit(Wr - E)
    r = B.hand_r(s) * k
    skin = dk(B.face_of(s).P['col']['skin'], .5 + .5 * f)
    wear = s['wear']
    base = skin if wear == 'armour' else dk(s['robe'] if wear == 'robe' else s.get('sleeve', s['top']), f)
    soft_ = bool(s.get('soft_guard')) and not G['side'] and B.unit(E - Sh)[1] > .0          # a coloured shoulder of cloth, not a plate: a raised arm lifts it like any sleeve
    own = (wear in ('armour', 'bomber') or bool(s.get('guard') or _kit(s, 'own'))) and not soft_                                 # a sleeve of another colour than the chest: its rounded top shows on the shoulder
    if sd not in G.get('tucked', ()):
        S.shape(S.disc(G['hand' + sd], r), skin)
    if wear in ('two_piece', 'robe') and not _kit(s, 'paint') and G.get('arm', {}).get(sd) != 'fold_under':
        S.shape(S.tube([Wr - fa * .03 * k, Wr + fa * .012 * k], np.array([.037, .038]) * k * (.4 + .6 * lk), start=False), dk(s['shirt'] if wear == 'two_piece' else s['top'], f), .85)
    o = np.zeros(2)
    if not G['side']:
        c, ax, up = _on(G, B.SHY)                                     # the top of the sleeve sits under the shoulder's own slope
        o = (ax * (-1 if (Sh - c) @ ax > 0 else 1) * .002 - up * (_sleeve_r(s) - .013)) * k
    hang = float(np.clip((-B.unit(E - Sh)[1] - (.60 if G.get('arm', {}).get(sd, 'hang') != 'hang' else .45)) / .3, 0, 1))        # 1: the arm hangs; 0: it is held out
    path = _bent(G, Sh + o, E, Wr, .05 + .10 * hang * (_turn(Sh, E, Wr) < 50))
    t = B.along(path)
    if wear == 'armour':                                             # a bare arm, muscled
        rr = _bare_r(s, t, lk) * k
    else:
        rr = np.interp(t, [0, .08, .20, .35, .5, .62, .85, 1], SLEEVE.get('coat' if s.get('robe_long') else wear) or ([.026, .043, .054, .055, .052, .050, .046, .044] if s['sex'] == 'm' else [.023, .038, .048, .050, .049, .047, .043, .042])) * k * lk
    if s.get('short'):                                               # a short sleeve (its length, share of the upper arm) over a bare, muscled arm
        slim = 1. if s['sex'] == 'm' else .84                          # a woman's bare arm and short sleeve are as much slimmer as her long sleeve is (both were a man's: big round sleeves on Karen; Sam, 29 Dec)
        crossed = not G['side'] and G.get('arm', {}).get(sd) in ('fold_over', 'fold_under')
        cut = s['short'] * np.linalg.norm(E - Sh) / (np.linalg.norm(E - Sh) + np.linalg.norm(Wr - E))
        ra = _bare_r(s, t, lk) * k
        ub = np.linspace(max(0., cut - .06), 1, 60)                     # (the path has few points along a straight bone: the bare arm began below its sleeve)
        ba = S.tube(np.stack([np.interp(ub, t, path[:, j]) for j in (0, 1)], 1), np.interp(ub, t, ra), start=False)
        if crossed and sd not in G.get('tucked', ()):                  # bare arms crossed: forearm and hand are one piece of skin, so no wrist line runs through the hand (Sam, 29 Dec: "stray lines")
            ba = ba | S.disc(G['hand' + sd], r)
        S.shape(ba, skin)
        crook = _turn(Sh, E, Wr) > 80 and fa[1] > .45                                # folded back on itself, the forearm lies over the sleeve
        if crook:
            fm = cv2.dilate(ba & S.tube(path[t > .60], ra[t > .60] * 1.05) | S.disc(G['hand' + sd], r) * (sd not in G.get('tucked', ())), np.ones((2 * int(S.lw) + 1,) * 2, np.uint8)) > 0
            bare_ = S.im[fm].copy()
        u = np.linspace(0, cut, max(36, int((t <= cut).sum())))
        path, rr = np.stack([np.interp(u, t, path[:, j]) for j in (0, 1)], 1), np.interp(u / cut, [0, .10, .30, .60, 1], [.030, .044, .057, .062, .064]) * k * lk * slim
        G.setdefault('sleeve_end', {})[sd] = path[-1], B.unit(path[-1] - path[-3])
    m = S.tube(path, rr)
    if not G['side'] and G.get('turned') and G.get('arm', {}).get(sd) in ('lap', 'on_it') and wear != 'armour':
        m = m & ~_shoulder(S, G, Sh, path, rr)
    G.setdefault('arm_m', {})[sd] = m
    bent_ = not s.get('short') and wear != 'armour' and _turn(Sh, E, Wr) > CROOK
    if bent_:
        m = _notch(S, Sh, E, Wr, path, rr, m)
    if hang > .5 and not G['side'] and G.get('torso') is not None and not s.get('short') and wear != 'armour':
        _sliver(S, G, path, m, S.disc(G['hand' + sd], r), Sh, base)
    lift = float(np.clip((B.unit(E - Sh)[1] + .1) / .5, 0, 1)) if (_garb(s) or _kit(s, 'paint') or _kit(s, 'arm')) and not own and not G['side'] and G.get('torso') is not None else 0.
    if lift > 0:                                                     # a raised arm draws the cloth at the armpit up with it: one line from the waist to under the sleeve, no corner
        c_, ax_, _ = _on(G, B.SHY)
        o_ = 1. if (Sh - c_) @ ax_ > 0 else -1.
        L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
        i_ = min(int(np.searchsorted(L_, (.07 + .10 * lift) * k)), len(path) - 2)
        d_ = B.unit(path[i_ + 1] - path[i_ - 1])
        n_ = np.array([-d_[1], d_[0]]) * (1 if np.array([-d_[1], d_[0]]) @ ax_ * o_ > 0 else -1)
        y_ = .36 - .11 * lift
        q0, q1 = path[i_] + n_ * rr[i_], body(G, [(o_ * (_w(G, y_)[0] - .006), y_)])[0]
        c1, c0_ = body(G, [(o_ * _w(G, y_)[0], y_ + .09)])[0], q0 - d_ * .07 * k
        u_ = np.linspace(0, 1, 20)[:, None]
        gus = S.poly(np.vstack([(1 - u_) ** 3 * q0 + 3 * u_ * (1 - u_) ** 2 * c0_ + 3 * u_ ** 2 * (1 - u_) * c1 + u_ ** 3 * q1, body(G, [(o_ * .06, y_), (o_ * .06, .42)]), path[:1]]))
        m = m | gus & ~cv2.erode(G['torso'], np.ones((2 * int(S.lw) + 2 * S.ss + 1,) * 2, np.uint8))      # only beside the body: what is drawn on the chest stays
    hide = None
    painted = m
    if G.get('torso') is not None and not far:                       # the sleeve grows out of the shoulder: no line across the top of the arm
        hide = S.disc(Sh + [0, -.004 * k], (.094 + ((SEAM_SIDE if G['side'] and 'seam' not in s else s.get('seam', SEAM)) - .094) * hang) * k) & cv2.erode(G['torso'], np.ones((2 * S.ss + 1,) * 2, np.uint8))
        if lift > 0:
            hide = hide | cv2.dilate(gus, np.ones((2 * int(S.lw) + 5,) * 2, np.uint8)) & cv2.erode(G['torso'], np.ones((2 * S.ss + 1,) * 2, np.uint8))
        i_e = int(np.argmin(np.linalg.norm(path - E, axis=1)))
        folded = lift > 0 and Wr[1] > E[1] - .06 * k and np.linalg.norm(G['hand' + sd] - Sh) < .30 * k      # a raised arm bent back to the head: only the upper arm grows out of the shoulder
        folded = folded or bent_                                    # and so with any bent arm: closing the gap under the whole of it filled the inside of the elbow
        U = _close((S.tube(path[:i_e + 1], rr[:i_e + 1]) if folded and i_e > 3 else m) | G['torso'], (.02 if G.get('arm', {}).get(sd, 'hang') != 'hang' else .10) * k * S.px) | m         # (closing the gap under the forearm too left a dark spike there)
        inside = 0
        cap = not G['side'] and (hang > 0 or B.unit(E - Sh)[1] < .10)      # hanging or held out, not raised: the slope, the corner, the arm
        if cap:                                                        # the point of the shoulder is round: no corner where the sleeve starts
            U0, U = U, _shoulder(S, G, Sh, path, rr, U)
            if G.get('turned'):                                         # turned in, the coat's top and the shoulder's line met beside the collar with a nick of wall between them (Hegseth, This Again: 2 Jan)
                a_, (_, ax_, up_) = _slope_line(G, Sh)[0], _on(G, B.SHY)
                o_ = ax_ * (1 if (Sh - a_) @ ax_ > 0 else -1)
                U = U | _close(U, .045 * k * S.px) & S.poly([a_ - o_ * .010 * k + up_ * .06 * k, a_ + o_ * .06 * k + up_ * .06 * k, a_ + o_ * .06 * k - up_ * .06 * k, a_ - o_ * .010 * k - up_ * .06 * k])
        near = S.disc(Sh + [0, .030 * k], .095 * k)
        if hang > 0 or cap:                                            # one line from the neck over the shoulder and down the sleeve
            c_ = _on(G, B.SHY)
            near = S.disc(Sh + c_[1] * (0 if G['side'] else .080 * k * np.sign((Sh - c_[0]) @ c_[1])) + [0, -.010 * k], (.150 if G['side'] else .185) * k)
        if cap:                                                        # every line that new curve covers, the body's or the sleeve's, is not drawn
            fresh = (U & ~U0) | (near & U & ~G['torso'] & ~m)
            near = near | cv2.dilate(fresh, np.ones((2 * int(S.lw) + 9,) * 2, np.uint8))
            inside = cv2.dilate(fresh, np.ones((2 * int(S.lw) + 5,) * 2, np.uint8)) & cv2.erode(U, np.ones((3, 3), np.uint8))
        if not G['side'] or _garb(s):
            near = near & ~_kept(S, G, base)
        if s.get('short'):                                              # its hem is the sleeve's own
            d_ = B.unit(path[-1] - path[-3])
            a_, n_, w_ = path[-1] - d_ * .020 * k, np.array([-d_[1], d_[0]]), .4 * k
            near = near & S.poly([a_ + n_ * w_, a_ - n_ * w_, a_ - n_ * w_ - d_ * w_, a_ + n_ * w_ - d_ * w_])
        if G.get('stand') is not None:                                  # a stand collar stays whole beside the shoulder
            near = near & ~G['stand']
        e = np.ones((2 * int(S.lw) + 1,) * 2, np.uint8)
        band = near & cv2.dilate(G['torso'], e) & ~cv2.erode(G['torso'], e)
        if own:
            out_ = ~cv2.erode(G['torso'], e)                           # beyond the chest the sleeve's colour, on the chest only its own rounded top
            keep = S.im.copy()
            S.shape(m, base, hide=band | inside)
            far_in = (band & ~cv2.dilate(m, e)) > 0
            S._ink(band & cv2.erode(U, e[:-1, :-1]), 0, 0, base)
            S.im[far_in] = keep[far_in]
            fil = near & U & ~G['torso'] & ~cv2.erode(m, e)
            S._ink(fil, 0, 0, base)
            painted = m | band & cv2.dilate(m, e) | fil
            near = near & cv2.dilate(painted, e)
        elif B.unit(E - Sh)[1] < -.6:                                   # an arm that hangs leaves the lapel beside it showing
            keep = S.im.copy()
            S.shape(m, base, hide=hide | band | inside)
            own_ = (hide & cv2.erode(G['torso'], np.ones((2 * (int(S.lw) + S.ss) + 1,) * 2, np.uint8))) > 0      # clear of the body's own outline: on white cloth a trace of it showed
            if s.get('short'):                                          # nothing of the bare arm under the sleeve comes back
                own_ = own_ & (cv2.dilate(ba, np.ones((2 * int(S.lw) + 3,) * 2, np.uint8)) == 0)
            if (_kit(s, 'paint') or G.get('arm', {}).get(sd, 'hang') not in ('hang', 'carry', 'lap', 'on_it')) and not s.get('short'):                                        # a forearm laid across the chest covers what is drawn there
                own_ = own_ & (S.tube(path[t >= .5], rr[t >= .5]) == 0)
            if not _kit(s, 'cover'):                                    # cover: the sleeve hides the panels under it
                S.im[own_] = keep[own_]
        else:
            S.shape(m, base, hide=hide | band | inside)
        if not own:
            S._ink(band & cv2.erode(U, e[:-1, :-1]), 0, 0, base)            # the shoulder's outline is one curve, body and sleeve together
            S._ink(near & U & ~G['torso'] & ~cv2.erode(m, e), 0, 0, base)
            if lift > 0 or s.get('short'):                             # under a raised sleeve, or a short one, no trace of the body's outline or the sleeve's own is left inside (it showed beside a collar on white cloth)
                r_ = np.ones((2 * (int(S.lw) + S.ss) + 1,) * 2, np.uint8)
                S._ink((cv2.dilate(G['torso'], r_) & ~cv2.erode(G['torso'], r_) | (cv2.dilate(m, r_) & ~cv2.erode(m, r_) if lift > 0 else 0)) & (near if lift <= 0 else 255) & cv2.erode(U, r_) & S.disc(Sh, .16 * k) & ~_kept(S, G, base), 0, 0, base)
        if G['side'] and sd not in G.get('tucked', ()):                  # a hand up at the chin lies over the shoulder's outline (the line ran across it: Commons, 24 Dec)
            near = near & ~S.disc(G['hand' + sd], r)
        if rustic.ON[0] and G.get('leaf') is not None:                    # the shoulder's line ends under an open collar's leaf (its last bit stood on the collar, a dark speck)
            near = near & ~G['leaf']
        for q in S.edge(U, 3 * S.ss if cap else 3.5 * S.ss):
            S.stroke(q, clip=near, closed=True)
    else:
        S.shape(m, base)
    if s.get('short') and crook:
        d_ = B.unit(path[-1] - path[-3])
        n_ = np.array([-d_[1], d_[0]])
        S.line([path[-1] + n_ * q * rr[-1] for q in (-1, 1)], 1)         # the sleeve's end, also where it lies on the chest; the forearm goes over it
    if hide is not None and hang > (.90 if not G['side'] else 0) and not own and G.get('arm', {}).get(sd) != 'accuse':                       # an arm held away from the body has its corner under the arm, and no line on the chest
        _armhole(S, G, Sh, path, rr, hide, hang, m)
    if s.get('short') and crook:
        S.im[fm] = bare_
    if hide is not None and hang > 0 and not s.get('short') and not own and not _kit(s, 'arm') and not G['side'] and _turn(Sh, E, Wr) > 80 and fa[1] > .45:
        i_ = int(np.argmin(np.linalg.norm(path - E, axis=1)))            # from the crook of the elbow on; no line across it
        d_ = B.unit(path[i_ + 1] - path[i_])
        n_ = np.array([-d_[1], d_[0]])
        n_ = n_ if n_ @ (E - Sh) > 0 else -n_                            # towards the point of the elbow, whose curve goes on unbroken; on the crook's side the line just stops
        w_, c_ = rr[i_], path[i_]
        S.shape(S.tube(path[i_:], rr[i_:], start=False), base, hide=S.poly([c_ + n_ * .94 * w_ + d_ * .22 * w_, c_ + n_ * .94 * w_ - d_ * .3 * w_, c_ - d_ * .3 * w_, c_ + d_ * .22 * w_]) | S.disc(c_, 1.10 * w_) & S.poly([c_ + n_ * .72 * w_ + d_ * 3 * w_, c_ + n_ * .72 * w_ - d_ * 3 * w_, c_ - n_ * 3 * w_ - d_ * 3 * w_, c_ - n_ * 3 * w_ + d_ * 3 * w_]))     # a long sleeve bent up to the face: its forearm lies over the chest with its own outline (the shoulder's one curve had wiped it: engine proof scene, 24 Dec)
    if hide is not None and hang > 0 and not own and not G['side'] and _turn(Sh, E, Wr) > 55:
        _gap(S, G['torso'] | m | near & U, base, near)
    if not bent_ and not s.get('short') and _turn(Sh, E, Wr) > 55:      # cloth folds; bare skin does not (two loose ticks on a bare forearm: Sam, 29 Dec)
        _folds(S, G, Sh, E, Wr, .046 * lk)
    if wear == 'armour' or s.get('guard'):                           # the cape's red cap (or a shoulder guard) over the top of the arm
        i = int(np.searchsorted(t, .15))
        d = B.unit(path[i + 1] - path[i - 1])
        n = np.array([-d[1], d[0]])
        a, w = path[i], .30 * k
        S.recolour(cv2.dilate(painted, np.ones((3, 3), np.uint8)) & S.poly([a + n * w, a - n * w, a - n * w - d * w, a + n * w - d * w]), base, s.get('guard') or s['cape'])
        if soft_:                                                    # one piece of cloth, chest and sleeve: no thread of the sleeve's colour left where they join
            r_ = np.ones((2 * int(.024 * k * S.px) + 1,) * 2, np.uint8)
            in_ = cv2.erode(U if hide is not None else G["torso"] | painted, np.ones((3, 3), np.uint8)) & cv2.dilate(painted, r_) & S.poly([a + n * w, a - n * w, a - n * w - d * w, a + n * w - d * w]) & S.disc(Sh, .19 * k)
            y_, x_ = np.nonzero(in_ & (S.im.max(2) > 78).astype(np.uint8) * 255)
            S.im[y_, x_] = np.array(s['guard'], np.uint8)
        x = np.linspace(-1, 1, 9)
        S.line([a + n * q * (rr[i] + .004 * k) for q in x], 1.1, clip=cv2.dilate(m, np.ones((3, 3), np.uint8)))
    if wear == 'armour':                                             # and a bracer
        a, b = E + (Wr - E) * .34, E + (Wr - E) * .93
        S.shape(S.tube([a, (a + b) / 2, b], np.array([.0555, .051, .043]) * k * lk, start=False), dk(s['top'], f), .95)
    if wear == 'bomber':
        S.shape(S.tube([Wr - fa * .036 * k, Wr + fa * .002 * k], np.array([.047, .044]) * k * lk, start=False), dk(s['top'], .8), .9)
        if G['view'] != 'back' and not far:
            _badge(S, G, sd, Sh, path, rr, m)
    if 'arm' in _garb(s):
        _garb(s)['arm'](S, G, sd, Sh, path, rr, t, m)
    if bent_:                                                        # over the cloth's pattern, under the hand and what it holds
        _crook(S, G, Sh, E, Wr, path, rr, m | (G['torso'] if G.get('torso') is not None else 0), S.disc(G['hand' + sd], r) * (sd not in G.get('tucked', ())))
    if G['J']['F'].get('glide') == 'ahead' and not G['side'] and np.linalg.norm(G['hand' + sd] - E) < .12 * k and sd not in G.get('tucked', ()):      # the forearm points at us: the hand is in front of its own sleeve
        S.shape(S.disc(G['hand' + sd], r), skin)
    how = (G['J']['F'].get('held', s.get('held')) or {}).get(sd)
    if not how and G.get('arm', {}).get(sd) in ('accuse', 'point') and sd not in G.get('tucked', ()):      # a pointing finger (blocks_poses.finger)
        FINGER(S, G, sd)
    if how and sd not in G.get('laid', ()):
        hold(S, G, sd, how)
    if _kit(s, 'arm'):
        _kit(s, 'arm')(S, G, sd, path, rr, m)
    if _kit(s, 'held'):
        _kit(s, 'held')(S, G, sd)


_BADGES = {}


def _badge(S, G, sd, Sh, path, rr, m):
    """The round badge sewn on the top of a sleeve (PP on his left, the other on his right), riding the arm; full face as in his passed drawing."""
    import os
    k = G['k']
    kind = 'pp' if sd == 'L' else 'doodle'
    if kind not in _BADGES:
        _BADGES[kind] = cv2.imread(os.path.join(B.HERE, 'data', 'kit', f'patriot-badge-{kind}.png'), cv2.IMREAD_UNCHANGED)
    b = _BADGES[kind]
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
    at = .125 * k
    c = np.array([np.interp(at, L, path[:, j]) for j in (0, 1)])
    d = B.unit(np.array([np.interp(at + .03 * k, L, path[:, j]) for j in (0, 1)]) - c)
    n = np.array([-d[1], d[0]])
    if not G['side']:                                                  # front on it sits towards the outside of the arm
        mid = _on(G, .30)[0]
        c = c + n * (.014 * k * np.sign((c - mid) @ n))
    D = .078 * k * S.px
    ang = math.atan2(d[0], -d[1])                                      # how far the arm swings from hanging straight
    h, w = b.shape[:2]
    p = S.pt(c)
    s_ = D / h
    ca, sa = math.cos(-ang) * s_, math.sin(-ang) * s_
    M = np.array([[ca, -sa, p[0] - ca * w / 2 + sa * h / 2], [sa, ca, p[1] - sa * w / 2 - ca * h / 2]])
    q = cv2.GaussianBlur(b, (0, 0), max(.01, .35 / s_)) if s_ < 1 else b
    pm = q.astype(np.float32)
    pm[..., :3] *= pm[..., 3:] / 255
    r = int(D * .75)
    x0, y0 = int(p[0]) - r, int(p[1]) - r
    M[:, 2] -= (x0, y0)
    o = cv2.warpAffine(pm, M, (2 * r, 2 * r), flags=cv2.INTER_LINEAR)
    a0, b0, a1, b1 = max(0, x0), max(0, y0), min(S.W, x0 + 2 * r), min(S.H, y0 + 2 * r)
    if a1 <= a0 or b1 <= b0:
        return
    o = o[b0 - y0:b1 - y0, a0 - x0:a1 - x0] * (cv2.erode(m, np.ones((3, 3), np.uint8))[b0:b1, a0:a1, None] > 0)
    R = S.im[b0:b1, a0:a1]
    R[:] = np.clip(R * (1 - o[..., 3:] / 255) + o[..., 2::-1], 0, 255).astype(np.uint8)


def _close(m, z):
    """The mask with its narrow hollows filled; what is cut by the picture's edge grows no lump there."""
    ys, xs = np.nonzero(m.any(1))[0], np.nonzero(m.any(0))[0]
    if not len(ys):
        return m
    r, y0, y1, x0, x1 = z / 2, ys[0], ys[-1] + 1, xs[0], xs[-1] + 1      # by distance, so a wide reach costs no more than a small one
    q = cv2.copyMakeBorder((m[y0:y1, x0:x1] > 0).astype(np.uint8), int(r) + 2, int(r) + 2, int(r) + 2, int(r) + 2, cv2.BORDER_CONSTANT, value=0)
    big = (cv2.distanceTransform(1 - q, cv2.DIST_L2, 5) <= r).astype(np.uint8)
    e = int(r) + 2
    out = m.copy()
    out[y0:y1, x0:x1] |= ((cv2.distanceTransform(big, cv2.DIST_L2, 5) > r)[e:-e, e:-e] * 255).astype(np.uint8)
    return out


def _kept(S, G, base):
    """What the shoulder's line may never paint over: the collar, neck and hair drawn beside it (anything there that is not the garment itself or its ink)."""
    k = G['k']
    c, ax, up = _on(G, B.COLLAR)
    x, y = ax * (_neck_w(G) + .070) * k, up * .20 * k
    q = np.round(S.pt(np.array([c - x - y, c + x - y, c + x + y, c - x + y]))).astype(int)
    x0, y0, x1, y1 = max(0, q[:, 0].min()), max(0, q[:, 1].min()), min(S.W, q[:, 0].max()), min(S.H, q[:, 1].max())
    out = S.mask()
    if x1 <= x0 or y1 <= y0 or getattr(S, 'bare', None) is None:
        return out
    im = S.im[y0:y1, x0:x1].astype(np.float32)
    ink, d = np.array(INK, np.float32), np.array(base, np.float32) - np.array(INK, np.float32)
    w = np.clip((im - ink) @ d / max(1., d @ d), 0, 1)[..., None]
    drawn = (S.im[y0:y1, x0:x1] != S.bare[y0:y1, x0:x1]).any(2)
    other = (np.abs(im - ink - w * d).max(2) > 14) & drawn
    other = cv2.morphologyEx(other.astype(np.uint8) * 255, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    out[y0:y1, x0:x1] = cv2.dilate(other, np.ones((2 * int(S.lw) + 1,) * 2, np.uint8)) & cv2.erode(drawn.astype(np.uint8) * 255, np.ones((5, 5), np.uint8))      # bare page beside it may be filled
    return out


def _shoulder(S, G, Sh, path, rr, U=None):
    """From the collar along a gentle slope, round the point of the shoulder and down the sleeve (references/shoulders: nine cartoon suits and a real one all have the three: slope 18 to 28
    degrees, a clear round corner, then the arm falls). The corner is where the joint is; it was one long curve from neck to elbow until 25 Dec, so nobody had a shoulder."""
    k = G['k']
    c, ax, up = _on(G, B.SHY)
    out = ax * (1 if (Sh - c) @ ax > 0 else -1)
    d = np.gradient(path, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
    n = np.stack([-d[:, 1], d[:, 0]], 1)
    n = n * (1 if n[len(n) // 4] @ (out + up * .6) > 0 else -1)
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
    i = min(int(np.searchsorted(L, .118 * k)), len(path) - 3)
    i = min(int(np.searchsorted(L, (.118 + .055 * float(np.clip(d[i] @ -out / .35, 0, 1))) * k)), len(path) - 3)      # in across him: a longer, softer round
    b, tb = path[i] + n[i] * rr[i], d[i]                               # where the corner has become the sleeve's own edge
    a, t = _slope_line(G, Sh, float(np.clip(d[i] @ -out / .35, 0, 1)))      # an arm that comes in across the body: the corner is rounder still
    ta = B.unit(t - a)
    if ta @ out < .72:                                                 # a short, steep slope (narrow shoulders, turned in): it still turns outwards over the joint, or the round of the sleeve stands up beside it as a bump
        ta = B.unit(out * .72 - up * .69)
    x = np.linalg.norm(b - t)
    h = .56 if ta @ tb < .5 else .40
    w = np.linspace(0, 1, 40)[:, None]
    q = (1 - w) ** 3 * t + 3 * w * (1 - w) ** 2 * (t + ta * h * x) + 3 * w * w * (1 - w) * (b - tb * h * x) + w ** 3 * b
    if U is None:                                                      # what sticks out past that curve: an arm that swings in across him (a hand on the lap, turned in) had the round end of its sleeve standing up beside the slope as a lump (2 Jan)
        o_ = out * .20 * k
        return S.poly(np.vstack([t, q, b + o_, t + o_ + up * .25 * k, t + up * .25 * k]))
    return U | S.poly(np.vstack([a, q, path[i], Sh - up * .03 * k, Sh - out * .05 * k - up * .02 * k, body(G, [(math.copysign(.05, out[0]), .40)])[0]]))


def _gap(S, full, base, near):
    """The gap you see through between a bent arm and the body has its line all the way round (the shoulder's one curve wiped part of it, and left a
    pale corner without a line: engine proof scene, 24 Dec); one too small to see through is cloth."""
    n, L, st, _ = cv2.connectedComponentsWithStats((full == 0).astype(np.uint8), connectivity=4)
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if x == 0 or y == 0 or x + w == S.W or y + h == S.H:
            continue
        q = (L == i).astype(np.uint8) * 255
        if not (q & cv2.dilate(near, np.ones((5, 5), np.uint8))).any():
            continue
        if a < (3 * S.lw) ** 2:
            S._ink(cv2.dilate(q, np.ones((2 * int(S.lw) + 3,) * 2, np.uint8)), 0, 0, base)
        else:
            for e in S.edge(q):
                S.stroke(e, clip=cv2.dilate(near, np.ones((2 * int(S.lw) + 9,) * 2, np.uint8)), closed=True)


def _specks(S, G):
    """Turned in, the shirt and the lapel over it slide by different amounts, and a speck of shirt (or of wall) was left showing outside the collar, up on the shoulder. Nothing but coat is there (2 Jan)."""
    k, s, r = G['k'], G['s'], .065 * G['k']
    _, ax, up = _on(G, B.SHY)
    shirt, bare = np.array(s['shirt'][:3]), getattr(S, 'bare', None)
    for sd in 'LR':
        Sh = G['sh' + sd]
        a = _slope_line(G, Sh)[0]
        o = ax * (1 if (Sh - a) @ ax > 0 else -1)
        q = S.pt(np.array([a - [r, r], a + [r, r]]))
        x0, x1, y0, y1 = max(0, int(q[:, 0].min())), min(S.W, int(q[:, 0].max())), max(0, int(q[:, 1].min())), min(S.H, int(q[:, 1].max()))
        if x1 - x0 < 4 or y1 - y0 < 4:
            continue
        im = S.im[y0:y1, x0:x1].astype(int)
        like = np.abs(im - shirt).max(-1) < 14
        if bare is not None:
            like |= np.abs(im - bare[y0:y1, x0:x1].astype(int)).max(-1) < 6
        n, L, st, cen = cv2.connectedComponentsWithStats(like.astype(np.uint8), connectivity=4)
        for i in range(1, n):
            x, y, w, h, n_ = st[i]
            if not 2 < n_ < 1.3e-4 * (k * S.px) ** 2 or x == 0 or y == 0 or x + w == x1 - x0 or y + h == y1 - y0:
                continue                                               # big, or going on out of this corner: shirt or wall that is meant to be there
            p = np.array([(cen[i][0] - (x1 - x0) / 2), -(cen[i][1] - (y1 - y0) / 2)]) / S.px      # from beside the collar
            if p @ o < (.004 if p @ up > -.006 * k else -.014) * k and p @ up > -.03 * k:
                continue                                               # the collar's own stand
            S._ink(cv2.dilate((L == i).astype(np.uint8) * 255, np.ones((3, 3), np.uint8)), x0, y0, s['top'])


def _sliver(S, G, path, m, hand, Sh, col):
    """An arm that hangs lies against the coat or well clear of it: a gap that is nowhere wider than a thumb is cloth (it was two black lines side by side, or a slot)."""
    k, t = G['k'], G['torso']
    full = m | t
    low = S.poly([Sh + np.array(q) * k for q in ((-.3, -.12), (.3, -.12), (.3, -.75), (-.3, -.75))]) & ~cv2.dilate(hand, np.ones((3, 3), np.uint8))
    if G['s']['wear'] == 'robe':                                        # a long coat's skirts are pieces of their own from the waist down
        low = low & S.poly(body(G, [(-.6, .115), (.6, .115), (.6, .6), (-.6, .6)]))
    g = _close(full, .050 * k * S.px) & ~full & low
    if (g > 127).any():                                                 # only beside the arm: the top of an open coat's V, far from it, is no such gap (2 Jan: it was filled in and came out round)
        g[cv2.distanceTransform((m < 128).astype(np.uint8), cv2.DIST_L2, 3) > .10 * k * S.px] = 0
    if (g > 127).sum() < 4 * S.lw ** 2:
        return
    a = path[path[:, 1] > path[-1, 1] + .03 * k]                        # between the arm's middle and his own, down to the cuff
    if (S.poly(np.vstack([a, _on(G, .02)[0], _on(G, .40)[0]])) & ~full & ~g & low > 127).sum() > 4 * S.lw ** 2:
        return
    q = lambda r: np.ones((2 * int(r) + 1,) * 2, np.uint8)                # noqa: E731
    by = S.im[(cv2.dilate(g, q(S.lw * 7)) & cv2.erode(t, q(S.lw * 2 + S.ss)) & ~m) > 0]      # the colour the coat beside it was painted (a uniform paints its own)
    if len(by):
        c_, n_ = np.unique(by.reshape(-1, 3), axis=0, return_counts=True)
        col = tuple(int(v) for v in c_[n_.argmax()])
    fill = cv2.dilate(g, q(S.lw + S.ss)) & cv2.erode(full | g, q(S.ss))
    if _kit(G['s'], 'rows'):                                           # armour over a shirt: the cloth beside the gap is not one colour all the way down, so each row takes its own
        beside_ = (cv2.dilate(g, q(S.lw * 7)) & cv2.erode(t, q(S.lw * 2 + S.ss)) & ~m) > 0
        for y in np.flatnonzero(fill.any(1)):
            c = S.im[y][beside_[y]]
            if len(c):
                c_, n_ = np.unique(c, axis=0, return_counts=True)
                c_ = c_[c_.sum(1) > 150] if (c_.sum(1) > 150).any() else c_      # not the pen
                col = tuple(int(v) for v in c_[np.argmax([(c == u).all(1).sum() for u in c_])])
            S._ink(fill[y:y + 1], 0, int(y), col)
    else:
        S._ink(fill, 0, 0, col)
    near = cv2.dilate(g, q(S.lw * 2 + S.ss))
    for e in S.edge(full | g):
        S.stroke(e, clip=near & ~hand, closed=True)
    G['torso'] = t | g


def _armhole(S, G, Sh, path, rr, hide, hang, m=None):
    """The inner line of a hanging sleeve stops low, a third to half way down the upper arm (SEAM), its open end bending out with the arm towards the
    shoulder; above it shoulder and sleeve are one shape. So do American Dad, Family Guy, our finished films and a real jacket (Sam, 23 Dec, twice)."""
    k = G['k']
    d = np.gradient(path, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
    n = np.stack([-d[:, 1], d[:, 0]], 1)
    for sg in (1, -1):
        side = n[len(n) // 4] * sg
        if G['side'] and side[0] * G['face'] > 0 or not G['side'] and side @ (Sh - _on(G, B.SHY)[0]) > 0:
            continue                                                   # side on, the line at the front simply stops, clear of the lapel; front on only the inner side has one
        e = path + n * (rr * sg)[:, None]
        w = np.linspace(0, len(e) - 1, 40 * len(e))
        f = np.minimum(w.astype(int), len(e) - 2)
        out = (n[f] * sg)
        e = e[f] + (e[f + 1] - e[f]) * (w - f)[:, None]
        q = np.round(S.pt(e)).astype(int)
        inn = hide[np.clip(q[:, 1], 0, S.H - 1), np.clip(q[:, 0], 0, S.W - 1)] > 0
        i = int(np.nonzero(inn)[0][-1]) if inn.any() else -1
        if i < 1 or i > len(e) - 4:
            continue
        j = min(len(e) - 1, i + 2 + int(np.searchsorted(np.cumsum(np.linalg.norm(np.diff(e[i + 1:], axis=0), axis=1)), .030 * k)))
        p, up = e[i + 1], B.unit(e[i + 1] - e[j])
        if m is not None:                                              # it goes on from the sleeve's drawn edge, never a pen's width beside it
            Z = np.vstack(S.edge(m))
            z = Z[np.argmin(((Z - S.pt(p)) ** 2).sum(1))] - S.pt(p)
            p = p + (np.array([z[0], -z[1]]) / S.px if np.hypot(*z) < .02 * k * S.px else 0)
        c = p + up * .030 * k
        end = c + B.unit(up - out[i] * .40) * .028 * k * hang
        G.setdefault('seam', []).append((float(np.linalg.norm(end - Sh)) / (G['s']['uarm'] * k), float((end - p - up * ((end - p) @ up)) @ -out[i]) / k))      # how far down the upper arm it stops; how far it bends out
        u = np.linspace(0, 1, 24)[:, None]
        S.line((1 - u) ** 2 * p + 2 * u * (1 - u) * c + u * u * end, 1., clip=G['torso'])


_BARE = {}


def _without(F):
    """The same traced head with its glasses off."""
    if id(F) not in _BARE:
        c = copy.copy(F)
        c.P = {n: v for n, v in F.P.items() if n != 'glasses'}
        _BARE[id(F)] = c
    return _BARE[id(F)]


def head_roll(G):
    """How far the head leans over in the picture, degrees clockwise."""
    Rh, v = G['J']['R'][B.B['head']], G['view']
    if G['side']:
        roll = math.degrees(math.atan2(Rh[0, 1], Rh[1, 1])) * .9
    else:                                                            # from ear to ear, so that a deep nod is not read as a tilt
        o = 1 if v == 'front' else -1
        roll = float(np.clip(-math.degrees(math.atan2(o * Rh[1, 0], abs(Rh[0, 0]) + .3)) * 1.3, -26, 26))
    return roll + float(G['J']['F'].get('tilt', 0.)) * G['face']


def head_pivot(G):
    """(where the head hangs in the picture, the spine at the collar, the neck)."""
    s, J = G['s'], G['J']
    A2 = _on(G, B.COLLAR)
    neck3 = (J['R'][B.B['neck']] @ np.array([0, s.get('neck', 84) * J['u'], 7 * J['u']]))
    return A2[0] + np.array([neck3[0], neck3[1] - (0 if G['side'] else TIP * .6) * neck3[2]]), A2, neck3


def side_eye(G, g, roll=None, look=(0., 0.)):
    """The middle of the iris of a head drawn from the SIDE (g: +1 faces the right of the picture), metres from the feet's mark as the joints are: worked out from the drawing's own numbers, so an eye line can be aimed at it (blocks_fond.eye_to_eye)."""
    import blocks_side as SD
    F = B.face_of(G['s'])
    if not hasattr(F, '_side'):
        F._side = SD.Draw(F, 1., 0., {}, 1., 1.)
    x, y = F._side.iris(look)
    a = rad(head_roll(G) if roll is None else roll)
    X, Y = g * (x + 90), y - 130
    return head_pivot(G)[0] + np.array([X * math.cos(a) - Y * math.sin(a), -(X * math.sin(a) + Y * math.cos(a))]) * G['J']['u']


def _head(S, G):
    """The traced head in one of its flat drawings. Returns lay(over): over=False the neck and the head, True only what hangs over the collar."""
    import blocks_face as BF
    s, J, v, p = G['s'], G['J'], G['view'], G['p']
    F, u = B.face_of(s), J['u']
    bare = bool(J['F'].get('bare')) and 'glasses' in F.P             # blocks_falls: his glasses have come off
    if bare:
        F = _without(F)
    Rh, Rc = J['R'][B.B['head']], J['R'][B.B['chest']]
    loll = 90. if G['side'] and J['F'].get('loll') else 0.           # blocks_falls: a slack head rolled over on its side: the flat face drawing, straight on, laid over. One or the other, nothing turned in between (Statement Three)
    yaw = VIEWS[v] + (p['head'] or 0) - loll * G['face']
    H = B.Ry(-(VIEWS[v] + 0)) @ Rh                                   # the head against a body facing the way it is drawn
    roll = head_roll(G)
    facing = abs(wrap(yaw)) < 45 or abs(wrap(yaw)) > 135
    tin = G['turned'] or (float(G['face']) if G['side'] and J['F'].get('head_in') and abs(wrap(yaw)) < 45 else 0.) or (float(J['F'].get('head_turn', 0.)) if v == 'front' and facing else 0.)      # `head_turn` 1 | -1: the measured three-quarter head over a body facing us; the head's own turn in: with the body's, or over a body side on (a plan's `turns: in`)
    if tin and J['F'].get('head_part'):                              # his head has its own share of the turn (blocks_hold.turns): all of it, however far his chest has come. It was multiplied by the chest's share, so a head hung back until the chest was round (1 Jan)
        tin = math.copysign(1., J['F'].get('head_own') or tin)
    nod = float(np.clip(math.degrees(math.asin(float(np.clip(-H[1, 2], -1, 1)))) + float(J['F'].get('bow', 0.)), -14, 14)) if facing else 0.          # `bow`: the face bowed to somebody held dear (blocks_fond); nobody else has it
    if v == 'back' or abs(wrap(yaw)) > 135:
        nod *= .5
    if loll:
        nod = 0.
    A, A2, neck3 = head_pivot(G)
    G['A'] = A
    shake = float(J['F'].get('shake', 0.)) * (1 if abs(wrap(yaw)) < 45 else -1) if facing else 0.      # a head shake: Draw's `shake`, + to the right of the picture
    if HEADS is not None:
        roll, nod, shake = 2 * round(roll / 2), 3 * round(nod / 3), 2 * round(shake / 2)
    turnR = B.Rz(-roll) @ B.Ry(yaw)      # flat (Sam, 24 Dec): never tipped; the nod is Draw's `slide`
    Jn = dict(J, A=np.array([A[0], A[1], 0.]), R=np.array(J['R']), sq=np.array(J['sq']))
    Jn['R'][B.B['head']] = turnR
    lean = -math.degrees(math.atan2(A2[2][0], A2[2][1]))
    if HEADS is not None:
        lean = 3 * round(lean / 3)
    Rb = B.Rz(lean) @ B.Ry(VIEWS[v])
    Jn['sq'][-3] = Rb
    Jn['at'] = lambda y, c=A2: np.r_[c[0] + c[2] * (y - B.COLLAR) * G['k'], 0.]
    px = S.pt(A)
    scale = u * S.px
    if HEADS is not None:
        px = np.round(px)
    small = 1.
    M = np.array([1., -1., -1.])
    turn = lambda R: R * np.outer(M, B.FLIP) if False else (np.diag([1., -1., 1.]) @ R @ np.diag([1., -1., 1.]))
    Q = B._neck(Jn)
    Q = (Q - Jn['A']) * [1, -1, 1] / u + np.array([0, 130, -90.])
    if G['turned']:                                                  # turned in, the collar comes round with him and the neck inside it with it: its far side stays within the collar (it stuck out past it below the jaw: Sam, 29 Dec, "Neck spillover on 3/4")
        Q[..., 0] = np.where(Q[..., 0] * G['turned'] > 0, Q[..., 0] * NECK_FAR, Q[..., 0])
    ex = {**B.acting(s, J['F']['face']), **J['F'].get('ex', {})}
    if p['head'] == 0 and abs(p['look']) > .25 and facing and 'look' not in ex:
        ex['look'] = (float(p['look']), 0.)                          # a small turn of the head is told by the eyes
    key = None
    if HEADS is not None:
        ex = {n: tuple(round(float(q), 1) for q in v) if isinstance(v, tuple) else round(v * 5) / 5 if n != 'lids' else round(v, 1) for n, v in ex.items()}
        key = (rustic.ON[0], s['face'], (bool(s.get('masked')), bare), v, p['head'], roll, nod, shake, tin, lean, round(scale, 4), tuple(np.round(np.asarray(neck3) / u / 6).astype(int)), tuple(sorted(ex.items())))
    keep, R_, hang = HEADS, turn(turnR), turn(Rb)
    if key is None and not F.P.get('worn'):                          # a head that has not moved at all since it was last drawn is the same picture (someone standing still, a held drawing, a card drawn on black and on white)
        keep, key = SAME, (rustic.ON[0], BF.TURNED, id(F), R_.tobytes(), hang.tobytes(), nod, shake, tin, scale, S.lw, tuple(float(q) % 1 for q in px), Q.tobytes(), tuple(sorted((n, np.asarray(q, float).tobytes()) for n, q in ex.items())))
    if key is not None and key in keep:
        d, im = keep[key]
    else:
        import blocks_side as SD
        why = 'facing' if facing else SD.can(F)
        if why and not facing:
            SD.say(s['face'], why)
        make = lambda scale: BF.Draw(F, 0, 0, 0, ex, scale, None, 0, None, R=R_, hang=hang, line=S.lw, snap=(float(px[0]), float(px[1])), neck=Q, slide=nod * (1 if abs(wrap(yaw)) < 45 else -1), shake=shake, turned=tin) if why else SD.Draw(F, float(np.sign(wrap(yaw))), roll, ex, scale, S.lw, (float(px[0]), float(px[1])), -lean, Q[-1].mean(0)[:2])      # from the side: a flat drawing of its own (Sam, 24 Dec), nothing turned
        d = make(scale)
        q_ = [float(px[i]) + (d.box[n] - 130 * (i == 1)) * scale for n, i in enumerate((0, 1, 0, 1))]
        if HEADS is None and scale > 1 and (q_[0] > S.W or q_[1] > S.H or q_[2] < 0 or q_[3] < 0):
            d = make(1.)                                             # a close-up of his hands: a head wholly out of the picture is worked out small and never laid (it took 5 GB and minutes, 25 Dec)
        if not why:
            d.throat = [d.to(d.neck[a:b]) for a, b in ((0, 24), (24, 48))]
        if tin and G['side'] and not SD.can(F):                      # his face turned in over a body side on: the neck under it is the side drawing's, and the collar stands round that one
            n_ = SD.Draw(F, tin, roll, ex, scale, S.lw, (float(px[0]), float(px[1])), -lean, Q[-1].mean(0)[:2])
            d.side_throat = [n_.to(n_.neck[a:b]) for a, b in ((0, 24), (24, 48))]
        im = d.run()
        if key is not None:
            if keep is SAME and len(SAME) >= 24:
                del SAME[next(iter(SAME))]
            d.im = None                                              # (only its outline is asked for again)
            keep[key] = d, im
    G['inward'] = d._inward if tin and hasattr(d, '_inward') else None      # what is worn on the head slides with the face as it turns in (sunglasses)
    G['on_face'] = (lambda x, y, d=d: d._slid(np.stack([np.atleast_1d(np.asarray(x, float)), np.atleast_1d(np.asarray(y, float)), 0. * np.atleast_1d(np.asarray(x, float))], 1))[:, :2]) if hasattr(d, '_slid') else None      # where a place on the face is now: turned, nodding or shaking. A chin strap goes with the chin (30 Dec)
    small, scale = scale / d.scale, d.scale                          # small: how much bigger the head would be than it was worked out
    G['throat'] = [A + (q - [0, 130]) * [u, -u] for q in getattr(d, 'throat', getattr(d, 'side_throat', None))] if hasattr(d, 'throat') or hasattr(d, 'side_throat') else None      # the neck's front and back lines as drawn: the collar stands round them
    x0, y0 = int(round(px[0] + d.box[0] * scale)), int(round(px[1] + (d.box[1] - 130) * scale))
    N = cv2.resize(d.N, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_NEAREST)
    e = np.ones((2 * S.ss + 3,) * 2, np.uint8)
    behind = np.zeros(N.shape, bool)
    if facing and abs(wrap(yaw)) < 45 and BF.hang_long(F):              # the hair hanging behind the neck never comes over the collar
        D = cv2.resize(d.D.astype(np.float32), (im.shape[1], im.shape[0]), interpolation=cv2.INTER_NEAREST)
        behind = np.isin(N, (BF.HAIR, BF.HAIRIN)) & (D < -150)
    fore = ((N > 0) & (N != BF.NECK) & ~behind).astype(np.uint8)
    if behind.any():
        fore = cv2.morphologyEx(fore, cv2.MORPH_OPEN, np.ones((4 * S.ss + 1,) * 2, np.uint8))
    if F.knit:                                                       # a balaclava's neck goes down inside the collar: only the head itself comes over it
        Y, X = np.mgrid[:im.shape[0], :im.shape[1]].astype(np.float32)
        X, Y = X / scale + d.box[0], Y / scale + d.box[1] - 130
        c_, s_ = math.cos(rad(roll)), math.sin(rad(roll))
        X, Y = X * c_ + Y * s_, Y * c_ - X * s_ + 130
        fx = X * np.sign(wrap(yaw)) if not facing else 60 + 0 * X
        fore[Y > np.interp(fx, [-60, 40], [F.P.get('skull_to', 112) - 6, F.y1 + 1])] = 0
    head = (cv2.dilate(fore, e) > 0) & ~behind
    if hasattr(d, 'throat'):
        head &= (N == 0) | (fore > 0)                                 # (a flat side head knows its own ink: no rim of neck comes along under the hair)
    pen = under = None
    if behind.any() and rustic.ON[0]:
        fore, head, pen, under = _hair_cut(S, N, fore, behind, scale)
    _w0, _h0 = np.nonzero(head.any(0))[0], np.nonzero((head & ~np.isin(N, (BF.HAIR, BF.HAIRIN))).any(1))[0]
    if len(_w0) and len(_h0):                                        # where the head came out, metres (left, foot, right, top; hanging hair does not lengthen it): the closer look and the face-size line read it
        o_ = S.pt(np.zeros(2))
        G['head_box'] = tuple(float(q) / S.px for q in (x0 + _w0[0] - o_[0], o_[1] - y0 - _h0[-1] - 1, x0 + _w0[-1] + 1 - o_[0], o_[1] - y0 - np.nonzero(head.any(1))[0][0]))
        if small > 1:
            c_ = [float(px[0]) - o_[0], o_[1] - float(px[1])] * 2
            G['head_box'] = tuple((b * S.px - m) * small / S.px + m / S.px for b, m in zip(G['head_box'], c_))
    rimmed = None
    if rustic.ON[0] and facing and not tin and not F.knit:            # over the collar the jaw's line is drawn afresh, whole and even: cut out of the head's picture it brought scraps of the neck's own line, specks under the King's jaw as he shook his head
        n_, l_, t_, _ = cv2.connectedComponentsWithStats(fore.astype(np.uint8))
        fore = fore * ~np.isin(l_, [i for i in range(1, n_) if t_[i, cv2.CC_STAT_AREA] < (8 * scale) ** 2])      # no crumbs
        q_ = cv2.GaussianBlur(fore.astype(np.float32), (0, 0), max(1., 2.7 * scale / BF.RES)) > .5
        q_ = cv2.distanceTransform((~q_).astype(np.uint8), cv2.DIST_L2, 5)
        rimmed = np.clip(S.lw / 2 - q_ + .5, 0, 1) * (q_ > 0) * ~(np.isin(N, (BF.HAIR, BF.HAIRIN)) if behind.any() else behind)
        head = np.where(fore > 0, 1., rimmed)
    if tin and not F.knit:                                   # over the collar the head brings its own ink and nothing of the neck under it: no pale rim below the chin, the beard or the hair
        ink, nk_ = np.array(INK, float), np.array(F.P['col']['shade'], float) - np.array(INK, float)
        w_ = np.clip(1.15 - ((im[..., :3].astype(float) - ink) @ nk_) / (nk_ @ nk_), 0, 1)
        head = np.where(head & (fore == 0), np.where(w_ > .35, w_, 0.), head.astype(float))
    if G['side'] and not facing and not F.P.get('hair') and not F.knit and hasattr(d, 'nk'):
        im = _bald_nape(S, F, im, N, d.box, scale, roll, float(np.sign(wrap(yaw))))
    elif v == 'back' and not F.P.get('hair') and str(s['face']).startswith('made-'):            # (The Patriot keeps the back of the head Sam passed) a bald head from behind is one skin with its nape
        c = F.P['col']
        q = (im[..., 3] > 0) & (np.abs(im[..., :3].astype(int) - np.array(c['shade'])).sum(-1) < 30)
        im = im.copy()
        im[q, :3] = c['skin']

    def lay(over=False):
        if small > 1:
            return
        h, w = im.shape[:2]
        a0, b0, a1, b1 = max(0, x0), max(0, y0), min(S.W, x0 + w), min(S.H, y0 + h)
        if a1 <= a0 or b1 <= b0:
            return
        c = im[b0 - y0:b1 - y0, a0 - x0:a1 - x0].astype(np.float32)
        al = c[..., 3:] / 255
        if over:
            al = al * head[b0 - y0:b1 - y0, a0 - x0:a1 - x0, None]
            if rimmed is not None:
                w_ = rimmed[b0 - y0:b1 - y0, a0 - x0:a1 - x0, None].astype(np.float32)
                c = np.dstack([c[..., :3] * (1 - w_) + np.array(INK, np.float32) * w_, c[..., 3:]])
        r = S.im[b0:b1, a0:a1]
        shut = None
        if over and pen is not None:                                 # the pen goes only where clothes cover the hair behind: hair beside hair has no line
            q = np.s_[b0 - y0:b1 - y0, a0 - x0:a1 - x0]
            shut = under[q] & (np.abs(r.astype(np.float32) - c[..., :3]).max(-1) > 24)
            shut = cv2.dilate(cv2.morphologyEx(shut.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2 * S.ss + 1,) * 2, np.uint8)), np.ones((int(S.lw) + 3,) * 2, np.uint8)) * (pen[q] / 255.)
        r[:] = np.round(r * (1 - al) + c[..., :3] * al).astype(np.uint8)
        if shut is not None:
            r[:] = np.round(r * (1 - shut[..., None]) + np.array(INK) * shut[..., None]).astype(np.uint8)
    return lay


def _bald_nape(S, F, im, N, box, scale, roll, g):
    """A bald head from the side: the back of the skull runs down into the neck in one line, all of it skin (a hairline hides that join on everybody else)."""
    import blocks_face as BF
    c = F.P['col']
    Y, X = np.mgrid[:im.shape[0], :im.shape[1]].astype(np.float32)
    X, Y = X / scale + box[0], Y / scale + box[1] - 130
    c_, s_ = math.cos(rad(roll)), math.sin(rad(roll))
    X, Y = (X * c_ + Y * s_) * g, Y * c_ - X * s_ + 130
    ear = np.isin(N, (BF.EARL, BF.EARR))
    if not ear.any():
        return im
    x0 = float(np.percentile(X[ear], 1)) - 2                          # everything behind the ear
    im = im.copy()
    nk = cv2.erode((N == BF.NECK).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    im[nk & (im[..., 3] > 250) & (np.abs(im[..., :3].astype(int) - np.array(c['shade'])).sum(-1) < 40), :3] = c['skin']
    on = (N > 0).astype(np.uint8) * 255
    f = min(1., .25 / scale)                                          # worked out small: only the broad shape matters
    lo = cv2.resize(on, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)
    p = 60
    lo = cv2.copyMakeBorder((lo > 127).astype(np.uint8), p, p, p, p, cv2.BORDER_REPLICATE)
    el = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(r * scale * f) | 1,) * 2)
    lo = cv2.morphologyEx(cv2.morphologyEx(lo, cv2.MORPH_OPEN, el(120)), cv2.MORPH_CLOSE, el(300))[p:-p, p:-p]
    lo = cv2.GaussianBlur(lo.astype(np.float32), (0, 0), 6 * scale * f)
    q = cv2.resize(lo, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_CUBIC) > .5
    far = lambda m: cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 3) - cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 3)
    w = np.clip((Y + 30) / 90, 0, 1)
    q = cv2.GaussianBlur(far(on > 127) * (1 - w) + far(q) * w, (0, 0), 3 * scale) > 0      # the skull's own line turns into the new one little by little
    zone = (X < x0) & (Y > -30) | (X < x0 + 22) & (Y > 40) & (cv2.dilate(ear.astype(np.uint8), np.ones((5, 5), np.uint8)) == 0)
    a = np.clip(cv2.GaussianBlur((q * 255.).astype(np.float32), (0, 0), .6 * S.ss), 0, 255)
    im[zone] = np.dstack([np.broadcast_to(np.array(c['skin'], np.float32), im.shape[:2] + (3,)), a])[zone].astype(np.uint8)
    cs, _ = cv2.findContours(q.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    ln = np.zeros(im.shape[:2], np.uint8)
    cv2.drawContours(ln, cs, -1, 255, max(1, int(round(S.lw))), cv2.LINE_AA)
    ln[:3], ln[-3:], ln[:, :3], ln[:, -3:] = 0, 0, 0, 0
    w = (ln * zone / 255.)[..., None]
    im[..., :3] = (im[..., :3] * (1 - w) + np.array(INK) * w).astype(np.uint8)
    im[..., 3] = np.maximum(im[..., 3], ln * zone)
    return im


def _hair_cut(S, N, fore, behind, scale):
    """Long hair comes over the collar where it hangs in front and stays under it where it hangs behind. The parting between the two was a bare ragged cut with specks of ink beside it: now it is one easy
    line with the pen on it, like every other edge (Sam's rough look, 26 Dec; a film with `look: smooth` keeps the old one)."""
    import blocks_face as BF
    hair = np.isin(N, (BF.HAIR, BF.HAIRIN))
    f = min(1., .5 / scale)                                           # worked out small: only the broad shape matters
    size, sm = N.shape[1::-1], lambda m: cv2.resize(m.astype(np.float32), None, fx=f, fy=f, interpolation=cv2.INTER_AREA)      # noqa: E731
    u = scale * f
    a, b = sm(fore), sm(behind)
    all_ = np.maximum(a + b, 1e-3)
    q = cv2.GaussianBlur(a, (0, 0), 5 * u) / np.maximum(cv2.GaussianBlur(all_, (0, 0), 5 * u), 1e-3)      # of the hair here, how much hangs in front: the hair's own outside edge does not count
    near = cv2.dilate((b > .5).astype(np.float32), np.ones((int(26 * u) | 1,) * 2, np.uint8))
    q, near = (cv2.resize(v, size, interpolation=cv2.INTER_LINEAR) for v in (q, near))
    zone = hair & (near > .5)
    front = np.where(zone, q > .5, fore > 0)
    k = max(1, int(round(S.lw)))
    n_, lab, st, _ = cv2.connectedComponentsWithStats((front & hair).astype(np.uint8))
    for i in range(1, n_):                                            # no crumbs
        if st[i, cv2.CC_STAT_AREA] < (14 * scale) ** 2:
            front[lab == i] = False
    back = hair & ~front
    e = np.ones((2 * S.ss + 3,) * 2, np.uint8)
    rim = cv2.dilate((front & (~hair | (near < .5))).astype(np.uint8), e) > 0      # beside the parting the hair brings only its own line: a scrap of the neck's was a dark speck on the collar
    head = (front | rim) & ~back
    cs, _ = cv2.findContours(front.astype(np.uint8), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    ln = np.zeros(N.shape, np.uint8)
    cv2.drawContours(ln, [c for c in cs if len(c) > 30 * scale], -1, 255, k, cv2.LINE_AA)
    ln[cv2.dilate(back.astype(np.uint8), np.ones((k + 2,) * 2, np.uint8)) == 0] = 0
    return front.astype(np.uint8), head, ln, back                      # what comes over the collar; where; the parting's pen line; the hair that stays under


def _hair_over(S, G, lay, *arms):
    """Long hair lies on the shoulders, so it is laid again over the arms; only a hand or elbow by the head stays in front of it."""
    import blocks_face as BF
    c, k = _on(G, B.COLLAR)[0] + [0, .10 * G['k']], G['k']
    if not BF.hang_long(B.face_of(G['s'])):
        return
    near = [sd for sd in arms if any(np.linalg.norm(G[j + sd] - c) <= r * k for j, r in (('hand', .27), ('el', .20)))]
    was = S.im.copy() if near else None
    lay(True)
    for sd in near:                                                 # a forearm by the head is in front of the hair, the shoulder it comes from is under it
        m = S.disc(G['hand' + sd], B.hand_r(G['s']) * k + .0025)
        S.tube(np.linspace(G['el' + sd], G['wr' + sd], 12), np.linspace(.062, .047, 12) * k * (.3 + .7 * G['s']['limb']), m)
        S.im[m > 0] = was[m > 0]


def _sides(out):
    """Over a move, an arm goes from in front of the body to behind it (or back) only where little of it lies over the body, never in the middle of the back: a hand on his back vanished from one picture to
    the next in 45 of 60 recorded moves seen from behind (clipping job, 24 Dec). A change that lasts under a sixth of a second is not made at all."""
    if len(out) < 3 or any(g['view'] != out[0]['view'] or g['side'] for g in out):
        return
    import flatsolid as FS
    raw = [arms_behind(g) for g in out]
    now = [dict() for _ in out]
    for sd in 'LR':
        b = np.array([sd in q for q in raw])
        if any(g.get('arm', {}).get(sd) for g in out) or b.all() or not b.any():
            for q, v in zip(now, b):
                q[sd] = bool(v)
            continue
        ov = np.array([FS.lies_over(g, sd) for g in out])
        cut = [0] + list(np.nonzero(np.diff(b.astype(int)))[0] + 1) + [len(b)]
        runs = [[cut[i], cut[i + 1], bool(b[cut[i]])] for i in range(len(cut) - 1)]
        i = 0
        while len(runs) > 1 and i < len(runs):                       # the short ones go, unless the arm is clear of him all through
            if runs[i][1] - runs[i][0] < 4 and ov[runs[i][0]:runs[i][1]].max() > .15:
                a = runs.pop(i)
                if i and i < len(runs):
                    runs[i - 1][1] = runs[i][1]
                    runs.pop(i)
                elif i:
                    runs[i - 1][1] = a[1]
                else:
                    runs[0][0] = a[0]
                i = 0
            else:
                i += 1
        for x, y in zip(runs, runs[1:]):                             # the change moves to the picture, up to a third of a second away, where the arm lies least over him
            lo, hi = max(x[0] + 1, x[1] - 8), min(y[1] - 1, x[1] + 8)
            if hi >= lo:
                w = ov[lo - 1:hi] + ov[lo:hi + 1] + .004 * abs(np.arange(lo, hi + 1) - x[1])
                x[1] = y[0] = lo + int(np.argmin(w))
        for a, z, v in runs:
            for q in now[a:z]:
                q[sd] = v
    for g, q in zip(out, now):
        g['sides'] = q


def arms_behind(G):
    """Which arms are drawn behind the body, front on or from behind."""
    if G['side']:
        return []
    if G.get('turned'):                                            # turned in, the far arm is behind him unless it comes round in front
        sd = 'L' if G['turned'] > 0 else 'R'
        c = _on(G, .25)[0][0]
        if G.get('arm', {}).get(sd, 'hang') not in ('hang', 'carry', 'lap', 'on_it', 'pocket', 'behind'):
            return []
        return [sd] if (G['hand' + sd][0] - c) * G['turned'] > .06 * G['k'] and G['hand' + sd][1] < G['sh' + sd][1] - .25 * G['k'] else []
    if 'sides' in G:                                               # settled over the whole move (_sides)
        return [sd for sd in 'LR' if G['sides'][sd]]
    across = lambda sd: abs((G['hand' + sd] - _on(G, .15)[0]) @ _on(G, .15)[1]) < (_w(G, .10)[0] - .03) * G['k']      # in front of his chest, so hidden from behind
    return [sd for sd in 'LR' if (G['z' + sd] < -.12 if G['view'] == 'front' else G['z' + sd] < -.30 or G['z' + sd] < -.05 and across(sd))]


def _person_on(S, G):
    """The whole person, back to front. Drawn by a film's own route (not blocks_people.draw), the clipping checks are handed them all the same (cover.side_door, 24 Dec)."""
    c = sys.modules.get('cover')
    mine = c is not None and (S.lab is None or getattr(S, 'own', False)) and c.side_door(S, G)
    try:
        return _person(S, G)
    finally:
        if mine:
            c.side_done(S, G)


NOBODY = (3, 251, 7)              # a colour no person or thing has


def hold(S, G, sd, how):
    """What a hand holds: a prop, so its edges stay straight while the person's ripple (Sam, 28 Dec)."""
    rustic.straight(S, lambda: HELD[how['kind']](S, G, sd, how))


def person(S, G):
    """One person drawn on the sheet, with the rough paper look's own line when the film has it (rustic.py). S.page: dots of the sheet to a finished one (a page twice the size is 2)."""
    if not rustic.ON[0] and not S.again:
        return _whole(S, G)
    bare, own = S.im.copy(), S.lab is None
    if own:
        S.follow()
        S.own = True                                                # (nobody asked for the parts: the clipping checks' side door stays open)
    painted, S.hard = None, None
    if S.again or S.twice:                                  # an arm laid over a thing they stand behind: their own sleeve is under it already, so its colour cannot tell what is painted now
        was, lab, names = S._was, S.lab, S.names                    # (a scrap of paper showed through the Prime Minister's sleeve, a tree light beside the King's: 27 Dec). So: once alone on a colour nobody wears, for its shape
        S.im[:] = NOBODY
        S.follow()
        S.alone = np.zeros(S.im.shape[:2], np.uint8)
        S.whole = {q: np.zeros(S.im.shape[:2], np.uint8) for q in S.again}
        _whole(S, G)
        painted, parts = S.alone | rustic._changed(S.im, np.full_like(S.im, NOBODY)), (S.lab, S.names)
        S.alone = S.hard = None
        S.im[:] = bare
        S._was, S.lab, S.names = was, lab, names
    out = _whole(S, G)
    if painted is not None:
        S.lab, S.names = parts                                      # which part each dot is, told from the same clean drawing
    if rustic.ON[0]:
        rustic.person(S, G, bare, painted)
    if own:
        S.lab, S.own = None, False
    return out


def _whole(S, G):
    """One person drawn on the sheet. Someone lying after a fall (blocks_falls) ends at the floor: a belly or hair that would dip into it is pressed flat there, with its line."""
    if not G['J']['F'].get('fall') or min(G['J']['P'][1], G['J']['at'](B.SHY)[1]) > .6 * G['k']:
        return _person_on(S, G)
    y = max(0, int(round(S.pt((0., -.010))[1] * S.im.shape[0] / S.H)))
    was = S.im[y:].copy()
    out = _person_on(S, G)
    if y < S.im.shape[0]:
        hit = np.abs(S.im[y:min(y + 3, S.im.shape[0])].astype(int) - was[:3].astype(int)).sum(-1).max(0) > 60
        S.im[y:] = was
        w = max(1, int(round(S.lw * S.im.shape[0] / S.H * .9))) if hasattr(S, 'lw') else 2
        S.im[max(0, y - w):y][:, hit] = (38, 32, 30)
    return out


def _far_edge(S, G, sd, was):
    """Turned in, the far arm that hangs starts on the shoulder and ends behind the body. (where it lies over the body, the pen line that ends it there or None); None: nothing to see, one cloth. It used to stop along a
    circle with no line, a torn edge on 18 people of 29 (the audit, 29 Dec). A short sleeve lies over the body whole, down to its own hem; a long one of another colour runs in one curve into the body's side."""
    k, Sh = G['k'], G['sh' + sd]
    if sd in G.get('sleeve_end', {}):
        p, d = G['sleeve_end'][sd]
        n, a = np.array([-d[1], d[0]]), p + d * .55 * S.lw / S.px
        return S.poly([a + n * .4 * k, a - n * .4 * k, a - n * .4 * k - d * .6 * k, a + n * .4 * k - d * .6 * k]), None
    m, T = G['arm_m'][sd] > 0, G['torso'] > 0
    out = 1 if Sh[0] > _on(G, B.SHY)[0][0] else -1
    r0, r1 = (int(S.pt(Sh - [0, q * k])[1]) for q in (.13, .27))
    X, rows = [], np.arange(max(0, r0), min(S.H, r1))
    for r in rows:
        a, b = np.nonzero(m[r])[0], np.nonzero(T[r])[0]
        if not len(a) or not len(b):
            return None
        X.append((a[0], b[-1]) if out > 0 else (a[-1], b[0]))
    X = np.array(X, float)
    if not len(X) or ((X[:, 1] - X[:, 0]) * out).max() < 2 * S.lw:      # the arm never lies over the body here
        return None
    u = np.linspace(0, 1, len(rows))
    x = X[:, 0] + np.maximum((X[:, 1] - X[:, 0]) * out, 0) * out * u * u * (3 - 2 * u)
    c = np.stack([x, rows.astype(float)], 1)
    q = np.clip(np.round(np.stack([x + out * 2.5 * S.lw, x - out * 2.5 * S.lw], 1)).astype(int), 0, S.W - 1)
    mid = slice(len(rows) // 4, 3 * len(rows) // 4)
    if np.median(np.abs(S.im[rows[mid], q[mid, 0]].astype(int) - was[rows[mid], q[mid, 1]]).sum(1)) < 30:
        return None                                                   # the same cloth: no edge, as it was
    far = (S.W + 9) if out > 0 else -9
    area = S.mask()
    cv2.fillPoly(area, [np.round(np.vstack([[c[0, 0] - out * .3 * S.px, 0], [c[0, 0] - out * .3 * S.px, rows[0]], c, [far, rows[-1]], [far, 0]])).astype(np.int32)], 255)
    return area, c


def _person(S, G):
    if G['s'].get('draw'):                                          # someone drawn by his own file (Doom: blocks_dd_d)
        out = G['s']['draw'](S, G)
        S.did('body')
        return out
    v = G['view']
    a = VIEWS[v]
    S.bare = S.im.copy()                                            # the page before anything of this person
    lay = _head(S, G)
    if _kit(G['s'], 'behind'):
        _kit(G['s'], 'behind')(S, G)
        S.did('body')
    if G['side']:
        far = 'L' if G['near'] == 'R' else 'R'
        G['torso'] = None
        _arm(S, G, far) if not G['s'].get('nofar') else None
        S.did('arm' + far)
        _lining(S, G)
        S.did('body')
        _legs(S, G, (far, G['near']))
        S.did('legs')
        lay()
        S.did('head')
        _torso(S, G)
        _skirted(S, G, True)
        _collar(S, G)
        S.did('body')
        lay(True)
        S.did('head')
        if G['J']['F'].get('on_lap') and (not G['J']['F'].get('four') or G['J']['F']['on_lap']['kind'] == 'person'):      # a book, a mug, a cat, a child (blocks_laps); an ankle on the other knee: under that shoe (blocks_sat.four_side)
            import blocks_laps
            blocks_laps.draw(S, G)
            S.did('before')
        if G.get('before_arms'):
            G['before_arms'](S, G)
            S.did('before')
        if G.get('round') and G['arm'][G['round']] == 'support':        # the far hand, under the elbow it holds up
            S.shape(S.disc(G['el' + G['near']] + np.array([.012 * G['face'], -.040]) * G['k'], B.hand_r(G['s']) * G['k']), B.face_of(G['s']).P['col']['skin'])
            S.did('arm' + far)
        _arm(S, G, G['near'])
        S.did('arm' + G['near'])
        if G.get('round') and G['arm'][G['round']] == 'fold_under':      # or on the upper arm, when they are folded
            q = G['el' + G['near']] + (G['sh' + G['near']] - G['el' + G['near']]) * .30 + np.array([.030 * G['face'], 0]) * G['k']
            S.shape(S.disc(q, B.hand_r(G['s']) * G['k'] * .96), B.face_of(G['s']).P['col']['skin'])
            S.did('arm' + far)
        _hair_over(S, G, lay, G['near'])
        S.did('head')
        if _kit(G['s'], 'over') and G['s'].get('uni'):                  # a helmet or a stethoscope, from the side too (The Patriots 2, 24 Dec); the heroes' own draw theirs elsewhere
            _kit(G['s'], 'over')(S, G)
            S.did('body')
        if G.get('over'):
            G['over'](S, G)
            S.did('before')
        return S
    order = 'LR' if G['J']['anL'][2] < G['J']['anR'][2] else 'RL'
    behind = arms_behind(G)
    G['torso'] = None
    _lining(S, G)
    S.did('body')
    if v == 'back' and CHEST_WIDE:
        had = G['J']['F'].get('held', G['s'].get('held')) or {}
        G['laid'] = tuple(sd for sd in behind if had.get(sd, {}).get('kind') in CHEST_WIDE)
        for sd in G['laid']:
            hold(S, G, sd, had[sd])
            S.did('arm' + sd)
    for sd in behind:
        _arm(S, G, sd)
        S.did('arm' + sd)
    _legs(S, G, order)
    if v == 'back' and G.get('on_seat') and not G.get('satb'):       # on his way up from a chair, or stood the other side of it
        G['on_seat'](S, G)
    S.did('legs')
    lay()
    S.did('head')
    _torso(S, G)
    _skirted(S, G, True)
    _collar(S, G)
    S.did('body')
    if v == 'front' and G['J']['F'].get('four') and G.get('sat', 0) > 0 and not G['s'].get('bare'):      # an ankle on the other knee: that leg lies across his lap, over the coat's hem
        import blocks_sat
        blocks_sat.four_front(S, G)
        S.did('legs')
    caped = v == 'back' and G['s'].get('cape')
    if not caped:
        lay(True)
        S.did('head')
    if G['J']['F'].get('on_lap') and v != 'back':                   # a book, a mug, a cat, a child (blocks_laps)
        import blocks_laps
        blocks_laps.draw(S, G)
        S.did('before')
    if G.get('before_arms'):                                       # a desk top or steering wheel, under the hands
        G['before_arms'](S, G)
        S.did('before')
    for sd in behind:                                              # forearms out of sight behind the body: the shoulders and upper arms still belong to this side
        if (sd in G.get('arm', ()) or G.get('turned')) and not caped and sd not in G.get('arm_done', ()):
            was = S.im.copy()
            _arm(S, G, sd)
            up_ = S.disc(G['sh' + sd] + [0, -.004 * G['k']], .118 * G['k'] if not G.get('turned') else .24 * G['k'])     # only the top of the sleeve, where it grows out of the shoulder; lower down the body's own side is in front
            if G.get('arm', {}).get(sd, 'hang') not in ('fold_over', 'fold_under', 'support', 'behind', *(('lap',) if v == 'back' else ())):
                up_ = up_ & ~S.tube(np.linspace(G['el' + sd], G['hand' + sd], 12), np.full(12, .070 * G['k'] * (.3 + .7 * G['s']['limb'])), end=True)
                out_ = S.mask()
            else:
                out_ = ~cv2.dilate(G['torso'], np.ones((2 * int(S.lw) + 1,) * 2, np.uint8))      # beside the body the arm is the same arm
            seam = _far_edge(S, G, sd, was) if G.get('turned') and G.get('arm', {}).get(sd, 'hang') == 'hang' else None
            if seam:
                up_ = seam[0]
            elif G.get('turned') and G.get('arm', {}).get(sd, 'hang') == 'hang':      # one cloth: lower than the top of the shoulder only the body's own side line is drawn. The sleeve's inner line showed beside it, a second short line that met nothing (1 Jan)
                up_ = up_ & (S.disc(G['sh' + sd] + [0, -.004 * G['k']], .118 * G['k']) | (G['torso'] == 0))
            S.im[(up_ | out_) == 0] = was[(up_ | out_) == 0]
            if seam and seam[1] is not None:
                S.stroke(seam[1], 1.)
            S.did('arm' + sd)
    for sd in 'RL' if G.get('first') == 'R' else 'LR':
        if sd not in behind and sd not in G.get('arm_done', ()):
            _arm(S, G, sd)
            S.did('arm' + sd)
    if v == 'front' and G.get('turned') and G['s'].get('shirt'):
        _specks(S, G)
    if not caped:
        _hair_over(S, G, lay, *[sd for sd in 'LR' if sd not in behind])
        S.did('head')
    if caped:                                                      # seen from behind a cape hides the back and the arms beside it
        _cape(S, G)
        S.did('body')
        lay(True)
        S.did('head')
    if _kit(G['s'], 'over'):
        _kit(G['s'], 'over')(S, G)
        S.did('body')
    if G.get('over'):                                              # the back of the chair he sits on, or the near arm of it when his hand is not on it
        G['over'](S, G)
        S.did('before')
    return S


def proportions(who):
    """Someone's measures standing, beside the size Sam picked (23 Dec, "Definitely 1"; before it: "a puppet-like feel to the proportions"). faults: what is off."""
    f = B.frame()
    J = B.joints(who, f)
    s, u, F = J['s'], J['u'], B.face_of(J['s'])
    g = min(J['heelL'][1], J['ballL'][1])
    G = flat(who, f, plan(who, [f])[0])
    head, hip = (F.y1 - F.y0) * u, J['P'][1] - g
    crown, trunk = J['A'][1] + (130 - F.y0) * u - g, J['at'](.505)[1] - J['P'][1]
    b_ = s.get('build', '')
    child = s['size'] < .88 or b_.startswith('child')
    m = dict(height=crown, heads=crown / head, trunk=trunk / crown, legs=hip / crown, shoulders=(abs(G['shL'][0] - G['shR'][0]) + .092 * J['k'] * (.3 + .7 * s['limb'])) / head)
    lim = dict(heads=(4.0, 5.2) if child else (5.0, 6.4), trunk=(.32, .40), legs=(.42, .485), shoulders=(.95, 1.35) if child else (1.28, 1.9) if s['sex'] == 'f' else (1.42, 1.9))
    if b_:                                                         # a named build is meant to be broader or narrower than most; a small child's legs are shorter (blocks_shapes)
        lim.update(shoulders=(.88, 1.42) if child else (1.0, 1.8), legs=(.39, .485), trunk=(.31, .40), heads=(4.0, 5.45) if child else (4.7, 5.65))       # broad shoulders on a small head: "these people have tiny heads" (Sam, 23 Dec)
    m['faults'] = [f'{k} {m[k]:.2f}, wanted {a} to {b}' for k, (a, b) in lim.items() if not a <= m[k] <= b]
    return m


def shadow(S, G, floor=0.):
    """The soft-edged flat shadow under planted feet, a plain ellipse."""
    if G['s'].get('afloat'):                                         # a hologram stands on nothing and throws no shadow (blocks_auld_musk)
        return
    x = [G[a + sd][0] for a in ('heel', 'ball') for sd in 'LR']
    if G['J']['F'].get('fall'):                                      # blocks_falls: under all of him that is near the floor
        x = [p[0] for p in (G['J']['P'], G['J']['at'](B.SHY), G['heelL'], G['heelR']) if p[1] < floor + .5] or [G['J']['P'][0]]
    if G['tip'] and not G['act']:                                    # sat facing us his feet are in front of him, lower in the picture, and the shadow lies under them, not under the seat
        d_ = G['tip'] * (float(np.mean([G['J'][a + sd][2] for a in ('an', 'ball') for sd in 'LR'])) - G['z0'])
        floor = floor - math.copysign(max(0., abs(d_) - .02), d_)
    floor = floor - G['J']['F'].get('down', 0.)                      # walking along a line of floor nearer us than his mark (film_plan.ahead)
    c = S.pt([(min(x) + max(x)) / 2, floor])
    a = S.mask()
    cv2.ellipse(a, tuple(int(q) for q in c), (int(((max(x) - min(x)) / 2 + .10) * S.px), int(.030 * S.px)), 0, 0, 360, 46, -1, cv2.LINE_AA)
    S._ink(a, 0, 0, (60, 54, 50))


def chair(S, x, h, face=1, col=(150, 104, 66), front=False, part='all', yaw=0., tip=LAP, kind='chair', **more):
    """A plain flat chair. x: the middle of its seat, h: the seat's height; side on (its back away from where he faces) or front on: then it is seen from as high as the lap of whoever sits on it.
    yaw (front on): degrees it is turned, 180: from behind, its back nearest us. part (from behind): 'seat', all but its back; 'back', what stands between us and whoever sits on it."""
    if kind != 'chair':                                              # a sofa, an armchair, an office chair, a bar stool, a throne
        import blocks_seats
        return blocks_seats.seat(S, x, h, kind, face=face, front=front, part=part, yaw=yaw, tip=tip, **({} if col == (150, 104, 66) else dict(col=col)), **more)
    if not front:
        q = lambda a, b, c, d: S.poly([(x + face * a, c), (x + face * b, c), (x + face * b, d), (x + face * a, d)])      # noqa: E731
        for r in [(-.235, -.195, 0, h + .46), (.175, .215, 0, h), (-.235, .235, h - .055, h)]:
            S.shape(q(*r), col)
        return
    c, s_ = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    lo = tuple(int(v * .80) for v in col[:3])
    z = lambda a, up, d: np.array([x + a * c + d * s_, up - tip * (d * c - a * s_)])      # noqa: E731  a: across the seat, d: towards its front, metres
    post = lambda a, d, u0, u1, w: S.shape(S.poly([z(a, u0, d) + [-.019, 0], z(a, u0, d) + [.019, 0], z(a, u1, d) + [.019, 0], z(a, u1, d) + [-.019, 0]]), w)      # noqa: E731
    F_, B_ = .22, -.19                                               # its front edge and its back, metres from the seat's middle
    near = lambda a, d: d * c - a * s_                               # noqa: E731
    corner = [(-.235, F_), (.235, F_), (.205, B_), (-.205, B_)]

    def back():
        for a in sorted((-.19, .19), key=lambda a: near(a, B_)):
            post(a, B_, h - .02, h + .46, col)
        S.shape(S.poly([z(-.21, h + .20, B_), z(.21, h + .20, B_), z(.21, h + .46, B_), z(-.21, h + .46, B_)]), col)
    if part != 'back':
        legs = sorted([(-.21, F_ - .01), (.21, F_ - .01), (-.19, B_), (.19, B_)], key=lambda q: near(*q))
        for i, (a, d) in enumerate(legs):
            post(a, d, 0., h - .04, lo if i < 2 else col)
        if c > 0:
            back()
        S.shape(S.poly([z(a, h, d) for a, d in corner]), lo)
        for (a, d), (e, g) in zip(corner, corner[1:] + corner[:1]):      # the edges of the seat that face us
            if near(a, d) + near(e, g) > .02 and abs((z(a, h, d) - z(e, h, g))[0]) > .01:
                S.shape(S.poly([z(a, h, d), z(e, h, g), z(e, h - .055, g), z(a, h - .055, d)]), col)
    if part != 'seat' and c <= 0:
        back()


def seat_under(S, G, q):
    """Whatever he sits on, drawn round him: what is behind him now, and what comes between him and us (a chair's back from behind, the near arm of an armchair) in its turn. Called before he is drawn."""
    if G['view'] == 'back':
        return seat_behind(S, G, q)
    if q.get('kind', 'chair') in ('sofa', 'armchair', 'office chair', 'throne') and (G['side'] or G.get('turned')):
        rustic.straight(S, lambda: chair(S, **q, part='far'))
        seat_near(S, G, q)
        return
    rustic.straight(S, lambda: chair(S, **q))


def seat_near(S, G, q):
    """The arm of a sofa or armchair that is between him and us, in its turn (side on, or turned in)."""
    sd = G['near'] if G['side'] else min('LR', key=lambda d: G['sh' + d][0] * -G['turned'])      # the arm of his own that is beside it
    his = G['J']['F'].get('arms') or {}
    turn_ = 'before_arms' if 'armrest' in str(his if isinstance(his, str) else his.get(sd)) else 'over'      # his hand lies on it, or it hides his hand
    was = G.get(turn_)
    G[turn_] = lambda S_, G_: (rustic.straight(S_, lambda: chair(S_, **q, part='near')), was and was(S_, G_))


def seat_behind(S, G, q):
    """Somebody with his back to us on the kit's chair: its seat is between his legs and us, its back between us and his. Called before he is drawn (a picture's `first`)."""
    G['on_seat'] = lambda S_, G_: rustic.straight(S_, lambda: chair(S_, **q, part='seat'))
    G['over'] = lambda S_, G_: rustic.straight(S_, lambda: chair(S_, **q, part='back'))


def people():
    """Dumbsday's people, each group in a file of its own, put into the cast."""
    for m in 'abcd':
        try:
            __import__(f'blocks_dd_{m}')
        except ModuleNotFoundError as e:
            if e.name != f'blocks_dd_{m}':
                raise
    import blocks_shapes                                           # the builds and their plain clothes
    import blocks_skirts                                           # skirts, dresses, bare legs


if not {'blocks_dd_b', 'blocks_dd_c'} & set(__import__('sys').modules):      # one of these was opened first and is only half read: blocks_dd_b calls people() at its end (c builds on b)
    people()
