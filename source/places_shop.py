#!/usr/bin/env python3
"""MAP  The places kit's shop pieces (Coplifting, chat 4, 7 Dec): a high-street bakery café (a Greggs) in true depth,
so ONE plan in metres gives every camera on it (the counter side and the seating side see the same shop). Every kind
here is a plan kind (plan=True): written in the plan's metres, turned for any camera (at X D, facing A), each face
drawn only where the lens sees it. Registered into places_parts.KINDS (places_parts imports this file at its end).

Pieces: `shop front` (the glass front onto the street, a door that can open, the street and the opposite shops seen
through it), `display counter` (glass-fronted case of bakes on trays, opaque steel back), `back counter` (cupboards
and worktop), `coffee machine`, `holding oven` (glass door, trays of bakes inside, a door that can open), `till`,
`menu screen` (a dark screen: title, price rows, an accent word, a picture), `coffee shelf` (wood shelf of coffee bags
and a slogan band), `chiller` (open-front product fridge: drinks, sandwiches, baguettes, salad boxes; `gone` takes
products away, `chiller_items` lists where each one is), `cafe table`, `cafe chair`, `ceiling dome` (downlight or
CCTV camera), `floor tiles`, `slats` (wood slat cladding on a wall), `logo` (the blue Greggs sign).

Map: helpers 30 | shop front 95 | counters, till 200 | coffee machine, oven 300 | screens, shelf, logo 390 |
     chiller 480 | tables, chairs 610 | ceiling, floor, slats 660
"""
import math
import random

from PIL import Image, ImageDraw

from ink import INK
from places_parts import kind, mix, dk

GREGGS_BLUE = (0, 84, 150)
GREGGS_ORANGE = (246, 160, 30)
STEEL = (188, 192, 196)
GLASS_LINE = (120, 140, 150)


# ================================================================================================ helpers
class Face:
    """A local frame on the plan for a piece that can face any of four ways: u along its front (left to right as
    you face it), v into it (0 at the front), z up. face '-d': its front looks towards smaller plan depth (towards
    the shop front), '+d' towards larger, '+x' and '-x' likewise."""

    def __init__(self, pc, face, u0, u1, v_len):
        self.pc, self.face = pc, face
        x0, x1, d0, d1 = pc.x0, pc.x1, pc.d0, pc.d1 if pc.d1 is not None else pc.d0
        self.box = (x0, x1, d0, d1)
        self.len = u1 - u0
        self.v_len = v_len

    def W(self, u, v, z):
        x0, x1, d0, d1 = self.box
        f = self.face
        if f == '-d':                   # front at d0, looking towards smaller d (camera A's way back): u along +x
            return (x0 + u, z, d0 + v)
        if f == '+d':                   # front at d1, looking towards larger d: u along -x
            return (x1 - u, z, d1 - v)
        if f == '+x':                   # front at x1, looking towards larger x: u along +d
            return (x1 - v, z, d0 + u)
        return (x0 + v, z, d1 - u)      # '-x': front at x0, u along -d

    def N(self, nu, nv, nz):
        """A local direction (along u, into v, up) as a plan normal (x, z, d)."""
        f = self.face
        if f == '-d':
            return (nu, nz, nv)
        if f == '+d':
            return (-nu, nz, -nv)
        if f == '+x':
            return (-nv, nz, nu)
        return (nv, nz, -nu)

    def poly(self, p, pts, fill, line=INK, lw=1.6, normal=None):
        """A flat polygon of local points (u, v, z); drawn only where the lens sees its normal side (if given)."""
        P3 = [self.W(*q) for q in pts]
        if normal is not None and not self.pc.sees(*P3[0], *self.N(*normal)):
            return False
        q = self.pc.poly3(P3)
        if q:
            p.poly(q, fill, line, lw)
        return bool(q)

    def box3(self, p, u0, u1, v0, v1, z0, z1, col, lw=1.6, faces=('front', 'top', 'left', 'right', 'back')):
        """A local box: the faces the lens sees, far ones first."""
        F = {'back': ([(u0, v1, z0), (u1, v1, z0), (u1, v1, z1), (u0, v1, z1)], (0, 1, 0), dk(col, 0.88)),
             'left': ([(u0, v0, z0), (u0, v1, z0), (u0, v1, z1), (u0, v0, z1)], (-1, 0, 0), dk(col, 0.82)),
             'right': ([(u1, v0, z0), (u1, v1, z0), (u1, v1, z1), (u1, v0, z1)], (1, 0, 0), dk(col, 0.82)),
             'bottom': ([(u0, v0, z0), (u1, v0, z0), (u1, v1, z0), (u0, v1, z0)], (0, 0, -1), dk(col, 0.7)),
             'top': ([(u0, v0, z1), (u1, v0, z1), (u1, v1, z1), (u0, v1, z1)], (0, 0, 1), mix(col, (255, 255, 255), 0.12)),
             'front': ([(u0, v0, z0), (u1, v0, z0), (u1, v0, z1), (u0, v0, z1)], (0, -1, 0), col)}
        for name in ('bottom', 'back', 'left', 'right', 'top', 'front'):
            if name in faces or (name == 'bottom'):
                if name == 'bottom' and 'bottom' not in faces:
                    continue
                pts, n, c = F[name]
                self.poly(p, pts, c, INK, lw, n)

    def dist(self, u, v, z):
        """The lens's distance to a local point (for far-to-near order)."""
        x, z_, d = self.W(u, v, z)
        cx, cd, cz = self.pc.cam_at
        return math.sqrt((x - cx) ** 2 + (d - cd) ** 2 + (z_ - cz) ** 2)


def _pp(p, q, fill, line=INK, lw=1.6):
    """A polygon from poly3 (nothing when it lies behind the lens)."""
    if q:
        p.poly(q, fill, line, lw)


def _face_of(a, default):
    return a.get('face') or default


def _frame(a, default_face):
    pc = a['piece']
    f = _face_of(a, default_face)
    if f in ('-d', '+d'):
        u_len, v_len = pc.x1 - pc.x0, (pc.d1 - pc.d0) if pc.d1 is not None else 0.0
    else:
        u_len, v_len = (pc.d1 - pc.d0) if pc.d1 is not None else 0.0, pc.x1 - pc.x0
    return Face(pc, f, 0.0, u_len, v_len), u_len, v_len


def _screen_poly(pc, cam, P3):
    """Plan points as screen (canvas) points, for masks."""
    q = pc.poly3(P3)
    return [cam.P(*pt) for pt in q] if q else []


HOLE = [0]   # R19: while above 0, what a piece draws is an opening in its own front (an oven's doorway, seen as the lit
#              inside): the solid room (world.py) cuts it out of that piece's panels, so a hand reaching in is not a fault


def _tint(img, cam, pc, F, pts, colour=(214, 232, 240), alpha=0.22):
    """A pane of glass (local points): the colour laid over what is behind it at `alpha`, so things show through."""
    q = _screen_poly(pc, cam, [F.W(*q_) for q_ in pts])
    if not q:
        return
    xs, ys = [v[0] for v in q], [v[1] for v in q]
    x0, y0 = max(0, int(min(xs)) - 1), max(0, int(min(ys)) - 1)
    x1, y1 = min(img.width, int(max(xs)) + 2), min(img.height, int(max(ys)) + 2)
    if x1 <= x0 or y1 <= y0:
        return
    mask = Image.new('L', (x1 - x0, y1 - y0), 0)
    ImageDraw.Draw(mask).polygon([(x - x0, y - y0) for x, y in q], fill=int(255 * alpha))
    img.paste(Image.new(img.mode, mask.size, colour + ((255,) if img.mode == 'RGBA' else ())), (x0, y0), mask)


def _text(img, cam, pc, F, text, u, v, z, width_m, colour):
    """Lettering on a face square to the lens (a sign, a screen), centred at local (u, v, z), `width_m` wide."""
    import setparts as SP
    x, z_, d = F.W(u, v, z)
    if pc.cam_d(x, d) < 0.15 or not pc.sees(x, z_, d, *F.N(0, -1, 0)):
        return                                   # behind the lens, or seen from behind: no lettering
    lx, ly = pc.P(x, z_, d)
    a_, _ = pc.P(*F.W(u - width_m / 2, v, z))
    b_, _ = pc.P(*F.W(u + width_m / 2, v, z))
    w = abs(b_ - a_)
    if w > 2:
        SP.sign(img, cam, text, lx, ly, w, colour)


# ================================================================================================ the shop front
@kind('shop front', params={'frame': 'c', 'wall': 'c', 'door': 'nums', 'open': 'n', 'panes': 'n', 'sill': 'n',
                            'head': 'n', 'street': 's', 'seed': 'n'},
      defaults={'frame': (54, 58, 64), 'wall': (232, 230, 224), 'door': (1.2, 2.2), 'open': 0.0, 'panes': 3,
                'sill': 0.35, 'head': 2.55, 'street': 'shops'}, plan=True)
def shop_front(p, img, cam, a, t):
    """The shop's glass front seen from inside (x: its width, z: floor to ceiling, depth: its plane). A low stall
    riser, glass panes split by thin mullions up to the head, a wall band above; a glass door at `door` (x from, to)
    that swings in by `open` (0 shut, 1 at 90 degrees, hinged on its left as seen from inside; -1 swung out). Through
    the glass: the
    pavement, the kerb, the road, and a row of shop fronts across the street with flats above (drawn behind and clipped
    to the glass, so nothing spills past the frame)."""
    import body as B
    pc = a['piece']
    x0, x1, z0, z1, d = pc.x0, pc.x1, pc.z0, pc.z1, pc.d0
    if not pc.sees(x0, z0, d, 0, 0, 1):
        return
    sill, head = a['sill'], a['head']
    dx0, dx1 = a['door'][:2]
    # the street, on its own layer, clipped to the glass
    lay = Image.new(img.mode, img.size, (0, 0, 0, 0) if img.mode == 'RGBA' else (0, 0, 0))
    lp = B.Pen(lay, cam)
    _street(lp, pc, x0, x1, d, a)
    mask = Image.new('L', img.size, 0)
    md = ImageDraw.Draw(mask)
    holes = [[(x0, sill, d), (dx0, sill, d), (dx0, head, d), (x0, head, d)],
             [(dx1, sill, d), (x1, sill, d), (x1, head, d), (dx1, head, d)],
             [(dx0, 0.0, d), (dx1, 0.0, d), (dx1, head, d), (dx0, head, d)]]
    for h in holes:
        q = _screen_poly(pc, cam, h)
        if q:
            md.polygon(q, fill=255)
    if a.get('through'):                         # who is outside (paint_with's `beyond`: Coplifting chat 12, the robber
        import cover                             # leaving): on the street's layer, far to near, so the glass, its
        n0 = cover.mark()                        # sheen, the frames and the door leaf all come over them
        keyed = [(float('inf'), n, fn) if callable(fn) else (fn[0], n, fn[1]) for n, fn in enumerate(a['through'])]
        with cover.through():
            for _, _, fn in sorted(keyed, key=lambda q: (-q[0], q[1])):
                fn(lay)
        cover.clip_since(n0, mask)               # the check sees them cut to the glass too
    img.paste(lay, (0, 0), mask)
    # a faint glass sheen and two reflection streaks per pane
    sheen = Image.new(img.mode, img.size, (214, 232, 240, 255) if img.mode == 'RGBA' else (214, 232, 240))
    img.paste(sheen, (0, 0), mask.point(lambda v: v * 30 // 255))
    rnd = random.Random(int(a.get('seed', 3)))
    # the wall: band above the head, riser below the sill, the panes' frame
    fr, lw = a['frame'], 1.8
    _pp(p, pc.poly3([(x0, head, d), (x1, head, d), (x1, z1, d), (x0, z1, d)]), a['wall'], INK, 2.0)
    for (u0, u1) in ((x0, dx0), (dx1, x1)):
        if u1 - u0 < 0.05:
            continue
        _pp(p, pc.poly3([(u0, z0, d), (u1, z0, d), (u1, sill, d), (u0, sill, d)]), dk(a['wall'], 0.9), INK, 2.0)
        n = max(1, int(round(a['panes'] * (u1 - u0) / max(0.1, (x1 - x0) - (dx1 - dx0)))))
        for k in range(n + 1):
            u = u0 + (u1 - u0) * k / n
            w = 0.05 if 0 < k < n else 0.07
            _pp(p, pc.poly3([(u - w / 2, sill, d - 0.01), (u + w / 2, sill, d - 0.01), (u + w / 2, head, d - 0.01),
                             (u - w / 2, head, d - 0.01)]), fr, INK, 1.2)
        for k in range(n):
            ua = u0 + (u1 - u0) * (k + rnd.uniform(0.2, 0.5)) / n
            q = _screen_poly(pc, cam, [(ua, sill + 0.5, d - 0.02), (ua + 0.12, sill + 0.5, d - 0.02),
                                       (ua + 0.42, head - 0.4, d - 0.02), (ua + 0.3, head - 0.4, d - 0.02)])
            if q:
                m2 = Image.new('L', img.size, 0)
                ImageDraw.Draw(m2).polygon(q, fill=50)
                img.paste(Image.new(img.mode, img.size, (255, 255, 255) + ((255,) if img.mode == 'RGBA' else ())), (0, 0), m2)
        _pp(p, pc.poly3([(u0, sill - 0.03, d - 0.02), (u1, sill - 0.03, d - 0.02), (u1, sill + 0.03, d - 0.02),
                         (u0, sill + 0.03, d - 0.02)]), fr, INK, 1.2)
        _pp(p, pc.poly3([(u0, head - 0.04, d - 0.02), (u1, head - 0.04, d - 0.02), (u1, head + 0.02, d - 0.02),
                         (u0, head + 0.02, d - 0.02)]), fr, INK, 1.2)
    # the door frame, then the door leaf (glass in a dark frame, a long push bar), swung in about its left hinge
    for (u, w) in ((dx0, 0.07), (dx1, 0.07)):
        _pp(p, pc.poly3([(u - w / 2, 0, d - 0.01), (u + w / 2, 0, d - 0.01), (u + w / 2, head, d - 0.01),
                         (u - w / 2, head, d - 0.01)]), fr, INK, 1.4)
    ang = math.radians(90.0 * max(-1.0, min(1.0, a['open'])))   # below 0: swung OUT, onto the pavement (chat 12)
    hinge = dx1                                  # seen from inside, facing the street: hinge on the right in plan x
    W = dx1 - dx0 - 0.06

    def leaf(s, z, v=0.0):                       # s 0 at the hinge to 1 at the free edge; v off the leaf's face
        return (hinge - math.cos(ang) * W * s + math.sin(ang) * v, z, d - 0.03 + math.sin(ang) * W * s + math.cos(ang) * v)
    outer = [leaf(0, 0.02), leaf(1, 0.02), leaf(1, head - 0.04), leaf(0, head - 0.04)]
    q = pc.poly3(outer)
    if q:
        p.poly(q, None, INK, 2.0)
        for (sa, sb, za, zb) in ((0, 0.1, 0.02, head - 0.04), (0.9, 1.0, 0.02, head - 0.04), (0, 1, 0.02, 0.22),
                                 (0, 1, head - 0.16, head - 0.04)):
            r = pc.poly3([leaf(sa, za), leaf(sb, za), leaf(sb, zb), leaf(sa, zb)])
            if r:
                p.poly(r, fr, INK, 1.2)
        bar = pc.poly3([leaf(0.12, 1.0, -0.04), leaf(0.88, 1.0, -0.04), leaf(0.88, 1.05, -0.04), leaf(0.12, 1.05, -0.04)])
        if bar:
            p.poly(bar, STEEL, INK, 1.2)


def _street(p, pc, x0, x1, d, a):
    """The street beyond the glass (plan depths below d): pavement, kerb, road, the far pavement and a row of shops
    with flats above, the sky over them."""
    far = d - 13.0
    wide0, wide1 = x0 - 14, x1 + 14
    sky = pc.poly3([(wide0, 4.0, far - 0.5), (wide1, 4.0, far - 0.5), (wide1, 30, far - 0.5), (wide0, 30, far - 0.5)])
    if sky:
        p.poly(sky, (196, 214, 228), None)
    rnd = random.Random(int(a.get('seed', 3)) + 11)
    u = wide0
    fronts = [((176, 64, 56), (238, 230, 214)), ((44, 70, 112), (226, 220, 206)), ((60, 120, 84), (236, 228, 210)),
              ((214, 170, 60), (222, 214, 200)), ((120, 60, 110), (238, 232, 220)), ((70, 70, 76), (230, 224, 212))]
    k = 0
    while u < wide1:
        w = rnd.uniform(4.5, 6.5)
        band, brick_ = fronts[k % len(fronts)]
        brick = mix((176, 120, 92), brick_, rnd.uniform(0.0, 0.6))
        _pp(p, pc.poly3([(u, 0, far), (u + w, 0, far), (u + w, 8.0, far), (u, 8.0, far)]), brick, INK, 1.6)
        _pp(p, pc.poly3([(u + 0.2, 0, far + 0.01), (u + w - 0.2, 0, far + 0.01), (u + w - 0.2, 2.6, far + 0.01),
                         (u + 0.2, 2.6, far + 0.01)]), (150, 172, 184), INK, 1.4)
        _pp(p, pc.poly3([(u + 0.1, 2.6, far + 0.02), (u + w - 0.1, 2.6, far + 0.02), (u + w - 0.1, 3.2, far + 0.02),
                         (u + 0.1, 3.2, far + 0.02)]), band, INK, 1.4)
        for j in range(3):
            wx = u + w * (0.18 + 0.3 * j)
            _pp(p, pc.poly3([(wx, 4.0, far + 0.01), (wx + 0.9, 4.0, far + 0.01), (wx + 0.9, 5.4, far + 0.01),
                             (wx, 5.4, far + 0.01)]), (120, 146, 164), INK, 1.2)
        u += w
        k += 1
    ground = [(wide0, 0, far), (wide1, 0, far), (wide1, 0, d - 0.05), (wide0, 0, d - 0.05)]
    _pp(p, pc.poly3(ground), (186, 182, 174), None)
    road = [(wide0, 0.0, far + 2.5), (wide1, 0.0, far + 2.5), (wide1, 0.0, d - 3.0), (wide0, 0.0, d - 3.0)]
    _pp(p, pc.poly3(road), (104, 106, 112), None)
    for dd in (d - 3.0, far + 2.5):
        _pp(p, pc.poly3([(wide0, 0.0, dd - 0.12), (wide1, 0.0, dd - 0.12), (wide1, 0.0, dd + 0.12), (wide0, 0.0, dd + 0.12)]),
               (150, 148, 142), INK, 1.2)
    mid = (d - 3.0 + far + 2.5) / 2
    xx = wide0
    while xx < wide1:
        _pp(p, pc.poly3([(xx, 0.0, mid - 0.06), (xx + 1.5, 0.0, mid - 0.06), (xx + 1.5, 0.0, mid + 0.06),
                         (xx, 0.0, mid + 0.06)]), (236, 236, 230), None)
        xx += 3.0
    for k in range(int((wide1 - wide0) / 2.4)):            # paving joints on the near pavement
        xx = wide0 + k * 2.4
        _pp(p, pc.poly3([(xx, 0.0, d - 2.9), (xx + 0.02, 0.0, d - 2.9), (xx + 0.02, 0.0, d - 0.05), (xx, 0.0, d - 0.05)]),
               (164, 160, 152), None)


# ================================================================================================ counters and till
def _counter_focus(a, item):
    """Where the prop sheet's close-up looks for one bake (propsheet.py): the middle of the case at mid-glass."""
    F, L, V = _frame(a, '-d')
    return (*F.W(L / 2, V / 2, (a['base top'] + a['glass top']) / 2), 0.62)


@kind('display counter', params={'base': 'c', 'trim': 'c', 'back': 'c', 'glass top': 'n', 'base top': 'n',
                                 'face': 's', 'seed': 'n', 'tiers': 'n', 'only': 's'},
      defaults={'base': (226, 226, 222), 'trim': STEEL, 'back': (204, 208, 212), 'glass top': 1.25, 'base top': 0.7,
                'face': '-d', 'tiers': 3}, plan=True,
      items=lambda: [b[0] for b in BAKE_KINDS], focus=_counter_focus)
def display_counter(p, img, cam, a, t):
    """A serving counter of glass display cases (x: its length, depth: front to back, z 0 to its glass top). The
    customer's side (`face`) shows a white base and a glass front over tiers of bakes on dark trays; the staff's side a
    plain steel back with sliding-door lines (opaque: whoever stands behind is hidden below the glass top)."""
    F, L, V = _frame(a, '-d')
    pc = a['piece']
    bt, gt = a['base top'], a['glass top']
    tiers = int(a['tiers'])
    front_seen = pc.sees(*F.W(0, 0, 0.5), *F.N(0, -1, 0))
    rnd = random.Random(int(a.get('seed', 5)))

    def glass_front():                                 # the customer's side: glass over the base, streaks, posts
        _tint(img, cam, pc, F, [(0, 0, bt), (L, 0, bt), (L, 0, gt), (0, 0, gt)])
        F.poly(p, [(0, 0, bt), (L, 0, bt), (L, 0, gt), (0, 0, gt)], None, INK, 1.6)
        for k in range(max(1, int(L / 0.7))):          # a soft sheen band, not a hard streak (critique r0: a
            u = (k + rnd.uniform(0.25, 0.55)) * L / max(1, int(L / 0.7))   # white bar read as a stick)
            _tint(img, cam, pc, F, [(u, -0.005, bt + 0.04), (u + 0.08, -0.005, bt + 0.04), (u + 0.14, -0.005, gt - 0.03),
                                    (u + 0.06, -0.005, gt - 0.03)], (255, 255, 255), 0.08)
        for u in (0.0, L):
            F.poly(p, [(u - 0.015, -0.01, bt), (u + 0.015, -0.01, bt), (u + 0.015, -0.01, gt + 0.02),
                       (u - 0.015, -0.01, gt + 0.02)], a['trim'], INK, 1.0)

    def back_panel(outside):                           # the staff's side: glass sliding doors in steel frames
        _tint(img, cam, pc, F, [(0, V, bt), (L, V, bt), (L, V, gt), (0, V, gt)])
        n = max(1, int(L / 0.7))
        for k in range(n):
            u0, u1 = L * k / n, L * (k + 1) / n
            for (a0, a1, b0, b1) in ((u0, u0 + 0.025, bt, gt), (u1 - 0.025, u1, bt, gt), (u0, u1, bt, bt + 0.03),
                                     (u0, u1, gt - 0.03, gt)):
                F.poly(p, [(a0, V + 0.004 * k, b0), (a1, V + 0.004 * k, b0), (a1, V + 0.004 * k, b1),
                           (a0, V + 0.004 * k, b1)], a['trim'], INK, 0.9)
            if outside:
                hu = u1 - 0.09 if k % 2 else u0 + 0.05
                F.poly(p, [(hu, V + 0.01, bt + (gt - bt) * 0.35), (hu + 0.03, V + 0.01, bt + (gt - bt) * 0.35),
                           (hu + 0.03, V + 0.01, bt + (gt - bt) * 0.65), (hu, V + 0.01, bt + (gt - bt) * 0.65)],
                       dk(a['back'], 0.55), INK, 0.8)

    def inside():                                      # the tiers of trays, each with its bakes and a steel lip
        for k in range(tiers):
            z = bt + 0.03 + k * (gt - bt - 0.1) / tiers
            vv = 0.08 + k * 0.12                       # the tiers step back (towards the staff) as they go up
            F.poly(p, [(0, vv, z), (L, vv, z), (L, V - 0.05, z), (0, V - 0.05, z)], (70, 72, 76), INK, 1.2)
            _bakes(p, F, L, vv, V - 0.05, z, a, k)
            F.poly(p, [(0, vv - 0.01, z - 0.025), (L, vv - 0.01, z - 0.025), (L, vv - 0.01, z), (0, vv - 0.01, z)],
                   a['trim'], INK, 1.0)

    if front_seen:
        back_panel(False)
        inside()
        F.box3(p, 0, L, 0, V, 0, bt, a['base'], 1.8, faces=('front', 'left', 'right'))
        glass_front()
    else:
        F.box3(p, 0, L, 0, V, 0, bt, a['back'], 1.8, faces=('back', 'left', 'right'))
        glass_front()
        inside()
        back_panel(True)
    for u in (0.0, L):                                 # the end frames, the glass top's rim
        F.poly(p, [(u, 0, bt), (u, V, bt), (u, V, gt), (u, 0, gt)], None, INK, 1.4)
    _tint(img, cam, pc, F, [(0, 0, gt), (L, 0, gt), (L, V, gt), (0, V, gt)], alpha=0.12)
    F.poly(p, [(0, 0, gt), (L, 0, gt), (L, V, gt), (0, V, gt)], None, GLASS_LINE, 1.4)
    F.poly(p, [(0, -0.01, gt), (L, -0.01, gt), (L, -0.01, gt + 0.03), (0, -0.01, gt + 0.03)], a['trim'], INK, 1.0)
    F.poly(p, [(0, V, gt), (L, V, gt), (L, V + 0.01, gt + 0.03), (0, V + 0.01, gt + 0.03)], a['trim'], INK, 1.0)


BAKE_KINDS = [  # (name, side colour, top colour, length m along the tray, depth m, height m, shape)
    # each drawn from Greggs' own photo (references/coplifting/bakes/; Sam, 7 Dec: "a Greggs reference for each")
    ('sausage roll', (214, 140, 56), (240, 170, 72), 0.15, 0.055, 0.05, 'roll'),     # a golden log, slashes, meat ends
    ('steak bake', (210, 146, 64), (240, 184, 92), 0.15, 0.1, 0.045, 'bake'),       # a puffed lozenge, slanted scores
    ('pink jammie', (224, 150, 176), (240, 160, 196), 0.08, 0.08, 0.05, 'ball'),      # a pink ball, white stripes
    ('ring doughnut', (210, 150, 80), (226, 170, 96), 0.09, 0.09, 0.036, 'ring'),   # a sugared ring
    ('yum yum', (204, 120, 44), (228, 150, 64), 0.14, 0.05, 0.035, 'twist'),          # a plaited twist, white glaze
    ('cookie', (196, 140, 80), (206, 156, 92), 0.08, 0.08, 0.014, 'disc'),            # a flat disc, chocolate chunks
]


def _round_rect(u0, v0, u1, v1, r, n=4):
    """A rounded rectangle's outline in (u, v), corner radius r."""
    pts = []
    for (cu, cv, a0) in ((u1 - r, v0 + r, -90), (u1 - r, v1 - r, 0), (u0 + r, v1 - r, 90), (u0 + r, v0 + r, 180)):
        for k in range(n + 1):
            a = math.radians(a0 + 90 * k / n)
            pts.append((cu + r * math.cos(a), cv + r * math.sin(a)))
    return pts


def _hull(pts):
    """The convex hull of 2D points (the outline of a solid seen from anywhere: its foot and top together)."""
    pts = sorted(set((round(x, 3), round(y, 3)) for x, y in pts))
    if len(pts) < 3:
        return pts

    def half(ps):
        out = []
        for q in ps:
            while len(out) >= 2 and ((out[-1][0] - out[-2][0]) * (q[1] - out[-2][1])
                                     - (out[-1][1] - out[-2][1]) * (q[0] - out[-2][0])) <= 0:
                out.pop()
            out.append(q)
        return out
    lo, hi = half(pts), half(pts[::-1])
    return lo[:-1] + hi[:-1]


def _stripe(p, F, a, b, z, wd, colour):
    """A thin mark lying on a bake's top from local (u, v) a to b."""
    du, dv = b[0] - a[0], b[1] - a[1]
    n = math.hypot(du, dv) or 1.0
    ou, ov = -dv / n * wd / 2, du / n * wd / 2
    F.poly(p, [(a[0] + ou, a[1] + ov, z), (b[0] + ou, b[1] + ov, z), (b[0] - ou, b[1] - ov, z),
               (a[0] - ou, a[1] - ov, z)], colour, None, 1)


def _bake(p, F, shape, col, top, u, v, w, dv, z, ht):
    """One bake on a tray as ONE solid (Sam, 7 Dec: "pink and brown separate circles?"): the hull of its foot and its
    top in the bake's own colour, its top laid on it, then what names it, from Greggs' photos: a sausage roll's
    slanted slashes and the pale meat at each end; a steak bake's pointed ends and slanted scores; a pink jammie's
    white stripes; a ring doughnut's hole and sugar; a yum yum's plait and white glaze; a cookie's chocolate chunks."""
    pc = F.pc
    cu, cv = u + w / 2, v + dv / 2
    if shape == 'bake':                                # a lozenge: the ends taper to a point
        foot = [(u, cv), (u + w * 0.2, v), (u + w * 0.8, v), (u + w, cv), (u + w * 0.8, v + dv), (u + w * 0.2, v + dv)]
    elif shape in ('ball', 'ring', 'disc'):
        foot = [(cu + w / 2 * math.cos(t_ * math.pi / 8), cv + dv / 2 * math.sin(t_ * math.pi / 8)) for t_ in range(16)]
    else:
        foot = _round_rect(u, v, u + w, v + dv, min(w, dv) * 0.45)
    if shape == 'ball':                                # a sphere's outline is a circle from anywhere: drawn so,
        x, zz, d = F.W(cu, cv, z + ht / 2)             # pink, with white stripes slanting across it
        cd = pc.cam_d(x, d)
        if cd < 0.2:
            return
        X, Y = pc.P(x, zz, d)
        r = w / 2 * pc.L.ppm(cd) / pc.k
        p.ell(X, Y, r, r * 0.92, top, INK, 0.9)
        cs, sn = math.cos(0.6), math.sin(0.6)          # stripes are chords of the circle, slanting 35 degrees
        for k in range(-2, 3):
            off = k * r * 0.34
            half_ = math.sqrt(max(0.0, (r * 0.9) ** 2 - off ** 2))
            mx, my = X - sn * off, Y + cs * off
            ax, ay, bx, by = mx - cs * half_, my - sn * half_, mx + cs * half_, my + sn * half_
            ox, oy = -sn * r * 0.05, cs * r * 0.05
            p.poly([(ax + ox, ay + oy), (bx + ox, by + oy), (bx - ox, by - oy), (ax - ox, ay - oy)], (252, 242, 246), None, 1)
        p.ell(X - r * 0.35, Y - r * 0.4, r * 0.18, r * 0.1, (250, 214, 228), None, 1)    # its shine
        return
    if shape == 'ring':                                # Sam (7 Dec, "Are those the shapes of donuts?"): a puck with
        return _torus(p, F, col, u, v, w, dv, z, ht)   # a dot was not; now a real shaded ring, its hole open
    if shape in ('roll', 'bake'):                      # Sam (7 Dec): neither looked like the real thing; both are
        return _pastry(p, F, shape, col, top, u, v, w, dv, z, ht)      # now shaded solids (lofted, lit from above)
    flat = shape in ('ring', 'disc')                   # pastries bulge: foot and top narrower than the middle
    def ring_(f_):
        return [(cu + (a_ - cu) * f_, cv + (b_ - cv) * f_) for a_, b_ in foot]
    qa = pc.poly3([F.W(a_, b_, z) for a_, b_ in ring_(1.0 if flat else 0.94)])
    qm = pc.poly3([F.W(a_, b_, z + ht * 0.45) for a_, b_ in foot])
    topo = ring_(0.9 if flat else 0.95)                # Sam (7 Dec, "What are these?"): a top much smaller than its
    # base read as a pale piece sat on a brown slab; the top is nearly the bake's full size, the side a sliver
    qb = pc.poly3([F.W(a_, b_, z + ht) for a_, b_ in topo])
    if not qa or not qb:
        return
    p.poly(_hull(qa + (qm or []) + qb), dk(col, 0.92), INK, 0.9)
    zt = z + ht + 0.001
    p.poly(qb, top, None, 0.9)
    if shape == 'roll':
        for k in range(5):                             # slanted slashes along the top
            uu = u + w * (0.16 + 0.17 * k)
            _stripe(p, F, (uu, v + dv * 0.2), (uu + 0.012, v + dv * 0.8), zt, 0.004, dk(top, 0.72))
        for ue in (u + 0.004, u + w - 0.004):          # the meat showing at each end
            mid = pc.poly3([F.W(ue, cv + dv * 0.3 * math.cos(t_ * math.pi / 4), z + ht * 0.5 + ht * 0.3 * math.sin(t_ * math.pi / 4))
                            for t_ in range(8)])
            if mid:
                p.poly(mid, (232, 196, 176), INK, 0.7)
    elif shape == 'bake':
        for k in range(5):
            uu = u + w * (0.18 + 0.15 * k)
            _stripe(p, F, (uu, v + dv * 0.15), (uu + 0.02, v + dv * 0.85), zt, 0.004, dk(top, 0.75))
    elif shape == 'ring':
        hole = [(cu + w * 0.19 * math.cos(t_ * math.pi / 6), cv + dv * 0.19 * math.sin(t_ * math.pi / 6)) for t_ in range(12)]
        F.poly(p, [(a_, b_, zt) for a_, b_ in hole], (90, 70, 56), INK, 0.8)
        rr = random.Random(int(u * 997 + v * 331))
        for _ in range(6):                             # sugar
            a_, r_ = rr.uniform(0, 6.28), rr.uniform(0.2, 0.42)
            su, sv = cu + w * r_ * math.cos(a_), cv + dv * r_ * math.sin(a_)
            _stripe(p, F, (su, sv), (su + 0.006, sv), zt, 0.005, (252, 248, 236))
    elif shape == 'twist':                             # the plait's lobes, then the glaze zigzag
        for k in range(4):
            lu = u + w * (0.06 + 0.23 * k)
            lobe = _round_rect(lu, v + dv * (0.1 if k % 2 else 0.25), lu + w * 0.22, v + dv * (0.75 if k % 2 else 0.9), dv * 0.25, 2)
            F.poly(p, [(a_, b_, zt) for a_, b_ in lobe], dk(top, 0.9), INK, 0.6)
        for k in range(6):
            uu = u + w * (0.1 + 0.15 * k)
            _stripe(p, F, (uu, v + dv * 0.15), (uu + w * 0.07, v + dv * 0.85), zt + 0.001, 0.004, (250, 246, 236))
    elif shape == 'disc':
        rr = random.Random(int(u * 1000) + int(v * 777))
        for _ in range(5):
            cu_, cv_ = u + w * rr.uniform(0.25, 0.7), v + dv * rr.uniform(0.25, 0.7)
            F.poly(p, [(cu_, cv_, zt), (cu_ + 0.012, cv_, zt), (cu_ + 0.012, cv_ + 0.01, zt), (cu_, cv_ + 0.01, zt)],
                   (72, 44, 30), None, 1)


def _torus(p, F, col, u, v, w, dv, z, ht):
    """A ring doughnut as a true ring (a torus): rounded puffy sides, a wide hole the tray shows through, lit from
    above (golden top, darker underside) with a pale band round its middle where it floated in the fryer, and a
    dusting of sugar on top. Its faces are drawn far to near from the lens, so it reads right from either side."""
    pc = F.pc
    cu, cv = u + w / 2, v + dv / 2
    R, r = w * 0.31, w * 0.19                          # the ring's radius and the tube's (the hole about 0.24 w across)
    hz = ht / (2 * r)                                  # squashed a little: a doughnut is flatter than a tube
    na, nb = 18, 8
    def pt(i, j):
        a_, b_ = 2 * math.pi * i / na, 2 * math.pi * j / nb
        rr = R + r * math.cos(b_)
        return (cu + rr * math.cos(a_), cv + rr * math.sin(a_), z + r * hz * (1 + math.sin(b_)))
    faces = []
    for i in range(na):
        for j in range(nb):
            q = [pt(i, j), pt(i + 1, j), pt(i + 1, j + 1), pt(i, j + 1)]
            a_, b_ = 2 * math.pi * (i + 0.5) / na, 2 * math.pi * (j + 0.5) / nb
            nl = (math.cos(b_) * math.cos(a_), math.cos(b_) * math.sin(a_), math.sin(b_))      # (u, v, up)
            P3 = [F.W(*q_) for q_ in q]
            mid = tuple(sum(q_[k] for q_ in P3) / 4 for k in range(3))
            n = F.N(nl[0], nl[1], nl[2])
            if not pc.sees(*mid, *n):
                continue
            up = nl[2]
            c = mix(dk(col, 0.72), (226, 150, 64), max(0.0, up) ** 0.7)               # golden top, dark underside
            if abs(up) < 0.35:
                c = mix(c, (246, 222, 170), 0.55)                                    # the pale fryer band
            faces.append((F.dist(*q[0]) + F.dist(*q[2]), q, c))
    for _, q, c in sorted(faces, key=lambda f_: -f_[0]):
        r_ = pc.poly3([F.W(*q_) for q_ in q])
        if r_:
            p.poly(r_, c, c, 0.6)
    rr_ = random.Random(int(u * 997 + v * 331))
    for _ in range(7):                                 # sugar on the top
        a_ = rr_.uniform(0, 6.28)
        q = pt(0, 0)
        su, sv = cu + R * math.cos(a_) * rr_.uniform(0.8, 1.2), cv + R * math.sin(a_) * rr_.uniform(0.8, 1.2)
        _stripe(p, F, (su, sv), (su + 0.005, sv), z + 2 * r * hz + 0.001, 0.004, (252, 248, 236))
    outer = pc.poly3([F.W(cu + (R + r) * math.cos(2 * math.pi * k / 24), cv + (R + r) * math.sin(2 * math.pi * k / 24), z + r * hz)
                      for k in range(24)])
    top_ = pc.poly3([F.W(cu + (R + r * 0.5) * math.cos(2 * math.pi * k / 24), cv + (R + r * 0.5) * math.sin(2 * math.pi * k / 24),
                         z + 2 * r * hz * 0.93) for k in range(24)])
    base = pc.poly3([F.W(cu + (R + r * 0.6) * math.cos(2 * math.pi * k / 24), cv + (R + r * 0.6) * math.sin(2 * math.pi * k / 24), z)
                     for k in range(24)])
    if outer and top_ and base:
        p.poly(_hull(outer + top_ + base), None, INK, 0.9)


def _pastry(p, F, shape, col, top, u, v, w, dv, z, ht):
    """A sausage roll or a steak bake as a real shaded solid, from Greggs' photos (references/coplifting/bakes/):
    cross-sections lofted along its length, each face lit from above (bright glazed top, darker sides), so a sausage
    roll is a round golden log with slanted slashes, flaky pale layers at its foot and pale meat at its open ends,
    and a steak bake a wide puffed pillow whose ends pinch flat, with slanted score lines over its glazed top."""
    pc = F.pc
    cv = v + dv / 2
    nu, nk = 9, 10                                     # sections along it, points round each
    rings = []
    for i in range(nu + 1):
        t_ = i / nu
        uu = u + w * t_
        if shape == 'bake':                            # the pillow pinches flat towards its ends
            s_ = 1.0 - 0.45 * abs(2 * t_ - 1) ** 2.2
            hh = ht * (1.0 - 0.75 * abs(2 * t_ - 1) ** 3)
            half = dv / 2 * s_
        else:
            half, hh = dv / 2, ht
        ring = []
        for j in range(nk + 1):                        # from one foot over the top to the other
            a_ = math.pi * j / nk
            c_, sn_ = math.cos(a_), math.sin(a_)
            if shape == 'bake':
                sn_ = sn_ ** 0.45                      # a flatter, puffier top
            ring.append((uu, cv - c_ * half, z + hh * sn_))
        rings.append(ring)
    L_ = (0.3, 0.85, -0.45)                            # light from above, a little from the front and the right
    faces = []
    for i in range(nu):
        for j in range(nk):
            q = [rings[i][j], rings[i + 1][j], rings[i + 1][j + 1], rings[i][j + 1]]
            P3 = [F.W(*pt) for pt in q]
            a3, b3, c3 = P3[0], P3[1], P3[3]
            e1 = [b3[k] - a3[k] for k in range(3)]
            e2 = [c3[k] - a3[k] for k in range(3)]
            n = [e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0]]
            ln = math.sqrt(sum(x_ * x_ for x_ in n)) or 1.0
            n = [x_ / ln for x_ in n]
            if n[1] < 0:
                n = [-x_ for x_ in n]                  # outward is upward on this shell
            if not pc.sees(*P3[0], *n) and not pc.sees(*P3[2], *n):
                continue
            lit = max(0.0, n[0] * L_[0] + n[1] * L_[1] + n[2] * L_[2])
            mid = tuple(sum(pt[k] for pt in q) / 4 for k in range(3))
            faces.append((F.dist(*mid), q, lit, j))
    outline = []
    for _, q, _, _ in faces:
        r_ = pc.poly3([F.W(*pt) for pt in q])
        outline += r_
    if not outline:
        return
    p.poly(_hull(outline), dk(col, 0.78), None, 1)
    for _, q, lit, j in sorted(faces, key=lambda f_: -f_[0]):
        up = abs(F.N(0, 0, 1)[1]) and None             # (the photos: a rich orange glazed top, pale flaky sides)
        mid3 = [F.W(*pt) for pt in q]
        e1 = [mid3[1][k] - mid3[0][k] for k in range(3)]
        e2 = [mid3[3][k] - mid3[0][k] for k in range(3)]
        nn = [e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0]]
        upf = abs(nn[1]) / (math.sqrt(sum(x_ * x_ for x_ in nn)) or 1.0)
        c = mix((236, 172, 92), (212, 112, 30), min(1.0, upf ** 1.5))
        c = mix(c, (255, 226, 160), max(0.0, lit - 0.85) * 2.0)
        r_ = pc.poly3([F.W(*pt) for pt in q])
        if r_:
            p.poly(r_, c, c, 0.6)
    lift = 0.002
    if shape == 'roll':
        for i in range(1, nu, 2):                      # slanted slashes over the top
            a0 = rings[i][nk // 2 - 2]
            b0 = rings[i + 1][nk // 2 + 2]
            F.poly(p, [(a0[0], a0[1], a0[2] + lift), (a0[0] + 0.004, a0[1], a0[2] + lift),
                       (b0[0] + 0.004, b0[1], b0[2] + lift), (b0[0], b0[1], b0[2] + lift)], (150, 72, 24), (150, 72, 24), 1.4)
        for i in (0, nu):                              # the open ends: pastry ring round pale meat
            ring = rings[i]
            q = pc.poly3([F.W(*pt) for pt in ring])
            if q:
                p.poly(q, (240, 206, 150), INK, 0.7)
            inner = [(pt[0], cv + (pt[1] - cv) * 0.62, z + (pt[2] - z) * 0.62 + ht * 0.12) for pt in ring]
            q = pc.poly3([F.W(*pt) for pt in inner])
            if q:
                p.poly(q, (226, 190, 172), None, 1)
        for side in (0, nk):                           # the flaky pale layers along its foot
            for k in range(2):
                zz = z + ht * (0.12 + 0.12 * k)
                F.poly(p, [(u + w * 0.05, rings[0][side][1], zz), (u + w * 0.95, rings[0][side][1], zz),
                           (u + w * 0.95, rings[0][side][1], zz + 0.002), (u + w * 0.05, rings[0][side][1], zz + 0.002)],
                       (246, 214, 160), None, 1)
    else:
        for i in range(2, nu - 1, 2):                  # slanted scores over the puffed top
            a0 = rings[i - 1][2]
            b0 = rings[i + 1][nk - 2]
            F.poly(p, [(a0[0], a0[1], a0[2] + lift), (a0[0] + 0.005, a0[1], a0[2] + lift),
                       (b0[0] + 0.005, b0[1], b0[2] + lift), (b0[0], b0[1], b0[2] + lift)], (176, 104, 40), None, 1)
    p.poly(_hull(outline), None, INK, 0.9)


def _bakes(p, F, L, v0, v1, z, a, tier):
    """Rows of bakes on one tray tier: one kind per tray, trays across the case, back rows first."""
    trays = max(1, int(L / 0.42))
    tw = L / trays
    for k in range(trays):
        name, col, top, ln, dp, ht, shape = BAKE_KINDS[(k + tier * 2 + int(a.get('seed', 5))) % len(BAKE_KINDS)]
        if a.get('only'):                              # the prop sheet: one kind of bake alone on every tray
            name, col, top, ln, dp, ht, shape = next(b for b in BAKE_KINDS if b[0] == a['only'])
        F.poly(p, [(k * tw + 0.015, v0 + 0.01, z + 0.002), ((k + 1) * tw - 0.015, v0 + 0.01, z + 0.002),
                   ((k + 1) * tw - 0.015, v1 - 0.01, z + 0.002), (k * tw + 0.015, v1 - 0.01, z + 0.002)],
               (40, 40, 44), INK, 0.8)
        per = max(1, int((tw - 0.04) / (ln + 0.018)))
        rows = max(1, int((v1 - v0 - 0.02) / (dp + (0.05 if shape == 'roll' else 0.018))))   # rolls apart, so each
        if shape == 'roll':                                                                   # shows its round top
            dp_draw = dp
        else:
            dp_draw = None
        bw, bd = (tw - 0.06) / per - 0.014, dp_draw or (v1 - v0 - 0.04) / rows - 0.014
        todo = []
        for r in range(rows):
            vv = v0 + 0.02 + r * (v1 - v0 - 0.04) / rows
            for j in range(per):
                u = k * tw + 0.03 + j * (tw - 0.06) / per
                todo.append((F.dist(u + bw / 2, vv + bd / 2, z), u, vv))
        # far to near FROM THIS LENS (Sam, 7 Dec: on the seating side the far doughnuts lay over the near ones: the
        # rows were drawn back to front as the counter side sees them, and the seating side looks the other way)
        for _, u, vv in sorted(todo, key=lambda q: -q[0]):
            _bake(p, F, shape, col, top, u, vv, bw, bd, z + 0.004, ht)


@kind('back counter', params={'colour': 'c', 'top': 'c', 'face': 's', 'doors': 'n'},
      defaults={'colour': (236, 234, 228), 'top': (64, 66, 70), 'face': '-d', 'doors': 0}, plan=True)
def back_counter(p, img, cam, a, t):
    """The work counter along the back wall (x: its length, depth: front to wall, z: 0 to its worktop): cupboard
    doors with small handles, a kick plate, a dark worktop."""
    F, L, V = _frame(a, '-d')
    pc = a['piece']
    z1 = pc.z1
    F.box3(p, 0, L, 0.03, V, 0, 0.1, dk(a['colour'], 0.6), 1.4, faces=('front', 'left', 'right'))
    F.box3(p, 0, L, 0, V, 0.1, z1 - 0.04, a['colour'], 1.8, faces=('front', 'left', 'right'))
    n = int(a['doors']) or max(1, int(L / 0.5))
    for k in range(n):
        u0, u1 = L * k / n + 0.015, L * (k + 1) / n - 0.015
        F.poly(p, [(u0, -0.005, 0.14), (u1, -0.005, 0.14), (u1, -0.005, z1 - 0.08), (u0, -0.005, z1 - 0.08)],
               mix(a['colour'], (255, 255, 255), 0.3), INK, 1.0, normal=(0, -1, 0))
        hu = u1 - 0.06 if k % 2 == 0 else u0 + 0.04
        F.poly(p, [(hu, -0.01, z1 - 0.2), (hu + 0.02, -0.01, z1 - 0.2), (hu + 0.02, -0.01, z1 - 0.12),
                   (hu, -0.01, z1 - 0.12)], STEEL, INK, 0.8, normal=(0, -1, 0))
    F.box3(p, -0.01, L + 0.01, -0.02, V, z1 - 0.04, z1, a['top'], 1.6, faces=('front', 'top', 'left', 'right'))


@kind('till', params={'colour': 'c', 'face': 's'}, defaults={'colour': (52, 54, 60), 'face': '+d'}, plan=True)
def till(p, img, cam, a, t):
    """A shop till on a counter (x, depth: its footprint; z: the counter top to the screen's top): a low base, a
    screen on a short neck tilted to the staff (`face`: the way the screen looks), and a card reader beside it."""
    F, L, V = _frame(a, '+d')
    pc = a['piece']
    z0, z1 = pc.z0, pc.z1
    col = a['colour']
    F.box3(p, 0, L, 0, V, z0, z0 + 0.07, col, 1.4)
    F.box3(p, L * 0.4, L * 0.6, V * 0.45, V * 0.6, z0 + 0.07, z0 + 0.16, dk(col, 0.9), 1.2)
    sc = [(0.02, V * 0.35, z0 + 0.16), (L - 0.02, V * 0.35, z0 + 0.16), (L - 0.02, V * 0.6, z1), (0.02, V * 0.6, z1)]
    back = [(0.02, V * 0.37, z0 + 0.16), (L - 0.02, V * 0.37, z0 + 0.16), (L - 0.02, V * 0.62, z1), (0.02, V * 0.62, z1)]
    if F.poly(p, sc, (34, 36, 42), INK, 1.4, normal=(0, -1, 0.4)):       # the bezel, the lit screen, its buttons
        def at(uf, vf):
            return (0.02 + (L - 0.04) * uf, V * (0.35 + 0.25 * vf), z0 + 0.16 + (z1 - z0 - 0.16) * vf)
        F.poly(p, [at(0.06, 0.08), at(0.94, 0.08), at(0.94, 0.92), at(0.06, 0.92)], (226, 236, 246), None, 1)
        for j in range(3):
            for i in range(3):
                F.poly(p, [at(0.1 + i * 0.28, 0.14 + j * 0.25), at(0.32 + i * 0.28, 0.14 + j * 0.25),
                           at(0.32 + i * 0.28, 0.32 + j * 0.25), at(0.1 + i * 0.28, 0.32 + j * 0.25)],
                       [GREGGS_BLUE, (70, 160, 90), (240, 170, 40)][(i + j) % 3], None, 1)
    else:
        F.poly(p, back, col, INK, 1.4)
    # the card reader on its stand
    F.box3(p, L + 0.03, L + 0.11, V * 0.3, V * 0.5, z0, z0 + 0.12, (40, 42, 46), 1.0)


# ================================================================================================ coffee and the oven
@kind('coffee machine', params={'colour': 'c', 'face': 's', 'cup': 'n'},
      defaults={'colour': (196, 200, 206), 'face': '-d', 'cup': 1}, plan=True)
def coffee_machine(p, img, cam, a, t):
    """A bean-to-cup coffee machine (x, depth: footprint; z: worktop to top): a brushed steel body, a dark hopper
    lid, a small blue touch screen, the dark spout bay with a white paper cup on the drip tray."""
    F, L, V = _frame(a, '-d')
    pc = a['piece']
    z0, z1 = pc.z0, pc.z1
    H = z1 - z0
    col = a['colour']
    F.box3(p, 0, L, 0, V, z0, z1 - 0.06, col, 1.8)
    F.box3(p, L * 0.15, L * 0.85, V * 0.2, V * 0.8, z1 - 0.06, z1, (50, 46, 44), 1.4)
    if not pc.sees(*F.W(0, 0, z0 + 0.1), *F.N(0, -1, 0)):
        return
    # the screen, the spout bay, the drip tray, the cup
    F.poly(p, [(L * 0.3, -0.005, z0 + H * 0.66), (L * 0.7, -0.005, z0 + H * 0.66), (L * 0.7, -0.005, z0 + H * 0.82),
               (L * 0.3, -0.005, z0 + H * 0.82)], (24, 26, 34), INK, 1.2)
    F.poly(p, [(L * 0.34, -0.008, z0 + H * 0.69), (L * 0.66, -0.008, z0 + H * 0.69), (L * 0.66, -0.008, z0 + H * 0.79),
               (L * 0.34, -0.008, z0 + H * 0.79)], (70, 150, 230), None, 1)
    F.poly(p, [(L * 0.2, -0.005, z0 + 0.04), (L * 0.8, -0.005, z0 + 0.04), (L * 0.8, -0.005, z0 + H * 0.55),
               (L * 0.2, -0.005, z0 + H * 0.55)], (44, 46, 52), INK, 1.4)
    F.poly(p, [(L * 0.42, -0.008, z0 + H * 0.5), (L * 0.58, -0.008, z0 + H * 0.5), (L * 0.56, -0.008, z0 + H * 0.44),
               (L * 0.44, -0.008, z0 + H * 0.44)], STEEL, INK, 1.0)
    F.box3(p, L * 0.15, L * 0.85, -0.04, V * 0.3, z0, z0 + 0.03, (90, 94, 100), 1.0)
    if a['cup']:
        paper_cup(p, F, L * 0.5, -0.02, z0 + 0.03, L * 0.1)


def paper_cup(p, F, u, v, z, half=0.05):
    """A white Greggs paper cup with its blue band, its foot's middle at local (u, v, z), facing the frame's lens
    side: the machine's own cup, and the same cup in the employee's hand or set down (Coplifting chat 8)."""
    F.poly(p, [(u - half, v, z), (u + half, v, z), (u + half * 1.3, v, z + 0.12), (u - half * 1.3, v, z + 0.12)],
           (246, 244, 238), INK, 1.0)
    F.poly(p, [(u - half * 1.15, v - 0.001, z + 0.05), (u + half * 1.15, v - 0.001, z + 0.05),
               (u + half * 1.2, v - 0.001, z + 0.08), (u - half * 1.2, v - 0.001, z + 0.08)], GREGGS_BLUE, None, 1)


class At(Face):
    """A local frame for a loose thing in the plan (Coplifting chat 8: a tray in the employee's hands, a cup set down):
    its middle at plan (x, d), turned `facing` (plan degrees, as a person's: 180 faces +d, 90 faces +x); u runs to its
    right, v forward, z is height. Drawn with any piece's lens (`pc`)."""

    def __init__(self, pc, x, d, facing=180.0):
        self.pc, self.face = pc, 'at'
        a = math.radians(facing)
        self.f = (math.sin(a), -math.cos(a))          # forward on the plan (x, d)
        self.r = (-math.cos(a), -math.sin(a))         # its right
        self.o = (x, d)
        self.len, self.v_len, self.box = 0.0, 0.0, (x, x, d, d)

    def W(self, u, v, z):
        return (self.o[0] + u * self.r[0] + v * self.f[0], z, self.o[1] + u * self.r[1] + v * self.f[1])

    def N(self, nu, nv, nz):
        return (nu * self.r[0] + nv * self.f[0], nz, nu * self.r[1] + nv * self.f[1])


TRAY_W, TRAY_D = 0.53, 0.4          # a holding oven tray (m): across the oven's opening, front to back
TRAY_ROLLS = [(-0.16 + 0.16 * i, -0.13 + 0.13 * r) for r in range(3) for i in range(3)]   # 9 rolls: (u, v) middles


def tray(p, F, z, rolls=None, cut=None):
    """One holding oven tray of sausage rolls in frame F (its middle at local u 0, v 0; z its floor): a dark steel
    sheet with a low rim and the display case's own sausage rolls on it (BAKE_KINDS, from Greggs' photo), far rows
    first. rolls: [(u, v)] where each roll's middle is (TRAY_ROLLS when None). cut: draw only the part with v below it
    (a tray half out of the oven: the rest is inside, behind the oven's front)."""
    hw, hd = TRAY_W / 2, TRAY_D / 2
    v1 = hd if cut is None else min(hd, cut)
    if v1 <= -hd:
        return
    F.box3(p, -hw, hw, -hd, v1, z, z + 0.012, (70, 72, 78), 1.0, faces=('front', 'left', 'right', 'top', 'back'))
    name, col, top, ln, dp, ht, shape = BAKE_KINDS[0]
    for u, v in sorted(rolls if rolls is not None else TRAY_ROLLS, key=lambda q: -F.dist(q[0], q[1], z)):
        if v + dp / 2 > v1:
            continue
        _bake(p, F, shape, col, top, u - ln / 2, v - dp / 2, ln, dp, z + 0.012, ht)


@kind('holding oven', params={'colour': 'c', 'face': 's', 'open': 'n', 'trays': 'n', 'glow': 'c'},
      defaults={'colour': (44, 46, 50), 'face': '-d', 'open': 0.0, 'trays': 3, 'glow': (246, 176, 92)}, plan=True)
def holding_oven(p, img, cam, a, t):
    """The heated holding oven the bakes are kept warm in (x, depth: footprint; z: worktop to top): a black steel
    cabinet, a lit warm inside with trays of sausage rolls on runners, a glass door with a steel handle that swings
    down (`open` 0 shut, 1 flat), and a small red light on the control strip."""
    F, L, V = _frame(a, '-d')
    pc = a['piece']
    z0, z1 = pc.z0, pc.z1
    H = z1 - z0
    col = a['colour']
    F.box3(p, 0, L, 0, V, z0, z1, col, 1.8, faces=('left', 'right', 'top', 'back'))
    if not pc.sees(*F.W(0, 0, z0 + 0.1), *F.N(0, -1, 0)):
        return
    # the front frame round the opening, the lit inside, the trays
    i0, i1, j0, j1 = 0.05, L - 0.05, z0 + 0.06, z1 - 0.12
    F.poly(p, [(0, 0, z0), (L, 0, z0), (L, 0, z1), (0, 0, z1)], col, INK, 1.8)
    HOLE[0] += 1                                  # R19: the lit inside is the doorway, not a panel: the solid room
    try:                                          # cuts it out of the front (hands reach in through it)
        F.poly(p, [(i0, 0.002, j0), (i1, 0.002, j0), (i1, 0.002, j1), (i0, 0.002, j1)], a['glow'], INK, 1.2)
    finally:
        HOLE[0] -= 1
    F.poly(p, [(i0, 0.004, j0), (i1, 0.004, j0), (i1, 0.004, j0 + 0.02), (i0, 0.004, j0 + 0.02)], dk(a['glow'], 0.8), None, 1)
    n = int(a['trays'])
    for k in range(n):
        z = j0 + 0.03 + k * (j1 - j0 - 0.06) / max(1, n)
        F.poly(p, [(i0 + 0.01, 0.006, z), (i1 - 0.01, 0.006, z), (i1 - 0.01, 0.006, z + 0.012), (i0 + 0.01, 0.006, z + 0.012)],
               STEEL, INK, 0.8)
        m = max(1, int((i1 - i0) / 0.12))
        for j in range(m):
            u = i0 + 0.02 + j * (i1 - i0 - 0.04) / m
            w = (i1 - i0 - 0.04) / m - 0.015
            F.poly(p, [(u, 0.007, z + 0.012), (u + w, 0.007, z + 0.012), (u + w, 0.007, z + 0.045), (u, 0.007, z + 0.045)],
                   (222, 158, 76), INK, 0.8)
    F.poly(p, [(0.02, -0.003, z1 - 0.1), (L - 0.02, -0.003, z1 - 0.1), (L - 0.02, -0.003, z1 - 0.02),
               (0.02, -0.003, z1 - 0.02)], (30, 30, 34), INK, 1.0)
    F.poly(p, [(L - 0.1, -0.005, z1 - 0.075), (L - 0.07, -0.005, z1 - 0.075), (L - 0.07, -0.005, z1 - 0.045),
               (L - 0.1, -0.005, z1 - 0.045)], (220, 40, 40), None, 1)
    # the door: glass in a steel frame, hinged at its foot, swinging down and out towards the lens
    ang = math.radians(90.0 * max(-1.0, min(1.0, a['open'])))   # below 0: swung OUT, onto the pavement (chat 12)
    hh = j1 - j0 + 0.04

    def dp(u, s):                                 # s 0 at the hinge to 1 at the top edge
        return (u, -0.01 - math.sin(ang) * hh * s, j0 - 0.02 + math.cos(ang) * hh * s)
    F.poly(p, [dp(i0 - 0.02, 0), dp(i1 + 0.02, 0), dp(i1 + 0.02, 1), dp(i0 - 0.02, 1)], None, STEEL, 2.2)
    F.poly(p, [dp(i0 + 0.05, 0.9), dp(i1 - 0.05, 0.9), dp(i1 - 0.05, 0.97), dp(i0 + 0.05, 0.97)], STEEL, INK, 1.0)
    _tint(img, cam, pc, F, [dp(i0, 0), dp(i1, 0), dp(i1, 1), dp(i0, 1)], (255, 240, 220), 0.1)   # warm glass, no slash


def oven_spots(pc, open_=0.0, trays=3):
    """Where the employee's hands go on the holding oven (Coplifting chat 8), as plan points (x, z, d), from the same
    numbers holding_oven draws with: 'handle' (the door's handle bar's middle at `open_`), 'hinge' (the door's
    hinge line's middle), 'top' (the top tray's middle at the front of its runner, its floor height), and the frame
    F itself (for trays drawn sliding out)."""
    F = Face(pc, '-d', 0.0, pc.x1 - pc.x0, (pc.d1 - pc.d0) if pc.d1 is not None else 0.0)
    L = pc.x1 - pc.x0
    i0, i1, j0, j1 = 0.05, L - 0.05, pc.z0 + 0.06, pc.z1 - 0.12
    hh = j1 - j0 + 0.04
    ang = math.radians(90.0 * max(0.0, min(1.0, open_)))
    n = int(trays)
    top = j0 + 0.03 + (n - 1) * (j1 - j0 - 0.06) / max(1, n) + 0.006 if n else None
    return {'handle': F.W(L / 2, -0.01 - math.sin(ang) * hh * 0.935, j0 - 0.02 + math.cos(ang) * hh * 0.935),
            'hinge': F.W(L / 2, -0.01, j0 - 0.02), 'top': None if top is None else F.W((i0 + i1) / 2, 0.0, top),
            'F': F, 'reach': hh * 0.935}


def machine_spots(pc):
    """Where hands go on a coffee machine (plan points (x, z, d)), from coffee_machine's own numbers: 'screen' (the
    touch screen's middle), 'cup' (the cup's foot on the drip tray), 'grip' (the cup's middle)."""
    F = Face(pc, '-d', 0.0, pc.x1 - pc.x0, (pc.d1 - pc.d0) if pc.d1 is not None else 0.0)
    L, H = pc.x1 - pc.x0, pc.z1 - pc.z0
    return {'screen': F.W(L * 0.5, -0.005, pc.z0 + H * 0.74), 'cup': F.W(L * 0.5, -0.02, pc.z0 + 0.03),
            'grip': F.W(L * 0.5, -0.02, pc.z0 + 0.09)}


# ================================================================================================ screens, shelf, logo
@kind('menu screen', params={'title': 's', 'word': 's', 'accent': 'c', 'face': 's', 'rows': 'n', 'picture': 's'},
      defaults={'title': 'Coffee', 'word': '', 'accent': (250, 214, 60), 'face': '-d', 'rows': 7, 'picture': 'cup'},
      plan=True)
def menu_screen(p, img, cam, a, t):
    """A digital menu board on a wall (x, z: its face; depth: the wall face it hangs on; `face` the way it looks):
    a black screen in a thin frame, a white title at the top left, rows of price lines, an accent word in colour on
    the right, and a picture under it (a coffee cup, a sausage roll, a bag of bakes)."""
    F, L, V = _frame(a, '-d')
    pc = a['piece']
    z0, z1 = pc.z0, pc.z1
    H = z1 - z0
    F.box3(p, 0, L, -0.05, 0, z0, z1, (30, 30, 34), 1.8, faces=('front', 'left', 'right', 'top'))
    if not pc.sees(*F.W(0, -0.05, z0), *F.N(0, -1, 0)):
        return
    v = -0.052
    F.poly(p, [(0.03, v, z0 + 0.03), (L - 0.03, v, z0 + 0.03), (L - 0.03, v, z1 - 0.03), (0.03, v, z1 - 0.03)],
           (14, 16, 30), None, 1)
    _text(img, cam, pc, F, a['title'], L * 0.25, v - 0.001, z1 - H * 0.16, L * 0.3, (240, 240, 236))
    n = int(a['rows'])
    for k in range(n):
        z = z1 - H * 0.32 - k * H * 0.55 / n
        F.poly(p, [(0.06, v - 0.001, z), (L * 0.32, v - 0.001, z), (L * 0.32, v - 0.001, z + 0.012),
                   (0.06, v - 0.001, z + 0.012)], (212, 214, 220), None, 1)
        F.poly(p, [(L * 0.37, v - 0.001, z), (L * 0.45, v - 0.001, z), (L * 0.45, v - 0.001, z + 0.012),
                   (L * 0.37, v - 0.001, z + 0.012)], (212, 214, 220), None, 1)
    if a['word']:
        _text(img, cam, pc, F, a['word'], L * 0.76, v - 0.001, z1 - H * 0.22, L * 0.38, a['accent'])
    pu, pz = L * 0.76, z0 + H * 0.33
    F.poly(p, [(pu - 0.16, v - 0.0015, z0 + 0.05), (pu + 0.16, v - 0.0015, z0 + 0.05), (pu + 0.16, v - 0.0015, pz + 0.14),
               (pu - 0.16, v - 0.0015, pz + 0.14)], (120, 80, 52), None, 1)      # the photo's warm table behind the food
    F.poly(p, [(pu - 0.16, v - 0.0016, z0 + 0.05), (pu + 0.16, v - 0.0016, z0 + 0.05), (pu + 0.16, v - 0.0016, z0 + 0.1),
               (pu - 0.16, v - 0.0016, z0 + 0.1)], (156, 110, 72), None, 1)
    if a['picture'] == 'cup':
        F.poly(p, [(pu - 0.06, v - 0.002, pz - 0.1), (pu + 0.06, v - 0.002, pz - 0.1), (pu + 0.08, v - 0.002, pz + 0.1),
                   (pu - 0.08, v - 0.002, pz + 0.1)], (246, 244, 238), INK, 1.0)
        F.poly(p, [(pu - 0.068, v - 0.003, pz - 0.02), (pu + 0.068, v - 0.003, pz - 0.02), (pu + 0.072, v - 0.003, pz + 0.03),
                   (pu - 0.072, v - 0.003, pz + 0.03)], GREGGS_BLUE, None, 1)
    else:
        for j, du in enumerate((-0.1, 0.0, 0.1)):
            F.poly(p, [(pu + du - 0.05, v - 0.002, pz - 0.05 + j * 0.02), (pu + du + 0.05, v - 0.002, pz - 0.05 + j * 0.02),
                       (pu + du + 0.05, v - 0.002, pz + 0.01 + j * 0.02), (pu + du - 0.05, v - 0.002, pz + 0.01 + j * 0.02)],
                   (224, 162, 80), INK, 1.0)


@kind('coffee shelf', params={'wood': 'c', 'band': 'c', 'text': 's', 'face': 's', 'bags': 'n'},
      defaults={'wood': (196, 150, 104), 'band': (30, 30, 34), 'text': 'Every coffee is freshly ground',
                'face': '-d', 'bags': 0}, plan=True)
def coffee_shelf(p, img, cam, a, t):
    """A wood-framed shelf unit on the back wall (x, z: its face; depth: from the wall out): a dark slogan band with
    white lettering along the top, one shelf of coffee bags (white and blue) under it, the wood frame round both."""
    F, L, V = _frame(a, '-d')
    pc = a['piece']
    z0, z1 = pc.z0, pc.z1
    H = z1 - z0
    w = a['wood']
    F.box3(p, 0, L, 0, V, z0, z1, w, 1.8, faces=('front', 'left', 'right', 'top'))
    if not pc.sees(*F.W(0, 0, z0), *F.N(0, -1, 0)):
        return
    F.poly(p, [(0.05, -0.002, z1 - H * 0.42), (L - 0.05, -0.002, z1 - H * 0.42), (L - 0.05, -0.002, z1 - 0.05),
               (0.05, -0.002, z1 - 0.05)], a['band'], INK, 1.2)
    if a['text']:
        _text(img, cam, pc, F, a['text'], L / 2, -0.003, z1 - H * 0.235, min(L * 0.8, 1.9), (244, 244, 240))
    F.poly(p, [(0.05, -0.002, z0 + 0.05), (L - 0.05, -0.002, z0 + 0.05), (L - 0.05, -0.002, z1 - H * 0.42 - 0.03),
               (0.05, -0.002, z1 - H * 0.42 - 0.03)], dk(w, 0.62), INK, 1.2)
    n = int(a['bags']) or max(1, int((L - 0.1) / 0.13))
    bh = min(0.22, (z1 - H * 0.42 - 0.03) - (z0 + 0.06) - 0.02)
    for k in range(n):
        u = 0.07 + k * (L - 0.14) / n
        bw = (L - 0.14) / n - 0.025
        c = (240, 240, 236) if k % 3 else (42, 66, 120)
        F.poly(p, [(u, -0.004, z0 + 0.06), (u + bw, -0.004, z0 + 0.06), (u + bw * 0.95, -0.004, z0 + 0.06 + bh),
                   (u + bw * 0.05, -0.004, z0 + 0.06 + bh)], c, INK, 1.0)
        F.poly(p, [(u + bw * 0.2, -0.005, z0 + 0.06 + bh * 0.35), (u + bw * 0.8, -0.005, z0 + 0.06 + bh * 0.35),
                   (u + bw * 0.8, -0.005, z0 + 0.06 + bh * 0.6), (u + bw * 0.2, -0.005, z0 + 0.06 + bh * 0.6)],
               GREGGS_BLUE if k % 3 else (240, 240, 236), None, 1)


@kind('logo', params={'colour': 'c', 'text': 's', 'face': 's'},
      defaults={'colour': GREGGS_BLUE, 'text': 'GREGGS', 'face': '+d'}, plan=True)
def logo(p, img, cam, a, t):
    """The shop's sign (x, z: its face; depth: the wall face it is fixed to): a blue panel, the four orange squares
    of the mark at its left and the name in bold white lettering."""
    F, L, V = _frame(a, '+d')
    pc = a['piece']
    z0, z1 = pc.z0, pc.z1
    H = z1 - z0
    F.box3(p, 0, L, -0.04, 0, z0, z1, a['colour'], 1.8, faces=('front', 'left', 'right', 'top'))
    if not pc.sees(*F.W(0, -0.04, z0), *F.N(0, -1, 0)):
        return
    s = H * 0.26
    cu, cz = H * 0.62, (z0 + z1) / 2
    for (du, dz) in ((-1, 1), (1, 1), (-1, -1), (1, -1)):
        u_, z_ = cu + du * (s / 2 + 0.006), cz + dz * (s / 2 + 0.006)
        F.poly(p, [(u_ - s / 2, -0.042, z_ - s / 2), (u_ + s / 2, -0.042, z_ - s / 2), (u_ + s / 2, -0.042, z_ + s / 2),
                   (u_ - s / 2, -0.042, z_ + s / 2)], GREGGS_ORANGE, None, 1)
    tw = L - H * 1.35
    _text(img, cam, pc, F, a['text'], H * 1.15 + tw / 2, -0.043, cz, tw * 0.94, (250, 250, 250))


# ================================================================================================ the chiller
LOAF_GONE = 1000       # chiller `gone`: one loaf out of a baguette basket (_basket), not the whole basket
BACK_GONE = 2000       # chiller `gone`: the product standing behind the front one (BACK_GONE + its index)
CHILLER_SHELVES = [  # (height of the shelf m, what stands on it)
    (0.32, 'water'), (0.64, 'salad'), (0.96, 'baguette'), (1.28, 'sandwich'), (1.52, 'drink')]
# (chat 14, Coplifting; Sam, 8 Dec: "The drink is a different shape to the item he picks up": the top shelf at 1.6 stood
#  the 0.24 m bottles 5 cm up into the 2.05 m fridge's 0.26 m header canopy, so their tops were hidden and the shelf's
#  drinks read short; at 1.52 their tops are 3 cm under it. The solid room (world.py THROUGH) checks it every frame.)
DRINK_COLOURS = [(240, 130, 30), (60, 140, 210), (200, 40, 50), (90, 170, 70), (250, 210, 60), (160, 90, 170)]


def chiller_items(a_or_piece, face=None):
    """Every product in a chiller as (index, kind, plan point (x, z, d) at its front middle): what a hand reaches for
    (the touching tool's target) and what `gone` takes away by index."""
    pc = a_or_piece['piece'] if isinstance(a_or_piece, dict) else a_or_piece
    a = a_or_piece if isinstance(a_or_piece, dict) else pc.args
    F, L, V = _frame(a, '+x')
    out = []
    for (u0, u1, v0, z, kind_, k) in _chiller_slots(L, V):
        out.append((k, kind_, F.W((u0 + u1) / 2, v0, z + 0.05)))
    return out


CARD_H = {'drink': 0.24, 'water': 0.26, 'sandwich': 0.13, 'baguette': 0.27, 'salad': 0.09}   # _card's heights (m)
LOAF_ROWS = [(0.26, 0.0), (0.16, 0.0), (0.06, 0.0), (0.21, 0.055), (0.11, 0.055)]       # _basket's loaves (dv, dz)


def chiller_grip(a_or_piece, g):
    """Where a hand closes on product g (a chiller index, or LOAF_GONE + basket * 10 + loaf): (kind, plan point
    (x, z, d)): a bottle, sandwich or salad box at the middle of the front one, a loaf at its middle in the basket."""
    pc = a_or_piece['piece'] if isinstance(a_or_piece, dict) else a_or_piece
    a = a_or_piece if isinstance(a_or_piece, dict) else pc.args
    F, L, V = _frame(a, '+x')
    back = g >= BACK_GONE
    g = g - BACK_GONE if back else g
    slot = (g - LOAF_GONE) // 10 if g >= LOAF_GONE else g
    u0, u1, v0, z, kind_, _ = next(s for s in _chiller_slots(L, V) if s[5] == slot)
    if g >= LOAF_GONE:
        dv, dz = LOAF_ROWS[(g - LOAF_GONE) % 10]
        return kind_, F.W((u0 + u1) / 2, v0 + dv, z + dz + 0.03)
    return kind_, F.W((u0 + u1) / 2, v0 + 0.05 + (0.14 if back else 0.0), z + CARD_H[kind_] * 0.5)


def _chiller_slots(L, V):
    """The products' places: (u0, u1, v front, shelf z, kind, index), shelf by shelf, left to right."""
    slots, k = [], 0
    width = {'water': 0.075, 'drink': 0.075, 'sandwich': 0.13, 'baguette': 0.36, 'salad': 0.16}
    for z, kind_ in CHILLER_SHELVES:
        w = width[kind_]
        n = max(1, int((L - 0.08) / (w + 0.02)))
        for j in range(n):
            u0 = 0.06 + j * (L - 0.12) / n
            slots.append((u0, u0 + w, 0.06, z, kind_, k))
            k += 1
    return slots


def _chiller_focus(a, item):
    """Where the prop sheet's close-up looks for one product (propsheet.py): the middle of its shelf."""
    F, L, V = _frame(a, '+x')
    z = next(zz for zz, k in CHILLER_SHELVES if k == item)
    return (*F.W(L / 2, 0.1, z + 0.12), 0.62)


@kind('chiller', params={'body': 'c', 'inside': 'c', 'header': 'c', 'face': 's', 'gone': 'nums', 'seed': 'n',
                         'bays': 'n', 'only': 's', 'deep': 'n'},
      defaults={'body': (52, 56, 64), 'inside': (226, 236, 242), 'header': GREGGS_BLUE, 'face': '+x', 'gone': (),
                'bays': 2, 'deep': 2}, plan=True,
      items=lambda: sorted({k for _, k in CHILLER_SHELVES}), focus=_chiller_focus)
def chiller(p, img, cam, a, t):
    """An open-front product fridge against a wall (x, depth: its footprint; z: floor to top; `face`: the way its open
    front looks): dark end panels, a blue header canopy with a lit strip, a pale lit inside, five shelves with white
    price strips, and its products facing out: bottles of water low down, salad boxes, baguettes in paper, sandwich
    wedges, bright drinks bottles at the top. `gone` lists products taken (by index, chiller_items)."""
    F, L, V = _frame(a, '+x')
    pc = a['piece']
    z0, z1 = pc.z0, pc.z1
    gone = {int(g) for g in (a['gone'] or ())}
    if int(a.get('deep', 2)) == 1:                     # stocked one deep (Coplifting chat 14, Sam: "two drinks overlaid":
        gone |= {s[5] + BACK_GONE for s in _chiller_slots(L, V) if s[4] != 'baguette'}   # one product per hand,
    body = a['body']                                   # and a take still empties its slot to the pale back wall)
    # the inside back and the base
    F.poly(p, [(0, V, z0), (L, V, z0), (L, V, z1), (0, V, z1)], a['inside'], INK, 1.6)
    F.box3(p, 0, L, 0, V, z0, 0.22, body, 1.6, faces=('front', 'top', 'left', 'right'))
    for k in range(6):                                 # the base's air grille
        u = 0.05 + k * (L - 0.1) / 6
        F.poly(p, [(u, -0.004, 0.06), (u + (L - 0.1) / 6 - 0.03, -0.004, 0.06), (u + (L - 0.1) / 6 - 0.03, -0.004, 0.16),
                   (u, -0.004, 0.16)], dk(body, 0.6), None, 1, normal=(0, -1, 0))
    nb = int(a['bays'])
    # far end panel first (the one the lens is not beside)
    left_far = F.dist(0, 0, 1) > F.dist(L, 0, 1)
    ends = [(0, -0.04), (L, L + 0.04)] if left_far else [(L, L + 0.04), (0, -0.04)]
    def end_panel(u0, u1):                             # glass end panels in a dark frame: the products show
        lo, hi = min(u0, u1), max(u0, u1)              # through from an angle, as on a real multideck
        um = (lo + hi) / 2
        F.poly(p, [(um, -0.02, 0.22), (um, V, 0.22), (um, V, z1 - 0.26), (um, -0.02, z1 - 0.26)], None, INK, 1.6)
        F.box3(p, lo, hi, -0.02, 0.02, z0, z1, body, 1.4, faces=('front', 'left', 'right'))
        _tint(img, cam, pc, F, [(um, 0.0, 0.22), (um, V, 0.22), (um, V, z1 - 0.26), (um, 0.0, z1 - 0.26)], alpha=0.12)
    end_panel(*ends[0])
    slots = _chiller_slots(L, V)
    for zs, kind_ in CHILLER_SHELVES:
        F.poly(p, [(0, 0.02, zs), (L, 0.02, zs), (L, V, zs), (0, V, zs)], mix(a['inside'], (140, 150, 160), 0.3), INK, 1.2)
        row = [s for s in slots if s[3] == zs and not (s[5] in gone and (s[5] + BACK_GONE in gone or s[4] == 'baguette'))
               and a.get('only') in (None, s[4])]
        row.sort(key=lambda s: -F.dist((s[0] + s[1]) / 2, s[2], zs))
        for (u0, u1, v0, z, kk, idx) in row:
            _product(p, F, kk, u0, u1, v0, V, z, idx, gone)
        F.poly(p, [(0, 0.0, zs - 0.035), (L, 0.0, zs - 0.035), (L, 0.0, zs + 0.005), (0, 0.0, zs + 0.005)],
               (244, 244, 240), INK, 1.0)
        for b in range(nb):                            # the price tickets on the strip
            for j in range(4):
                u = (b + (j + 0.5) / 4) * L / nb
                F.poly(p, [(u - 0.02, -0.002, zs - 0.03), (u + 0.02, -0.002, zs - 0.03), (u + 0.02, -0.002, zs),
                           (u - 0.02, -0.002, zs)], (250, 210, 60) if (j + b) % 2 else (230, 80, 70), None, 1)
    # the header canopy with its lit strip, the near end panel last
    F.box3(p, -0.04, L + 0.04, -0.1, V, z1 - 0.26, z1, a['header'], 1.8, faces=('front', 'left', 'right', 'top', 'bottom'))
    F.poly(p, [(0, -0.101, z1 - 0.22), (L, -0.101, z1 - 0.22), (L, -0.101, z1 - 0.19), (0, -0.101, z1 - 0.19)],
           GREGGS_ORANGE, None, 1, normal=(0, -1, 0))
    F.poly(p, [(0, -0.1, z1 - 0.26), (L, -0.1, z1 - 0.26), (L, 0.2, z1 - 0.26), (0, 0.2, z1 - 0.26)],
           (250, 250, 236), INK, 1.0, normal=(0, 0, -1))
    for b in range(1, nb):                             # a thin front post between the bays (the shelves run on)
        u = b * L / nb
        F.box3(p, u - 0.012, u + 0.012, -0.01, 0.03, 0.22, z1 - 0.26, body, 1.0, faces=('front', 'left', 'right'))
    end_panel(*ends[1])


def _product(p, F, kind_, u0, u1, v0, V, z, idx, gone=()):
    """One product as a flat picture standing on its shelf and turned to face the lens (Sam, 7 Dec: "drawn in a 2D way
    that works for this perspective (currently we see wafer thin waters)"): its true width and height at its
    distance, so a bottle seen from the fridge's side is still a whole bottle, the row overlapping like real stock.
    A second one stands behind each (drawn first)."""
    pc = F.pc
    if kind_ == 'baguette':                            # Sam's photo (references/coplifting/bakes/greggs-baguettes-
        _basket(p, F, u0, u1, v0, z, idx, gone)        # sam.jpg): a wire basket of baguettes lying along the shelf
        return
    for dv in (0.14, 0.0):
        if (idx + BACK_GONE if dv else idx) in gone:   # taken: the front one (its index), the one behind (BACK_GONE +)
            continue
        x, zz, d = F.W((u0 + u1) / 2, v0 + 0.05 + dv, z)
        cd = pc.cam_d(x, d)
        if cd < 0.2:
            continue
        X, Y = pc.P(x, zz, d)
        k = pc.L.ppm(cd) / pc.k                        # local units per metre at this distance
        _card(p, kind_, X, Y, k, idx + (7 if dv else 0))


def _baguette(p, pc, F, u0, u1, v, z, idx):
    """A Greggs baguette in its clear wrap, lying on its side along the shelf: a long loaf (golden crust, slashes, the filling at
    its seam), a clear film round it with a shine, and the paper label band round its middle."""
    ends = []                                          # its length along the shelf, its height facing the lens
    for u in (u0, u1):
        x, zz, d = F.W(u, v, z)
        cd = pc.cam_d(x, d)
        if cd < 0.2:
            return
        ends.append((pc.P(x, zz, d), pc.L.ppm(cd) / pc.k))
    (A, ka), (B, kb) = ends

    def band(t0, t1, h0, h1):                          # the loaf's side between fractions t0..t1, heights h0..h1 m
        P0 = (A[0] + (B[0] - A[0]) * t0, A[1] + (B[1] - A[1]) * t0)
        P1 = (A[0] + (B[0] - A[0]) * t1, A[1] + (B[1] - A[1]) * t1)
        k0, k1 = ka + (kb - ka) * t0, ka + (kb - ka) * t1
        return [(P0[0], P0[1] - h0 * k0), (P1[0], P1[1] - h0 * k1), (P1[0], P1[1] - h1 * k1), (P0[0], P0[1] - h1 * k0)]
    def capsule(t0, t1, h0, h1, n=6):                  # the loaf's outline with round ends (as in Sam's photo)
        P0 = (A[0] + (B[0] - A[0]) * t0, A[1] + (B[1] - A[1]) * t0)
        P1 = (A[0] + (B[0] - A[0]) * t1, A[1] + (B[1] - A[1]) * t1)
        k0, k1 = ka + (kb - ka) * t0, ka + (kb - ka) * t1
        r0, r1, m0, m1 = (h1 - h0) / 2 * k0, (h1 - h0) / 2 * k1, (h0 + h1) / 2 * k0, (h0 + h1) / 2 * k1
        side = 1 if P1[0] >= P0[0] else -1
        pts = []
        for i in range(n + 1):                         # the far end's cap, then the near end's
            t_ = math.pi / 2 - math.pi * i / n
            pts.append((P1[0] + side * r1 * 0.7 * math.cos(t_), P1[1] - m1 - r1 * math.sin(t_)))
        for i in range(n + 1):
            t_ = -math.pi / 2 - math.pi * i / n
            pts.append((P0[0] + side * r0 * 0.7 * math.cos(t_), P0[1] - m0 - r0 * math.sin(t_)))
        return pts
    p.poly(capsule(0.06, 0.94, 0.004, 0.064), (226, 168, 92), INK, 1.0)          # the golden loaf
    p.poly(band(0.1, 0.9, 0.03, 0.04), [(120, 170, 80), (230, 150, 140), (240, 210, 120)][idx % 3], None, 1)  # filling
    for t_ in (0.25, 0.45, 0.65):
        p.poly(band(t_, t_ + 0.04, 0.048, 0.058), (190, 128, 62), None, 1)       # the crust's slashes
    p.poly(band(0.15, 0.8, 0.054, 0.06), (252, 240, 220), None, 1)              # its shine through the film
    p.poly(capsule(0.03, 0.97, 0.0, 0.07), None, (170, 186, 196), 0.9)          # the clear film round it


def _basket(p, F, u0, u1, v0, z, idx, gone=()):
    """A wire basket tilted forward on the shelf, a pile of wrapped baguettes in it (three below, two on top, each
    lying along the shelf), its front wires over them and a dark price tag clipped to its front edge. A loaf taken
    one at a time: LOAF_GONE + the basket's index * 10 + the loaf (0-4; 3 and 4 on top) in the chiller's `gone`."""
    wire = (70, 72, 78)
    vb, ht = v0 + 0.32, 0.11
    F.poly(p, [(u0, vb, z), (u1, vb, z), (u1, vb, z + ht + 0.04), (u0, vb, z + ht + 0.04)], None, wire, 1.0)
    for k in range(1, 8):                              # the back and floor wires
        uu = u0 + (u1 - u0) * k / 8
        F.poly(p, [(uu, v0, z + 0.003), (uu, vb, z + 0.003)], None, wire, 0.6)
    for j, (dv, dz) in enumerate(LOAF_ROWS):                # far rows first, the top pair last
        if LOAF_GONE + idx * 10 + j in gone:
            continue
        sh = 0.012 * ((j * 7 + idx) % 3)
        _baguette(p, F.pc, F, u0 + 0.015 + sh, u1 - 0.03 + sh, v0 + dv, z + 0.004 + dz, idx * 5 + j)
    for k in range(5):                                 # the front wires
        uu = u0 + (u1 - u0) * k / 4
        F.poly(p, [(uu, v0, z), (uu, v0, z + ht), (uu + 0.002, v0, z + ht), (uu + 0.002, v0, z)], None, wire, 0.7)
    F.poly(p, [(u0, v0, z + ht), (u1, v0, z + ht)], None, wire, 1.2)
    F.poly(p, [(u0, v0, z + 0.04), (u1, v0, z + 0.04)], None, wire, 0.7)
    tu = (u0 + u1) / 2
    F.poly(p, [(tu - 0.05, v0 - 0.01, z + 0.0), (tu + 0.05, v0 - 0.01, z + 0.0), (tu + 0.05, v0 - 0.01, z + 0.06),
               (tu - 0.05, v0 - 0.01, z + 0.06)], (40, 42, 48), INK, 0.8)
    F.poly(p, [(tu, v0 - 0.012, z + 0.03), (tu + 0.04, v0 - 0.012, z + 0.03), (tu + 0.04, v0 - 0.012, z + 0.055),
               (tu, v0 - 0.012, z + 0.055)], (244, 244, 240), None, 1)


def _card(p, kind_, X, Y, k, idx):
    """The product's front-on picture, its foot's middle at (X, Y), k units a metre."""
    rnd = random.Random(idx * 31 + 7)

    def R(x0, y0, x1, y1):                             # a rectangle in metres from the foot's middle (y up)
        return [(X + x0 * k, Y - y0 * k), (X + x1 * k, Y - y0 * k), (X + x1 * k, Y - y1 * k), (X + x0 * k, Y - y1 * k)]
    if kind_ in ('drink', 'water'):
        w, h = 0.07, (0.24 if kind_ == 'drink' else 0.26)
        c = DRINK_COLOURS[idx % len(DRINK_COLOURS)] if kind_ == 'drink' else (196, 226, 246)
        body = [(X - w / 2 * k, Y), (X + w / 2 * k, Y), (X + w / 2 * k, Y - h * 0.68 * k), (X + w * 0.18 * k, Y - h * 0.84 * k),
                (X + w * 0.18 * k, Y - h * 0.95 * k), (X - w * 0.18 * k, Y - h * 0.95 * k), (X - w * 0.18 * k, Y - h * 0.84 * k),
                (X - w / 2 * k, Y - h * 0.68 * k)]
        p.poly(body, c, INK, 1.0)
        p.poly(R(-w / 2, h * 0.3, w / 2, h * 0.55), (250, 250, 246) if kind_ == 'drink' else GREGGS_BLUE, INK, 0.7)
        p.poly(R(-w * 0.2, h * 0.94, w * 0.2, h), (240, 240, 236) if kind_ == 'water' else dk(c, 0.65), INK, 0.8)
        if kind_ == 'water':
            p.poly(R(-w * 0.32, h * 0.08, -w * 0.18, h * 0.6), (236, 246, 252), None, 1)
    elif kind_ == 'sandwich':                          # a wedge pack on its end: the triangle of bread and filling
        w, h = 0.12, 0.13
        p.poly([(X - w / 2 * k, Y), (X + w / 2 * k, Y), (X + w / 2 * k, Y - h * k)], (238, 222, 184), INK, 1.0)
        fill = [(236, 200, 110), (206, 110, 80), (120, 170, 80)][idx % 3]
        p.poly([(X - w * 0.18 * k, Y - 0.012 * k), (X + w * 0.38 * k, Y - 0.012 * k), (X + w * 0.38 * k, Y - h * 0.68 * k)],
               fill, None, 1)
        p.poly([(X - w / 2 * k, Y), (X + w / 2 * k, Y), (X + w / 2 * k, Y - h * k)], None, (120, 140, 150), 1.2)
        p.poly(R(-w / 2, 0.0, w / 2, 0.025), GREGGS_BLUE, INK, 0.8)
    elif kind_ == 'baguette':                          # a paper bag standing up, the loaf's end out of the top
        w, h = 0.08, 0.27
        p.poly([(X - w * 0.25 * k, Y - (h - 0.03) * k), (X + w * 0.3 * k, Y - (h - 0.03) * k),
                (X + w * 0.22 * k, Y - (h + 0.05) * k), (X - w * 0.2 * k, Y - (h + 0.05) * k)], (210, 150, 76), INK, 1.0)
        p.poly(R(-w / 2, 0.0, w / 2, h - 0.02), (240, 230, 206), INK, 1.0)
        p.poly(R(-w / 2, h * 0.45, w / 2, h * 0.56), GREGGS_BLUE, None, 1)
    else:                                              # a salad box: a clear tub of greens and tomato, a blue lid
        w, h = 0.15, 0.09
        p.poly([(X - w / 2 * k, Y), (X + w / 2 * k, Y), (X + w * 0.54 * k, Y - h * k), (X - w * 0.54 * k, Y - h * k)],
               (214, 236, 214), INK, 1.0)
        for j in range(5):
            cx = X + (-w * 0.38 + j * w * 0.19) * k
            cy = Y - (0.03 + rnd.uniform(0, 0.02)) * k
            p.ell(cx, cy, 0.022 * k, 0.018 * k, (90, 160, 70) if j % 2 == 0 else (210, 60, 50), None, 1)
        p.poly(R(-w * 0.56, h, w * 0.56, h + 0.018), (70, 120, 180), INK, 1.0)


# ================================================================================================ tables and chairs
@kind('cafe table', params={'top': 'c', 'leg': 'c', 'height': 'n'},
      defaults={'top': (150, 104, 66), 'leg': (40, 42, 46), 'height': 0.74}, plan=True)
def cafe_table(p, img, cam, a, t):
    """A small café table (x, depth: the top's footprint): a wood top on one dark post and a cross foot."""
    pc = a['piece']
    x0, x1, d0, d1 = pc.x0, pc.x1, pc.d0, pc.d1
    h = a['height']
    xm, dm = (x0 + x1) / 2, (d0 + d1) / 2
    F = Face(pc, '+d', 0, x1 - x0, d1 - d0)
    # the foot, the post, the top (far to near is the order they stack)
    for (ax0, ax1, ad0, ad1) in ((xm - 0.24, xm + 0.24, dm - 0.03, dm + 0.03), (xm - 0.03, xm + 0.03, dm - 0.24, dm + 0.24)):
        _pbox(p, pc, ax0, ax1, 0.0, 0.03, ad0, ad1, a['leg'])
    _pbox(p, pc, xm - 0.03, xm + 0.03, 0.03, h - 0.03, dm - 0.03, dm + 0.03, a['leg'])
    _pbox(p, pc, x0, x1, h - 0.03, h, d0, d1, a['top'])


def _pbox(p, pc, x0, x1, z0, z1, d0, d1, col, lw=1.4):
    """A plan box (x, z, depth ranges): the faces the lens sees."""
    F = {'top': ([(x0, z1, d0), (x1, z1, d0), (x1, z1, d1), (x0, z1, d1)], (0, 1, 0), mix(col, (255, 255, 255), 0.12)),
         'bottom': ([(x0, z0, d0), (x1, z0, d0), (x1, z0, d1), (x0, z0, d1)], (0, -1, 0), dk(col, 0.7)),
         'left': ([(x0, z0, d0), (x0, z1, d0), (x0, z1, d1), (x0, z0, d1)], (-1, 0, 0), dk(col, 0.8)),
         'right': ([(x1, z0, d0), (x1, z1, d0), (x1, z1, d1), (x1, z0, d1)], (1, 0, 0), dk(col, 0.8)),
         'back': ([(x0, z0, d1), (x1, z0, d1), (x1, z1, d1), (x0, z1, d1)], (0, 0, 1), dk(col, 0.9)),
         'front': ([(x0, z0, d0), (x1, z0, d0), (x1, z1, d0), (x0, z1, d0)], (0, 0, -1), col)}
    for name in ('bottom', 'back', 'left', 'right', 'front', 'top'):
        pts, n, c = F[name]
        if pc.sees(*pts[0], *n):
            q = pc.poly3(pts)
            if q:
                p.poly(q, c, INK, lw)


@kind('cafe chair', params={'colour': 'c', 'leg': 'c', 'face': 's'},
      defaults={'colour': GREGGS_BLUE, 'leg': (40, 42, 46), 'face': '+d'}, plan=True)
def cafe_chair(p, img, cam, a, t):
    """A café chair (x, depth: its footprint; `face`: the way a sitter on it looks): four thin legs, a seat at
    0.46 m, a back 0.4 m tall at the side away from its face."""
    F, L, V = _frame(a, '+d')
    pc = a['piece']
    col, leg = a['colour'], a['leg']
    sz = 0.46
    parts = []
    for (u, v) in ((0.03, 0.03), (L - 0.03, 0.03), (0.03, V - 0.03), (L - 0.03, V - 0.03)):
        parts.append((F.dist(u, v, 0.2), 'leg', (u - 0.015, u + 0.015, v - 0.015, v + 0.015, 0, sz - 0.03, leg)))
    parts.append((F.dist(L / 2, V / 2, sz), 'seat', (0, L, 0, V, sz - 0.03, sz, col)))
    parts.append((F.dist(L / 2, V - 0.02, sz + 0.25), 'back', (0, L, V - 0.035, V, sz + 0.05, sz + 0.42, col)))
    parts.append((F.dist(L / 2, V - 0.02, sz + 0.02), 'post', (0.04, L - 0.04, V - 0.03, V - 0.01, sz, sz + 0.06, leg)))
    for _, _, (u0, u1, v0, v1, z0, z1, c) in sorted(parts, key=lambda q: -q[0]):
        F.box3(p, u0, u1, v0, v1, z0, z1, c, 1.2, faces=('front', 'back', 'left', 'right', 'top', 'bottom'))


# ================================================================================================ ceiling, floor, slats
@kind('ceiling dome', params={'r': 'n', 'colour': 'c', 'type': 's'},
      defaults={'r': 0.08, 'colour': (250, 248, 236), 'type': 'light'}, plan=True)
def ceiling_dome(p, img, cam, a, t):
    """A round fitting on the ceiling (at X Z: its middle on the plan, Z the ceiling's height; depth its plan depth):
    type 'light', a flush downlight (a white ring, a glowing middle); 'cctv', a CCTV camera's smoked dome under a white
    collar."""
    pc = a['piece']
    x, zc, d = pc.x0, pc.z0, pc.d0
    r = a['r']

    def ring(rr, z, n=20):
        return [(x + rr * math.cos(2 * math.pi * k / n), z, d + rr * math.sin(2 * math.pi * k / n)) for k in range(n)]
    if a['type'] == 'cctv':
        q = pc.poly3(ring(r, zc - 0.005))
        if q:
            p.poly(q, (240, 240, 236), INK, 1.2)
        for k in range(4):                         # the dome: rings stepping down and in
            rr = r * 0.85 * math.cos(k * math.pi / 8)
            z = zc - 0.02 - r * 0.85 * math.sin(k * math.pi / 8)
            q = pc.poly3(ring(rr, z))
            if q:
                p.poly(q, mix((46, 48, 56), (90, 96, 110), k / 4), INK if k == 0 else None, 1.2)
        return
    q = pc.poly3(ring(r, zc - 0.003))
    if q:
        p.poly(q, (226, 226, 222), INK, 1.0)
    q = pc.poly3(ring(r * 0.7, zc - 0.004))
    if q:
        p.poly(q, a['colour'], None, 1)


@kind('floor tiles', params={'colour': 'c', 'joint': 'c', 'every': 'n'},
      defaults={'colour': (196, 192, 186), 'joint': (170, 166, 160), 'every': 0.6}, plan=True)
def floor_tiles(p, img, cam, a, t):
    """Tile joints on a floor (x, depth: the area; z its height): lines `every` m both ways."""
    pc = a['piece']
    x0, x1, d0, d1, z = pc.x0, pc.x1, pc.d0, pc.d1, pc.z0 + 0.002
    e = a['every']
    w = 0.012
    x = x0 + e
    while x < x1 - 1e-3:
        q = pc.poly3([(x - w, z, d0), (x + w, z, d0), (x + w, z, d1), (x - w, z, d1)])
        if q:
            p.poly(q, a['joint'], None, 1)
        x += e
    d = d0 + e
    while d < d1 - 1e-3:
        q = pc.poly3([(x0, z, d - w), (x1, z, d - w), (x1, z, d + w), (x0, z, d + w)])
        if q:
            p.poly(q, a['joint'], None, 1)
        d += e


@kind('slats', params={'colour': 'c', 'line colour': 'c', 'every': 'n', 'face': 's'},
      defaults={'colour': (186, 142, 96), 'line colour': (150, 108, 70), 'every': 0.09, 'face': '-d'}, plan=True)
def slats(p, img, cam, a, t):
    """Wood slat cladding on a wall (x or depth along the wall, z: its height; `face` the way the wall looks): a wood
    panel ruled with upright grooves `every` m."""
    F, L, V = _frame(a, '-d')
    pc = a['piece']
    z0, z1 = pc.z0, pc.z1
    if not F.poly(p, [(0, 0, z0), (L, 0, z0), (L, 0, z1), (0, 0, z1)], a['colour'], INK, 1.6, normal=(0, -1, 0)):
        return
    u = a['every']
    while u < L - 1e-3:
        F.poly(p, [(u - 0.006, -0.001, z0), (u + 0.006, -0.001, z0), (u + 0.006, -0.001, z1), (u - 0.006, -0.001, z1)],
               a['line colour'], None, 1)
        u += a['every']
