#!/usr/bin/env python3
"""MAP  blocks_flat: the body kit's people as FLAT DRAWINGS (Sam, 23 Dec: "the kits need to be built according to the 2D nature of the house style").

A person is three drawings, front, side and back (rule 38; no three-quarter). Limbs are flat shapes jointed in the picture. The solid body of
blocks_body is never drawn: it only says how long the bones are, when things move, where the weight is and where a planted foot stands.

  plan(who, F, cam) .... which drawing each picture uses, and the one square-on turn held for as long as that drawing is (so a planted foot stays)
  track(who, F, cam) ... every picture of a move laid flat (x to the right, y up, metres); flat() does one
  Sheet ................ the page: shape() one flat colour with one even line, join() where a shape grows out of another with no line
  person(sheet, G) ..... legs, shoes, body with its drawn clothes, arms and circle hands, the traced head; back to front in the order for that view
  chair(sheet, ...) .... a flat chair, side or front
  Rule 38's check reads every person drawn here and every solid one (blocks_body.told -> posecheck.kit_person).

The drawn clothes are blocks_wear's designs, the head is blocks_face's, both unchanged. Test sheets and clips: notes/learn/body-kit/flat.py.
"""
import math

import cv2
import numpy as np

import blocks_body as B
from blocks_body import INK, SG, YS, dk, rad

VIEWS = {'front': 0, 'right': 90, 'left': -90, 'back': 180}     # which way the body faces in the picture
TIP = .17                                                       # we look very slightly down: what is nearer sits a touch lower
FAR = 1.                                                        # the far arm and leg: the same flat colour (no darker side: Sam, 14 Nov)
LINE = .0030                                                    # the pen, metres
wrap = lambda a: (a + 180) % 360 - 180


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
            hy = wrap(_yaw(F[q]['R'][B.B['head']]) - np.degrees(rad(ch[q])) - cam)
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
    T = B.Ry(p['turn'])
    F2 = dict(f, R=np.einsum('ij,njk->nik', T, f['R']), root=T @ (np.asarray(f['root'], float) - p['pivot']) * [1, 1, 1] + p['pivot'])
    J = B.joints(who, F2)
    s, k = J['s'], J['k']
    side = v in ('right', 'left')
    tip = 0. if side else TIP
    z0 = J['P'][2]
    pt = lambda q: np.array([q[0], q[1] - tip * (q[2] - z0)])
    G = dict(who=who, s=s, k=k, J=J, view=v, side=side, face=1 if v != 'left' else -1, p=p)
    # the spine in the picture, and which way is across it
    sp = np.stack([J['sp'][:, 0], J['sp'][:, 1] - tip * (J['sp'][:, 2] - z0)], 1)
    if not side:                                                     # leaning to us or away the trunk is drawn a little shorter, never folded up (guides 5: the head never dips far)
        d3 = np.diff(J['sp'], axis=0)
        L = np.linalg.norm(d3, axis=1)
        dy = np.maximum(d3[:, 1] - tip * d3[:, 2], .84 * np.sqrt(np.maximum(L ** 2 - np.minimum(np.abs(d3[:, 0]), .5 * L) ** 2, 0)))
        i0 = int(np.argmin(abs(YS)))
        y = np.r_[0, np.cumsum(dy)]
        sp = np.stack([sp[:, 0], y - y[i0] + J['P'][1]], 1)
    G['sp'] = sp
    # shoulders and hips are square on: across the spine in front and back, one behind the other from the side
    sh = _on(G, B.SHY + .012)
    for sd, sg in SG.items():
        o = 1 if v == 'front' else -1
        lift = J['sh' + sd][1] - np.interp(B.SHY + .012, YS, J['sp'][:, 1])
        if side:
            G['sh' + sd] = sh[0] + [np.clip((J['sh' + sd][0] - sh[0][0]) * .8, -.07, .07), np.clip(lift, -.02, .09)]
            G['hip' + sd] = pt(J['P']) + [np.clip((J['hip' + sd][0] - J['P'][0]) * .6, -.03, .03), 0]
        else:
            G['sh' + sd] = sh[0] + sh[1] * o * sg * s['shx'] * s['wide'] * k + [0, np.clip(lift, -.02, .09)]
            G['hip' + sd] = pt(J['P']) + [o * sg * s['hipx'] * k, 0]
        for a, b, c, L1, L2, e in (('sh', 'el', 'wr', s['uarm'], s['farm'], 0), ('hip', 'kn', 'an', s['thigh'], s['shin'], 1)):
            G[b + sd], G[c + sd] = _limb(G, sd, a, b, c, L1 * k, L2 * k, e)
        an, h, bl = pt(J['an' + sd]), pt(J['heel' + sd]), pt(J['ball' + sd])
        G['an' + sd], G['heel' + sd], G['ball' + sd] = an, h, bl
        if not side:
            _flow(G, sd)
        w, e = G['wr' + sd], G['el' + sd]
        G['hand' + sd] = w + B.unit(w - e) * B.hand_r(s) * k * .72
        G['z' + sd] = float(J['palm' + sd][2] - np.interp(.30, YS, J['sp'][:, 2]))     # in front of the chest or behind it
    G['near'] = 'L' if v == 'left' else 'R'
    for sd in 'LR':
        G['lap' + sd] = _lap(G, sd)
    if v == 'front':
        fw = np.mean([np.clip(((J['kn' + sd] - J['hip' + sd]) / (s['thigh'] * k))[2], 0, 1) for sd in 'LR'])
        G['sat'] = float(np.clip((fw - .55) / .30, 0, 1))              # 0 standing, 1 sat facing us
    return G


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
    a = rad(max(0., 11.5 - max(now, 0.)) * w) * out
    b = rad(max(0., 11.5 - max(now, 0.)) * .2 * w) * out                 # the forearm hardly follows: it comes back in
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
    return out


def _limb(G, sd, a, b, c, l1, l2, leg):
    """The middle joint and the end of a limb in the picture. Bones keep their length seen from the side; front on, one that points at us is drawn shorter,
    never longer (guides/figure-rig.md 3)."""
    J, tip, z0 = G['J'], 0. if G['side'] else TIP, G['J']['P'][2]
    pt = lambda q: np.array([q[0], q[1] - tip * (q[2] - z0)])
    A, m, e = G[a + sd], pt(J[b + sd]), pt(J[c + sd])
    m, e = m + (A - pt(J[a + sd])) * (0 if leg else 1), e + (A - pt(J[a + sd])) * (0 if leg else 1)
    if G['side'] and leg or G['side'] and np.linalg.norm(e - A) > .55 * (l1 + l2):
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
        out.append(p + ax * x * G['k'])
    return np.array(out)


# ------------------------------------------------------------------------------------------------ the page
class Sheet:
    """A picture drawn three times too big. at: the point of the world in its middle; px: dots a metre when finished."""

    def __init__(self, size, at, px, bg=(203, 208, 199), ss=3, line=LINE):
        self.W, self.H, self.ss = size[0] * ss, size[1] * ss, ss
        self.px, self.at = px * ss, np.asarray(at, float)
        self.im = np.full((self.H, self.W, 3), bg, np.uint8) if not isinstance(bg, np.ndarray) else cv2.resize(bg, (self.W, self.H), interpolation=cv2.INTER_CUBIC)
        self.lw = max(line * self.px, 1.15 * ss)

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
        r = self.im[y0:y0 + a.shape[0], x0:x0 + a.shape[1]]
        k = a[..., None].astype(np.float32) / 255
        r[:] = np.round(r * (1 - k) + np.array(col, np.float32) * k).astype(np.uint8)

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
        return out

    def shape(self, m, col, w=1., hide=None, clip=None):
        """One flat colour with one even line round it."""
        if clip is not None:
            m = m & clip
        E = self.edge(m)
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

    def line(self, p, w=.8, col=INK, clip=None):
        self.stroke(self.pt(p), w, col, clip=clip)

    def done(self):
        return cv2.resize(self.im, (self.W // self.ss, self.H // self.ss), interpolation=cv2.INTER_AREA)


# ------------------------------------------------------------------------------------------------ the parts
def _w(G, y, grow=None):
    """The body's half width, front and back at height y, clothed (metres of a size-1 body)."""
    g = B.WEAR[G['s']['wear']]['grow'] if grow is None else grow
    J = G['J']
    _, _, _, w, f, b = B.body_ring(J, y, g)
    q = G['s'].get('deep', 1.)                                      # how thick the body is, seen from the side
    return w / G['k'], f / G['k'] * q, b / G['k'] * q


def _curve(p, closed=True):
    import blocks_wear
    return blocks_wear.curve(p, closed)


def _bent(G, a, m, e, r=.05):
    """A limb's middle line: straight bones with the joint a little rounded."""
    k = G['k']
    return B.bend(np.r_[a, 0], np.r_[m, 0], np.r_[e, 0], r * k)[:, :2]


def _legs(S, G, sides):
    s, k = G['s'], G['k']
    lk = .35 + .65 * s['limb']
    for sd in sides:
        f = FAR if G['side'] and sd != G['near'] else 1
        H, K, A = G['hip' + sd], G['kn' + sd], G['an' + sd]
        _shoe(S, G, sd, dk(s['shoe'], f))
        if G['side']:
            r, end = [.100, .100, .088, .073, .069, .067, .062, .060, .061], A + (K - A) * .02
        else:
            r, end = [.084, .085, .079, .069, .066, .065, .061, .060, .062], A + (K - A) * .02
        end = A - B.unit(A - K) * .012 * k
        path = _bent(G, H, K, end, .06)
        t = B.along(path)
        rr = np.interp(t, [0, .12, .3, .46, .53, .62, .8, .93, 1], r) * k * lk * (1 + (s.get('deep', 1.) - 1) * (1 - .5 * t) if G['side'] else 1)
        m = S.tube(path, rr)
        if G['side'] and B.unit(K - H)[0] * G['face'] > .7:
            S.disc(H + np.array([-.055 * G['face'], .002]) * k, .096 * k * lk, m)       # his seat, on the chair when he sits
            if abs((K - H)[1]) < .10 * k:                                # what rests on a seat is flat along it
                g, yb = G['face'], H[1] - .098 * k * lk
                S.poly([(H[0] - .11 * k * g, H[1]), (H[0] - .11 * k * g, yb), (K[0] - .07 * k * g, yb), (K[0] - .07 * k * g, K[1])], m)
        S.shape(m, dk(s['legs'], f))
        if G.get('sat', 0) > .3:                                       # sat facing us: the thigh comes at us over the shin and ends in a round knee
            S.shape(S.tube(np.linspace(H + [0, .02 * k], K + [0, .012 * k], 8), np.linspace(.084, .088, 8) * k * lk, end=True), dk(s['legs'], f))
        be = _turn(H, K, A)
        if be > 45 and G['side']:
            _folds(S, G, H, K, A, .050 * lk)


def _turn(a, m, e):
    return math.degrees(math.acos(float(np.clip(B.unit(m - a) @ B.unit(e - m), -1, 1))))


def _folds(S, G, a, m, e, r):
    """Two short folds in the crook of a bent knee or elbow."""
    q = B.unit(B.unit(e - m) - B.unit(m - a))
    n = B.unit(e - a)
    for w in (1, -1):
        S.line([m + q * (r * .95 - .030 * u) * G['k'] + n * w * (.012 + .020 * u) * G['k'] for u in np.linspace(0, 1, 5)], .7)


def _shoe(S, G, sd, col):
    k = G['k']
    A, H, Bl = G['an' + sd], G['heel' + sd], G['ball' + sd]
    if G['side']:
        fw = B.unit(Bl - H)
        up = np.array([-fw[1], fw[0]]) * G['face']
        w = float(np.clip((Bl[1] - G['J']['F'].get('floor', 0.)) / (.05 * k), 0, 1)) if fw[1] < 0 else 1.
        toe = B.unit(fw * w + np.array([G['face'], 0.]) * (1 - w))     # rolled up on the ball, the toes stay flat on the floor
        tup = np.array([-toe[1], toe[0]]) * G['face']
        p = []
        for x, y, cor in [(-.082, .012, 0), (-.070, 0, 0), (.02, .004, 0), (.115, 0, 0), (.178, .002, 0), (.196, .018, 0), (.186, .040, 0), (.130, .062, 0), (.075, .080, 0), (.045, .118, 0), (-.05, .118, 0), (-.080, .06, 0)]:
            x0 = x - .115
            p.append(Bl + (toe * x0 + tup * y if x0 > 0 else fw * x0 + up * y) * k)
        S.shape(S.poly(_curve(p)), col)
    else:
        m = S.mask()
        d = Bl - (H if G['view'] == 'front' else H)
        if G['view'] == 'front':
            hull = [(A + np.array([0, -.03 * k]), .047), (Bl + [0, .040 * k], .056), (Bl + d * .30 + [0, .034 * k], .048)]
        else:
            hull = [(A + np.array([0, -.025 * k]), .046), (H + [0, .038 * k], .046), (Bl + [0, .038 * k], .050)]
        pts = np.vstack([c + np.stack([np.cos(t := np.linspace(0, 2 * np.pi, 40)), np.sin(t)], 1) * r * k for c, r in hull])
        h = cv2.convexHull(pts.astype(np.float32))[:, 0]
        S.poly(h, m)
        S.shape(m, col)


def _torso(S, G):
    """The body and its drawn clothes, one flat shape. Returns its mask."""
    import blocks_wear as W
    s, k, v = G['s'], G['k'], G['view']
    wr = B.WEAR[s['wear']]
    n = _neck_w(G)
    hem = wr['hem'] - wr.get('skirt', 0)
    if not G['side']:
        ys = np.r_[np.linspace(.405, .10, 12), np.linspace(.07, hem, 7)]
        right = [(0, .499), (n * .6, .503), (n - .002, .516), (n - .002, .516), (n + .020, .500), (.115 * s['wide'], .487), (.165 * s['wide'], .470), (.186 * s['wide'], .440), (.180 * s['wide'], .415)]
        for y in ys:
            w = _w(G, max(y, -.03))[0]
            right.append((w + (.006 * (hem - y) / hem if y < 0 else 0) - (.004 if .1 < y < .3 else 0), y))
        c = _curve(np.array(right), False)
        P = np.vstack([c, (c * [-1, 1])[::-1]])
    else:
        g = G['face']
        fr = [(_w(G, y)[1] * 1.0, y) for y in np.linspace(.455, .02, 13)]
        bk = [(-_w(G, y)[2] * 1.0, y) for y in np.linspace(.455, .02, 13)]
        fr = [(.050, .492)] + fr + [(fr[-1][0] + .006, -.06), (fr[-1][0] + .010, hem)]
        bk = [(-.052, .535)] + [(-.075, .505)] + bk + [(bk[-1][0] - .004, -.06), (bk[-1][0] + .002, hem)]
        a, b = _curve(np.array(fr), False), _curve(np.array(bk), False)
        P = np.vstack([a, b[::-1]]) * [g, 1]
    Q = body(G, P)
    if G['side']:
        Q = _seated_skirt(G, P, Q)
    elif G.get('sat'):                                                # sat facing us the jacket ends in the lap, and the thighs show under it
        P2 = P.copy()
        P2[:, 1] = np.where(P[:, 1] < .03, .03 - (.03 - P[:, 1]) * (1 - .78 * G['sat']), P[:, 1])
        Q = body(G, P2)
    m = S.poly(Q)
    S.shape(m, s['top'])
    if not G['side']:
        for d in W.DESIGN[s['wear']](s, n):
            if bool(d.get('back')) != (v == 'back') or d.get('hem'):
                continue
            cl = d.get('closed', 1)
            p = np.asarray(d['p'], float) if d.get('raw') else _curve(d['p'], bool(cl))
            p = p * np.stack([1 + (s['wide'] - 1) * np.clip(np.abs(p[:, 0]) / .09, 0, 1), np.ones(len(p))], 1)      # lapels and pockets widen with the chest
            q = S.pt(body(G, p if v == 'front' else p * [-1, 1]))
            if 'c' in d:
                f = S.mask()
                cv2.fillPoly(f, [np.round(q * 16).astype(np.int32)], 255, cv2.LINE_AA, 4)
                f = np.minimum(f, m)
                S._ink(f, 0, 0, B.face_of(s).P['col']['shade'] if d['c'] == 'skin' else d['c'])
            if d.get('w'):
                S.stroke(q, max(d['w'] * .85, 1.05 if d.get('sheet') else 0), clip=m, closed=bool(cl))
        for e in S.edge(m):
            S.stroke(e, 1, closed=True)
    else:
        _side_clothes(S, G, m)
    G['torso'] = m
    return m


def _seated_skirt(G, P, Q):
    """Sat down, the jacket's skirt lies along the lap in front and rests on the seat behind."""
    k, g = G['k'], G['face']
    th = B.unit(G['kn' + G['near']] - G['hip' + G['near']])
    lift = float(np.clip(th[0] * g, 0, 1)) ** 1.5                      # 0 standing, 1 the thigh level
    lift = lift if th[0] * g > .45 else lift * np.clip((th[0] * g - .25) / .2, 0, 1)
    if lift <= 0:
        return Q
    Q = Q.copy()
    hip = G['hip' + G['near']]
    up = np.array([-th[1], th[0]]) * (1 if -th[1] * g * 0 + th[0] * g > 0 else -1)
    up = up if up[1] > 0 else -up
    for i, (x, y) in enumerate(P):
        if y < .05:
            d = .05 - y
            fx = np.clip((x * g + .02) / .10, 0, 1)
            base = body(G, [(x, .05)])[0]
            lap = base + (th * d * .75 + up * 0) * k
            lap[1] = max(lap[1], (hip + th * ((lap - hip) @ th) + up * .080 * k)[1])
            seat = base + np.array([0, -1.]) * min(d, .05 + .075) * k
            Q[i] = Q[i] * (1 - lift) + (lap * fx + seat * (1 - fx)) * lift
    return Q


def _side_clothes(S, G, m):
    """What shows of the suit from the side: the lapel's edge, a sliver of shirt and tie, the pocket, the collar behind."""
    s, g = G['s'], G['face']
    if s['wear'] != 'two_piece':
        return
    f = lambda y: _w(G, y)[1]
    at = lambda p: body(G, np.array(p, float) * [g, 1])
    fold = math.degrees(math.acos(float(np.clip(_on(G, .05)[2] @ _on(G, .33)[2], -1, 1))))
    bot = .165 + .10 * float(np.clip((fold - 20) / 25, 0, 1))        # bent double, the lapels close lower down
    ys = np.linspace(bot, .485, 12)
    fr = [(f(min(y, .455)) + .02, y) for y in ys]
    inn = [(f(min(y, .455)) - .036 * np.clip((y - bot) / .30, 0, 1) ** .8 - .001, y) for y in ys]
    v = np.minimum(S.poly(at(fr + inn[::-1])), m)
    S._ink(v, 0, 0, s['shirt'])
    if s.get('tie'):
        t = [(f(min(y, .455)) + .02, y) for y in ys] + [(f(min(y, .455)) - .015 * np.clip((y - bot) / .10, 0, 1), y) for y in ys[::-1]]
        q = np.minimum(S.poly(at(t)), m)
        S._ink(q, 0, 0, s['tie'])
        S.line(at(t[len(ys):]), .7, clip=m)
    lap = [(f(.455) - .058, .505), (f(.455) - .060, .47), (f(.42) - .078, .425), (f(.42) - .078, .425), (f(.41) - .050, .420), (f(.41) - .050, .420), (f(.39) - .066, .395), (f(.39) - .066, .395), (f(.30) - .040, .30), (f(bot + .035) - .012, bot + .035), (f(bot), bot)]
    S._ink(np.minimum(S.poly(at(np.vstack([_curve(lap, False), inn]))), m), 0, 0, s['top'])
    S.line(at(inn), .9, clip=m)
    S.line(at(_curve(lap, False)), .85, clip=m)
    S.stroke(S.edge(m)[0], 1, closed=True)
    if _bend_hip(G) < 30:
        S.line(at(_curve(B.np.array([(.035, .030), (.035, .030), (-.045, .036), (-.045, .036), (-.045, .006), (-.045, .006), (.035, .000), (.035, .000)]))), 1.05, clip=m)


def _bend_hip(G):
    th = B.unit(G['kn' + G['near']] - G['hip' + G['near']])
    return math.degrees(math.atan2(abs(th[0]), -th[1]))


def _neck_w(G):
    s = G['s']
    n = B.face_of(s).P['neck']
    return n['w'] * (1 + n.get('flare', .12)) * G['J']['u'] / G['k']


def _collar(S, G):
    """The shirt collar and the tie's knot, over the neck."""
    s, v, g = G['s'], G['view'], G['face']
    if s['wear'] != 'two_piece':
        return
    n = _neck_w(G)
    if v == 'front':
        for sg in (1, -1):
            p = _curve(np.array([(.004, .490), (.004, .490), (n * .6, .497), (n * 1.02, .520), (n * 1.02, .520), (n * 1.13, .499), (n * 1.13, .499), (n + .004, .474), (n - .020, .434), (n - .020, .434), (.018, .468)]) * [sg, 1])
            S.shape(S.poly(body(G, p)), s['shirt'], .85)
        if s.get('tie'):
            S.shape(S.poly(body(G, _curve([(-.0175, .492), (-.0175, .492), (.0175, .492), (.0175, .492), (.0125, .455), (.0125, .455), (-.0125, .455), (-.0125, .455)]))), s['tie'], .85)
    elif v == 'back':
        p = [(-n * 1.05, .508), (-n * 1.05, .508), (-n * 1.02, .530), (-n * 1.02, .530), (0, .522), (n * 1.02, .530), (n * 1.02, .530), (n * 1.05, .508), (n * 1.05, .508), (0, .500)]
        S.shape(S.poly(body(G, _curve(p))), s['shirt'], .8)
        p = [(-n * 1.22, .490), (-n * 1.22, .490), (-n * 1.10, .518), (-n * 1.10, .518), (0, .508), (n * 1.10, .518), (n * 1.10, .518), (n * 1.22, .490), (n * 1.22, .490), (0, .470)]
        S.shape(S.poly(body(G, _curve(p))), s['top'], .85)
    else:
        at = lambda p: body(G, _curve(np.array(p, float) * [g, 1]))
        S.shape(S.poly(at([(.060, .488), (.060, .488), (.020, .505), (-.050, .540), (-.066, .545), (-.066, .545), (-.076, .522), (-.076, .522), (-.02, .502), (.030, .478), (.062, .440), (.062, .440), (.074, .455), (.066, .478)])), s['shirt'], .85)
        S.shape(S.poly(at([(-.074, .538), (-.074, .538), (-.092, .505), (-.092, .505), (-.040, .492), (.006, .474), (.006, .474), (.018, .492), (.018, .492), (-.030, .512)])), s['top'], .85)


def _arm(S, G, sd):
    s, k = G['s'], G['k']
    lk = .3 + .7 * s['limb']
    far = G['side'] and sd != G['near']
    f = FAR if far else 1
    Sh, E, Wr = G['sh' + sd], G['el' + sd], G['wr' + sd]
    fa = B.unit(Wr - E)
    r = B.hand_r(s) * k
    skin = dk(B.face_of(s).P['col']['skin'], .5 + .5 * f)
    S.shape(S.disc(G['hand' + sd], r), skin)
    if s['wear'] == 'two_piece':
        S.shape(S.tube([Wr - fa * .03 * k, Wr + fa * .012 * k], np.array([.037, .038]) * k * (.4 + .6 * lk), start=False), dk(s['shirt'], f), .85)
    o = np.zeros(2)
    if not G['side']:
        c, ax, up = _on(G, B.SHY)                                     # the top of the sleeve sits under the shoulder's own slope
        o = (ax * (-1 if (Sh - c) @ ax > 0 else 1) * .002 - up * .030) * k
    hang = float(np.clip((-B.unit(E - Sh)[1] - .45) / .3, 0, 1))        # 1: the arm hangs; 0: it is held out
    path = _bent(G, Sh + o, E, Wr, .05 + .10 * hang * (_turn(Sh, E, Wr) < 50))
    t = B.along(path)
    rr = np.interp(t, [0, .15, .35, .5, .62, .85, 1], [.046, .061, .058, .053, .051, .046, .044] if s['sex'] == 'm' else [.042, .055, .055, .052, .050, .044, .042]) * k * lk
    m = S.tube(path, rr)
    hide = None
    if G.get('torso') is not None and not far:                       # the sleeve grows out of the shoulder: no line across the top of the arm
        hide = S.disc(Sh + [0, -.004 * k], .094 * k) & cv2.erode(G['torso'], np.ones((2 * S.ss + 1,) * 2, np.uint8))
        U = cv2.morphologyEx((m | G['torso']), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(.10 * k * S.px) | 1,) * 2))
        if hang > 0 and not G['side']:                                 # the point of the shoulder is round: no corner where the sleeve starts
            y, x = np.nonzero(U & S.disc(Sh + [0, -.030 * k], .105 * k))
            hull = cv2.convexHull(np.stack([x, y], 1).astype(np.int32))
            U = U.copy()
            cv2.fillConvexPoly(U, hull, 255)
        near = S.disc(Sh + [0, .030 * k], .095 * k)
        if hang > 0:                                                   # one long curve from the neck over the shoulder and down the sleeve
            c_ = _on(G, B.SHY)
            near = S.disc(Sh + c_[1] * (0 if G['side'] else .045 * k * np.sign((Sh - c_[0]) @ c_[1])) + [0, -.010 * k], .150 * k)
        col = dk(s['top'], f)
        e = np.ones((2 * int(S.lw) + 1,) * 2, np.uint8)
        band = near & cv2.dilate(G['torso'], e) & ~cv2.erode(G['torso'], e)
        if B.unit(E - Sh)[1] < -.6:                                     # an arm that hangs leaves the lapel beside it showing
            keep = S.im.copy()
            S.shape(m, col, hide=hide | band)
            S.im[hide > 0] = keep[hide > 0]
        else:
            S.shape(m, col, hide=hide | band)
        S._ink(band & cv2.erode(U, e[:-1, :-1]), 0, 0, col)            # the shoulder's outline is one curve, body and sleeve together
        S._ink(near & U & ~G['torso'] & ~m, 0, 0, col)
        for q in S.edge(U, (3.5 + 6 * hang * (not G['side'])) * S.ss):
            S.stroke(q, clip=near, closed=True)
    else:
        S.shape(m, dk(s['top'], f))
    if hide is not None and hang > 0:
        _armhole(S, G, Sh, path, rr, hide, hang)
    if _turn(Sh, E, Wr) > 55:
        _folds(S, G, Sh, E, Wr, .046 * lk)


def _armhole(S, G, Sh, path, rr, hide, hang):
    """Where the sleeve's edge runs up over the body it bends round towards the top of the shoulder, one curve with the arm, never a straight stub."""
    k = G['k']
    d = np.gradient(path, axis=0)
    d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
    n = np.stack([-d[:, 1], d[:, 0]], 1)
    for sg in (1, -1):
        e = path + n * (rr * sg)[:, None]
        q = np.round(S.pt(e)).astype(int)
        inn = hide[np.clip(q[:, 1], 0, S.H - 1), np.clip(q[:, 0], 0, S.W - 1)] > 0
        i = int(np.nonzero(inn)[0][-1]) if inn.any() else -1
        if i < 1 or i > len(e) - 4:
            continue
        p, up = e[i + 1], B.unit(e[i] - e[min(i + 4, len(e) - 1)])
        top = Sh + n[i] * sg * .020 * k + np.array([0, .004]) * k          # towards the shoulder's point, stopping well short of it
        c = p + up * .055 * k
        u = np.linspace(0, .62 * hang, 24)[:, None]
        S.line((1 - u) ** 2 * p + 2 * u * (1 - u) * c + u * u * top, 1., clip=G['torso'])


def _head(S, G):
    """The traced head in one of its flat drawings. Returns lay(over): over=False the neck and the head, True only what hangs over the collar."""
    import blocks_face as BF
    s, J, v, p = G['s'], G['J'], G['view'], G['p']
    F, u = B.face_of(s), J['u']
    Rh, Rc = J['R'][B.B['head']], J['R'][B.B['chest']]
    yaw = VIEWS[v] + (p['head'] or 0)
    H = B.Ry(-(VIEWS[v] + 0)) @ Rh                                   # the head against a body facing the way it is drawn
    if G['side']:
        roll = math.degrees(math.atan2(Rh[0, 1], Rh[1, 1])) * .9
    else:                                                            # from ear to ear, so that a deep nod is not read as a tilt
        o = 1 if v == 'front' else -1
        roll = float(np.clip(-math.degrees(math.atan2(o * Rh[1, 0], abs(Rh[0, 0]) + .3)) * 1.3, -26, 26))
    facing = abs(wrap(yaw)) < 45 or abs(wrap(yaw)) > 135
    nod = float(np.clip(math.degrees(math.asin(float(np.clip(-H[1, 2], -1, 1)))), -14, 14)) if facing else 0.
    if v == 'back' or abs(wrap(yaw)) > 135:
        nod *= .5
    A2 = _on(G, B.COLLAR)
    neck3 = (J['R'][B.B['neck']] @ np.array([0, s.get('neck', 84) * u, 7 * u]))
    A = A2[0] + np.array([neck3[0], neck3[1] - (0 if G['side'] else TIP * .6) * neck3[2]])
    turnR = B.Rz(-roll) @ B.Ry(yaw) @ B.Rx(nod)
    Jn = dict(J, A=np.array([A[0], A[1], 0.]), R=np.array(J['R']), sq=np.array(J['sq']))
    Jn['R'][B.B['head']] = turnR
    lean = -math.degrees(math.atan2(A2[2][0], A2[2][1]))
    Rb = B.Rz(lean) @ B.Ry(VIEWS[v])
    Jn['sq'][-3] = Rb
    Jn['at'] = lambda y, c=A2: np.r_[c[0] + c[2] * (y - B.COLLAR) * G['k'], 0.]
    px = S.pt(A)
    scale = u * S.px
    M = np.array([1., -1., -1.])
    turn = lambda R: R * np.outer(M, B.FLIP) if False else (np.diag([1., -1., 1.]) @ R @ np.diag([1., -1., 1.]))
    Q = B._neck(Jn)
    Q = (Q - Jn['A']) * [1, -1, 1] / u + np.array([0, 130, -90.])
    ex = {**B.acting(s, J['F']['face']), **J['F'].get('ex', {})}
    if p['head'] == 0 and abs(p['look']) > .25 and facing and 'look' not in ex:
        ex['look'] = (float(p['look']), 0.)                          # a small turn of the head is told by the eyes
    d = BF.Draw(F, 0, 0, 0, ex, scale, None, 0, None, R=turn(turnR), hang=turn(Rb), line=S.lw, snap=(float(px[0]), float(px[1])), neck=Q)
    im = d.run()
    x0, y0 = int(round(px[0] + d.box[0] * scale)), int(round(px[1] + (d.box[1] - 130) * scale))
    N = cv2.resize(d.N, (im.shape[1], im.shape[0]), interpolation=cv2.INTER_NEAREST)
    e = np.ones((2 * S.ss + 3,) * 2, np.uint8)
    head = cv2.dilate(((N > 0) & (N != BF.NECK)).astype(np.uint8), e) > 0

    def lay(over=False):
        h, w = im.shape[:2]
        a0, b0, a1, b1 = max(0, x0), max(0, y0), min(S.W, x0 + w), min(S.H, y0 + h)
        if a1 <= a0 or b1 <= b0:
            return
        c = im[b0 - y0:b1 - y0, a0 - x0:a1 - x0].astype(np.float32)
        al = c[..., 3:] / 255
        if over:
            al = al * head[b0 - y0:b1 - y0, a0 - x0:a1 - x0, None]
        r = S.im[b0:b1, a0:a1]
        r[:] = np.round(r * (1 - al) + c[..., :3] * al).astype(np.uint8)
    return lay


def person(S, G):
    """The whole person, back to front."""
    v = G['view']
    a = VIEWS[v]
    B.told(G['who'], wrap(a + (G['p']['head'] or 0)), a, solid=False)    # rule 38's check reads every drawing
    lay = _head(S, G)
    if G['side']:
        far = 'L' if G['near'] == 'R' else 'R'
        G['torso'] = None
        _arm(S, G, far) if not G['s'].get('nofar') else None
        _legs(S, G, (far, G['near']))
        lay()
        _torso(S, G)
        _collar(S, G)
        lay(True)
        _arm(S, G, G['near'])
        return S
    order = 'LR' if G['J']['anL'][2] < G['J']['anR'][2] else 'RL'
    across = lambda sd: abs((G['hand' + sd] - _on(G, .15)[0]) @ _on(G, .15)[1]) < (_w(G, .10)[0] - .03) * G['k']      # in front of his chest, so hidden from behind
    behind = [sd for sd in 'LR' if (G['z' + sd] < -.12 if v == 'front' else G['z' + sd] < -.30 or G['z' + sd] < -.05 and across(sd))]
    G['torso'] = None
    for sd in behind:
        _arm(S, G, sd)
    _legs(S, G, order)
    lay()
    _torso(S, G)
    _collar(S, G)
    lay(True)
    for sd in 'LR':
        if sd not in behind:
            _arm(S, G, sd)
    return S


def shadow(S, G, floor=0.):
    """The soft-edged flat shadow under planted feet, a plain ellipse."""
    x = [G[a + sd][0] for a in ('heel', 'ball') for sd in 'LR']
    c = S.pt([(min(x) + max(x)) / 2, floor])
    a = S.mask()
    cv2.ellipse(a, tuple(int(q) for q in c), (int(((max(x) - min(x)) / 2 + .10) * S.px), int(.030 * S.px)), 0, 0, 360, 46, -1, cv2.LINE_AA)
    S._ink(a, 0, 0, (60, 54, 50))


def chair(S, x, h, face=1, col=(150, 104, 66), front=False, part='all'):
    """A plain flat chair. x: the middle of its seat, h: the seat's height; side on (its back away from where he faces) or front on."""
    q = lambda a, b, c, d: S.poly([(x + face * a, c), (x + face * b, c), (x + face * b, d), (x + face * a, d)])
    if front:
        P = [(-.20, -.165, h - .08, h + .46), (.165, .20, h - .08, h + .46), (-.215, .215, h + .20, h + .46), (-.225, -.185, -.06, h - .08), (.185, .225, -.06, h - .08), (-.235, .235, h - .125, h - .07)]
    else:
        P = [(-.235, -.195, 0, h + .46), (.175, .215, 0, h), (-.235, .235, h - .055, h)]
    for r in P:
        S.shape(q(*r), col)
