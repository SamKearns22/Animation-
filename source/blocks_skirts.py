"""MAP  blocks_skirts: skirts, dresses and bare legs for the flat people (body kit stage 6, part 1; Sam, 23 Dec). Flat drawings, one colour a shape, front, side and back, standing, walking and sat.

  s['bare'] = True ........ the legs are skin (or s['tights'] = a colour) from under the hem down, with a knee, a calf, a slim ankle and a foot in a low-cut shoe
  s['shoes'] .............. 'pump' (low cut; a heel when s['heel'] says so), 'trainer' (laced, a sock above it), 'boot' (to the ankle). Only for bare legs
  s['skirt'] = dict(...) .. long: how far down the leg, 0 the hip joint, 1 the ankle (mini .24, knee .50, midi .68, long .92); flare: how much wider the hem is than the hips, metres each side;
                            col; kind: 'plain', 'pleat', 'gather'; belt: a colour or None; tuck: True, it goes over the shirt's hem (a dress, a tucked blouse), False, the shirt hangs over it
  DRESS / skirt(..) ....... ready-made: dress(s, col, long, flare) and skirted(s, col, long, flare) give a build's numbers their clothes
  legs(S, G, sides) ....... bare legs, called by blocks_flat._legs; cloth(S, G) the skirt itself, called by blocks_flat.person

The skirt is swept down BOTH legs at once: at every length down the leg it reaches from the front of the leading leg to the back of the trailing one, and never in closer than the hips it hangs from. So a
stride opens it, sitting lays it along the lap and over the knees, and it is never a stiff cone with legs poking through. It trails a little behind the hips (blocks_flat._sway).
"""
import math

import cv2
import numpy as np

import blocks_body as B
import blocks_flat as FL
from blocks_body import dk

SIDE = ([0, .12, .30, .43, .50, .57, .70, .84, .95, 1], [.100, .100, .086, .068, .060, .056, .057, .044, .034, .034])      # a bare leg from the side: thigh, knee, calf, ankle
FRONT = ([0, .12, .30, .43, .50, .57, .70, .84, .95, 1], [.084, .085, .076, .062, .056, .052, .054, .042, .033, .033])
CALF = .016                                                       # side on, how far the calf sits behind the straight line from knee to heel


def _path(G, sd, end=None):
    """A bare leg's middle line and half width, hip to ankle."""
    s, k = G['s'], G['k']
    lk = .35 + .65 * s['limb']
    th, sn = s.get('thighs', 1.), s.get('shins', 1.)
    H, K, A = G['hip' + sd], G['kn' + sd], G['an' + sd]
    p = FL._bent(G, H, K, A, .05)
    t = B.along(p)
    u = np.linspace(0, 1, 90)
    p = np.stack([np.interp(u, t, p[:, j]) for j in (0, 1)], 1)
    r = np.interp(u, *(SIDE if G['side'] else FRONT)) * k * lk * np.interp(u, [0, .30, .62, .85, 1], [th, th, sn, sn, min(sn, 1.05)])
    if G['side']:
        r = r * (1 + (s.get('deep', 1.) - 1) * (1 - .5 * u))
        d = np.gradient(p, axis=0)
        d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
        n = np.stack([-d[:, 1], d[:, 0]], 1) * G['face']                    # ahead of the leg
        p = p - n * (CALF * k * lk * sn * np.interp(u, [.50, .60, .70, .84, .95], [0, .7, 1, .55, 0]))[:, None]
    g = np.exp(-np.arange(-6, 7) ** 2 / 18.)
    r = np.convolve(np.pad(r, 6, 'edge'), g / g.sum(), 'valid')
    return p, r, u


def legs(S, G, sides):
    s, k = G['s'], G['k']
    skin = s.get('tights') or B.face_of(s).P['col']['skin']
    lk = .35 + .65 * s['limb']
    for sd in sides:
        p, r, u = _path(G, sd)
        m = S.tube(p, r, end=True)
        sat = G.get('sat', 0) > .3
        if sat:
            H, K = G['hip' + sd], G['kn' + sd]
            m = FL._close(m | S.tube(np.linspace(H + [0, .02 * k], K + [0, .006 * k], 8), np.linspace(.084, .070, 8) * k * lk * s.get('thighs', 1.), end=True), .06 * k * S.px)
        if G['side'] and B.unit(G['kn' + sd] - G['hip' + sd])[0] * G['face'] > .7:
            H, g, un = G['hip' + sd], G['face'], FL._under(s) * k
            t = np.linspace(0, 2 * np.pi, 40)
            ring = lambda c, q: np.asarray(c) + q * np.stack([np.cos(t), np.sin(t)], 1)
            S.poly(cv2.convexHull(np.vstack([ring(H + [-.05 * k * g, -.03 * un], un * .97), ring(H, un * .97)]).astype(np.float32))[:, 0], m)
        foot(S, G, sd, m, skin)
        K, A = G['kn' + sd], G['an' + sd]
        d = B.unit(A - K)
        n = np.array([-d[1], d[0]])
        if G['view'] == 'front':                                            # the kneecap: one short curve
            w = .026 * k * lk
            c = K + d * (.030 if not sat else .040) * k
            S.line([c + n * w * x + d * .010 * k * (1 - x * x) for x in np.linspace(-1, 1, 9)], .7, dk(skin, .62), clip=m)
        elif G['view'] == 'back':
            for x in (-1, 1):
                S.line([K + n * x * (.012 + .012 * q) * k * lk + d * (-.022 + .044 * q) * k for q in np.linspace(0, 1, 5)], .6, dk(skin, .62), clip=m)


def foot(S, G, sd, leg, skin):
    """A bare ankle and foot, one shape with the leg, in a low-cut shoe with its own sole."""
    k, s = G['k'], G['s']
    kind = s.get('shoes', 'pump')
    col, sole = s['shoe'], FL._sole_col(s['shoe'])
    at = FL._foot(G, sd)
    hl = s.get('heel', 0)
    join = lambda m: FL._close(m | leg, .045 * k * S.px)
    if G['side']:
        H, Bl = G['heel' + sd], G['ball' + sd]
        fw = B.unit(Bl - H)
        up = np.array([-fw[1], fw[0]]) * G['face']
        w = float(np.clip((Bl[1] - G['J']['F'].get('floor', 0.)) / (.05 * k), 0, 1)) if fw[1] < 0 else 1.
        toe = B.unit(fw * w + np.array([G['face'], 0.]) * (1 - w))
        tup = np.array([-toe[1], toe[0]]) * G['face']
        q = lambda x, y: Bl + (toe * (x - .115) + tup * y if x > .115 else fw * (x - .115) + up * y) * k
        if hl:
            P = [(-.076, .030), (-.068, 0), (-.068, 0), (-.050, 0), (-.050, 0), (-.040, .026), (.02, .020), (.100, 0), (.175, .001), (.196, .010), (.182, .028), (.120, .046), (.074, .066), (.050, .088), (.034, .112), (-.034, .112), (-.056, .084), (-.074, .056)]
            low = [(-.10, .028), (-.03, .036), (.02, .029), (.100, .010), (.150, .008), (.205, .011), (.21, -.03), (-.10, -.03)]
            top = [(-.12, .080), (-.070, .074), (-.040, .058), (.010, .044), (.060, .032), (.100, .030), (.122, .044), (.150, .080), (.25, .08), (.25, -.05), (-.12, -.05)]
        else:
            P = [(-.078, .012), (-.072, 0), (.030, .003), (.115, 0), (.176, .002), (.194, .014), (.184, .034), (.136, .052), (.086, .068), (.056, .088), (.036, .112), (-.034, .112), (-.054, .084), (-.075, .046)]
            low = [(-.10, .014), (.02, .013), (.110, .011), (.160, .012), (.21, .016), (.21, -.03), (-.10, -.03)]
            top = [(-.12, .064), (-.074, .062), (-.044, .046), (.010, .034), (.060, .030), (.100, .034), (.122, .050), (.150, .080), (.25, .08), (.25, -.05), (-.12, -.05)]
        if kind != 'pump':
            hi = .100 if kind == 'trainer' else .20
            top = [(-.12, hi - .014), (-.05, hi - .010), (.02, hi), (.080, hi + .004), (.25, hi), (.25, -.05), (-.12, -.05)]
            low = [(x, y + (.010 if y > 0 else 0)) for x, y in low]
        f = join(S.poly(FL._curve([q(*p) for p in P])))
        S.shape(f, skin)
        if kind == 'trainer':
            S.shape(f & S.poly([q(-.14, .055), q(.14, .055), q(.14, .150), q(-.14, .142)]), s.get('sock', (240, 240, 236)), .8)
        S.shape(f & S.poly([q(*p) for p in top]), col, .9)
        S.shape(f & S.poly([q(*p) for p in low]), sole, .9)
        if kind == 'trainer':
            for x in (.050, .068, .086):
                S.line([q(x, .040 - .2 * (x - .05)), q(x + .012, .068 - .2 * (x - .05))], .7, clip=f)
        return
    ring = lambda y, f=(1, 1), z=(-1, 1): np.array([at(x * f[0], y, float(np.clip(u, *z)) * f[1]) for x, u in FL._curve(FL.SOLE)[::3]])
    hull = lambda *r_: cv2.convexHull(np.vstack(r_).astype(np.float32))[:, 0]
    body_ = [ring(.012), ring(.032, (.92, .97)), ring(.050, (.76, .92))]
    base, F = S.poly(hull(ring(0), *body_)), S.poly(hull(*body_))
    under = -float(at.up @ np.array([0, FL.TIP, 1.]))
    if G['view'] == 'front' and under > 0 and G['J']['F'].get('floor_sat') == 'out':      # legs straight out at us: the shoe's sole is what is nearest, over the leg
        S.shape(FL._close(leg | (F & ~base), 1.), skin)
        S.shape(base, col)
        b = S.poly(hull(ring(0)))
        S.shape(b, sole, .9)
        S.line([at(x, 0, -.012) for x in (-.055, .055)], .7, clip=b)
        return
    if G['view'] == 'front':
        S.shape(base, sole)
        S.shape(F, col, clip=base)
        if under > 0:
            S.shape(S.poly(hull(ring(0))), sole, clip=base)
        if kind == 'pump':                                                  # the instep shows down to the shoe's low front
            op = S.poly(hull(ring(.046, (.66, 1), (-.070, .098)), ring(.112, (.50, 1), (-.036, .026))))
            S.shape(FL._close(op | leg, .070 * k * S.px), skin)
        else:
            hi = .104 if kind == 'trainer' else .19
            u_ = S.poly(hull(ring(.050, (.78, 1), (-.070, .110)), ring(.104, (.80, 1), (-.058, .050))))
            S.shape(FL._close(u_ | leg, .045 * k * S.px), skin)
            if kind == 'trainer':
                S.shape(FL._close(u_ | leg, .045 * k * S.px) & S.poly([at(-.12, .150, 0), at(.12, .150, 0), at(.12, -.1, 0), at(-.12, -.1, 0)]), s.get('sock', (240, 240, 236)), .8)
            c = S.poly([at(-.12, hi, 0), at(.12, hi, 0), at(.12, -.3, 0), at(-.12, -.3, 0)])
            S.shape(FL._close(u_ | leg & c, .03 * k * S.px) & c, col, .9)
            for z, y, x in ((.086, .066, .018), (.066, .078, .019), (.046, .090, .019)):
                S.line([at(x, y, z), at(-x, y, z)], .8)
        return
    S.shape(base, sole)
    f = join(F)
    S.shape(f, skin)
    hi = dict(pump=.060, trainer=.098, boot=.19)[kind]
    if kind == 'trainer':
        S.shape(f & S.poly([at(-.12, .146, -.08), at(.12, .146, -.08), at(.12, -.3, -.08), at(-.12, -.3, -.08)]), s.get('sock', (240, 240, 236)), .8)
    c = S.poly([at(-.12, hi + .008, -.08), at(-.03, hi, -.08), at(.03, hi, -.08), at(.12, hi + .008, -.08), at(.12, -.3, -.08), at(-.12, -.3, -.08)])
    S.shape(f & c, col, .9)
    S.shape(S.poly(hull(ring(0), ring(.012))) if under > 0 else base & ~F, sole, .8)


# ------------------------------------------------------------------------------------------------ the skirt
WAIST = .105


def cloth(S, G):
    """The skirt, one flat shape from the waist down both legs."""
    s, k = G['s'], G['k']
    c = s['skirt']
    long_, flare, col = c.get('long', .5), c.get('flare', .04), c.get('col', s['top'])
    lk = .35 + .65 * s['limb']
    side, g = G['side'], G['face']
    lap = FL.v_front(G) and not G.get('act') and G.get('sat', 0) or 0.     # sat facing us the cloth rides up a little, so a skirt to the knee ends on the knee and both knees show under it (references/sitting)
    long_ = long_ - lap * float(np.interp(long_, [.20, .40, .58, .70], [.02, .075, .085, 0.]))
    on = float(G.get('satb', 0.))                                      # sat with her back to us it ends on the seat she sits on: the rest of it lies along her lap, out of sight
    long_ = long_ * (1 - on) + min(long_, FL._under(s) / (s['thigh'] + s['shin'])) * on
    lift = FL._lift(G)
    along = 0.                                                         # blocks_falls: tipped right over, the cloth keeps to his legs (hung straight down it was a sheet to the floor, and snapped from one to the other)
    if side and G['J']['F'].get('fall'):
        ax = FL._on(G, 0.)[2]
        along = float(np.clip((math.degrees(math.atan2(abs(ax[0]), ax[1])) - 22) / 26, 0, 1))
        along = along * along * (3 - 2 * along)
        lift *= 1 - along
    n = 26
    P = {sd: _path(G, sd) for sd in 'LR'}
    tuck = c.get('tuck', True)
    top_y = WAIST if tuck else .03
    t0 = 0. if tuck else .085                                       # under a shirt's hem it starts no wider than the shirt
    c0 = FL._on(G, 0.)[0]
    X = np.array([1., 0.])
    L = (s['thigh'] + s['shin']) * k
    ease = .010 * k
    out = []                                                           # (left or back edge, right or front edge) down its length
    ts = np.linspace(0, long_, n)
    if side:
        f0, b0 = FL._w(G, .0)[1] + (.006 if tuck else -.010), FL._w(G, .0)[2] + (.008 if tuck else -.010)
        for t in ts:
            i = min(int(round(t * 89)), 88)
            fr, bk = [], []
            for sd in 'LR':
                p, r, u = P[sd]
                d = B.unit(p[i + 1] - p[max(0, i - 1)])
                nn = np.array([-d[1], d[0]]) * g
                fr.append(p[i] + nn * (r[i] + ease))
                bk.append(p[i] - nn * (r[i] + ease))
            F = max(fr, key=lambda q: q[0] * g + q[1] * .8 * lift)
            K_ = min(bk, key=lambda q: q[0] * g + q[1] * .8 * lift)
            drop = c0[1] - t * L
            at_y = lambda sd, q: _at_y(P[sd], drop, g * q) + g * q * ease      # where that leg is at this height, its front or its back
            hang = max(0., t - t0) / (long_ - t0)
            sw = G.get('sway', 0.) * hang
            Fh = np.array([max(max(at_y(sd, 1) * g for sd in 'LR'), c0[0] * g + (f0 - .018 * hang) * k) + (flare * .75 * hang + 0.) * k, drop]) * [g, 1] + [sw, 0]
            Kh = np.array([min(min(at_y(sd, -1) * g for sd in 'LR'), c0[0] * g - (b0 - .034 * hang) * k) - flare * .75 * hang * k, drop]) * [g, 1] + [sw, 0]
            e = min(1., t / .10)                                       # sat, it starts on the body and is on the leg a hand further down
            Fs = F * e + (FL.body(G, [((f0 - .012) * g, .045)])[0]) * (1 - e) if t < .10 else F
            un = FL._under(s) * k
            Ks = np.array([K_[0], G['hip' + G['near']][1] - un]) if t * L < .92 * s['thigh'] * k else K_
            Ks = Ks if t > .05 else np.array([(c0[0] * g - b0 * k) * g, G['hip' + G['near']][1] - un * (.2 + .8 * t / .05)])
            a_, b_ = Kh * (1 - lift) + Ks * lift, Fh * (1 - lift) + Fs * lift
            if along:
                j = max(i, 14)
                nm = B.unit(sum(B.unit(P[sd][0][j + 1] - P[sd][0][j - 9]) for sd in 'LR'))
                nm = np.array([-nm[1], nm[0]]) * g                     # square to the two legs, towards his front
                w_ = nm * flare * .5 * hang * k
                b_ = b_ * (1 - along) + (max(fr, key=lambda q: q @ nm) + w_) * along
                a_ = a_ * (1 - along) + (min(bk, key=lambda q: q @ nm) - w_) * along
            out.append((a_, b_))
    else:
        o = 1 if G['view'] == 'front' else -1
        w0 = FL._w(G, 0.)[0] + (.006 if tuck else -.010)
        sat = G.get('sat', 0.) if G['view'] == 'front' else 0.
        for t in ts:
            i = min(int(round(t * 89)), 88)
            hang = max(0., t - t0) / (long_ - t0)
            y = c0[1] - t * L
            ed = {}
            for sd in 'LR':
                sg = o * B.SG[sd]                                      # which side of the picture
                p, r, u = P[sd]
                x = _at_y(P[sd], y, sg) * sg + ease * min(1., .2 + hang * 4)
                xh = max(x, c0[0] * sg + (w0 - .012 * hang) * k) + flare * hang * k
                a = np.array([xh * sg + G.get('sway', 0.) * hang, y])
                # sat facing us the lap comes forward: from the hips straight to the outside of the knees, then down the shins
                H, K, A = G['hip' + sd], G['kn' + sd], G['an' + sd]
                q = t * L / k
                m = H + (K - H) * min(q / s['thigh'], 1.) if q < s['thigh'] else K + (A - K) * (q - s['thigh']) / s['shin']
                rr = .084 * k * lk * s.get('thighs', 1.) + ease
                z = min(1., q / s['thigh'])
                b = np.array([((c0[0] * sg + w0 * k) * (1 - z) + (m[0] * sg + rr) * z) * sg if z < 1 else (m[0] * sg + rr) * 1. * sg, m[1] - (.050 * k * lk * min(1., q / s['thigh']))])
                ed[sg] = a * (1 - sat) + b * sat
            out.append((ed[-1], ed[1]))
    A_, B_ = np.array([q[0] for q in out]), np.array([q[1] for q in out])
    sm = lambda V: np.stack([np.convolve(np.pad(V[:, j], 2, 'edge'), [.1, .2, .4, .2, .1], 'valid') for j in (0, 1)], 1)
    A_, B_ = np.vstack([A_[:1], sm(A_)[1:]]), np.vstack([B_[:1], sm(B_)[1:]])
    # the waist, on the body
    ys = np.linspace(top_y, .02, 6)
    if side:
        wf = [((FL._w(G, y)[1] + .004) * g, y) for y in ys]
        wb = [(-(FL._w(G, y)[2] + .004) * g, y) for y in ys]
    else:
        wf = [(FL._w(G, y)[0] + .004, y) for y in ys]
        wb = [(-x, y) for x, y in wf]
        if G.get('sat', 0) > 0 and G['view'] == 'front':
            wf, wb = ([(x, max(y, .03 * G['sat'] + y * (1 - G['sat']))) for x, y in q] for q in (wf, wb))
    ya = FL.body(G, wb)
    yb = FL.body(G, wf)
    ya, A_ = _flow(ya, A_, k)
    yb, B_ = _flow(yb, B_, k)
    u = np.linspace(0, 1, 15)[1:-1]
    dip = (.016 if not side else .008) * k * (1 - .3 * lift) * (1 - .8 * on)
    a, b = A_[-1], B_[-1]
    across = b - a
    dn = np.array([across[1], -across[0]]) / (np.linalg.norm(across) + 1e-9)
    dn = dn if dn[1] < 0 or side and lift > .5 else -dn
    if lap:                                                            # its edge turns in under each thigh at the sides: no square corners
        dip = dip * (1 + .8 * lap); a, b = a + across * .05 * lap, b - across * .05 * lap; across = b - a
    kind = c.get('kind', 'plain')
    wav = lambda x: 0. if kind == 'plain' else .006 * k * math.sin(x * math.pi * 9) * (1 - lift)
    hem = np.array([a + across * x + dn * (dip * (4 * x * (1 - x) * (1 - lap) + (1 - abs(2 * x - 1) ** 3.) * .62 * lap) + wav(x)) for x in u])      # sat: one cloth stretched over both knees, its edge nearly straight (it dipped over each knee, and with a line up its middle a skirt looked like shorts: 2 Jan)
    out_ = np.vstack([ya, A_, hem, B_[::-1], yb[::-1]])
    m = S.poly(out_)
    for i in range(n - 1):                                             # swept, so a fold over the knee never turns inside out
        S.poly(cv2.convexHull(np.array([A_[i], A_[i + 1], B_[i + 1], B_[i]], np.float32))[:, 0], m)
    if side and G.get('act') and lift <= .5 and along < .5:                           # down on one knee the cloth goes over the raised thigh, however low the other knee is
        for sd in 'LR':
            th = B.unit(G['kn' + sd] - G['hip' + sd])
            if th[0] * g > .45 and long_ > .33:
                j = int((s['thigh'] / (s['thigh'] + s['shin']) + .15) * 89)   # and right over the knee, to where it hangs
                m = m | S.tube(P[sd][0][:j], P[sd][1][:j] + ease)
                q = P[sd][0][j - 1]
                m = m | S.poly([P[sd][0][0], q, (q[0], max(B_[-1][1], q[1] - .30 * k)), (P[sd][0][0][0], B_[-1][1])])
    if lap > .05 and not side:                                         # sat and turned in, the far thigh goes out past the cloth hung between the knees: it is covered too
        for sd in 'LR':
            j = max(2, int(long_ * 89) - 2)
            m = m | S.tube(P[sd][0][:j], P[sd][1][:j] * lap + ease * lap)
            H_, K_ = G['hip' + sd] + [0, .02 * k], G['kn' + sd] + [0, .006 * k]      # as wide as legs() draws the thigh under it: with one knee over the other a strip of it showed bare beside the cloth (2 Jan)
            z_ = min(1., long_ * (s['thigh'] + s['shin']) / s['thigh'] * .93)
            if z_ > .7 and G['J']['kn' + sd][1] - G['J']['kn' + ('L' if sd == 'R' else 'R')][1] > .06 * k:      # the knee on top: the cloth is stretched right over it
                z_ = 1.04
                j = int((s['thigh'] + .045) / (s['thigh'] + s['shin']) * 89)
                m = m | S.tube(P[sd][0][:j], (P[sd][1][:j] * 1.10 + ease) * lap)
            m = m | S.tube(np.linspace(H_, H_ + (K_ - H_) * z_, 8), (np.linspace(.084, .084 - .014 * z_, 8) * k * lk * s.get('thighs', 1.) + ease) * lap)
        m = FL._close(m, .05 * k * S.px * lap)
    if lift > .5 and side:
        for sd in 'LR':                                                # each thigh is covered, the far one too
            j = int(long_ * 89)
            m = m | S.tube(P[sd][0][:j], P[sd][1][:j] + ease)
        if abs(G['knL'][1] - G['knR'][1]) > .06 * k:                   # one knee over the other: one cloth over both, no bite out of its edge between them
            m = FL._close(m, .16 * k * S.px)
    if side and lift > 0:                                              # what rests on the seat is flat along it, right back under him
        H, yb_ = G['hip' + G['near']], G['hip' + G['near']][1] - FL._under(s) * k
        x0, x1 = A_[4:, 0][np.argmin(A_[4:, 0] * g)] + g * .035 * k, (min if g > 0 else max)(A_[-1][0], G['kn' + G['near']][0] - .06 * k * g)
        q = S.poly([(x0, H[1]), (x0 - g * .030 * k, H[1] - .02 * k), (x0 - g * .024 * k, yb_ + .020 * k), (x0, yb_ - .003 * k), (x1, yb_ - .003 * k), (x1, H[1])])
        if lift > .5:
            un = FL._under(s) * k
            t = np.linspace(0, 2 * np.pi, 40)
            ring = lambda c_, r_: np.asarray(c_) + r_ * np.stack([np.cos(t), np.sin(t)], 1)
            m = m | q | S.poly(cv2.convexHull(np.vstack([ring(H + [-.05 * k * g, -.03 * un], un * .97 + ease * .5), ring(H, un * .97)]).astype(np.float32))[:, 0])
        if lift > .5:                                                  # one easy line down his back to the seat: no lump of cloth behind him
            behind = S.poly([(H[0], H[1] + .30 * k), (H[0] - g * .6 * k, H[1] + .30 * k), (H[0] - g * .6 * k, H[1] - .4 * k), (H[0], H[1] - .4 * k)])
            r_ = int(.035 * k * S.px)
            c_ = FL._close(m | (G['torso'] if G.get('torso') is not None else m), .22 * k * S.px)
            c_ = cv2.morphologyEx(c_, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r_ + 1,) * 2)) & S.poly([(H[0] - .6 * k, FL.body(G, [(0, .06)])[0][1]), (H[0] + .6 * k, FL.body(G, [(0, .06)])[0][1]), (H[0] + .6 * k, yb_ - .003 * k), (H[0] - .6 * k, yb_ - .003 * k)])
            m = np.where((behind > 0) & (c_ > 0), 255, m).astype(np.uint8)
    m = FL._close(m, .012 * k * S.px)
    if G.get('act'):                                                   # down on the floor the cloth lies on it, never through it
        m[max(0, int(S.pt((0., .002))[1] * m.shape[0] / S.H)):] = 0
    edge = None
    if not c.get('tuck', True):
        edge = None
    S.shape(m, col, hide=edge, soft=.014 * k * S.px if lap > .5 or on > .5 else None)
    if c.get('print'):                                                 # a printed cloth: its pattern, then the edge again
        c['print'](S, G, m, A_, B_)
        for e in S.edge(m):
            S.stroke(e, 1, closed=True)
    if kind != 'plain':
        N = 7 if kind == 'pleat' else 5
        for j in range(1, N):
            x = j / N
            i0 = 3 if kind == 'pleat' else n // 2 + (j % 2) * 4
            pts = [A_[i] + (B_[i] - A_[i]) * x for i in range(i0, n)]
            S.line(pts + [hem[int(round(x * 14)) - 1]] if lift < .3 else pts, .7, dk(col, .62), clip=m)
    elif flare >= .05 and lift < .5:                                    # two soft folds rising from the hem
        for x, i0 in ((.30, n // 2 + 2), (.68, n // 2 + 5)):
            S.line([A_[i] + (B_[i] - A_[i]) * (x + .02 * (n - 1 - i) / n) for i in range(i0, n)], .7, clip=m)
    if lap > .3:                                                       # sat, the cloth is pulled across from hip to hip: a short fold in from each side, and nothing down its middle
        for E_, sg_, i0, ln in ((A_, 1, n // 5, .070), (B_, -1, n // 4, .055)):
            S.line([E_[i0] + [sg_ * ln * k * x, (-.020 * x + .012 * x * x) * k] for x in np.linspace(0, 1, 9)], .75, clip=m)
    if c.get('tuck', True):
        b_ = c.get('belt')
        if b_:
            p = np.array([(x, y) for x, y in ((-.5, WAIST + .004), (.5, WAIST + .004), (.5, WAIST - .032), (-.5, WAIST - .032))])
            S.shape((G['torso'] if G.get('torso') is not None else m) & S.poly(FL.body(G, p)) | m & S.poly(FL.body(G, p)), b_, .9)
    G['skirt'] = m
    return m


def _at_y(leg, y, sg):
    """The edge of a leg (sg: 1 its right, -1 its left) at one height in the picture."""
    p, r, u = leg
    j = max(2, int(np.argmin(p[:, 1])) + 1)                            # sat on the floor with the knees up, the hip itself is the lowest
    d = np.gradient(p[:j], axis=0)
    w = r[:j] / np.clip(np.abs(d[:, 1]) / (np.linalg.norm(d, axis=1) + 1e-9), .55, 1)
    q = np.maximum.accumulate(-p[:j, 1])
    return float(np.interp(-y, q + np.arange(j) * 1e-9, p[:j, 0] + sg * w))


def _flow(a, b, k):
    """Waist to hem as one easy line: no corner where the body ends and the cloth hangs."""
    p = np.vstack([a, b[1:]])
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    u = np.linspace(0, L[-1], 80)
    q = np.stack([np.interp(u, L, p[:, j]) for j in (0, 1)], 1)
    w = np.exp(-np.arange(-9, 10) ** 2 / (2 * (.026 * k / (L[-1] / 79 + 1e-9)) ** 2))
    e = np.vstack([2 * q[0] - q[9:0:-1], q, 2 * q[-1] - q[-2:-11:-1]])
    q = np.stack([np.convolve(e[:, j], w / w.sum(), 'valid') for j in (0, 1)], 1)
    n = len(a)
    f = lambda z: np.stack([np.interp(z, u, q[:, j]) for j in (0, 1)], 1)
    return f(L[:n]), np.vstack([f(L[n - 1:n]), f(L[n:])])


# ------------------------------------------------------------------------------------------------ ready-made
B.WEAR.setdefault('dress', dict(hem=.085, grow=.014, sleeve=.5, vneck=0))


def dress(s, col, long=.52, flare=.05, kind='plain', belt=None, **k):
    """A build's numbers in a dress: a short-sleeved top and skirt of one colour, seamed (or belted) at the waist."""
    return dict(s, wear='plain_tee', short=.42, seam=.115, top=col, bare=True, skirt=dict(long=long, flare=flare, col=col, kind=kind, belt=belt, tuck=True), **k)


def skirted(s, col, long=.50, flare=.03, kind='plain', tuck=False, **k):
    """A build's numbers in a skirt under (or with tuck, over) the hem of whatever top it already wears."""
    return dict(s, bare=True, skirt=dict(long=long, flare=flare, col=col, kind=kind, tuck=tuck), **k)


def stand_ins():
    """Women and girls nobody knows, in skirts and dresses: d_slim, d_pear, k_full ..., g_5 ..."""
    import blocks_shapes as SH
    C = SH.STAND_INS
    out = {}
    for w, col, long, flare, kind, belt, shoe, heel in (
            ('slim', (176, 62, 70), .52, .05, 'plain', None, (58, 44, 48), .02), ('hourglass', (44, 104, 98), .56, .0, 'plain', (40, 38, 42), (40, 38, 42), .035), ('pear', (66, 88, 142), .60, .06, 'gather', None, (96, 66, 50), 0),
            ('full', (128, 74, 116), .60, .05, 'plain', None, (60, 48, 54), .015), ('heavy', (60, 112, 120), .62, .05, 'plain', None, (52, 46, 48), 0), ('straight', (214, 164, 62), .34, .03, 'plain', None, (236, 234, 228), 0),
            ('athletic', (186, 92, 60), .50, .06, 'pleat', None, (238, 236, 230), 0), ('jacked', (70, 74, 88), .50, .0, 'plain', (150, 60, 58), (44, 42, 48), .03)):
        s = {q: v for q, v in C['w_' + w].items() if q != 'heel'}
        out['d_' + w] = dress(s, col, long, flare, kind, belt, shoe=shoe, heel=heel, shoes='trainer' if w == 'athletic' else 'pump')
    for w, col, long, flare, kind in (('slim', (70, 74, 96), .50, .0, 'plain'), ('hourglass', (156, 92, 62), .62, .05, 'plain'), ('pear', (92, 100, 72), .66, .05, 'gather'), ('full', (60, 66, 96), .54, .02, 'plain'), ('heavy', (74, 62, 84), .90, .04, 'plain'), ('straight', (120, 44, 58), .27, .04, 'pleat')):
        out['k_' + w] = skirted(C['w_' + w], col, long, flare, kind, shoes='boot' if w == 'straight' else 'pump')
    for a, col, top in ((5, (222, 128, 146), None), (8, (92, 98, 116), (226, 230, 236)), (11, (62, 98, 150), None), (15, (150, 66, 84), (66, 72, 84))):
        s = C[f'girl_{a}']
        out[f'g_{a}'] = dress(s, col, .46, .06, 'gather' if a == 5 else 'plain', shoes='trainer' if a == 11 else 'pump') if top is None else skirted(dict(s, top=top), col, .44 if a == 8 else .34, .06 if a == 8 else .02, 'pleat' if a == 8 else 'plain', shoes='pump' if a == 8 else 'trainer')
    B.CAST.update(out)
    return out


FOLK = stand_ins()
