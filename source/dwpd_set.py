"""DWP'd: the Jobcentre Plus desk area, built once in 3D from the plan (source/dwpd_plan.py) and seen through any
camera (sets.Cam). Sam's photos references/dwpd/01-02: grey desk top, perforated steel modesty panel, round chrome
leg, blue cantilever chairs on chrome tubes, black monitor, frosted glass divider in an aluminium frame, carpet
tiles, strip lights in a white grid ceiling, windows with vertical blinds, more desks behind.

MAP
  room(img, cam) ........ floor tiles, walls, windows and blinds, ceiling and strip lights, the desks behind
  desk_parts() .......... the desk: top, modesty panel (perforated), chrome leg, end panel (sets.Face parts)
  on_desk(img, cam) ..... monitor, keyboard, mouse, papers, phone
  divider(img, cam) ..... the frosted glass divider (see-through: drawn on a layer, 0.72 strong)
  bin_parts() ........... the waste paper bin (mesh)
  two_shot(t) ........... the wide two-shot with both seated (the board's frame until the film's moves exist)
"""
import math
import os
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sets as S              # noqa: E402
import dwpd_plan as PL         # noqa: E402
from ink import INK            # noqa: E402

GREY_TOP = (204, 208, 212)
GREY_EDGE = (150, 156, 162)
PANEL = (178, 182, 188)
HOLE = (92, 96, 104)
CHROME = (206, 210, 216)
CARPET = (128, 122, 112)
CARPET_B = (120, 115, 106)
WALL = (228, 224, 212)
CEIL = (238, 238, 234)
LIGHT = (252, 252, 240)
BLUE = (58, 92, 168)
BLUE_TOP = (78, 112, 186)
BLACK = (30, 30, 34)
GREEN = (0, 122, 90)


def _rot(x, z, yaw):
    a = math.radians(yaw)
    return x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)


def _at(thing, dx, dz):
    """A point in a thing's own frame (x across it, z the way it faces) to the plan."""
    t = PL.THINGS[thing]
    rx, rz = _rot(dx, dz, t.get('facing', 0))
    return t['at'][0] + rx, t['at'][1] + rz


# ------------------------------------------------------------------------------------------------ the room
def room(img, cam):
    p = S.pen(img)
    x0, z0, x1, z1 = PL.ROOMS['jobcentre']
    H = PL.CEIL
    cam.poly(p, [(x0, H, z0), (x1, H, z0), (x1, H, z1), (x0, H, z1)], CEIL, None)
    for gx in range(int(x0), int(x1) + 1):                       # the ceiling grid (0.6 m tiles)
        cam.line(p, [(gx * 0.6, H, z0), (gx * 0.6, H, z1)], (206, 206, 202), 1.5)
    gz = z0
    while gz <= z1:
        cam.line(p, [(x0, H, gz), (x1, H, gz)], (206, 206, 202), 1.5)
        gz += 0.6
    for lx in (-3.0, -0.6, 1.8):                                # strip lights, in rows
        for lz in (-0.6, 1.2, 3.0):
            q = [(lx - 0.6, H - 0.01, lz - 0.15), (lx + 0.6, H - 0.01, lz - 0.15), (lx + 0.6, H - 0.01, lz + 0.15),
                 (lx - 0.6, H - 0.01, lz + 0.15)]
            cam.poly(p, q, LIGHT, (170, 170, 164), 1.6)
    # the four walls (a box seen from inside: they never overlap on screen)
    cam.poly(p, [(x0, 0, z1), (x1, 0, z1), (x1, H, z1), (x0, H, z1)], WALL, INK, 2.0)
    cam.poly(p, [(x0, 0, z0), (x0, 0, z1), (x0, H, z1), (x0, H, z0)], S.dk(WALL, 0.92), INK, 2.0)
    cam.poly(p, [(x1, 0, z0), (x1, 0, z1), (x1, H, z1), (x1, H, z0)], S.dk(WALL, 0.95), INK, 2.0)
    cam.poly(p, [(x0, 0, z0), (x1, 0, z0), (x1, H, z0), (x0, H, z0)], S.dk(WALL, 0.97), INK, 2.0)
    _east_wall(img, cam, p, x1 - 0.02)
    for name, o in PL.OPENINGS.items():
        _window(img, cam, p, o)
    _notice(img, cam, p)
    # the floor: carpet tiles, every other one laid across (they read as a chequer in photo 1)
    cam.poly(p, [(x0, 0, z0), (x1, 0, z0), (x1, 0, z1), (x0, 0, z1)], CARPET, None)
    for i in range(int((x1 - x0) / 0.5)):
        for k in range(int((z1 - z0) / 0.5)):
            if (i + k) % 2:
                a, b = x0 + i * 0.5, z0 + k * 0.5
                cam.poly(p, [(a, 0, b), (a + 0.5, 0, b), (a + 0.5, 0, b + 0.5), (a, 0, b + 0.5)], CARPET_B, None)
    for i in range(int((x1 - x0) / 0.5) + 1):
        cam.line(p, [(x0 + i * 0.5, 0, z0), (x0 + i * 0.5, 0, z1)], (112, 106, 98), 1.0)
    for k in range(int((z1 - z0) / 0.5) + 1):
        cam.line(p, [(x0, 0, z0 + k * 0.5), (x1, 0, z0 + k * 0.5)], (112, 106, 98), 1.0)
    cam.line(p, [(x0, 0.0, z1), (x1, 0.0, z1)], INK, 2.0)
    cam.line(p, [(x0, 0.0, z0), (x0, 0.0, z1)], INK, 2.0)
    _back_desks(img, cam, p)


def _window(img, cam, p, o):
    """A window with vertical blinds half open: slats with the car park's trees in the gaps (rule 2)."""
    axis, v = o['wall']
    a0, a1 = o['span']
    y0, y1 = o['sill'], o['head']
    pt = (lambda a, y: (v + 0.02, y, a)) if axis == 'x' else (lambda a, y: (a, y, v - 0.02))
    cam.poly(p, [pt(a0, y0), pt(a1, y0), pt(a1, y1), pt(a0, y1)], (176, 200, 214), INK, 2.0)     # sky
    cam.poly(p, [pt(a0, y0), pt(a1, y0), pt(a1, y0 + 0.55), pt(a0, y0 + 0.55)], (92, 128, 84), None)   # trees
    a = a0
    k = 0
    while a < a1 - 0.05:                                           # the slats (0.09 wide, small gaps)
        b = min(a1, a + 0.09)
        cam.poly(p, [pt(a, y0 + 0.02), pt(b - 0.03, y0 + 0.02), pt(b - 0.03, y1 - 0.06), pt(a, y1 - 0.06)],
                 (238, 236, 228) if k % 2 else (230, 228, 220), None)
        a += 0.12
        k += 1
    cam.poly(p, [pt(a0, y1 - 0.08), pt(a1, y1 - 0.08), pt(a1, y1), pt(a0, y1)], (210, 210, 206), INK, 1.6)
    for a in (a0, a1):
        cam.line(p, [pt(a, y0), pt(a, y1)], INK, 2.0)


def _notice(img, cam, p):
    """The Jobcentre Plus sign and a noticeboard on the north wall (Jobcentre detailing, Sam 2 Dec); placed by the
    plan (PL.SIGN, PL.BOARD: Sam, 3 Dec, the sign on the right and wholly readable in the two-shot)."""
    z = PL.ROOMS['jobcentre'][3] - 0.02
    (x0, x1), (y0, y1) = PL.SIGN['x'], PL.SIGN['y']
    h = y1 - y0
    cam.poly(p, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], (250, 250, 248), INK, 2.0)
    g = h - 0.1
    cam.poly(p, [(x0 + 0.05, y0 + 0.05, z), (x0 + 0.05 + g, y0 + 0.05, z), (x0 + 0.05 + g, y1 - 0.05, z),
                 (x0 + 0.05, y1 - 0.05, z)], GREEN, None)
    _text(img, cam, 'Jobcentre Plus', (x0 + 0.12 + g, y0 + h * 0.8, z), (x1 - 0.04, y0 + h * 0.2, z), GREEN)
    (bx, _), (by, _) = PL.BOARD['x'], PL.BOARD['y']
    cam.poly(p, [(bx, by, z), (bx + 1.1, by, z), (bx + 1.1, by + 0.5, z), (bx, by + 0.5, z)], (186, 150, 106), INK, 2.0)
    for i, (a, b, c) in enumerate(((0.08, 0.1, (250, 250, 246)), (0.36, 0.17, (240, 236, 170)),
                                   (0.68, 0.07, (250, 250, 246)))):
        a, b = bx + a, by + b
        cam.poly(p, [(a, b, z - 0.005), (a + 0.24, b, z - 0.005), (a + 0.24, b + 0.3, z - 0.005), (a, b + 0.3, z - 0.005)],
                 c, (120, 110, 90), 1.2)


def _east_wall(img, cam, p, x):
    """Behind her in her single: a staff door, a Universal Credit poster and a water cooler (Jobcentre detailing)."""
    cam.poly(p, [(x, 0, 2.6), (x, 0, 3.6), (x, 2.1, 3.6), (x, 2.1, 2.6)], (150, 156, 164), INK, 2.0)
    cam.poly(p, [(x - 0.005, 1.0, 2.75), (x - 0.005, 1.0, 2.85), (x - 0.005, 1.03, 2.85), (x - 0.005, 1.03, 2.75)],
             CHROME, INK, 1.2)
    cam.poly(p, [(x, 1.0, 2.0), (x, 1.0, 2.5), (x, 1.75, 2.5), (x, 1.75, 2.0)], (255, 255, 255), INK, 2.0)
    cam.poly(p, [(x - 0.004, 1.5, 2.04), (x - 0.004, 1.5, 2.46), (x - 0.004, 1.71, 2.46), (x - 0.004, 1.71, 2.04)],
             (0, 100, 160), None)
    _text(img, cam, 'Universal Credit', (x - 0.005, 1.66, 2.06), (x - 0.005, 1.55, 2.44), (255, 255, 255))
    for k in range(3):
        y = 1.38 - k * 0.1
        cam.line(p, [(x - 0.005, y, 2.08), (x - 0.005, y, 2.42 - 0.06 * k)], (120, 120, 126), 2.0)
    parts = [S.obox((x - 0.2, 0.0, 0.6), (0.32, 0.95, 0.32), 90, {'all': (236, 236, 236)}),
             S.cylinder((x - 0.2, 0.95, 0.6), 0.13, 0.4, {'side': (150, 196, 226), 'top': (176, 212, 236)})]
    S.draw_parts(img, cam, parts, p)


def _text(img, cam, text, tl, br, col):
    from PIL import ImageFont
    if not (cam.visible(tl, 0) or cam.visible(br, 0)) or min(cam.depth(tl), cam.depth(br)) < 0.3:
        return                                       # behind the camera or out of the picture
    (x0, y0), (x1, y1) = cam.P(tl), cam.P(br)
    w, h = int(abs(x1 - x0)), int(abs(y1 - y0))
    if w < 8 or h < 4 or h > 400:
        return
    f = ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), max(6, int(h * 0.8)))
    d = ImageDraw.Draw(img)
    tw = d.textlength(text, font=f)
    if tw > w:
        f = ImageFont.truetype(os.path.join(HERE, 'fonts', 'DejaVuSans-Bold.ttf'), max(6, int(h * 0.8 * w / tw)))
    d.text((min(x0, x1), min(y0, y1)), text, font=f, fill=col)


def _back_desks(img, cam, p):
    """The next desk along, with its blue chair (photo 1: the row of desks going back)."""
    t = PL.THINGS['back desk']
    S.draw_parts(img, cam, chair_parts(PL.THINGS['back chair']), p)
    draw_desk(img, cam, 'back desk', p)


# ------------------------------------------------------------------------------------------------ the desk
def desk_parts(name='desk'):
    t = PL.THINGS[name]
    w, d, h = PL.DESK['size'] if name == 'desk' else t['size']     # its own length and depth (the plan's are as it stands)
    yaw = t.get('facing', 0)
    cx, cz = t['at']
    top = S.obox((cx, h - 0.03, cz), (w, 0.03, d), yaw, {'top': GREY_TOP, 'front': GREY_EDGE, 'back': GREY_EDGE,
                                                         'left': GREY_EDGE, 'right': GREY_EDGE})
    parts = []
    # the perforated modesty panel on the public side (its own frame's -z: the south side)
    px, pz = _at(name, 0.0, -d / 2 + 0.06)
    holes = _holes(w - 0.2, 0.42, yaw, (px, pz), -1)
    parts.append(S.obox((px, 0.22, pz), (w - 0.16, 0.44, 0.02), yaw, {'all': PANEL, 'back': PANEL}, extras={'back': holes}))
    # one round chrome leg at the free end (+x end), a panel at the other
    lx, lz = _at(name, w / 2 - 0.12, 0.0)
    parts.append(S.cylinder((lx, 0.0, lz), 0.032, h - 0.03, {'side': CHROME, 'top': CHROME}))
    parts.append(S.cylinder((lx, 0.0, lz), 0.16, 0.012, {'side': (170, 174, 180), 'top': CHROME}))
    ex, ez = _at(name, -w / 2 + 0.04, 0.0)
    parts.append(S.obox((ex, 0.0, ez), (0.03, h - 0.03, d - 0.08), yaw, {'all': PANEL}))
    return parts + [top]


def draw_desk(img, cam, name='desk', p=None):
    """The desk's parts under the top first (sorted among themselves), the top last: every camera here is above
    the desk top, so the top always covers the upper ends of the leg and panels (the leg was drawn over the top when
    it sorted nearer, chat 4)."""
    parts = desk_parts(name)
    S.draw_parts(img, cam, parts[:-1], p)
    S.draw_parts(img, cam, parts[-1:], p)


def _holes(w, hgt, yaw, c, side):
    """Rows of round holes over the panel's face (photo 2)."""
    def draw(img, cam, p):
        nx, ny = 18, 6
        for i in range(nx):
            for k in range(ny):
                u = -w / 2 + (i + 0.5) * w / nx
                y = 0.26 + (k + 0.5) * (hgt - 0.08) / ny
                rx, rz = _rot(u, side * 0.012, yaw)
                (sx, sy), ppm = cam.project((c[0] + rx, y, c[1] + rz))
                r = max(1.0, 0.011 * ppm)
                p.ell(sx, sy, r, r, HOLE, None)
    return draw


def chair_parts(t):
    """A blue cantilever chair (photos 01-02): seat, back, chrome tube frame."""
    cx, cz = t['at']
    yaw = t.get('facing', 0)
    def P(x, y, z):
        rx, rz = _rot(x, z, yaw)
        return (cx + rx, y, cz + rz)
    seat = S.obox(P(0, 0.42, 0.02), (0.46, 0.06, 0.44), yaw, {'all': BLUE, 'top': BLUE_TOP})
    back = S.obox(P(0, 0.5, -0.22), (0.44, 0.42, 0.05), yaw, {'all': BLUE, 'front': BLUE_TOP})
    tubes = []
    for sx in (-0.2, 0.2):
        f = S.Face([P(sx, 0.42, 0.2), P(sx, 0.0, 0.24), P(sx, 0.0, -0.22)], None, None)
        f.draw = (lambda img, cam, p, a=P(sx, 0.42, 0.2), b=P(sx, 0.01, 0.24), c=P(sx, 0.01, -0.24):
                  (cam.line(p, [a, b, c], INK, 6.0), cam.line(p, [a, b, c], CHROME, 3.6)))
        tubes.append([f])
    return tubes + [seat, back]


# ------------------------------------------------------------------------------------------------ on the desk
def on_desk(img, cam):
    p = S.pen(img)
    t = PL.THINGS['monitor']
    mx, mz = t['at']
    yaw = t['facing']
    y0 = PL.DESK['size'][2]
    parts = [S.obox((mx, y0, mz), (0.22, 0.012, 0.18), yaw, {'all': BLACK}),
             S.obox((mx, y0, mz - 0.02), (0.05, 0.16, 0.03), yaw, {'all': BLACK})]
    def face(img, cam, p):
        q = [_mon(t, u, v) for u, v in ((-0.24, 0.13), (0.24, 0.13), (0.24, 0.44), (-0.24, 0.44))]
        cam.poly(p, q, (70, 110, 160), None)
    parts.append(S.obox((mx, y0 + 0.11, mz), (0.52, 0.34, 0.035), yaw, {'all': BLACK, 'front': BLACK},
                        extras={'front': face}))
    kx, kz = PL.THINGS['keyboard']['at']
    parts.append(S.obox((kx, y0, kz), (0.44, 0.022, 0.15), PL.THINGS['keyboard']['facing'],
                        {'all': (52, 52, 58), 'top': (70, 70, 76)}))
    ox, oz = PL.THINGS['mouse']['at']
    parts.append(S.obox((ox, y0, oz), (0.06, 0.03, 0.1), 0, {'all': (52, 52, 58)}))
    px, pz = PL.THINGS['papers']['at']
    parts.append(S.obox((px, y0, pz), (0.21, 0.006, 0.3), PL.THINGS['papers']['facing'], {'all': (248, 248, 244)}))
    hx, hz = PL.THINGS['phone']['at']
    parts.append(S.obox((hx, y0, hz), (0.18, 0.06, 0.2), PL.THINGS['phone']['facing'], {'all': (60, 60, 64)}))
    S.draw_parts(img, cam, parts, p)


def _mon(t, u, v):
    rx, rz = _rot(u, 0.02, t['facing'])
    return (t['at'][0] + rx, PL.DESK['size'][2] + v, t['at'][1] + rz)


def divider(img, cam):
    """The frosted glass divider in its aluminium frame: the room shows through, softened (drawn on a layer)."""
    t = PL.THINGS['divider']
    w, d, h = t['size']
    layer = Image.new('RGBA', img.size, (0, 0, 0, 0))
    p = S.pen(layer)
    q = [_at('divider', -w / 2, 0) + (0,), _at('divider', w / 2, 0) + (0,)]
    a, b = q[0], q[1]
    pts = [(a[0], 0.0, a[1]), (b[0], 0.0, b[1]), (b[0], h, b[1]), (a[0], h, a[1])]
    cam.poly(p, pts, (234, 240, 242), None)
    img.alpha_composite(Image.blend(Image.new('RGBA', img.size, (0, 0, 0, 0)), layer, 0.78))
    p = S.pen(img)
    for u in (pts[0], pts[1]):
        cam.line(p, [u, (u[0], h, u[2])], INK, 7.0)
        cam.line(p, [u, (u[0], h, u[2])], CHROME, 4.0)
    cam.line(p, [pts[3], pts[2]], INK, 7.0)
    cam.line(p, [pts[3], pts[2]], CHROME, 4.0)
    cam.line(p, [(a[0], 0.9, a[1]), (b[0], 0.9, b[1])], (190, 196, 200), 2.0)


def bin_parts():
    t = PL.THINGS['bin']
    (bx, bz), (w, _, h) = t['at'], t['size']
    return [S.cylinder((bx, 0.0, bz), w / 2, h, {'side': (70, 72, 78), 'top': (34, 34, 38)})]
