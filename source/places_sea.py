#!/usr/bin/env python3
"""MAP  A rough grey sea and its boats, flat (The Patriots 2 built again, chat 2, 24 Dec 2026). One swell moves everything: the bands of water, the boats and whoever stands in them.

  low sky: x X0 to X1, z 0 to 60, depth 300                     a low grey sky in flat torn layers, drifting
  sea band: x X0 to X1, z -3 to 0, depth D, rough .5, way 3, seed 2, colour   one band of water with a lumpy top and hard white crests. Lay several, far to near (paler far off): the boat goes between two of them,
        the nearer one covering its waterline. way: metres a second the water runs past (the camera going along with a boat); 0.3: lying still. up .2: this much higher, to cover a hull's waterline
  lifeboat: at X 0, depth D, way 3, lively 1.6                  an all-weather lifeboat, side on, its bow to the right: navy hull, orange house, grey rails, no lettering; spray off the bow while it has way on
  dinghy: at X 0, depth D, bow right                            a long grey inflatable, side on, with its engine
  Whoever is aboard: `NAME rides: the lifeboat` in the plan, and his ordinary mark (at ACROSS AWAY, where the boat lies in the set file; the faults say when it is off the deck). He stands or sits on its deck and goes up and down with it; its near side covers his feet.
  Both boats move with `rolls: the lifeboat from X D to X D, from TIME by TIME`.
Photos: references/patriots-2-new/ (lifeboat-crew, lifeboat-plan, dinghy-1, dinghy-2).
"""
import math
import random

import numpy as np

from body import INK
from places_boxroom import rod
from places_furniture import DT, LW, Fr, lt, piece
from places_medical import curve
from places_parts import KINDS, kind
from setparts import dk, mix

NAVY, ORANGE, RAIL = (34, 46, 88), (232, 104, 36), (150, 158, 164)
WATER, FOAM = (104, 124, 130), (236, 240, 238)


def swell(x, d, t):
    """How high the water is (m) at a place and time: two long waves coming from the right (so a boat going right meets them)."""
    return .27 * math.sin(2 * math.pi * (x / 19. + t / 3.6) + d * .35) + .09 * math.sin(2 * math.pi * (x / 8.3 + t / 2.5) + d * .6 + 1.)


def ride(x, d, t, long, lively=1., way=0.):
    """(heave m, pitch radians, bow up +) of a boat `long` metres on that swell."""
    q = np.linspace(-long / 2, long / 2, 7)
    z = np.array([swell(x + u + way * t, d, t) for u in q])
    return float(z.mean()) * lively, float(np.polyfit(q, z, 1)[0]) * lively + (.052 * min(1., (way - 1) / 2) if way > 1 else 0.)      # under way she rides bow up, 3 degrees (level, she looked moored: 25 Dec)


# ================================================================================================ water and sky
@kind('low sky', params={'colour': 'c', 'water': 'c'}, defaults={'colour': (168, 178, 182), 'water': (150, 164, 168)}, plan=True, band=True)
def low_sky(p, img, cam, a, t):
    """A low grey sky: flat torn layers of cloud, darker towards the top, a pale strip along the horizon."""
    pc, c = a['piece'], a['colour']
    x0, x1, z0, z1, d = pc.x0, pc.x1, pc.z0, pc.z1, pc.d0
    lay = lambda q, col, line=None, lw=LW: p.poly([pc.P(x, z, d) for x, z in q], col, line, lw)                      # noqa: E731
    lay([(x0, z0 - 4), (x1, z0 - 4), (x1, z1 * 20), (x0, z1 * 20)], lt(c, .42))
    eye = pc.cam_at[2]
    lay([(x0, eye), (x1, eye), (x1, z0 - 400), (x0, z0 - 400)], a['water'], INK, DT)                 # the farthest water, up to the horizon
    r = random.Random(int(a.get('seed', 0)) + 2)
    H = z1 - z0
    for i, (lo, f) in enumerate(((.13, .26), (.27, .10), (.46, 0.), (.70, -.07), (1.02, -.13))):
        ph = [(k, r.uniform(0, 6.3), r.uniform(.5, 1.)) for k in (3, 7, 12, 19)]
        go = t * (.5 + .25 * i)
        xs = np.linspace(x0, x1, 150)
        W = x1 - x0
        z = [z0 + H * (lo + .045 * sum(m * math.sin(2 * math.pi * k * (x + go) / W * 1.7 + e) / k ** .5 for k, e, m in ph)) for x in xs]
        z = [q - H * .018 * abs(math.sin(2 * math.pi * 23 * (x + go) / W + i)) for q, x in zip(z, xs)]            # a scalloped, torn edge
        col = lt(c, f) if f >= 0 else dk(c, 1 + f)
        lay(list(zip(xs, z)) + [(x1, z1 * 20), (x0, z1 * 20)], col)
        p.line([pc.P(x, q, d) for x, q in zip(xs, z)], dk(col, .86), DT)


@kind('sea band', params={'colour': 'c', 'rough': 'n', 'way': 'n', 'crests': 'n', 'up': 'n'}, defaults={'colour': WATER, 'rough': .5, 'way': .3, 'crests': 1., 'up': 0.}, plan=True, band=True)
def sea_band(p, img, cam, a, t):
    """One band of rough water: a lumpy top edge riding the swell, a darker trough behind each lump, hard white crests that come and go."""
    pc, c = a['piece'], a['colour']
    x0, x1, z0, d = pc.x0, pc.x1, pc.z0, pc.d0
    go, k, s = a['way'] * t, a['rough'], int(a.get('seed', 0)) * 1.7
    lump = lambda x: k * (.30 * abs(math.sin(math.pi * x / 2.9 + s)) ** 1.05 + .16 * abs(math.sin(math.pi * x / 1.27 + s * 2.1)) ** 1. - .24)      # noqa: E731  sharp-topped where two lumps meet, as rough water is
    top = lambda x: a['up'] + swell(x + go, d, t) * (.45 + .55 * k) - lump(x + go + .5 * math.sin(t * .8 + s))                         # noqa: E731
    n = int(min(500, max(80, (x1 - x0) * 7)))
    xs = np.linspace(x0, x1, n)
    zs = [top(x) for x in xs]
    p.poly([pc.P(x, z, d) for x, z in zip(xs, zs)] + [pc.P(x1, z0 - 30, d), pc.P(x0, z0 - 30, d)], c, INK, LW)
    for j, (dz, f) in enumerate(((.34, .90), (.80, .82))):                                       # two darker folds in its face, broken up
        e = .9 + .5 * j
        on = []
        for x in np.append(xs, None):
            u = None if x is None else x + go * (1 + .06 * j)
            if u is not None and math.sin(2 * math.pi * u / (2.3 + .9 * j) + s * 3 + j) > .12:
                on.append(x)
                continue
            if len(on) > 5:
                w = [min(1., 4 * min(i, len(on) - 1 - i) / len(on)) for i in range(len(on))]
                up = [pc.P(x_, top(x_) * .7 - dz * k * 1.6 * e + .03, d) for x_ in on]
                dn = [pc.P(x_, top(x_) * .7 - dz * k * 1.6 * e - .11 * k * q, d) for x_, q in zip(on, w)]
                p.poly(up + dn[::-1], dk(c, f), None)
            on = []
    if a['crests']:
        for i in range(int((x0 + go) // 2.9) - 1, int((x1 + go) // 2.9) + 2):                    # a crest where two lumps meet: a torn white cap leaning over
            r = random.Random(i * 31 + int(s * 10))
            if r.random() > .5 * a['crests']:
                continue
            life = math.sin(2 * math.pi * (t / r.uniform(2.6, 4.2) + r.random()))
            if life < -.1:
                continue
            m = 2.9 * (i - s / math.pi) - go - .5 * math.sin(t * .8 + s)
            w = r.uniform(.35, .75) * (.55 + .45 * life) * (.5 + k)
            if m + w < x0 or m - w > x1:
                continue
            u = np.linspace(-1, 1, 13)
            hi = [top(m + q * w) + .05 * k for q in u]
            lo = [top(m + q * w) - (.20 * k) * (1 - q * q) ** .7 * (1 + .55 * math.sin(i + j * 2.3)) for j, q in enumerate(u)]
            p.poly([pc.P(m + q * w, z, d) for q, z in zip(u, hi)] + [q[:2] for q in curve([pc.P(m + q * w, z, d) for q, z in list(zip(u, lo))[::-1]], 4)], FOAM, INK, DT)


# ================================================================================================ the boats
def _boat(F, a, t, long):
    pc = a['piece']
    h, g = ride(pc.mid[0], pc.mid[1], t, long, a.get('lively') or 1., a.get('way') or 0.)
    c, s = math.cos(g), math.sin(g)
    return h, g, lambda u, z, v=0.: (u * c - z * s, v, h + u * s + z * c)


def _deck(long, height):
    """(how high the deck is at a place of the plan at t) for whoever is aboard."""
    def go(pc, x, d, t):
        a = pc.args
        h, g = ride(pc.mid[0], pc.mid[1], t, long, a.get('lively') or 1., a.get('way') or 0.)
        u = x - pc.mid[0]
        return h + u * math.sin(g) + height(u) * math.cos(g)
    return go


SHEER = ((-6.8, 1.22), (-4.2, 1.18), (-1, 1.28), (2.4, 1.56), (4.8, 1.92), (6.8, 2.36))
sheer = lambda u: float(np.interp(u, *zip(*SHEER)))                                              # noqa: E731
LIFE_DECK = lambda u: max(.95, sheer(u) - .42)                                                    # noqa: E731


def _rail(pc, x, t):
    """(how high the near top rail is at a place across the plan at t, how far away it is): for a hand that holds it (film_plan `hand R: on the rail`)."""
    a = pc.args
    h, g = ride(pc.mid[0], pc.mid[1], t, 13.6, a.get('lively') or 1., a.get('way') or 0.)
    us = np.linspace(-6.4, 6.4, 257)
    z = np.interp(us, *zip(*SHEER)) + .80
    return h + float(np.interp(x - pc.mid[0], us * math.cos(g) - z * math.sin(g), us * math.sin(g) + z * math.cos(g))), pc.mid[1]


@piece('lifeboat', (13.6, 4.4, 6.2), {'way': 'n', 'lively': 'n'}, {'way': 0., 'lively': 1.})
def lifeboat(p, img, cam, a, t):
    """An all-weather lifeboat from its side: a navy hull rising to a sharp bow, a red line under a white edge, an orange house with dark windows, a mast with aerials, rails all round."""
    F = Fr(a, p)
    h, g, R = _boat(F, a, t, 13.6)
    poly = lambda q, col, lw=LW, line=INK, v=0.: F.poly([R(u, z, v) for u, z in q], col, line, lw)       # noqa: E731
    line = lambda q, col=INK, lw=DT, v=0.: F.line([R(u, z, v) for u, z in q], col, lw)                   # noqa: E731

    def rail(v, dark):                                                                     # .80 over the hull's edge: the deck lies some .3 lower, so 1.1 m to whoever stands on it (at .98 it crossed their faces: 25 Dec)
        c = dk(RAIL, dark)
        us = [u for u in np.arange(-6.5, 6.6, .82)]
        for zz, w in ((.80, 4.6), (.42, 3.4)):
            q = [(u, sheer(u) + zz * (1 if u < 6 else .96)) for u in us]
            line(q, INK, w + 1.8, v), line(q, c, w, v)
        for u in us:
            line([(u, sheer(u) - .02), (u, sheer(u) + .80)], INK, 5.4, v), line([(u, sheer(u) - .02), (u, sheer(u) + .80)], c, 3.4, v)
    rail(1.7, .86)
    # deck, seen as a grey strip inside the far edge
    poly([(u, sheer(u) + .03) for u, _ in SHEER] + [(6.4, 1.6), (-6.7, .9)], (128, 134, 138))
    # the mast and its arch, behind the house
    for x0, x1 in ((-4.6, -4.25), (-3.5, -3.75)):
        poly([(x0, 1.2), (x0 + .2, 1.2), (x1 + .12, 4.2), (x1 - .06, 4.2)], (54, 58, 66))
    poly([(-4.5, 4.15), (-3.5, 4.15), (-3.5, 4.36), (-4.5, 4.36)], (54, 58, 66))
    poly([(-4.35, 4.36), (-3.7, 4.36), (-3.8, 4.62), (-4.25, 4.62)], (236, 238, 236))              # the radar
    for x, z in ((-4.0, 6.1), (-4.45, 5.5), (-3.55, 5.3)):
        line([(x, 4.36), (x - .05, z)], INK, 4.), line([(x, 4.36), (x - .05, z)], (70, 74, 82), 2.2)
    poly([(-4.1, 5.2), (-3.9, 5.2), (-3.9, 5.36), (-4.1, 5.36)], (240, 240, 236), DT)
    # the house: the low part aft, the tall part with its windows, the sloped front
    poly([(-3.3, 1.1), (-3.1, 2.55), (-2.2, 2.75), (-1.4, 2.75), (-1.4, 1.1)], dk(ORANGE, .92))
    poly([(-1.75, 1.1), (-1.6, 3.18), (-1.2, 3.42), (.55, 3.42), (.86, 3.30), (1.55, 2.32), (2.15, 2.12), (2.3, 1.4), (2.3, 1.1)], ORANGE)
    line([(-1.62, 2.98), (.98, 2.98)], dk(ORANGE, .66)), line([(-1.7, 2.10), (1.75, 2.10)], dk(ORANGE, .66))
    for x in (-1.42, -.78, -.14):
        q = [(x, 2.32), (x + .52, 2.32), (x + .50, 2.88), (x + .03, 2.88)]
        poly([(x - .05, 2.27), (x + .57, 2.27), (x + .55, 2.93), (x - .03, 2.93)], (236, 238, 234), DT)
        poly(q, (46, 58, 72), DT)
        poly([(x + .06, 2.60), (x + .30, 2.84), (x + .19, 2.84), (x + .05, 2.70)], (96, 116, 132), .8, None)
    poly([(.52, 2.27), (1.36, 2.27), (.92, 2.93), (.50, 2.93)], (236, 238, 234), DT)
    poly([(.57, 2.32), (1.27, 2.32), (.89, 2.88), (.55, 2.88)], (46, 58, 72), DT)
    poly([(-2.7, 1.5), (-2.1, 1.5), (-2.12, 2.45), (-2.68, 2.45)], dk(ORANGE, .84), DT)              # the door
    line([(-2.2, 1.95), (-2.2, 2.08)], INK, 3.)
    for x in (-1.1, .3):
        poly([(x + .15 * math.cos(q), 1.72 + .15 * math.sin(q)) for q in np.linspace(0, 6.283, 22)], (236, 238, 234), DT)
        poly([(x + .075 * math.cos(q), 1.72 + .075 * math.sin(q)) for q in np.linspace(0, 6.283, 18)], dk(ORANGE, .9), DT)
    poly([(-.9, 3.42), (.3, 3.42), (.25, 3.58), (-.85, 3.58)], (236, 238, 234), DT)                 # what is on the roof: a raft in its case, a lamp
    poly([(.5, 3.42), (.68, 3.42), (.66, 3.64), (.52, 3.64)], (72, 128, 190), DT)
    if a.get('carry'):
        a['carry'](img)
    # the near side: hull, its edge, its lines
    keel = [(6.45, 1.5), (5.95, .6), (5.4, -.1), (4.9, -.9), (-6.6, -.9), (-6.85, .2)]
    poly(list(SHEER) + keel, NAVY)
    under = lambda k: [(u, sheer(u) - k) for u in np.linspace(-6.8, 6.55 - .25 * k, 30)]              # noqa: E731
    poly(under(0) + under(.10)[::-1], (240, 240, 236), DT)
    poly(under(.17) + under(.225)[::-1], (206, 52, 50), .8)
    poly([(u, sheer(u) - .50) for u in np.linspace(-6.75, 6.0, 26)] + [(u, sheer(u) - .60) for u in np.linspace(6.0, -6.75, 26)], (58, 62, 72), DT)
    for x in (-5.4, -3.2, .4, 3.0):                                                              # fenders and scuppers
        poly([(x, sheer(x) - .72), (x + .34, sheer(x) - .70), (x + .34, sheer(x) - .82), (x, sheer(x) - .84)], (22, 30, 58), .8)
    rail(0., 1.)
    poly([(-6.05 + .3 * math.cos(q), sheer(-6) + .5 + .3 * math.sin(q)) for q in np.linspace(0, 6.283, 26)], (238, 240, 236), DT)      # a lifebelt on the rail
    poly([(-6.05 + .16 * math.cos(q), sheer(-6) + .5 + .16 * math.sin(q)) for q in np.linspace(0, 6.283, 22)], (150, 162, 166), DT)
    if a['way'] > 1:
        _bow(F, a, t, R)


def _bow(F, a, t, R):
    """The white water along her side, a curl of it thrown off the bow, and each time she drops into a trough a burst of spray: a fan with torn fingers, and drops flying back from it."""
    pc, way = a['piece'], a['way']
    level = lambda u: swell(pc.mid[0] + u + way * t, pc.mid[1], t)                                # noqa: E731
    us = np.linspace(6.15, -7.2, 90)
    top = []
    for u in us:
        f = max(0., min(1., (u + 7.2) / 13.3))
        k = u + way * 1.25 * t
        torn = abs(math.sin(k * 2.3)) * .6 + abs(math.sin(k * 4.1 + 1)) * .4                      # round scallops, sharp between them, running aft
        top.append((u, 0, level(u) - .02 + .12 * f + .40 * f ** 5 + torn * (.13 + .22 * f)))
    beat = 1.9
    for b in range(int(t // beat) - 1, int(t // beat) + 1):
        r = random.Random(b * 97 + 5)
        age = t - b * beat - r.uniform(0, .25)
        if not 0 < age < 1.5:
            continue
        base = level(5.8)
        grow, fall = 1 - (1 - min(1., age / .42)) ** 2, max(0., (age - .42) / .75)
        if fall < 1:
            out, n = [], 8                                                                       # the fan: long fingers and deep notches, leaning aft
            for m in range(n):
                g = math.radians(34 + 122 * m / (n - 1))
                far = (r.uniform(.8, 1.6) * (1.15 - .5 * abs(m / (n - 1) - .35))) * grow * (1 - .75 * fall)
                deep = far * r.uniform(.60, .74)
                for rr, dg in ((deep, -.15), (far * .93, -.075), (far, .0), (far * .93, .075)):
                    out.append((5.75 + rr * math.cos(g + dg) - .55 * fall * rr, 0, base + .1 + rr * math.sin(g + dg) * 1.05 - .5 * fall ** 2))
            out = [(5.75 + .5 * grow, 0, base - .5)] + curve(out, 5) + [(5.75 - .9 * grow, 0, base - .5)]
            F.poly(out, FOAM, INK, LW)
    F.poly(top + [(-7.2, 0, -2.6), (8.2, 0, -2.6)] + curve([(7.9, 0, level(7.9) - .5), (7.3, 0, level(7.3) - .22), (6.8, 0, level(6.8) + .02), (6.4, 0, level(6.4) + .26)], 6), FOAM, INK, LW)
    for i in range(12):                                                                            # its own shade, running aft with it
        u = 5.4 - (i * 1.1 + way * 1.25 * t) % 12.6
        q = curve([(u, level(u) + .14), (u - .3, level(u) + .03), (u - .7, level(u) + .10)], 5)
        F.line([(x, 0, z) for x, z in q], (150, 172, 178), 2.2)
    for b in range(int(t // beat) - 1, int(t // beat) + 1):
        r = random.Random(b * 97 + 5)
        age = t - b * beat - r.uniform(0, .25)
        if not 0 < age < 1.5:
            continue
        base = level(5.8)
        for j in range(15):                                                                      # torn flecks of water, no pen line round them (small ringed ovals read as pebbles: 25 Dec)
            v, up, back = r.uniform(.7, 1.), r.uniform(2.2, 4.6), r.uniform(-.9, 3.8)
            s = age * v
            u, z = 5.7 - back * s, base + .5 + up * s - 4.6 * s * s
            size = r.uniform(.035, .085) * max(0., 1 - age / 1.5) ** .5
            bend = r.uniform(-.5, .5)
            if z < base or size < .012:
                continue
            vz, vu = up - 9.2 * s, -back                                                           # a fleck: a blunt head the way it flies, a curling tail behind
            L = math.hypot(vz, vu) + 1e-6
            cu, cz = vu / L, vz / L
            tail = 3.2 + min(2.4, L * .5)
            out = [(1., 0.), (.7, .62), (-.3, .66), (-tail * .5, .30 + bend * .5), (-tail, bend), (-tail * .5, -.22 + bend * .5), (-.3, -.66), (.7, -.62)]
            F.poly([(u + size * (x * cu - y * cz), 0, z + size * (x * cz + y * cu)) for x, y in out], FOAM, None)


KINDS['lifeboat'].update(deck=_deck(13.6, LIFE_DECK), rail=_rail, room=(6.4, 1.9))                        # room: how far from its middle anybody can be, along and across
TUBE = (106, 112, 122)


@piece('dinghy', (7.6, 1.9, .9), {'bow': 's', 'lively': 'n'}, {'bow': 'right', 'lively': 1.15})
def dinghy(p, img, cam, a, t):
    """A long grey inflatable from its side, low in the water: two fat tubes with their seams and a grab rope, a blunt bow turned up, a board across the stern with a small engine."""
    F = Fr(a, p)
    h, g, R0 = _boat(F, a, t, 7.6)
    m = -1 if a['bow'] == 'left' else 1
    R = lambda u, z, v=0.: R0(m * u, z, v)                                                         # noqa: E731
    c = a['colour'] or TUBE
    poly = lambda q, col, lw=LW, line=INK, v=0.: F.poly([R(u, z, v) for u, z in q], col, line, lw)       # noqa: E731
    line = lambda q, col=INK, lw=DT, v=0.: F.line([R(u, z, v) for u, z in q], col, lw)                   # noqa: E731

    def tube(v, col):
        up = curve([(-3.75, .30), (-3.55, .52), (-3.0, .55), (0, .50), (2.2, .56), (3.0, .74), (3.55, 1.06), (3.85, 1.12)], 8)
        dn = curve([(3.98, .92), (3.7, .60), (3.1, .20), (2.2, .02), (0, -.06), (-3.0, -.04), (-3.6, .04), (-3.75, .30)], 8)
        poly([q[:2] for q in up + dn], col, LW, INK, v)
    tube(.72, dk(c, .84))
    poly([(-3.5, .02), (2.9, .06), (2.9, .5), (-3.5, .48)], dk(c, .6), DT, INK, .3)                    # the inside
    poly([(-3.66, .1), (-3.5, .1), (-3.5, .78), (-3.66, .78)], (122, 92, 62), LW, INK, .3)              # the board and the engine
    poly([(-3.98, .82), (-3.58, .82), (-3.54, 1.16), (-3.66, 1.28), (-3.92, 1.26), (-4.02, 1.1)], (58, 62, 72), LW, INK, .3)
    poly([(-3.86, .82), (-3.72, .82), (-3.74, -.5), (-3.88, -.5)], (84, 88, 98), DT, INK, .3)
    line([(-3.56, 1.02), (-3.02, .96)], INK, 5., .3), line([(-3.56, 1.02), (-3.02, .96)], (84, 88, 98), 3., .3)
    if a.get('carry'):
        a['carry'](img)
    tube(-.72, c)
    for x in (-2.7, -1.2, .3, 1.8):                                                                # seams, valves and the rope along it
        line([(x, -.04), (x + .05, .2), (x, .51)], dk(c, .66), DT, -.73)
    rope = []
    for i in range(7):
        x = -3.1 + i * .95
        rope += [(x, .36), (x + .475, .22 + .015 * math.sin(t * 3 + i))]
        poly([(x - .05, .30), (x + .05, .30), (x + .05, .42), (x - .05, .42)], (58, 62, 72), .8, INK, -.73)
    line(curve(rope, 6), INK, 3.4, -.735), line(curve(rope, 6), (232, 228, 214), 1.8, -.735)
    poly([(2.9, .60), (3.2, .66), (3.3, .50), (3.0, .42)], (58, 62, 72), DT, INK, -.73)


KINDS['dinghy'].update(deck=_deck(7.6, lambda u: .06), room=(3.5, .95))
