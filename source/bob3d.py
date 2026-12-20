#!/usr/bin/env python3
"""MAP  The solid bob (DWP'd's work coach, Sam's "1 Y", 2 Dec 2026): a straight chin-length bob with a full fringe,
built ONCE as a 3D haircut round the kit head, and every view (front included) cut from it with one outline.

Why: Sam on the turned bob, "This angle is incorrect" and then "No, it's terrible. Doesn't match at all. Looks
weird." The turned haircut was put together per view from separate flat pieces (turnhead.hair's top, people_famous.
_turned_long's hanging part, a far-side strip), each placed by eye, so the front and the turned views disagreed
(fringe, both side curtains, length, inner lines where the pieces overlapped). Now there is one shape:

  * the head is turnhead's own rings (TurnFace.ring), the hair a solid shell round them, so it turns with the head;
  * its sizes are read off the people kit's FRONT bob (people_parts._hair_mass and _hair_front): the outer half
    width row by row, the fringe line, the temples, the ends at the jaw; so at 0 degrees it IS the front bob;
  * below the temples the hair hangs straight down (each ring is the widest of the head's rings above it), so it
    never follows the jaw in; its front edge is a straight drop in front of the ear (Sam's photos in
    notes/learn/bob-3d/refs: front and side);
  * drawn: every point of the solid is put on screen with its depth; the hair is seen wherever it is nearer than the
    head (or off the head), and that one shape is filled and inked round once. No inner lines can exist.

    draw(img, p, f, L, hc, head_poly)   the bob in frame f (a TurnFace; the front uses front_frame), after the face
    front_frame(f, sp, L)               a TurnFace at 0 degrees laid exactly on the front head's frame
    seen_mask(...)                      the hair's visible shape on screen (draw and the check use it)
    faults(sp)                          the check: each turned view against the front (bob_faults; kittest solid_bob)
    sheet(out)                          close-ups at 0, 45, 90, 135, 180 and the full figures (for Sam)

Map: the front's numbers 40 | the solid 95 | on screen 170 | draw 230 | the check 290 | sheet 370
"""
import math

import numpy as np
import cv2

import turnhead as TH
from ink import INK, curve

# ---------------------------------------------------------------------------------------------- the front's numbers
V_TOP = -0.5          # the top of the hair (the front mass's top)
V_HANG = 0.16         # below this the hair hangs straight down (the temples)
V_DOME = -0.36        # above this row the hair is a dome on the skull's top (the first full ring's shape)
Z_SWEEP = ((0.1, 0.36), (0.6, 0.17))   # the curtain's front edge (row, depth ahead of the ear): swept back, then straight
STEP_V = 0.004


def front_mass(L):
    """The people kit's front bob mass (people_parts._hair_mass), design units, smoothed as it is drawn."""
    e = L['fw'] * 0.5
    pts = [(-e - 0.05, 0.92), (-e - 0.1, 0.5), (-e - 0.08, 0.05), (-e + 0.02, -0.33), (0.0, -0.5), (e - 0.02, -0.33),
           (e + 0.08, 0.05), (e + 0.1, 0.5), (e + 0.05, 0.92), (e - 0.06, 0.88), (-e + 0.06, 0.88)]
    return curve(pts, 3)


def front_cap(L):
    """The front's fringe piece (people_parts._hair_front, bob), smoothed as it is drawn."""
    e, c = L['fw'] * 0.5, L['fhw'] * 0.5
    cap = [(-e - 0.02, 0.36), (-e - 0.03, 0.02), (-e + 0.04, -0.24), (-0.24, -0.4), (0.0, -0.45), (0.24, -0.4),
           (e - 0.04, -0.24), (e + 0.03, 0.02), (e + 0.02, 0.36), (e - 0.03, 0.34), (c - 0.02, 0.1),
           (c * 0.6, L['brow_y'] - 0.07), (-c * 0.6, L['brow_y'] - 0.07), (-c + 0.02, 0.1), (-e + 0.03, 0.34)]
    return curve(cap, 2)


def _uv_raster(poly, k=400.0, pad=1.0):
    """A design-units polygon as a mask (k pixels a face height); returns (mask, to_px)."""
    q = np.array(poly, float)
    to = lambda u, v: (np.round((np.asarray(u) + pad) * k).astype(int), np.round((np.asarray(v) + pad) * k).astype(int))   # noqa: E731
    m = np.zeros((int(3.2 * k), int(2 * pad * k)), np.uint8)
    x, y = to(q[:, 0], q[:, 1])
    cv2.fillPoly(m, [np.stack([x, y], 1).astype(np.int32)], 255)
    return m, to


def outer_widths(L):
    """The front mass's half width at each row [(v, w)] (its widest |u|)."""
    m, to = _uv_raster(front_mass(L))
    out = []
    for v in np.arange(V_TOP, 0.93, 0.01):
        _, y = to(0.0, v)
        xs = np.nonzero(m[min(max(int(y), 0), m.shape[0] - 1)])[0]
        if len(xs):
            out.append((float(v), float((xs.max() - xs.min()) / 2 / 400.0)))
    return out


def opening(L, face_uv):
    """The face's opening seen from the front, design units: inside the face's outline and not under the fringe piece.
    Returns a function (u, v) -> True where a front-half hair point is cut away."""
    k = 400.0
    face, to = _uv_raster(face_uv, k)
    cap, _ = _uv_raster(front_cap(L), k)
    hole = (face > 0) & (cap == 0)

    def cut(u, v):
        x, y = to(u, v)
        ok = (x >= 0) & (x < hole.shape[1]) & (y >= 0) & (y < hole.shape[0])
        r = np.zeros(np.shape(u), bool)
        r[ok] = hole[y[ok], x[ok]]
        return r
    return cut


# ---------------------------------------------------------------------------------------------- the solid
def _polar(f, v, z0, th):
    """The head's ring at row v as radius per angle th (degrees round the axis x = 0, z = z0; 0 = the face)."""
    ps = np.linspace(-180, 180, 721)
    x, z = f.ring(ps, v)
    a = np.degrees(np.arctan2(x, z - z0))
    r = np.hypot(x, z - z0)
    o = np.argsort(a)
    a, r = a[o], r[o]
    return np.interp(th, np.concatenate([a - 360, a, a + 360]), np.concatenate([r, r, r]))


class Solid:
    """The bob as rings of radius round one upright axis: inner (on the skull) and outer (the hair's surface), per
    row v and angle th, with the front cut away where the face shows (the fringe line, the temples, the curtains'
    straight front edge). Built per frame (the head's rings differ a little between the three-quarter and the side)."""

    def __init__(self, f, L, face_uv, th_step=0.75):
        self.f, self.L = f, L
        _, zf = f.ring(0.0, 0.3)
        _, zb = f.ring(180.0, 0.3)
        self.z0 = z0 = (float(zf) + float(zb)) / 2
        th = np.arange(-180, 180, th_step)
        self.th = th
        v_head = max(f.v0 + 0.005, -0.42)
        self.vs = vs = np.arange(V_TOP, 0.92 + 1e-9, STEP_V)
        wid = outer_widths(L)
        W = np.interp(vs, [q[0] for q in wid], [q[1] for q in wid])
        rin = np.zeros((len(vs), len(th)))
        hang = None
        top_shape = _polar(f, -0.3, z0, th)
        top_shape = top_shape / top_shape[np.argmin(np.abs(th - 90))]
        for i, v in enumerate(vs):
            if v < v_head:
                rin[i] = 0.0
                continue
            r = _polar(f, min(v, f.v1), z0, th)
            if v >= V_HANG:
                hang = r if hang is None else np.maximum(hang, r)
                r = hang
            rin[i] = r
        # outer: the skull's ring pushed out (in proportion) so the front sees exactly the mass's half width W; a
        # thinner layer over the brow (the fringe lies on the forehead); above the skull the first full ring's shape
        rout = np.zeros_like(rin)
        s, c = np.sin(np.radians(th)), np.cos(np.radians(th))
        thick_k = 0.25 + 0.75 * np.clip(np.abs(s) / math.sin(math.radians(60)), 0, 1)
        shape, top_rows = None, []
        for i, v in enumerate(vs):
            if v < V_DOME:
                top_rows.append(i)
                continue
            k = W[i] / max(np.max(np.abs(rin[i] * s)), 1e-6)
            for _ in range(4):
                ro = rin[i] * (1 + (k - 1) * thick_k)
                k *= W[i] / max(np.max(np.abs(ro * s)), 1e-6)
            rout[i] = rin[i] * (1 + max(k - 1, 0.03) * thick_k)
            if shape is None:
                shape = rout[i] / np.max(np.abs(rout[i] * s))
        for i in top_rows:
            rout[i] = np.maximum(W[i] * shape, rin[i] + 0.01)
            rin[i] = 0.0
        self.rin, self.rout = rin + 0.004, rout
        cut = opening(L, face_uv)
        # the curtains' front edge: from the fringe's corner it sweeps back down the temple to a straight drop in
        # front of the ear (Sam's side photo: the ear covered, the eye and cheekbone clear)
        (v0, z0_), (v1, z1_) = Z_SWEEP

        def z_edge(v):                                   # eased both ends: no corner where the sweep meets the drop
            t = np.clip((np.asarray(v) - v0) / (v1 - v0), 0, 1)
            return z1_ + (z0_ - z1_) * (1 - t * t * (3 - 2 * t))
        self.z_edge = z_edge
        self.cut = cut
        c, fb = L['fhw'] * 0.5, L['brow_y'] - 0.07 + 0.012
        self.fringe_low = lambda u: np.interp(u, [0.0, c * 0.6, c - 0.02, c + 0.04], [fb, fb, 0.1, Z_SWEEP[0][0]])

    def gone(self, x, z, v):
        """Cut away (the face's opening): on the front half, where the front sees the face, or ahead of the curtains'
        front edge below the fringe's line (never through the fringe)."""
        x, z, v = np.asarray(x), np.asarray(z), np.asarray(v)
        front = z > 0
        return front & (self.cut(x, v) | (v > self.fringe_low(np.abs(x))) & (z > self.z_edge(v)))

    def points(self, layers=6):
        """Every point of the solid: (x, z, v, layer t 0 inner .. 1 outer, th)."""
        out = []
        s, c = np.sin(np.radians(self.th)), np.cos(np.radians(self.th))
        for t in np.linspace(0.0, 1.0, layers):
            r = self.rin + (self.rout - self.rin) * t
            x, z = r * s, r * c + self.z0
            V = np.broadcast_to(self.vs[:, None], r.shape)
            end = 0.88 + 0.04 * t                               # the ends: level at the jaw, tucked under a little
            keep = V <= end
            keep &= ~self.gone(x, z, V)
            T = np.broadcast_to(self.th[None, :], r.shape)
            out.append(np.stack([x[keep], z[keep], V[keep], np.full(keep.sum(), t), T[keep]], 1))
        return np.concatenate(out)


# ---------------------------------------------------------------------------------------------- on screen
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


def seen_mask(img_size, cam, f, L, head_poly, face_uv):
    """The bob's visible shape on screen: hair wherever it is nearer than the head or off the head.
    Returns (mask, x0, y0, solid, hairZ) in pixels of a box round the head."""
    S = Solid(f, L, face_uv)
    pts = S.points()
    W, Hh = img_size
    c0 = cam.P(f.cx, f.top)
    sc = abs(cam.P(f.cx + TH.H, f.top)[0] - c0[0])          # a mirrored camera turns the scale's sign round
    x0, y0 = int(max(0, c0[0] - 1.1 * sc)), int(max(0, c0[1] - 0.7 * sc))
    x1, y1 = int(min(W, c0[0] + 1.1 * sc)), int(min(Hh, c0[1] + 1.4 * sc))
    if x1 - x0 < 2 or y1 - y0 < 2:                             # the head is off the picture: nothing to draw
        return None
    box = (x0, y0, x1 - x0, y1 - y0)
    hz, _ = _splat(cam, f, pts[:, 0], pts[:, 1], pts[:, 2], box)
    r = max(1, int(round(sc * 0.006)))
    hz = _grow(hz, r)
    hair = np.isfinite(hz).astype(np.uint8) * 255
    hair = cv2.erode(hair, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1)))
    # the head: its drawn outline (so the hair meets the drawn face exactly) and its depth from the same rings
    hv = np.arange(f.v0, f.v1 + 1e-9, STEP_V)
    ps = np.arange(-180, 180, 0.75)
    HX, HZ, HV = [], [], []
    for v in hv:
        x, z = f.ring(ps, v)
        HX.append(x), HZ.append(z), HV.append(np.full(len(ps), v))
    headz, _ = _splat(cam, f, np.concatenate(HX), np.concatenate(HZ), np.concatenate(HV), box)
    headz = _grow(headz, max(3, 4 * r))
    hm = np.zeros((box[3], box[2]), np.uint8)
    q = np.array([cam.P(*pt) for pt in head_poly], float) - (x0, y0)
    cv2.fillPoly(hm, [np.round(q).astype(np.int32)], 255)
    behind = (hm > 0) & ~(hz > headz)
    seen = (hair > 0) & ~behind
    m = seen.astype(np.uint8) * 255
    o = max(1, int(round(sc * 0.008)))                  # no crumbs or hairline slivers
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * o + 1, 2 * o + 1)))
    m = _fill_gaps(m)
    return m, x0, y0, S, hz


GAP_SHARE = 0.08      # a hole inside the hair smaller than this share of its area is filled


def _fill_gaps(m):
    """No small holes inside the bob (DWP'd animatic 3, 47.5-48.0 s: her head tipped 30 in for the take, the skull's
    depth beat the hair's at the crown and punched a hole, inked round as a stray patch on top of her hair). The
    face's opening is never a hole (it runs out of the hair's bottom edge), so any small closed gap is a fault."""
    cs, hier = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    if hier is None:
        return m
    area = sum(cv2.contourArea(c) for c, h in zip(cs, hier[0]) if h[3] < 0) or 1.0
    holes = [c for c, h in zip(cs, hier[0]) if h[3] >= 0 and cv2.contourArea(c) < GAP_SHARE * area]
    if holes:
        m = m.copy()
        cv2.drawContours(m, holes, -1, 255, -1)
    return m


# ---------------------------------------------------------------------------------------------- draw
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


def draw(img, p, f, L, hc, head_poly, face_uv, lw=2.4, strands=True):
    """The solid bob on the head (drawn after the face): one filled shape inked round once, strands inside it."""
    from PIL import Image, ImageDraw
    base = p.pen if hasattr(p, 'pen') else p
    cam = base.cam
    got = seen_mask(img.size, cam, f, L, head_poly, face_uv)
    if got is None:
        return None
    m, x0, y0, S, hz = got
    loops = _outline_of(m, x0, y0)
    if not loops:
        return None
    fill = Image.new('L', img.size, 0)
    d = ImageDraw.Draw(fill)
    for q in loops:                                     # holes (none expected) are filled too: one shape
        d.polygon(q, fill=255)
    layer = Image.new('RGBA', img.size, tuple(hc) + (255,))
    img.paste(layer, (0, 0), fill)
    if strands:
        _strands(img, base, f, S, hz, fill, x0, y0, hc)
    dd = ImageDraw.Draw(img)
    for q in loops:
        dd.line(q + q[:1], fill=INK, width=base.w(lw), joint='curve')
    full = np.asarray(fill) > 0
    return full


def _strands(img, base, f, S, hz, fill, x0, y0, hc):
    """Strands down the hair's outer surface (from the crown to the ends or the fringe line), drawn only where that
    surface is the one we see, so they turn with the hair."""
    from PIL import Image, ImageDraw
    cam = base.cam
    layer = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    col = tuple(int(c * 0.72) for c in hc) + (255,)
    rng = np.random.default_rng(7)
    s_all, c_all = np.sin(np.radians(S.th)), np.cos(np.radians(S.th))
    c0 = cam.P(f.cx, f.top)
    sc = cam.P(f.cx + TH.H, f.top)[0] - c0[0]              # across (its sign turns round when mirrored)
    sv = cam.P(f.cx, f.top + TH.H)[1] - c0[1]              # down
    tol = 0.03
    for th0 in np.arange(-180, 180, 14.0) + rng.uniform(-5, 5, 26):
        j = int(np.argmin(np.abs(((S.th - th0) + 180) % 360 - 180)))
        v_a = rng.uniform(-0.46, -0.2)
        v_b = v_a + rng.uniform(0.35, 1.2)
        seg, run = [], []
        for i, v in enumerate(S.vs):
            if v < v_a:
                continue
            if v > v_b:
                break
            r = S.rout[i, j] - 0.002
            x, z = r * s_all[j], r * c_all[j] + S.z0
            if S.gone(np.array([x]), np.array([z]), np.array([v]))[0] or v > 0.91:
                break
            X, Z = f.view(x, z)
            sx, sy = c0[0] + X * sc, c0[1] + v * sv
            ix, iy = int(round(sx - x0)), int(round(sy - y0))
            ok = 0 <= iy < hz.shape[0] and 0 <= ix < hz.shape[1] and Z >= hz[iy, ix] - tol
            if ok:
                run.append((sx, sy))
            elif len(run) > 1:
                seg.append(run)
                run = []
            else:
                run = []
        if len(run) > 1:
            seg.append(run)
        for run in seg:
            if len(run) < 12:                          # a crumb, not a strand
                continue
            run = run[::3] + run[-1:]
            if len(run) > 1:
                d.line(run, fill=col, width=base.w(1.3))
    keep = cv2.erode(np.asarray(fill), np.ones((9, 9), np.uint8))   # clear of the ink: no crumbs at the edge
    a = np.asarray(layer)[:, :, 3].astype(np.uint16) * keep // 255
    layer.putalpha(Image.fromarray(a.astype(np.uint8)))
    img.alpha_composite(layer)


def front_frame(f, L, prof, widths):
    """A TurnFace at 0 degrees laid exactly on the front head's frame (same middle, same top)."""
    tf = TH.TurnFace(f.cx, f.top + 72, 0.0, L, prof, widths)
    tf.cx, tf.top = f.cx, f.top
    return tf


# ---------------------------------------------------------------------------------------------- the check
CHECK_YAWS = (0, 45, 90, 135, 180)
DEBUG = False
TOL = 0.025            # face heights: how far a turned view's fringe line or ends may sit from the front's


def _tiles(sp, yaws=CHECK_YAWS, k=2.2):
    """The person's head at each turn, big, as drawn (PNG pixels, never a JPEG): [(yaw, RGB array, px a face height)]."""
    import people_parts as PP
    from PIL import Image
    from satire_style import install_circle_hands
    B, V = PP.B, PP.V
    install_circle_hands(B)
    B.SS = 1
    cam = B.Cam(1.0, 540, 960)
    s = k * sp['height'] / 1.75
    out = []
    for yaw in yaws:
        t = Image.new('RGBA', (1080, 1920), (232, 228, 222, 255))
        V.person(t, cam, 540, 1500 - 928 * s * 0.25, s, dict(sp), 0.0, yaw)
        out.append((yaw, np.asarray(t.convert('RGB')).astype(int)))
    return out


def faults(sp, yaws=CHECK_YAWS):
    """The solid-bob check (Sam, 2 Dec: "This angle is incorrect", "Doesn't match at all"): each turned view against
    the front, read off the drawn pixels. Faults: the fringe line higher or lower than the front's; the hair missing
    on either side of the face while that side is seen (three-quarter: both; side: behind the cheek); the ends not at
    the front's jaw-length; ink lines or skin inside the hair (the old pieces' joins). [] = fine."""
    hc, skin = np.array(sp['hair_c']), np.array(sp['skin'])
    tiles = _tiles(sp, yaws)
    got, out = {}, []
    for yaw, a in tiles:
        hair = (np.abs(a - hc).sum(2) < 24) | (np.abs(a - (hc * 0.72).astype(int)).sum(2) < 24)
        sk = np.abs(a - skin).sum(2) < 24
        ink = np.abs(a - np.array(INK)).sum(2) < 60
        hair = cv2.morphologyEx(hair.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)) > 0   # across a line
        n, lab, st, _ = cv2.connectedComponentsWithStats(hair.astype(np.uint8), 8)
        if n < 2:
            out.append(f'{yaw} degrees: no hair found')
            continue
        big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
        hm = (lab == big).astype(np.uint8) * 255
        cs, _ = cv2.findContours(hm, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        solid = np.zeros_like(hm)
        cv2.drawContours(solid, cs, -1, 255, -1)            # the hair's outer shape, holes filled
        ys, xs = np.nonzero(solid)
        top, bot = ys.min(), ys.max()
        unit = (bot - top) / 1.42                           # the bob is 1.42 face heights from its top to its ends
        inner = cv2.erode(solid, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) > 0
        # ink or skin inside the hair: a line where pieces meet, a gap
        lines = int((inner & ink).sum())
        bare = int((inner & sk).sum())
        # the fringe line: the top of the face's skin under the hair (its highest rows, a few px allowed for crumbs)
        fr = None
        face = sk | (np.abs(a - np.array(sp.get('brow_c', skin))).sum(2) < 24)   # the brows sit right under it
        box = face[top:int(top + 1.1 * unit), xs.min():xs.max()]
        rows = np.nonzero(box.sum(1) >= 3)[0]
        if len(rows) and yaw < 120:
            fr = float(rows[0]) / unit
        got[yaw] = dict(fr=fr, bot=(bot - top) / unit, lines=lines, bare=bare)
        if DEBUG:
            print(yaw, got[yaw])
        if lines > 30:
            out.append(f'{yaw} degrees: lines inside the hair ({lines} px of ink): one shape must have one outline')
        if bare > 30:
            out.append(f'{yaw} degrees: skin showing inside the hair ({bare} px)')
        # hair on both sides of the face, from the eyes to the jaw, while that side is seen
        if yaw < 120:
            y0, y1 = int(top + 0.75 * unit), int(top + 1.25 * unit)
            miss = {'near': 0, 'far': 0}
            for y in range(y0, y1, 4):
                c = np.nonzero(sk[y])[0]
                h = np.nonzero(solid[y])[0]
                if not len(c):
                    continue
                if not len(h) or h.min() > c.min() - 2:
                    miss['near'] += 1
                if yaw < 60 and (not len(h) or h.max() < c.max() + 2):
                    miss['far'] += 1
            for side, k in miss.items():
                if k > 2:
                    out.append(f'{yaw} degrees: no hair beside the {side} side of the face on {k} rows '
                               f'(the front shows the bob hanging both sides)')
    f0 = got.get(0)
    if f0:
        for yaw, g in got.items():
            if yaw == 0:
                continue
            if g['fr'] is not None and f0['fr'] is not None and abs(g['fr'] - f0['fr']) > TOL:
                out.append(f"{yaw} degrees: the fringe line at {g['fr']:.2f} of the hair's height, the front's at "
                           f"{f0['fr']:.2f}")
            if abs(g['bot'] - f0['bot']) > TOL:
                out.append(f"{yaw} degrees: the ends at {g['bot']:.2f}, the front's at {f0['bot']:.2f} (not the same "
                           f"length)")
    return out


def front_match(sp):
    """The solid bob at 0 degrees against the people kit's own front bob (drawn the old way): the share of the hair's
    shape that differs (0 = exactly the front). Sam liked the front; it must not change."""
    a = sp['kit_face'].get('hair_flat')          # the kit's front bob drawn flat (this measure's reference only)
    shapes = []
    hc = np.array(sp['hair_c'])
    for on in (False, True):
        sp['kit_face']['hair_flat'] = not on
        img = _tiles(sp, (0,))[0][1]
        h = (np.abs(img - hc).sum(2) < 24) | (np.abs(img - (hc * 0.72).astype(int)).sum(2) < 24) | \
            (np.abs(img - np.array(INK)).sum(2) < 60)
        sk = np.abs(img - np.array(sp['skin'])).sum(2) < 24
        shapes.append((h, sk))
    sp['kit_face']['hair_flat'] = a
    (h0, s0), (h1, s1) = shapes
    m0 = cv2.morphologyEx((h0 | s0).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)) > 0
    m1 = cv2.morphologyEx((h1 | s1).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)) > 0
    hair0 = m0 & ~s0
    hair1 = m1 & ~s1
    hair0 = cv2.erode(hair0.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    hair1 = cv2.erode(hair1.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
    diff = (hair0 ^ hair1).sum()
    return float(diff) / max(1, hair0.sum())


# ---------------------------------------------------------------------------------------------- sheet
def sheet(out, film='dwpd', who='coach', yaws=CHECK_YAWS):
    """For Sam: the head close up at each turn (top row) and the full figure at the same turns (bottom row)."""
    import people as PE
    import people_parts as PP
    from PIL import Image, ImageDraw, ImageFont
    import os
    sp = PE.install(dict(PE.load(film)))[who]
    hc = np.array(sp['hair_c'])
    close = []
    for yaw, a in _tiles(sp, yaws, k=2.6):
        m = np.abs(a - hc).sum(2) < 30
        ys, xs = np.nonzero(m)
        cx, cy = (xs.min() + xs.max()) // 2, (ys.min() + ys.max()) // 2 + 60
        tile = Image.fromarray(a.astype(np.uint8))
        r = int(max(xs.max() - xs.min(), ys.max() - ys.min()) * 0.62)
        close.append(tile.crop((cx - r, cy - int(r * 760 / 660), cx + r, cy + int(r * 760 / 660))).resize((660, 760)))
    B, V = PP.B, PP.V
    cam = B.Cam(1.0, 540, 960)
    s = 0.75 * sp['height'] / 1.75
    full = []
    for yaw in yaws:
        t = Image.new('RGBA', (1080, 1920), (232, 228, 222, 255))
        V.person(t, cam, 540, 960 - 928 * s * 0.2, s, dict(sp), 0.0, yaw)
        a = np.asarray(t.convert('RGB')).astype(int)
        ys, xs = np.nonzero(np.abs(a - np.array([232, 228, 222])).sum(2) > 12)
        cy, h = (ys.min() + ys.max()) // 2, ys.max() - ys.min() + 60
        w = h * 660 // 1240
        tile = t.convert('RGB').crop((540 - w // 2, cy - h // 2, 540 + w // 2, cy + h // 2))
        full.append(tile.resize((660, 1240)))
    W, gap = 660, 12
    img = Image.new('RGB', (len(yaws) * (W + gap) + gap, 70 + 760 + gap + 1240 + gap), (255, 255, 255))
    d = ImageDraw.Draw(img)
    font = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'DejaVuSans-Bold.ttf'), 34)
    names = {0: 'front', 45: 'three-quarter', 90: 'side', 135: 'back three-quarter', 180: 'back'}
    for i, yaw in enumerate(yaws):
        x = gap + i * (W + gap)
        d.text((x + 8, 18), names.get(yaw, f'{yaw}'), font=font, fill=(30, 30, 30))
        img.paste(close[i], (x, 70))
        img.paste(full[i], (x, 70 + 760 + gap))
    img.save(out)
    return out
