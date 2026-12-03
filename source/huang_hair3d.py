"""FROZEN COPY for the film 'huang' (frozen.py; rule 97, Sam 3 Dec): hair3d.py as it was on 2026-12-03 (shared fingerprint 8d7fd71c097f). The film's own: never edited for another film; the shared original may move on."""
"""MAP  Solid 3D haircuts (rule 97, Sam 3 Dec, Jensen Huang: "you are clearly using the wrong tool for the hair";
"make this our standard way of building hair for the future"). The solid bob's method (bob3d.py) made general: any
haircut is built ONCE as a solid shell round the head's own 3D rings, and every view, the front included, is cut from
that one shape with one outline. No flat pieces per view, no nudging by eye.

A haircut is a few numbers (CUTS), all in face heights and degrees round the head (0 the face, +-90 the ears, 180 the
back of the head; + is our right when he faces us):
  edge   [(deg, v)]  where the hair stops on the skull: the hairline over the forehead, the temples, over the ears,
                     the nape. Hair covers the skull from its crown down to this row.
  top    [(w, t)]    how thick the hair stands off the skull over the top, by where it is front to back (w: +1 over
                     the forehead, 0 the crown, -1 the back of the head): tall at the front for a swept-up cut.
  low    [(deg, t)]  how thick it is near its edge (short sides lie close).
  ramp   v           over this distance from the edge the hair rises from nothing to its thickness (a soft hairline,
                     a steep front wall when small).
  fall   power       how fast the thickness falls from the crown to the edge.
  lean   k           the top fuller on one side (+: our right as he faces us), a sweep to one side.
  flow   'back'      which way the strands run (combed straight back: over the top front to back, the sides
                     backwards over the ears).

    Solid(f, cut)                       the shell in frame f (a turnhead TurnFace): skull and outer surface grids
    draw(img, p, f, cut, hc, head_poly) the haircut in frame f, after the face (front: front_frame first)
    front_frame(f, L, prof, widths)     a TurnFace at 0 degrees laid on the front head's frame
    faults(sp)                          the check (one shape from every side; kittest solid_haircut)
    sheet(out, film, who)               close-ups at 0, 45, 90, 135, 180 and the full figures (for Sam)

Map: the cuts 50 | the solid 95 | on screen 175 | strands 230 | draw 300 | the check 330 | sheet 420
"""
import math

import numpy as np
import cv2

import turnhead as TH
from ink import INK

# ---------------------------------------------------------------------------------------------- the cuts
CUTS = {
    # Jensen Huang (3 Dec; his four photos, references/faces/huang): thick silver hair brushed up off a high forehead
    # and straight back; tallest just off the middle to his left (our right), sloping to a short back; the sides lie
    # close and back over the tops of the ears; tapered short at the nape.
    'swept_back': dict(
        edge=[(0, -0.06), (22, -0.07), (38, -0.11), (50, -0.06), (58, 0.04), (66, 0.16), (74, 0.27), (88, 0.3),
              (102, 0.31), (118, 0.42), (145, 0.58), (180, 0.64)],
        top=[(-1.0, 0.025), (-0.5, 0.055), (0.0, 0.1), (0.4, 0.15), (0.7, 0.19), (1.0, 0.18)],
        low=[(0, 0.06), (40, 0.05), (70, 0.035), (100, 0.03), (140, 0.025), (180, 0.02)],
        ramp=0.04, fall=3.0, lean=0.08, flow='back'),
}

STEP_V = 0.004
STEP_PSI = 1.5


def _table(tab, psi):
    """A (deg, value) table read at angle psi (the same both sides: |psi|)."""
    return np.interp(np.abs(psi), [q[0] for q in tab], [q[1] for q in tab])


# ---------------------------------------------------------------------------------------------- the solid
class Solid:
    """The haircut as a solid: the skull's surface (the head's own rings) from the crown down to the cut's edge, and
    the hair's outer surface (each skull point pushed out along the skull's normal by the hair's thickness there).
    grids [row, angle, xyz] in face heights; xyz = (x across, v down, z towards the face)."""

    def __init__(self, f, cut):
        self.f, self.cut = f, cut
        self.psi = psi = np.arange(-180, 180, STEP_PSI)
        v_top = f.v0 + 0.004
        edge = _table(cut['edge'], psi)
        self.vs = vs = np.arange(v_top, float(edge.max()) + 1e-9, STEP_V)
        X, Z = np.zeros((len(vs), len(psi))), np.zeros((len(vs), len(psi)))
        for i, v in enumerate(vs):
            X[i], Z[i] = f.ring(psi, v)
        V = np.broadcast_to(vs[:, None], X.shape)
        skull = np.stack([X, V, Z], -1)
        # the skull's outward normal: out from the head's upright axis (x = 0, z = z0), tipped up where the skull
        # rounds in towards its crown (its radius growing down the rows); a cross product of the rings goes to nothing
        # at the ears, where the rings' angle stands still (a split up the side of the hair)
        _, zf = f.ring(0.0, 0.3)
        _, zb = f.ring(180.0, 0.3)
        z0 = (float(zf) + float(zb)) / 2
        R = np.hypot(X, Z - z0)
        dR = np.gradient(R, STEP_V, axis=0)
        h = np.stack([X / np.maximum(R, 1e-6), np.zeros_like(X), (Z - z0) / np.maximum(R, 1e-6)], -1)
        n = h - dR[..., None] * np.array([0.0, 1.0, 0.0])
        n /= np.linalg.norm(n, axis=-1, keepdims=True)
        # the thickness: read by where the skull point is on the head, front to back (w: +1 the forehead, -1 the back
        # of the head), never by its angle alone (at the crown every angle meets, and an angle's own height stood up
        # as a spike); fuller over the top (s: 0 the crown, 1 the edge), lying close near the edge ('low')
        w = np.clip((Z - z0) / max(float(np.max(np.abs(Z - z0))), 1e-6), -1, 1)
        u = np.clip(X / max(float(np.max(np.abs(X))), 1e-6), -1, 1)
        top = np.interp(w, [q[0] for q in cut['top']], [q[1] for q in cut['top']])
        top = top * (1 + cut.get('lean', 0.0) * u)          # a sweep to one side (+: our right as he faces us)
        low = _table(cut['low'], psi)[None, :]
        s = np.clip((V - v_top) / np.maximum(edge[None, :] - v_top, 1e-6), 0, 1)
        t = low + (top - low) * (1 - s ** cut.get('fall', 2.0))
        d = edge[None, :] - V
        r = np.clip(d / cut['ramp'], 0, 1)
        t = t * (r * r * (3 - 2 * r))
        self.inside = d >= 0                                  # the skull under hair
        self.skull = skull + n * 0.004
        self.outer = skull + n * (t[..., None] + 0.004)
        self.t, self.edge = t, edge

    def points(self, layers=7):
        """Every point of the solid between the skull and the outer surface: (x, v, z)."""
        out = []
        for k in np.linspace(0.0, 1.0, layers):
            q = self.skull + (self.outer - self.skull) * k
            out.append(q[self.inside])
        return np.concatenate(out)


# ---------------------------------------------------------------------------------------------- on screen
# (bob3d's own helpers, copied so this file stands alone and a film can keep a frozen copy of it: rule 97)
def _splat(cam, f, x, z, v, box):
    """Screen pixels (in box) and depth of points (x, z, v) in frame f: the nearest per pixel."""
    X, Z = f.view(x, z)
    # the frame's own across and down on screen (DWP'd chat 7: a head tipped by its head acting, Rolled, is turned
    # on screen; read as an upright scale, the hair's depth landed off the drawn face and covered it, so a 3-degree
    # tip on her turned head showed the back of the bob)
    o, a, d = (np.array(cam.P(*q), float) for q in [(f.cx, f.top), (f.cx + TH.H, f.top), (f.cx, f.top + TH.H)])
    ex, ey = a - o, d - o
    sx = ex[0]
    gx = o[0] + X * ex[0] + v * ey[0]
    gy = o[1] + X * ex[1] + v * ey[1]
    x0, y0, w, h = box
    ix, iy = np.round(gx - x0).astype(int), np.round(gy - y0).astype(int)
    ok = (ix >= 0) & (ix < w) & (iy >= 0) & (iy < h)
    zb = np.full((h, w), -np.inf, np.float32)
    np.maximum.at(zb, (iy[ok], ix[ok]), Z[ok].astype(np.float32))
    return zb, sx


def _grow(zb, r):
    """Fill the gaps between splatted points (the nearest depth wins)."""
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    z = np.where(np.isfinite(zb), zb, -1e6).astype(np.float32)
    z = cv2.dilate(z, k)
    return np.where(z > -1e5, z, -np.inf)


def _outline_of(m, x0, y0, big_frac=0.03):
    cs, _ = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    big = max((cv2.contourArea(c) for c in cs), default=0)
    out = []
    for c in cs:
        if cv2.contourArea(c) < max(30, big_frac * big):
            continue
        c = c[:, 0, :].astype(float)
        k = max(2, len(c) // 90)
        c = np.array([c[np.arange(i - k, i + k + 1) % len(c)].mean(0) for i in range(len(c))])
        out.append([(x + x0, y + y0) for x, y in c])
    return out


def front_frame(f, L, prof, widths):
    """A TurnFace at 0 degrees laid exactly on the front head's frame (same middle, same top)."""
    tf = TH.TurnFace(f.cx, f.top + 72, 0.0, L, prof, widths)
    tf.cx, tf.top = f.cx, f.top
    return tf


def _box(img_size, cam, f):
    W, Hh = img_size
    c0 = cam.P(f.cx, f.top)
    sc = abs(cam.P(f.cx + TH.H, f.top)[0] - c0[0])
    x0, y0 = int(max(0, c0[0] - 1.2 * sc)), int(max(0, c0[1] - 0.9 * sc))
    x1, y1 = int(min(W, c0[0] + 1.2 * sc)), int(min(Hh, c0[1] + 1.4 * sc))
    if x1 - x0 < 2 or y1 - y0 < 2:
        return None, sc
    return (x0, y0, x1 - x0, y1 - y0), sc


def _screen(cam, f, P):
    """Points (x, v, z) to screen (sx, sy) and depth Z (larger = nearer), as bob3d._splat places them."""
    X, Z = f.view(P[..., 0], P[..., 2])
    o, a, d = (np.array(cam.P(*q), float) for q in [(f.cx, f.top), (f.cx + TH.H, f.top), (f.cx, f.top + TH.H)])
    ex, ey = a - o, d - o
    return o[0] + X * ex[0] + P[..., 1] * ey[0], o[1] + X * ex[1] + P[..., 1] * ey[1], Z


def seen_mask(img_size, cam, f, cut, head_poly):
    """The haircut's visible shape on screen: hair wherever it is nearer than the head or off the head.
    Returns (mask, x0, y0, solid, hairZ) in pixels of a box round the head, or None off the picture."""
    S = Solid(f, cut)
    box, sc = _box(img_size, cam, f)
    if box is None:
        return None
    x0, y0 = box[:2]
    pts = S.points()
    hz, _ = _splat(cam, f, pts[:, 0], pts[:, 2], pts[:, 1], box)
    r = max(1, int(round(sc * 0.006)))
    g = 3 * r                                             # the side-on rings bunch their points in depth and leave
    hz = _grow(hz, g)                                     # thin gaps across the screen (a split up the side, chat 2):
    hair = np.isfinite(hz).astype(np.uint8) * 255         # grown over them, then the outside taken back as far
    hair = cv2.erode(hair, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * g + 1, 2 * g + 1)))
    ps = np.arange(-180, 180, 0.75)
    HX, HZ, HV = [], [], []
    for v in np.arange(f.v0, f.v1 + 1e-9, STEP_V):
        x, z = f.ring(ps, v)
        HX.append(x), HZ.append(z), HV.append(np.full(len(ps), v))
    headz, _ = _splat(cam, f, np.concatenate(HX), np.concatenate(HZ), np.concatenate(HV), box)
    near = _grow(headz, r + 1)                          # the head's depth: its gaps filled, but its own depths
    headz = np.where(np.isfinite(near), near, _grow(headz, max(3, 4 * r)))   # never spread (a wide spread stood
    #                                                     the head's nearest line up through thin side hair: a split)
    hm = np.zeros((box[3], box[2]), np.uint8)
    q = np.array([cam.P(*pt) for pt in head_poly], float) - (x0, y0)
    cv2.fillPoly(hm, [np.round(q).astype(np.int32)], 255)
    behind = (hm > 0) & ~(hz > headz)
    m = ((hair > 0) & ~behind).astype(np.uint8) * 255
    o = max(1, int(round(sc * 0.008)))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * o + 1, 2 * o + 1)))
    return m, x0, y0, S, hz


# ---------------------------------------------------------------------------------------------- strands
def _strand_paths(S):
    """Strands on the outer surface as 3D paths, combed back ('back' flow): over the top, each strand in one upright
    plane across the head (front hairline, up over the crown, down the back); on the sides, rows from the temple's
    edge back round the head to the back."""
    O, ins, psi = S.outer, S.inside, S.psi
    paths = []
    front = np.abs(psi) < 90
    for xs in np.linspace(-0.27, 0.27, 9):
        fr, bk = [], []
        for i in range(len(S.vs)):
            for half, acc in ((front, fr), (~front, bk)):
                j = np.nonzero(half & ins[i])[0]
                if len(j) < 2:
                    continue
                x = O[i, j, 0]
                o = np.argsort(x)
                xx, jj = x[o], j[o]
                if not (xx[0] <= xs <= xx[-1]):
                    continue
                k = int(np.searchsorted(xx, xs))
                k = min(max(k, 1), len(xx) - 1)
                a, b = O[i, jj[k - 1]], O[i, jj[k]]
                w = (xs - xx[k - 1]) / max(xx[k] - xx[k - 1], 1e-9)
                if abs(psi[jj[k]] - psi[jj[k - 1]]) > 4 * STEP_PSI:   # not neighbours round the ring
                    continue
                acc.append(a + (b - a) * w)
        if fr and bk:
            paths.append(np.array(fr[::-1] + bk))
    for vrow in np.linspace(-0.12, 0.26, 6):              # the sides: combed back over the ears, sweeping down behind
        i = int(np.argmin(np.abs(S.vs - vrow)))
        for sgn in (-1, 1):
            j0 = np.nonzero(ins[i] & (np.sign(psi) == sgn) & (np.abs(psi) > 30))[0]
            if not len(j0):
                continue
            j0 = j0[np.argsort(np.abs(psi[j0]))]
            run = []
            for j in j0:
                drop = max(0.0, (abs(psi[j]) - 100) / 75) ** 2 * 0.25   # behind the ear the rows fall to the nape
                ii = min(len(S.vs) - 1, i + int(drop / STEP_V))
                if not ins[ii, j]:
                    break
                run.append(O[ii, j])
            if len(run) > 4:
                paths.append(np.array(run))
    return paths


def _strands(img, base, f, S, hz, fill, x0, y0, hc):
    from PIL import Image, ImageDraw
    cam = base.cam
    layer = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    dark = tuple(int(c * 0.74) for c in hc) + (255,)
    light = tuple(min(255, int(c + (255 - c) * 0.55)) for c in hc) + (255,)
    tol = 0.03
    for n, P in enumerate(_strand_paths(S)):
        sx, sy, Z = _screen(cam, f, P)
        seg, run = [], []
        for a, b, z in zip(sx, sy, Z):
            ix, iy = int(round(a - x0)), int(round(b - y0))
            ok = 0 <= iy < hz.shape[0] and 0 <= ix < hz.shape[1] and z >= hz[iy, ix] - tol
            if ok:
                run.append((float(a), float(b)))
            elif len(run) > 1:
                seg.append(run)
                run = []
            else:
                run = []
        if len(run) > 1:
            seg.append(run)
        for run in seg:
            if len(run) < 10:
                continue
            run = run[::3] + run[-1:]
            d.line(run, fill=light if n % 3 == 1 else dark, width=base.w(1.3))
    keep = cv2.erode(np.asarray(fill), np.ones((9, 9), np.uint8))
    a = np.asarray(layer)[:, :, 3].astype(np.uint16) * keep // 255
    layer.putalpha(Image.fromarray(a.astype(np.uint8)))
    img.alpha_composite(layer)


# ---------------------------------------------------------------------------------------------- draw
def draw(img, p, f, cut, hc, head_poly, lw=2.4, strands=True):
    """The solid haircut on the head (drawn after the face and ears): one filled shape inked round once, strands
    inside it. cut: a CUTS name or a cut dict."""
    from PIL import Image, ImageDraw
    cut = CUTS[cut] if isinstance(cut, str) else cut
    base = p.pen if hasattr(p, 'pen') else p
    got = seen_mask(img.size, base.cam, f, cut, head_poly)
    if got is None:
        return None
    m, x0, y0, S, hz = got
    loops = _outline_of(m, x0, y0)
    if not loops:
        return None
    fill = Image.new('L', img.size, 0)
    dr = ImageDraw.Draw(fill)
    for q in loops:
        dr.polygon(q, fill=255)
    img.paste(Image.new('RGBA', img.size, tuple(hc) + (255,)), (0, 0), fill)
    if strands:
        _strands(img, base, f, S, hz, fill, x0, y0, tuple(hc))
    dd = ImageDraw.Draw(img)
    for q in loops:
        dd.line(q + q[:1], fill=INK, width=base.w(lw), joint='curve')
    return np.asarray(fill) > 0


# ---------------------------------------------------------------------------------------------- the check
CHECK_YAWS = (0, 45, 90, 135, 180)
DEBUG = False


def _hair_px(a, hc):
    return (np.abs(a - hc).sum(2) < 24) | (np.abs(a - (hc * 0.74).astype(int)).sum(2) < 24)   # (the light strands
    #                                                    are left out: near white, they read as the paper; closed over)


def measure(sp, yaws=CHECK_YAWS):
    """Each view's hair read off the drawn pixels: {yaw: dict(top, low, ink, bits)} in face heights from the hair's
    top: its top over the eyes (the glasses' line), its lowest row, ink inside it, separate pieces of hair."""
    import bob3d
    hc = np.array(sp['hair_c'])
    out = {}
    for yaw, a in bob3d._tiles(sp, yaws):   # (the drawing harness only: the person at each turn, big)
        hair = _hair_px(a, hc)
        ink = np.abs(a - np.array(INK)).sum(2) < 60
        hc_ = cv2.morphologyEx(hair.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
        n, lab, st, _ = cv2.connectedComponentsWithStats(hc_, 8)
        if n < 2:
            out[yaw] = None
            continue
        areas = st[1:, cv2.CC_STAT_AREA]
        big = 1 + int(np.argmax(areas))
        bits = int((areas > 0.04 * areas.max()).sum())
        hm = (lab == big).astype(np.uint8) * 255
        cs, _ = cv2.findContours(hm, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        solid = np.zeros_like(hm)
        cv2.drawContours(solid, cs, -1, 255, -1)
        ys, xs = np.nonzero(solid)
        sk = np.abs(a - np.array(sp['skin'])).sum(2) < 24
        sy = np.nonzero(sk.any(1))[0]
        unit = (sy.max() - ys.min()) / 1.5                # crown of hair to the chin's bottom ~ 1.5 face heights
        inner = cv2.erode(solid, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) > 0
        out[yaw] = dict(top=float(ys.min()), low=(ys.max() - ys.min()) / unit, ink=int((inner & ink).sum()),
                        bits=bits, width=(xs.max() - xs.min()) / unit, unit=unit)
        if DEBUG:
            print(yaw, out[yaw])
    return out


def faults(sp, yaws=CHECK_YAWS):
    """Rule 97's check: one haircut seen from every side. Faults: ink lines inside the hair (pieces meeting); the hair
    in more than one piece; the hair's top higher or lower than the front's (the same crown from every side, the
    head's own top: read against the chin); the hair as wide as a shelf (wider than 1.25 face heights from any side).
    [] = fine."""
    got = measure(sp, yaws)
    out = []
    f0 = got.get(0)
    for yaw, g in got.items():
        if g is None:
            out.append(f'{yaw} degrees: no hair found')
            continue
        if g['ink'] > 30:
            out.append(f"{yaw} degrees: lines inside the hair ({g['ink']} px of ink): one shape has one outline")
        if g['bits'] > 1:
            out.append(f"{yaw} degrees: the hair in {g['bits']} pieces")
        if g['width'] > 1.25:
            out.append(f"{yaw} degrees: the hair {g['width']:.2f} face heights wide (a shelf)")
        if f0 and yaw != 0 and abs(g['top'] - f0['top']) > 0.04 * f0['unit']:
            out.append(f"{yaw} degrees: the hair's top {(f0['top'] - g['top']) / f0['unit']:+.2f} face heights from "
                       f"the front's")
    return out


# films whose people were drawn before rule 97 (3 Dec): they keep their hair as it was passed
BEFORE_SOLID_HAIR = ('blessed', 'brexit-is-done', 'disgraced', 'dwpd', 'facetool', 'grand-theft-autism', 'milburn',
                     'patriots5', 'protest-tiers')


def flat_hair(film, people_=None):
    """Rule 97's guard (Sam, 3 Dec, on Jensen's cast v1: "you are clearly using the wrong tool for the hair"): the
    people in a film after rule 97 whose hair is still drawn with flat pieces per view (no solid cut). Bald heads
    have nothing to cut; a people-kit bob drawn solid (bob3d) counts. [] = every haircut is one solid shape."""
    import people as PE
    if film in BEFORE_SOLID_HAIR:
        return []
    out = []
    for who, sp in (people_ or PE.install(dict(PE.load(film)))).items():
        kh, fc = sp.get('kit_house'), sp.get('kit_face') or {}
        if kh:
            if kh.get('hair') != 'bald' and not kh.get('cut'):
                out.append(f"{who}: hair '{kh.get('hair')}' drawn as flat pieces per view (give it a solid cut)")
        elif fc.get('hair') not in (None, 'bald', 'none') and not (fc.get('hair') == 'bob' and fc.get('hair_solid')):
            out.append(f"{who}: hair '{fc.get('hair')}' drawn as flat pieces per view (give it a solid cut)")
    return out


# ---------------------------------------------------------------------------------------------- sheet
def sheet(out, film='huang', who='huang', yaws=CHECK_YAWS):
    """For Sam: the head close up at each turn and the full figure at the same turns (bob3d's sheet). The close-ups'
    tiles get paper added above them first: a tall haircut's crop ran past the tile's top (black bars, chat 2)."""
    import bob3d
    tiles = bob3d._tiles

    def padded(sp, yaws=CHECK_YAWS, k=2.2):
        return [(y, np.concatenate([np.full((400,) + a.shape[1:], (232, 228, 222), a.dtype), a])) for y, a in
                tiles(sp, yaws, k)]
    bob3d._tiles = padded
    try:
        return bob3d.sheet(out, film, who, yaws)
    finally:
        bob3d._tiles = tiles
