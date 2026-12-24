"""santa_hat: the Santa hat as a head prop, turned (Huang-derful section 2, 5 Dec). The scene-1 chat owns huangderful.py
(its santa_prop, the front and three-quarter hat Sam has seen); this is the same hat with the turned views fixed after
the cast critique's hunt 1 (side-on the tip and pompom fall behind the head; from behind on our left; the band 8 higher
so the glasses' top rim shows). Section 2 uses it; huangderful.santa_prop can become `from santa_hat import santa_prop`
once scene 1 has merged.

MAP
  santa_prop() .... draw(p, view, sp, hx, hy): the hat in the head's own frame (views.HEAD_WEAR or j['head_props'])
"""
import math

import numpy as np

import hat_size as HS


def santa_prop(bounce=0.0):
    """The Santa hat as a HEAD PROP (Sam, 4 Dec, note 16; the section-2 chat found the old one slid over his eyes when he
    tipped his head back on "year": it had been laid on the picture at a fixed height). Drawn by the kit in the head's own
    frame, so it nods, tilts and turns with the head. Shape measured from a real photo: snug, short rounded crown, the tip
    flopped over one side with a pompom, a thick fluffy band that curves down round the temples, low on the forehead. The
    crown covers his hair at every height (hair: about 92 px each side 46 px above the band, top 116 above).
    Turned (5 Dec, cast critique hunt 1: side-on it was the front's shape, "a symmetric dome", the tip and pompom on the
    face's side): the tip flops over his LEFT side, so it shows on our right from the front and three-quarter, falls
    BEHIND the head side-on (his left is then the far side: drawn first, the crown over it), and on our left from behind.
    Side-on the band runs level from the brow and drops a little to the back of the head, as a hat's band does."""
    RED, DARK = (205, 28, 40), (110, 10, 20)
    FUR, FUR_E = (252, 252, 254), (176, 184, 200)
    def draw(p, view, sp, hx, hy):
        tf = sp.get('_tf')
        if tf is not None and getattr(tf, 'tipped', False):   # a head that tips (note 32): the solid hat on it
            base = p.pen if hasattr(p, 'pen') else p
            return draw3d(base.img, base.cam, tf, bounce, (sp.get('kit_house') or {}).get('cut'))
        side = view == 'side'
        m = -1.0 if view in ('side', 'three_back', 'back') else 1.0      # which side of the picture the tip falls to
        sx = 1.0 if view in ('front', 'back') else .86
        ox = 0.0 if view in ('front', 'back') else (.2 if view == 'three' else (-.08 if side else -.2)) * sp.get('hw', 66)
        brim = hy - (78.0 if side else 86.0)       # 5 Dec: the band low on the brow, the glasses' top rim just showing
        P = lambda dx, dy: (hx + ox + dx * sx, brim + dy)
        fb = bounce * .5
        crown = [P(*q) for q in HS.CROWN]
        flop = [P(*q) for q in HS.FLOP]
        if side:                                   # side-on the crown leans back towards the tip, hugging the skull
            crown = [(x_ - 0 * max(0.0, (brim - 10 - y_) / 140), y_ + 30 * max(0.0, (hx + ox - x_) / 116) ** 2) for x_, y_ in crown]
        if side:                                   # the tip hangs down the back of the head, lower than from the front
            flop = [P(-40, -132), P(-92, -118), P(-132, -84), P(-150, -36), P(-150, 14), P(-130, 18), P(-124, -30), P(-104, -70), P(-64, -100)]
        elif m < 0:
            flop = [(2 * (hx + ox) - x_, y_) for x_, y_ in flop]
        flop = [(x_, y_ + fb * (1 if y_ > brim - 40 else .3)) for x_, y_ in flop]
        if side:
            p.poly(flop, RED, DARK, 2.0)
        p.poly(crown, RED, DARK, 2.0)
        if not side:
            p.poly(flop, RED, DARK, 2.0)
        dip = (lambda dx: 34 * max(0.0, -dx / 126.0) ** 1.5) if side else (lambda dx: HS.BAND['dip'] * (dx / 126.0) ** 2)
        def disc(c, r): return [(c[0] + r * math.cos(q * .449) * sx, c[1] + r * math.sin(q * .449)) for q in range(14)]
        blobs = [(P(dx, HS.BAND['rows'][0] + dip(dx)), HS.BAND['radii'][0]) for dx in range(-HS.BAND['reach'], HS.BAND['reach'] + 1, HS.BAND['step'])] + [(P(dx, HS.BAND['rows'][1] + dip(dx)), HS.BAND['radii'][1]) for dx in range(-HS.BAND['reach'], HS.BAND['reach'] + 1, HS.BAND['step'])]
        E_ = HS.BAND['edge']; top = [P(dx, HS.BAND['edge_rows'][0] + dip(dx)) for dx in range(-E_, E_ + 1, 14)]; bot = [P(dx, HS.BAND['edge_rows'][1] + dip(dx)) for dx in range(E_, -E_ - 1, -14)]
        pc = P(-146, 40) if side else P(HS.POM['at'][0] * m, HS.POM['at'][1]); pc = (pc[0], pc[1] + fb)
        if side:                                   # the pompom first: it hangs behind the band, partly hidden
            for pad, col in ((HS.BAND['rim'], FUR_E), (0.0, FUR)):
                p.poly(disc(pc, HS.POM['r'] + pad), col, None, 0)
        for pad, col in ((HS.BAND['rim'], FUR_E), (0.0, FUR)):                    # two passes: a grey rim, then white over it
            p.poly(top + bot, col, None, 0)
            for c, r_ in blobs: p.poly(disc(c, r_ + pad), col, None, 0)
            if not side:
                p.poly(disc(pc, HS.POM['r'] + pad), col, None, 0)
    return draw


# ------------------------------------------------------------------------------------------- the solid hat (note 32)
# Huang-derful note 32 (Sam's Y, 5 Dec: the head tips, the hat following): the flat hat above, drawn per view, could
# only slide with the head; on a tipped head (turnhead.TurnFace with a pitch) the same hat is a solid on the head's own
# frame: the crown a dome on a band round the head, the fur band a ring of soft lumps, the tip a tube flopped over his
# LEFT side ending in the pompom. Sizes are the flat hat's (head units / 172 = face heights), so at no tip it reads the
# same from the front. Every part is seen through one depth test (nearer wins; the head hides what is behind it).
HAT_BRIM = -0.08        # the band's row over the forehead (face heights; the flat hat's 86 above the head's middle)
HAT_R = (0.66, 0.62)    # the band's half width across and front to back: snug on the hair (wider stood off the head
#                         as a halo when he tipped back), the lumps' size bringing it to the flat band's 126 + 17
HAT_ZC = -0.14          # the middle of the band front to back (the skull's middle with its hair)
HAT_DIP = (0.116, 0.2)  # the band lower over the ears / at the back (the flat hat's dip, front and side)
CONE = dict(length=1.25, straight=0.0, bend=165.0, back=10.0,
            width=[(0.0, 1.0), (0.3, 0.86), (0.6, 0.47), (0.85, 0.22), (1.0, 0.1)])
#   note 57 (Sam, 5 Dec): fitted to hat_size.py's flat hat (the one scenes 1 and 3 show): the crown the same height over
#   the band (0.87 face heights, was 1.21: the old length 1.8, straight 0.2, bend 178 stood the tip up 40% taller) and the
#   pompom the same height over it; kittest santa_hat_one_size keeps them together
#   the cloth: a cone up from the band whose top bends over his LEFT side and hangs (a Santa hat's flop, one piece):
#   its middle line `length` long (face heights), straight for the first `straight` of it, then bending `bend` degrees
#   over to his left and `back` degrees towards the back of the head; `width` its size along it (1: the band's)
POM = (0.145, 0.0)      # the pompom's radius; where it sits past the cone's end
BAND = (0.105, 0.1)     # the fur band: its two rows of lumps this far over and under the brim row; the lumps' radius


def _band_v(psi):
    """The band's row at angle psi round the head (0 the face): level over the brow, lower at the ears and back."""
    s, c = abs(math.sin(psi)), math.cos(psi)
    return HAT_BRIM + HAT_DIP[0] * s * s + (HAT_DIP[1] * c * c if c < 0 else 0.0)


HAT_TAPER = 0.35        # the band narrower towards the back, as the head is (wider, it showed round his face as a
#                         halo when he tipped back)


SNUG = [None]           # (psi -> (x, z)) the head with its hair round the back, while a hat is drawn on a tipped head


def _ring(psi, k):
    """The band's plan at angle psi, k its size: the flat hat's oval at the front, hugging the head round the back
    (wider, the back of the band showed round his face as a halo when he tipped back)."""
    t = 1 - HAT_TAPER * np.clip(-np.cos(psi), 0, None)
    x, z = HAT_R[0] * k * t * np.sin(psi), HAT_ZC + HAT_R[1] * k * np.cos(psi)
    if SNUG[0] is not None:
        w = np.clip(-np.cos(psi) * 1.6, 0, 1)
        sx, sz = SNUG[0](psi)
        x, z = x * (1 - w) + sx * k * w, z * (1 - w) + (HAT_ZC + (sz - HAT_ZC) * k) * w
    return np.c_[x, z]


def solid_points(bounce=0.0):
    """The hat as points (x, v, z) in face heights: the cloth (the band's rim up, the cone bending over), the cloth
    again split as (crown, flop) for inking, and the fur as lumps (x, v, z, radius)."""
    psi = np.linspace(-math.pi, math.pi, 200, endpoint=False)
    bv = np.array([_band_v(q) for q in psi])
    n = 90
    ts = np.linspace(0, 1, n)
    ds = CONE['length'] / (n - 1)
    b = math.radians(CONE['back'])
    lat = np.array([math.cos(b), 0.0, -math.sin(b)])          # his left, a little to the back
    up = np.array([0.0, -1.0, 0.0])
    p = np.array([0.0, HAT_BRIM, HAT_ZC])
    fb = bounce * .5 / 172.0
    rings = []
    for k, t in enumerate(ts):
        u = max(0.0, (t - CONE['straight']) / (1 - CONE['straight']))
        th = math.radians(CONE['bend']) * (u * u * (3 - 2 * u))
        T = math.sin(th) * lat + math.cos(th) * up
        if k:
            p = p + ds * T
        w = float(np.interp(t, [c[0] for c in CONE['width']], [c[1] for c in CONE['width']]))
        N1 = np.array([-math.sin(b), 0.0, -math.cos(b)])   # across the bend (front to back of the head)
        N1 = -N1
        N2 = np.cross(T, N1)
        N2 /= np.linalg.norm(N2) or 1.0
        c = p.copy()
        c[1] += fb * u
        ring = c + np.outer(HAT_R[1] * w * np.cos(psi), N1) + np.outer(HAT_R[0] * w * np.sin(psi), -N2)
        if k == 0:                                          # its foot follows the band (lower at the ears and back)
            ring[:, 1] = bv
        elif t < CONE['straight']:
            ring[:, 1] += (bv - HAT_BRIM) * (1 - t / CONE['straight'])
        rings.append(ring)
    R = np.array(rings)
    crown = R[: int(n * 0.55)].reshape(-1, 3)
    flop = R[int(n * 0.55):].reshape(-1, 3)
    cap = [p + (q - p) * k for q in R[-1] for k in np.linspace(0, 1, 4)]   # the end closed
    flop = np.concatenate([flop, np.array(cap)])
    fur = []
    for q, v in zip(psi[::3], bv[::3]):                    # the band: two rows of soft lumps all round, filled between
        x, z = _ring(np.array([q]), 1.03)[0]
        for dv in (-BAND[0], -BAND[0] / 2, 0.0, BAND[0] / 2, BAND[0] + 0.01):
            fur.append((x, v + dv, z, BAND[1] * (1.0 if abs(dv) > BAND[0] * 0.9 else 0.92)))
    end = p + T * POM[1]
    end[1] += fb
    fur.append((end[0], end[1], end[2], POM[0]))
    return crown, flop, np.array(fur)


def draw3d(img, cam, f, bounce=0.0, cut=None):
    """The solid hat on a tipped head f (turnhead.TurnFace), drawn on img through cam (the head's frame); `cut` the
    person's solid haircut (hair3d), which with the skull hides what of the hat is behind the head."""
    __import__('flat2d').solid('a 3D hat')                # Statement Three: said out loud, never by accident
    import cv2
    from PIL import Image
    RED, DARK = (205, 28, 40), (110, 10, 20)
    FUR, FUR_E = (252, 252, 254), (176, 184, 200)
    H = 172.0
    o, a, d = (np.array(cam.P(*q), float) for q in [(f.cx, f.top), (f.cx + H, f.top), (f.cx, f.top + H)])
    ex, ey = a - o, d - o
    sc = float(np.hypot(*ex))
    W, Hh = img.size

    def scr(P):
        X, Y, Z = f.screen3(P[:, 0], P[:, 1], P[:, 2])
        return o[0] + X * ex[0] + Y * ey[0], o[1] + X * ex[1] + Y * ey[1], Z

    def snug(psi):                                         # the skull with its hair (about 1.18 times), round the back
        x, z = f.ring(np.degrees(psi), 0.12)
        _, zf = f.ring(0.0, 0.3)
        _, zb = f.ring(180.0, 0.3)
        z0 = (float(zf) + float(zb)) / 2
        return np.asarray(x) * 1.18, z0 + (np.asarray(z) - z0) * 1.18
    SNUG[0] = snug
    try:
        crown, red, fur = solid_points(bounce)
    finally:
        SNUG[0] = None
    mirrored = cam.P(f.cx + H, f.top)[0] < cam.P(f.cx, f.top)[0]
    if mirrored:                                           # drawn as the other turn flipped: the tip stays on his left
        for q in (crown, red, fur):
            q[:, 0] *= -1
    zbuf = np.full((Hh, W), -np.inf, np.float32)
    kind = np.zeros((Hh, W), np.int8)                      # 0 nothing, 1 red, 2 fur, 3 head
    # the head (skull rings with the hair's thickness) hides what is behind it
    ps = np.linspace(-180, 180, 240)
    HP = []
    for v in np.arange(f.v0, f.v1, 0.015):
        x, z = f.ring(ps, v)
        HP.append(np.c_[x, np.full(len(ps), v), z])
    HP = np.concatenate(HP)
    if cut:                                                # the hair's own solid stands off the skull
        import hair3d
        S = hair3d.Solid(f, hair3d.CUTS[cut] if isinstance(cut, str) else cut)
        HP = np.concatenate([HP, S.outer[S.inside]])
    r = max(1, int(round(sc * 0.012)))

    def splat(P, k, grow):
        sx, sy, Z = scr(P)
        ix, iy = np.round(sx).astype(int), np.round(sy).astype(int)
        ok = (ix >= 0) & (ix < W) & (iy >= 0) & (iy < Hh)
        zb = np.full((Hh, W), -np.inf, np.float32)
        np.maximum.at(zb, (iy[ok], ix[ok]), Z[ok].astype(np.float32))
        z = np.where(np.isfinite(zb), zb, -1e6).astype(np.float32)
        z = cv2.dilate(z, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * grow + 1, 2 * grow + 1)))
        z = np.where(z > -1e5, z, -np.inf)
        win = z > zbuf
        zbuf[win] = z[win]
        kind[win] = k
    splat(HP, 3, r + 1)
    splat(crown, 1, r + 1)
    splat(red, 4, r + 1)                                   # the flop: its own edge inked where it lies over the crown
    sx, sy, Z = scr(fur[:, :3])
    for (x, y, z0), rr in sorted(zip(zip(sx, sy, Z), fur[:, 3]), key=lambda q: q[0][2]):   # far lumps first
        R = rr * sc
        x0, x1, y0, y1 = int(max(0, x - R - 2)), int(min(W, x + R + 3)), int(max(0, y - R - 2)), int(min(Hh, y + R + 3))
        if x1 <= x0 or y1 <= y0:
            continue
        yy, xx = np.mgrid[y0:y1, x0:x1]
        q = 1 - ((xx - x) ** 2 + (yy - y) ** 2) / (R * R)
        inn = q > 0
        zz = z0 + rr * np.sqrt(np.clip(q, 0, 1))
        sub = zbuf[y0:y1, x0:x1]
        win = inn & (zz > sub)
        sub[win] = zz[win]
        kind[y0:y1, x0:x1][win] = 2
    lay = np.zeros((Hh, W, 4), np.uint8)
    m_tip = (kind == 4).astype(np.uint8)
    m_red = ((kind == 1) | (kind == 4)).astype(np.uint8)
    m_fur = (kind == 2).astype(np.uint8)
    o2 = max(1, int(round(sc * 0.006)))
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * o2 + 1, 2 * o2 + 1))
    m_red = cv2.morphologyEx(m_red, cv2.MORPH_OPEN, ker)
    lay[m_red > 0] = RED + (255,)
    edge_r = (cv2.dilate(m_red, ker) > 0) & ~(cv2.erode(m_red, ker) > 0) & ~(m_fur > 0)
    lay[edge_r & (cv2.dilate(m_red, ker) > 0) & ((kind == 1) | (kind == 0) | (kind == 3))] = DARK + (255,)
    seam = (cv2.dilate(m_tip, ker) > 0) & (kind == 1)
    lay[seam] = DARK + (255,)
    rim = (cv2.dilate(m_fur, ker) > 0) & ~(m_fur > 0)
    lay[rim] = FUR_E + (255,)
    lay[m_fur > 0] = FUR + (255,)
    inner = (m_fur > 0) & ~(cv2.erode(m_fur, ker) > 0)
    lay[inner] = FUR_E + (255,)
    img.alpha_composite(Image.fromarray(lay))
