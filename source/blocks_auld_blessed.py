"""MAP  blocks_auld_blessed: Russell Brand's prison clothes, Jesus Christ's robe and sandals, and two people ARM IN ARM (Auld Lang Syne, 31 Dec 2026). Flat drawings, one colour a shape.
Page: notes/auld-lang-syne-blessed.md.

In a people file, one line:   flat: auld_blessed WORD
  prison ................... a grey prison sweatshirt over the joggers: ribbed cuffs and foot, a round neck (Brand, as in Blessed)
  robe [R G B] ............. a long plain robe to the ankles with long sleeves, a slit at the neck, a cord at the waist; bare feet in leather sandals (Jesus)

  dress(s, words) .......... puts it on a CAST entry (blocks_uniforms.dress_as calls it)

In a plan (facing us, standing side by side, .52 m from middle to middle; WHO on the left of the picture first):
  brand arms: gunsright | jesus arms: gunsleft ....... FINGER GUNS at whoever is that side of the picture: both hands, one finger out and the thumb up. `firedright` / `firedleft`: the same, kicked up (a shot):
                                                       `brand arms: gunsright by 53.5 | firedright by 53.9 fast | gunsright by 54.1`
  brand arms: L through, R hang | jesus arms: R linked, L hang ....... ARM IN ARM: his arm goes behind the other's upper arm, comes out in the crook of that elbow and the hand lies on that forearm. Any two neighbours of these
                                                       bodies' size; the arms that are free do what the plan says
  jesus arms: R tucked, L wingup | R tucked, L wingdown ... THE ARMPIT FART: one hand right across his chest and up under the other armpit, that elbow pumped up and slammed down
  brand arms: L slapup, R belly | L slapdown, R belly ... helpless with laughter: one hand on his belly, the other slapping his knee (with `leans: 30`, `laughs`, face `hysterics`)
  extra(F, t, 'brand', 'jesus') ...... the film module's extra(t) must call it: it lays the hand that comes through over the other's forearm (source/auld_blessed.py shows how)
"""
import math
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import blocks_body as B                 # noqa: E402
import blocks_flat as FL                # noqa: E402
import blocks_skirts as SK              # noqa: E402
import blocks_uniforms as UN            # noqa: E402
from blocks_dd_b import On, _curve, cuff      # noqa: E402

dk = B.dk
for _t in (B.WEAR, UN.W.DESIGN, FL.GARB):                                    # the top of the robe ends at the cord: lower down its corners stood out beside the skirt
    if 'tucked_jumper' in _t:
        _t['robe_top'] = _t['tucked_jumper']
B.WEAR['robe_top'] = dict(B.WEAR['tucked_jumper'], hem=.07)
ROBE, CORD, LEATHER = (236, 228, 208), (150, 112, 72), (124, 84, 54)


# ------------------------------------------------------------------------------------------------ Brand's sweatshirt
def _sweat(S, G, m):
    o, s = On(S, G, m), G['s']
    rib = dk(s['top'], .86)
    y = B.WEAR[s['wear']]['hem'] + .052
    o.piece([(-.6, y), (.6, y), (.6, y - .2), (-.6, y - .2)], rib, .7)
    if o.v != 'back' and not o.side:
        n = FL._neck_w(G)
        o.line([(-n * .55, .452), (0, .405), (n * .55, .452)], .6)          # the small V stitched under a sweatshirt's neck


def _sweat_arm(S, G, sd, path, rr, m):
    far = FL.FAR if G['side'] and sd != G['near'] else 1
    cuff(S, G, path, rr, m, -.050, -.0005, dk(G['s']['top'], .86 * far), .7)
    gun(S, G, sd)


def _sweat_collar(S, G):
    if G['side'] and G.get('torso') is not None:
        _sweat(S, G, G['torso'])
        for e in S.edge(G['torso']):
            S.stroke(e, 1, closed=True)
    FL._collar(S, dict(G, s=dict(G['s'], kit=None)))                        # the kit's own jumper neck


FL.KIT['blessed_prison'] = dict(paint=_sweat, collar=_sweat_collar, arm=_sweat_arm)


# ------------------------------------------------------------------------------------------------ the robe, the cord, the sandals
def _robe(S, G, m):
    """The top of the robe: a slit at the neck, two soft folds from the shoulders to the cord."""
    o = On(S, G, m)
    col = dk(G['s']['top'], .62)
    n = FL._neck_w(G)
    if o.v == 'front':
        skin = B.face_of(G['s']).P['col']['skin']
        V = [(n * .96, .56), (n * .80, .468), (.018, .372), (0, .352), (-.018, .372), (-n * .80, .468), (-n * .96, .56)]
        o.piece(V, skin, 0)
        o.line(V, .9, round_=False)
        for sg in (1, -1):
            o.line([(sg * .098, .40), (sg * .078, .24), (sg * .052, .03)], .55, col)
    elif o.v == 'back':
        for sg in (1, -1):
            o.line([(sg * .100, .40), (sg * .080, .24), (sg * .050, .03)], .55, col)
    else:
        o.line([(.010, .30), (.022, .16), (.016, .03)], .55, col)


def _robe_collar(S, G):
    if G['side'] and G.get('torso') is not None:
        _robe(S, G, G['torso'])


def _cord(S, G):
    """The cord at his waist, over the robe and its skirt; its two ends hang down the front."""
    if G.get('sat', 0) > .3:
        return
    y0, y1 = .140, .108                                                    # over the join of the robe's top and its skirt
    if G['side']:
        f, b = FL._w(G, y0)[1], FL._w(G, y0)[2]
        g = G['face']
        q = [(-g * (b + .004), y0), (g * (f + .004), y0), (g * (f + .004), y1), (-g * (b + .004), y1)]
    else:
        w = FL._w(G, y0)[0] + .012
        q = [(-w, y0), (0, y0 - .010), (w, y0), (w, y1), (0, y1 - .010), (-w, y1)]
    S.shape(S.poly(FL.body(G, q)), CORD, .8)
    if G['view'] == 'front':
        for x, l in ((-.020, .330), (.006, .280)):
            a = FL.body(G, [(x, y1 - .006)])[0]
            sw, k = G.get('sway', 0.), G['k']
            p = np.array([a + [sw * .5 * u ** 1.4 + .012 * k * u, -l * k * u] for u in np.linspace(0, 1, 9)])
            S.shape(S.tube(p, np.full(9, .0068 * k)), CORD, .7)
            S.shape(S.disc(p[-1], .0125 * k), CORD, .7)
        S.shape(S.disc(FL.body(G, [(-.006, y1 + .006)])[0], .017 * G['k']), CORD, .8)


def _robe_print(S, G, m, A, Bb):
    """Long folds down the skirt of it, and a plain stitched hem."""
    a, b, k = np.asarray(A), np.asarray(Bb), G['k']
    col = dk(G['s']['skirt']['col'], .62)
    at = lambda P, u: np.array([np.interp(u, np.linspace(0, 1, len(P)), P[:, j]) for j in (0, 1)])      # noqa: E731
    for f, u0 in ((.20, .10), (.40, .30), (.64, .22), (.82, .08)):
        S.line(np.array([at(a, u) + (at(b, u) - at(a, u)) * (.5 + (f - .5) * (.72 + .28 * u)) for u in np.linspace(u0, .93, 9)]), .55, col, clip=m)
    _cord(S, G)


FL.KIT['blessed_robe'] = dict(paint=_robe, collar=_robe_collar, arm=lambda *a: _robe_arm(*a))
_FOOT = SK.foot


def _sandal(S, G, sd, leg, skin):
    """A bare foot on a leather sole, a strap over the toes and one round the ankle: every other shoe is the kit's own."""
    if G['s'].get('shoes') != 'sandal':
        return _FOOT(S, G, sd, leg, skin)
    k, at = G['k'], FL._foot(G, sd)
    join = lambda m: FL._close(m | leg, .045 * k * S.px)                # noqa: E731
    if G['side']:
        H, Bl = G['heel' + sd], G['ball' + sd]
        fw = B.unit(Bl - H)
        up = np.array([-fw[1], fw[0]]) * G['face']
        q = lambda x, y: Bl + (fw * (x - .115) + up * y) * k             # noqa: E731
        f = join(S.poly(_curve([q(*p) for p in [(-.074, .016), (-.066, .010), (.030, .012), (.115, .010), (.176, .012), (.190, .022), (.180, .036), (.136, .050), (.086, .068), (.056, .088), (.036, .112), (-.034, .112), (-.052, .084), (-.072, .046)]])))
        S.shape(f, skin)
        for P in ([(.118, .0), (.146, .0), (.128, .070), (.098, .074)], [(-.09, .062), (.10, .078), (.10, .098), (-.09, .084)]):
            S.shape(f & S.poly([q(*p) for p in P]), LEATHER, .8)
        S.shape(S.poly(_curve([q(*p) for p in [(-.080, .014), (-.078, 0), (-.078, 0), (.180, 0), (.198, .006), (.196, .016), (.196, .016)]])), dk(LEATHER, .8), .8)
        return
    ring = lambda y, f=(1, 1), z=(-1, 1): np.array([at(x * f[0], y, float(np.clip(u, *z)) * f[1]) for x, u in FL._curve(FL.SOLE)[::3]])      # noqa: E731
    hull = lambda *r_: cv2.convexHull(np.vstack(r_).astype(np.float32))[:, 0]      # noqa: E731
    S.shape(S.poly(hull(ring(0), ring(.014))), dk(LEATHER, .8))
    F = S.poly(hull(ring(.014, (.93, .96)), ring(.034, (.86, .94)), ring(.052, (.72, .88))))
    top = S.poly(hull(ring(.046, (.66, 1), (-.070, .098)), ring(.112, (.50, 1), (-.036, .026))))
    foot = FL._close(F | top | leg, .070 * k * S.px)
    S.shape(foot, skin)
    if G['view'] == 'front':
        S.shape(foot & S.poly(hull(ring(.020, (1.1, 1), (.055, .092)), ring(.060, (1.1, 1), (.050, .082)))), LEATHER, .8)      # over the toes
        for x in (-.018, -.004, .010, .022):                                                                                     # the toes
            S.line([at(x, .030, .122), at(x, .018, .134)], .6, dk(skin, .62), clip=F)
    S.shape(foot & S.poly(hull(ring(.084, (1.1, 1), (-.05, .03)), ring(.100, (1.1, 1), (-.05, .03)))), LEATHER, .8)             # round the ankle


SK.foot = _sandal


# ------------------------------------------------------------------------------------------------ finger guns, and arm in arm
import blocks_poses as PO               # noqa: E402

_STATE = PO._st
APART = .52                               # from the middle of one to the middle of the other, arm in arm (metres)
LINK = dict(up=.128, over=.040)           # the hand on the other's forearm: how high (metres over the hips), and how far short of his middle
PUMP = ('tucked', 'wingup', 'wingdown', 'slapup', 'slapdown', 'belly')
GUNS = tuple(a + b for a in ('guns', 'fired') for b in ('right', 'left'))


def _st(G, sd, name):
    if name not in (*GUNS, *PUMP, 'linked', 'through') or G['side'] or G['view'] == 'back':
        return _STATE(G, sd, name) if name not in (*GUNS, *PUMP, 'linked', 'through') else _STATE(G, sd, 'out')
    s, k = G['s'], G['k']
    c, ax, up = FL._on(G, .25)
    Sh, r = G['sh' + sd], B.hand_r(s) * k
    lu, lf = s['uarm'] * k, s['farm'] * k + .72 * r
    o = 1. if (Sh - c) @ ax > 0 else -1.                                   # which side of the picture this arm is on
    at = lambda x, y: FL.body(G, [(x, y)])[0]                              # noqa: E731  x to the right of the picture
    if name in PUMP:
        if name == 'tucked':                                               # right across his chest, the hand up under the other armpit; the pumped arm lies over it (`_arms_in_order`). Sam, 31 Dec: "Shouldn't his hand be going under his armpit?" (inside the robe it stopped mid-chest)
            H = at(-o * (FL._w(G, .37)[0] - .022), .372)
        elif name == 'belly':
            H = at(o * .035, .150)
        elif name == 'wingup':                                             # the elbow flung up and out, the fist staying by his ribs
            E = Sh + ax * o * math.sin(math.radians(82)) * lu * .96 - up * math.cos(math.radians(82)) * lu * .96
            return E, E + B.unit(-ax * o * .42 - up) * lf * .80
        elif name == 'wingdown':                                           # the elbow slammed in against his ribs
            E = Sh + ax * o * math.sin(math.radians(9)) * lu * .97 - up * math.cos(math.radians(9)) * lu * .97
            return E, E + B.unit(ax * o * .30 + up * .55) * lf * .62
        else:                                                              # his own knee: slapped, or the hand up over it for the next
            K, Hp = G['kn' + sd], G['hip' + sd]
            H = Hp + (K - Hp) * .86 - ax * o * .015 * k
            if name == 'slapup':
                H = H + np.array([ax[0] * o * .07, .36]) * k
        v = H - Sh
        n = np.linalg.norm(v)
        if n > (lu + lf) * .985:
            H, n = Sh + v * (lu + lf) * .985 / n, (lu + lf) * .985
        a = math.acos(float(np.clip((lu * lu + n * n - lf * lf) / (2 * lu * n), -1, 1)))      # the elbow out to his side
        u = B.unit(H - Sh)
        E = max((Sh + lu * (u * math.cos(a) + q * math.sin(a)) for q in (np.array([-u[1], u[0]]), np.array([u[1], -u[0]]))), key=lambda e: (e @ ax) * o)
        return E, H
    if name in GUNS:
        way, kick = (1. if name.endswith('right') else -1.), name.startswith('fired')
        near = o == way                                                    # the arm on their side, held out from his own; the other comes across his chest, higher
        d = B.unit(ax * way + up * ((.95 if near else .58) if kick else (.30 if near else .16)))
        if near:
            E = Sh + (ax * o * .06 - up) / math.hypot(.06, 1) * lu * .90     # the elbow back by his side: the forearm comes half towards us
            return E, E + d * lf * .62
        H = at(way * .075, .335 + (.03 if kick else 0.))
        E = H - d * lf * .86
        n = np.linalg.norm(E - Sh)
        if n > lu:
            E = Sh + B.unit(E - Sh) * lu
        return E, H
    if name == 'linked':                                                    # his elbow out a little, the forearm laid across his own belly
        E = Sh + (ax * o * .16 - up) / math.hypot(.16, 1) * lu * .97
        H = at(-o * .030, .128)
        return E, E + B.unit(H - E) * min(lf, np.linalg.norm(H - E))
    H = at(o * (APART - LINK['over'] - .045), LINK['up'] + .046)               # through: on to the other's forearm
    E = Sh + (ax * o * .13 - up) / math.hypot(.13, 1) * lu * .98
    return E, H


PO._st = _st
PO.STATES = tuple(PO.STATES) + (*GUNS, *PUMP, 'linked', 'through')
PO.BOTH.update({q: dict(L=q, R=q) for q in GUNS})


def gun(S, G, sd):
    """The hand of a finger gun: our circle, the pointing finger of blocks_poses, and the thumb straight up behind it."""
    s, k = G['s'], G['k']
    if G.get('arm', {}).get(sd) not in GUNS or G['side'] or G['view'] == 'back':
        return
    H, E = G['hand' + sd], G['el' + sd]
    d = B.unit(H - E)
    n = np.array([-d[1], d[0]])
    n = n if n[1] > 0 else -n
    R, sk = B.hand_r(s) * k, B.face_of(s).P['col']['skin']
    p = lambda x, y: H + (d * x + n * y) * R                                # noqa: E731  ahead, up: in hands
    S.shape(S.tube(np.array([p(-.42, .55), p(-.46, 1.15), p(-.34, 1.78)]), np.array([.34, .31, .27]) * R, end=True), sk)
    PO.point_hand(S, H, d, R, sk, up=np.array([0, 1.]))


_ARM = FL._arm


def _arms_in_order(S, G, sd):
    """The hand that is `tucked` goes under the other arm: that arm first, the tucked one over the body, then the first arm's own dots laid back over the hand with its edge inked there, so no line of the body crosses it."""
    A = G.get('arm', {})
    tuck = next((q for q in 'LR' if A.get(q) == 'tucked'), None)
    if tuck is None or G['side'] or G['view'] == 'back':
        return _ARM(S, G, sd)
    if G.get('tuck_done'):
        return
    G['tuck_done'] = True
    wing = 'L' if tuck == 'R' else 'R'
    _ARM(S, G, wing)
    S.did('arm' + wing)
    was = S.im.copy()
    _ARM(S, G, tuck)
    S.did('arm' + tuck)
    T = np.where((S.im != was).any(2), 255, 0).astype(np.uint8)
    M = S.disc(G['hand' + wing], B.hand_r(G['s']) * G['k'], G['sleeve'][wing].copy())
    over = (M > 0) & (T > 0)
    S.im[over] = was[over]
    for e in S.edge(M):
        S.stroke(e, 1, clip=T, closed=True)
    S.did('arm' + wing)


def _robe_arm(S, G, sd, path, rr, m):
    G.setdefault('sleeve', {})[sd] = m.copy()
    gun(S, G, sd)


FL._arm = _arms_in_order


def puff(F, who, times):
    """[(depth, draw, key)] at the pumped armpit of `who`: three short lines of air, for two drawings from each of `times`."""
    def at(t):
        u = [round((t - q) * 12) for q in times if -.02 < t - q < .15]
        if not u:
            return []
        import film_plan
        st = F.state(t)
        p = next((p for p in st['people'] if p['who'] == who), None)
        if p is None:
            return []

        def draw(img):
            from PIL import ImageDraw
            cam = film_plan.B.Cam(*st['cam'])
            G = film_plan.P.laid(p['who'], p['f'], p['view'])
            k = G['k']
            A = FL.body(G, [(0, .30)])[0] + np.array([-.215, -.13]) * k                     # just outside the pumped arm's side of him, below the elbow, clear of the fist
            dr = ImageDraw.Draw(img)
            for d in (-18, -46, -74):
                e = np.array([-math.cos(math.radians(d)), math.sin(math.radians(d))])
                r0 = .055 + .035 * u[0]
                q = [A + e * r * k for r in (r0, r0 + .075)]
                m = p['m']
                Q = [np.array(cam.P(p['X'], p['Y'])) + np.array([v[0], -v[1]]) * cam.S(1.) / m for v in q]
                sc = img.size[0] / 1080.
                dr.line([tuple(v) for v in Q], fill=tuple(B.INK) + ((255,) if img.mode == 'RGBA' else ()), width=max(2, int(round(5 * sc))))
        return [(p['d'] - .05, draw, ('puff', u[0]))]
    return at


def hysterics(F, who, t0, slaps, end):
    """`who` doubled over with laughter from t0, facing us: he folds at the hips (the trunk really shortens: f['fold']), knees giving, tipped towards the knee he slaps, and heaves up and down with each ha; at each time of `slaps` he goes deepest."""
    was = F.frame

    def frame(s, w, mk, t, plain_=False):
        out = was(s, w, mk, t, plain_)
        if w != who or t < t0:
            return out
        f = dict(out[0])
        on = min(1., (t - t0) / .45)
        on = on * on * (3 - 2 * on)
        near = min(abs(t - q) for q in slaps)
        hit = max(0., 1 - near / .22)
        ha = .5 - .5 * math.cos(2 * math.pi * (t - t0) * 4)
        deg = on * (47 + 12 * hit + 5 * ha)
        tip = on * (5 + 3 * hit)
        f['R'] = np.array(f['R'])
        for m, part in (('abdomen', .55), ('chest', 1.), ('neck', .75), ('head', .25)):
            f['R'][B.B[m]] = B.Rz(tip * part) @ B.Rx(deg * part) @ f['R'][B.B[m]]
        f['fold'] = .30
        f['ex'] = dict(f['ex'], jaw=on * (1.5 + .9 * ha), blink=0.)          # his mouth goes wide with every ha, to the very end
        J = B.joints(who, f)
        f['root'] = np.asarray(f['root'], float) - [0, on * (.13 + .035 * hit + .015 * ha), 0]      # the hips lower, both feet where they stand
        for sd in 'LR':
            B.reach(f, who, 'leg' + sd, J['an' + sd])
        return (f, *out[1:])
    F.frame = frame


def extra(F, t, a, b):
    """The hand of `a` (on the left of the picture, `L through`) over the forearm of `b` (`R linked`): drawn once more after them both, only inside b's upper arm, so that the arm comes out of the crook of his elbow."""
    import film_plan
    st = F.state(t)
    P = {p['who']: p for p in st['people']}
    if a not in P or b not in P:
        return []
    arms = lambda p: {sd: dict(q) for sd, q in PO.named(p['f'].get('arms')).items()}      # noqa: E731
    for one, sd, two, td in ((a, 'L', b, 'R'), (b, 'R', a, 'L')):
        if arms(P[one]).get(sd, {}).get('through', 0) > .5 and arms(P[two]).get(td, {}).get('linked', 0) > .5:
            break
    else:
        return []
    p, q = P[one], P[two]

    def draw(img):
        from PIL import Image, ImageDraw
        cam = film_plan.B.Cam(*st['cam'])
        G = film_plan.P.laid(q['who'], q['f'], q['view'])
        k = G['k']
        lk = (.3 + .7 * G['s']['limb']) * G['s'].get('arms', 1.)
        Sh, E = G['sh' + td], G['el' + td]
        d = B.unit(E - Sh)
        inn = np.array([1. if td == 'R' else -1., 0.])                        # from that arm towards his own middle
        n = np.array([-d[1], d[0]])
        n = n if n @ inn > 0 else -n
        w = .0525 * k * lk + .004 * k
        far = inn * .60
        poly = [Sh + n * w - d * .10, E + n * w + d * .02, E + n * w + d * .16, E + far + d * .16, Sh + far - d * .10]
        dot = lambda v: cam.P(q['X'] + v[0] / q['m'], q['Y'] - v[1] / q['m'])      # noqa: E731
        over = img.copy()
        F.draw_one(over, cam, p, shadow=False, only=('arm' + sd,))
        big = Image.new('L', (img.size[0] * 2, img.size[1] * 2))
        ImageDraw.Draw(big).polygon([tuple(2 * float(c) for c in dot(v)) for v in poly], fill=255)
        was = np.asarray(img.convert('RGB')).astype(int)
        mask = big.resize(img.size, Image.LANCZOS)
        img.paste(over, (0, 0), mask)
        # the pen line where his sleeve goes in behind the other's upper arm
        y, x = np.nonzero((np.abs(np.asarray(over.convert('RGB')).astype(int) - was).sum(-1) > 30))
        a_, b_ = np.array(dot(poly[1])), np.array(dot(poly[0]))
        if len(y):
            e = B.unit(b_ - a_)
            far_ = (x - a_[0]) * e[1] - (y - a_[1]) * e[0]
            near_ = np.abs(far_) < 2.5
            if near_.any():
                v = ((x - a_[0]) * e[0] + (y - a_[1]) * e[1])[near_]
                ends = [a_ + e * v.min(), a_ + e * v.max()]
                w_ = 1.8 * img.size[0] / 1080.
                x0, y0 = (int(min(q_[j] for q_ in ends)) - 6 for j in (0, 1))
                x1, y1 = (int(max(q_[j] for q_ in ends)) + 7 for j in (0, 1))
                tile = Image.new('L', ((x1 - x0) * 4, (y1 - y0) * 4))
                ImageDraw.Draw(tile).line([tuple((q_ - [x0, y0]) * 4) for q_ in ends], fill=255, width=int(round(4 * w_)))
                img.paste(tuple(B.INK) + ((255,) if img.mode == 'RGBA' else ()), (x0, y0), tile.resize((x1 - x0, y1 - y0), Image.LANCZOS))
    return [(min(p['d'], q['d']) - .05, draw, ('arm in arm', round(t * 12)))]


def dress(s, words):
    head, *more = [q.strip() for q in words.split(',')]
    kind, *nums = head.split() or ['']
    s = dict(s)
    s.pop('short', None), s.pop('seam', None)
    if kind == 'prison':
        s.update(wear='plain_jumper', kit='blessed_prison')
    elif kind == 'robe':
        c = tuple(int(v) for v in nums) or ROBE
        s.update(wear='robe_top', kit='blessed_robe', top=c, bare=True, shoes='sandal', shoe=LEATHER, skirt=dict(long=.90, flare=.055, col=c, kind='plain', belt=None, tuck=True, print=_robe_print))
    else:
        raise ValueError(f'flat: auld_blessed {words!r}: prison or robe')
    s['uni'] = dict(kind=kind)
    return s
