#!/usr/bin/env python3
"""Dumbsday, shot 11: the coaster ride (the practice chat's ride, coaster.py and coaster_practice.py, passed by Sam 18
Dec), with the heroes in place of the grey riders and the bright sunny theme park Sam picked (Q5: 1) in place of the
practice's grey field. Front row: Steve and Doom (Sam's Q6); row 2: Thor (his red cape, the practice's cape) and Reed;
two more cars behind for the other seven (animatic chat 1).

    python3 source/dumbsday_coaster.py still OUT.jpg T [T ...]   stills at these shot times (0-5 s)
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import coaster as CO              # noqa: E402
import coaster_practice as CP     # noqa: E402

SECS = 5.0
# the bright park: a clear blue sky, green grass, a red train (the practice's greys recoloured; the same drawing)
CP.SKY, CP.SKY_LO = (120, 182, 236), (176, 214, 242)
CP.GROUND, CP.GROUND_FAR = (112, 176, 84), (138, 190, 110)
CP.CAR, CP.CAR_D, CP.CAR_L = (204, 44, 40), (150, 30, 30), (236, 92, 80)
CP.STEEL, CP.STEEL_D = (236, 196, 40), (60, 60, 70)
CP.CAPE_RED = (176, 32, 36)
# (name, across m, forward m, raised m, what they wear): the practice's two-row car, three of them now (board chat:
# only 4 of the 11 fitted; Sam's Q6: Doom and Steve in the front row, everyone else behind). Each seat names its car
# (CAR_OF, 0 = the front car); forward is in that car's own frame. Car 2's row 2 right seat is empty.
CP.SEATS = [('thor', -0.38, -0.88, 0.25, 'cape'), ('reed', 0.38, -0.88, 0.25, 'short hair'),
            ('steve', -0.36, 0.0, 0.0, 'short hair'), ('doom', 0.36, 0.0, 0.0, 'cloak'),
            ('gambit', -0.38, -0.88, 0.25, 'short hair'), ('nightcrawler', 0.38, -0.88, 0.25, 'short hair'),
            ('samw', -0.36, 0.0, 0.0, 'short hair'), ('cyclops', 0.36, 0.0, 0.0, 'short hair'),
            ('shangchi', -0.38, -0.88, 0.25, 'short hair'),
            ('mystique', -0.36, 0.0, 0.0, 'short hair'), ('yelena', 0.36, 0.0, 0.0, 'short hair')]
CAR_OF = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2]
CARS = 3
GAP = 2.55          # m from one car's front row to the next's (the car is 2.4 m nose to tail; a short coupling)


def riders():
    import dumbsday as D
    import dumbsday_doom as DD
    out = []
    for name, *_ in CP.SEATS:
        sp = dict(DD.DOOM, mask_smile=True) if name == 'doom' else dict(D.CAST[name])   # Sam, 19 Dec: his mask grins on the ride
        out.append(dict(sp, name=name, seat_solid='body'))
    return out


CP.riders = riders

# Sam's coaster takes (19 Dec: Doom's "Weeee", Steve's "YEAH! YEAH!", Thor's "Whoa-ho-ho"), mixed into line 13 with
# Steve 0.35 s and Thor 0.7 s after Doom (dumbsday.py, the voices): each of their mouths follows his own take (Doom is
# masked); the other riders hold the practice's open scream.
TAKES = {'steve': ('Steve_Rogers_enjoying_Coaster', 0.35, 'yeah yeah'),
         'thor': ('Thor_enjoying_Coaster', 0.70, 'whoa ho ho whoa ho ho')}
_LIPS = {}


def mouth_for(name, tc):
    """The rider's mouth at shot time tc: his own take's lips where he has one, else the practice's scream."""
    if name not in TAKES:
        return CP.mouth_at(tc)
    if name not in _LIPS:
        import audiokit as MA
        import mouths
        import dumbsday as D
        take, off, said = TAKES[name]
        x = MA.load(os.path.join(HERE, 'audio', 'dumbsday-takes', take + '.m4a'))
        st = MA.pauses(x, 0.12)
        t0 = st[0][0] - 0.06                                 # the take as trimmed for the mix
        at = D.LEAD + off                                    # line 13 starts LEAD into the shot
        _LIPS[name] = [(a + at, b + at, sh) for a, b, sh in mouths.track(said, [(p - t0, q - t0) for p, q in st])]
    import mouths
    shape = mouths.at(_LIPS[name], tc)
    return 'v:E' if shape == 'rest' else 'v:' + shape        # between shouts a wide grin, never a closed mouth

# Each rider's own arms (19 Dec: three riders moved in step, one pose frame after frame, and wide V's crossed over the
# neighbour or the rider behind: the hand check's "hand over someone's body"): (left, right), each 'up' (the springs'
# V), 'high' (narrow, straight up), 'fist' (a fist pumped up, bent) or 'grip' (holding on in front of the chest). On a
# seat left of the car's middle the right hand is the inner one, so the inner hand holds on and the outer one goes up.
STYLE = {'thor': ('up', 'fist'), 'reed': ('fist', 'up'), 'steve': ('fist', 'fist'), 'doom': ('up', 'up'),
         'gambit': ('up', 'fist'), 'nightcrawler': ('fist', 'wide'), 'samw': ('wide', 'fist'),
         'cyclops': ('fist', 'up'), 'shangchi': ('up', 'wide'), 'mystique': ('lap', 'lap'),
         'yelena': ('fist', 'up')}
# Mystique rides unimpressed, hands in her lap (any raised arm drew a line across her yoke's shoulder, and her hands
# came over Shang-Chi behind her). ('grip', holding on in front of the chest, aimed its forearm at the lens: the hand pushed into the sleeve; 'up' on
# Mystique's left drew a line where the arm meets her jumper: 'high' draws clean)


def _pose(sp, mo, i, scream):
    """coaster_practice.pose with each rider's own arms (STYLE); the springs still drive every raised hand."""
    hx, hy, hz = float(mo['hx'][i]), float(mo['hy'][i]), float(mo['hz'][i])
    base = CP.S.spec_upright(sp, CP.SEAT)
    arms = {}
    for side, st in zip('LR', STYLE.get(sp.get('name'), ('up', 'up'))):
        if st == 'high':
            arms[side] = CP.S.arm_free((hx * 1.05, hy - 30.0, hz + 20.0), (1.0, 0.2, -0.3), 'palm')   # higher and a little forward of the V (narrower, a heavy jolt dropped the hands behind the head)
        elif st == 'wide':                             # a wider, lower V (higher, the wind at speed pushed the hands
            arms[side] = CP.S.arm_free((hx * 1.25, hy + 45.0, hz + 20.0), (1.0, 0.2, -0.3), 'palm')   # behind the head)
        elif st == 'lap':
            arms[side] = CP.S.arm_free((110.0, 430.0, 110.0), (0.4, 1.0, -0.3), 'fist')
        elif st == 'fist':
            arms[side] = CP.S.arm_free((hx * 0.85, hy + 70.0, hz + 40.0), (1.0, 0.6, -0.2), 'fist')
        elif st == 'grip':
            arms[side] = CP.S.arm_free((120.0, 170.0 + (hy + 275.0) * 0.3, 190.0), (0.5, 1.0, -0.2), 'fist')
        else:
            arms[side] = CP.S.arm_free((hx, hy, hz), (1.0, 0.2, -0.3), 'palm')
    j = CP.S.realize(sp, CP.SEAT, dict(base, arms=arms))
    j['chair_draw'] = lambda *a, **k: None
    j['mid'] = []
    j['head_dy'] = float(mo['head_dy'][i])
    j['nod'] = float(mo['nod'][i])
    j['head_roll'] = float(mo['roll'][i])
    return j


CP.pose = _pose
_MAKE = CP.make_cloths


def make_cloths(k, j):
    """Doom's hood opens wider and higher than the practice's, so its rim clears the whole mask (Sam, 18 Dec: his face
    was covered by his clothes on the ride)."""
    out = _MAKE(k, j)
    if CP.SEATS[k][4] == 'cloak':
        out = [c for c in out if getattr(c, 'name', '') != 'hood']
        out.append(CP.CL.hood(j, colour=CP.CLOAK_GREEN, name='hood', brow=-340.0, jaw=-40.0, open_w=132.0))
    return out


CP.make_cloths = make_cloths


# ---------------------------------------------------------------------------------------------- the park around the ride
# (Sam, 18 Dec: "the environment around the roller coaster needs filling in, a lot"). The practice's background was a
# flat green field with a grid. This one is a theme park, fixed in the world (the train passes it): clouds, far hills,
# a Ferris wheel, a second coaster's red arches, striped tents with flags, paths, fences, lamp posts and trees.
def _park():
    import random
    rnd = random.Random(18)
    things = []
    for _ in range(150):                                   # trees: a trunk and one to three round crowns
        x = rnd.choice((-1, 1)) * rnd.uniform(7, 75)
        z = rnd.uniform(-230, 220)
        if abs(x) < 7 and z < 20:
            continue
        g = rnd.choice(((58, 140, 64), (74, 156, 70), (46, 120, 58), (96, 168, 72)))
        things.append(('tree', x, z, rnd.uniform(5, 11), g))
    for _ in range(26):                                    # striped tents with a flag
        x = rnd.choice((-1, 1)) * rnd.uniform(10, 50)
        z = rnd.uniform(-220, 200)
        col = rnd.choice(((232, 80, 90), (250, 196, 60), (80, 160, 230), (240, 140, 60)))
        things.append(('tent', x, z, rnd.uniform(4, 6.5), col))
    for k in range(40):                                    # lamp posts down the paths
        things.append(('lamp', (-1) ** k * 6.0, -230 + 12.0 * k, 4.0, (250, 230, 150)))
    things += [('wheel', 30.0, 70.0, 16.0, (240, 240, 245)), ('wheel', -44.0, -90.0, 13.0, (250, 200, 80)),
               ('arches', -26.0, 60.0, 14.0, (214, 52, 48)), ('arches', 34.0, -60.0, 11.0, (60, 120, 220)),
               ('castle', -20.0, 150.0, 18.0, (226, 214, 196))]
    return things


_THINGS = _park()


def _crowd():
    """Visitors milling round the park (Sam, 19 Dec: "Add some people milling around the park"): on the paths beside
    the track and the cross paths, each strolling slowly one way or standing about, in bright holiday colours."""
    import random
    rnd = random.Random(19)
    out = []
    for _ in range(170):
        if rnd.random() < 0.6:                           # along the long paths beside the track
            x = rnd.choice((-6.0, 6.0)) + rnd.uniform(-1.3, 1.3)
            z = rnd.uniform(-220, 220)
            v = (0.0, rnd.choice((-1, 1)) * rnd.uniform(0.6, 1.3))
        else:                                            # on a cross path, out on the grass between the rides
            x = rnd.choice((-1, 1)) * rnd.uniform(8, 60)
            z = rnd.choice(range(-240, 240, 60)) + rnd.uniform(0.5, 4.5)
            v = (rnd.choice((-1, 1)) * rnd.uniform(0.6, 1.3), 0.0)
        if rnd.random() < 0.3:
            v = (0.0, 0.0)                               # some stand about, watching the ride
        shirt = rnd.choice(((232, 80, 90), (250, 196, 60), (80, 160, 230), (240, 140, 60), (250, 250, 250),
                            (120, 200, 120), (180, 110, 200)))
        legs = rnd.choice(((60, 70, 110), (40, 40, 48), (200, 180, 140), (90, 120, 170)))
        skin = rnd.choice(((240, 200, 170), (214, 160, 130), (170, 120, 90), (110, 74, 54)))
        out.append((x, z, v, rnd.uniform(1.25, 1.85), shirt, legs, skin, rnd.uniform(0, 6.28)))
    return out


_CROWD = _crowd()
_NOW = [0.0]


def _draw_crowd(g, cam):
    """The visitors far first, each a little flat person (legs, body, arms swinging as they walk, a round head)."""
    import math
    t = _NOW[0]
    ink = (40, 44, 48)
    seen = []
    for x, z, (vx, vz), h, shirt, legs, skin, ph in _CROWD:
        px, pz = x + vx * t, z + vz * t
        d = cam.depth((px, 1.0, pz))
        if d < 3.0 or d > 160:
            continue
        seen.append((d, px, pz, vx or vz, h, shirt, legs, skin, ph))
    for d, px, pz, walk, h, shirt, legs, skin, ph in sorted(seen, key=lambda q: -q[0]):
        (X, Y), ppm = cam.project((px, 0.0, pz))
        k = h * ppm
        if k < 6:
            continue
        sw = math.sin(t * 7.0 + ph) * 0.12 * k if walk else 0.0
        lw = max(1, int(0.09 * k))
        for sg in (-1, 1):                               # legs, swinging when walking
            g.line([(X + sg * 0.05 * k, Y - 0.48 * k), (X + sg * 0.06 * k + sg * sw, Y)], fill=legs, width=max(1, int(0.11 * k)))
        g.rounded_rectangle([X - 0.12 * k, Y - 0.82 * k, X + 0.12 * k, Y - 0.46 * k], max(1, int(0.05 * k)),
                            fill=shirt, outline=ink, width=max(1, lw // 2))
        for sg in (-1, 1):                               # arms
            g.line([(X + sg * 0.12 * k, Y - 0.78 * k), (X + sg * 0.16 * k - sg * sw * 0.6, Y - 0.52 * k)],
                   fill=shirt, width=max(1, int(0.07 * k)))
        r = 0.09 * k
        g.ellipse([X - r, Y - 0.92 * k - r, X + r, Y - 0.92 * k + r], fill=skin, outline=ink, width=max(1, lw // 2))


def _draw_thing(g, cam, kind, x, z, size, col):
    import numpy as np
    d = cam.depth((x, 1.0, z))
    if d < 4.0 or d > 330:
        return
    def P(px, py, pz):
        return cam.P((px, py, pz))
    (X, Y), ppm = cam.project((x, 0.0, z))
    ink = (40, 50, 40)
    if kind == 'tree':
        g.rectangle([X - 0.25 * ppm, Y - size * 0.45 * ppm, X + 0.25 * ppm, Y], fill=(110, 78, 52))
        for dx, dy, r in ((0, 0.78, 0.36), (-0.22, 0.6, 0.28), (0.22, 0.62, 0.28)):
            cx, cy, rr = X + dx * size * ppm, Y - dy * size * ppm, r * size * ppm
            c2 = tuple(max(0, v - 14) for v in col)
            g.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=col if dx == 0 else c2, outline=ink, width=2)
    elif kind == 'tent':
        w, h = size * ppm * 0.55, size * ppm
        g.rectangle([X - w, Y - h * 0.45, X + w, Y], fill=col, outline=ink, width=2)
        g.polygon([(X - w * 1.15, Y - h * 0.45), (X + w * 1.15, Y - h * 0.45), (X, Y - h * 0.95)],
                  fill=tuple(min(255, v + 20) for v in col), outline=ink)
        for k in range(-2, 3):
            g.line([(X + k * w * 0.4, Y - h * 0.45), (X + k * w * 0.4, Y)], fill=(255, 255, 255), width=max(2, int(w * 0.08)))
        g.line([(X, Y - h * 0.95), (X, Y - h * 1.2)], fill=ink, width=2)
        g.polygon([(X, Y - h * 1.2), (X + w * 0.5, Y - h * 1.1), (X, Y - h * 1.0)], fill=(230, 60, 60))
    elif kind == 'lamp':
        g.line([(X, Y), (X, Y - size * ppm)], fill=(70, 74, 80), width=max(2, int(0.12 * ppm)))
        g.ellipse([X - 0.3 * ppm, Y - size * ppm - 0.3 * ppm, X + 0.3 * ppm, Y - size * ppm + 0.3 * ppm], fill=col)
    elif kind == 'wheel':
        R = size * ppm
        cx, cy = X, Y - (size + 1.5) * ppm
        g.ellipse([cx - R, cy - R, cx + R, cy + R], outline=col, width=max(3, int(0.35 * ppm)))
        g.ellipse([cx - R * 0.7, cy - R * 0.7, cx + R * 0.7, cy + R * 0.7], outline=col, width=max(2, int(0.2 * ppm)))
        import math as _m
        for a in range(0, 360, 30):
            ax, ay = cx + R * _m.cos(_m.radians(a)), cy + R * _m.sin(_m.radians(a))
            g.line([(cx, cy), (ax, ay)], fill=col, width=max(2, int(0.15 * ppm)))
            g.rounded_rectangle([ax - 0.6 * ppm, ay - 0.5 * ppm, ax + 0.6 * ppm, ay + 0.8 * ppm], 3,
                                fill=((232, 80, 90), (80, 160, 230), (250, 196, 60))[a // 30 % 3], outline=ink)
        g.polygon([(cx - R * 0.35, Y), (cx, cy), (cx + R * 0.35, Y)], fill=(130, 134, 144), outline=ink)
    elif kind == 'arches':
        R = size * ppm
        for k in range(4):
            cx = X + (k - 1.5) * 0.9 * size * ppm
            g.arc([cx - R * 0.5, Y - R * 1.0, cx + R * 0.5, Y + R * 0.0], 180, 360, fill=col, width=max(3, int(0.3 * ppm)))
        g.line([(X - 2.0 * size * ppm, Y), (X + 2.0 * size * ppm, Y)], fill=(60, 60, 70), width=max(2, int(0.2 * ppm)))
    elif kind == 'castle':
        w, h = size * ppm * 1.2, size * ppm
        g.rectangle([X - w, Y - h * 0.6, X + w, Y], fill=col, outline=ink, width=2)
        for dx in (-w, 0, w):
            g.rectangle([X + dx - w * 0.22, Y - h, X + dx + w * 0.22, Y - h * 0.4], fill=col, outline=ink, width=2)
            g.polygon([(X + dx - w * 0.3, Y - h), (X + dx + w * 0.3, Y - h), (X + dx, Y - h * 1.35)], fill=(214, 70, 90), outline=ink)


def background(cam, cs):
    """The park: sky and clouds, far hills, a flat green ground with paths, then everything standing on it, far first."""
    import math
    import numpy as np
    from PIL import Image, ImageDraw
    img = Image.new('RGBA', (CP.W, CP.H), CP.SKY + (255,))
    g = ImageDraw.Draw(img)
    far = 3000.0
    z0 = cs.pos[2]
    gq = CP._poly(cam, [(-far, 0.0, z0 - far), (far, 0.0, z0 - far), (far, 0.0, z0 + far), (-far, 0.0, z0 + far)])
    for k in range(12):                                     # the sky a little paler towards the horizon
        pass
    for cx, cz, cy, cw in ((-60, 260, 120, 60), (50, 320, 150, 80), (-10, 200, 90, 45), (90, 150, 110, 50),
                           (-90, 120, 100, 55), (20, 420, 170, 110), (0, -250, 120, 60)):
        (X, Y), ppm = cam.project((cx, cy, cz))
        if cam.depth((cx, cy, cz)) > 5:
            for dx, dy, r in ((0, 0, 1.0), (-0.9, 0.2, 0.75), (0.95, 0.15, 0.8), (0.3, -0.3, 0.7)):
                rr = cw * 0.5 * r * ppm
                g.ellipse([X + dx * cw * ppm * 0.5 - rr, Y + dy * cw * ppm * 0.3 - rr * 0.6,
                           X + dx * cw * ppm * 0.5 + rr, Y + dy * cw * ppm * 0.3 + rr * 0.6], fill=(250, 252, 255))
    for d, col, amp in ((520.0, (150, 196, 150), 34), (430.0, CP.GROUND_FAR, 20)):
        hill = []
        for a in np.linspace(-1.3, 1.3, 70):
            x, zz = d * math.sin(a), z0 + d * math.cos(a)
            hill.append((x, amp + 0.5 * amp * math.sin(a * 6.0 + d) + 0.3 * amp * math.sin(a * 15.0), zz))
        pts = CP._poly(cam, [hill[0][:1] + (0.0,) + hill[0][2:]] + hill + [hill[-1][:1] + (0.0,) + hill[-1][2:]])
        if len(pts) >= 3:
            g.polygon(pts, fill=col)
    if len(gq) >= 3:
        # the ground only below the far hills' foot: it is drawn over their lower part, as a plain field
        g.polygon(gq, fill=CP.GROUND)
    for zz in np.arange(-240.0, 240.0, 60.0):                # cross paths
        pq = CP._poly(cam, [(-80, 0.0, zz), (80, 0.0, zz), (80, 0.0, zz + 5), (-80, 0.0, zz + 5)])
        if len(pq) >= 3:
            g.polygon(pq, fill=(226, 208, 168))
    for xx in (-6.0, 6.0):                                  # the long paths beside the track
        pq = CP._poly(cam, [(xx - 1.6, 0.0, -260), (xx + 1.6, 0.0, -260), (xx + 1.6, 0.0, 300), (xx - 1.6, 0.0, 300)])
        if len(pq) >= 3:
            g.polygon(pq, fill=(226, 208, 168))
    items = sorted(_THINGS, key=lambda t: -cam.depth((t[1], 1.0, t[2])))
    for kind, x, z, size, col in items:
        _draw_thing(g, cam, kind, x, z, size, col)
    _draw_crowd(g, cam)                                     # the visitors over the far things (all stand nearer the track)
    return img


CP.background = background
_SIM = {}


def car_at(c, tc):
    """Car c's state at clip time tc: the same track GAP * c metres further back (it meets each bump and the drop
    later, as a real train does): the front car's time when it stood where car c stands now."""
    import numpy as np
    if c == 0:
        return CO.car(tc)
    tr, t0 = CO.track(), CO.clip_t0()
    s_now = float(np.interp(tc + t0, tr['t'], tr['s']))
    return CO.car(float(np.interp(s_now - GAP * c, tr['s'], tr['t'])) - t0)


def _frame_of(k, t, j=None):
    """coaster_practice.frame_of, in the rider's own car."""
    R = CP._RUN
    _, ax, fw, raised, _ = CP.SEATS[k]
    cs = car_at(CAR_OF[k], t)
    fi = min(len(R['fine']) - 1, max(0, int(round(t * CP.FPS * CP.CL.SUB))))
    heave = float(R['motion'][k]['heave'][fi])
    bob = (j or R['poses'][k][0])['bob'] * CP.U
    up = CP.FLOOR_UP + raised + CP.STAND_NECK - bob + heave
    return CP.CL.Frame(CO.car_point(cs, ax, up, fw), CO.car_axes(cs), walls(ax, fw, up)), cs


def walls(ax, fw, up, hw=0.80, thick=0.5):
    """The car's two side walls as solids in a rider's own frame (kit units: x across, y down, z forward), so the
    cloth stays inside the tub (Sam, 19 Dec: "Doom's cloak is clipping through the sides"): each wall a slab from the
    car's side outwards, from the floor to a little over its top, nose to tail. A cloak pushed into a slab from
    inside leaves by its inner face."""
    K = CP.CL.K
    y0, y1 = 0.05, CP.TOP + 0.35                            # car heights (m above the track)
    z0, z1 = -1.50, 0.86
    out = []
    for sx in (-1, 1):
        cx = sx * (hw + thick / 2) - ax
        out.append(((cx / K, (up - (y0 + y1) / 2) / K, ((z0 + z1) / 2 - fw) / K),
                    (thick / 2 / K, (y1 - y0) / 2 / K, (z1 - z0) / 2 / K)))
    return out


CP.frame_of = _frame_of


def _simulate(secs=SECS):
    """coaster_practice.simulate, but one job after another inside a render worker (animatic chat 1: the engine's
    workers are daemon processes, which may not start a pool of their own; the ride's frames came out black)."""
    import multiprocessing as mp
    if not mp.current_process().daemon:
        return _SIM_POOL(secs)
    CP.setup(secs)
    jobs = [(k, c) for k in range(len(CP.SEATS)) for c in range(len(CP.make_cloths(k, CP._RUN['poses'][k][0])))]
    sims, faults = {}, []
    for k, c, s_, f in map(CP._sim_one, jobs):
        sims[(k, c)] = s_
        faults += f
    CP._RUN['sims'] = sims
    CP._RUN['cloths'] = {(k, c): CP.make_cloths(k, CP._RUN['poses'][k][0])[c] for k, c in jobs}
    return sims, faults


_SIM_POOL = CP.simulate
CP.simulate = _simulate


def _ready():
    if not _SIM:
        CP.setup(SECS)
        _, faults = CP.simulate(SECS)
        _SIM['faults'] = faults + CP.checks()
    return CP._RUN


def draw(i):
    """The train at drawing i: the back car first, each car's tub, its row 2, row 1's seat back, row 1, then its
    nose and bars over them (coaster_practice.draw's order, per car), each rider at their true distance from the
    lens (cover.person), each car turned by its own bump roll."""
    import math
    import numpy as np
    from PIL import Image, ImageDraw
    import body as B
    import cover
    import views as V
    R = CP._RUN
    t = i / CP.FPS
    _NOW[0] = t
    cs0 = CO.car(t)
    cam = CO.camera(cs0, R['secs'])
    img = CP.background(cam, cs0)
    CP.track_lines(img, cam, cs0)
    ss = B.SS
    B.SS = 1
    try:
        for c in reversed(range(CARS)):
            cs = car_at(c, t)
            lay = Image.new('RGBA', (CP.W, CP.H), (0, 0, 0, 0))
            CP.car_back(ImageDraw.Draw(lay), cam, cs)
            seats = [k for k in range(len(CP.SEATS)) if CAR_OF[k] == c]
            seats.sort(key=lambda k: CP.SEATS[k][2])                # row 2 (further back) first
            backed = False
            for k in seats:
                if CP.SEATS[k][2] > -0.5 and not backed:
                    CP.row1_back(ImageDraw.Draw(lay), cam, cs)
                    backed = True
                j = dict(R['poses'][k][i])
                fr, _ = _frame_of(k, t, j)
                stand = fr.pos + CO.car_axes(cs) @ np.array([0.0, -j['bob'] * CP.U, 0.0])
                (X, Y), ppm = cam.project(tuple(stand))
                d = np.asarray(cam.pos) - fr.pos
                upv = CO.car_axes(cs)[:, 1] * -1
                e = float(np.clip(np.dot(d, upv) / np.linalg.norm(d), 0.05, 0.5))
                sp = dict(R['men'][k], mouth=mouth_for(CP.SEATS[k][0], t), sing_smile=t >= 1.1)
                cl = [(R['cloths'][(k, q)], R['sims'][(k, q)][min(i, len(R['sims'][(k, q)]) - 1)][1])
                      for q in range(len(CP.make_cloths(k, j))) if (k, q) in R['sims']]
                old = V._E[0]
                V._E[0] = e
                try:
                    with cover.person(lay, CP.SEATS[k][0], float(np.linalg.norm(d))):
                        pts = CP.CL.person(lay, B.Cam(1.0, 540, 960), X, Y, ppm * CP.U, sp, t, 0.0, j, cl,
                                           tilt=(e, math.sqrt(1 - e * e)))
                    if CP.SEATS[k][0] == 'shangchi' and isinstance(pts, dict):
                        # his rings glow on his forearms on the ride too (the battlefield's ring_glow; given the shot
                        # time, so the glow breathes at full strength: the battlefield's line-10 dimming is over)
                        import dumbsday as D
                        import touching as TC
                        s = float(np.mean(ppm)) * CP.U
                        D.ring_glow(lay, TC.Placed(X, Y + 928 * s, s, 0.0, bob=j.get('bob', 0.0), pts=pts,
                                                   name='shangchi'), s, t)
                finally:
                    V._E[0] = old
            if not backed:
                CP.row1_back(ImageDraw.Draw(lay), cam, cs)
            CP.car_front(ImageDraw.Draw(lay), cam, cs)
            piv = cam.P(tuple(CO.car_point(cs, 0.0, 1.0, 0.0)))
            if abs(cs.roll) > 1e-4:
                lay = lay.rotate(math.degrees(cs.roll), resample=Image.BICUBIC, center=piv)
            img.alpha_composite(lay)
    finally:
        B.SS = ss
    return img.convert('RGB')


def camera(tc):
    """The shot's camera at shot time tc: at the drawing's own time (frame() draws drawing round(tc * FPS)), so the
    checks see the frame through the camera it was drawn with (animatic 4: 59 CAMERA lines, 8 cm apart)."""
    _ready()
    i = min(CP._RUN['n'], max(0, int(round(tc * CP.FPS))))
    return CO.camera(CO.car(i / CP.FPS), SECS)


def frame(tc):
    """The shot's frame at shot time tc (s), RGBA 1080 x 1920."""
    _ready()
    i = min(CP._RUN['n'], max(0, int(round(tc * CP.FPS))))
    return draw(i).convert('RGBA')


if __name__ == '__main__':
    if len(sys.argv) >= 4 and sys.argv[1] == 'still':
        from PIL import Image
        import house_look                    # rule S7: stills for Sam carry the paper look, on the whole frame
        ims = [house_look.for_sam(frame(float(x)).convert('RGB')) for x in sys.argv[3:]]
        print('\n'.join(_SIM['faults']) or 'coaster checks: no faults')
        sh = Image.new('RGB', (540 * len(ims), 960), (255, 255, 255))
        for k, im in enumerate(ims):
            sh.paste(im.convert('RGB').resize((540, 960)), (540 * k, 0))
        sh.save(sys.argv[2], quality=88)
    else:
        print(__doc__)
